# _test_poisson_sl_v6.py
# Corrige los 2 problemas de v5:
# 1. mc_robust: conversion de unidades correcta + acotamiento probabilistico
# 2. safety_10m: 9 features originales (hurst_m1 + poisson_surge_p incluidas)
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.mc_robust import mc_first_passage

PIP = 0.01
HORIZON_MIN = 180
SL_PIPS = 30.0
PRIOR_M = 5

def assign_utc_session(hour):
    if 0 <= hour < 7: return "Asia_00_07"
    elif 7 <= hour < 12: return "London_07_12"
    elif 12 <= hour < 17: return "NY_12_17"
    elif 17 <= hour < 21: return "NY_Close_17_21"
    else: return "Off_Hours_21_00"

SPREAD_BY_SESSION = {"Asia_00_07": 1.2, "London_07_12": 1.0,
                     "NY_12_17": 1.0, "NY_Close_17_21": 1.3, "Off_Hours_21_00": 1.4}

import MetaTrader5 as mt5
if not mt5.initialize():
    raise SystemExit("Abre XM MT5 primero")
rates = mt5.copy_rates_from_pos("USDJPY#", mt5.TIMEFRAME_M1, 1, 90000)
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
df = df.set_index("datetime")

# Features (las 9 originales del pipeline)
df["log_ret"] = np.log(df["close"] / df["close"].shift(1))
df["rv60"] = df["log_ret"].rolling(60).std() * np.sqrt(60)
df["sigma_15m"] = df["log_ret"].rolling(15).std().fillna(1e-6)
df["vol_ratio"] = df["sigma_15m"] / df["rv60"].replace(0, 1e-6)
df["kalman_z"] = (df["close"] - df["close"].ewm(span=20).mean()) / (df["close"].ewm(span=20).std().bfill() + 1e-6)
df["mom_3m_z"] = (df["close"] - df["close"].shift(3)) / (df["close"] * df["sigma_15m"] * np.sqrt(3)).replace(0, 1e-6)
df["mom_10m_z"] = (df["close"] - df["close"].shift(10)) / (df["close"] * df["sigma_15m"] * np.sqrt(10)).replace(0, 1e-6)
df["entropy_m1"] = df["log_ret"].rolling(30).apply(lambda x: -np.sum(np.abs(x) / (np.abs(x).sum() + 1e-9) * np.log(np.abs(x) / (np.abs(x).sum() + 1e-9) + 1e-9)), raw=True).fillna(0.8)
df["poisson_ratio"] = df["tick_volume"].astype(float) / df["tick_volume"].astype(float).rolling(60).mean().shift(1).fillna(1.0)
# Las 2 que faltaban en v5:
df["hurst_m1"] = df["log_ret"].rolling(64).apply(lambda x: max(0.05, min(0.95, np.std(np.cumsum(x - x.mean())) / (np.std(x) * np.sqrt(len(x)) + 1e-9))), raw=True).fillna(0.5)
df["poisson_surge_p"] = df["poisson_ratio"].apply(lambda x: max(0.0, min(1.0, 1.0 - np.exp(-max(0.0, x - 1.0)))))

FEATURES = ["sigma_15m", "vol_ratio", "kalman_z", "mom_3m_z", "mom_10m_z",
            "entropy_m1", "poisson_ratio", "hurst_m1", "poisson_surge_p"]

opens = df["open"].to_numpy(float)
highs = df["high"].to_numpy(float)
lows = df["low"].to_numpy(float)
closes = df["close"].to_numpy(float)
timestamps = df.index
rv_edges = df["rv60"].quantile([0, 0.2, 0.4, 0.6, 0.8, 1.0]).to_numpy()

records = []
for i in range(60, len(df) - HORIZON_MIN, HORIZON_MIN):
    t_start = timestamps[i]
    if (timestamps[i + HORIZON_MIN - 1] - t_start).total_seconds() > (HORIZON_MIN + 15) * 60:
        continue
    session = assign_utc_session(t_start.hour)
    spread = SPREAD_BY_SESSION[session]
    entry_bid = opens[i]
    entry_long = entry_bid + spread * PIP
    mae_long = (entry_long - np.min(lows[i:i+HORIZON_MIN])) / PIP
    mae_short = (np.max(highs[i:i+HORIZON_MIN]) + spread * PIP - entry_bid) / PIP
    records.append({"timestamp": t_start, "session": session, "idx": i,
                    "rv60_quintile": int(pd.cut([df["rv60"].iloc[i]], bins=rv_edges, labels=[1,2,3,4,5])[0]) if not pd.isna(df["rv60"].iloc[i]) else 3,
                    "hit_long": int(mae_long >= SL_PIPS),
                    "hit_short": int(mae_short >= SL_PIPS),
                    **{f: df[f].iloc[i] for f in FEATURES}})

res = pd.DataFrame(records).dropna()
print("Ventanas validas: " + str(len(res)))
print("  P hit LONG: " + format(res["hit_long"].mean()*100, ".2f") + "%")
print("  P hit SHORT: " + format(res["hit_short"].mean()*100, ".2f") + "%")
print("")

