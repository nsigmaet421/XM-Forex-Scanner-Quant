import numpy as np
from scipy.optimize import minimize
from scipy.special import expit


def _logit(p):
    p = np.clip(p, 1e-6, 1.0 - 1e-6)
    return np.log(p / (1.0 - p))


def fit_beta_calibration(p_raw, y_true):
    """Beta calibration (Kull et al. 2017).
    p_cal = sigmoid(a * log(p) - b * log(1-p) + c)
    Returns fitted params (a, b, c).
    """
    p_raw = np.clip(np.asarray(p_raw, dtype=float), 1e-6, 1.0 - 1e-6)
    y_true = np.asarray(y_true, dtype=float)
    log_p = np.log(p_raw)
    log_1mp = np.log(1.0 - p_raw)

    def nll(params):
        a, b, c = params
        z = a * log_p - b * log_1mp + c
        p = expit(z)
        p = np.clip(p, 1e-9, 1.0 - 1e-9)
        return -np.mean(y_true * np.log(p) + (1.0 - y_true) * np.log(1.0 - p))

    best = None
    for init in ([1.0, 1.0, 0.0], [1.0, 1.0, 1.0], [0.5, 0.5, 0.0]):
        try:
            res = minimize(nll, init, method="Nelder-Mead", options={"maxiter": 1000})
            if best is None or res.fun < best.fun:
                best = res
        except Exception:
            continue
    if best is None:
        return (1.0, 1.0, 0.0)
    return tuple(best.x)


def apply_beta_calibration(p_raw, params):
    a, b, c = params
    p_raw = np.clip(np.asarray(p_raw, dtype=float), 1e-6, 1.0 - 1e-6)
    z = a * np.log(p_raw) - b * np.log(1.0 - p_raw) + c
    return expit(z)
