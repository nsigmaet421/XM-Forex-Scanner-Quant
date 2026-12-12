from pathlib import Path

p = Path("xm_forex/hft_stochastic.py")
txt = p.read_text(encoding="utf-8")

# 1. Importar mc_robust al inicio del archivo
old_import = "from .indicators import kalman_filter, hurst_exponent, perm_entropy"
new_import = ("from .indicators import kalman_filter, hurst_exponent, perm_entropy\n"
              "from .mc_robust import mc_first_passage, block_bootstrap_ci")
if "from .mc_robust import" not in txt:
    txt = txt.replace(old_import, new_import, 1)
    print("[OK] import mc_robust anadido")

# 2. Reemplazar la llamada al MC viejo por el nuevo
old_call = """        mc = monte_carlo_first_passage(
            price=float(last["close"]),
            drift_per_min=float(last["kalman_vel"]),
            sigma_per_min=float(last["sigma_15m"]),
            spread_price=spread_price,
            horizon_mins=h,
            n_paths=1000
        )"""
new_call = """        ret_series = np.log(sub["close"].astype(float) / sub["close"].astype(float).shift(1)).fillna(0.0).to_numpy(float)
        mc = mc_first_passage(
            returns=ret_series,
            price=float(last["close"]),
            spread_price=spread_price,
            horizon_mins=h,
            tp_mult=1.5, sl_mult=1.0,
            n_paths=2000, block=10,
            seed=42, mode="block",
            drift_override=None
        )
        if mc is None:
            continue"""
if old_call in txt:
    txt = txt.replace(old_call, new_call)
    print("[OK] train_and_score_horizons usa mc_first_passage robusto")
else:
    print("[WARN] patron de llamada MC no encontrado; revisa manualmente")

p.write_text(txt, encoding="utf-8")
import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] hft_stochastic.py compila")
