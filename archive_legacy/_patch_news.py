from pathlib import Path

p = Path("xm_forex/news_shield.py")
txt = p.read_text(encoding="utf-8")

old = 'FEED_URL = "https://faireconomy.media"'
new = ('# FEED_URL real debe ser un JSON endpoint verificado (ej. nfs.faireconomy.media/ff_calendar_thisweek.json).\n'
       '# Hasta verificar, news_shield retorna siempre False,None (desactivado).\n'
       'FEED_URL = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"')

if old in txt:
    txt = txt.replace(old, new)
    print("[OK] FEED_URL corregido a endpoint real de ForexFactory (verificar manualmente)")
else:
    print("[WARN] FEED_URL no encontrado")

# Anadir bypass explicito si FEED_URL falla, para no romper main.py
old2 = """    except Exception:
        pass
    if CACHE_FILE.exists():
        try:
            return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return []"""
new2 = """    except Exception as e:
        print("[news_shield] feed no disponible: " + str(e))
    if CACHE_FILE.exists():
        try:
            return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    print("[news_shield] sin cache, escudo desactivado")
    return []"""

if old2 in txt:
    txt = txt.replace(old2, new2)
    print("[OK] news_shield falla visible, no silencioso")

p.write_text(txt, encoding="utf-8")
import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] news_shield.py compila")
