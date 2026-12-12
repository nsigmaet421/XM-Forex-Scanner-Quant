import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.rough_vol import compute_rough_vol_features
from xm_forex.regime_features import add_regime_features

CACHE = Path("data/features_base_duka.parquet")
feat = pd.read_parquet(CACHE)
feat["datetime"] = pd.to_datetime(feat["datetime"], utc=True)

sub = add_regime_features(compute_rough_vol_features(feat)).reset_index(drop=True)
cl = sub["close"].astype(float)
ema_4h_fast = cl.ewm(span=240 * 12).mean()
ema_4h_slow = cl.ewm(span=240 * 30).mean()
atr_4h = (sub["high"].astype(float) - sub["low"].astype(float)).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
sub["ema200_4h_z"] = (cl - cl.ewm(span=240 * 200).mean()) / atr_4h
sub["ou_reversion_z"] = (cl - cl.rolling(60).mean()) / cl.rolling(60).std().bfill().replace(0, 1e-6)

FCOLS = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
         "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z",
         "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc",
         "sess_london", "sess_ny", "rv60_quintile", "adx_m1",
         "ema200_4h_z", "ou_reversion_z"]
sub = sub.dropna(subset=FCOLS).reset_index(drop=True)

PIP = 0.01
SPREAD = 1.30
H = 180
n_len = len(sub) - H - 1
fold_bounds = np.linspace(int(n_len * 0.40), n_len, 6, dtype=int)

op = sub["open"].to_numpy(float)
cl_arr = sub["close"].to_numpy(float)
dirs = np.where(sub["kalman_z"].to_numpy(float) >= 0, 1.0, -1.0)
X_all = sub[FCOLS].to_numpy(float)
ent = sub["entropy_m1"].to_numpy(float)
poi = sub["poisson_ratio"].to_numpy(float)
sess_ok = (sub["sess_london"].to_numpy(float) + sub["sess_ny"].to_numpy(float)) > 0
ema4_z = sub["ema200_4h_z"].to_numpy(float)

print("=" * 90)
print(" DIAGNOSTICO DEL LOOP DE FOLDS")
print("=" * 90)
print("n_len: " + str(n_len))
print("fold_bounds: " + str(fold_bounds.tolist()))
print("")

for f_i in range(5):
    tr_end = int(fold_bounds[f_i]) - H
    te_start = int(fold_bounds[f_i]) + H
    te_end = int(fold_bounds[f_i + 1])
    print("--- Fold " + str(f_i + 1) + " ---")
    print("  tr_end=" + str(tr_end) + " | te_start=" + str(te_start) + " | te_end=" + str(te_end))
    
    if tr_end < 5000:
        print("  SKIP: tr_end < 5000")
        continue
    if te_end <= te_start + 300:
        print("  SKIP: te_end <= te_start + 300")
        continue
    
    # Cuantos trades potenciales hay (sin filtros)
    n_sess = int(sess_ok[te_start:te_end].sum())
    n_poi = int((poi[te_start:te_end] >= 1.05).sum())
    n_ent = int((ent[te_start:te_end] < 0.96).sum())
    n_macro_buy = int(((dirs[te_start:te_end] > 0) & (ema4_z[te_start:te_end] > -0.5)).sum())
    n_macro_sell = int(((dirs[te_start:te_end] < 0) & (ema4_z[te_start:te_end] < 0.5)).sum())
    print("  sess_ok: " + str(n_sess) + " | poi>=1.05: " + str(n_poi) + " | ent<0.96: " + str(n_ent))
    print("  macro BUY: " + str(n_macro_buy) + " | macro SELL: " + str(n_macro_sell))
    
    # Cuantos trades con ML + filtros
    y_tr = np.array([1 if (((cl_arr[i+H] - op[i+1]) if dirs[i] > 0 else (op[i+1] - cl_arr[i+H])) / PIP) > SPREAD * 1.2 else 0 for i in range(tr_end)], dtype=int)
    print("  y_tr positivos: " + str(int(y_tr.sum())) + "/" + str(len(y_tr)))
    
    if len(np.unique(y_tr)) < 2:
        print("  SKIP: y_tr tiene una sola clase")
        continue
    
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:tr_end], y_tr)
    th_ml = float(np.percentile(clf.predict_proba(X_all[:tr_end])[:, 1], 75))
    probs_oos = clf.predict_proba(X_all[te_start:te_end])[:, 1]
    
    n_ml = int((probs_oos >= th_ml).sum())
    print("  th_ml: " + format(th_ml, ".3f") + " | probs_oos >= th_ml: " + str(n_ml) + "/" + str(len(probs_oos)))
    
    # Combinacion de todos los filtros
    mask_combined = np.ones(te_end - te_start, dtype=bool)
    mask_combined &= sess_ok[te_start:te_end]
    mask_combined &= (poi[te_start:te_end] >= 1.05)
    mask_combined &= (ent[te_start:te_end] < 0.96)
    mask_combined &= ((dirs[te_start:te_end] > 0) & (ema4_z[te_start:te_end] > -0.5)) | ((dirs[te_start:te_end] < 0) & (ema4_z[te_start:te_end] < 0.5))
    mask_combined &= (probs_oos >= th_ml)
    n_combined = int(mask_combined.sum())
    print("  Filtros combinados: " + str(n_combined) + " barras pasan todos")
    
    if n_combined == 0:
        print("  --> PROBLEMA: ningun trade pasa los filtros en este fold")
    print("")
