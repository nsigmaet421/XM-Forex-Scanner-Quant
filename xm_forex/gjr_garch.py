import numpy as np


def fit_gjr_garch_simple(returns, p=1, o=1, q=1, n_iter=200):
    """Simplified GJR-GARCH(1,1,1) via grid search.
    sigma2_t = omega + alpha*eps^2_{t-1} + gamma*eps^2_{t-1}*I(eps<0) + beta*sigma2_{t-1}
    """
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < 50:
        return None
    var0 = np.var(r)
    best = None
    for alpha in [0.02, 0.05, 0.08, 0.12]:
        for gamma in [0.02, 0.05, 0.10, 0.15]:
            for beta in [0.80, 0.85, 0.90, 0.93]:
                omega = var0 * (1.0 - alpha - gamma / 2.0 - beta)
                if omega <= 0:
                    continue
                sigma2 = np.zeros(len(r))
                sigma2[0] = var0
                for t in range(1, len(r)):
                    eps_prev = r[t-1]
                    indicator = 1.0 if eps_prev < 0 else 0.0
                    sigma2[t] = omega + alpha * eps_prev**2 + gamma * eps_prev**2 * indicator + beta * sigma2[t-1]
                sigma2 = np.clip(sigma2, 1e-12, None)
                nll = 0.5 * np.sum(np.log(sigma2) + r**2 / sigma2)
                if best is None or nll < best["nll"]:
                    best = {"nll": float(nll), "alpha": alpha, "gamma": gamma, "beta": beta, "omega": float(omega)}
    return best


def gjr_volatility_forecast(returns, params, horizon=1):
    r = np.asarray(returns, dtype=float)
    var0 = np.var(r)
    sigma2 = var0
    for t in range(1, len(r)):
        eps_prev = r[t-1]
        indicator = 1.0 if eps_prev < 0 else 0.0
        sigma2 = params["omega"] + params["alpha"] * eps_prev**2 + params["gamma"] * eps_prev**2 * indicator + params["beta"] * sigma2
    # Multi-step forecast
    persistence = params["alpha"] + params["gamma"] / 2.0 + params["beta"]
    long_run = params["omega"] / max(1e-9, 1.0 - persistence)
    fc = long_run + (sigma2 - long_run) * persistence ** horizon
    return float(np.sqrt(max(fc, 1e-12)))
