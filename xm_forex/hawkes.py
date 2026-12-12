# xm_forex/hawkes.py
# Proceso Puntual Auto-Excitado de Hawkes en M1 (100% aislado)
import numpy as np
import pandas as pd


def compute_hawkes_features(df_m1, decay_beta=0.25, exc_alpha=0.18, q_thresh=0.80, win_mu=120):
    d = df_m1.copy()
    vol_col = "tick_volume" if "tick_volume" in d.columns else ("volume" if "volume" in d.columns else None)
    if vol_col is None:
        d["hawkes_lambda"] = 1.0
        d["hawkes_ratio"] = 1.0
        d["hawkes_signed"] = 0.0
        return d

    tv = d[vol_col].astype(float).clip(lower=1.0).to_numpy()
    cl = d["close"].astype(float).to_numpy()
    op = d["open"].astype(float).to_numpy()
    n = len(tv)

    tv_s = pd.Series(tv)
    mu_arr = tv_s.rolling(win_mu).mean().shift(1).bfill().clip(lower=1.0).to_numpy()
    thresh_arr = tv_s.rolling(win_mu).quantile(q_thresh).shift(1).bfill().to_numpy()

    lam = np.zeros(n, dtype=float)
    signed_exc = np.zeros(n, dtype=float)
    exc = 0.0
    s_exc = 0.0
    decay = float(np.exp(-decay_beta))

    for i in range(n):
        exc *= decay
        s_exc *= decay
        lam[i] = mu_arr[i] + exc
        signed_exc[i] = s_exc
        if tv[i] > thresh_arr[i]:
            jump = exc_alpha * (tv[i] - thresh_arr[i])
            exc += jump
            direction = 1.0 if cl[i] >= op[i] else -1.0
            s_exc += direction * jump

    d["hawkes_lambda"] = lam
    d["hawkes_ratio"] = lam / np.maximum(1.0, mu_arr)
    d["hawkes_signed"] = signed_exc / np.maximum(1.0, mu_arr)
    return d
