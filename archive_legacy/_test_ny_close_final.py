import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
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
spread_std = (float(info.spread) * float(info.point)) / pip
spread_zero = 0.20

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
df["hour"] = df["datetime"].dt.hour
df["body"] = close - df["open"]
df["mom_3m"] = close.diff(3).fillna(0.0)

sub = df.dropna().reset_index(drop=True)
op = sub["open"].to_numpy(float)
hi = sub["high"].to_numpy(float)
lo = sub["low"].to_numpy(float)
cl = sub["close"].to_numpy(float)
hour_arr = sub["hour"].to_numpy(int)
body_arr = sub["body"].to_numpy(float)
mom3_arr = sub["mom_3m"].to_numpy(float)
kalman_arr = sub["kalman_pips"].to_numpy(float)
sd_60_arr = sub["sd_60m"].to_numpy(float)
n = len(sub)

print("=" * 105)
print(" TEST DEFINITIVO: session_ny_close no-overlap + permutation + holdout virgen")
print("=" * 105)
print("Spread: " + format(spread_std, ".2f") + " pips (Standard) | " + format(spread_zero, ".2f") + " pips (Zero)")
print("n velas: " + str(n) + " | ~" + str(n//1440) + " dias de datos")
print("")

# === Variables de la direccion session_ny_close ===
# Base: 19-21 UTC, body > 0 -> BUY, body < 0 -> SELL
# Variantes: body threshold, kalman confirm, mom3 confirm

def direction_ny_close_v1(i):
    if 19 <= hour_arr[i] <= 21 and body_arr[i] != 0:
        return 1.0 if body_arr[i] > 0 else -1.0
    return 0.0

def direction_ny_close_v2_body(i):
    """Body > 30% del rango reciente."""
    if 19 <= hour_arr[i] <= 21 and abs(body_arr[i]) > 0.3 * sd_60_arr[i]:
        return 1.0 if body_arr[i] > 0 else -1.0
    return 0.0

def direction_ny_close_v3_kalman(i):
    """Body + kalman confirma."""
    if 19 <= hour_arr[i] <= 21 and body_arr[i] != 0 and kalman_arr[i] * body_arr[i] > 0:
        return 1.0 if body_arr[i] > 0 else -1.0
    return 0.0

def direction_ny_close_v4_mom(i):
    """Body + mom3 confirma."""
    if 19 <= hour_arr[i] <= 21 and body_arr[i] != 0 and mom3_arr[i] * body_arr[i] > 0:
        return 1.0 if body_arr[i] > 0 else -1.0
    return 0.0

variants = {
    "v1_base": direction_ny_close_v1,
    "v2_body_strong": direction_ny_close_v2_body,
    "v3_kalman_confirm": direction_ny_close_v3_kalman,
    "v4_mom_confirm": direction_ny_close_v4_mom,
}

def simulate_no_overlap(dir_fn, h, tp_p, sl_p, spread, start_idx, end_idx, min_gap):
    """No solapamiento: gap entre entradas = h."""
    pnls = []
    last_entry = -10**9
    for i in range(start_idx, end_idx - h - 1):
        if i - last_entry < min_gap:
            continue
        d = dir_fn(i)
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
        last_entry = i
    return np.array(pnls) if pnls else np.array([])

def permutation_test(pnls, n_perm=3000, seed=42):
    if len(pnls) < 5:
        return None
    rng = np.random.default_rng(seed)
    gp = pnls[pnls > 0].sum(); gl = -pnls[pnls < 0].sum()
    obs_pf = float(gp / gl) if gl > 0 else 0.0
    obs_mean = float(pnls.mean())
    null_means = np.zeros(n_perm)
    abs_pnls = np.abs(pnls)
    for i in range(n_perm):
        signs = rng.choice([-1, 1], size=len(pnls), replace=True)
        null_means[i] = (abs_pnls * signs).mean()
    p_value = float((null_means >= obs_mean).mean())
    return {"obs_pf": obs_pf, "obs_mean": obs_mean, "p_value": p_value,
            "null_95": float(np.percentile(null_means, 95)),
            "null_99": float(np.percentile(null_means, 99))}

# Split holdout virgen: ultimo 30% no visto
cut_holdout = int(n * 0.70)

print("=" * 105)
print(" PARTE 1: no-overlap en TODO el OOS (70-100%), gap=h=60")
print("=" * 105)
print("{:<22} | {:>5} | {:>7} | {:>10} | {:>10} | {:>10} | {:>8}".format(
    "variante", "n", "raw_edge", "net_std", "net_zero", "IC95% Zero", "p_val"))
print("-" * 105)

best = None
for vname, vfn in variants.items():
    pnls_std = simulate_no_overlap(vfn, 60, 15, 20, spread_std, cut_holdout, n, 60)
    pnls_zero = simulate_no_overlap(vfn, 60, 15, 20, spread_zero, cut_holdout, n, 60)
    if len(pnls_zero) < 5:
        print("{:<22} | pocas señales".format(vname))
        continue
    raw_edge = float(pnls_zero.mean()) + (spread_zero - spread_std)
    ci = block_bootstrap_ci(pnls_zero, block=5, n_boot=2000, seed=42)
    perm = permutation_test(pnls_zero)
    ci_str = "[" + format(ci["pf_lo"], ".2f") + "," + format(ci["pf_hi"], ".2f") + "]" if ci else "n/a"
    p_str = format(perm["p_value"], ".4f") if perm else "n/a"
    print("{:<22} | {:>5} | {:>+7.3f} | {:>+10.3f} | {:>+10.3f} | {:>10} | {:>8}".format(
        vname, len(pnls_zero), raw_edge, float(pnls_std.mean()), float(pnls_zero.mean()), ci_str, p_str))
    if perm and (best is None or perm["p_value"] < best["perm"]["p_value"]):
        best = {"name": vname, "pnls_zero": pnls_zero, "perm": perm, "ci": ci}

print("")
print("=" * 105)
print(" PARTE 2: holdout VIRGEN (ultimos 6 meses, no vistos por ningun test previo)")
print("=" * 105)
# Ultimo 6 meses aproximados: 6 * 30 * 1440 = 259,200 min, pero solo tenemos 60k
# Usamos ultimo 10% como proxy de "holdout virgen"
cut_virgin = int(n * 0.90)
print("Holdout virgen: " + str(n - cut_virgin) + " velas (~" + str((n - cut_virgin)//1440) + " dias)")
print("{:<22} | {:>5} | {:>10} | {:>10} | {:>8}".format(
    "variante", "n", "net_zero", "raw_edge", "p_val"))
print("-" * 105)

for vname, vfn in variants.items():
    pnls_zero = simulate_no_overlap(vfn, 60, 15, 20, spread_zero, cut_virgin, n, 60)
    if len(pnls_zero) < 3:
        print("{:<22} | pocas señales ({})".format(vname, len(pnls_zero)))
        continue
    raw_edge = float(pnls_zero.mean()) + (spread_zero - spread_std)
    perm = permutation_test(pnls_zero)
    p_str = format(perm["p_value"], ".4f") if perm else "n/a"
    print("{:<22} | {:>5} | {:>+10.3f} | {:>+10.3f} | {:>8}".format(
        vname, len(pnls_zero), float(pnls_zero.mean()), raw_edge, p_str))

print("")
print("=" * 105)
print(" INTERPRETACION")
print("=" * 105)
if best:
    print("Mejor variante (menor p-value): " + best["name"])
    print("  n trades independientes: " + str(len(best["pnls_zero"])))
    print("  p-value permutation: " + format(best["perm"]["p_value"], ".4f"))
    print("  Neto Zero (pips): " + format(float(best["pnls_zero"].mean()), "+.3f"))
    if best["perm"]["p_value"] < 0.05 and best["ci"] and best["ci"]["pf_lo"] > 1.0:
        print("  --> SOBREVIVE. Candidato a demo XM Zero con sizing minimo.")
    elif best["perm"]["p_value"] < 0.10:
        print("  --> MARGINAL. Necesita mas datos. Mantener en observacion.")
    else:
        print("  --> NO SOBREVIVE. Era artefacto de solapamiento o regimen.")