split = int(len(res) * 0.70)
train = res.iloc[:split].copy()
test = res.iloc[split:].copy()

# Poisson Condicional
lam_long = train["hit_long"].mean()
lam_short = train["hit_short"].mean()
cond_l = train.groupby(["session", "rv60_quintile"])["hit_long"].agg(["sum", "count"]).reset_index()
cond_l["lambda"] = (cond_l["sum"] + PRIOR_M * lam_long) / (cond_l["count"] + PRIOR_M)
cond_s = train.groupby(["session", "rv60_quintile"])["hit_short"].agg(["sum", "count"]).reset_index()
cond_s["lambda"] = (cond_s["sum"] + PRIOR_M * lam_short) / (cond_s["count"] + PRIOR_M)
test = test.merge(cond_l[["session", "rv60_quintile", "lambda"]].rename(columns={"lambda": "lambda_long"}),
                  on=["session", "rv60_quintile"], how="left")
test = test.merge(cond_s[["session", "rv60_quintile", "lambda"]].rename(columns={"lambda": "lambda_short"}),
                  on=["session", "rv60_quintile"], how="left")
test["p_poisson_long"] = 1.0 - np.exp(-test["lambda_long"].fillna(lam_long))
test["p_poisson_short"] = 1.0 - np.exp(-test["lambda_short"].fillna(lam_short))

# safety_10m con las 9 features
X_train = train[FEATURES].fillna(0).to_numpy(float)
X_test = test[FEATURES].fillna(0).to_numpy(float)
clf_l = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_train, train["hit_long"])
clf_s = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_train, train["hit_short"])
test["p_safety_long"] = clf_l.predict_proba(X_test)[:, 1]
test["p_safety_short"] = clf_s.predict_proba(X_test)[:, 1]

# mc_robust CORREGIDO: conversion de unidades en precio, no en pips
def mc_p_hit_real(row, direction, n_paths=1000):
    i = int(row["idx"])
    seg = closes[max(0, i-60):i]
    if len(seg) < 10:
        return row["p_poisson_long"] if direction == "long" else row["p_poisson_short"]
    # Retornos en PRECIO (no log), para que las barreras esten en la misma unidad
    rets_price = np.diff(seg)
    sigma_h = float(np.std(rets_price) * np.sqrt(HORIZON_MIN))
    if sigma_h <= 0:
        return row["p_poisson_long"] if direction == "long" else row["p_poisson_short"]
    # sl_mult = cuantas sigmas_h son los 30 pips
    sl_mult = (SL_PIPS * PIP) / sigma_h
    # Acotar entre 0.5 y 5 sigmas para evitar saturacion
    sl_mult = float(np.clip(sl_mult, 0.5, 5.0))
    tp_mult = sl_mult  # simetrico para el evento "toca SL"
    mc = mc_first_passage(
        returns=rets_price, price=float(row.get("close", closes[i])),
        spread_price=SPREAD_BY_SESSION.get(row["session"], 1.2) * PIP,
        horizon_mins=HORIZON_MIN, tp_mult=tp_mult, sl_mult=sl_mult,
        n_paths=n_paths, block=10, seed=42, mode="block"
    )
    if mc is None:
        return row["p_poisson_long"] if direction == "long" else row["p_poisson_short"]
    # Acotar probabilidad entre 0.01 y 0.99 para evitar LogLoss infinito
    return float(np.clip(mc["prob_sl_pct"] / 100.0, 0.01, 0.99))

test["p_mc_long"] = test.apply(lambda r: mc_p_hit_real(r, "long"), axis=1)
test["p_mc_short"] = test.apply(lambda r: mc_p_hit_real(r, "short"), axis=1)

print("=" * 100)
print(" COMPARACION FINAL v6: 3 METODOS CORREGIDOS SOBRE XM MT5")
print("=" * 100)
print("")

for direction in ["long", "short"]:
    y = test["hit_" + direction].values
    p_emp = y.mean()
    print("=== " + direction.upper() + " | N test: " + str(len(test)) + " | P emp: " + format(p_emp*100, ".2f") + "% ===")
    print("{:<12} | {:>10} | {:>10} | {:>10} | {:>10}".format("Metodo", "Err (pp)", "Brier", "LogLoss", "AUC"))
    print("-" * 62)
    for name, col in [("Poisson", "p_poisson_" + direction), ("safety_10m", "p_safety_" + direction), ("mc_robust", "p_mc_" + direction)]:
        p = test[col].values
        err = abs(p.mean() - p_emp) * 100
        brier = brier_score_loss(y, p)
        logloss = log_loss(y, np.clip(p, 1e-6, 1-1e-6))
        auc = roc_auc_score(y, p) if len(np.unique(y)) > 1 else 0.5
        print("{:<12} | {:>9.2f}pp | {:>10.4f} | {:>10.4f} | {:>10.4f}".format(name, err, brier, logloss, auc))
    print("")
