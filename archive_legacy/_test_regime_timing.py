# _test_regime_timing.py — Usar decide.py 4H/1D como direccion, regime+safety+rough_vol como timing/sizing
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score

CACHE = Path("data/features_base_duka.parquet")
if not CACHE.exists():
    raise SystemExit("Cache no existe.")

feat = pd.read_parquet(CACHE)
print("=" * 100)
print(" TIMING SOBRE DIRECCION 4H/1D: regime + safety + rough_vol como filtro")
print("=" * 100)
print("Velas: " + str(len(feat)))
print("")

# Direccion 4H/1D proxy: EMA240*12 vs EMA240*30, Hurst lento
cl = feat["close"].astype(float)
ema_4h_fast = cl.ewm(span=240 * 12).mean()
ema_4h_slow = cl.ewm(span=240 * 30).mean()
atr_slow = (feat["high"].astype(float) - feat["low"].astype(float)).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
slow_trend = (ema_4h_fast - ema_4h_slow) / atr_slow
primary_dir = np.where(slow_trend > 0.25, 1.0, np.where(slow_trend < -0.25, -1.0, 0.0))
feat["primary_dir"] = primary_dir

from xm_forex.regime_features import add_regime_features, REGIME_COLS
from xm_forex.rough_vol import compute_rough_vol_features

feat = add_regime_features(compute_rough_vol_features(feat))
BASE_COLS = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z",
             "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc"] + REGIME_COLS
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
RISK_MXN = 35.0  # riesgo por trade
PIP_VAL_1MICRO = (1000.0 * PIP / 161.0) * 19.80
MAX_MARGIN = 0.08 * 3000.0  # 8% de margen por activo = 240 MXN
LOT_MAX = max(0.01, round(MAX_MARGIN / ((1000.0 / 100.0) * 19.80), 2))

print("Direccion 4H/1D: " + str(int((p_dir != 0).sum())) + " senales (" + format((p_dir != 0).mean() * 100, ".1f") + "%)")
print("Riesgo/trade: " + format(RISK_MXN, ".0f") + " MXN | Lot max por margen: " + format(LOT_MAX, ".2f") + " Micro")
print("")

cut = int(n * 0.65)
print("{:<6} | {:>6} | {:>8} | {:>7} | {:>12} | {:>10} | {:>8}".format(
    "h", "n_oos", "WR%", "PF", "IC95 PF", "PnL MXN", "Lot avg"))
print("-" * 76)

for h_m in [10, 60, 120]:
    train_end = cut - h_m
    test_start = cut + h_m
    n_tot = n - h_m - 1
    if train_end < 500 or test_start >= n_tot:
        continue

    # Label: verde neto (MFE > 1.5x spread) antes de SL
    mae_tr = np.zeros(train_end)
    for i in range(train_end):
        ep = op[i + 1]
        if p_dir[i] == 0:
            continue
        if p_dir[i] > 0:
            mae_tr[i] = max(0.0, (ep - lo[i+1:i+1+h_m].min()) / PIP)
        else:
            mae_tr[i] = max(0.0, (hi[i+1:i+1+h_m].max() - ep) / PIP)
    sl_pips = max(SPREAD * 2.0, float(np.percentile(mae_tr[mae_tr > 0], 70))) if (mae_tr > 0).any() else SPREAD * 2.0
    tp_pips = sl_pips * 2.0
    eff_stop = sl_pips + SPREAD * 1.2
    lot_by_risk = round(RISK_MXN / (eff_stop * PIP_VAL_1MICRO), 2)
    lot_micro = max(0.01, min(LOT_MAX, lot_by_risk))
    pip_val = lot_micro * PIP_VAL_1MICRO
    win_mxn = (tp_pips - SPREAD * 0.2) * pip_val
    loss_mxn = eff_stop * pip_val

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
    p_meta = clf.predict_proba(X_all[test_start:n_tot])[:, 1]
    ev = (p_meta * win_mxn) - ((1.0 - p_meta) * loss_mxn)

    pnls = []
    idx = test_start
    while idx < n_tot:
        d = p_dir[idx]
        if d != 0 and ev[idx - test_start] > 0:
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
                res = (diff - SPREAD * 1.2) * pip_val
            pnls.append(res)
            idx = hb + 1
        else:
            idx += 1

    arr = np.array(pnls)
    if len(arr) < 5:
        continue
    gp = arr[arr > 0].sum(); gl = -arr[arr < 0].sum()
    pf = gp / gl if gl > 0 else 0.0
    wr = float((arr > 0).mean() * 100)
    rng = np.random.default_rng(42)
    b_pfs = []
    for _ in range(2000):
        s = rng.choice(arr, size=len(arr), replace=True)
        bg, bl = s[s > 0].sum(), -s[s < 0].sum()
        b_pfs.append(bg / bl if bl > 0 else 5.0)
    ci_lo = float(np.percentile(b_pfs, 2.5))
    ci_hi = float(np.percentile(b_pfs, 97.5))
    tag = " <-- PASA" if ci_lo > 1.0 else (" <-- POSITIVO" if pf > 1.15 else "")
    print("{:<6} | {:>6} | {:>7.1f} | {:>7.2f} | [{:>4.2f},{:>4.2f}] | {:>+10.2f} | {:>8.2f}{}".format(
        str(h_m) + "m", len(arr), wr, pf, ci_lo, ci_hi, arr.sum(), lot_micro, tag))

print("")
print("Veredicto: si IC95 PF_lo > 1.0 con sizing dinamico, el timing sobre 4H/1D aporta.")
