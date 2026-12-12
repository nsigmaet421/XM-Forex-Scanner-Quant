# _test_poisson_sl.py — Experimento de Poisson para P(tocar SL) en USD/JPY
# Lee los CSV de Dukascopy, construye ventanas de 180m, calcula lambda por sesion
# y quintil de volatilidad, y compara Poisson vs empirico.
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score

DATA_DIR = Path("data")
PIP = 0.01
HORIZON_MIN = 180
SL_PIPS = 30.0
DIRECTION = "long"  # long o short

def assign_utc_session(hour):
    if 0 <= hour < 7: return "Asia_00_07"
    elif 7 <= hour < 12: return "London_07_12"
    elif 12 <= hour < 17: return "NY_12_17"
    elif 17 <= hour < 21: return "NY_Close_17_21"
    else: return "Off_Hours_21_00"

def get_xm_spread_pips(session):
    return {"London_07_12": 1.0, "NY_12_17": 1.0, "Asia_00_07": 1.2,
            "NY_Close_17_21": 1.3, "Off_Hours_21_00": 1.4}.get(session, 1.2)

# 1. Cargar y concatenar CSV de Dukascopy
files = sorted(DATA_DIR.glob("usdjpy-m1-bid-*.csv"))
if not files:
    raise SystemExit("No hay CSV de Dukascopy en ./data")

dfs = []
for f in files:
    d = pd.read_csv(f)
    dfs.append(d)
df = pd.concat(dfs, ignore_index=True)
df["datetime"] = pd.to_datetime(df["timestamp"].astype("int64"), unit="ms", utc=True)
df = df.drop_duplicates("datetime").sort_values("datetime").reset_index(drop=True)
df = df.set_index("datetime")
print("Datos: " + str(len(df)) + " velas M1 | " + str(df.index.min()) + " a " + str(df.index.max()))
print("")

# 2. Construir ventanas de 180m con MAE direccional
df["log_ret"] = np.log(df["close"] / df["close"].shift(1))
df["rv60"] = df["log_ret"].rolling(60).std() * np.sqrt(60)
df["rv60_quintile"] = pd.qcut(df["rv60"], q=5, labels=[1,2,3,4,5])

opens = df["open"].to_numpy(float)
highs = df["high"].to_numpy(float)
lows = df["low"].to_numpy(float)
rv_q = df["rv60_quintile"].to_numpy()
timestamps = df.index

records = []
step = HORIZON_MIN  # ventanas disjuntas
for i in range(60, len(df) - HORIZON_MIN, step):
    t_start = timestamps[i]
    # Evitar ventanas que cruzan fin de semana
    if (timestamps[i + HORIZON_MIN - 1] - t_start).total_seconds() > (HORIZON_MIN + 15) * 60:
        continue
    session = assign_utc_session(t_start.hour)
    spread = get_xm_spread_pips(session)
    entry_bid = opens[i]
    if DIRECTION == "long":
        entry_price = entry_bid + spread * PIP
        min_bid = np.min(lows[i:i+HORIZON_MIN])
        mae_pips = (entry_price - min_bid) / PIP
    else:
        entry_price = entry_bid
        max_ask = np.max(highs[i:i+HORIZON_MIN]) + spread * PIP
        mae_pips = (max_ask - entry_price) / PIP
    hit_sl = int(mae_pips >= SL_PIPS)
    records.append({"timestamp": t_start, "session": session,
                    "rv60_quintile": rv_q[i], "mae_pips": mae_pips, "hit_sl": hit_sl})

res = pd.DataFrame(records).dropna()
print("Ventanas validas: " + str(len(res)) + " | Tasa toque SL (empirica): " + format(res["hit_sl"].mean() * 100, ".2f") + "%")
print("")

# 3. Split 70/30 temporal
split = int(len(res) * 0.70)
train = res.iloc[:split].copy()
test = res.iloc[split:].copy()

# 4. Poisson Global Simple
lam_global = train["hit_sl"].mean()
lam_global_cont = -np.log(1.0 - np.clip(lam_global, 1e-6, 0.999999))
test["p_naive"] = 1.0 - np.exp(-lam_global)
test["p_cont"] = 1.0 - np.exp(-lam_global_cont)

