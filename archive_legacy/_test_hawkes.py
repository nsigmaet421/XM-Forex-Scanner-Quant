# _test_hawkes.py
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score

CACHE = Path("data/features_base_duka.parquet")
if not CACHE.exists():
    raise SystemExit("Cache no existe. Corre _build_feature_cache.py primero.")

feat = pd.read_parquet(CACHE)
print("=" * 100)
print(" TEST HAWKES: clustering auto-excitado vs Poisson simple")
print("=" * 100)
print("Velas: " + str(len(feat)) + " | " + str(feat["datetime"].min().date()) + " a " + str(feat["datetime"].max().date()))
print("")

# Reconstruir hawkes desde volumen (el cache no lo tiene)
from xm_forex.hawkes import compute_hawkes_features
raw = feat[["datetime", "open", "high", "low", "close"]].copy()
if "volume" not in feat.columns:
    raw["volume"] = 1.0
else:
    raw["volume"] = feat["volume"].values
h = compute_hawkes_features(raw)

feat["hawkes_ratio"] = h["hawkes_ratio"].values
feat["hawkes_signed"] = h["hawkes_signed"].values

BASE_COLS = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
HAWKES_COLS = ["hawkes_ratio", "hawkes_signed"]

sub = feat.dropna(subset=BASE_COLS + HAWKES_COLS).reset_index(drop=True)
op = sub["open"].to_numpy(float)
hi = sub["high"].to_numpy(float)
lo = sub["low"].to_numpy(float)
cl = sub["close"].to_numpy(float)
dirs = np.where(sub["kalman_z"].to_numpy(float) >= 0, 1.0, -1.0)
n = len(sub)
PIP = 0.01
SPREAD_ZERO = 0.20

cut = int(n * 0.65)
rng = np.random.default_rng(42)

print("Safety: AUC base (9 features) vs AUC +Hawkes (11 features)")
print("{:<6} | {:>10} | {:>10} | {:>10} | {}".format("h", "AUC base", "AUC full", "delta", "veredicto"))
print("-" * 70)

for h_m in [10, 60]:
    sl_pips = 6.0 if h_m == 10 else 15.0
    train_end = cut - h_m
    test_start = cut + h_m
    n_tot = n - h_m - 1
    if train_end < 500 or test_start >= n_tot:
        continue
    y_safe = np.zeros(n_tot, dtype=int)
    for i in range(n_tot):
        ep = op[i + 1]
        w_hi = hi[i + 1:i + 1 + h_m].max()
        w_lo = lo[i + 1:i + 1 + h_m].min()
        if dirs[i] > 0:
            mae = (ep - w_lo) / PIP
        else:
            mae = (w_hi - ep) / PIP
        y_safe[i] = 1 if mae < sl_pips else 0

    Xb = sub[BASE_COLS].to_numpy(float)[:n_tot]
    Xh = sub[BASE_COLS + HAWKES_COLS].to_numpy(float)[:n_tot]
    if len(np.unique(y_safe[:train_end])) < 2 or len(np.unique(y_safe[test_start:])) < 2:
        continue
    cb = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(Xb[:train_end], y_safe[:train_end])
    ch = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(Xh[:train_end], y_safe[:train_end])
    auc_b = roc_auc_score(y_safe[test_start:], cb.predict_proba(Xb[test_start:])[:, 1])
    auc_h = roc_auc_score(y_safe[test_start:], ch.predict_proba(Xh[test_start:])[:, 1])
    delta = auc_h - auc_b
    verdict = "APORTA" if delta > 0.01 else ("EMPATA" if abs(delta) <= 0.01 else "EMPEORA")
    print("{:<6} | {:>10.4f} | {:>10.4f} | {:>+10.4f} | {}".format(str(h_m) + "m", auc_b, auc_h, delta, verdict))
print("")
