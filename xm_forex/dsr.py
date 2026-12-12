import numpy as np
from scipy.stats import norm


def deflated_sharpe(observed_sr, trial_sharpes, n_samples, skew=0.0, kurt=3.0):
    trials = np.asarray([s for s in trial_sharpes if np.isfinite(s)], dtype=float)
    n_trials = len(trials)
    if n_trials < 2:
        return {"dsr": 1.0 if observed_sr > 0 else 0.0, "n_trials": n_trials, "e_max": 0.0}
    gamma = 0.5772156649
    e_max = (1.0 - gamma) * norm.ppf(1.0 - 1.0 / n_trials) + gamma * norm.ppf(1.0 - 1.0 / (n_trials * np.e))
    trial_std = float(np.std(trials, ddof=1)) if n_trials > 1 else 0.0
    se2 = (1.0 - skew * observed_sr + (kurt - 1.0) / 4.0 * observed_sr ** 2) / max(1, n_samples - 1)
    se = np.sqrt(max(1e-12, se2))
    threshold = e_max * trial_std
    dsr = float(norm.cdf((observed_sr - threshold) / se))
    return {"dsr": dsr, "n_trials": n_trials, "e_max": float(e_max), "threshold_sharpe": float(threshold), "se": float(se)}

