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

header = "{:<6} | {:<12} | {:<10} | {:<10} | {:<12} | {:<10}".format(
    "H", "Mode", "PF", "P(win)%", "E[pts]", "Spread/TP%"
)
print(header)
print("-" * len(header))

# Parametros mas realistas: TP_net = 2*sigma_h, SL_net = 1*sigma_h
for h in [1, 10, 60, 120]:
    for mode in ["gaussian", "block", "student_t"]:
        mc = mc_first_passage(ret, price, spread_price, horizon_mins=h,
                              tp_mult=2.0, sl_mult=1.0,
                              n_paths=3000, block=10, seed=42, mode=mode)
        if mc is None:
            continue
        line = "{:<6} | {:<12} | {:<10.3f} | {:<10.1f} | {:<12.4f} | {:<10.1f}".format(
            str(h) + "m", mode, mc["mc_pf"], mc["prob_win_pct"],
            mc["expected_pts"], mc["spread_to_tp_pct"])
        print(line)
    print("")