# 5. Poisson Condicional (Sesion x Quintil RV60)
cond = train.groupby(["session", "rv60_quintile"], observed=False)["hit_sl"].mean().reset_index()
cond = cond.rename(columns={"hit_sl": "lambda_cond"})
test = test.merge(cond, on=["session", "rv60_quintile"], how="left")
test["lambda_cond"] = test["lambda_cond"].fillna(lam_global)
test["p_cond"] = 1.0 - np.exp(-test["lambda_cond"])

# 6. Evaluacion OOS
y = test["hit_sl"].values
p_emp = y.mean()

print("=" * 90)
print(" RESULTADO EXPERIMENTO POISSON (USD/JPY, " + DIRECTION + ", " + str(HORIZON_MIN) + "m, SL=" + str(SL_PIPS) + "p)")
print("=" * 90)
print("  N total ventanas: " + str(len(res)))
print("  N test (30% OOS): " + str(len(test)))
print("  P empirica real (test): " + format(p_emp * 100, ".2f") + "%")
print("")
print("  Lambda global (train): " + format(lam_global, ".4f"))
print("  Lambda continuo (train): " + format(lam_global_cont, ".4f"))
print("")
print("  METODO 1: Poisson Simple")
print("    P media: " + format(test["p_naive"].mean() * 100, ".2f") + "%")
print("    Error absoluto vs empirica: " + format(abs(test["p_naive"].mean() - p_emp) * 100, ".2f") + " pp")
print("    Brier: " + format(brier_score_loss(y, test["p_naive"]), ".4f"))
print("    Log-loss: " + format(log_loss(y, test["p_naive"]), ".4f"))
print("")
print("  METODO 2: Poisson Condicional (Sesion x Quintil RV60)")
print("    P media: " + format(test["p_cond"].mean() * 100, ".2f") + "%")
print("    Error absoluto vs empirica: " + format(abs(test["p_cond"].mean() - p_emp) * 100, ".2f") + " pp")
print("    Brier: " + format(brier_score_loss(y, test["p_cond"]), ".4f"))
print("    Log-loss: " + format(log_loss(y, test["p_cond"]), ".4f"))
print("    AUC: " + format(roc_auc_score(y, test["p_cond"]), ".4f"))
print("")
print("=" * 90)
print(" DESGLOSE POR SESION Y QUINTIL (test OOS)")
print("=" * 90)
tabla = test.groupby(["session", "rv60_quintile"], observed=False).agg(
    N=("hit_sl", "count"),
    P_emp=("hit_sl", "mean"),
    P_poisson_simple=("p_naive", "mean"),
    P_poisson_cond=("p_cond", "mean"),
    Error_simple=("p_naive", lambda x: abs(x.mean() - test.loc[x.index, "hit_sl"].mean())),
    Error_cond=("p_cond", lambda x: abs(x.mean() - test.loc[x.index, "hit_sl"].mean())),
).round(4)
print(tabla.to_string())
print("")
print("=" * 90)
print(" VEREDICTO")
print("=" * 90)
err_naive = abs(test["p_naive"].mean() - p_emp)
err_cond = abs(test["p_cond"].mean() - p_emp)
if err_cond < 0.02:
    print("Poisson Condicional es SUFICIENTE para sizing (error < 2pp vs empirico).")
    print("  --> Usar tabla lambda(sesion, quintil) como motor rapido de sizing base.")
elif err_cond < 0.05:
    print("Poisson Condicional es MARGINAL (error 2-5pp).")
    print("  --> Usar como sizing base, pero complementar con safety_10m en quintiles 4-5.")
else:
    print("Poisson Condicional NO es suficiente (error > 5pp).")
    print("  --> Necesario usar safety_10m o mc_robust.py para sizing preciso.")
if err_cond < err_naive:
    print("Poisson Condicional mejora sobre Poisson Simple en " + format((err_naive - err_cond) * 100, ".2f") + " pp.")
else:
    print("Poisson Condicional NO mejora sobre Poisson Simple. Usar el simple.")
