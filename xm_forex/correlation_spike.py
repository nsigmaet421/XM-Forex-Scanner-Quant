import numpy as np
import pandas as pd


def rolling_correlation(returns_1, returns_2, window=60):
    """Rolling Pearson correlation between two return series."""
    s1 = pd.Series(returns_1)
    s2 = pd.Series(returns_2)
    return s1.rolling(window).corr(s2).to_numpy()


def correlation_spike(returns_1, returns_2, window=60, threshold=0.8):
    """Detect stress regime: correlation -> 1.
    Returns binary spike flag.
    """
    corr = rolling_correlation(returns_1, returns_2, window)
    spike = (np.abs(corr) > threshold).astype(int)
    return spike, corr
