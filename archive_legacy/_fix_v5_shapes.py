from pathlib import Path
p = Path("_test_poisson_sl_v5.py")
txt = p.read_text(encoding="utf-8")

old = """        rets = np.diff(closes[max(0, idx-60):idx]) / closes[max(0, idx-60):idx]"""
new = """        seg = closes[max(0, idx-60):idx]
        if len(seg) < 2:
            return row["p_poisson_long"] if direction == "long" else row["p_poisson_short"]
        rets = np.diff(seg) / seg[1:]"""

if old in txt:
    txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")
    print("[OK] fix shapes: np.diff / seg[1:] en lugar de seg")
else:
    print("[WARN] patron no encontrado")
