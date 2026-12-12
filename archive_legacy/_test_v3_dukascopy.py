import numpy as np
import pandas as pd
from pathlib import Path
from xm_forex.indicators import kalman_filter
from xm_forex.mc_robust import block_bootstrap_ci

# ===== 1. Cargar y concatenar los dos CSV =====
data_dir = Path("data")
files = sorted(data_dir.glob("usdjpy-m1-bid-*.csv"))
if not files:
    raise SystemExit("No se encontraron CSV de Dukascopy en ./data")

print("Archivos encontrados:")
for f in files:
    print("  " + f.name + " (" + format(f.stat().st_size / 1e6, ".1f") + " MB)")
print("")

dfs = []
for f in files:
    d = pd.read_csv(f)
    dfs.append(d)
    print("Cargado " + f.name + ": " + str(len(d)) + " filas | cols: " + str(list(d.columns)))
    print("  Primer timestamp: " + str(d.iloc[0, 0]) + " | Ultimo: " + str(d.iloc[-1, 0]))

df = pd.concat(dfs, ignore_index=True)
print("")
print("Total filas crudas: " + str(len(df)))

# Normalizar columnas (Dukascopy puede usar 'timestamp' o 'time')
rename_map = {}
for c in df.columns:
    cl = str(c).lower()
    if cl in ("timestamp", "time", "datetime"):
        rename_map[c] = "timestamp"
    elif cl == "open":
        rename_map[c] = "open"
    elif cl == "high":
        rename_map[c] = "high"
    elif cl == "low":
        rename_map[c] = "low"
    elif cl == "close":
        rename_map[c] = "close"
    elif cl in ("volume", "vol"):
        rename_map[c] = "volume"
df = df.rename(columns=rename_map)
print("Columnas normalizadas: " + str(list(df.columns)))

# Convertir timestamp a datetime UTC
if "timestamp" not in df.columns:
    raise SystemExit("No se encontro columna 'timestamp'")
# Detectar si es ms epoch o string
ts_sample = df["timestamp"].iloc[0]
if isinstance(ts_sample, (int, np.integer)) or (isinstance(ts_sample, str) and ts_sample.isdigit()):
    df["datetime"] = pd.to_datetime(df["timestamp"].astype("int64"), unit="ms", utc=True)
else:
    df["datetime"] = pd.to_datetime(df["timestamp"], utc=True)

