"""
Motor de Busqueda Multi-Horizonte v2.0 (Asimetria TP = 2.2 * SL + Walk-Forward OOS).
100% aislado: NO modifica hft_stochastic.py, decide.py ni escaner_muy_corto.py.
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.rough_vol import compute_rough_vol_features

GRID_HORIZONS = (10, 60, 120, 1440)
FEATURE_COLS = [
    "sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
    "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z", "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc"
]

def backtest_and_live_grid(df_m1, symbol="USDJPY#", spread_pips=1.3, px_now=161.0,
                           usdmxn=19.80, cap_mxn=3000.0, margin_pct=0.03, rr_target=2.2):
    sub = compute_rough_vol_features(build_hft_features(df_m1)).dropna(subset=FEATURE_COLS).reset_index(drop=True)
    if len(sub) < 5000:
        return {"best_live": None, "oos_summary": []}

    pip = 0.01 if "JPY" in symbol else 0.0001
    margin_1micro = (1000.0 / 100.0) * usdmxn
    lot_micro = max(0.01, round((cap_mxn * margin_pct) / margin_1micro, 2))
    pip_val_mxn = lot_micro * (1000.0 * pip / px_now) * usdmxn

    X_all = sub[FEATURE_COLS].to_numpy(float)
    x_live = X_all[-1:].copy()
    op = sub["open"].to_numpy(float)
    hi = sub["high"].to_numpy(float)
    lo = sub["low"].to_numpy(float)
    cl = sub["close"].to_numpy(float)

    cut = int(len(sub) * 0.65)
    oos_rows = []
    live_candidates = []

    for h in GRID_HORIZONS:
        train_end = cut - h
        test_start = cut + h
        n_tot = len(sub) - h - 1
        if train_end < 1000 or n_tot <= test_start + 100:
            continue

        # Stop Loss empirico (P65 de MAE en entrenamiento) y Take Profit asimetrico (2.2x SL)
        mae_tr = np.maximum(0.0, (op[1:train_end+1] - np.array([lo[i+1:i+1+h].min() for i in range(train_end)])) / pip)
        sl_pips = max(spread_pips * 2.0, float(np.percentile(mae_tr, 65)))
        tp_pips = sl_pips * rr_target

        win_mxn = (tp_pips - spread_pips * 0.2) * pip_val_mxn
        loss_mxn = (sl_pips + spread_pips * 1.2) * pip_val_mxn

        for direction in ("BUY", "SELL"):
            y_win = np.zeros(train_end, dtype=int)
            for i in range(train_end):
                ep = op[i + 1]
                # Verificar orden cronologico exacto de toque (TP antes que SL)
                hit = 0
                for j in range(i + 1, i + 1 + h):
                    if direction == "BUY":
                        if (ep - lo[j]) / pip >= sl_pips:
                            hit = 0; break
                        if (hi[j] - ep) / pip >= (tp_pips + spread_pips * 1.2):
                            hit = 1; break
                    else:
                        if (hi[j] - ep) / pip >= sl_pips:
                            hit = 0; break
                        if (ep - lo[j]) / pip >= (tp_pips + spread_pips * 1.2):
                            hit = 1; break
                y_win[i] = hit

            if len(np.unique(y_win)) < 2:
                continue

            clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X_all[:train_end], y_win)
            probs_oos = clf.predict_proba(X_all[test_start:n_tot])[:, 1]
            p_live = float(clf.predict_proba(x_live)[0, 1])

            # Evaluar en el 35% OOS ciego entrando SOLO cuando EV_MXN > 0
            ev_oos = (probs_oos * win_mxn) - ((1.0 - probs_oos) * loss_mxn)
            pnls = []
            idx = test_start
            while idx < n_tot:
                if ev_oos[idx - test_start] > 0.0:
                    ep = op[idx + 1]
                    res_mxn = 0.0
                    hb = idx + h
                    closed = False
                    for j in range(idx + 1, idx + 1 + h):
                        if direction == "BUY":
                            if (ep - lo[j]) / pip >= sl_pips:
                                res_mxn = -loss_mxn; hb = j; closed = True; break
                            if (hi[j] - ep) / pip >= (tp_pips + spread_pips * 1.2):
                                res_mxn = win_mxn; hb = j; closed = True; break
                        else:
                            if (hi[j] - ep) / pip >= sl_pips:
                                res_mxn = -loss_mxn; hb = j; closed = True; break
                            if (ep - lo[j]) / pip >= (tp_pips + spread_pips * 1.2):
                                res_mxn = win_mxn; hb = j; closed = True; break
                    if not closed:
                        diff_p = ((cl[idx + h] - ep) if direction == "BUY" else (ep - cl[idx + h])) / pip
                        res_mxn = (diff_p - spread_pips * 1.2) * pip_val_mxn
                    pnls.append(res_mxn)
                    idx = hb + 1
                else:
                    idx += 1

            arr = np.array(pnls, dtype=float)
            gp = float(arr[arr > 0].sum()) if len(arr) else 0.0
            gl = float(-arr[arr < 0].sum()) if len(arr) else 0.0
            pf = gp / gl if gl > 0 else (9.99 if gp > 0 else 0.0)
            ev_live = (p_live * win_mxn) - ((1.0 - p_live) * loss_mxn)

            oos_rows.append({
                "symbol": symbol, "direction": direction, "horizon_min": h,
                "sl_pips": round(sl_pips, 1), "tp_pips": round(tp_pips, 1),
                "oos_trades": len(arr), "oos_wr": round(float((arr > 0).mean() * 100.0) if len(arr) else 0.0, 1),
                "oos_pf": round(pf, 2), "oos_pnl_mxn": round(float(arr.sum()), 2),
                "live_p_win": round(p_live * 100.0, 1), "live_ev_mxn": round(ev_live, 2),
            })
            if ev_live > 0 and pf > 1.15 and len(arr) >= 15:
                live_candidates.append(oos_rows[-1])

    best_live = max(live_candidates, key=lambda x: x["live_ev_mxn"]) if live_candidates else None
    return {"best_live": best_live, "oos_summary": oos_rows}
