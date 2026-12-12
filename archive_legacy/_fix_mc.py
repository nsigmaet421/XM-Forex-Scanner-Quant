from pathlib import Path

# ===== FIX 1: step_mu = 0 (no extrapolar drift pasado) =====
p = Path("xm_forex/mc_robust.py")
txt = p.read_text(encoding="utf-8")

old_mu = '''    mu_recent = float(np.mean(r[-min(60, len(r)):]))
    step_mu = float(np.clip(mu_recent, -0.35 * sd, 0.35 * sd))'''

new_mu = '''    # FIX: drift futuro esperado = 0 en random walk.
    # El drift pasado NO se extrapola; solo se permite un drift minimo
    # si viene de un modelo predictivo externo (via kwarg drift_override).
    step_mu = float(drift_override) if drift_override is not None else 0.0'''

txt = txt.replace(old_mu, new_mu)

# Anadir kwarg drift_override a la firma
old_sig = '''def mc_first_passage(returns, price, spread_price, horizon_mins=10,
                     tp_mult=1.35, sl_mult=1.15, n_paths=2000, block=10,
                     seed=42, mode="block"):'''
new_sig = '''def mc_first_passage(returns, price, spread_price, horizon_mins=10,
                     tp_mult=1.35, sl_mult=1.15, n_paths=2000, block=10,
                     seed=42, mode="block", drift_override=None):'''
txt = txt.replace(old_sig, new_sig)

# FIX 2: separar TP/SL netos del spread
old_tp = '''    diff_scale = sd * np.sqrt(float(horizon_mins))
    tp_dist = max(spread_price * 0.60, tp_mult * diff_scale)
    sl_dist = max(spread_price * 0.60, sl_mult * diff_scale)'''
new_tp = '''    diff_scale = sd * np.sqrt(float(horizon_mins))
    # TP/SL son NETOS. El movimiento de mercado necesario para tocar TP
    # es tp_dist + spread (el spread se paga al entrar). Para SL es
    # sl_dist - spread (el spread ya esta cubierto por la perdida).
    tp_net = tp_mult * diff_scale
    sl_net = sl_mult * diff_scale
    tp_dist_market = tp_net + spread_price   # movimiento de mercado para TP
    sl_dist_market = max(0.0001, sl_net - spread_price)  # movimiento para SL'''
txt = txt.replace(old_tp, new_tp)

# Reemplazar comparaciones en el loop
old_loop = '''    cum = np.cumsum(shocks, axis=1) - float(spread_price)
    wins, losses, net_pts = 0, 0, []
    for p in cum:
        hit_tp = np.where(p >= tp_dist)[0]
        hit_sl = np.where(p <= -sl_dist)[0]'''
new_loop = '''    cum = np.cumsum(shocks, axis=1)  # retorno de mercado puro, sin restar spread
    wins, losses, net_pts = 0, 0, []
    for p in cum:
        hit_tp = np.where(p >= tp_dist_market)[0]
        hit_sl = np.where(p <= -sl_dist_market)[0]'''
txt = txt.replace(old_loop, new_loop)

# net_pts usa valores netos (descontando spread)
old_net = '''        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_dist)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_dist)
        else:
            net_pts.append(float(p[-1]))'''
new_net = '''        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_net)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_net)
        else:
            net_pts.append(float(p[-1]) - spread_price)'''
txt = txt.replace(old_net, new_net)

# spread_to_tp_pct ahora es spread / (tp_net + spread)
old_pct = '''        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_dist) * 100.0),'''
new_pct = '''        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_net + spread_price) * 100.0),'''
txt = txt.replace(old_pct, new_pct)

p.write_text(txt, encoding="utf-8")
print("[FIX OK] mc_robust.py: drift=0 por defecto, TP/SL netos de spread")

import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] compila")
