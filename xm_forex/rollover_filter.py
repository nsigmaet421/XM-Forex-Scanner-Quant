import pandas as pd
import numpy as np


def is_rollover_window(dt_utc, start_utc_h=21, start_utc_m=50, end_utc_h=22, end_utc_m=20):
    h, m = dt_utc.hour, dt_utc.minute
    start = start_utc_h * 60 + start_utc_m
    end = end_utc_h * 60 + end_utc_m
    now = h * 60 + m
    return start <= now <= end


def filter_rollover(df, datetime_col="datetime", **kwargs):
    if datetime_col not in df.columns:
        return df, {"excluded": 0}
    dt = pd.to_datetime(df[datetime_col], utc=True)
    mask = dt.apply(lambda x: is_rollover_window(x, **kwargs))
    return df[~mask].reset_index(drop=True), {"excluded": int(mask.sum()), "total": len(df)}

