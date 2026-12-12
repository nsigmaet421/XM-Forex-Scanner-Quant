from pathlib import Path
p = Path("xm_forex/hft_stochastic.py")
txt = p.read_text(encoding="utf-8")

old = """        ret_series = np.log(sub["close"].astype(float) / sub["close"].astype(float).shift(1)).fillna(0.0).to_numpy(float)
        mc = mc_first_passage(
            returns=ret_series,"""

new = """        ret_series = np.log(sub["close"].astype(float) / sub["close"].astype(float).shift(1)).fillna(0.0).to_numpy(float)
        # FIX: convertir log-returns a price-returns (misma unidad que spread_price)
        ret_price = ret_series * float(last["close"])
        mc = mc_first_passage(
            returns=ret_price,"""

if old in txt:
    txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")
    print("[OK] FIX unidades: log-returns -> price-returns")
else:
    print("[WARN] patron no encontrado; revisa manualmente")

import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] compila")
