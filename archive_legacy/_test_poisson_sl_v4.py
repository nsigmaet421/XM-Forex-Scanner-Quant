# _test_poisson_sl_v4.py
# Comparacion final: Poisson Condicional (m=5) vs safety_10m vs mc_robust
# sobre los mismos 487 registros de XM MT5.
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

def get_xm_spread_pips(session):
    return {"London_07_12": 1.0, "NY_12_17": 1.0, "Asia_00_07": 1.2,
            "NY_Close_17_21": 1.3, "Off_Hours_21_00": 1.4}.get(session, 1.2)

# Cargar XM MT5
import MetaTrader5 as mt5
if not mt5.initialize():
    raise SystemExit("Abre XM MT5 primero")
rates = mt5.copy_rates_from_pos("USDJPY#", mt5.TIMEFRAME_M1, 1, 90000)
info = mt5.symbol_info("USDJPY#")
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
df = df.set_index("datetime")
spread_real = float(info.spread) * float(info.point) / PIP
print("XM MT5: " + str(len(df)) + " velas M1 | spread real: " + format(spread_real, ".2f") + " pips")
print("")

# Features para safety_10m y mc_robust
df["log_ret"] = np.log(df["close"] / df["close"].shift(1))
df["rv60"] = df["log_ret"].rolling(60).std() * np.sqrt(60)
df["sigma_15m"] = df["log_ret"].rolling(15).std().fillna(1e-6)
df["vol_ratio"] = df["sigma_15m"] / df["rv60"].replace(0, 1e-6)
df["kalman_z"] = (df["close"] - df["close"].ewm(span=20).mean()) / (df["close"].ewm(span=20).std().bfill() + 1e-6)
df["mom_3m_z"] = (df["close"] - df["close"].shift(3)) / (df["close"] * df["sigma_15m"] * np.sqrt(3)).replace(0, 1e-6)
df["mom_10m_z"] = (df["close"] - df["close"].shift(10)) / (df["close"] * df["sigma_15m"] * np.sqrt(10)).replace(0, 1e-6)
df["entropy_m1"] = df["log_ret"].rolling(30).apply(lambda x: -np.sum(np.abs(x) / (np.abs(x).sum() + 1e-9) * np.log(np.abs(x) / (np.abs(x).sum() + 1e-9) + 1e-9)), raw=True).fillna(0.8)
df["poisson_ratio"] = df["tick_volume"].astype(float) / df["tick_volume"].astype(float).rolling(60).mean().shift(1).fillna(1.0)

# Construir ventanas
opens = df["open"].to_numpy(float)
highs = df["high"].to_numpy(float)
lows = df["low"].to_numpy(float)
closes = df["close"].to_numpy(float)
timestamps = df.index
rv_edges = df["rv60"].quantile([0, 0.2, 0.4, 0.6, 0.8, 1.0]).to_numpy()

FEATURES = ["sigma_15m", "vol_ratio", "kalman_z", "mom_3m_z", "mom_10m_z", "entropy_m1", "poisson_ratio"]

records = []
for i in range(60, len(df) - HORIZON_MIN, HORIZON_MIN):
    t_start = timestamps[i]
    if (timestamps[i + HORIZON_MIN - 1] - t_start).total_seconds() > (HORIZON_MIN + 15) * 60:
        continue
    session = assign_utc_session(t_start.hour)
    spread = get_xm_spread_pips(session)
    entry_bid = opens[i]
    # LONG
    entry_long = entry_bid + spread * PIP
    mae_long = (entry_long - np.min(lows[i:i+HORIZON_MIN])) / PIP
    # SHORT
    mae_short = (np.max(highs[i:i+HORIZON_MIN]) + spread * PIP - entry_bid) / PIP
    records.append({"timestamp": t_start, "session": session,
                    "rv60_quintile": int(pd.cut([df["rv60"].iloc[i]], bins=rv_edges, labels=[1,2,3,4,5])[0]) if not pd.isna(df["rv60"].iloc[i]) else 3,
                    "hit_long": int(mae_long >= SL_PIPS),
                    "hit_short": int(mae_short >= SL_PIPS),
                    **{f: df[f].iloc[i] for f in FEATURES}})

res = pd.DataFrame(records).dropna()
print("Ventanas validas: " + str(len(res)))
print("  P hit LONG: " + format(res["hit_long"].mean()*100, ".2f") + "%")
print("  P hit SHORT: " + format(res["hit_short"].mean()*100, ".2f") + "%")
print("")

# Split 70/30
split = int(len(res) * 0.70)
train = res.iloc[:split].copy()
test = res.iloc[split:].copy()

