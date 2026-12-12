import numpy as np


def page_hinkley(series, delta=0.005, threshold=0.05, direction="increase"):
    """Page-Hinkley detector for change in mean.
    Returns list of change-point indices.
    """
    x = np.asarray(series, dtype=float)
    x = x[np.isfinite(x)]
    if len(x) < 30:
        return []
    if direction == "increase":
        s = x
    else:
        s = -x
    mean_t = np.cumsum(s) / np.arange(1, len(s) + 1)
    m_t = s - mean_t - delta
    M_t = np.cumsum(m_t)
    M_min = np.minimum.accumulate(M_t)
    ph_stat = M_t - M_min
    changes = []
    last = -1
    for i in range(len(ph_stat)):
        if ph_stat[i] > threshold and i - last > 30:
            changes.append(int(i))
            last = i
    return changes


def cusum(series, threshold=5.0, drift=0.5):
    """Two-sided CUSUM for change detection."""
    x = np.asarray(series, dtype=float)
    x = x[np.isfinite(x)]
    if len(x) < 30:
        return []
    mu = np.mean(x[:30])
    s_pos = 0.0
    s_neg = 0.0
    changes = []
    last = -1
    for i in range(len(x)):
        s_pos = max(0.0, s_pos + (x[i] - mu) - drift)
        s_neg = max(0.0, s_neg - (x[i] - mu) - drift)
        if (s_pos > threshold or s_neg > threshold) and i - last > 30:
            changes.append(int(i))
            last = i
            s_pos = 0.0
            s_neg = 0.0
    return changes
