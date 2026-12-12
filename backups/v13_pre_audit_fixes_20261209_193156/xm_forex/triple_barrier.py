# Triple Barrier Method (Lopez de Prado, AFML Cap. 3) - Sin look-ahead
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
