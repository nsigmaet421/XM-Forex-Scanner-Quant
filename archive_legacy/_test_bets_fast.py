import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from xm_forex.mc_robust import block_bootstrap_ci
import time

if not mt5.initialize():
    raise SystemExit("Abre MT5")
rates = mt5.copy_rates_from_pos("USDJPY#", mt5.TIMEFRAME_M1, 1, 60000)
info = mt5.symbol_info("USDJPY#")
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
spread = float(info.spread) * float(info.point)

# Pre-computar arrays numpy (UNA vez, no por combinacion)
open_arr = df["open"].to_numpy(float)
high_arr = df["high"].to_numpy(float)
low_arr = df["low"].to_numpy(float)
close_arr = df["close"].to_numpy(float)
n = len(close_arr)

ret = np.diff(close_arr, prepend=close_arr[0])
sd = float(np.std(ret[1:], ddof=1))

# Pre-computar features vectorizadas
ema20 = pd.Series(close_arr).ewm(span=20).mean().to_numpy()
kalman_vel = ema20 - np.roll(ema20, 1)
kalman_vel[0] = 0.0
mom_3 = close_arr - np.roll(close_arr, 3)
mom_3[:3] = 0.0
hl_range = (high_arr - low_arr) / close_arr
vol = df["tick_volume"].to_numpy(float)
vol_ratio = vol / pd.Series(vol).rolling(60).mean().shift(1).fillna(1.0).to_numpy()
hour_arr = df["datetime"].dt.hour.to_numpy()
body = close_arr - open_arr

p80_hl = float(np.nanpercentile(hl_range, 80))
p20_hl = float(np.nanpercentile(hl_range, 20))

# 8 señales vectorizadas (arrays int con +1/-1/0)
signals = {
    "kalman_follow":     np.where(kalman_vel > 0, 1, -1),
    "kalman_contrarian": np.where(kalman_vel > 0, -1, 1),
    "mom_follow":        np.where(mom_3 > 0, 1, -1),
    "mom_contrarian":    np.where(mom_3 > 0, -1, 1),
    "session_london":    np.where((hour_arr >= 8) & (hour_arr <= 11), np.where(body > 0, 1, -1), 0),
    "session_ny_close":  np.where((hour_arr >= 19) & (hour_arr <= 21), np.where(body > 0, 1, -1), 0),
    "vol_expansion":     np.where((hl_range > p80_hl) & (np.abs(body) > 0), np.where(body > 0, 1, -1), 0),
    "vol_compression":   np.where((hl_range < p20_hl) & (vol_ratio > 1.2), np.where(mom_3 > 0, 1, -1), 0),
}

payoffs = [(0.5, 1.0), (1.0, 1.0), (1.5, 1.0), (2.0, 1.0), (2.0, 0.5)]
horizons = [10, 60, 120]

def backtest_bet_fast(sig_arr, tp_mult, sl_mult, h, spread):
    active = np.where(sig_arr != 0)[0]
    active = active[(active + h + 1) < n]
    if len(active) < 30:
        return np.array([])
    pnls = np.empty(len(active))
    sigma_h = sd * np.sqrt(h)
    tp_d = tp_mult * sigma_h
    sl_d = sl_mult * sigma_h
    cnt = 0
    for i in active:
        d = sig_arr[i]
        ep = open_arr[i + 1]
        h_fut = high_arr[i+1:i+1+h]
        l_fut = low_arr[i+1:i+1+h]
        if d > 0:
            hits_tp = h_fut >= ep + tp_d
            hits_sl = l_fut <= ep - sl_d
        else:
            hits_tp = l_fut <= ep - tp_d
            hits_sl = h_fut >= ep + sl_d
        first_tp = np.argmax(hits_tp) if hits_tp.any() else 10**6
        first_sl = np.argmax(hits_sl) if hits_sl.any() else 10**6
        if first_tp < first_sl:
            exit_px = ep + d * tp_d
        elif first_sl < first_tp:
            exit_px = ep - d * sl_d
        else:
            exit_px = close_arr[i + h]
        pnls[cnt] = d * (exit_px - ep) - spread
        cnt += 1
    return pnls[:cnt]

print("=" * 110)
print(" BETS M1: 8 señales x 5 payoffs x 3 horizontes = 120 combos")
print("=" * 110)
print("Spread: " + format(spread, ".5f") + " | sd_1m: " + format(sd, ".5f") + " | N velas: " + str(n))
print("")

t0 = time.time()
results = []
combos_done = 0
total_combos = len(signals) * len(payoffs) * len(horizons)
for sig_name, sig_arr in signals.items():
    for tp_m, sl_m in payoffs:
        for h in horizons:
            pnls = backtest_bet_fast(sig_arr, tp_m, sl_m, h, spread)
            combos_done += 1
            if combos_done % 20 == 0:
                print("  [" + str(combos_done) + "/" + str(total_combos) + "] " + format(time.time()-t0, ".1f") + "s")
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
                "oos": oos,
            })

N = len(results)
print("")
print("Combinaciones validas: " + str(N) + " | Tiempo: " + format(time.time()-t0, ".1f") + "s")
print("")

results.sort(key=lambda x: x["exp_oos"], reverse=True)

print("=" * 110)
print(" TOP 15 POR EXPECTANCY OOS + IC95% BLOCK BOOTSTRAP")
print("=" * 110)
print("{:<22} | {:>5} | {:>5} | {:>4} | {:>4} | {:>7} | {:>10} | {:>20} | {}".format(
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
    print("{:<22} | {:>5.1f} | {:>5.1f} | {:>3}m | {:>4} | {:>7.3f} | {:>+10.5f} | [{:.3f}, {:.3f}] | {}".format(
        r["signal"], r["tp"], r["sl"], r["h"], r["n_oos"], r["pf_oos"], r["exp_oos"],
        ci["pf_lo"], ci["pf_hi"], verdict))

print("")
print("=" * 110)
print(" BETS QUE SOBREVIVEN (IC95% PF_lo > 1.0 Y Exp > 0)")
print("=" * 110)
if passed:
    for r in passed:
        print("  PASS: " + r["signal"] + " tp=" + format(r["tp"], ".1f") + " sl=" + format(r["sl"], ".1f")
              + " h=" + str(r["h"]) + "m | PF=" + format(r["pf_oos"], ".3f")
              + " | Exp=" + format(r["exp_oos"], "+.5f"))
else:
    print("  NINGUN bet sobrevive el filtro.")
    print("")
    print("  Lectura: en 120 combinaciones (8 señales x 5 payoffs x 3 horizontes),")
    print("  ninguna tiene EV > 0 con 95% de confianza OOS.")
    print("  El spread (" + format(spread, ".4f") + ") es mayor que el edge maximo extraible con OHLC M1.")
