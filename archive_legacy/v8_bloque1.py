import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Crear respaldo versionado automatico
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v7.0_backup_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(ROOT / "config.json", backup_dir / "config.json")
for fname in ("main.py", "escaner_multi.py"):
    if (ROOT / fname).exists():
        shutil.copy2(ROOT / fname, backup_dir / fname)
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Respaldo guardado en: {backup_dir}")

# 2. Agregar hurst_exponent y perm_entropy a xm_forex/indicators.py
p_ind = ROOT / "xm_forex" / "indicators.py"
code = p_ind.read_text(encoding="utf-8")
if "def hurst_exponent(" not in code:
    extra = '''

def hurst_exponent(close, window=80):
    y = np.log(close.replace(0.0, np.nan)).to_numpy(dtype=float)
    n = len(y)
    h_arr = np.full(n, 0.50, dtype=float)
    log_lags = np.log(np.array([2, 4, 8, 16], dtype=float))
    for i in range(window, n):
        seg = y[i - window:i]
        if np.isnan(seg).any():
            continue
        taus = [max(1e-12, np.std(seg[lag:] - seg[:-lag])) for lag in (2, 4, 8, 16)]
        slope = np.polyfit(log_lags, np.log(taus), 1)[0]
        h_arr[i] = min(0.95, max(0.05, slope))
    return pd.Series(h_arr, index=close.index)

def perm_entropy(close, window=30):
    y = close.to_numpy(dtype=float)
    n = len(y)
    ent = np.full(n, 0.80, dtype=float)
    max_e = np.log(6.0)
    for i in range(window, n):
        seg = y[i - window:i]
        counts = {}
        for j in range(len(seg) - 2):
            pat = tuple(np.argsort(seg[j:j+3]))
            counts[pat] = counts.get(pat, 0) + 1
        probs = np.array(list(counts.values()), dtype=float) / max(1, len(seg) - 2)
        ent[i] = -np.sum(probs * np.log(probs + 1e-12)) / max_e
    return pd.Series(ent, index=close.index)
'''
    p_ind.write_text(code + extra, encoding="utf-8")
print("[BLOQUE 1 OK] Exponente de Hurst y Entropia instalados en indicators.py.")
