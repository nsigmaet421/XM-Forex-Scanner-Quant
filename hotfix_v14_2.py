import py_compile
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. FIX BLOQUEANTE #1: Indentar correctamente el cuerpo del if dentro de main.py
p_main = ROOT / "main.py"
m_lines = p_main.read_text(encoding="utf-8").splitlines()
fixed_m = []
for i, line in enumerate(m_lines):
    fixed_m.append(line)
    if line.strip().startswith('if prob < float(CFG["strategy"].get("ml_min_prob"'):
        if i + 1 < len(m_lines) and m_lines[i + 1].lstrip().startswith('sig["blocks"].append'):
            # Asegurar 4 espacios extra respecto al if
            indent = len(line) - len(line.lstrip())
            m_lines[i + 1] = (" " * (indent + 4)) + m_lines[i + 1].lstrip()
p_main.write_text("\n".join(fixed_m) + "\n", encoding="utf-8")
py_compile.compile(str(p_main), doraise=True)
print("[FIX #1 OK] main.py indentado y compilado sin errores.")

# 2. FIX BLOQUEANTE #2: Restaurar y sincronizar Trailing ATR limpio en xm_forex/simulator.py (usando b y initial_risk_dist)
p_sim = ROOT / "xm_forex" / "simulator.py"
sim_txt = p_sim.read_text(encoding="utf-8")

# Revertir el parche roto de v14.1 en simulator.py
broken_buy = '''current_sl = max(current_sl, float(t["entry"]) + cost_dist)
                _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                if _tm > 0 and atr_now > 0:
                    current_sl = max(current_sl, float(bar["high"]) - _tm * atr_now)'''
clean_buy = '''current_sl = max(current_sl, float(t["entry"]) + cost_dist)
                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        if _tm > 0 and initial_risk_dist > 0:
                            current_sl = max(current_sl, float(b["high"]) - (_tm / 2.2) * initial_risk_dist)'''

broken_sell = '''current_sl = min(current_sl, float(t["entry"]) - cost_dist)
                _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                if _tm > 0 and atr_now > 0:
                    current_sl = min(current_sl, float(bar["low"]) + _tm * atr_now)'''
clean_sell = '''current_sl = min(current_sl, float(t["entry"]) - cost_dist)
                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        if _tm > 0 and initial_risk_dist > 0:
                            current_sl = min(current_sl, float(b["low"]) + (_tm / 2.2) * initial_risk_dist)'''

sim_txt = sim_txt.replace(broken_buy, clean_buy).replace(broken_sell, clean_sell)
p_sim.write_text(sim_txt, encoding="utf-8")
py_compile.compile(str(p_sim), doraise=True)
print("[FIX #2 OK] simulator.py compilado sin errores y con Trailing ATR sincronizado (usando variable b).")

# 3. FIX #3: Exponer sig["feats"] = feats en xm_forex/strategy.py (reemplazando return decide(pair, feats, cfg))
p_str = ROOT / "xm_forex" / "strategy.py"
st_txt = p_str.read_text(encoding="utf-8")
if 'out["feats"] = feats' not in st_txt:
    st_txt = st_txt.replace(
        "return decide(pair, feats, cfg)",
        'out = decide(pair, feats, cfg)\n    out["feats"] = feats\n    return out'
    )
    p_str.write_text(st_txt, encoding="utf-8")
py_compile.compile(str(p_str), doraise=True)
print("[FIX #3 OK] strategy.py expone out['feats'] = feats y compila limpio.")

# 4. FIX #4: Asegurar que kelly_risk_pct en risk.py exija >= 50 trades (limit=60)
p_risk = ROOT / "xm_forex" / "risk.py"
rk_txt = p_risk.read_text(encoding="utf-8")
rk_txt = rk_txt.replace("closed = db.closed_trades(limit=40)", "closed = db.closed_trades(limit=60)")
rk_txt = rk_txt.replace("if len(closed) < 15:", "if len(closed) < 50:")
p_risk.write_text(rk_txt, encoding="utf-8")
py_compile.compile(str(p_risk), doraise=True)
print("[FIX #4 OK] risk.py (kelly_risk_pct >= 50 trades) compilado limpio.")
