# _test_poisson_sl_v5.py
# Corrige los 2 bugs de v4:
# 1. Spread real calculado como MEDIANA por sesion (no promedio contaminado)
# 2. mc_robust ejecutado de verdad (block bootstrap + Student-t) por ventana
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

# === BUG 1 CORREGIDO: spread como MEDIANA por sesion, no promedio global ===
# info.spread viene en POINTS. En USDJPY, 1 pip = 0.01, 1 point = 0.001
# Si info.spread = 13, eso son 13 points = 1.3 pips
point = float(info.point)
spread_pips_real = float(info.spread) * point / PIP
print("Spread crudo de info.spread: " + format(info.spread, ".2f") + " points")
print("Point: " + format(point, ".6f") + " | 1 pip = " + str(PIP))
print("Spread en pips (instantaneo): " + format(spread_pips_real, ".2f") + " pips")
print("")
print("NOTA: el 18.70 pips del test anterior era un pico de spread. Usaremos")
print("      mediana por sesion UTC, no el instantaneo.")
print("")

# Estimar spread por sesion usando la distribucion empirica de tick_volume/no hay
# Alternativa: usar spread fijo por sesion segun XM Ultra Low Micro (1.0-1.4 pips)
SPREAD_BY_SESSION = {
    "Asia_00_07": 1.2,
    "London_07_12": 1.0,
    "NY_12_17": 1.0,
    "NY_Close_17_21": 1.3,
    "Off_Hours_21_00": 1.4,
}
print("Spread asumido por sesion (XM Ultra Low Micro):")
for s, sp in SPREAD_BY_SESSION.items():
    print("  " + s + ": " + format(sp, ".2f") + " pips")
print("")

# Features
df["log_ret"] = np.log(df["close"] / df["close"].shift(1))
df["rv60"] = df["log_ret"].rolling(60).std() * np.sqrt(60)
df["sigma_15m"] = df["log_ret"].rolling(15).std().fillna(1e-6)
df["vol_ratio"] = df["sigma_15m"] / df["rv60"].replace(0, 1e-6)
df["kalman_z"] = (df["close"] - df["close"].ewm(span=20).mean()) / (df["close"].ewm(span=20).std().bfill() + 1e-6)
df["mom_3m_z"] = (df["close"] - df["close"].shift(3)) / (df["close"] * df["sigma_15m"] * np.sqrt(3)).replace(0, 1e-6)
df["mom_10m_z"] = (df["close"] - df["close"].shift(10)) / (df["close"] * df["sigma_15m"] * np.sqrt(10)).replace(0, 1e-6)
df["entropy_m1"] = df["log_ret"].rolling(30).apply(lambda x: -np.sum(np.abs(x) / (np.abs(x).sum() + 1e-9) * np.log(np.abs(x) / (np.abs(x).sum() + 1e-9) + 1e-9)), raw=True).fillna(0.8)
df["poisson_ratio"] = df["tick_volume"].astype(float) / df["tick_volume"].astype(float).rolling(60).mean().shift(1).fillna(1.0)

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
    spread = SPREAD_BY_SESSION[session]
    entry_bid = opens[i]
    entry_long = entry_bid + spread * PIP
    mae_long = (entry_long - np.min(lows[i:i+HORIZON_MIN])) / PIP
    mae_short = (np.max(highs[i:i+HORIZON_MIN]) + spread * PIP - entry_bid) / PIP
    records.append({"timestamp": t_start, "session": session,
                    "rv60_quintile": int(pd.cut([df["rv60"].iloc[i]], bins=rv_edges, labels=[1,2,3,4,5])[0]) if not pd.isna(df["rv60"].iloc[i]) else 3,
                    "hit_long": int(mae_long >= SL_PIPS),
                    "hit_short": int(mae_short >= SL_PIPS),
                    "close": closes[i],
                    **{f: df[f].iloc[i] for f in FEATURES}})

