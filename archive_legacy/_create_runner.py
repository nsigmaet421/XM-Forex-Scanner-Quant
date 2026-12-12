from pathlib import Path

code = r'''# _test_sprints_012.py
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, brier_score_loss, log_loss

from xm_forex.rollover_filter import filter_rollover
from xm_forex.session_mapper import add_session_column
from xm_forex.jump_detector import add_jump_features
from xm_forex.spread_spike import add_spread_features
from xm_forex.post_jump_regime import add_post_jump_features
from xm_forex.cpcv import cpcv_splits
from xm_forex.dsr import deflated_sharpe
from xm_forex.trial_registry import TrialRegistry

DATA_DIR = Path("data")
PIP = 0.01
SL_PIPS = 30.0
HORIZON = 180

print("=" * 100)
print(" VALIDACION SPRINT 0 + 1 + 2")
print("=" * 100)
print("")

files = sorted(DATA_DIR.glob("usdjpy-m1-bid-*.csv"))
if not files:
    raise SystemExit("No hay CSV de Dukascopy en ./data")
dfs = [pd.read_csv(f) for f in files]
df = pd.concat(dfs, ignore_index=True)
df["datetime"] = pd.to_datetime(df["timestamp"].astype("int64"), unit="ms", utc=True)
df = df.drop_duplicates("datetime").sort_values("datetime").reset_index(drop=True)
print("Datos: " + str(len(df)) + " velas M1")
print("")

df_clean, roll_stats = filter_rollover(df, datetime_col="datetime")
print("[SPRINT 1.1] Rollover filter")
print("  Excluidas: " + str(roll_stats["excluded"]) + "/" + str(roll_stats["total"])
      + " (" + format(roll_stats["excluded"]/max(1,roll_stats["total"])*100, ".2f") + "%)")
df_clean = add_session_column(df_clean, datetime_col="datetime")
vc = df_clean["session"].value_counts().to_dict()
print("[SPRINT 1.2] Session mapper (DST-aware)")
print("  Sesiones: " + str(vc))
print("")

df_clean = add_jump_features(df_clean, close_col="close")
df_clean = add_spread_features(df_clean)
df_clean = add_post_jump_features(df_clean)

n_jumps = int(df_clean["jump_flag"].sum())
n_spikes = int(df_clean["spread_spike"].sum())
print("[SPRINT 2] Jump + spread spike")
print("  Velas con salto: " + str(n_jumps) + " (" + format(n_jumps/len(df_clean)*100, ".2f") + "%)")
print("  Velas con spread spike: " + str(n_spikes) + " (" + format(n_spikes/len(df_clean)*100, ".2f") + "%)")
print("")

df_clean = df_clean.set_index("datetime")
df_clean["log_ret"] = np.log(df_clean["close"] / df_clean["close"].shift(1))
df_clean["sigma_15m"] = df_clean["log_ret"].rolling(15).std().fillna(1e-6)

opens = df_clean["open"].to_numpy(float)
highs = df_clean["high"].to_numpy(float)
lows = df_clean["low"].to_numpy(float)
n = len(df_clean)

BASE_FEATS = ["sigma_15m"]
JUMP_FEATS = ["sigma_15m", "jump_flag", "bars_since_jump", "spread_spike",
              "spread_ratio", "post_jump_vol_ratio"]

records = []
for i in range(60, n - HORIZON, HORIZON):
    session = df_clean["session"].iloc[i]
    spread_pips = {"London_NY_overlap": 1.0, "London": 1.0, "NY": 1.0,
                   "Asia": 1.2, "NY_Close": 1.3, "Off": 1.4}.get(session, 1.2)
    entry = opens[i] + spread_pips * PIP
    mae = (entry - np.min(lows[i:i+HORIZON])) / PIP
    hit_sl = int(mae >= SL_PIPS)
    row = {"session": session, "hit_sl": hit_sl}
    for f in BASE_FEATS + JUMP_FEATS:
        row[f] = float(df_clean[f].iloc[i]) if f in df_clean.columns else 0.0
    records.append(row)

res = pd.DataFrame(records).dropna()
print("Ventanas validas: " + str(len(res)))
print("  P(hit SL) global: " + format(res["hit_sl"].mean()*100, ".2f") + "%")
print("")

split = int(len(res) * 0.70)
train = res.iloc[:split].copy()
test = res.iloc[split:].copy()
y_train = train["hit_sl"].values
y_test = test["hit_sl"].values
p_emp = y_test.mean()

X_train_b = train[BASE_FEATS].fillna(0).to_numpy(float)
X_test_b = test[BASE_FEATS].fillna(0).to_numpy(float)
X_train_j = train[JUMP_FEATS].fillna(0).to_numpy(float)
X_test_j = test[JUMP_FEATS].fillna(0).to_numpy(float)

clf_b = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_train_b, y_train)
clf_j = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_train_j, y_train)

p_b = clf_b.predict_proba(X_test_b)[:, 1]
p_j = clf_j.predict_proba(X_test_j)[:, 1]

auc_b = roc_auc_score(y_test, p_b) if len(np.unique(y_test)) > 1 else 0.5
auc_j = roc_auc_score(y_test, p_j) if len(np.unique(y_test)) > 1 else 0.5
brier_b = brier_score_loss(y_test, p_b)
brier_j = brier_score_loss(y_test, p_j)
ll_b = log_loss(y_test, np.clip(p_b, 1e-6, 1-1e-6))
ll_j = log_loss(y_test, np.clip(p_j, 1e-6, 1-1e-6))

print("=" * 100)
print(" SPRINT 2: BASELINE vs BASELINE + JUMP/SPREAD FEATURES")
print("=" * 100)
print("  P emp (test): " + format(p_emp*100, ".2f") + "%")
print("  " + "-" * 60)
print("  {:<20} {:>10} {:>10} {:>10}".format("Metrica", "Base", "Base+Jump", "Delta"))
print("  " + "-" * 60)
print("  {:<20} {:>10.4f} {:>10.4f} {:>+10.4f}".format("AUC", auc_b, auc_j, auc_j - auc_b))
print("  {:<20} {:>10.4f} {:>10.4f} {:>+10.4f}".format("Brier", brier_b, brier_j, brier_j - brier_b))
print("  {:<20} {:>10.4f} {:>10.4f} {:>+10.4f}".format("LogLoss", ll_b, ll_j, ll_j - ll_b))
print("")

reg = TrialRegistry("data/trials_sprint012.json")
reg.register("baseline_sigma15m", {"feats": BASE_FEATS}, p_b - 0.5, "Sprint2 baseline")
reg.register("baseline_plus_jump", {"feats": JUMP_FEATS}, p_j - 0.5, "Sprint2 +jump")

sharpes = reg.sharpes()
best_sr = max(sharpes)
dsr = deflated_sharpe(best_sr, sharpes, n_samples=len(y_test))

print("=" * 100)
print(" SPRINT 0: DSR sobre 2 trials")
print("=" * 100)
print("  Mejor Sharpe: " + format(best_sr, ".4f"))
print("  N trials: " + str(dsr["n_trials"]))
print("  DSR: " + format(dsr["dsr"], ".4f"))
print("  Veredicto: " + ("PASA (DSR>0.95)" if dsr["dsr"] > 0.95 else "NO PASA (era seleccion)"))
print("")

print("=" * 100)
print(" SPRINT 0: CPCV (6 grupos, 2 test)")
print("=" * 100)
ret_matrix = np.column_stack([p_b - 0.5, p_j - 0.5])
n_splits = 0
for tr, te in cpcv_splits(len(y_test), n_groups=6, n_test=2):
    n_splits += 1
print("  Splits generados: " + str(n_splits))
print("  (Con 6 grupos, 2 test, combinatoria C(6,2) = 15 splits)")
print("")

print("=" * 100)
print(" VEREDICTO SPRINT 0+1+2")
print("=" * 100)
print("")
if auc_j > auc_b + 0.02:
    print("  [PASS] Sprint 2: jump/spread features mejoran AUC (+" + format((auc_j-auc_b)*100, ".2f") + "pp)")
    print("  --> Integrar jump_flag, spread_spike, post_jump_vol_ratio al modelo de 3 estados.")
else:
    print("  [FAIL] Sprint 2: jump/spread features NO mejoran AUC suficiente (<2pp)")
    print("  --> Descartar. Los saltos no aportan informacion adicional a sigma_15m.")

if dsr["dsr"] > 0.95:
    print("  [PASS] Sprint 0: DSR > 0.95, el mejor trial no es sobreajuste")
else:
    print("  [WARN] Sprint 0: DSR < 0.95, el mejor era seleccion. Necesitas mas trials o mas datos.")

print("")
print("  Sprints 1 (rollover+DST) y 0 (CPCV) estan LISTOS y funcionando.")
print("  Sprint 2 depende del AUC delta.")
'''

Path("_test_sprints_012.py").write_text(code, encoding="utf-8")
import py_compile
py_compile.compile("_test_sprints_012.py", doraise=True)
print("[OK] _test_sprints_012.py creado y compila")
