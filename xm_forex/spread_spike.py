import pandas as pd
import numpy as np


def detect_spread_spikes(df, high_col="high", low_col="low", window=60, k=2.0):
    rng = (df[high_col].astype(float) - df[low_col].astype(float)).replace(0, np.nan)
    rng_ma = rng.rolling(window).mean()
    ratio = (rng / rng_ma).fillna(1.0)
    spike = (ratio > k).astype(int)
    return spike, ratio


def add_spread_features(df, high_col="high", low_col="low", window=60, k=2.0):
    df = df.copy()
    df["spread_spike"], df["spread_ratio"] = detect_spread_spikes(df, high_col, low_col, window, k)
    return df

