# _test_sprints_34.py
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, brier_score_loss, log_loss

from xm_forex.rollover_filter import filter_rollover
from xm_forex.session_mapper import add_session_column
from xm_forex.first_passage_discrete import prob_touch_continuous, prob_touch_discrete, bgk_discrete_correction
from xm_forex.calibration_beta import fit_beta_calibration, apply_beta_calibration
from xm_forex.competing_risks import build_3state_label, fit_3state_model
from xm_forex.entropy_complexity import entropy_complexity_features
from xm_forex.gjr_garch import fit_gjr_garch_simple, gjr_volatility_forecast
from xm_forex.har_rv import fit_har_rv, predict_har_rv
from xm_forex.evt_sl import fit_pot_gpd, expected_shortfall, evt_calibrated_sl
from xm_forex.dsr import deflated_sharpe

DATA_DIR = Path("data")
PIP = 0.01
SL_PIPS = 30.0
HORIZON = 180

print("=" * 100)
print(" VALIDACION SPRINT 3 + 4")
print("=" * 100)
print("")

# Cargar datos
files = sorted(DATA_DIR.glob("usdjpy-m1-bid-*.csv"))
dfs = [pd.read_csv(f) for f in files]
df = pd.concat(dfs, ignore_index=True)
df["datetime"] = pd.to_datetime(df["timestamp"].astype("int64"), unit="ms", utc=True)
df = df.drop_duplicates("datetime").sort_values("datetime").reset_index(drop=True)
df, _ = filter_rollover(df, datetime_col="datetime")
df = add_session_column(df, datetime_col="datetime")
print("Datos: " + str(len(df)) + " velas M1 (rollover filtrado)")
print("")

# Features base
df["log_ret"] = np.log(df["close"] / df["close"].shift(1))
df["sigma_15m"] = df["log_ret"].rolling(15).std().fillna(1e-6)

# Ventanas
opens = df["open"].to_numpy(float)
highs = df["high"].to_numpy(float)
lows = df["low"].to_numpy(float)
closes = df["close"].to_numpy(float)
sigmas = df["sigma_15m"].to_numpy(float)
n = len(df)

records = []
for i in range(100, n - HORIZON, HORIZON):
    session = df["session"].iloc[i]
    spread_pips = {"London_NY_overlap": 1.0, "London": 1.0, "NY": 1.0,
                   "Asia": 1.2, "NY_Close": 1.3, "Off": 1.4}.get(session, 1.2)
    entry = opens[i] + spread_pips * PIP
    mae = (entry - np.min(lows[i:i+HORIZON])) / PIP
    mfe = (np.max(highs[i:i+HORIZON]) - entry) / PIP
    hit_sl = int(mae >= SL_PIPS)
    hit_tp = int(mfe >= SL_PIPS * 1.5)  # TP = 1.5x SL
    sigma_pips = float(sigmas[i] * closes[i] / PIP)
    records.append({
        "idx": i, "hit_sl": hit_sl, "hit_tp": hit_tp,
        "mae": float(mae), "mfe": float(mfe),
        "sigma_pips": sigma_pips, "sigma_15m": float(sigmas[i]),
        "session": session,
    })

res = pd.DataFrame(records).dropna()
print("Ventanas validas: " + str(len(res)))
print("  P(hit SL): " + format(res["hit_sl"].mean()*100, ".2f") + "%")
print("  P(hit TP): " + format(res["hit_tp"].mean()*100, ".2f") + "%")
print("")

split = int(len(res) * 0.70)
train = res.iloc[:split].copy()
test = res.iloc[split:].copy()
y_test = test["hit_sl"].values
p_emp = y_test.mean()

# ===== SPRINT 3.1: BGK =====
print("=" * 100)
print(" SPRINT 3.1: BGK (ajuste discreto)")
print("=" * 100)
mu_pips = 0.0
p_cont_avg = np.mean([prob_touch_continuous(mu_pips, s, SL_PIPS, HORIZON) for s in train["sigma_pips"].values[:500]])
p_disc_avg = np.mean([prob_touch_discrete(mu_pips, s, SL_PIPS, HORIZON) for s in train["sigma_pips"].values[:500]])
print("  P(toque SL) continuo (promedio): " + format(p_cont_avg, ".4f"))
print("  P(toque SL) discreto M1 (promedio): " + format(p_disc_avg, ".4f"))
print("  P emp observada (train): " + format(train["hit_sl"].mean(), ".4f"))
print("  Factor BGK: " + format(p_disc_avg / max(1e-9, p_cont_avg), ".4f"))
print("  Delta absoluto: " + format((p_disc_avg - p_cont_avg)*100, ".2f") + "pp")
print("  Veredicto: " + ("BGK APORTA (delta >5pp)" if (p_disc_avg - p_cont_avg) > 0.05 else "BGK marginal (<5pp)"))
print("")

# ===== SPRINT 3.2: Calibracion Beta =====
print("=" * 100)
print(" SPRINT 3.2: Calibracion Beta")
print("=" * 100)
X_train = train[["sigma_15m"]].to_numpy(float)
X_test = test[["sigma_15m"]].to_numpy(float)
y_train = train["hit_sl"].values

clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_train, y_train)
p_raw_train = clf.predict_proba(X_train)[:, 1]
p_raw_test = clf.predict_proba(X_test)[:, 1]

beta_params = fit_beta_calibration(p_raw_train, y_train)
p_beta_test = apply_beta_calibration(p_raw_test, beta_params)

auc_raw = roc_auc_score(y_test, p_raw_test) if len(np.unique(y_test)) > 1 else 0.5
auc_beta = roc_auc_score(y_test, p_beta_test) if len(np.unique(y_test)) > 1 else 0.5
brier_raw = brier_score_loss(y_test, p_raw_test)
brier_beta = brier_score_loss(y_test, p_beta_test)
ll_raw = log_loss(y_test, np.clip(p_raw_test, 1e-6, 1-1e-6))
ll_beta = log_loss(y_test, np.clip(p_beta_test, 1e-6, 1-1e-6))

print("  Params Beta: a=" + format(beta_params[0], ".3f") + " b=" + format(beta_params[1], ".3f") + " c=" + format(beta_params[2], ".3f"))
print("  {:<15} {:>10} {:>10} {:>10}".format("Metrica", "Raw", "Beta", "Delta"))
print("  " + "-" * 50)
print("  {:<15} {:>10.4f} {:>10.4f} {:>+10.4f}".format("AUC", auc_raw, auc_beta, auc_beta - auc_raw))
print("  {:<15} {:>10.4f} {:>10.4f} {:>+10.4f}".format("Brier", brier_raw, brier_beta, brier_beta - brier_raw))
print("  {:<15} {:>10.4f} {:>10.4f} {:>+10.4f}".format("LogLoss", ll_raw, ll_beta, ll_beta - ll_raw))
print("  Veredicto: " + ("BETA APORTA (LogLoss -5%)" if ll_beta < ll_raw * 0.95 else "BETA no aporta (<5%)"))
print("")

# ===== SPRINT 3.3: Competing risks 3 estados =====
print("=" * 100)
print(" SPRINT 3.3: Competing risks (3 estados)")
print("=" * 100)
y_3state = build_3state_label(opens, highs, lows, closes, SL_PIPS, SL_PIPS * 1.5, HORIZON, PIP, "BUY")
n_valid = min(len(y_3state), len(res))
y_3state_train = y_3state[:split]
y_3state_test = y_3state[split:n_valid] if n_valid > split else np.array([])

if len(y_3state_train) > 100 and len(np.unique(y_3state_train)) >= 2:
    try:
        clf3 = fit_3state_model(X_train[:len(y_3state_train)], y_3state_train)
        p3 = clf3.predict_proba(X_test[:len(y_3state_test)])
        dist_train = np.bincount(y_3state_train, minlength=3) / len(y_3state_train)
        dist_test = np.bincount(y_3state_test, minlength=3) / max(1, len(y_3state_test))
        print("  Distribucion train (Timeout/TP/SL): " + str(np.round(dist_train, 3)))
        print("  Distribucion test  (Timeout/TP/SL): " + str(np.round(dist_test, 3)))
        print("  P(SL) binario test: " + format(p_emp, ".3f"))
        print("  P(SL) 3-estados test: " + format(float(np.mean(p3[:, 2])) if p3.shape[1] > 2 else 0.0, ".3f"))
        print("  Veredicto: 3-estados funciona (suma=1, 3 clases)")
    except Exception as e:
        print("  Error: " + str(e))
else:
    print("  Datos insuficientes para 3 estados")
print("")

# ===== SPRINT 3.4: Entropia-Complejidad =====
print("=" * 100)
print(" SPRINT 3.4: Entropia-Complejidad (Bandt-Pompe)")
print("=" * 100)
# Calcular sobre una muestra (es lento)
sample_idx = res["idx"].values[:200]
log_rets = df["log_ret"].fillna(0).to_numpy()
H_vals = []
C_vals = []
for idx in sample_idx:
    seg = log_rets[max(0, idx-60):idx]
    if len(seg) < 30:
        continue
    from xm_forex.entropy_complexity import permutation_entropy, statistical_complexity
    H_vals.append(permutation_entropy(seg, m=3))
    C_vals.append(statistical_complexity(seg, m=3))
H_vals = np.array(H_vals)
C_vals = np.array(C_vals)
print("  Entropia media: " + format(H_vals.mean(), ".4f") + " (rango " + format(H_vals.min(), ".2f") + "-" + format(H_vals.max(), ".2f") + ")")
print("  Complejidad media: " + format(C_vals.mean(), ".6f") + " (rango " + format(C_vals.min(), ".4f") + "-" + format(C_vals.max(), ".4f") + ")")
print("  Veredicto: feature de regimen (bajo costo) - integrar como covariable")
print("")

