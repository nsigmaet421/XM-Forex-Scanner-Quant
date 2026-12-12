import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, r2_score
from xm_forex.indicators import kalman_filter

if not mt5.initialize():
    print("Abre primero XM Global MT5.")
    raise SystemExit()

print("=" * 94)
print(" LABORATORIO BLIND: PRONOSTICO DE DESVIACION ESTANDAR Y SEGURIDAD (NO ATRAPADO / NO STOP)")
print("=" * 94)

sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
pip = 0.01
spread_pips = (float(info.spread) * float(info.point)) / pip

close = df["close"].astype(float)
ret_pips = close.diff().fillna(0.0) / pip

# Features causales de volatilidad y microestructura (sin mirar futuro)
df["sd_5m"] = ret_pips.rolling(5).std().fillna(0.5)
df["sd_15m"] = ret_pips.rolling(15).std().fillna(0.5)
df["sd_60m"] = ret_pips.rolling(60).std().fillna(0.5)
df["ewma_sd"] = ret_pips.ewm(span=20).std().fillna(0.5)
df["vol_accel"] = df["sd_5m"] / df["sd_60m"].replace(0, 0.1)

tv = df["tick_volume"].astype(float).clip(lower=1.0)
lam = tv.rolling(60).mean().shift(1).fillna(tv.mean()).clip(lower=1.0)
df["poisson_ratio"] = tv / lam
_, k_vel = kalman_filter(close)
df["kalman_pips"] = k_vel / pip
df["hour_sin"] = np.sin(2.0 * np.pi * df["datetime"].dt.hour / 24.0)
df["hour_cos"] = np.cos(2.0 * np.pi * df["datetime"].dt.hour / 24.0)

fcols = ["sd_5m", "sd_15m", "sd_60m", "ewma_sd", "vol_accel", "poisson_ratio", "kalman_pips", "hour_sin", "hour_cos"]
sub = df.dropna(subset=fcols).reset_index(drop=True)

X_all = sub[fcols].to_numpy(float)
op = sub["open"].to_numpy(float)
hi = sub["high"].to_numpy(float)
lo = sub["low"].to_numpy(float)
cl = sub["close"].to_numpy(float)
dirs = np.where(sub["kalman_pips"].to_numpy(float) >= 0, 1.0, -1.0)

cut = int(len(sub) * 0.65)
print(f"Activo: {sym} | Velas M1: {len(sub)} | Spread real XM: {spread_pips:.2f} pips | Split Blind: 65% Train / 35% OOS")
print(f"\n{'Horizonte':10s} | {'Umbral SL':10s} | {'R2 Pronostico SD':16s} | {'AUC Seguridad':13s} | {'P(Seguro) Base':14s} | {'P(Seguro) Filtro ML':19s} | {'P(Verde Neto > Spread)':22s}")
print("-" * 118)

# Umbrales de Stop realistas por horizonte (pips)
sl_map = {1: 2.0, 10: 6.0, 60: 15.0, 120: 22.0}

for h, sl_pips in sl_map.items():
    train_end = cut - h
    test_start = cut + h  # Purga + Embargo estricto de h minutos

    n_tot = len(sub) - h - 1
    real_sd_fut = np.zeros(n_tot, dtype=float)
    y_safe = np.zeros(n_tot, dtype=int)      # 1 = NO toca SL adverso en todo el lapso h
    y_green = np.zeros(n_tot, dtype=int)     # 1 = Si alcanza ganancia neta > spread dentro de h

    for i in range(n_tot):
        ep = op[i + 1]
        w_hi = hi[i + 1:i + 1 + h].max()
        w_lo = lo[i + 1:i + 1 + h].min()
        w_cl = cl[i + 1:i + 1 + h]
        real_sd_fut[i] = float(np.std(np.diff(np.insert(w_cl, 0, ep)) / pip)) if h > 1 else abs(w_cl[0] - ep) / pip

        if dirs[i] > 0:
            mae = (ep - w_lo) / pip
            mfe = (w_hi - ep) / pip
        else:
            mae = (w_hi - ep) / pip
            mfe = (ep - w_lo) / pip

        y_safe[i] = 1 if mae < sl_pips else 0
        y_green[i] = 1 if (mfe > spread_pips * 1.3 and mae < sl_pips) else 0

    # 1. Modelo Regresion Ridge para pronosticar la Desviacion Estandar futura en pips
    reg_sd = make_pipeline(StandardScaler(), Ridge(alpha=10.0)).fit(X_all[:train_end], real_sd_fut[:train_end])
    sd_pred_oos = reg_sd.predict(X_all[test_start:n_tot])
    r2_sd = float(r2_score(real_sd_fut[test_start:n_tot], sd_pred_oos))

    # 2. Modelo Logistico para pronosticar Seguridad (no tocar SL / no quedar atrapado en negativo)
    clf_safe = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:train_end], y_safe[:train_end])
    prob_safe_oos = clf_safe.predict_proba(X_all[test_start:n_tot])[:, 1]
    auc_safe = float(roc_auc_score(y_safe[test_start:n_tot], prob_safe_oos))

    # 3. Modelo Logistico para pronosticar Verde Neto (> spread) sin tocar SL
    clf_green = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:train_end], y_green[:train_end])
    prob_green_oos = clf_green.predict_proba(X_all[test_start:n_tot])[:, 1]

    # Evaluar en el 35% OOS ciego cuando el filtro de seguridad selecciona el Top 25% de momentos mas seguros
    th_safe = float(np.percentile(clf_safe.predict_proba(X_all[:train_end])[:, 1], 75))
    mask_ok = prob_safe_oos >= th_safe

    base_safe_pct = float(y_safe[test_start:n_tot].mean() * 100.0)
    filt_safe_pct = float(y_safe[test_start:n_tot][mask_ok].mean() * 100.0) if mask_ok.sum() > 0 else 0.0
    filt_green_pct = float(y_green[test_start:n_tot][mask_ok].mean() * 100.0) if mask_ok.sum() > 0 else 0.0

    print(f"{str(h)+' min':10s} | {sl_pips:6.1f} pip | {r2_sd:15.3f}  | {auc_safe:13.3f} | {base_safe_pct:12.1f}%  | {filt_safe_pct:17.1f}%  | {filt_green_pct:20.1f}%")
