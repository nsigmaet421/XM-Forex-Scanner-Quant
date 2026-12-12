import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, r2_score
from xm_forex.indicators import kalman_filter
from xm_forex.mc_robust import block_bootstrap_ci

if not mt5.initialize():
    raise SystemExit("Abre MT5")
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
n = len(X_all)

cut = int(n * 0.65)

print("=" * 105)
print(" META-ESTRATEGIA MULTI-HORIZONTE: seguridad 1m/10m filtra operaciones de 60m/120m")
print("=" * 105)
print("Spread: " + format(spread_pips, ".2f") + " pips | n velas: " + str(n))
print("")

# ===== CAPA 1: Modelo de seguridad a 1m y 10m (AUC 0.766 / 0.728) =====
# Entrena safety_1m y safety_10m para predecir "no toca SL en proximos h minutos"
# y usarlos como filtro para horizontes mayores

def build_safety_label(h, sl_pips):
    y = np.zeros(n - h - 1, dtype=int)
    dirs = np.where(sub["kalman_pips"].to_numpy(float) >= 0, 1.0, -1.0)
    for i in range(n - h - 1):
        ep = op[i + 1]
        w_hi = hi[i + 1:i + 1 + h].max()
        w_lo = lo[i + 1:i + 1 + h].min()
        if dirs[i] > 0:
            mae = (ep - w_lo) / pip
        else:
            mae = (w_hi - ep) / pip
        y[i] = 1 if mae < sl_pips else 0
    return y

def build_payoff_label(h, tp_pips, sl_pips):
    """1 si MFE > tp (neto de spread) antes de MAE > sl."""
    y = np.zeros(n - h - 1, dtype=int)
    dirs = np.where(sub["kalman_pips"].to_numpy(float) >= 0, 1.0, -1.0)
    for i in range(n - h - 1):
        ep = op[i + 1]
        d = dirs[i]
        w_hi = hi[i + 1:i + 1 + h]
        w_lo = lo[i + 1:i + 1 + h]
        if d > 0:
            hits_tp = w_hi >= ep + tp_pips * pip + spread_pips * pip
            hits_sl = w_lo <= ep - sl_pips * pip
        else:
            hits_tp = w_lo <= ep - tp_pips * pip - spread_pips * pip
            hits_sl = w_hi >= ep + sl_pips * pip
        first_tp = np.argmax(hits_tp) if hits_tp.any() else 10**6
        first_sl = np.argmax(hits_sl) if hits_sl.any() else 10**6
        y[i] = 1 if first_tp < first_sl else 0
    return y

# ===== CAPA 1: modelos de seguridad a 1m y 10m =====
sl_map = {1: 2.0, 10: 6.0, 60: 15.0, 120: 22.0}
safety_models = {}
for h_safe in [1, 10]:
    y_safe = build_safety_label(h_safe, sl_map[h_safe])
    n_h = len(y_safe)              # = n - h_safe - 1
    X_trunc = X_all[:n_h]          # alinear X al mismo tamano
    train_end = cut - h_safe
    if train_end < 500:
        continue
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=500))
    clf.fit(X_trunc[:train_end], y_safe[:train_end])
    p_oos = clf.predict_proba(X_trunc[cut:])[:, 1]
    auc = roc_auc_score(y_safe[cut:], p_oos)
    safety_models[h_safe] = {"model": clf, "auc": auc}
    print("Capa 1 | safety_" + str(h_safe) + "m: AUC OOS = " + format(auc, ".3f"))

# ===== CAPA 2: Ridge sigma_h (10m) =====
real_sd_10m = np.zeros(n - 10 - 1, dtype=float)
for i in range(n - 10 - 1):
    ep = op[i + 1]
    w_cl = cl[i + 1:i + 1 + 10]
    real_sd_10m[i] = float(np.std(np.diff(np.insert(w_cl, 0, ep)) / pip))
train_end = cut - 10
reg_sd = make_pipeline(StandardScaler(), Ridge(alpha=10.0))
reg_sd.fit(X_all[:train_end], real_sd_10m[:train_end])
sd_pred_oos = reg_sd.predict(X_all[cut:n - 10 - 1])
r2 = r2_score(real_sd_10m[cut:n - 10 - 1], sd_pred_oos)
print("Capa 2 | ridge_sigma_10m: R2 OOS = " + format(r2, ".3f"))
print("")

# ===== CAPA 3: meta-estrategia =====
# Para cada horizonte operativo (60m, 120m), probar:
#   - Baseline: entrar siempre
#   - Con filtro safety_1m >= p75
#   - Con filtro safety_10m >= p75
#   - Con ambos filtros

print("=" * 105)
print(" CAPA 3: PAYOFF NETO POR HORIZONTE, CON Y SIN FILTRO DE SEGURIDAD")
print("=" * 105)
print("")

