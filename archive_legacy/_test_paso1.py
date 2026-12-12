# _test_paso1.py
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.microstructure_features import build_microstructure_features, MS_COLS
from xm_forex.mc_robust import block_bootstrap_ci

DATA_DIR = Path("data")
PIP = 0.01
SPREAD_ZERO = 0.20
TRAIN_FRAC = 0.70
HORIZONS = [1, 10, 60, 120]
SL_MAP = {1: 2.0, 10: 6.0, 60: 15.0, 120: 22.0}

print("=" * 110)
print(" PASO 1: FEATURES DE MICROESTRUCTURA OHLC M1")
print("=" * 110)

files = sorted(DATA_DIR.glob("usdjpy-m1-bid-*.csv"))
if not files:
    raise SystemExit("No hay CSV de Dukascopy en ./data")
dfs = [pd.read_csv(f) for f in files]
df = pd.concat(dfs, ignore_index=True)
df["datetime"] = pd.to_datetime(df["timestamp"].astype("int64"), unit="ms", utc=True)
df = df.drop_duplicates("datetime").sort_values("datetime").reset_index(drop=True)
print("Datos: " + str(len(df)) + " velas M1 | " + str(df["datetime"].min().date())
      + " a " + str(df["datetime"].max().date()))
print("")

base = build_hft_features(df)
ms = build_microstructure_features(df)
feat = base.copy()
for col in MS_COLS:
    feat[col] = ms[col].values

base_cols = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
all_cols = base_cols + MS_COLS
feat = feat.dropna(subset=base_cols).reset_index(drop=True)
print("Features base: " + str(len(base_cols)) + " | + microestructura: " + str(len(MS_COLS))
      + " | total: " + str(len(all_cols)))
print("Velas validas: " + str(len(feat)))
print("")

op = feat["open"].to_numpy(float)
hi = feat["high"].to_numpy(float)
lo = feat["low"].to_numpy(float)
cl = feat["close"].to_numpy(float)
n = len(feat)

X_base = feat[base_cols].to_numpy(float)
X_full = feat[all_cols].to_numpy(float)
dirs = np.where(feat["kalman_z"].to_numpy(float) >= 0, 1.0, -1.0)


def build_safety_label(h, sl_pips):
    y = np.zeros(n - h - 1, dtype=int)
    for i in range(n - h - 1):
        ep = op[i + 1]
        w_hi = hi[i + 1:i + 1 + h].max()
        w_lo = lo[i + 1:i + 1 + h].min()
        if dirs[i] > 0:
            mae = (ep - w_lo) / PIP
        else:
            mae = (w_hi - ep) / PIP
        y[i] = 1 if mae < sl_pips else 0
    return y


def build_payoff_label(h, tp_pips, sl_pips):
    y = np.zeros(n - h - 1, dtype=int)
    for i in range(n - h - 1):
        ep = op[i + 1]
        d = dirs[i]
        w_hi = hi[i + 1:i + 1 + h]
        w_lo = lo[i + 1:i + 1 + h]
        tp_mkt = tp_pips * PIP + SPREAD_ZERO * PIP
        sl_mkt = sl_pips * PIP - SPREAD_ZERO * PIP
        if sl_mkt <= 0:
            continue
        if d > 0:
            hits_tp = w_hi >= ep + tp_mkt
            hits_sl = w_lo <= ep - sl_mkt
        else:
            hits_tp = w_lo <= ep - tp_mkt
            hits_sl = w_hi >= ep + sl_mkt
        first_tp = np.argmax(hits_tp) if hits_tp.any() else 10**6
        first_sl = np.argmax(hits_sl) if hits_sl.any() else 10**6
        y[i] = 1 if first_tp < first_sl else 0
    return y


def train_eval(X, y, h, frac=TRAIN_FRAC):
    nn = len(y)
    cut = int(nn * frac)
    train_end = cut - h
    test_start = cut + h
    if train_end < 500 or test_start >= nn:
        return None, None
    if len(np.unique(y[:train_end])) < 2 or len(np.unique(y[test_start:])) < 2:
        return None, None
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=500))
    clf.fit(X[:train_end], y[:train_end])
    p = clf.predict_proba(X[test_start:])[:, 1]
    auc = roc_auc_score(y[test_start:], p)
    return float(auc), p


