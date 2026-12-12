# _test_meta_wf.py — Walk-forward 5 folds del Meta-Labeling a 120m
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

CACHE = Path("data/features_base_duka.parquet")
if not CACHE.exists():
    raise SystemExit("Cache no existe.")

feat = pd.read_parquet(CACHE)
print("=" * 100)
print(" META-LABELING 120m: WALK-FORWARD 5 FOLDS (purga + embargo)")
print("=" * 100)
print("Velas: " + str(len(feat)))
print("")

cl = feat["close"].astype(float)
ema_4h_fast = cl.ewm(span=240 * 12).mean()
ema_4h_slow = cl.ewm(span=240 * 30).mean()
atr_slow = (feat["high"].astype(float) - feat["low"].astype(float)).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
slow_trend = (ema_4h_fast - ema_4h_slow) / atr_slow
feat["primary_dir"] = np.where(slow_trend > 0.25, 1.0, np.where(slow_trend < -0.25, -1.0, 0.0))

BASE_COLS = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
sub = feat.dropna(subset=BASE_COLS).reset_index(drop=True)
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

H = 120
# Walk-forward: 5 folds expanding-window
fold_size = n // 6
sl_pips_global = 18.0
tp_pips_global = 36.0
win_mxn = (tp_pips_global - SPREAD * 0.2) * PIP_VAL_MXN
loss_mxn = (sl_pips_global + SPREAD * 1.2) * PIP_VAL_MXN

all_pnls = []
fold_metrics = []

for k in range(1, 6):
    cut = k * fold_size
    train_end = cut - H
    test_start = cut + H
    test_end = min(cut + fold_size, n - H - 1)
    if train_end < 2000 or test_end <= test_start:
        continue

    tr_idx = np.where(p_dir[:train_end] != 0)[0]
    if len(tr_idx) < 200:
        continue
    y_meta = np.zeros(len(tr_idx), dtype=int)
    for kk, i in enumerate(tr_idx):
        ep = op[i + 1]
        d = p_dir[i]
        hit = 0
        for j in range(i + 1, i + 1 + H):
            if d > 0:
                if (ep - lo[j]) / PIP >= sl_pips_global: break
                if (hi[j] - ep) / PIP >= (tp_pips_global + SPREAD * 1.2): hit = 1; break
            else:
                if (hi[j] - ep) / PIP >= sl_pips_global: break
                if (ep - lo[j]) / PIP >= (tp_pips_global + SPREAD * 1.2): hit = 1; break
        y_meta[kk] = hit
    if len(np.unique(y_meta)) < 2:
        continue

    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X_all[tr_idx], y_meta)
    p_meta = clf.predict_proba(X_all[test_start:test_end])[:, 1]
    ev_oos = (p_meta * win_mxn) - ((1.0 - p_meta) * loss_mxn)

    pnls = []
    idx = test_start
    while idx < test_end:
        d = p_dir[idx]
        if d != 0 and ev_oos[idx - test_start] > 0:
            ep = op[idx + 1]
            res = 0.0
            hb = idx + H
            closed = False
            for j in range(idx + 1, idx + 1 + H):
                if d > 0:
                    if (ep - lo[j]) / PIP >= sl_pips_global: res = -loss_mxn; hb = j; closed = True; break
                    if (hi[j] - ep) / PIP >= (tp_pips_global + SPREAD * 1.2): res = win_mxn; hb = j; closed = True; break
                else:
                    if (hi[j] - ep) / PIP >= sl_pips_global: res = -loss_mxn; hb = j; closed = True; break
                    if (ep - lo[j]) / PIP >= (tp_pips_global + SPREAD * 1.2): res = win_mxn; hb = j; closed = True; break
            if not closed:
                diff = ((cl_a[idx + H] - ep) if d > 0 else (ep - cl_a[idx + H])) / PIP
                res = (diff - SPREAD * 1.2) * PIP_VAL_MXN
            pnls.append(res)
            idx = hb + 1
        else:
            idx += 1
    if len(pnls) < 5:
        continue
    arr = np.array(pnls)
    all_pnls.extend(arr.tolist())
    gp = arr[arr > 0].sum(); gl = -arr[arr < 0].sum()
    pf = gp / gl if gl > 0 else 0.0
    fold_metrics.append({"fold": k, "n": len(arr), "wr": float((arr > 0).mean() * 100),
                         "pf": float(pf), "pnl": float(arr.sum())})
    print("Fold " + str(k) + ": n=" + str(len(arr)) + " | WR=" + format(float((arr > 0).mean() * 100), ".1f") + "%"
          + " | PF=" + format(pf, ".3f") + " | PnL=" + format(arr.sum(), "+.2f") + " MXN")

print("")
if all_pnls:
    arr_all = np.array(all_pnls)
    gp = arr_all[arr_all > 0].sum(); gl = -arr_all[arr_all < 0].sum()
    pf_all = gp / gl if gl > 0 else 0.0
    wr_all = float((arr_all > 0).mean() * 100)
    rng = np.random.default_rng(42)
    b_pfs = []
    for _ in range(2000):
        s = rng.choice(arr_all, size=len(arr_all), replace=True)
        bg, bl = s[s > 0].sum(), -s[s < 0].sum()
        b_pfs.append(bg / bl if bl > 0 else 5.0)
    ci_lo = float(np.percentile(b_pfs, 2.5))
    ci_hi = float(np.percentile(b_pfs, 97.5))
    print("=" * 100)
    print(" POOLED (5 folds):")
    print("  Trades totales: " + str(len(arr_all)))
    print("  WR: " + format(wr_all, ".1f") + "%")
    print("  PF: " + format(pf_all, ".3f"))
    print("  IC95% PF: [" + format(ci_lo, ".3f") + ", " + format(ci_hi, ".3f") + "]")
    print("  PnL total: " + format(arr_all.sum(), "+.2f") + " MXN")
    print("")
    if ci_lo > 1.0:
        print("  --> PASA. Edge real con n=" + str(len(arr_all)) + ". Candidato a demo.")
    elif ci_lo > 0.9:
        print("  --> MARGINAL. IC_lo=" + format(ci_lo, ".2f") + ", cerca de 1.0. Necesita mas datos o demo forward.")
    else:
        print("  --> NO PASA. IC_lo=" + format(ci_lo, ".2f") + " < 0.9. Edge no confirmado.")
