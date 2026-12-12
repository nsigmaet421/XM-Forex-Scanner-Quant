import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Backup automatico previo
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v13_pre_fase1_patches_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Respaldo guardado en: {backup_dir}")

# 2. Parche 1: Agregar validate_integrity() a xm_forex/history.py
hist_path = ROOT / "xm_forex" / "history.py"
h_code = hist_path.read_text(encoding="utf-8")
if "def validate_integrity(" not in h_code:
    patch1 = '''

def validate_integrity(pair, interval, max_gap_multiplier=3.0):
    df = load_history(pair, interval)
    if df.empty:
        return {"ok": False, "issues": ["DataFrame vacio"], "stats": {}}
    issues = []
    stats = {"rows": len(df)}
    dups = int(df.duplicated(subset=["datetime"]).sum())
    stats["duplicates"] = dups
    if dups > 0:
        issues.append(f"duplicados: {dups}")
    bad_ohlc = int(((df["high"] < df["low"]) | (df["close"] <= 0) | (df["open"] <= 0)).sum())
    stats["bad_ohlc"] = bad_ohlc
    if bad_ohlc > 0:
        issues.append(f"OHLC invalido: {bad_ohlc} filas")
    expected_sec = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}.get(interval, 14400)
    gaps = df["datetime"].diff().dt.total_seconds().dropna()
    big_gaps = gaps[gaps > expected_sec * max_gap_multiplier]
    stats["big_gaps"] = int(len(big_gaps))
    stats["from"] = str(df["datetime"].min())[:16]
    stats["to"] = str(df["datetime"].max())[:16]
    return {"ok": len(issues) == 0, "issues": issues, "stats": stats}
'''
    hist_path.write_text(h_code + patch1, encoding="utf-8")
    print("[PARCHE 1 OK] validate_integrity() agregado a history.py")

# 3. Parche 2: Crear xm_forex/microstructure.py (perfil de spread medido por hora UTC)
ms_code = '''import numpy as np
import pandas as pd
from .settings import CFG, HISTORY_DIR

def load_spread(pair, interval):
    safe = str(pair).replace("/", "_")
    p = HISTORY_DIR / (safe + "_" + str(interval) + "_spread.csv")
    if not p.exists():
        return pd.DataFrame()
    df = pd.read_csv(p, parse_dates=["datetime"])
    df["datetime"] = pd.to_datetime(df["datetime"], utc=True, errors="coerce")
    return df

def build_spread_profile(pair, interval):
    sp = load_spread(pair, interval)
    if sp.empty or "spread_pips" not in sp.columns or sp["spread_pips"].notna().sum() < 20:
        cfg_sp = float(CFG.get("costs", {}).get("spread_pips_est", 0.8))
        return {"source": "config_fallback", "global_median": cfg_sp, "global_p95": cfg_sp * 2.0, "by_hour": {}}
    sp = sp.dropna(subset=["spread_pips"])
    sp = sp[sp["spread_pips"] > 0]
    sp["hour"] = sp["datetime"].dt.hour
    by_hour = sp.groupby("hour")["spread_pips"].median().to_dict()
    return {
        "source": "mt5_measured",
        "global_median": float(sp["spread_pips"].median()),
        "global_p95": float(np.percentile(sp["spread_pips"], 95)),
        "by_hour": {int(k): float(v) for k, v in by_hour.items()},
        "n_obs": int(len(sp))
    }

def spread_for_hour(profile, hour, rng=None, stress_mult=1.0):
    med = profile.get("global_median", 0.8)
    p95 = profile.get("global_p95", med * 2.0)
    if hour is not None and int(hour) in profile.get("by_hour", {}):
        med = profile["by_hour"][int(hour)]
    if hour is not None and 20 <= int(hour) < 23:
        med = max(med, p95)
    if rng is None:
        return float(med * stress_mult)
    val = rng.uniform(med, p95) if rng.random() < 0.10 else med
    return float(val * stress_mult)
'''
(ROOT / "xm_forex" / "microstructure.py").write_text(ms_code, encoding="utf-8")
print("[PARCHE 2 OK] microstructure.py creado.")
