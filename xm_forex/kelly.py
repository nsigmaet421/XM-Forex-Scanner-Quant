import numpy as np
from scipy.stats import beta as beta_dist


def kelly_bayesian(win_rate_prior_alpha, win_rate_prior_beta, wins, losses, payoff_ratio=1.5, kelly_fraction=0.25):
    """Bayesian Kelly with Beta posterior.
    Returns recommended fraction of capital.
    """
    if wins + losses < 10:
        return 0.0
    a_post = win_rate_prior_alpha + wins
    b_post = win_rate_prior_beta + losses
    p_mean = a_post / (a_post + b_post)
    p_lower = beta_dist.ppf(0.05, a_post, b_post)  # 5% lower bound
    # Kelly on lower bound (conservative)
    p = p_lower
    b = payoff_ratio
    f_star = (p * b - (1.0 - p)) / b
    if f_star <= 0:
        return 0.0
    return float(np.clip(f_star * kelly_fraction, 0.0, 0.05))


def kelly_robust_drawdown(win_rate, payoff_ratio, target_dd=0.10, kelly_fraction=0.25):
    """Kelly with drawdown constraint (simplified).
    Reduces fraction when target drawdown is tight.
    """
    if win_rate <= 0.5 or payoff_ratio <= 1.0:
        return 0.0
    b = payoff_ratio
    p = win_rate
    f_star = (p * b - (1.0 - p)) / b
    if f_star <= 0:
        return 0.0
    # Drawdown constraint: f <= target_dd / (max_loss_per_trade_ratio)
    # Simplified: max drawdown in a losing streak of 5 trades
    f_max_dd = target_dd / 5.0
    return float(np.clip(min(f_star * kelly_fraction, f_max_dd), 0.0, 0.05))
