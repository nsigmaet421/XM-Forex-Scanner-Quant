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
df["mom_3m"] = close.diff(3).fillna(0.0)
df["mom_10m"] = close.diff(10).fillna(0.0)
df["hl_range"] = (df["high"] - df["low"]) / close
df["body"] = close - df["open"]

fcols = ["sd_5m", "sd_15m", "sd_60m", "ewma_sd", "vol_accel", "poisson_ratio",
         "kalman_pips", "hour_sin", "hour_cos", "mom_3m", "mom_10m", "hl_range", "body"]
sub = df.dropna(subset=fcols).reset_index(drop=True)
X_all = sub[fcols].to_numpy(float)
op = sub["open"].to_numpy(float)
hi = sub["high"].to_numpy(float)
lo = sub["low"].to_numpy(float)
cl = sub["close"].to_numpy(float)
hour_arr = sub["datetime"].dt.hour.to_numpy()
body_arr = sub["body"].to_numpy(float)
mom3_arr = sub["mom_3m"].to_numpy(float)
hl_arr = sub["hl_range"].to_numpy(float)
kalman_arr = sub["kalman_pips"].to_numpy(float)
n = len(X_all)
cut = int(n * 0.65)

print("=" * 110)
print(" DIRECCION x SEGURIDAD: 5 direcciones, safety como sizing, expectancy bruta vs neta")
print("=" * 110)
print("Spread: " + format(spread_pips, ".2f") + " pips | XM Zero: 0.20 pips")
print("")

# Modelos de seguridad y sigma (Capa 1 y 2)
sl_map = {1: 2.0, 10: 6.0}
safety_models = {}
for h_safe in [1, 10]:
    y_safe = np.zeros(n - h_safe - 1, dtype=int)
    dirs_safe = np.where(kalman_arr >= 0, 1.0, -1.0)
    for i in range(n - h_safe - 1):
        ep = op[i + 1]
        w_hi = hi[i+1:i+1+h_safe].max()
        w_lo = lo[i+1:i+1+h_safe].min()
        if dirs_safe[i] > 0:
            mae = (ep - w_lo) / pip
        else:
            mae = (w_hi - ep) / pip
        y_safe[i] = 1 if mae < sl_map[h_safe] else 0
    n_h = len(y_safe)
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=500))
    clf.fit(X_all[:n_h][:cut - h_safe], y_safe[:cut - h_safe])
    p_oos = clf.predict_proba(X_all[:n_h][cut:])[:, 1]
    auc = roc_auc_score(y_safe[cut:], p_oos)
    safety_models[h_safe] = {"model": clf, "auc": auc}
    print("Safety_" + str(h_safe) + "m: AUC = " + format(auc, ".3f"))

real_sd_10m = np.zeros(n - 11, dtype=float)
for i in range(n - 11):
    ep = op[i + 1]
    w_cl = cl[i+1:i+1+10]
    real_sd_10m[i] = float(np.std(np.diff(np.insert(w_cl, 0, ep)) / pip))
reg_sd = make_pipeline(StandardScaler(), Ridge(alpha=10.0))
reg_sd.fit(X_all[:n - 11][:cut - 10], real_sd_10m[:cut - 10])
print("Ridge_sigma_10m: R2 = " + format(r2_score(real_sd_10m[cut:], reg_sd.predict(X_all[:n-11][cut:])), ".3f"))
print("")

# 5 direcciones
directions = {
    "kalman_momentum":   np.where(kalman_arr >= 0, 1.0, -1.0),
    "kalman_contrarian": np.where(kalman_arr >= 0, -1.0, 1.0),
    "mom3_momentum":     np.where(mom3_arr >= 0, 1.0, -1.0),
    "mom3_contrarian":   np.where(mom3_arr >= 0, -1.0, 1.0),
    "session_ny_close":  np.where((hour_arr >= 19) & (hour_arr <= 21), np.where(body_arr > 0, 1.0, -1.0), 0.0),
}

