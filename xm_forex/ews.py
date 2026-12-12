import numpy as np


def rolling_ar1(series, window=60):
    """Rolling first-order autocorrelation (critical slowing down indicator)."""
    x = np.asarray(series, dtype=float)
    n = len(x)
    out = np.full(n, np.nan)
    for i in range(window, n):
        seg = x[i-window:i]
        if np.std(seg) < 1e-9:
            continue
        out[i] = np.corrcoef(seg[:-1], seg[1:])[0, 1]
    return out


def early_warning_signal(series, window=60, ar1_window=30):
    """EWS = product of standardized AR(1) and rolling variance.
    High value = proximity to critical transition.
    """
    x = np.asarray(series, dtype=float)
    ar1 = rolling_ar1(x, window=ar1_window)
    var = np.full(len(x), np.nan)
    for i in range(window, len(x)):
        var[i] = np.var(x[i-window:i])
    ar1_z = (ar1 - np.nanmean(ar1)) / (np.nanstd(ar1) + 1e-9)
    var_z = (var - np.nanmean(var)) / (np.nanstd(var) + 1e-9)
    return ar1_z * var_z
