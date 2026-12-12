import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from xm_forex.mc_robust import mc_first_passage
from xm_forex.hft_stochastic import fit_rv_ridge, predict_sigma_h

if not mt5.initialize():
    raise SystemExit("Abre XM MT5.")

sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
pip = 0.01
spread_price = float(info.spread) * float(info.point)
price = float(df["close"].iloc[-1])
ret = df["close"].astype(float).diff().dropna().to_numpy(float)

rv = fit_rv_ridge(df, target_h=10, train_frac=0.65, purge=10)
sigma_pred_10m = predict_sigma_h(df, rv) if rv else None

if rv:
    print("Ridge R2 OOS: " + format(rv["r2_oos"], "+.3f"))
    print("sigma_pred(10m): " + format(sigma_pred_10m, ".6f"))
else:
    print("Ridge sin entrenar")

sd_emp = float(np.std(ret, ddof=1))
print("sd empirica (todos los M1): " + format(sd_emp, ".6f"))
print("")

header = "{:<6} | {:<10} | {:<10} | {:<10} | {:<12} | {:<10}".format(
    "H", "Mode", "PF", "P(win)%", "E[pts]", "Spread/TP%"
)
print(header)
print("-" * len(header))

params = {
    1:   {"tp": 3.0, "sl": 1.5},
    10:  {"tp": 2.0, "sl": 1.2},
    60:  {"tp": 1.5, "sl": 1.0},
    120: {"tp": 1.5, "sl": 1.0},
}

for h in [1, 10, 60, 120]:
    for mode in ["gaussian", "block", "student_t"]:
        mc = mc_first_passage(ret, price, spread_price, horizon_mins=h,
                              tp_mult=params[h]["tp"], sl_mult=params[h]["sl"],
                              n_paths=3000, block=10, seed=42, mode=mode)
        if mc is None:
            continue
        line = "{:<6} | {:<10} | {:<10.3f} | {:<10.1f} | {:<12.4f} | {:<10.1f}".format(
            str(h) + "m", mode, mc["mc_pf"], mc["prob_win_pct"],
            mc["expected_pts"], mc["spread_to_tp_pct"])
        print(line)
    print("")

print("=" * 100)
print(" CON RIDGE: retornos escalados para que sd coincida con sigma_pred(10m)")
print("=" * 100)
if sigma_pred_10m and sigma_pred_10m > 0:
    scale = sigma_pred_10m / sd_emp
    ret_scaled = ret * scale
    print("Escala aplicada: " + format(scale, ".3f") + " (sigma_pred/sd_emp)")
    for h in [10, 60, 120]:
        mc = mc_first_passage(ret_scaled, price, spread_price, horizon_mins=h,
                              tp_mult=params[h]["tp"], sl_mult=params[h]["sl"],
                              n_paths=3000, block=10, seed=42, mode="block")
        if mc is None:
            continue
        print("  h=" + str(h) + "m block+Ridge: PF=" + format(mc["mc_pf"], ".3f") +
              " | P(win)=" + format(mc["prob_win_pct"], ".1f") + "%")
