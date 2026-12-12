from pathlib import Path

p = Path("escaner_muy_corto.py")
txt = p.read_text(encoding="utf-8")

old = """        best_h = max(res.keys(), key=lambda h: res[h]["mc_pf"] * (res[h]["ml_prob_pct"] / 100.0))
        d_now = res[best_h]["direction"]"""

new = """        # HORIZONTE FIJO (pre-registrado), no seleccion dinamica por scan.
        # Justificacion: el drift sweep mostro que 120m es el unico horizonte
        # donde la accuracy requerida (52-54%) esta dentro del rango alcanzable.
        # 10m/60m requieren >58% (inviable con spread de XM).
        FIXED_H = 120
        if FIXED_H not in res:
            continue
        d_now = res[FIXED_H]["direction"]"""

if old in txt:
    txt = txt.replace(old, new)
    print("[OK] best_h dinamico eliminado, horizonte fijo = 120m")
else:
    print("[WARN] patron no encontrado")

# Tambien quitar el marcador '<-- OPTIMO'
txt = txt.replace('star = " <-- OPTIMO" if h == best_h else ""',
                  'star = " <-- OPERABLE" if (h == 120 and ok) else ""')

p.write_text(txt, encoding="utf-8")
import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] escaner_muy_corto.py compila")
