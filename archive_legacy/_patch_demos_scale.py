from pathlib import Path
p = Path("main.py")
txt = p.read_text(encoding="utf-8")

old = 'b_path, b_lot = export_order_to_mt5(sig, sid, demo_scale=0.01)'
new = ('_mt5_cfg = CFG.get("mt5", {}) or {}\n'
       '            _demo_scale = float(_mt5_cfg.get("demo_scale", 0.01))\n'
       '            b_path, b_lot = export_order_to_mt5(sig, sid, demo_scale=_demo_scale)')

if old not in txt:
    print("[SKIP] patron no encontrado")
else:
    txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")
    print("[OK] demo_scale leido de CFG[mt5][demo_scale]")

import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] main.py compila")
