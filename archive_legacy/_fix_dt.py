from pathlib import Path
p = Path("_test_wf_dukascopy.py")
txt = p.read_text(encoding="utf-8")

# Despues del dropna, anadir columna "dt" como alias de "datetime"
old = 'sub = sub.dropna(subset=FCOLS).reset_index(drop=True)'
new = '''sub = sub.dropna(subset=FCOLS).reset_index(drop=True)
if "dt" not in sub.columns:
    sub["dt"] = pd.to_datetime(sub["datetime"], utc=True)'''

if old in txt:
    txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")
    print("[OK] columna dt anadida como alias de datetime")
else:
    print("[WARN] patron no encontrado")