df = df.drop_duplicates(subset="datetime").sort_values("datetime").reset_index(drop=True)
print("")
print("Velas unicas: " + str(len(df)) + " (~" + str(len(df)//1440) + " dias)")
print("Rango: " + str(df["datetime"].min()) + " a " + str(df["datetime"].max()))
print("")

# ===== 2. Features (mismo pipeline que _test_v3_chunks) =====
pip = 0.01
spread_std = 1.10  # XM Standard tipico
spread_zero = 0.20  # XM Zero

close = df["close"].astype(float)
df["kalman_pips"] = kalman_filter(close)[1] / pip
df["hour"] = df["datetime"].dt.hour
df["body"] = close - df["open"]

sub = df.dropna(subset=["open", "high", "low", "close", "kalman_pips"]).reset_index(drop=True)
op = sub["open"].to_numpy(float)
hi = sub["high"].to_numpy(float)
lo = sub["low"].to_numpy(float)
cl = sub["close"].to_numpy(float)
hour_arr = sub["hour"].to_numpy(int)
body_arr = sub["body"].to_numpy(float)
kalman_arr = sub["kalman_pips"].to_numpy(float)
n = len(sub)

if n < 50000:
    raise SystemExit("Solo " + str(n) + " velas validas. Necesitas mas datos.")

print("Velas validas tras features: " + str(n))
print("")

# ===== 3. Direccion v3_kalman_confirm =====
def direction_v3(i):
    if 19 <= hour_arr[i] <= 21 and body_arr[i] != 0 and kalman_arr[i] * body_arr[i] > 0:
        return 1.0 if body_arr[i] > 0 else -1.0
    return 0.0

def simulate_no_overlap(dir_fn, h, tp_p, sl_p, spread, start_idx, end_idx, min_gap):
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

def permutation_test(pnls, n_perm=5000, seed=42):
    if len(pnls) < 10:
        return None
    rng = np.random.default_rng(seed)
    obs_mean = float(pnls.mean())
    null_means = np.zeros(n_perm)
    abs_pnls = np.abs(pnls)
    for i in range(n_perm):
        signs = rng.choice([-1, 1], size=len(pnls), replace=True)
        null_means[i] = (abs_pnls * signs).mean()
    p_value = float((null_means >= obs_mean).mean())
    return {"obs_mean": obs_mean, "p_value": p_value,
            "null_95": float(np.percentile(null_means, 95)),
            "null_99": float(np.percentile(null_means, 99))}

# ===== 4. Split: 70% desarrollo, 15% validacion, 15% holdout virgen =====
cut_dev = int(n * 0.70)
cut_virgin = int(n * 0.85)

print("=" * 105)
print(" VALIDACION v3_kalman_confirm | DUKASCOPY 2 AÑOS M1")
print("=" * 105)
print("Spread Standard: " + format(spread_std, ".2f") + " pips | Zero: " + format(spread_zero, ".2f") + " pips")
print("Rango: " + str(df["datetime"].min().date()) + " a " + str(df["datetime"].max().date()))
print("Split:")
print("  Desarrollo:   0 - " + str(cut_dev) + " (" + str(cut_dev//1440) + " dias)")
print("  Validacion:   " + str(cut_dev) + " - " + str(cut_virgin) + " (" + str((cut_virgin-cut_dev)//1440) + " dias)")
print("  Holdout:      " + str(cut_virgin) + " - " + str(n) + " (" + str((n-cut_virgin)//1440) + " dias)")
print("")

periods = [
    ("DESARROLLO", 0, cut_dev),
    ("VALIDACION", cut_dev, cut_virgin),
    ("HOLDOUT VIRGEN", cut_virgin, n),
]
summary = {}
for label, start_idx, end_idx in periods:
    pnls_zero = simulate_no_overlap(direction_v3, 60, 15, 20, spread_zero, start_idx, end_idx, 60)
    pnls_std = simulate_no_overlap(direction_v3, 60, 15, 20, spread_std, start_idx, end_idx, 60)
    if len(pnls_zero) < 5:
        print(label + ": pocas señales (" + str(len(pnls_zero)) + ")")
        print("")
        continue
    raw_edge = float(pnls_zero.mean()) + (spread_zero - spread_std)
    ci = block_bootstrap_ci(pnls_zero, block=5, n_boot=3000, seed=42)
    perm = permutation_test(pnls_zero)
    gp = pnls_zero[pnls_zero > 0].sum(); gl = -pnls_zero[pnls_zero < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    ci_str = "[" + format(ci["pf_lo"], ".2f") + "," + format(ci["pf_hi"], ".2f") + "]" if ci else "n/a"
    print("=== " + label + " ===")
    print("  n=" + str(len(pnls_zero)) + " | PF_zero=" + format(pf, ".3f")
          + " | raw_edge=" + format(raw_edge, "+.3f")
          + " | net_std=" + format(float(pnls_std.mean()), "+.3f")
          + " | net_zero=" + format(float(pnls_zero.mean()), "+.3f"))
    print("  IC95% PF (Zero): " + ci_str)
    if perm:
        print("  Permutation p-value: " + format(perm["p_value"], ".4f")
              + " | Null 95%=" + format(perm["null_95"], "+.3f")
              + " | Null 99%=" + format(perm["null_99"], "+.3f"))
        if perm["p_value"] < 0.05:
            verdict = "SIGNIFICATIVO (p<0.05)"
        elif perm["p_value"] < 0.10:
            verdict = "MARGINAL (0.05<p<0.10)"
        else:
            verdict = "NO significativo"
        print("  --> " + verdict)
        summary[label] = {"p": perm["p_value"], "sig": perm["p_value"] < 0.05,
                          "marginal": 0.05 <= perm["p_value"] < 0.10,
                          "n": len(pnls_zero), "net": float(pnls_zero.mean())}
    print("")

# ===== 5. Veredicto =====
print("=" * 105)
print(" VEREDICTO FINAL")
print("=" * 105)
print("")
sig_val = summary.get("VALIDACION", {}).get("sig", False)
sig_virgin = summary.get("HOLDOUT VIRGEN", {}).get("sig", False)
marg_val = summary.get("VALIDACION", {}).get("marginal", False)
marg_virgin = summary.get("HOLDOUT VIRGEN", {}).get("marginal", False)

if sig_val and sig_virgin:
    print("v3_kalman_confirm SOBREVIVE: significativo en validacion Y holdout virgen.")
    print("  --> Candidato real para demo XM Zero con sizing minimo (riesgo 0.25%).")
elif (sig_val or marg_val) and (sig_virgin or marg_virgin):
    print("v3_kalman_confirm: señal marginal en ambos periodos.")
    print("  --> Prometedor pero no concluyente. Necesita demo forward, no operar real aun.")
elif sig_val or sig_virgin:
    print("v3_kalman_confirm: significativo en un periodo pero no en ambos.")
    print("  --> Fragil o regimen-dependiente. NO operar real.")
else:
    print("v3_kalman_confirm NO es significativo en ningun periodo.")
    print("  --> Con 2 años de datos, el edge no se sostiene. Cerrar la linea con evidencia.")

print("")
print("Datos usados: " + str(n) + " velas M1 (~" + str(n//1440) + " dias)")
