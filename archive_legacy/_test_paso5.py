# _test_paso5.py (Meta-Labeling: direccion lenta + filtro M1)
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
print(" PASO 5: META-LABELING (direccion lenta 4H proxy + filtro M1) | 0.45 Micro")
print("=" * 100)
print("Velas: " + str(len(feat)))
print("")

# Direccion lenta: EMA proxy 4H (240 velas M1) y Hurst lento
cl = feat["close"].astype(float)
ema_4h_fast = cl.ewm(span=240 * 12).mean()
ema_4h_slow = cl.ewm(span=240 * 30).mean()
atr_slow = (feat["high"].astype(float) - feat["low"].astype(float)).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
slow_trend = (ema_4h_fast - ema_4h_slow) / atr_slow
primary_dir = np.where(slow_trend > 0.25, 1.0, np.where(slow_trend < -0.25, -1.0, 0.0))
feat["primary_dir"] = primary_dir

BASE_COLS = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]

sub = feat.dropna(subset=BASE_COLS).reset_index(drop=True)
sub["primary_dir"] = np.where(slow_trend.reindex(sub.index).ffill().fillna(0) > 0.25, 1.0,
                       np.where(slow_trend.reindex(sub.index).ffill().fillna(0) < -0.25, -1.0, 0.0))
op = sub["open"].to_numpy(float)
hi = sub["high"].to_numpy(float)
lo = sub["low"].to_numpy(float)
cl_a = sub["close"].to_numpy(float)
p_dir = sub["primary_dir"].to_numpy(float)
X_all = sub[BASE_COLS].to_numpy(float)
n = len(sub)
PIP = 0.01
SPREAD = 1.30
LOT_MICRO = 0.45
PIP_VAL_MXN = LOT_MICRO * (1000.0 * PIP / 161.0) * 19.80

n_dir = int((p_dir != 0).sum())
print("Senales primarias (primary_dir != 0): " + str(n_dir) + " (" + format(n_dir / n * 100, ".1f") + "%)")
print("")

cut = int(n * 0.65)
print("{:<6} | {:>6} | {:>8} | {:>7} | {:>12} | {:>10}".format(
    "h", "n_oos", "OOS WR%", "OOS PF", "IC95 PF", "OOS PnL MXN"))
print("-" * 68)

for h_m in [10, 60, 120]:
    train_end = cut - h_m
    test_start = cut + h_m
    n_tot = n - h_m - 1
    if train_end < 500 or test_start >= n_tot:
        continue
    mae_tr = np.zeros(train_end)
    for i in range(train_end):
        ep = op[i + 1]
        if p_dir[i] == 0:
            continue
        if p_dir[i] > 0:
            mae_tr[i] = max(0.0, (ep - lo[i + 1:i + 1 + h_m].min()) / PIP)
        else:
            mae_tr[i] = max(0.0, (hi[i + 1:i + 1 + h_m].max() - ep) / PIP)
    sl_pips = max(SPREAD * 2.0, float(np.percentile(mae_tr[mae_tr > 0], 70)))
    tp_pips = sl_pips * 2.0
    win_mxn = (tp_pips - SPREAD * 0.2) * PIP_VAL_MXN
    loss_mxn = (sl_pips + SPREAD * 1.2) * PIP_VAL_MXN

    tr_idx = np.where(p_dir[:train_end] != 0)[0]
    if len(tr_idx) < 100:
        continue
    y_meta = np.zeros(len(tr_idx), dtype=int)
    for k, i in enumerate(tr_idx):
        ep = op[i + 1]
        d = p_dir[i]
        hit = 0
        for j in range(i + 1, i + 1 + h_m):
            if d > 0:
                if (ep - lo[j]) / PIP >= sl_pips: break
                if (hi[j] - ep) / PIP >= (tp_pips + SPREAD * 1.2): hit = 1; break
            else:
                if (hi[j] - ep) / PIP >= sl_pips: break
                if (ep - lo[j]) / PIP >= (tp_pips + SPREAD * 1.2): hit = 1; break
        y_meta[k] = hit
    if len(np.unique(y_meta)) < 2:
        continue

    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X_all[tr_idx], y_meta)
    p_meta_oos = clf.predict_proba(X_all[test_start:n_tot])[:, 1]
    ev_oos = (p_meta_oos * win_mxn) - ((1.0 - p_meta_oos) * loss_mxn)

    pnls = []
    idx = test_start
    while idx < n_tot:
        d = p_dir[idx]
        if d != 0 and ev_oos[idx - test_start] > 0:
            ep = op[idx + 1]
            res = 0.0
            hb = idx + h_m
            closed = False
            for j in range(idx + 1, idx + 1 + h_m):
                if d > 0:
                    if (ep - lo[j]) / PIP >= sl_pips: res = -loss_mxn; hb = j; closed = True; break
                    if (hi[j] - ep) / PIP >= (tp_pips + SPREAD * 1.2): res = win_mxn; hb = j; closed = True; break
                else:
                    if (hi[j] - ep) / PIP >= sl_pips: res = -loss_mxn; hb = j; closed = True; break
                    if (ep - lo[j]) / PIP >= (tp_pips + SPREAD * 1.2): res = win_mxn; hb = j; closed = True; break
            if not closed:
                diff = ((cl_a[idx + h_m] - ep) if d > 0 else (ep - cl_a[idx + h_m])) / PIP
                res = (diff - SPREAD * 1.2) * PIP_VAL_MXN
            pnls.append(res)
            idx = hb + 1
        else:
            idx += 1

    arr = np.array(pnls, dtype=float)
    if len(arr) < 5:
        continue
    gp = float(arr[arr > 0].sum()); gl = float(-arr[arr < 0].sum())
    pf = gp / gl if gl > 0 else (9.99 if gp > 0 else 0.0)
    wr = float((arr > 0).mean() * 100)
    rng = np.random.default_rng(42)
    b_pfs = []
    for _ in range(500):
        s = rng.choice(arr, size=len(arr), replace=True)
        bg, bl = s[s > 0].sum(), -s[s < 0].sum()
        b_pfs.append(bg / bl if bl > 0 else 5.0)
    ci_lo = float(np.percentile(b_pfs, 2.5))
    ci_hi = float(np.percentile(b_pfs, 97.5))
    tag = " <-- PASA" if ci_lo > 1.0 else (" <-- POSITIVO" if pf > 1.15 else "")
    print("{:<6} | {:>6} | {:>7.1f} | {:>7.2f} | [{:>4.2f},{:>4.2f}] | {:>+10.2f}{}".format(
        str(h_m) + "m", len(arr), wr, pf, ci_lo, ci_hi, arr.sum(), tag))

print("")
print("Veredicto: si IC95 PF_lo > 1.0 en algun horizonte, Meta-Labeling aporta.")
