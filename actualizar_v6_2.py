import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Agregar confirmacion de vela en decide.py, strategy.py y backtest.py
p_dec = ROOT / "xm_forex" / "decide.py"
dec = p_dec.read_text(encoding="utf-8")
if "vela_confirmada" not in dec:
    old_dist = '''    dist = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    if -0.5 <= dist <= 1.5:
        score += 20
        reasons.append("Retroceso a EMA20 (" + format(dist, ".2f") + " ATR)")
    else:
        out["blocks"].append("lejos de EMA20 (" + format(dist, ".2f") + " ATR)")'''
    new_dist = '''    o_px = float(feats.get("open", c))
    vela_ok = (c > o_px and c > e20) if direction == "BUY" else (c < o_px and c < e20)
    if not vela_ok:
        out["blocks"].append("vela sin confirmacion de giro sobre EMA20")
        out["score"] = score
        out["reasons"] = reasons
        return out

    dist = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    if 0.0 <= dist <= 1.5:
        score += 20
        reasons.append("Vela confirmada sobre EMA20 (" + format(dist, ".2f") + " ATR)")
    else:
        out["blocks"].append("lejos de EMA20 (" + format(dist, ".2f") + " ATR)")'''
    p_dec.write_text(dec.replace(old_dist, new_dist), encoding="utf-8")

p_str = ROOT / "xm_forex" / "strategy.py"
st = p_str.read_text(encoding="utf-8")
if '"open":' not in st:
    st = st.replace('"close": float(df_fast["close"].iloc[-1]),', '"open": float(df_fast["open"].iloc[-1]),\n        "close": float(df_fast["close"].iloc[-1]),')
    p_str.write_text(st, encoding="utf-8")

p_bt = ROOT / "xm_forex" / "backtest.py"
bt = p_bt.read_text(encoding="utf-8")
if '"open":' not in bt:
    bt = bt.replace('"close": float(close),', '"open": float(row["open"]),\n            "close": float(close),')
    bt = bt.replace('"close": float(row["close"]),', '"open": float(row["open"]),\n                "close": float(row["close"]),')
    p_bt.write_text(bt, encoding="utf-8")

# 2. Probar modo corto_plazo (1h / 4h) con 5 pares mayores
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["mode"] = "corto_plazo"
cfg["market"]["pairs"] = ["EUR/USD", "GBP/USD", "USD/JPY", "USD/CAD", "AUD/USD"]
cfg["risk"]["max_open_positions"] = 3
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("OK Confirmacion de vela aplicada + modo corto_plazo activado.")
