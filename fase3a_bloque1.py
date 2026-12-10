import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Respaldo automatico versionado antes de agregar Fase 3A
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v13_pre_fase3a_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Version 13.0 asegurada en: {backup_dir}")

# 2. Crear xm_forex/triple_barrier.py (Lopez de Prado AFML Cap. 3)
tb_code = '''# Triple Barrier Method (Lopez de Prado, AFML Cap. 3) - Sin look-ahead
import numpy as np
import pandas as pd

def label_event(df, signal_idx, direction, pt_mult=2.5, sl_mult=2.2, max_bars=48):
    n = len(df)
    if signal_idx + 1 >= n:
        return None
    atr = float(df.iloc[signal_idx].get("atr", 0.0))
    if not np.isfinite(atr) or atr <= 0:
        return None
    entry_idx = signal_idx + 1
    entry = float(df.iloc[entry_idx]["open"])
    if not np.isfinite(entry) or entry <= 0:
        return None

    if direction == "BUY":
        profit_px, stop_px = entry + pt_mult * atr, entry - sl_mult * atr
    else:
        profit_px, stop_px = entry - pt_mult * atr, entry + sl_mult * atr

    end_idx = min(entry_idx + int(max_bars), n - 1)
    label, hit_idx, exit_px = 0, end_idx, float(df.iloc[end_idx]["close"])

    for j in range(entry_idx, end_idx + 1):
        b = df.iloc[j]
        hi, lo = float(b["high"]), float(b["low"])
        if direction == "BUY":
            stop_hit, prof_hit = lo <= stop_px, hi >= profit_px
        else:
            stop_hit, prof_hit = hi >= stop_px, lo <= profit_px
        if stop_hit:
            label, hit_idx, exit_px = -1, j, stop_px
            break
        if prof_hit:
            label, hit_idx, exit_px = 1, j, profit_px
            break

    ret = (exit_px - entry) / entry if direction == "BUY" else (entry - exit_px) / entry
    return {
        "signal_idx": int(signal_idx),
        "entry_idx": int(entry_idx),
        "end_idx": int(hit_idx),
        "t_start": df.iloc[entry_idx]["datetime"],
        "t_end": df.iloc[hit_idx]["datetime"],
        "direction": direction,
        "entry": entry,
        "exit": exit_px,
        "atr": atr,
        "label": int(label),
        "ret": float(ret),
        "bars_used": int(hit_idx - entry_idx + 1),
    }
'''
(ROOT / "xm_forex" / "triple_barrier.py").write_text(tb_code, encoding="utf-8")

# 3. Crear xm_forex/meta_labeling.py (Purging + Embargo + Sample Uniqueness AFML Cap. 4)
ml_code = '''# Meta-Labeling con Purging, Embargo y Sample Uniqueness (Lopez de Prado AFML Cap. 4)
import numpy as np
import pandas as pd

def sample_uniqueness(events, n_bars):
    if events is None or len(events) == 0:
        return np.array([])
    conc = np.zeros(int(n_bars) + 1, dtype=float)
    spans = []
    for _, e in events.iterrows():
        a = max(0, min(int(e["entry_idx"]), int(n_bars)))
        b = max(a, min(int(e["end_idx"]), int(n_bars)))
        spans.append((a, b))
        conc[a:b + 1] += 1.0
    conc[conc == 0] = 1.0
    return np.array([float(np.mean(1.0 / conc[a:b + 1])) for a, b in spans], dtype=float)

def purged_train_test_split(events, test_frac=0.30, embargo_bars=20):
    df = events.sort_values("t_start").reset_index(drop=True)
    n = len(df)
    cut = int(n * (1.0 - float(test_frac)))
    test_start_ts = df["t_start"].iloc[cut]
    test_end_ts = df["t_end"].max()
    # Purging: eliminar train cuyo t_end solapa con el inicio del test
    # Embargo: dejar colchón adicional de embargo_bars velas
    embargo_td = pd.Timedelta(hours=int(embargo_bars) * 4)
    train_mask = (df.index < cut) & (df["t_end"] < (test_start_ts - embargo_td))
    test_mask = df.index >= cut
    return df[train_mask].copy(), df[test_mask].copy(), int(cut - train_mask.sum())
'''
(ROOT / "xm_forex" / "meta_labeling.py").write_text(ml_code, encoding="utf-8")
print("[BLOQUE 1 FASE 3A OK] triple_barrier.py y meta_labeling.py instalados en xm_forex/.")
