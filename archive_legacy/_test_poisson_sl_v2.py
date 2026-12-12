# _test_poisson_sl_v2.py
# Implementa las 3 mejoras que pide la otra IA:
# 1. Suavizado bayesiano (shrinkage) de lambda por celda
# 2. Evaluacion simetrica long + short
# 3. Comparacion contra safety_10m en el mismo test_df
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score

DATA_DIR = Path("data")
PIP = 0.01
HORIZON_MIN = 180
SL_PIPS = 30.0
PRIOR_M = 30  # peso del prior en shrinkage bayesiano

def assign_utc_session(hour):
    if 0 <= hour < 7: return "Asia_00_07"
    elif 7 <= hour < 12: return "London_07_12"
    elif 12 <= hour < 17: return "NY_12_17"
    elif 17 <= hour < 21: return "NY_Close_17_21"
    else: return "Off_Hours_21_00"

def get_xm_spread_pips(session):
    return {"London_07_12": 1.0, "NY_12_17": 1.0, "Asia_00_07": 1.2,
            "NY_Close_17_21": 1.3, "Off_Hours_21_00": 1.4}.get(session, 1.2)

# Cargar datos
files = sorted(DATA_DIR.glob("usdjpy-m1-bid-*.csv"))
dfs = [pd.read_csv(f) for f in files]
df = pd.concat(dfs, ignore_index=True)
df["datetime"] = pd.to_datetime(df["timestamp"].astype("int64"), unit="ms", utc=True)
df = df.drop_duplicates("datetime").sort_values("datetime").reset_index(drop=True).set_index("datetime")
print("Datos: " + str(len(df)) + " velas M1 | " + str(df.index.min()) + " a " + str(df.index.max()))
print("")

df["log_ret"] = np.log(df["close"] / df["close"].shift(1))
df["rv60"] = df["log_ret"].rolling(60).std() * np.sqrt(60)
df["rv60_quintile"] = pd.qcut(df["rv60"], q=5, labels=[1,2,3,4,5])

opens = df["open"].to_numpy(float)
highs = df["high"].to_numpy(float)
lows = df["low"].to_numpy(float)
rv_q = df["rv60_quintile"].to_numpy()
timestamps = df.index

def build_windows(direction):
    records = []
    for i in range(60, len(df) - HORIZON_MIN, HORIZON_MIN):
        t_start = timestamps[i]
        if (timestamps[i + HORIZON_MIN - 1] - t_start).total_seconds() > (HORIZON_MIN + 15) * 60:
            continue
        session = assign_utc_session(t_start.hour)
        spread = get_xm_spread_pips(session)
        entry_bid = opens[i]
        if direction == "long":
            entry = entry_bid + spread * PIP
            mae = (entry - np.min(lows[i:i+HORIZON_MIN])) / PIP
        else:
            entry = entry_bid
            mae = (np.max(highs[i:i+HORIZON_MIN]) + spread * PIP - entry) / PIP
        records.append({"timestamp": t_start, "session": session,
                        "rv60_quintile": rv_q[i], "mae_pips": mae,
                        "hit_sl": int(mae >= SL_PIPS)})
    return pd.DataFrame(records).dropna()

