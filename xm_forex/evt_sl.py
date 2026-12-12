import numpy as np
from scipy.stats import genpareto


def fit_pot_gpd(mae_pips, threshold_pct=90):
    """Fit Generalized Pareto Distribution to the upper tail of MAE.
    Returns (shape xi, scale sigma, threshold u, expected_shortfall_at_sl).
    """
    mae = np.asarray(mae_pips, dtype=float)
    mae = mae[np.isfinite(mae) & (mae > 0)]
    if len(mae) < 100:
        return None
    u = float(np.percentile(mae, threshold_pct))
    exceedances = mae[mae > u] - u
    if len(exceedances) < 30:
        return None
    try:
        xi, loc, sigma = genpareto.fit(exceedances, floc=0)
    except Exception:
        return None
    return {"xi": float(xi), "sigma": float(sigma), "u": u, "n_exceed": int(len(exceedances))}


def expected_shortfall(pot, sl_pips):
    """Expected Shortfall (mean of exceedances above SL) using GPD."""
    if pot is None:
        return float(sl_pips)
    xi = pot["xi"]
    sigma = pot["sigma"]
    u = pot["u"]
    if sl_pips <= u:
        return float(sl_pips)
    if xi >= 1:
        return float(sl_pips) * 2.0
    es = sl_pips + (sigma + xi * (sl_pips - u)) / (1.0 - xi)
    return float(es)


def evt_calibrated_sl(mae_pips, target_p_touch=0.30):
    """Calibrate SL such that P(MAE > SL) = target_p_touch using empirical quantile."""
    mae = np.asarray(mae_pips, dtype=float)
    mae = mae[np.isfinite(mae) & (mae > 0)]
    if len(mae) < 100:
        return float(target_p_touch)
    q = 1.0 - float(target_p_touch)
    return float(np.quantile(mae, q))