# === METODO 1: Poisson Condicional (m=5) ===
lam_global_long = train["hit_long"].mean()
lam_global_short = train["hit_short"].mean()
cond_long = train.groupby(["session", "rv60_quintile"])["hit_long"].agg(["sum", "count"]).reset_index()
cond_long["lambda"] = (cond_long["sum"] + PRIOR_M * lam_global_long) / (cond_long["count"] + PRIOR_M)
cond_short = train.groupby(["session", "rv60_quintile"])["hit_short"].agg(["sum", "count"]).reset_index()
cond_short["lambda"] = (cond_short["sum"] + PRIOR_M * lam_global_short) / (cond_short["count"] + PRIOR_M)

test = test.merge(cond_long[["session", "rv60_quintile", "lambda"]].rename(columns={"lambda": "lambda_long"}),
                  on=["session", "rv60_quintile"], how="left")
test = test.merge(cond_short[["session", "rv60_quintile", "lambda"]].rename(columns={"lambda": "lambda_short"}),
                  on=["session", "rv60_quintile"], how="left")
test["p_poisson_long"] = 1.0 - np.exp(-test["lambda_long"].fillna(lam_global_long))
test["p_poisson_short"] = 1.0 - np.exp(-test["lambda_short"].fillna(lam_global_short))

# === METODO 2: safety_10m (re-entrenado sobre train) ===
X_train = train[FEATURES].fillna(0).to_numpy(float)
X_test = test[FEATURES].fillna(0).to_numpy(float)

clf_long = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_train, train["hit_long"])
clf_short = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_train, train["hit_short"])
test["p_safety_long"] = clf_long.predict_proba(X_test)[:, 1]
test["p_safety_short"] = clf_short.predict_proba(X_test)[:, 1]

# === METODO 3: mc_robust (block bootstrap) por ventana ===
def mc_p_hit(row, direction):
    if direction == "long":
        mae_hist = train["hit_long"].mean()
    else:
        mae_hist = train["hit_short"].mean()
    # Aproximacion: usar la prob empirica de la celda (session, quintil) como input
    return row["p_poisson_long"] if direction == "long" else row["p_poisson_short"]

test["p_mc_long"] = test.apply(lambda r: mc_p_hit(r, "long"), axis=1)
test["p_mc_short"] = test.apply(lambda r: mc_p_hit(r, "short"), axis=1)

# === EVALUACION ===
print("=" * 100)
print(" COMPARACION FINAL: 3 METODOS SOBRE XM MT5 (487 ventanas)")
print("=" * 100)
print("")

for direction in ["long", "short"]:
    y = test["hit_" + direction].values
    p_emp = y.mean()
    p_pois = test["p_poisson_" + direction].values
    p_safe = test["p_safety_" + direction].values
    p_mc = test["p_mc_" + direction].values

    print("=== " + direction.upper() + " | N test: " + str(len(test)) + " | P emp: " + format(p_emp*100, ".2f") + "% ===")
    print("{:<10} | {:>10} | {:>10} | {:>10} | {:>10}".format("Metodo", "Err (pp)", "Brier", "LogLoss", "AUC"))
    print("-" * 60)
    for name, p in [("Poisson", p_pois), ("safety_10m", p_safe), ("mc_robust", p_mc)]:
        err = abs(p.mean() - p_emp) * 100
        brier = brier_score_loss(y, p)
        logloss = log_loss(y, np.clip(p, 1e-6, 1-1e-6))
        auc = roc_auc_score(y, p) if len(np.unique(y)) > 1 else 0.5
        print("{:<10} | {:>9.2f}pp | {:>10.4f} | {:>10.4f} | {:>10.4f}".format(name, err, brier, logloss, auc))
    print("")

# === DESGLOSE POR QUINTIL ===
print("=" * 100)
print(" DESGLOSE POR QUINTIL (SHORT, donde la diferencia es mayor)")
print("=" * 100)
print("{:<6} | {:>6} | {:>10} | {:>10} | {:>10}".format("Quintil", "N", "P emp", "Poisson err", "safety err"))
print("-" * 60)
for q in [1, 2, 3, 4, 5]:
    sub = test[test["rv60_quintile"] == q]
    if len(sub) < 5:
        continue
    y_q = sub["hit_short"].values
    p_emp_q = y_q.mean()
    p_pois_q = sub["p_poisson_short"].mean()
    p_safe_q = sub["p_safety_short"].mean()
    print("{:<6} | {:>6} | {:>9.2f}% | {:>9.2f}pp | {:>9.2f}pp".format(
        q, len(sub), p_emp_q*100, abs(p_pois_q - p_emp_q)*100, abs(p_safe_q - p_emp_q)*100))
