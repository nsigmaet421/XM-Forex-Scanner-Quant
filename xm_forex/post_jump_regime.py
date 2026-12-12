import pandas as pd
import numpy as np


def post_jump_vol_ratio(df, jump_flag_col="jump_flag", close_col="close", n_bars=10):
    ret = df[close_col].astype(float).diff()
    vol_after = ret.rolling(n_bars).std()
    vol_before = ret.shift(n_bars).rolling(n_bars).std()
    ratio = (vol_after / vol_before.replace(0, np.nan)).fillna(1.0)
    return ratio


def add_post_jump_features(df, jump_flag_col="jump_flag", close_col="close", n_bars=10):
    df = df.copy()
    df["post_jump_vol_ratio"] = post_jump_vol_ratio(df, jump_flag_col, close_col, n_bars)
    return df

