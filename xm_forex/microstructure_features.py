# xm_forex/microstructure_features.py
# Features de microestructura derivadas de OHLC M1. 100% causales.
import numpy as np
import pandas as pd


def build_microstructure_features(df_m1):
    d = df_m1.copy().reset_index(drop=True)
    o = d["open"].astype(float)
    h = d["high"].astype(float)
    l = d["low"].astype(float)
    c = d["close"].astype(float)
    v = d["volume"].astype(float) if "volume" in d.columns else pd.Series(1.0, index=d.index)

    rng = (h - l).replace(0, np.nan)

    d["ms_clv"] = ((2.0 * c - h - l) / rng).fillna(0.0).clip(-1, 1)
    d["ms_body_ratio"] = ((c - o).abs() / rng).fillna(0.0).clip(0, 1)
    upper_shadow = h - np.maximum(o, c)
    d["ms_upper_shadow"] = (upper_shadow / rng).fillna(0.0).clip(0, 1)
    lower_shadow = np.minimum(o, c) - l
    d["ms_lower_shadow"] = (lower_shadow / rng).fillna(0.0).clip(0, 1)

    atr14 = (h - l).rolling(14).mean().replace(0, np.nan)
    d["ms_range_expansion"] = ((h - l) / atr14).fillna(1.0).clip(0, 10)

    vol_mean = v.rolling(60).mean().shift(1).replace(0, np.nan)
    d["ms_volume_ratio"] = (v / vol_mean).fillna(1.0).clip(0, 10)

    mom3 = c.diff(3)
    d["ms_vol_weighted_mom"] = (mom3 * d["ms_volume_ratio"]).fillna(0.0)

    ret = c.pct_change()
    def _autocorr(x, lag):
        if len(x) <= lag + 2:
            return 0.0
        a = pd.Series(x).autocorr(lag)
        return 0.0 if pd.isna(a) else float(a)
    d["ms_autocorr_1"] = ret.rolling(60).apply(lambda x: _autocorr(x, 1), raw=True).fillna(0.0)
    d["ms_autocorr_5"] = ret.rolling(60).apply(lambda x: _autocorr(x, 5), raw=True).fillna(0.0)
    d["ms_autocorr_10"] = ret.rolling(60).apply(lambda x: _autocorr(x, 10), raw=True).fillna(0.0)

    d["ms_wick_imbalance"] = ((lower_shadow - upper_shadow) / rng).fillna(0.0).clip(-1, 1)
    return d


MS_COLS = [
    "ms_clv", "ms_body_ratio", "ms_upper_shadow", "ms_lower_shadow",
    "ms_range_expansion", "ms_volume_ratio", "ms_vol_weighted_mom",
    "ms_autocorr_1", "ms_autocorr_5", "ms_autocorr_10", "ms_wick_imbalance",
]
