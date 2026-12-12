import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from xm_forex.mc_robust import mc_first_passage, block_bootstrap_ci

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
mean_ret = float(np.mean(ret))

print("Spread: " + format(spread_price, ".5f") + " | sd_1m: " + format(sd, ".5f") + " | mean_1m: " + format(mean_ret, "+.6f"))
print("N retornos fuente: " + str(len(ret)))
print("")

header = "{:<6} | {:<12} | {:<8} | {:<8} | {:<8} | {:<8} | {:<10} | {:<10}".format(
    "H", "Mode", "PF", "P(TP)%", "P(SL)%", "P>0%", "E[pts]", "Sprd/TP%"
)
print(header)
print("-" * len(header))

# Parametros mas realistas: TP=1.5*sigma_h, SL=1.0*sigma_h
for h in [1, 10, 60, 120]:
    for mode in ["gaussian", "block", "student_t"]:
        mc = mc_first_passage(ret, price, spread_price, horizon_mins=h,
                              tp_mult=1.5, sl_mult=1.0,
                              n_paths=3000, block=10, seed=42, mode=mode)
        if mc is None:
            continue
        line = "{:<6} | {:<12} | {:<8.3f} | {:<8.1f} | {:<8.1f} | {:<8.1f} | {:<10.4f} | {:<10.1f}".format(
            str(h) + "m", mode, mc["mc_pf"], mc["prob_tp_pct"], mc["prob_sl_pct"],
            mc["prob_green_pct"], mc["expected_pts"], mc["spread_to_tp_pct"])
        print(line)
    print("")

print("=" * 100)
print(" TEST 2: parametros simetricos (TP=SL=1.5*sigma_h) -- random walk deberia dar ~50/50")
print("=" * 100)
header2 = "{:<6} | {:<12} | {:<8} | {:<8} | {:<8} | {:<8} | {:<10}".format(
    "H", "Mode", "PF", "P(TP)%", "P(SL)%", "P>0%", "E[pts]"
)
print(header2)
print("-" * len(header2))
for h in [1, 10, 60, 120]:
    for mode in ["gaussian", "block"]:
        mc = mc_first_passage(ret, price, spread_price, horizon_mins=h,
                              tp_mult=1.5, sl_mult=1.5,
                              n_paths=3000, block=10, seed=42, mode=mode)
        if mc is None:
            continue
        line = "{:<6} | {:<12} | {:<8.3f} | {:<8.1f} | {:<8.1f} | {:<8.1f} | {:<10.4f}".format(
            str(h) + "m", mode, mc["mc_pf"], mc["prob_tp_pct"], mc["prob_sl_pct"],
            mc["prob_green_pct"], mc["expected_pts"])
        print(line)
    print("")