dirs = np.where(sub["kalman_pips"].to_numpy(float) >= 0, 1.0, -1.0)

def simulate_trades(h, tp_pips, sl_pips, use_safety_1m=None, use_safety_10m=None):
    """Simula trades con filtro de seguridad. Retorna PnLs netos."""
    pnls = []
    # thresholds en train
    th_1m = None
    th_10m = None
    if use_safety_1m is not None:
        p_train_1m = safety_models[1]["model"].predict_proba(X_all[:cut])[:, 1]
        th_1m = np.percentile(p_train_1m, use_safety_1m)
    if use_safety_10m is not None:
        p_train_10m = safety_models[10]["model"].predict_proba(X_all[:cut])[:, 1]
        th_10m = np.percentile(p_train_10m, use_safety_10m)

    for i in range(cut, n - h - 1):
        # Filtro safety
        p_1m = safety_models[1]["model"].predict_proba(X_all[i:i+1])[0, 1]
        p_10m = safety_models[10]["model"].predict_proba(X_all[i:i+1])[0, 1]
        if th_1m is not None and p_1m < th_1m:
            continue
        if th_10m is not None and p_10m < th_10m:
            continue
        d = dirs[i]
        ep = op[i + 1]
        w_hi = hi[i + 1:i + 1 + h]
        w_lo = lo[i + 1:i + 1 + h]
        tp_mkt = tp_pips * pip + spread_pips * pip
        sl_mkt = sl_pips * pip - spread_pips * pip
        if sl_mkt <= 0:
            continue
        if d > 0:
            hits_tp = w_hi >= ep + tp_mkt
            hits_sl = w_lo <= ep - sl_mkt
        else:
            hits_tp = w_lo <= ep - tp_mkt
            hits_sl = w_hi >= ep + sl_mkt
        first_tp = np.argmax(hits_tp) if hits_tp.any() else 10**6
        first_sl = np.argmax(hits_sl) if hits_sl.any() else 10**6
        if first_tp < first_sl:
            exit_px = ep + d * tp_mkt
        elif first_sl < first_tp:
            exit_px = ep - d * sl_mkt
        else:
            exit_px = cl[i + h]
        pnl = d * (exit_px - ep) - spread_pips * pip
        pnls.append(pnl / pip)  # en pips
    return np.array(pnls) if pnls else np.array([])

def eval_pnls(pnls, label):
    if len(pnls) < 10:
        print("  " + label + ": pocas señales")
        return None
    gp = pnls[pnls > 0].sum()
    gl = -pnls[pnls < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    wr = float((pnls > 0).mean() * 100)
    ci = block_bootstrap_ci(pnls, block=10, n_boot=2000, seed=42)
    passes = ci and ci["pf_lo"] > 1.0 and pnls.mean() > 0
    print("  " + label + ": n=" + str(len(pnls)) + " | PF=" + format(pf, ".3f")
          + " | WR=" + format(wr, ".1f") + "% | Exp=" + format(pnls.mean(), "+.3f") + " pips"
          + ("" if ci is None else " | IC95% PF=[" + format(ci["pf_lo"], ".3f") + ", " + format(ci["pf_hi"], ".3f") + "]")
          + (" PASS" if passes else " FAIL"))
    return {"n": len(pnls), "pf": pf, "wr": wr, "exp": pnls.mean(), "ci": ci, "passes": passes}

# TP/SL por horizonte (basados en MAE/MFE empirico)
configs = {
    60: [(10, 15), (12, 18), (15, 20)],
    120: [(15, 22), (18, 25), (20, 30)],
}

for h in [60, 120]:
    print("=== h=" + str(h) + "m ===")
    for tp_p, sl_p in configs[h]:
        print(" Payoff: TP=" + str(tp_p) + "p / SL=" + str(sl_p) + "p")
        # Baseline (sin filtro)
        pnls_base = simulate_trades(h, tp_p, sl_p, None, None)
        eval_pnls(pnls_base, "baseline (sin filtro)")
        # Con filtro safety_1m top 25%
        pnls_s1 = simulate_trades(h, tp_p, sl_p, use_safety_1m=75, use_safety_10m=None)
        eval_pnls(pnls_s1, "filtro safety_1m top 25%")
        # Con filtro safety_10m top 25%
        pnls_s10 = simulate_trades(h, tp_p, sl_p, use_safety_1m=None, use_safety_10m=75)
        eval_pnls(pnls_s10, "filtro safety_10m top 25%")
        # Con ambos
        pnls_both = simulate_trades(h, tp_p, sl_p, use_safety_1m=75, use_safety_10m=75)
        eval_pnls(pnls_both, "filtro safety_1m + safety_10m top 25%")
        print("")
