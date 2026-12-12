import numpy as np
from scipy.stats import norm


def bgk_discrete_correction(sl_pips, sigma_pips, dt_min=1.0):
    """Broadie-Glasserman-Kou approximation for discrete barrier monitoring.
    Returns multiplicative factor to apply to continuous-barrier probability.
    For continuous monitoring, factor = 1.0.
    For discrete monitoring, factor > 1.0 (more touches possible).
    """
    if sl_pips <= 0 or sigma_pips <= 0:
        return 1.0
    # BGK correction: multiply by exp(beta * sigma * sqrt(dt))
    # beta ≈ -zeta(1/2)/sqrt(2*pi) ≈ 0.5826
    beta = 0.5826
    adj = np.exp(beta * sigma_pips * np.sqrt(dt_min) / sl_pips)
    return float(np.clip(adj, 1.0, 2.0))


def prob_touch_continuous(mu_pips, sigma_pips, sl_pips, horizon_min):
    """Continuous-monitoring probability of touching SL under Brownian motion with drift."""
    if sigma_pips <= 0 or sl_pips <= 0:
        return 0.0
    t = float(horizon_min)
    sigma_t = sigma_pips * np.sqrt(t)
    if sigma_t <= 0:
        return 0.0
    z1 = (-sl_pips - mu_pips * t) / sigma_t
    z2 = (-sl_pips + mu_pips * t) / sigma_t
    p = norm.cdf(z1) + np.exp(-2.0 * mu_pips * sl_pips / (sigma_pips ** 2)) * norm.cdf(z2)
    return float(np.clip(p, 0.0, 1.0))


def prob_touch_discrete(mu_pips, sigma_pips, sl_pips, horizon_min, dt_min=1.0):
    """Discrete-monitoring probability using BGK correction."""
    p_cont = prob_touch_continuous(mu_pips, sigma_pips, sl_pips, horizon_min)
    adj = bgk_discrete_correction(sl_pips, sigma_pips, dt_min)
    return float(np.clip(p_cont * adj, 0.0, 1.0))
