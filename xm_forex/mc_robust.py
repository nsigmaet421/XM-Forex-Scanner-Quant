"""Monte Carlo robusto: Block Bootstrap + Student-t calibrada."""
import numpy as np
from scipy import stats


def estimate_t_nu(returns):
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < 50:
        return 3.0
    try:
        nu, loc, scale = stats.t.fit(r, floc=0.0)
        if not np.isfinite(nu) or nu <= 2.0:
            return 3.0
        return float(np.clip(nu, 2.5, 8.0))
    except Exception:
        return 3.0


def block_bootstrap_indices(n, block, rng, n_source=None):
    if n_source is None:
        n_source = n
    if block < 1:
        block = 1
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, max(1, n_source - block), size=n_blocks)
    idx = np.concatenate([np.arange(s, s + block) for s in starts])[:n]
    return idx


def block_bootstrap_ci(pnls, block=10, n_boot=2000, seed=42):
    rng = np.random.default_rng(seed)
    arr = np.asarray(pnls, dtype=float)
    arr = arr[np.isfinite(arr)]
    n = len(arr)
    if n < block * 2:
        return None
    n_blocks = max(1, n // block)
    pfs, exps = [], []
    for _ in range(n_boot):
        idx = rng.integers(0, n - block, size=n_blocks)
        sample = np.concatenate([arr[i:i + block] for i in idx])
        gp = sample[sample > 0].sum()
        gl = -sample[sample < 0].sum()
        if gl > 0:
            pfs.append(gp / gl)
        exps.append(sample.mean())
    if not pfs:
        return None
    return {
        "pf_lo": float(np.percentile(pfs, 2.5)),
        "pf_hi": float(np.percentile(pfs, 97.5)),
        "exp_lo": float(np.percentile(exps, 2.5)),
        "exp_hi": float(np.percentile(exps, 97.5)),
    }


def mc_first_passage(returns, price, spread_price, horizon_mins=10,
                     tp_mult=1.35, sl_mult=1.15, n_paths=2000, block=10,
                     seed=42, mode="block", drift_override=None):
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < block * 2:
        return None
    rng = np.random.default_rng(seed)
    sd = float(np.std(r, ddof=1))
    if sd <= 0:
        return None
    # FIX: drift futuro esperado = 0 en random walk.
    # El drift pasado NO se extrapola; solo se permite un drift minimo
    # si viene de un modelo predictivo externo (via kwarg drift_override).
    step_mu = float(drift_override) if drift_override is not None else 0.0
    diff_scale = sd * np.sqrt(float(horizon_mins))
    # TP/SL son NETOS. El movimiento de mercado necesario para tocar TP
    # es tp_dist + spread (el spread se paga al entrar). Para SL es
    # sl_dist - spread (el spread ya esta cubierto por la perdida).
    tp_net = tp_mult * diff_scale
    sl_net = sl_mult * diff_scale
    tp_dist_market = tp_net + spread_price   # movimiento de mercado para TP
    sl_dist_market = max(0.0001, sl_net - spread_price)  # movimiento para SL

    if mode == "gaussian":
        shocks = rng.normal(loc=step_mu, scale=sd, size=(n_paths, horizon_mins))
    elif mode == "student_t":
        nu = estimate_t_nu(r)
        raw = rng.standard_t(nu, size=(n_paths, horizon_mins))
        shocks = raw * (sd / np.sqrt(nu / (nu - 2.0))) + step_mu
    else:
        block_eff = min(block, horizon_mins) if horizon_mins < block else block
        block_eff = max(1, block_eff)
        paths = np.zeros((n_paths, horizon_mins))
        for i in range(n_paths):
            idx = block_bootstrap_indices(horizon_mins, block_eff, rng, n_source=len(r))
            paths[i] = r[idx]
        shocks = paths.copy()
        if step_mu != 0.0:
            shocks = shocks + step_mu

    cum = np.cumsum(shocks, axis=1)  # retorno de mercado puro, sin restar spread
    wins, losses, net_pts = 0, 0, []
    for p in cum:
        hit_tp = np.where(p >= tp_dist_market)[0]
        hit_sl = np.where(p <= -sl_dist_market)[0]
        t_tp = hit_tp[0] if len(hit_tp) else 10**9
        t_sl = hit_sl[0] if len(hit_sl) else 10**9
        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_net)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_net)
        else:
            net_pts.append(float(p[-1]) - spread_price)
    arr = np.array(net_pts, dtype=float)
    gp = arr[arr > 0].sum()
    gl = -arr[arr < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    n_green = int(np.sum(arr > 0))
    n_red = int(np.sum(arr < 0))
    return {
        "horizon_mins": int(horizon_mins),
        "prob_tp_pct": float(wins / n_paths * 100.0),
        "prob_sl_pct": float(losses / n_paths * 100.0),
        "prob_green_pct": float(n_green / n_paths * 100.0),
        "prob_red_pct": float(n_red / n_paths * 100.0),
        "prob_win_pct": float(wins / n_paths * 100.0),
        "prob_loss_pct": float(losses / n_paths * 100.0),
        "expected_pts": float(arr.mean()),
        "mc_pf": pf,
        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_net + spread_price) * 100.0),
        "mode": mode,
    }
