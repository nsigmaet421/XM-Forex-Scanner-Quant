from pathlib import Path
p = Path("_test_wf_dukascopy.py")
txt = p.read_text(encoding="utf-8")

# Cambiar el filtro de Poisson: si poisson_ratio es constante (1.0), no filtrar
old = "if p_ml >= th_ml and sess_ok[idx] and poi[idx] >= 1.05 and ent[idx] < 0.96 and macro_ok:"
new = "if p_ml >= th_ml and sess_ok[idx] and ent[idx] < 0.96 and macro_ok:  # poi filtro eliminado: CSV Dukascopy sin volumen"

if old in txt:
    txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")
    print("[OK] filtro de Poisson eliminado (CSV Dukascopy sin volumen)")
else:
    print("[WARN] patron no encontrado")