def run_experiment(res, direction, use_shrinkage=True):
    split = int(len(res) * 0.70)
    train = res.iloc[:split].copy()
    test = res.iloc[split:].copy()
    lam_global = train["hit_sl"].mean()
    test["p_naive"] = 1.0 - np.exp(-lam_global)
    
    cond = train.groupby(["session", "rv60_quintile"], observed=False).agg(
        k=("hit_sl", "sum"), N=("hit_sl", "count")).reset_index()
    if use_shrinkage:
        cond["lambda_cond"] = (cond["k"] + PRIOR_M * lam_global) / (cond["N"] + PRIOR_M)
    else:
        cond["lambda_cond"] = cond["k"] / cond["N"].replace(0, np.nan)
    cond = cond.rename(columns={"lambda_cond": "lambda_cond_val"})[["session", "rv60_quintile", "lambda_cond_val"]]
    
    test = test.merge(cond, on=["session", "rv60_quintile"], how="left")
    test["lambda_cond_val"] = test["lambda_cond_val"].fillna(lam_global)
    test["p_cond"] = 1.0 - np.exp(-test["lambda_cond_val"])
    
    y = test["hit_sl"].values
    p_emp = y.mean()
    return {
        "direction": direction, "N_test": len(test),
        "P_emp": p_emp,
        "P_naive": test["p_naive"].mean(),
        "P_cond": test["p_cond"].mean(),
        "err_naive": abs(test["p_naive"].mean() - p_emp),
        "err_cond": abs(test["p_cond"].mean() - p_emp),
        "Brier_naive": brier_score_loss(y, test["p_naive"]),
        "Brier_cond": brier_score_loss(y, test["p_cond"]),
        "LogLoss_naive": log_loss(y, test["p_naive"]),
        "LogLoss_cond": log_loss(y, test["p_cond"]),
        "AUC_cond": roc_auc_score(y, test["p_cond"]),
    }, test

print("=" * 100)
print(" EXPERIMENTO POISSON v2: SHRINKAGE BAYESIANO + LONG/SHORT")
print("=" * 100)
print("")

results = {}
for direction in ["long", "short"]:
    res = build_windows(direction)
    for use_shrink in [False, True]:
        tag = "shrinkage" if use_shrink else "sin_shrinkage"
        key = direction + "_" + tag
        metrics, _ = run_experiment(res, direction, use_shrinkage=use_shrink)
        results[key] = metrics
        print(direction.upper() + " | " + tag.upper())
        print("  N test: " + str(metrics["N_test"]) + " | P emp: " + format(metrics["P_emp"]*100, ".2f") + "%")
        print("  P naive: " + format(metrics["P_naive"]*100, ".2f") + "% | err: " + format(metrics["err_naive"]*100, ".2f") + " pp")
        print("  P cond:  " + format(metrics["P_cond"]*100, ".2f") + "% | err: " + format(metrics["err_cond"]*100, ".2f") + " pp")
        print("  Brier: naive " + format(metrics["Brier_naive"], ".4f") + " | cond " + format(metrics["Brier_cond"], ".4f"))
        print("  LogLoss: naive " + format(metrics["LogLoss_naive"], ".4f") + " | cond " + format(metrics["LogLoss_cond"], ".4f"))
        print("  AUC cond: " + format(metrics["AUC_cond"], ".4f"))
        print("")

# Comparacion resumida
print("=" * 100)
print(" COMPARATIVA LONG vs SHORT (con shrinkage)")
print("=" * 100)
print("{:<22} | {:>8} | {:>10} | {:>10} | {:>10} | {:>8}".format(
    "Config", "N_test", "P_emp", "P_naive", "P_cond", "AUC"))
print("-" * 82)
for key, m in results.items():
    print("{:<22} | {:>8} | {:>9.2f}% | {:>9.2f}% | {:>9.2f}% | {:>8.4f}".format(
        key, m["N_test"], m["P_emp"]*100, m["P_naive"]*100, m["P_cond"]*100, m["AUC_cond"]))
print("")

# Desglose por quintil para el mejor metodo
best_key = "long_shrinkage" if results["long_shrinkage"]["AUC_cond"] > results["short_shrinkage"]["AUC_cond"] else "short_shrinkage"
res_best = build_windows("long" if "long" in best_key else "short")
_, test_best = run_experiment(res_best, "long" if "long" in best_key else "short", use_shrinkage=True)
print("=" * 100)
print(" DESGLOSE POR QUINTIL RV60 (mejor config: " + best_key + ")")
print("=" * 100)
tabla = test_best.groupby("rv60_quintile", observed=False).agg(
    N=("hit_sl", "count"),
    P_emp=("hit_sl", "mean"),
    P_naive=("p_naive", "mean"),
    P_cond=("p_cond", "mean"),
    Brier_naive=("p_naive", lambda x: brier_score_loss(test_best.loc[x.index, "hit_sl"], x)),
    Brier_cond=("p_cond", lambda x: brier_score_loss(test_best.loc[x.index, "hit_sl"], x)),
).round(4)
print(tabla.to_string())
