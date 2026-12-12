import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. FIX CRITICO #1: Restaurar kelly_risk_pct en xm_forex/risk.py (con minimo 50 trades)
p_risk = ROOT / "xm_forex" / "risk.py"
rk = p_risk.read_text(encoding="utf-8")
if "def kelly_risk_pct(" not in rk:
    kelly_fn = '''

def kelly_risk_pct(default_pct=1.0):
    from . import db
    closed = db.closed_trades(limit=60)
    if len(closed) < 50:
        return float(default_pct)
    pnls = [float(t.get("pnl_mxn") or 0.0) for t in closed]
    wins = [x for x in pnls if x > 0]
    losses = [-x for x in pnls if x < 0]
    if not wins or not losses:
        return float(default_pct)
    p = len(wins) / len(pnls)
    b = (sum(wins) / len(wins)) / (sum(losses) / len(losses))
    kelly = max(0.0, p - ((1.0 - p) / b))
    frac_kelly_pct = (kelly * 0.25) * 100.0
    return max(0.5, min(1.5, frac_kelly_pct))
'''
    p_risk.write_text(rk + kelly_fn, encoding="utf-8")
    print("[FIX #1 OK] kelly_risk_pct restaurada en xm_forex/risk.py (con filtro >= 50 trades).")

# 2. FIX CRITICO #2: Manejar prob is None de forma segura en main.py (cualquier umbral 0.44 o 0.48)
p_main = ROOT / "main.py"
m = p_main.read_text(encoding="utf-8")
pattern_ml = re.compile(
    r'prob = predict_win_prob\(None, extract_ml_features\([^\n]+\)\)\s+'
    r'sig\["reasons"\]\.append\("ML_prob=" \+ format\(prob \* 100\.0, "\.1f"\) \+ "%"\)\s+'
    r'if prob < float\(CFG\["strategy"\]\.get\("ml_min_prob", [0-9.]+\)\):'
)
replacement_ml = '''prob = predict_win_prob(None, extract_ml_features(sig.get("feats") or sig, sig["direction"]))
            if prob is None:
                sig["blocks"].append("ML activo sin modelo entrenado")
            else:
                sig["reasons"].append("ML_prob=" + format(prob * 100.0, ".1f") + "%")
                if prob < float(CFG["strategy"].get("ml_min_prob", 0.48)):'''
m_new, cnt = pattern_ml.subn(replacement_ml, m)
if cnt > 0:
    p_main.write_text(m_new, encoding="utf-8")
    print("[FIX #2 OK] main.py ahora protege prob is None (0 riesgo de TypeError).")
else:
    print("[INFO #2] Revisa manualmente bloque ML en main.py si ya estaba parchado.")

# 3. FIX #3: Exponer sig["feats"] = feats en xm_forex/strategy.py
p_str = ROOT / "xm_forex" / "strategy.py"
st = p_str.read_text(encoding="utf-8")
if 'out["feats"] = feats' not in st and "out = decide(pair, feats, cfg)" in st:
    st = st.replace("out = decide(pair, feats, cfg)", 'out = decide(pair, feats, cfg)\n    out["feats"] = feats')
    p_str.write_text(st, encoding="utf-8")
    print("[FIX #3 OK] strategy.py ahora expone out['feats'] = feats.")

# 4. FIX #4: Sincronizar Trailing ATR 2.0x en xm_forex/simulator.py
p_sim = ROOT / "xm_forex" / "simulator.py"
sim = p_sim.read_text(encoding="utf-8")
if "trailing_atr_mult" not in sim:
    # Agregar trailing ATR dinamico dentro de manage_open tanto para BUY como para SELL
    sim = sim.replace(
        'current_sl = float(t["entry"]) + cost_dist',
        'current_sl = max(current_sl, float(t["entry"]) + cost_dist)\n                _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))\n                if _tm > 0 and atr_now > 0:\n                    current_sl = max(current_sl, float(bar["high"]) - _tm * atr_now)'
    )
    sim = sim.replace(
        'current_sl = float(t["entry"]) - cost_dist',
        'current_sl = min(current_sl, float(t["entry"]) - cost_dist)\n                _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))\n                if _tm > 0 and atr_now > 0:\n                    current_sl = min(current_sl, float(bar["low"]) + _tm * atr_now)'
    )
    p_sim.write_text(sim, encoding="utf-8")
    print("[FIX #4 OK] simulator.py sincronizado con Trailing ATR 2.0x (BUY y SELL).")
