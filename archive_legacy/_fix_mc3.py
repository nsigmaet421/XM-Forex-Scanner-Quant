from pathlib import Path

p = Path("xm_forex/mc_robust.py")
txt = p.read_text(encoding="utf-8")

# FIX 1: block_bootstrap_indices con n_source separado
old_fn = '''def block_bootstrap_indices(n, block, rng):
    if block < 1:
        block = 1
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, max(1, n - block), size=n_blocks)
    idx = np.concatenate([np.arange(s, s + block) for s in starts])[:n]
    return idx'''

new_fn = '''def block_bootstrap_indices(n, block, rng, n_source=None):
    if n_source is None:
        n_source = n
    if block < 1:
        block = 1
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, max(1, n_source - block), size=n_blocks)
    idx = np.concatenate([np.arange(s, s + block) for s in starts])[:n]
    return idx'''

txt = txt.replace(old_fn, new_fn)

# FIX 2: pasar len(r) como n_source al block bootstrap
old_call = '''            idx = block_bootstrap_indices(horizon_mins, block_eff, rng)'''
new_call = '''            idx = block_bootstrap_indices(horizon_mins, block_eff, rng, n_source=len(r))'''
txt = txt.replace(old_call, new_call)

# FIX 3: metricas coherentes
old_metrics = '''    arr = np.array(net_pts, dtype=float)
    gp = arr[arr > 0].sum()
    gl = -arr[arr < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    return {
        "horizon_mins": int(horizon_mins),
        "prob_win_pct": float(wins / n_paths * 100.0),
        "prob_loss_pct": float(losses / n_paths * 100.0),
        "expected_pts": float(arr.mean()),
        "mc_pf": pf,'''

new_metrics = '''    arr = np.array(net_pts, dtype=float)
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
        "mc_pf": pf,'''

txt = txt.replace(old_metrics, new_metrics)

p.write_text(txt, encoding="utf-8")
print("[FIX OK] block_bootstrap usa len(r) como n_source; metricas separadas TP/SL/green/red")

import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] compila")
