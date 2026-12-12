import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from xm_forex.mc_robust import mc_first_passage

if not mt5.initialize():
    raise SystemExit("Abre XM MT5.")

sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
spread_price = float(info.spread) * float(info.point)
price = float(df["close"].iloc[-1])
ret = df["close"].astype(float).diff().dropna().to_numpy(float)
sd = float(np.std(ret, ddof=1))

print("Spread: " + format(spread_price, ".5f") + " | sd_1m: " + format(sd, ".5f"))
print("")
print("SWEEP: cuanto drift (por barra) se necesita para que E[pts] cruce 0")
print("")

header = "{:<6} | {:<15} | {:<10} | {:<10} | {:<10} | {:<10}".format(
    "H", "drift_per_bar", "E[pts]", "PF", "P(TP)%", "P(SL)%"
)
print(header)
print("-" * len(header))

# Sweep de drift: de 0 a 3*sd en pasos
for h in [10, 60, 120]:
    print("")
    print("=== h=" + str(h) + "m ===")
    for drift_ratio in [0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0]:
        drift = drift_ratio * sd
        mc = mc_first_passage(ret, price, spread_price, horizon_mins=h,
                              tp_mult=1.5, sl_mult=1.0,
                              n_paths=3000, block=10, seed=42,
                              mode="block", drift_override=drift)
        if mc is None:
            continue
        line = "{:<6} | {:<15} | {:<10.4f} | {:<10.3f} | {:<10.1f} | {:<10.1f}".format(
            str(h) + "m", format(drift_ratio, ".2f") + " * sd",
            mc["expected_pts"], mc["mc_pf"],
            mc["prob_tp_pct"], mc["prob_sl_pct"])
        print(line)

print("")
print("=" * 100)
print(" TRADUCCION: drift_per_bar a accuracy direccional requerida")
print("=" * 100)
print("")
print("Para un modelo con accuracy p, drift_total = (2p-1) * E[|R_h|].")
print("E[|R_h|] ~ 0.8 * sigma_h (aprox). drift_per_bar = drift_total / h.")
print("")
header2 = "{:<6} | {:<20} | {:<20} | {:<20}".format(
    "H", "accuracy 52%", "accuracy 55%", "accuracy 58%"
)
print(header2)
print("-" * len(header2))
for h in [10, 60, 120]:
    sigma_h = sd * np.sqrt(h)
    e_abs = 0.8 * sigma_h
    row = "{:<6} |".format(str(h) + "m")
    for p in [0.52, 0.55, 0.58]:
        drift_total = (2*p - 1) * e_abs
        drift_per_bar = drift_total / h
        row += " {:<19} |".format(format(drift_per_bar, ".6f"))
    print(row)
