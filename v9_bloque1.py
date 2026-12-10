import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Crear respaldo versionado automatico de v8.1
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v8.1_backup_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(ROOT / "config.json", backup_dir / "config.json")
for fname in ("main.py", "escaner_multi.py"):
    if (ROOT / fname).exists():
        shutil.copy2(ROOT / fname, backup_dir / fname)
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Version 8.1 asegurada en: {backup_dir}")

# 2. Agregar liquidity_sweep y adjust_sl_round_numbers a xm_forex/indicators.py
p_ind = ROOT / "xm_forex" / "indicators.py"
code = p_ind.read_text(encoding="utf-8")
if "def liquidity_sweep(" not in code:
    extra = '''

def liquidity_sweep(df, swing_n=20):
    # Detecta barrido de liquidez institucional (mecha > 2.2x cuerpo perforando swing y cerrando dentro)
    # Devuelve +1 (barrida bajista -> senal compra), -1 (barrida alcista -> senal venta), 0 (sin barrida)
    o = df["open"].to_numpy(dtype=float)
    h = df["high"].to_numpy(dtype=float)
    l = df["low"].to_numpy(dtype=float)
    c = df["close"].to_numpy(dtype=float)
    n = len(c)
    sig = np.zeros(n, dtype=float)
    for i in range(swing_n + 1, n):
        prev_lo = np.min(l[i - swing_n:i])
        prev_hi = np.max(h[i - swing_n:i])
        body = max(1e-12, abs(c[i] - o[i]))
        lower_wick = min(o[i], c[i]) - l[i]
        upper_wick = h[i] - max(o[i], c[i])
        if l[i] < prev_lo and c[i] > prev_lo and lower_wick >= 2.2 * body:
            sig[i] = 1.0
        elif h[i] > prev_hi and c[i] < prev_hi and upper_wick >= 2.2 * body:
            sig[i] = -1.0
    return pd.Series(sig, index=df.index)

def avoid_round_number_sl(sl, direction, atr_val, price):
    # Aleja el Stop Loss de niveles psicologicos .00 / .50 donde los algoritmos barren stops minoristas
    if atr_val <= 0 or price <= 0:
        return sl
    step = 0.50 if price >= 20.0 else 0.0050
    nearest_round = round(sl / step) * step
    if abs(sl - nearest_round) < 0.35 * atr_val:
        if direction == "BUY":
            sl = nearest_round - 0.45 * atr_val
        else:
            sl = nearest_round + 0.45 * atr_val
    return sl
'''
    p_ind.write_text(code + extra, encoding="utf-8")
print("[BLOQUE 1 v9.0 OK] Detector de Barridos de Liquidez y Escudo Numeros Redondos instalados.")
