# Meta-Labeling con Purging, Embargo y Sample Uniqueness (Lopez de Prado AFML Cap. 4)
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
