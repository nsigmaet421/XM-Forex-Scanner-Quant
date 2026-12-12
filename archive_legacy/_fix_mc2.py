from pathlib import Path

p = Path("xm_forex/mc_robust.py")
txt = p.read_text(encoding="utf-8")

old = '''    else:
        paths = np.zeros((n_paths, horizon_mins))
        for i in range(n_paths):
            idx = block_bootstrap_indices(horizon_mins, block, rng)
            paths[i] = r[idx]
        paths = paths - paths.mean(axis=1, keepdims=True) + step_mu
        shocks = paths'''

new = '''    else:
        block_eff = min(block, horizon_mins) if horizon_mins < block else block
        block_eff = max(1, block_eff)
        paths = np.zeros((n_paths, horizon_mins))
        for i in range(n_paths):
            idx = block_bootstrap_indices(horizon_mins, block_eff, rng)
            paths[i] = r[idx]
        shocks = paths.copy()
        if step_mu != 0.0:
            shocks = shocks + step_mu'''

if old not in txt:
    print("[ERROR] no se encontro el bloque a reemplazar")
else:
    txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")
    print("[FIX OK] block bootstrap sin centering, drift solo si step_mu != 0")

import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] compila")
