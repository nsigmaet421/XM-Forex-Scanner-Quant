#!/usr/bin/env python3
"""
Validacion Aislada Paso 4: Ensemble (Ridge + Volatilidad Rugosa RFSV) vs Ridge Solo (R2=0.326).
Purga + Embargo + Block Bootstrap IC 95% sobre 60,000 velas M1 reales XM (USDJPY#).
"""
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge, LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import r2_score, roc_auc_score
from xm_forex.indicators import kalman_filter
from xm_forex.rough_vol import compute_rough_vol_features

def main():
    if not mt5.initialize():
        print("Abre primero XM Global MT5.")
        return

    sym = "USDJPY#"
    mt5.symbol_select(sym, True)
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
    mt5.shutdown()

    df = pd.DataFrame(rates)
    df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
    pip = 0.01
    close = df["close"].astype(float)
    ret_pips = close.diff().fillna(0.0) / pip

    df["sd_5m"] = ret_pips.rolling(5).std().fillna(0.5)
    df["sd_15m"] = ret_pips.rolling(15).std().fillna(0.5)
    df["sd_60m"] = ret_pips.rolling(60).std().fillna(0.5)
    df["ewma_sd"] = ret_pips.ewm(span=20).std().fillna(0.5)
    df["vol_accel"] = df["sd_5m"] / df["sd_60m"].replace(0, 0.1)
    tv = df["tick_volume"].astype(float).clip(lower=1.0)
    df["poisson_ratio"] = tv / tv.rolling(60).mean().shift(1).fillna(tv.mean()).clip(lower=1.0)
    _, k_vel = kalman_filter(close)
    df["kalman_pips"] = k_vel / pip
    df["hour_sin"] = np.sin(2.0 * np.pi * df["datetime"].dt.hour / 24.0)
    df["hour_cos"] = np.cos(2.0 * np.pi * df["datetime"].dt.hour / 24.0)

    sub = compute_rough_vol_features(df).dropna().reset_index(drop=True)
    base_cols = ["sd_5m", "sd_15m", "sd_60m", "ewma_sd", "vol_accel", "poisson_ratio", "kalman_pips", "hour_sin", "hour_cos"]
    rfsv_cols = base_cols + ["rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc"]

    X_base = sub[base_cols].to_numpy(float)
    X_rfsv = sub[rfsv_cols].to_numpy(float)
    op = sub["open"].to_numpy(float)
    hi = sub["high"].to_numpy(float)
    lo = sub["low"].to_numpy(float)
    cl = sub["close"].to_numpy(float)
    dirs = np.where(sub["kalman_pips"].to_numpy(float) >= 0, 1.0, -1.0)

    cut = int(len(sub) * 0.65)
    rng = np.random.default_rng(42)

    print("=" * 94)
    print(" VALIDACION PASO 4 (AISLADA): VOLATILIDAD RUGOSA (RFSV + RIDGE) vs RIDGE BASE")
    print("=" * 94)

    for h, sl_pips in [(10, 6.0), (60, 15.0)]:
        train_end = cut - h
        test_start = cut + h
        n_tot = len(sub) - h - 1

        sd_fut = np.array([float(np.std(np.diff(np.insert(cl[i+1:i+1+h], 0, op[i+1])) / pip)) for i in range(n_tot)], dtype=float)
        y_safe = np.zeros(n_tot, dtype=int)
        for i in range(n_tot):
            ep = op[i + 1]
            mae = ((ep - lo[i+1:i+1+h].min()) if dirs[i] > 0 else (hi[i+1:i+1+h].max() - ep)) / pip
            y_safe[i] = 1 if mae < sl_pips else 0

        r_base = make_pipeline(StandardScaler(), Ridge(alpha=10.0)).fit(X_base[:train_end], sd_fut[:train_end])
        r_rfsv = make_pipeline(StandardScaler(), Ridge(alpha=10.0)).fit(X_rfsv[:train_end], sd_fut[:train_end])

        p_sd_b = r_base.predict(X_base[test_start:n_tot])
        p_sd_r = r_rfsv.predict(X_rfsv[test_start:n_tot])
        yt_sd = sd_fut[test_start:n_tot]

        r2_b = float(r2_score(yt_sd, p_sd_b))
        r2_r = float(r2_score(yt_sd, p_sd_r))

        c_base = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_base[:train_end], y_safe[:train_end])
        c_rfsv = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_rfsv[:train_end], y_safe[:train_end])
        auc_b = float(roc_auc_score(y_safe[test_start:n_tot], c_base.predict_proba(X_base[test_start:n_tot])[:, 1]))
        auc_r = float(roc_auc_score(y_safe[test_start:n_tot], c_rfsv.predict_proba(X_rfsv[test_start:n_tot])[:, 1]))

        # Block bootstrap sobre diferencia R2
        diffs = []
        nb = len(yt_sd)
        for _ in range(500):
            starts = rng.integers(0, max(1, nb - 20), size=max(1, nb // 20))
            idx_b = np.concatenate([np.arange(s, s + 20) for s in starts])
            diffs.append(r2_score(yt_sd[idx_b], p_sd_r[idx_b]) - r2_score(yt_sd[idx_b], p_sd_b[idx_b]))
        ci_lo, ci_hi = float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))

        verdict = "MEJORA SIGNIFICATIVA (IC>0)" if ci_lo > 0 else "EMPATADO CON RIDGE -> CONSERVAR RIDGE SIMPLE"
        print(chr(10) + f"Horizonte {h:2d} min | R2 SD Base: {r2_b:.4f} -> R2 +RFSV: {r2_r:.4f} | IC 95% Diff R2: [{ci_lo:+.4f}, {ci_hi:+.4f}]")
        print(f"   AUC Seguridad Base: {auc_b:.4f} -> AUC +RFSV: {auc_r:.4f} | Veredicto: {verdict}")

if __name__ == "__main__":
    main()
