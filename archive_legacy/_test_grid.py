# _test_grid.py (v2: TP=2.2*SL, no-solapamiento, OOS ciego)
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

CACHE = Path("data/features_base_duka.parquet")
if not CACHE.exists():
    raise SystemExit("Cache no existe. Corre _build_feature_cache.py primero.")

feat = pd.read_parquet(CACHE)
print("=" * 105)
print(" GRID v2: BUY/SELL x 10m/60m/120m/1440m | TP=2.2*SL | No-solapamiento | OOS ciego")
print("=" * 105)
print("Velas: " + str(len(feat)))
print("")

BASE_COLS = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
sub = feat.dropna(subset=BASE_COLS).reset_index(drop=True)
op = sub["open"].to_numpy(float)
hi = sub["high"].to_numpy(float)
lo = sub["low"].to_numpy(float)
cl = sub["close"].to_numpy(float)
X_all = sub[BASE_COLS].to_numpy(float)
n = len(sub)
PIP = 0.01
SPREAD = 1.30  # tipico USDJPY
LOT_MICRO = 0.45  # 3% margen
PIP_VAL_MXN = LOT_MICRO * (1000.0 * PIP / 161.0) * 19.80  # aprox

cut = int(n * 0.65)
print("Lote: " + format(LOT_MICRO, ".2f") + " Micro | Pip value: " + format(PIP_VAL_MXN, ".2f") + " MXN/pip")
print("")
print("{:<6} | {:>5} | {:>6} | {:>10} | {:>8} | {:>7} | {:>10}".format(
    "h", "Dir", "n_oos", "OOS WR%", "OOS PF", "CI95 PF", "OOS PnL MXN"))
print("-" * 80)

for h_m in [10, 60, 120, 1440]:
    train_end = cut - h_m
    test_start = cut + h_m
    n_tot = n - h_m - 1
    if train_end < 500 or test_start >= n_tot:
        continue
    mae_tr = np.zeros(train_end)
    for i in range(train_end):
        ep = op[i + 1]
        mae_tr[i] = max(0.0, (ep - lo[i + 1:i + 1 + h_m].min()) / PIP) if cl[i] > op[i] else max(0.0, (hi[i + 1:i + 1 + h_m].max() - ep) / PIP)
    sl_pips = max(SPREAD * 2.0, float(np.percentile(mae_tr, 65)))
    tp_pips = sl_pips * 2.2
    win_mxn = (tp_pips - SPREAD * 0.2) * PIP_VAL_MXN
    loss_mxn = (sl_pips + SPREAD * 1.2) * PIP_VAL_MXN

    for direction in ("BUY", "SELL"):
        d_sign = 1.0 if direction == "BUY" else -1.0
        y_win = np.zeros(train_end, dtype=int)
        for i in range(train_end):
            ep = op[i + 1]
            hit = 0
            for j in range(i + 1, i + 1 + h_m):
                if d_sign > 0:
                    if (ep - lo[j]) / PIP >= sl_pips: break
                    if (hi[j] - ep) / PIP >= (tp_pips + SPREAD * 1.2): hit = 1; break
                else:
                    if (hi[j] - ep) / PIP >= sl_pips: break
                    if (ep - lo[j]) / PIP >= (tp_pips + SPREAD * 1.2): hit = 1; break
            y_win[i] = hit
        if len(np.unique(y_win)) < 2:
            continue
        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X_all[:train_end], y_win)
        p_oos = clf.predict_proba(X_all[test_start:n_tot])[:, 1]
        ev_oos = (p_oos * win_mxn) - ((1.0 - p_oos) * loss_mxn)

        pnls = []
        idx = test_start
        while idx < n_tot:
            if ev_oos[idx - test_start] > 0:
                ep = op[idx + 1]
                res = 0.0
                hb = idx + h_m
                closed = False
                for j in range(idx + 1, idx + 1 + h_m):
                    if d_sign > 0:
                        if (ep - lo[j]) / PIP >= sl_pips: res = -loss_mxn; hb = j; closed = True; break
                        if (hi[j] - ep) / PIP >= (tp_pips + SPREAD * 1.2): res = win_mxn; hb = j; closed = True; break
                    else:
                        if (hi[j] - ep) / PIP >= sl_pips: res = -loss_mxn; hb = j; closed = True; break
                        if (ep - lo[j]) / PIP >= (tp_pips + SPREAD * 1.2): res = win_mxn; hb = j; closed = True; break
                if not closed:
                    diff = ((cl[idx + h_m] - ep) if d_sign > 0 else (ep - cl[idx + h_m])) / PIP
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
        print("{:<6} | {:>5} | {:>6} | {:>8.1f} | {:>7.2f} | [{:>4.2f},{:>4.2f}] | {:>+10.2f}{}".format(
            str(h_m) + "m", direction, len(arr), wr, pf, ci_lo, ci_hi, arr.sum(), tag))
    print("")

print("=" * 105)
print(" Veredicto: celdas con CI95 PF_lo > 1.0 y n>=15 son candidatas a demo.")
