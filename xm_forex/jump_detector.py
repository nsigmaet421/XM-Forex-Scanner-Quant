import pandas as pd
import numpy as np


def detect_jumps(df, close_col="close", window=30, k=3.0):
    ret = df[close_col].astype(float).diff()
    sigma = ret.rolling(window).std()
    jump = (ret.abs() > k * sigma).astype(int).fillna(0)
    bars_since = jump.groupby((jump == 1).cumsum()).cumcount()
    return jump, bars_since


def add_jump_features(df, close_col="close", window=30, k=3.0):
    df = df.copy()
    df["jump_flag"], df["bars_since_jump"] = detect_jumps(df, close_col, window, k)
    return df