print("=" * 110)
print(" A) SAFETY: AUC con 9 base vs 9+11 microestructura")
print("=" * 110)
print("{:<6} | {:>10} | {:>10} | {:>10} | {}".format("h", "AUC base", "AUC full", "delta", "veredicto"))
print("-" * 70)
for h in HORIZONS:
    y_safe = build_safety_label(h, SL_MAP[h])
    auc_b, _ = train_eval(X_base[:len(y_safe)], y_safe, h)
    auc_f, _ = train_eval(X_full[:len(y_safe)], y_safe, h)
    if auc_b is None or auc_f is None:
        print("{:<6} | datos insuficientes".format(str(h) + "m"))
        continue
    delta = auc_f - auc_b
    verdict = "MEJORA" if delta > 0.01 else ("EMPATA" if abs(delta) <= 0.01 else "EMPEORA")
    print("{:<6} | {:>10.4f} | {:>10.4f} | {:>+10.4f} | {}".format(
        str(h) + "m", auc_b, auc_f, delta, verdict))
print("")

print("=" * 110)
print(" B) DIRECCION (payoff): AUC con 9 base vs 9+11 microestructura")
print("=" * 110)
print("{:<6} | {:>10} | {:>10} | {:>10} | {}".format("h", "AUC base", "AUC full", "delta", "veredicto"))
print("-" * 70)
for h in HORIZONS:
    tp = SL_MAP[h] * 0.7
    sl = SL_MAP[h]
    y_pay = build_payoff_label(h, tp, sl)
    auc_b, _ = train_eval(X_base[:len(y_pay)], y_pay, h)
    auc_f, _ = train_eval(X_full[:len(y_pay)], y_pay, h)
    if auc_b is None or auc_f is None:
        print("{:<6} | datos insuficientes".format(str(h) + "m"))
        continue
    delta = auc_f - auc_b
    verdict = "MEJORA" if delta > 0.01 else ("EMPATA" if abs(delta) <= 0.01 else "EMPEORA")
    print("{:<6} | {:>10.4f} | {:>10.4f} | {:>+10.4f} | {}".format(
        str(h) + "m", auc_b, auc_f, delta, verdict))
print("")

print("=" * 110)
print(" C) PF con top 15% del modelo full (XM Zero)")
print("=" * 110)
for h in HORIZONS:
    tp = SL_MAP[h] * 0.7
    sl = SL_MAP[h]
    y_pay = build_payoff_label(h, tp, sl)
    _, p_full = train_eval(X_full[:len(y_pay)], y_pay, h)
    if p_full is None or len(p_full) < 50:
        continue
    cut = int(len(y_pay) * TRAIN_FRAC)
    test_start = cut + h
    th = np.percentile(p_full, 85)
    mask = p_full >= th
    pnls = []
    for idx in np.where(mask)[0]:
        i = test_start + idx
        if i + h + 1 >= n:
            continue
        d = dirs[i]
        ep = op[i + 1]
        tp_mkt = tp * PIP + SPREAD_ZERO * PIP
        sl_mkt = sl * PIP - SPREAD_ZERO * PIP
        w_hi = hi[i + 1:i + 1 + h]
        w_lo = lo[i + 1:i + 1 + h]
        if d > 0:
            hits_tp = w_hi >= ep + tp_mkt
            hits_sl = w_lo <= ep - sl_mkt
        else:
            hits_tp = w_lo <= ep - tp_mkt
            hits_sl = w_hi >= ep + sl_mkt
        first_tp = np.argmax(hits_tp) if hits_tp.any() else 10**6
        first_sl = np.argmax(hits_sl) if hits_sl.any() else 10**6
        if first_tp < first_sl:
            exit_px = ep + d * tp_mkt
        elif first_sl < first_tp:
            exit_px = ep - d * sl_mkt
        else:
            exit_px = cl[i + h]
        pnls.append((d * (exit_px - ep) - SPREAD_ZERO * PIP) / PIP)
    if len(pnls) < 30:
        continue
    arr = np.array(pnls)
    gp = arr[arr > 0].sum(); gl = -arr[arr < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    ci = block_bootstrap_ci(arr, block=5, n_boot=2000, seed=42)
    ci_str = "[" + format(ci["pf_lo"], ".2f") + "," + format(ci["pf_hi"], ".2f") + "]" if ci else "n/a"
    print("  h=" + str(h) + "m: n=" + str(len(arr)) + " | PF=" + format(pf, ".3f")
          + " | exp=" + format(arr.mean(), "+.3f") + " pips | IC95% PF=" + ci_str)

print("")
print("VEREDICTO: si AUC_full > AUC_base + 0.01 en A o B, microestructura aporta.")
