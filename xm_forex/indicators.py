import numpy as np
import pandas as pd

def ema(s, n):
    return s.ewm(span=n, adjust=False).mean()

def rsi(close, n=14):
    d = close.diff()
    up = d.clip(lower=0.0)
    dn = (-d).clip(lower=0.0)
    ru = up.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rd = dn.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rs = ru / rd.replace(0.0, 1e-12)
    return 100 - 100 / (1 + rs)

def atr(df, n=14):
    pc = df["close"].shift()
    tr = pd.concat(
        [df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()],
        axis=1
    ).max(axis=1)
    return tr.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()

def adx(df, n=14):
    up = df["high"].diff()
    dn = -df["low"].diff()
    plus_dm = up.where((up > dn) & (up > 0), 0.0)
    minus_dm = dn.where((dn > up) & (dn > 0), 0.0)
    a = atr(df, n).replace(0.0, 1e-12)
    plus_di = 100.0 * (plus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean() / a)
    minus_di = 100.0 * (minus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean() / a)
    dx = (100.0 * (plus_di - minus_di).abs() / (plus_di + minus_di).replace(0.0, 1e-12))
    return dx.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()

def zscore(close, n=20):
    mean = close.rolling(n).mean()
    std = close.rolling(n).std(ddof=0).replace(0.0, 1e-12)
    return (close - mean) / std

def kalman_filter(close, q_rel=2e-4, r_rel=2e-3):
    y = close.to_numpy(dtype=float)
    n = len(y)
    pos = np.zeros(n, dtype=float)
    vel = np.zeros(n, dtype=float)
    if n == 0:
        return pd.Series(pos, index=close.index), pd.Series(vel, index=close.index)
    scale = max(1e-6, float(y[0]))
    q = (q_rel * scale) ** 2
    r = (r_rel * scale) ** 2
    x = np.array([y[0], 0.0], dtype=float)
    P = np.eye(2, dtype=float) * r
    F = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=float)
    H = np.array([[1.0, 0.0]], dtype=float)
    Q = np.array([[q, 0.0], [0.0, q]], dtype=float)
    R = np.array([[r]], dtype=float)
    I = np.eye(2, dtype=float)
    for t in range(n):
        if np.isnan(y[t]):
            pos[t], vel[t] = x[0], x[1]
            continue
        x_pred = F @ x
        P_pred = F @ P @ F.T + Q
        err = y[t] - (H @ x_pred)[0]
        S = (H @ P_pred @ H.T + R)[0, 0]
        K = (P_pred @ H.T)[:, 0] / max(1e-12, S)
        x = x_pred + K * err
        P = (I - np.outer(K, H)) @ P_pred
        pos[t], vel[t] = x[0], x[1]
    return pd.Series(pos, index=close.index), pd.Series(vel, index=close.index)

def ou_halflife(close, window=90):
    y = np.log(close.replace(0.0, np.nan)).to_numpy(dtype=float)
    n = len(y)
    hl = np.full(n, 999.0, dtype=float)
    for i in range(window, n):
        seg = y[i - window:i]
        if np.isnan(seg).any():
            continue
        dy = np.diff(seg)
        ylag = seg[:-1] - np.mean(seg[:-1])
        denom = np.dot(ylag, ylag)
        if denom > 1e-12:
            lam = np.dot(ylag, dy) / denom
            if lam < -1e-4:
                hl[i] = min(999.0, max(1.0, -np.log(2.0) / lam))
    return pd.Series(hl, index=close.index)

def trend(df, fast=20, slow=50):
    if len(df) < slow + 12:
        return "INDEFINIDO"
    ef = ema(df["close"], fast)
    es = ema(df["close"], slow)
    _, kvel = kalman_filter(df["close"])
    slope = es.iloc[-1] - es.iloc[-10]
    if ef.iloc[-1] > es.iloc[-1] and slope > 0 and kvel.iloc[-1] > 0:
        return "ALCISTA"
    if ef.iloc[-1] < es.iloc[-1] and slope < 0 and kvel.iloc[-1] < 0:
        return "BAJISTA"
    return "LATERAL"


def hurst_exponent(close, window=80):
    # Exponente de Hurst R/S (Rescaled Range) sobre retornos logaritmicos
    rets = np.log(close / close.shift(1)).to_numpy(dtype=float)
    n = len(rets)
    h_arr = np.full(n, 0.50, dtype=float)
    lags = [8, 16, 32, 64]
    log_lags = np.log(np.array(lags, dtype=float))
    for i in range(window + 1, n):
        seg = rets[i - window:i]
        if np.isnan(seg).any():
            continue
        rs_vals = []
        for lag in lags:
            sub = seg[-lag:]
            mean_s = np.mean(sub)
            dev = np.cumsum(sub - mean_s)
            r_range = np.max(dev) - np.min(dev)
            s_std = np.std(sub, ddof=1)
            rs_vals.append(max(1e-12, r_range / max(1e-12, s_std)))
        slope = np.polyfit(log_lags, np.log(rs_vals), 1)[0]
        h_arr[i] = min(0.95, max(0.05, slope))
    return pd.Series(h_arr, index=close.index)

def perm_entropy(close, window=30):
    y = close.to_numpy(dtype=float)
    n = len(y)
    ent = np.full(n, 0.80, dtype=float)
    max_e = np.log(6.0)
    for i in range(window, n):
        seg = y[i - window:i]
        counts = {}
        for j in range(len(seg) - 2):
            pat = tuple(np.argsort(seg[j:j+3]))
            counts[pat] = counts.get(pat, 0) + 1
        probs = np.array(list(counts.values()), dtype=float) / max(1, len(seg) - 2)
        ent[i] = -np.sum(probs * np.log(probs + 1e-12)) / max_e
    return pd.Series(ent, index=close.index)