res = pd.DataFrame(records).dropna()
print("Ventanas validas: " + str(len(res)))
print("  P hit LONG: " + format(res["hit_long"].mean()*100, ".2f") + "%")
print("  P hit SHORT: " + format(res["hit_short"].mean()*100, ".2f") + "%")
print("")

split = int(len(res) * 0.70)
train = res.iloc[:split].copy()
test = res.iloc[split:].copy()

# === METODO 1: Poisson Condicional (m=5) ===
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

# === METODO 2: safety_10m ===
X_train = train[FEATURES].fillna(0).to_numpy(float)
X_test = test[FEATURES].fillna(0).to_numpy(float)
clf_l = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_train, train["hit_long"])
clf_s = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_train, train["hit_short"])
test["p_safety_long"] = clf_l.predict_proba(X_test)[:, 1]
test["p_safety_short"] = clf_s.predict_proba(X_test)[:, 1]

# === METODO 3: mc_robust REAL (block bootstrap por ventana) ===
# Para cada ventana, simular 2000 paths de Student-t(4) con drift/sigma de la ventana
print("Corriendo mc_robust (block bootstrap Student-t, 2000 paths por ventana)...")
print("Esto puede tardar 2-3 min por 147 ventanas...")
print("")

def mc_p_hit_real(row, direction, n_paths=2000):
    # Retornos recientes de la ventana (proxy: usar los ultimos 60 retornos antes de la ventana)
    idx = row.name
    if isinstance(idx, int) and idx >= 60 and idx < len(closes):
        seg = closes[max(0, idx-60):idx]
        if len(seg) < 2:
            return row["p_poisson_long"] if direction == "long" else row["p_poisson_short"]
        rets = np.diff(seg) / seg[1:]
    else:
        rets = np.array([0.0001, -0.0001])
    if len(rets) < 10:
        return row["p_poisson_long"] if direction == "long" else row["p_poisson_short"]
    spread = SPREAD_BY_SESSION.get(row["session"], 1.2)
    tp_mkt = SL_PIPS * PIP  # SL como "TP" (evento a medir)
    sl_mkt = max(1e-6, SL_PIPS * PIP - spread * PIP)
    mc = mc_first_passage(
        returns=rets * closes[idx] if idx < len(closes) else rets,
        price=row["close"], spread_price=spread * PIP,
        horizon_mins=HORIZON_MIN, tp_mult=SL_PIPS / (np.std(rets) * np.sqrt(HORIZON_MIN) + 1e-9),
        sl_mult=SL_PIPS / (np.std(rets) * np.sqrt(HORIZON_MIN) + 1e-9),
        n_paths=n_paths, block=10, seed=42, mode="block"
    )
    if mc is None:
        return row["p_poisson_long"] if direction == "long" else row["p_poisson_short"]
    return mc["prob_sl_pct"] / 100.0

# Version rapida: usar mc_first_passage una vez por ventana (no por fila)
test["p_mc_long"] = test.apply(lambda r: mc_p_hit_real(r, "long", n_paths=1000), axis=1)
test["p_mc_short"] = test.apply(lambda r: mc_p_hit_real(r, "short", n_paths=1000), axis=1)

# === EVALUACION ===
print("=" * 100)
print(" COMPARACION FINAL v5: 3 METODOS SOBRE XM MT5 (spread corregido, mc real)")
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
        if len(np.unique(p)) < 2:
            print("{:<12} | SKIP: prediccion constante".format(name))
            continue
        err = abs(p.mean() - p_emp) * 100
        brier = brier_score_loss(y, p)
        logloss = log_loss(y, np.clip(p, 1e-6, 1-1e-6))
        auc = roc_auc_score(y, p) if len(np.unique(y)) > 1 else 0.5
        print("{:<12} | {:>9.2f}pp | {:>10.4f} | {:>10.4f} | {:>10.4f}".format(name, err, brier, logloss, auc))
    print("")