def simulate(direction_arr, h, tp_p, sl_p, safety_probs, spread):
    """Simula trades con safety como probabilidad. Retorna PnLs en pips (netos)."""
    pnls = []
    for i in range(cut, n - h - 1):
        d = direction_arr[i]
        if d == 0:
            continue
        ep = op[i + 1]
        tp_mkt = tp_p * pip + spread * pip
        sl_mkt = sl_p * pip - spread * pip
        if sl_mkt <= 0:
            continue
        w_hi = hi[i+1:i+1+h]
        w_lo = lo[i+1:i+1+h]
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
        pnl = d * (exit_px - ep) - spread * pip
        pnls.append(pnl / pip)
    return np.array(pnls) if pnls else np.array([])

def eval_pnl(pnls, spread_assumed, label):
    if len(pnls) < 10:
        return None
    # pnls ya tiene spread restado; para "raw edge" le sumamos el spread asumido
    raw_pnls = pnls + spread_assumed
    net_zero = raw_pnls - 0.20  # XM Zero
    gp = pnls[pnls > 0].sum()
    gl = -pnls[pnls < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    return {"n": len(pnls), "pf": pf, "exp": float(pnls.mean()),
            "raw_edge": float(raw_pnls.mean()), "net_zero": float(net_zero.mean()),
            "pnls": pnls}

# Barrido: 5 direcciones x 3 (tp,sl) x 2 horizontes
configs = {
    60: [(10, 15), (12, 18), (15, 20)],
    120: [(15, 22), (18, 25), (20, 30)],
}

results = []
for dir_name, dir_arr in directions.items():
    for h in [60, 120]:
        for tp_p, sl_p in configs[h]:
            pnls = simulate(dir_arr, h, tp_p, sl_p, None, spread_pips)
            if len(pnls) < 100:
                continue
            r = eval_pnl(pnls, spread_pips, dir_name + "_h" + str(h) + "_tp" + str(tp_p) + "_sl" + str(sl_p))
            if r:
                r["dir"] = dir_name
                r["h"] = h
                r["tp"] = tp_p
                r["sl"] = sl_p
                results.append(r)

print("=" * 110)
print(" TODOS LOS COMBOS (ordenados por raw_edge, el que decide si XM Zero salva el edge)")
print("=" * 110)
print("{:<20} | {:>3} | {:>3} | {:>3} | {:>6} | {:>8} | {:>10} | {:>10} | {}".format(
    "direccion", "h", "tp", "sl", "n", "raw_edge", "net_std", "net_zero", "edge>0.2"))
print("-" * 110)

results.sort(key=lambda x: x["raw_edge"], reverse=True)
for r in results[:20]:
    edge_ok = r["raw_edge"] > 0.20
    print("{:<20} | {:>3} | {:>3} | {:>3} | {:>6} | {:>+8.3f} | {:>+10.3f} | {:>+10.3f} | {}".format(
        r["dir"], r["h"], r["tp"], r["sl"], r["n"], r["raw_edge"], r["exp"], r["net_zero"],
        "SI" if edge_ok else "no"))

print("")
print("=" * 110)
print(" INTERPRETACION")
print("=" * 110)
print("")
best = results[0] if results else None
if best:
    print("Mejor combo por raw_edge: " + best["dir"] + " h=" + str(best["h"]) + "m tp=" + str(best["tp"]) + " sl=" + str(best["sl"]))
    print("  Raw edge: " + format(best["raw_edge"], "+.3f") + " pips")
    print("  Neto con Standard (1.0p): " + format(best["exp"], "+.3f") + " pips")
    print("  Neto con XM Zero (0.2p): " + format(best["net_zero"], "+.3f") + " pips")
    if best["raw_edge"] > 0.20:
        print("  --> CON XM ZERO EL EDGE CRUZA A POSITIVO. Candidato real para demo.")
    elif best["raw_edge"] > 0.0:
        print("  --> Edge bruto positivo pero < 0.20. No cruza con XM Zero. Necesita mejor direccion.")
    else:
        print("  --> Edge bruto negativo. Ni con spread 0 funciona.")
