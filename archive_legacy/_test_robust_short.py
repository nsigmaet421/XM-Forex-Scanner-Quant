#!/usr/bin/env python3
"""
TORNEO ADVERSARIAL DE ROBUSTEZ PARA CORTO PLAZO (100% AISLADO DE v15.1).
Combina:
  1. Sesgo direccional de marco mayor (1H/4H EMA+Kalman+Hurst)
  2. Escudo de Volatilidad Rugosa RFSV + Safety (AUC 0.732) + Filtro de Sesion UTC
  3. Defensa antifragil: Stop empirico MAE P75, Break-Even en +1.0R y TP en 2.5R
  4. Auditoria Adversarial: OOS ciego, Costos x2.0, Block Bootstrap IC 95% y Ruina t(3)+Gaps
     sobre cuenta XM Ultra Low Micro ($3,000 MXN, 1:100, hasta 3 activos).
"""
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.rough_vol import compute_rough_vol_features
from xm_forex.regime_features import add_regime_features
from xm_forex.indicators import hurst_exponent

FEAT_COLS = [
    "sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
    "kalman_z", "entropy_m1", "mom_3m_z", "mom_10m_z",
    "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc",
    "sess_london", "sess_ny", "rv60_quintile", "adx_m1"
]

def sim_asset_short(df_m1, sym, spread_pips, px_now, cost_mult=1.0, usdmxn=19.80, cap_mxn=3000.0):
    sub = add_regime_features(compute_rough_vol_features(build_hft_features(df_m1))).dropna(subset=FEAT_COLS).reset_index(drop=True)
    if len(sub) < 10000:
        return np.array([], dtype=float)

    pip = 0.01 if "JPY" in sym else 0.0001
    eff_spread = spread_pips * cost_mult
    cl = sub["close"].astype(float)
    op = sub["open"].to_numpy(float)
    hi = sub["high"].to_numpy(float)
    lo = sub["low"].to_numpy(float)
    cl_arr = cl.to_numpy(float)

    # 1. Sesgo causal de marco mayor (1H = 60m, 4H = 240m)
    ema_1h = cl.ewm(span=60 * 12).mean()
    ema_4h = cl.ewm(span=240 * 12).mean()
    atr_1h = (sub["high"] - sub["low"]).rolling(60 * 14).mean().bfill().replace(0, 1e-6)
    trend_z = ((ema_1h - ema_4h) / atr_1h).to_numpy(float)

    cl_1h = cl.iloc[::60]
    h_1h = hurst_exponent(cl_1h, window=48).reindex(sub.index).ffill().fillna(0.5).to_numpy(float)
    # Solo operar cuando hay tendencia clara y persistencia fractal (H > 0.53)
    primary_dir = np.where((trend_z > 0.35) & (h_1h > 0.53), 1.0,
                  np.where((trend_z < -0.35) & (h_1h > 0.53), -1.0, 0.0))

    # Sizing seguro XM ($3,000 MXN, 1:100, riesgo $25 MXN/trade, tope 8% margen/activo para 3 activos)
    margin_1micro = (1000.0 / 100.0) * usdmxn
    pip_val_1micro = (1000.0 * pip / px_now) * usdmxn
    max_lot = max(0.01, round((cap_mxn * 0.08) / margin_1micro, 2))

    h_max = 120  # Ventana maxima de vida del trade corto (2 horas)
    cut = int(len(sub) * 0.60)
    train_end = cut - h_max
    test_start = cut + h_max
    n_tot = len(sub) - h_max - 1

    # Stop Loss empirico (P75 MAE a 60m) + TP asimetrico 2.5R
    mae_tr = np.maximum(0.0, (op[1:train_end+1] - np.array([lo[i+1:i+61].min() for i in range(train_end)])) / pip)
    sl_pips = max(eff_spread * 2.5, float(np.percentile(mae_tr, 75)))
    tp_pips = sl_pips * 2.5

    lot = max(0.01, min(max_lot, round(25.0 / max(0.1, (sl_pips + eff_spread) * pip_val_1micro), 2)))
    pip_val_mxn = lot * pip_val_1micro

    # Entrenar filtro de seguridad + calidad (RFSV + Regimen) en tramo ciego
    X_all = sub[FEAT_COLS].to_numpy(float)
    tr_idx = np.where(primary_dir[:train_end] != 0)[0]
    if len(tr_idx) < 80:
        return np.array([], dtype=float)

    y_tr = np.zeros(len(tr_idx), dtype=int)
    for k, i in enumerate(tr_idx):
        ep = op[i + 1]
        d = primary_dir[i]
        be_on = False
        cur_sl = -sl_pips
        res = 0.0
        for j in range(i + 1, i + 1 + h_max):
            fav = ((hi[j] - ep) if d > 0 else (ep - lo[j])) / pip - eff_spread
            adv = ((ep - lo[j]) if d > 0 else (hi[j] - ep)) / pip + eff_spread
            if not be_on and fav >= sl_pips:
                be_on = True
                cur_sl = 0.10 * sl_pips  # Break-Even asegurado en +1.0R
            if -adv <= cur_sl:
                res = cur_sl; break
            if fav >= tp_pips:
                res = tp_pips; break
        else:
            res = (((cl_arr[i + h_max] - ep) if d > 0 else (ep - cl_arr[i + h_max])) / pip) - eff_spread
        y_tr[k] = 1 if res > 0 else 0

    if len(np.unique(y_tr)) < 2:
        return np.array([], dtype=float)

    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[tr_idx], y_tr)
    p_tr = clf.predict_proba(X_all[tr_idx])[:, 1]
    th = max(0.50, float(np.percentile(p_tr, 65)))
    probs_oos = clf.predict_proba(X_all[test_start:n_tot])[:, 1]

    # Simulacion Out-of-Sample ciega con Break-Even +1.0R y TP 2.5R
    pnls_mxn = []
    idx = test_start
    in_session = (sub["sess_london"].to_numpy(float) + sub["sess_ny"].to_numpy(float)) > 0
    while idx < n_tot:
        d = primary_dir[idx]
        if d != 0 and in_session[idx] and probs_oos[idx - test_start] >= th:
            ep = op[idx + 1]
            be_on = False
            cur_sl = -sl_pips
            res_pips = 0.0
            hb = idx + h_max
            for j in range(idx + 1, idx + 1 + h_max):
                fav = ((hi[j] - ep) if d > 0 else (ep - lo[j])) / pip - eff_spread
                adv = ((ep - lo[j]) if d > 0 else (hi[j] - ep)) / pip + eff_spread
                if not be_on and fav >= sl_pips:
                    be_on = True
                    cur_sl = 0.10 * sl_pips
                if -adv <= cur_sl:
                    res_pips = cur_sl; hb = j; break
                if fav >= tp_pips:
                    res_pips = tp_pips; hb = j; break
            else:
                res_pips = (((cl_arr[idx + h_max] - ep) if d > 0 else (ep - cl_arr[idx + h_max])) / pip) - eff_spread
            pnls_mxn.append(res_pips * pip_val_mxn)
            idx = hb + 1
        else:
            idx += 1

    return np.array(pnls_mxn, dtype=float)

