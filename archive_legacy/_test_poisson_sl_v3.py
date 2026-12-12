# _test_poisson_sl_v3.py
# Implementa los 3 ajustes que pide la otra IA:
# 1. Prior m reducido (5, 10, 20, 30) para comparar
# 2. Quintiles de rv60 calculados SOLO con train (sin leakage)
# 3. Evaluacion separada en Dukascopy (2 años) y XM MT5 (3 meses)
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score

DATA_DIR = Path("data")
PIP = 0.01
HORIZON_MIN = 180
SL_PIPS = 30.0
PRIORS = [5, 10, 20, 30]

def assign_utc_session(hour):
    if 0 <= hour < 7: return "Asia_00_07"
    elif 7 <= hour < 12: return "London_07_12"
    elif 12 <= hour < 17: return "NY_12_17"
    elif 17 <= hour < 21: return "NY_Close_17_21"
    else: return "Off_Hours_21_00"

def get_xm_spread_pips(session):
    return {"London_07_12": 1.0, "NY_12_17": 1.0, "Asia_00_07": 1.2,
            "NY_Close_17_21": 1.3, "Off_Hours_21_00": 1.4}.get(session, 1.2)

def load_dukascopy():
    files = sorted(DATA_DIR.glob("usdjpy-m1-bid-*.csv"))
    dfs = [pd.read_csv(f) for f in files]
    df = pd.concat(dfs, ignore_index=True)
    df["datetime"] = pd.to_datetime(df["timestamp"].astype("int64"), unit="ms", utc=True)
    df = df.drop_duplicates("datetime").sort_values("datetime").reset_index(drop=True).set_index("datetime")
    return df

def load_xm_mt5():
    try:
        import MetaTrader5 as mt5
        if not mt5.initialize():
            return None
        rates = mt5.copy_rates_from_pos("USDJPY#", mt5.TIMEFRAME_M1, 1, 90000)
        mt5.shutdown()
        if rates is None or len(rates) < 20000:
            return None
        df = pd.DataFrame(rates)
        df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
        df = df.set_index("datetime")
        return df[["open", "high", "low", "close"]]
    except Exception:
        return None

def build_windows(df, direction, rv_quintile_edges=None):
    df = df.copy()
    df["log_ret"] = np.log(df["close"] / df["close"].shift(1))
    df["rv60"] = df["log_ret"].rolling(60).std() * np.sqrt(60)
    if rv_quintile_edges is None:
        rv_quintile_edges = df["rv60"].quantile([0, 0.2, 0.4, 0.6, 0.8, 1.0]).to_numpy()
    df["rv60_quintile"] = pd.cut(df["rv60"], bins=rv_quintile_edges, labels=[1,2,3,4,5], include_lowest=True)

    opens = df["open"].to_numpy(float)
    highs = df["high"].to_numpy(float)
    lows = df["low"].to_numpy(float)
    rv_q = df["rv60_quintile"].to_numpy()
    timestamps = df.index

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
    return pd.DataFrame(records).dropna(), rv_quintile_edges

def run_experiment(res, direction, prior_m):
    split = int(len(res) * 0.70)
    train = res.iloc[:split].copy()
    test = res.iloc[split:].copy()
    lam_global = train["hit_sl"].mean()
    test["p_naive"] = 1.0 - np.exp(-lam_global)
    cond = train.groupby(["session", "rv60_quintile"], observed=False).agg(
        k=("hit_sl", "sum"), N=("hit_sl", "count")).reset_index()
    cond["lambda_cond"] = (cond["k"] + prior_m * lam_global) / (cond["N"] + prior_m)
    test = test.merge(cond[["session", "rv60_quintile", "lambda_cond"]],
                      on=["session", "rv60_quintile"], how="left")
    test["lambda_cond"] = test["lambda_cond"].fillna(lam_global)
    test["p_cond"] = 1.0 - np.exp(-test["lambda_cond"])
    y = test["hit_sl"].values
    p_emp = y.mean()
    return {"N": len(test), "P_emp": p_emp,
            "err_naive": abs(test["p_naive"].mean() - p_emp),
            "err_cond": abs(test["p_cond"].mean() - p_emp),
            "Brier_cond": brier_score_loss(y, test["p_cond"]),
            "LogLoss_cond": log_loss(y, test["p_cond"]),
            "AUC_cond": roc_auc_score(y, test["p_cond"])}

print("=" * 100)
print(" POISSON v3: PRIOR M REDUCIDO + QUINTILES SOLO TRAIN")
print("=" * 100)
print("")

# Cargar y preparar Dukascopy
print("Cargando Dukascopy...")
df_duka = load_dukascopy()
print("  " + str(len(df_duka)) + " velas M1")
print("")

# Calcular edges de quintil SOLO con train (primer 70%)
split_d = int(len(df_duka) * 0.70)
df_train = df_duka.iloc[:split_d]
df_train["log_ret"] = np.log(df_train["close"] / df_train["close"].shift(1))
df_train["rv60"] = df_train["log_ret"].rolling(60).std() * np.sqrt(60)
rv_edges = df_train["rv60"].quantile([0, 0.2, 0.4, 0.6, 0.8, 1.0]).to_numpy()
print("Quintiles rv60 fijados con train (70%): " + str(np.round(rv_edges, 6).tolist()))
print("")

for direction in ["long", "short"]:
    res, _ = build_windows(df_duka, direction, rv_quintile_edges=rv_edges)
    print("=== " + direction.upper() + " | N ventanas: " + str(len(res)) + " ===")
    print("{:<8} | {:>8} | {:>10} | {:>10} | {:>10} | {:>8}".format(
        "prior_m", "err_naive", "err_cond", "Brier", "LogLoss", "AUC"))
    print("-" * 70)
    for m in PRIORS:
        r = run_experiment(res, direction, m)
        print("{:<8} | {:>7.2f}pp | {:>9.2f}pp | {:>10.4f} | {:>10.4f} | {:>8.4f}".format(
            str(m), r["err_naive"]*100, r["err_cond"]*100,
            r["Brier_cond"], r["LogLoss_cond"], r["AUC_cond"]))
    print("")

# Evaluacion en XM MT5 con los mejores parametros
print("=" * 100)
print(" EVALUACION EN XM MT5 (3 meses, spreads reales)")
print("=" * 100)
df_xm = load_xm_mt5()
if df_xm is not None:
    print("  " + str(len(df_xm)) + " velas M1 | " + str(df_xm.index.min()) + " a " + str(df_xm.index.max()))
    for direction in ["long", "short"]:
        res_xm, _ = build_windows(df_xm, direction, rv_quintile_edges=rv_edges)
        if len(res_xm) < 50:
            continue
        print("")
        print("=== " + direction.upper() + " | N ventanas XM: " + str(len(res_xm)) + " ===")
        print("{:<8} | {:>8} | {:>10} | {:>10} | {:>10} | {:>8}".format(
            "prior_m", "err_naive", "err_cond", "Brier", "LogLoss", "AUC"))
        print("-" * 70)
        for m in PRIORS:
            r = run_experiment(res_xm, direction, m)
            print("{:<8} | {:>7.2f}pp | {:>9.2f}pp | {:>10.4f} | {:>10.4f} | {:>8.4f}".format(
                str(m), r["err_naive"]*100, r["err_cond"]*100,
                r["Brier_cond"], r["LogLoss_cond"], r["AUC_cond"]))
else:
    print("  XM MT5 no disponible (abre la plataforma primero)")
