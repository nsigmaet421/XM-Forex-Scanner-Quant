import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Revertir confirmacion tardia en decide.py (volver al pullback de v6.1)
p_dec = ROOT / "xm_forex" / "decide.py"
dec = p_dec.read_text(encoding="utf-8")
bad_block = '''    o_px = float(feats.get("open", c))
    vela_ok = (c > o_px and c > e20) if direction == "BUY" else (c < o_px and c < e20)
    if not vela_ok:
        out["blocks"].append("vela sin confirmacion de giro sobre EMA20")
        out["score"] = score
        out["reasons"] = reasons
        return out

    dist = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    if 0.0 <= dist <= 1.5:
        score += 20
        reasons.append("Vela confirmada sobre EMA20 (" + format(dist, ".2f") + " ATR)")'''

good_block = '''    dist = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    if -0.5 <= dist <= 1.5:
        score += 20
        reasons.append("Retroceso a EMA20 (" + format(dist, ".2f") + " ATR)")'''

if bad_block in dec:
    p_dec.write_text(dec.replace(bad_block, good_block), encoding="utf-8")

# 2. Ajustar Break-Even a 1.5x RR (deja respirar el trade antes de mover SL) y ADX >= 25
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["mode"] = "mediano_plazo"
cfg["risk"]["breakeven_trigger_rr"] = 1.5
cfg["strategy"]["min_adx"] = 25.0
cfg["profiles"]["mediano_plazo"]["strategy"]["tp_rr"] = 2.2
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("OK Base v6.1 restaurada + Break-Even 1.5x + ADX 25.")