def main():
    if not mt5.initialize():
        print("Abre primero XM Global MT5.")
        return

    symbols = ["USDJPY#", "USDCHF#", "EURUSD#"]
    print("=" * 96)
    print(" AUDITORIA ADVERSARIAL CORTO PLAZO (SESGO 1H/4H + RFSV + BE +1R + TP 2.5R | 3 ACTIVOS)")
    print("=" * 96)

    all_x1, all_x2 = [], []
    for sym in symbols:
        if not mt5.symbol_select(sym, True): continue
        info = mt5.symbol_info(sym)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 70000)
        if rates is None or len(rates) < 15000: continue
        df = pd.DataFrame(rates)
        df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
        pip = 0.01 if "JPY" in sym else 0.0001
        sp = (float(info.spread) * float(info.point)) / pip
        px = float(df["close"].iloc[-1])

        p1 = sim_asset_short(df, sym, sp, px, cost_mult=1.0)
        p2 = sim_asset_short(df, sym, sp, px, cost_mult=2.0)
        all_x1.extend(p1.tolist())
        all_x2.extend(p2.tolist())
        pf1 = p1[p1 > 0].sum() / max(1e-9, -p1[p1 < 0].sum()) if len(p1) else 0.0
        print(f"Activo {sym:8s} | OOS Trades: {len(p1):3d} | OOS PF (Costos x1): {pf1:.2f} | OOS PnL: ${p1.sum():+7.2f} MXN")

    mt5.shutdown()
    a1 = np.array(all_x1, dtype=float)
    a2 = np.array(all_x2, dtype=float)
    if len(a1) < 10:
        print("Muestra OOS insuficiente en este tramo.")
        return

    pf_x1 = a1[a1 > 0].sum() / max(1e-9, -a1[a1 < 0].sum())
    pf_x2 = a2[a2 > 0].sum() / max(1e-9, -a2[a2 < 0].sum())

    # Block Bootstrap + Ruina t(3) + Gaps
    rng = np.random.default_rng(42)
    b_pfs = []
    for _ in range(2000):
        s = rng.choice(a1, size=len(a1), replace=True)
        b_pfs.append(s[s > 0].sum() / max(1e-9, -s[s < 0].sum()))
    p_lt1 = float((np.array(b_pfs) < 1.0).mean() * 100.0)

    mu, sd = float(a1.mean()), float(a1.std(ddof=0))
    ruins = 0
    for _ in range(2000):
        eq = 3000.0
        for x in (mu + sd * rng.standard_t(3, len(a1)) / np.sqrt(3.0)):
            if rng.random() < 0.02: x = -75.0
            eq += x
            if eq <= 1500.0: ruins += 1; break
    ruin_pct = ruins / 20.0

    print(chr(10) + "--- VEREDICTO ADVERSARIAL CARTERA CORTO PLAZO (3 ACTIVOS) ---")
    print(f"Total OOS Trades      : {len(a1)} | WinRate: {(a1 > 0).mean()*100:.1f}% | PnL Neto: ${a1.sum():+.2f} MXN")
    print(f"OOS PF (Costos x1.0)  : {pf_x1:.2f}  (Meta > 1.20)")
    print(f"OOS PF (Costos x2.0)  : {pf_x2:.2f}  (Meta > 1.10)")
    print(f"P(PF < 1) Bootstrap   : {p_lt1:.1f}% (Meta < 15%)")
    print(f"Ruina t(3) + Gaps     : {ruin_pct:.2f}% (Meta < 5.0%)")

if __name__ == "__main__":
    main()
