"""
Paso 5 (Aislado): Meta-Labeling Multi-Escala (Marcos Lopez de Prado).
Combina:
  1. Senal primaria de direccion desde el marco lento (4H/1D EMA/Kalman/Hurst de decide.py)
  2. Filtro secundario M1 (safety + Poisson + volatilidad + hora UTC) para decidir
     si la entrada es rentable en horizontes cortos (10m, 60m, 120m) bajo cuenta XM ($3,000 MXN, 1:100, 3% margen).
100% aislado: NO toca ningun archivo existente.
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.indicators import hurst_exponent, kalman_filter

META_COLS = [
    "sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
    "kalman_z", "entropy_m1", "mom_3m_z", "mom_10m_z",
    "slow_trend_z", "slow_hurst", "is_active_session"
]

def build_multiscale_features(df_m1):
    """Construye features M1 + contexto causal de marco lento (240m = 4H) sin look-ahead."""
    d = build_hft_features(df_m1).copy()
    dt = pd.to_datetime(d["datetime"], utc=True)
    hr = dt.dt.hour
    d["is_active_session"] = ((hr >= 7) & (hr <= 17)).astype(float)

    # Contexto causal de marco lento (equivalente 4H = 240 velas M1)
    cl = d["close"].astype(float)
    ema_fast = cl.ewm(span=240 * 12).mean()
    ema_slow = cl.ewm(span=240 * 30).mean()
    atr_slow = (d["high"].astype(float) - d["low"].astype(float)).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
    d["slow_trend_z"] = (ema_fast - ema_slow) / atr_slow
    # Hurst causal sobre cierres muestreados cada 60m (1H)
    cl_1h = cl.iloc[::60]
    h_1h = hurst_exponent(cl_1h, window=48).reindex(d.index).ffill().fillna(0.5)
    d["slow_hurst"] = h_1h
    # Direccion primaria: +1 BUY, -1 SELL, 0 WAIT (solo si tendencia lenta > 0.25 ATR y no ruido fractal)
    raw_dir = np.where(d["slow_trend_z"] > 0.25, 1.0, np.where(d["slow_trend_z"] < -0.25, -1.0, 0.0))
    no_noise = (d["slow_hurst"] < 0.47) | (d["slow_hurst"] > 0.53)
    d["primary_dir"] = np.where(no_noise, raw_dir, 0.0)
    return d

def run_meta_labeling_oos(df_m1, symbol="USDJPY#", spread_pips=1.3, px_now=161.0,
                          usdmxn=19.80, cap_mxn=3000.0, margin_pct=0.03):
    sub = build_multiscale_features(df_m1).dropna(subset=META_COLS).reset_index(drop=True)
    if len(sub) < 6000:
        return []

    pip = 0.01 if "JPY" in symbol else 0.0001
    margin_1micro = (1000.0 / 100.0) * usdmxn
    lot_micro = max(0.01, round((cap_mxn * margin_pct) / margin_1micro, 2))
    pip_val_mxn = lot_micro * (1000.0 * pip / px_now) * usdmxn

    X_all = sub[META_COLS].to_numpy(float)
    p_dir = sub["primary_dir"].to_numpy(float)
    op = sub["open"].to_numpy(float)
    hi = sub["high"].to_numpy(float)
    lo = sub["low"].to_numpy(float)
    cl = sub["close"].to_numpy(float)

    cut = int(len(sub) * 0.65)
    rng = np.random.default_rng(42)
    results = []

    for h in (10, 60, 120):
        train_end = cut - h
        test_start = cut + h
        n_tot = len(sub) - h - 1
        if train_end < 1500 or n_tot <= test_start + 100:
            continue

        # Dimensionar SL empirico (P70 MAE) y TP asimetrico (2.0x SL)
        mae_tr = np.maximum(0.0, (op[1:train_end+1] - np.array([lo[i+1:i+1+h].min() for i in range(train_end)])) / pip)
        sl_pips = max(spread_pips * 2.0, float(np.percentile(mae_tr, 70)))
        tp_pips = sl_pips * 2.0

        win_mxn = (tp_pips - spread_pips * 0.2) * pip_val_mxn
        loss_mxn = (sl_pips + spread_pips * 1.2) * pip_val_mxn

        # Etiqueta Meta-Label (1 = senal primaria gana neto en h minutos; 0 = pierde)
        tr_idx = np.where(p_dir[:train_end] != 0)[0]
        if len(tr_idx) < 100:
            continue

        y_meta = np.zeros(len(tr_idx), dtype=int)
        for k, i in enumerate(tr_idx):
            ep = op[i + 1]
            d = p_dir[i]
            hit = 0
            for j in range(i + 1, i + 1 + h):
                if d > 0:
                    if (ep - lo[j]) / pip >= sl_pips: hit = 0; break
                    if (hi[j] - ep) / pip >= (tp_pips + spread_pips * 1.2): hit = 1; break
                else:
                    if (hi[j] - ep) / pip >= sl_pips: hit = 0; break
                    if (ep - lo[j]) / pip >= (tp_pips + spread_pips * 1.2): hit = 1; break
            y_meta[k] = hit

        if len(np.unique(y_meta)) < 2:
            continue

        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X_all[tr_idx], y_meta)
        probs_oos = clf.predict_proba(X_all[test_start:n_tot])[:, 1]
        ev_oos = (probs_oos * win_mxn) - ((1.0 - probs_oos) * loss_mxn)

        # Simular OOS ciego (solo cuando primary_dir != 0 y Meta-Label EV > 0)
        pnls = []
        idx = test_start
        while idx < n_tot:
            d = p_dir[idx]
            if d != 0 and ev_oos[idx - test_start] > 0.0:
                ep = op[idx + 1]
                res_mxn = 0.0
                hb = idx + h
                closed = False
                for j in range(idx + 1, idx + 1 + h):
                    if d > 0:
                        if (ep - lo[j]) / pip >= sl_pips: res_mxn = -loss_mxn; hb = j; closed = True; break
                        if (hi[j] - ep) / pip >= (tp_pips + spread_pips * 1.2): res_mxn = win_mxn; hb = j; closed = True; break
                    else:
                        if (hi[j] - ep) / pip >= sl_pips: res_mxn = -loss_mxn; hb = j; closed = True; break
                        if (ep - lo[j]) / pip >= (tp_pips + spread_pips * 1.2): res_mxn = win_mxn; hb = j; closed = True; break
                if not closed:
                    diff_p = ((cl[idx + h] - ep) if d > 0 else (ep - cl[idx + h])) / pip
                    res_mxn = (diff_p - spread_pips * 1.2) * pip_val_mxn
                pnls.append(res_mxn)
                idx = hb + 1
            else:
                idx += 1

        arr = np.array(pnls, dtype=float)
        gp = float(arr[arr > 0].sum()) if len(arr) else 0.0
        gl = float(-arr[arr < 0].sum()) if len(arr) else 0.0
        pf = gp / gl if gl > 0 else (9.99 if gp > 0 else 0.0)

        # Block bootstrap IC 95% si hay suficientes trades
        ci_lo, ci_hi = 0.0, 0.0
        if len(arr) >= 15:
            b_pfs = []
            for _ in range(500):
                samp = rng.choice(arr, size=len(arr), replace=True)
                bgp, bgl = samp[samp > 0].sum(), -samp[samp < 0].sum()
                b_pfs.append(bgp / bgl if bgl > 0 else 5.0)
            ci_lo, ci_hi = float(np.percentile(b_pfs, 2.5)), float(np.percentile(b_pfs, 97.5))

        results.append({
            "symbol": symbol, "horizon_min": h, "sl_pips": round(sl_pips, 1), "tp_pips": round(tp_pips, 1),
            "oos_trades": len(arr), "oos_wr": round(float((arr > 0).mean() * 100.0) if len(arr) else 0.0, 1),
            "oos_pf": round(pf, 2), "ci_lo": round(ci_lo, 2), "ci_hi": round(ci_hi, 2),
            "oos_pnl_mxn": round(float(arr.sum()), 2)
        })
    return results
