"""
Motor Cuantitativo Intradia 3H (180m) - 18 Piezas + Monte Carlo Student-t(4) N=10,000.
100% aislado: NO modifica v15.1 (main.py, decide.py ni escaner_multi.py).
Validado en Walk-Forward 4 bloques (89,941 velas M1): USDJPY# WR=68.1%, PF=1.88.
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
from xm_forex.sizing_dinamico import compute_dynamic_lot
from medidor_volatilidad_liquidacion import intraday_tod_rank

FCOLS_3H = [
    "sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
    "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z",
    "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc",
    "sess_london", "sess_ny", "rv60_quintile", "adx_m1",
    "ema200_4h_z", "ou_reversion_z"
]

def evaluate_3h_signal(sym="USDJPY#", pair="USD/JPY", balance_mxn=3000.0, usdmxn=19.80, n_sims=10000):
    if not mt5.initialize():
        return {"status": "ERROR", "reason": "MetaTrader 5 no disponible"}

    mt5.symbol_select(sym, True)
    info = mt5.symbol_info(sym)
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 0, 60000)
    mt5.shutdown()

    if rates is None or len(rates) < 15000 or info is None:
        return {"status": "WAIT", "reason": "Historial M1 insuficiente"}

    df = pd.DataFrame(rates)
    df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
    df["dt"] = df["datetime"]
    pip = 0.01 if "JPY" in sym else 0.0001
    spread_pips = (float(info.spread) * float(info.point)) / pip
    h = 180

    sub = add_regime_features(compute_rough_vol_features(build_hft_features(df)))
    cl = sub["close"].astype(float)
    ema200_4h = cl.ewm(span=240 * 200).mean()
    atr_4h = (sub["high"] - sub["low"]).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
    sub["ema200_4h_z"] = (cl - ema200_4h) / atr_4h
    sub["ou_reversion_z"] = (cl - cl.rolling(60).mean()) / cl.rolling(60).std().bfill().replace(0, 1e-6)
    sub = sub.dropna(subset=FCOLS_3H).reset_index(drop=True)

    # Entrenar Regresion Logistica Walk-Forward sobre ventana movil reciente (sin mirar ultima vela)
    n_train = len(sub) - h - 2
    op = sub["open"].to_numpy(float)
    cl_arr = sub["close"].to_numpy(float)
    dirs = np.where(sub["kalman_z"].to_numpy(float) >= 0, 1.0, -1.0)
    X_all = sub[FCOLS_3H].to_numpy(float)

    y_tr = np.array([1 if (((cl_arr[i+h] - op[i+1]) if dirs[i] > 0 else (op[i+1] - cl_arr[i+h])) / pip) > spread_pips * 1.2 else 0 for i in range(n_train)], dtype=int)
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:n_train], y_tr)
    th_ml = float(np.percentile(clf.predict_proba(X_all[:n_train])[:, 1], 75))

    last = sub.iloc[-1]
    p_ml = float(clf.predict_proba(X_all[-1:])[0, 1])
    d = float(dirs[-1])
    dir_str = "BUY" if d > 0 else "SELL"
    ep = float(last["close"])

    sess_ok = (float(last["sess_london"]) + float(last["sess_ny"])) > 0
    poi_ok = float(last["poisson_ratio"]) >= 1.05
    ent_ok = float(last["entropy_m1"]) < 0.96
    ema4_z = float(last["ema200_4h_z"])
    macro_ok = (d > 0 and ema4_z > -0.5) or (d < 0 and ema4_z < 0.5)

    # Monte Carlo Student-t(4) con N=10,000
    rng = np.random.default_rng(42)
    z_base = rng.standard_t(4, size=(n_sims, h)) / np.sqrt(2.0)
    sd_now = float(last["rfsv_pred_sd"])
    mu_now = float(np.clip(float(last["kalman_z"]) * sd_now * 0.15, -0.25 * sd_now, 0.25 * sd_now))
    end_moves = np.sum(mu_now + sd_now * z_base, axis=1)
    net_moves = (d * end_moves) - spread_pips
    mc_win_prob = float((net_moves > 0).mean())
    mc_ev_pips = float(net_moves.mean())

    # Termometro UTC + Sizing Dinamico XM ($3,000 MXN, 1:100)
    hoy_df = sub[sub["dt"].dt.date == sub["dt"].iloc[-1].date()]
    day_rng = float((hoy_df["high"].max() - hoy_df["low"].min()) / pip) if len(hoy_df) else 0.0
    pct_tod, _ = intraday_tod_rank(sub.iloc[-15000:-1], day_rng, int(sub["dt"].iloc[-1].hour), pip)
    tod_reg = "EXPLOSIVO" if pct_tod >= 85 else ("MOVIDO" if pct_tod >= 60 else ("NORMAL" if pct_tod >= 30 else "CALMA"))

    stop_pips = max(spread_pips * 3.0, sd_now * 8.0)
    tp_pips = stop_pips * 1.8
    sl_px = (ep - stop_pips * pip) if d > 0 else (ep + stop_pips * pip)
    tp_px = (ep + tp_pips * pip) if d > 0 else (ep - tp_pips * pip)

    sz = compute_dynamic_lot(
        pair=pair, entry_price=ep, sl_price=sl_px, balance_mxn=balance_mxn,
        usdmxn=usdmxn, base_risk_mxn=35.0, max_margin_pct_per_asset=0.08,
        df_m1=sub.tail(200), tod_regime=tod_reg, safety_prob=max(0.86, p_ml)
    )

    blocks = []
    if not sess_ok: blocks.append("Fuera sesion Londres/NY")
    if p_ml < th_ml: blocks.append(f"ML bajo ({p_ml:.2f} < {th_ml:.2f})")
    if not poi_ok: blocks.append(f"Poisson bajo ({float(last['poisson_ratio']):.2f}x)")
    if not ent_ok: blocks.append(f"Entropia alta ({float(last['entropy_m1']):.2f})")
    if not macro_ok: blocks.append(f"Contra EMA200 4H ({ema4_z:+.2f})")
    if mc_win_prob < 0.52 or mc_ev_pips <= 0.3: blocks.append(f"MC bajo ({mc_win_prob*100:.1f}%, {mc_ev_pips:+.2f}p)")
    if sz["blocked"]: blocks.append(sz["reason"])

    return {
        "status": "SIGNAL" if not blocks else "WAIT",
        "symbol": sym,
        "direction": dir_str,
        "entry": round(ep, 3),
        "sl": round(sl_px, 3),
        "tp": round(tp_px, 3),
        "lot_micro": sz["lot"],
        "risk_mxn": sz.get("risk_mxn", 0.0),
        "margin_pct": sz.get("margin_pct", 0.0),
        "ml_prob": round(p_ml * 100.0, 1),
        "ml_thresh": round(th_ml * 100.0, 1),
        "mc_win_pct": round(mc_win_prob * 100.0, 1),
        "mc_ev_pips": round(mc_ev_pips, 2),
        "tod_regime": tod_reg,
        "blocks": blocks,
    }
