import numpy as np
import pandas as pd
from pathlib import Path
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.rough_vol import compute_rough_vol_features
from xm_forex.regime_features import add_regime_features

CACHE = Path("data/features_base_duka.parquet")
feat = pd.read_parquet(CACHE)
feat["datetime"] = pd.to_datetime(feat["datetime"], utc=True)
print("feat inicial: " + str(len(feat)) + " filas")
print("Columnas feat: " + str(list(feat.columns[:10])) + "...")
print("")

# Paso 1: rough_vol
rv = compute_rough_vol_features(feat)
print("Despues rough_vol: " + str(len(rv)) + " filas")
print("  rfsv_log_rv NaN: " + str(rv["rfsv_log_rv"].isna().sum()))
print("  rfsv_pred_sd NaN: " + str(rv["rfsv_pred_sd"].isna().sum()))
print("")

# Paso 2: regime
reg = add_regime_features(rv)
print("Despues regime: " + str(len(reg)) + " filas")
for c in ["sess_london", "sess_ny", "rv60_quintile", "adx_m1"]:
    if c in reg.columns:
        print("  " + c + " NaN: " + str(reg[c].isna().sum()))
print("")

# Paso 3: columnas 4H
cl = reg["close"].astype(float)
ema_4h_fast = cl.ewm(span=240 * 12).mean()
ema_4h_slow = cl.ewm(span=240 * 30).mean()
atr_4h = (reg["high"].astype(float) - reg["low"].astype(float)).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
reg["slow_trend_z"] = (ema_4h_fast - ema_4h_slow) / atr_4h
reg["ema200_4h_z"] = (cl - cl.ewm(span=240 * 200).mean()) / atr_4h
reg["ou_reversion_z"] = (cl - cl.rolling(60).mean()) / cl.rolling(60).std().bfill().replace(0, 1e-6)

FCOLS = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
         "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z",
         "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc",
         "sess_london", "sess_ny", "rv60_quintile", "adx_m1",
         "ema200_4h_z", "ou_reversion_z"]

print("=== Diagnostico FCOLS ===")
for c in FCOLS:
    if c in reg.columns:
        n_nan = int(reg[c].isna().sum())
        n_total = len(reg)
        pct = n_nan / n_total * 100
        flag = " <-- PROBLEMA" if pct > 50 else ""
        print("  " + c + ": NaN " + str(n_nan) + "/" + str(n_total) + " (" + format(pct, ".1f") + "%)" + flag)
    else:
        print("  " + c + ": NO EXISTE EN EL DATAFRAME")

sub = reg.dropna(subset=FCOLS).reset_index(drop=True)
print("")
print("sub despues dropna: " + str(len(sub)) + " filas")
if len(sub) == 0:
    print("PROBLEMA: dropna dejo sub VACIO. Alguna columna tiene 100% NaN.")
elif len(sub) < 5000:
    print("PROBLEMA: sub tiene menos de 5000 filas, el walk-forward no puede correr.")
else:
    print("OK: sub tiene suficientes filas para walk-forward.")
