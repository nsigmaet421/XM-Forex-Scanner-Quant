from pathlib import Path

# ml_filter.py
p = Path("xm_forex/ml_filter.py")
txt = p.read_text(encoding="utf-8")
old = """    if MODEL_PATH.exists():
        mt = MODEL_PATH.stat().st_mtime
        if _CACHED_CLF is None or mt != _CACHED_MTIME:
            _CACHED_CLF = joblib.load(MODEL_PATH)
            _CACHED_MTIME = mt
    return _CACHED_CLF"""
new = """    if MODEL_PATH.exists():
        mt = MODEL_PATH.stat().st_mtime
        if _CACHED_CLF is None or mt != _CACHED_MTIME:
            try:
                _CACHED_CLF = joblib.load(MODEL_PATH)
                _CACHED_MTIME = mt
            except Exception as e:
                print("[ml_filter] modelo corrupto o ilegible: " + str(e))
                _CACHED_CLF = None
                _CACHED_MTIME = 0.0
    return _CACHED_CLF"""
if old in txt:
    txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")
    print("[OK] ml_filter._get_model con try/except")

# ml_exit.py
p2 = Path("xm_forex/ml_exit.py")
txt2 = p2.read_text(encoding="utf-8")
old2 = """    if _CACHED_EXIT_CLF is None and EXIT_MODEL_PATH.exists():
        _CACHED_EXIT_CLF = joblib.load(EXIT_MODEL_PATH)
    if _CACHED_EXIT_CLF is None:
        return False, 1.0, 0.0"""
new2 = """    if _CACHED_EXIT_CLF is None and EXIT_MODEL_PATH.exists():
        try:
            _CACHED_EXIT_CLF = joblib.load(EXIT_MODEL_PATH)
        except Exception as e:
            print("[ml_exit] modelo corrupto o ilegible: " + str(e))
            _CACHED_EXIT_CLF = None
    if _CACHED_EXIT_CLF is None:
        return False, 1.0, 0.0"""
if old2 in txt2:
    txt2 = txt2.replace(old2, new2)
    p2.write_text(txt2, encoding="utf-8")
    print("[OK] ml_exit.should_close_early con try/except")

import py_compile
py_compile.compile("xm_forex/ml_filter.py", doraise=True)
py_compile.compile("xm_forex/ml_exit.py", doraise=True)
print("[OK] compilan")