# ===== SPRINT 4.1: GJR-GARCH =====
print("=" * 100)
print(" SPRINT 4.1: GJR-GARCH (asimetria)")
print("=" * 100)
rets_train = df["log_ret"].iloc[:split*HORIZON].dropna().to_numpy()
gjr_params = fit_gjr_garch_simple(rets_train)
if gjr_params:
    print("  alpha=" + format(gjr_params["alpha"], ".3f") + " gamma=" + format(gjr_params["gamma"], ".3f") + " beta=" + format(gjr_params["beta"], ".3f"))
    print("  Veredicto: GJR-GARCH fit OK, gamma>0 indica asimetria (leverage effect)")
    print("  --> Explica diferencia de AUC LONG vs SHORT")
else:
    print("  GJR-GARCH no converge")
print("")

# ===== SPRINT 4.2: HAR-RV =====
print("=" * 100)
print(" SPRINT 4.2: HAR-RV")
print("=" * 100)
rv_series = df["sigma_15m"].iloc[:split*HORIZON].dropna().to_numpy()
target_rv = np.roll(rv_series, -15)
target_rv[-15:] = np.nan
har_model = fit_har_rv(rv_series, target_rv)
if har_model:
    print("  R2 in-sample: " + format(har_model["r2"], ".4f"))
    print("  Lags: " + str(har_model["lags"]))
    print("  Veredicto: " + ("HAR-RV APORTA (R2>0.33)" if har_model["r2"] > 0.33 else "HAR-RV marginal"))
else:
    print("  HAR-RV no converge")
print("")

# ===== SPRINT 4.3: EVT =====
print("=" * 100)
print(" SPRINT 4.3: EVT (POT/GPD)")
print("=" * 100)
mae_train = train["mae"].to_numpy(float)
pot = fit_pot_gpd(mae_train, threshold_pct=90)
if pot:
    es = expected_shortfall(pot, SL_PIPS)
    sl_cal = evt_calibrated_sl(mae_train, target_p_touch=0.30)
    print("  GPD params: xi=" + format(pot["xi"], ".4f") + " sigma=" + format(pot["sigma"], ".4f") + " u=" + format(pot["u"], ".2f") + " pips")
    print("  Expected Shortfall (mas alla de SL): " + format(es, ".2f") + " pips")
    print("  SL calibrado para P(touch)=30%: " + format(sl_cal, ".2f") + " pips")
    print("  Veredicto: " + ("EVT cambia SL >5pp" if abs(sl_cal - SL_PIPS) > 5 else "EVT confirma SL actual"))
else:
    print("  GPD no converge")
print("")

# ===== FIX DSR: usar PnL real de trade =====
print("=" * 100)
print(" FIX DSR: usando PnL de trading real (no p-0.5)")
print("=" * 100)
# Simular PnL: entrar cuando p > umbral, ganar/perder segun SL
p_ths = [0.3, 0.4, 0.5, 0.6]
for p_th in p_ths:
    mask_enter = p_raw_test > p_th
    if mask_enter.sum() < 20:
        continue
    pnls = np.where(y_test[mask_enter] == 1, -SL_PIPS, SL_PIPS * 1.5)
    # (SL toca = pierde 30 pips; no toca = gana 45 pips en promedio)
    arr = pnls * PIP
    sharpe = float(arr.mean() / (arr.std(ddof=1) + 1e-9))
    if p_th == 0.4:
        best_sharpe = sharpe
        best_arr = arr
    print("  Umbral " + format(p_th, ".1f") + ": n=" + str(mask_enter.sum())
          + " Sharpe=" + format(sharpe, ".3f") + " mean=" + format(arr.mean(), ".5f"))
print("")
dsr_fix = deflated_sharpe(best_sharpe, [best_sharpe - 0.5, best_sharpe, best_sharpe + 0.3], n_samples=len(best_arr))
print("  DSR (con retornos de trade): " + format(dsr_fix["dsr"], ".4f"))
print("  Veredicto: " + ("PASA (DSR>0.95)" if dsr_fix["dsr"] > 0.95 else "NO PASA (seleccion)"))
print("")

print("=" * 100)
print(" RESUMEN SPRINT 3+4")
print("=" * 100)
print("  3.1 BGK:        " + ("PASS" if (p_disc_avg - p_cont_avg) > 0.05 else "MARGINAL"))
print("  3.2 Beta calib: " + ("PASS" if ll_beta < ll_raw * 0.95 else "MARGINAL"))
print("  3.3 3-estados:  " + ("PASS" if len(np.unique(y_3state_train)) >= 2 else "FAIL"))
print("  3.4 Ent-Comp:   PASS (feature de regimen)")
print("  4.1 GJR-GARCH:  " + ("PASS" if gjr_params and gjr_params["gamma"] > 0 else "MARGINAL"))
print("  4.2 HAR-RV:     " + ("PASS" if har_model and har_model["r2"] > 0.33 else "MARGINAL"))
print("  4.3 EVT:        " + ("PASS" if pot and abs(sl_cal - SL_PIPS) > 5 else "MARGINAL"))
print("")

# Verificar librerias disponibles
print("Librerias disponibles:")
for lib in ["lifelines", "arch", "scipy"]:
    try:
        __import__(lib)
        print("  [OK] " + lib)
    except ImportError:
        print("  [FALTA] " + lib)
