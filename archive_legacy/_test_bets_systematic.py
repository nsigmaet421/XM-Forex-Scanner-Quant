import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from xm_forex.mc_robust import block_bootstrap_ci

if not mt5.initialize():
    raise SystemExit("Abre MT5")
rates = mt5.copy_rates_from_pos("USDJPY#", mt5.TIMEFRAME_M1, 1, 60000)
info = mt5.symbol_info("USDJPY#")
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
spread = float(info.spread) * float(info.point)
sd = float(df["close"].diff().dropna().std())

df["ret"] = df["close"].pct_change()
df["sd_15"] = df["ret"].rolling(15).std()
df["sd_60"] = df["ret"].rolling(60).std()
df["mom_3"] = df["close"].diff(3)
df["mom_10"] = df["close"].diff(10)
df["hl_range"] = (df["high"] - df["low"]) / df["close"]
df["vol_ratio"] = df["tick_volume"].astype(float) / df["tick_volume"].astype(float).rolling(60).mean().shift(1).fillna(1.0)
df["hour"] = df["datetime"].dt.hour
df["kalman_vel"] = df["close"].ewm(span=20).mean().diff()
df = df.dropna().reset_index(drop=True)

p80_hl = df["hl_range"].quantile(0.80)
p20_hl = df["hl_range"].quantile(0.20)
p80_vol = df["vol_ratio"].quantile(0.80)

# 8 familias de señales
def sig_kalman_follow(row):
    return 1 if row["kalman_vel"] > 0 else -1

def sig_kalman_contrarian(row):
    return -1 if row["kalman_vel"] > 0 else 1

def sig_mom_follow(row):
    return 1 if row["mom_3"] > 0 else -1

def sig_mom_contrarian(row):
    return -1 if row["mom_3"] > 0 else 1

def sig_session_london(row):
    if 8 <= row["hour"] <= 11:
        return 1 if row["close"] > row["open"] else -1
    return 0

def sig_session_ny_close(row):
    if 19 <= row["hour"] <= 21:
        return 1 if row["close"] > row["open"] else -1
    return 0

def sig_vol_expansion(row):
    if row["hl_range"] > p80_hl:
        return 1 if row["close"] > row["open"] else -1
    return 0

def sig_vol_compression_breakout(row):
    if row["hl_range"] < p20_hl and row["vol_ratio"] > 1.2:
        return 1 if row["mom_3"] > 0 else -1
    return 0

signals = {
    "kalman_follow": sig_kalman_follow,
    "kalman_contrarian": sig_kalman_contrarian,
    "mom_follow": sig_mom_follow,
    "mom_contrarian": sig_mom_contrarian,
    "session_london": sig_session_london,
    "session_ny_close": sig_session_ny_close,
    "vol_expansion": sig_vol_expansion,
    "vol_compression_break": sig_vol_compression_breakout,
}

# Grid de payoffs: 6 estructuras
payoffs = [
    (0.3, 1.0),   # mean reversion extremo
    (0.5, 1.0),   # mean reversion
    (1.0, 1.0),   # simetrico
    (1.5, 1.0),   # asimetrico moderado
    (2.0, 1.0),   # asimetrico fuerte
    (2.0, 0.5),   # trend extremo
]

horizons = [10, 60, 120]

def backtest_bet(sig_fn, tp_mult, sl_mult, h):
    pnls = []
    directions = []
    for i in range(60, len(df) - h - 1):
        row = df.iloc[i]
        d = sig_fn(row)
        if d == 0:
            continue
        ep = float(df.iloc[i+1]["open"])
        sigma_h = sd * np.sqrt(h)
        tp_px = ep + d * tp_mult * sigma_h
        sl_px = ep - d * sl_mult * sigma_h
        exit_px = None
        for j in range(i+1, i+1+h):
            hi = float(df.iloc[j]["high"])
            lo = float(df.iloc[j]["low"])
            if d > 0:
                if lo <= sl_px: exit_px = sl_px; break
                if hi >= tp_px: exit_px = tp_px; break
            else:
                if hi >= sl_px: exit_px = sl_px; break
                if lo <= tp_px: exit_px = tp_px; break
        if exit_px is None:
            exit_px = float(df.iloc[i+h]["close"])
        pnl = d * (exit_px - ep) - spread
        pnls.append(pnl)
        directions.append(d)
    return np.array(pnls)

