#!/usr/bin/env python3
"""
Validacion Aislada Paso 2: Regimen Condicional (Sesion UTC + Quintil Vol + ADX M1) vs Baseline.
Purga + Embargo + Block Bootstrap IC 95% sobre 60,000 velas M1 reales XM (USDJPY#).
"""
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.rough_vol import compute_rough_vol_features
from xm_forex.regime_features import add_regime_features, REGIME_COLS

BASE_COLS = [
    "sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
    "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z",
    "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc"
]

def main():
    if not mt5.initialize():
        print("Abre primero XM Global MT5.")
        return

    sym = "USDJPY#"
    mt5.symbol_select(sym, True)
    info = mt5.symbol_info(sym)
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
    mt5.shutdown()

    df = pd.DataFrame(rates)
    df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
    pip = 0.01
    spread_pips = (float(info.spread) * float(info.point)) / pip

    sub = add_regime_features(compute_rough_vol_features(build_hft_features(df))).dropna(subset=BASE_COLS + REGIME_COLS).reset_index(drop=True)
    op = sub["open"].to_numpy(float)
    hi = sub["high"].to_numpy(float)
    lo = sub["low"].to_numpy(float)
    dirs = np.where(sub["kalman_z"].to_numpy(float) >= 0, 1.0, -1.0)

    cut = int(len(sub) * 0.65)
    rng = np.random.default_rng(42)

    print("=" * 94)
    print(" VALIDACION PASO 2 (AISLADA): REGIMEN CONDICIONAL (SESION + QUINTIL VOL + ADX) vs +RFSV")
    print("=" * 94)

    for h, sl_pips in [(10, 6.0), (60, 15.0)]:
        train_end = cut - h
        test_start = cut + h
        n_tot = len(sub) - h - 1

        y_safe = np.zeros(n_tot, dtype=int)
        y_green = np.zeros(n_tot, dtype=int)
        for i in range(n_tot):
            ep = op[i + 1]
            w_hi = hi[i + 1:i + 1 + h].max()
            w_lo = lo[i + 1:i + 1 + h].min()
            if dirs[i] > 0:
                mae, mfe = (ep - w_lo) / pip, (w_hi - ep) / pip
            else:
                mae, mfe = (w_hi - ep) / pip, (ep - w_lo) / pip
            y_safe[i] = 1 if mae < sl_pips else 0
            y_green[i] = 1 if (mfe > spread_pips * 1.5 and mae < sl_pips) else 0

        Xb = sub[BASE_COLS].to_numpy(float)
        Xr = sub[BASE_COLS + REGIME_COLS].to_numpy(float)

        for lbl, y_tgt in [("Safety (No Stop)", y_safe), ("Verde Neto (>1.5x Spread)", y_green)]:
            cb = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(Xb[:train_end], y_tgt[:train_end])
            cr = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(Xr[:train_end], y_tgt[:train_end])

            pb = cb.predict_proba(Xb[test_start:n_tot])[:, 1]
            pr = cr.predict_proba(Xr[test_start:n_tot])[:, 1]
            yt = y_tgt[test_start:n_tot]

            auc_b = float(roc_auc_score(yt, pb))
            auc_r = float(roc_auc_score(yt, pr))

            diffs = []
            nb = len(yt)
            for _ in range(500):
                starts = rng.integers(0, max(1, nb - 20), size=max(1, nb // 20))
                idx_b = np.concatenate([np.arange(s, s + 20) for s in starts])
                if len(np.unique(yt[idx_b])) < 2:
                    continue
                diffs.append(roc_auc_score(yt[idx_b], pr[idx_b]) - roc_auc_score(yt[idx_b], pb[idx_b]))
            ci_lo, ci_hi = float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))
            verdict = "APORTA VALOR (IC>0)" if ci_lo > 0 else "NO SUPERA BASELINE"
            print(f"[{h:2d}m | {lbl:25s}] AUC Base: {auc_b:.4f} -> +Regimen: {auc_r:.4f} | IC95 Diff: [{ci_lo:+.4f}, {ci_hi:+.4f}] -> {verdict}")

if __name__ == "__main__":
    main()
