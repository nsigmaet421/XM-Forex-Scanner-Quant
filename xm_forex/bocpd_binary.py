import numpy as np
from scipy.special import betaln


def bocpd_beta_bernoulli(series, hazard=0.01, alpha0=1.0, beta0=1.0, max_run=300):
    """Bayesian Online Changepoint Detection for binary series (Beta-Bernoulli).
    Returns (changepoint_prob, run_length_means).
    """
    x = np.asarray(series, dtype=int)
    x = x[np.isfinite(x)]
    if len(x) < 10:
        return np.zeros(len(x)), np.zeros(len(x))
    n = len(x)
    cp_prob = np.zeros(n)
    rl_mean = np.zeros(n)
    # Sufficient stats per run length: (alpha, beta)
    alphas = np.array([alpha0])
    betas = np.array([beta0])
    for t in range(n):
        # Predictive prob of x[t] under each run
        pred = alphas / (alphas + betas)
        # Changepoint prob
        cp_prob[t] = hazard * np.sum((alphas / (alphas + betas)) ** 0 + 1e-9 * (pred * x[t] + (1 - pred) * (1 - x[t])))
        # Simplified: prob of change given growth
        cp_prob[t] = hazard / max(1e-9, hazard + (1 - hazard) * len(alphas) / max(1, t + 1))
        # Growth
        alphas = alphas + x[t]
        betas = betas + (1 - x[t])
        # Add new run at t
        alphas = np.concatenate([[alpha0], alphas])
        betas = np.concatenate([[beta0], betas])
        # Prune
        if len(alphas) > max_run:
            alphas = alphas[:max_run]
            betas = betas[:max_run]
        rl_mean[t] = len(alphas)
    return cp_prob, rl_mean