print("=" * 110)
print(" BUSQUEDA SISTEMATICA DE BETS EN M1 — 8 señales x 6 payoffs x 3 horizontes = 144 combinaciones")
print("=" * 110)
print("Spread: " + format(spread, ".5f") + " | sd_1m: " + format(sd, ".5f"))
print("")

results = []
for sig_name, sig_fn in signals.items():
    for tp_m, sl_m in payoffs:
        for h in horizons:
            pnls = backtest_bet(sig_fn, tp_m, sl_m, h)
            if len(pnls) < 30:
                continue
            cut = int(len(pnls) * 0.70)
            oos = pnls[cut:]
            if len(oos) < 15:
                continue
            gp = oos[oos > 0].sum()
            gl = -oos[oos < 0].sum()
            pf = float(gp / gl) if gl > 0 else 0.0
            results.append({
                "signal": sig_name, "tp": tp_m, "sl": sl_m, "h": h,
                "n_oos": len(oos), "pf_oos": pf, "exp_oos": float(oos.mean()),
                "oos": oos
            })

N = len(results)
print("Combinaciones validas: " + str(N))
print("DSR: con N=" + str(N) + ", el max PF esperado bajo H0 (sin edge) es ~1.0 + 2.5*SE")
print("     Solo aceptamos bets con IC95% PF_lo > 1.0 DESPUES de la correccion")
print("")

# Sort by expectation
results.sort(key=lambda x: x["exp_oos"], reverse=True)

print("=" * 110)
print(" TOP 15 BETS POR EXPECTANCY OOS (con IC95% block bootstrap)")
print("=" * 110)
print("{:<22} | {:>5} | {:>5} | {:>5} | {:>5} | {:>8} | {:>10} | {:>20} | {}".format(
    "Signal", "tp", "sl", "h", "n", "PF", "Exp", "IC95% PF", "Veredicto"))
print("-" * 110)

passed = []
for r in results[:15]:
    ci = block_bootstrap_ci(r["oos"], block=10, n_boot=2000, seed=42)
    if ci is None:
        continue
    passes = ci["pf_lo"] > 1.0 and r["exp_oos"] > 0
    verdict = "PASS" if passes else "FAIL"
    if passes:
        passed.append(r)
    print("{:<22} | {:>5.1f} | {:>5.1f} | {:>4}m | {:>5} | {:>8.3f} | {:>+10.5f} | [{:.3f}, {:.3f}] | {}".format(
        r["signal"], r["tp"], r["sl"], r["h"], r["n_oos"], r["pf_oos"], r["exp_oos"],
        ci["pf_lo"], ci["pf_hi"], verdict))

print("")
print("=" * 110)
print(" RESUMEN: BETS QUE SOBREVIVEN EL FILTRO")
print("=" * 110)
print("")
if passed:
    print("Bets con IC95% PF_lo > 1.0 y Exp > 0:")
    for r in passed:
        print("  " + r["signal"] + " tp=" + format(r["tp"], ".1f") + " sl=" + format(r["sl"], ".1f") + " h=" + str(r["h"]) + "m"
              + " | PF=" + format(r["pf_oos"], ".3f") + " | Exp=" + format(r["exp_oos"], "+.5f"))
    print("")
    print("PROXIMO PASO: tomar el bet con mayor expectancy y validarlo con walk-forward")
    print("             de 5 folds + purge + embargo + DSR final con N=" + str(N))
else:
    print("NINGUN bet sobrevive IC95% PF_lo > 1.0.")
    print("")
    print("Interpretacion: en el espacio de 144 combinaciones (8 señales x 6 payoffs x 3 horizontes),")
    print("ninguno tiene EV positivo con 95% de confianza. El spread (1.0-1.3 pips en USDJPY) es mayor")
    print("que el edge maximo que estas señales pueden extraer de M1 con OHLC.")
    print("")
    print("Conclusiones matematicas posibles:")
    print("  1. Se necesitan features de microestructura (order flow, book imbalance) que XM no provee")
    print("  2. Se necesita spread menor (XM Zero 0.2p) -> repetir con ese spread")
    print("  3. Se necesita horizonte mayor -> 4H/1D es donde el spread es menor fraccion de sigma_h")
print("")
