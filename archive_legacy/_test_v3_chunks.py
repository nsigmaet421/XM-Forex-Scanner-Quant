import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from xm_forex.indicators import kalman_filter
from xm_forex.mc_robust import block_bootstrap_ci

if not mt5.initialize():
    raise SystemExit("Abre MT5")
sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
pip = 0.01
spread_std = (float(info.spread) * float(info.point)) / pip
spread_zero = 0.20

# Descargar M1 en chunks de 30 dias, hasta 12 meses atras
print("Descargando M1 en chunks de 30 dias (hasta 12 meses)...")
all_rates = []
end = datetime.now()
for months_back in range(12, 0, -1):
    chunk_end = end - timedelta(days=(months_back - 1) * 30)
    chunk_start = chunk_end - timedelta(days=30)
    r = mt5.copy_rates_range(sym, mt5.TIMEFRAME_M1, chunk_start, chunk_end)
    if r is not None and len(r) > 0:
        all_rates.append(r)
        print("  Mes " + str(months_back) + ": " + str(chunk_start.date()) + " -> " + str(chunk_end.date())
              + " (" + str(len(r)) + " velas)")
    else:
        print("  Mes " + str(months_back) + ": sin datos")
mt5.shutdown()

if not all_rates:
    raise SystemExit("MT5 no devolvio ningun dato. Verifica que el simbolo tenga historial.")

rates = np.concatenate(all_rates)
df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
df = df.drop_duplicates(subset="datetime").sort_values("datetime").reset_index(drop=True)
print("")
print("Total: " + str(len(df)) + " velas M1 (~" + str(len(df)//1440) + " dias)")
print("Rango: " + str(df["datetime"].min()) + " a " + str(df["datetime"].max()))
print("")

close = df["close"].astype(float)
ret_pips = close.diff().fillna(0.0) / pip
df["kalman_pips"] = kalman_filter(close)[1] / pip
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
kalman_arr = sub["kalman_pips"].to_numpy(float)
n = len(sub)

if n < 10000:
    raise SystemExit("Solo " + str(n) + " velas validas. Muy pocas para el test.")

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

cut_dev = int(n * 0.70)
cut_virgin = int(n * 0.85)

print("=" * 105)
print(" VALIDACION v3_kalman_confirm | datos descargados")
print("=" * 105)
print("Spread Standard: " + format(spread_std, ".2f") + " | Zero: " + format(spread_zero, ".2f"))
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
results_summary = {}
for label, start_idx, end_idx in periods:
    pnls = simulate_no_overlap(direction_v3, 60, 15, 20, spread_zero, start_idx, end_idx, 60)
    if len(pnls) < 5:
        print(label + ": pocas señales (" + str(len(pnls)) + ")")
        print("")
        continue
    raw_edge = float(pnls.mean()) + (spread_zero - spread_std)
    ci = block_bootstrap_ci(pnls, block=5, n_boot=3000, seed=42)
    perm = permutation_test(pnls)
    gp = pnls[pnls > 0].sum(); gl = -pnls[pnls < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    ci_str = "[" + format(ci["pf_lo"], ".2f") + "," + format(ci["pf_hi"], ".2f") + "]" if ci else "n/a"
    print("=== " + label + " ===")
    print("  n=" + str(len(pnls)) + " | PF=" + format(pf, ".3f")
          + " | raw_edge=" + format(raw_edge, "+.3f") + " | net_zero=" + format(float(pnls.mean()), "+.3f"))
    print("  IC95% PF: " + ci_str)
    if perm:
        print("  Permutation p-value: " + format(perm["p_value"], ".4f")
              + " | Null 95%=" + format(perm["null_95"], "+.3f")
              + " | Null 99%=" + format(perm["null_99"], "+.3f"))
        sig = perm["p_value"] < 0.05
        marginal = 0.05 <= perm["p_value"] < 0.10
        if sig:
            print("  --> SIGNIFICATIVO (p<0.05)")
        elif marginal:
            print("  --> MARGINAL (0.05<p<0.10)")
        else:
            print("  --> NO significativo")
        results_summary[label] = {"p": perm["p_value"], "sig": sig, "n": len(pnls), "net": float(pnls.mean())}
    print("")

print("=" * 105)
print(" VEREDICTO FINAL")
print("=" * 105)
print("")
sig_val = results_summary.get("VALIDACION", {}).get("sig", False)
sig_virgin = results_summary.get("HOLDOUT VIRGEN", {}).get("sig", False)
if sig_val and sig_virgin:
    print("v3_kalman_confirm SOBREVIVE: significativo en validacion Y holdout virgen.")
    print("  --> Candidato real para demo XM Zero con sizing minimo (riesgo 0.25%).")
    print("  --> Siguiente paso: 4-8 semanas demo, instrumentacion completa.")
elif sig_val or sig_virgin:
    print("v3_kalman_confirm: significativo en un periodo pero no en ambos.")
    print("  --> Fragil o regimen-dependiente. Mantener en observacion. NO operar real aun.")
else:
    print("v3_kalman_confirm NO es significativo en ningun periodo.")
    print("  --> Con los datos disponibles, el edge no se sostiene. Cerrar la linea con evidencia.")
    print("")
    print("Datos usados: " + str(n) + " velas M1 (~" + str(n//1440) + " dias)")
    if n < 100000:
        print("AVISO: menos de 70 dias de datos. La conclusion puede ser prematura.")
        print("Para confirmar, consigue mas historico M1 (otro broker, Dukascopy, o cuenta ECN).")
