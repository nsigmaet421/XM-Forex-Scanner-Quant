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
spread = float(info.spread) * float(info.point)
price = float(df["close"].iloc[-1])
ret = df["close"].astype(float).diff().dropna().to_numpy(float)
ret_n = ret - ret.mean()
sd = float(np.std(ret_n, ddof=1))

print("Spread: " + format(spread, ".5f") + " | sd: " + format(sd, ".5f"))
print("")
print("SWEEP PAYOFF en h=120m, drift incierto N(0.54, 0.02)")
print("")

def mc_uncertain(returns, price, spread, h, p_mean, p_std, tp_mult, sl_mult, n_paths=3000, block=10, seed=42):
    rng = np.random.default_rng(seed)
    r = np.asarray(returns, dtype=float)
    sd_r = float(np.std(r, ddof=1))
    sigma_h = sd_r * np.sqrt(h)
    e_abs = 0.8 * sigma_h
    p_paths = rng.normal(p_mean, p_std, size=n_paths)
    drift_paths = (2 * p_paths - 1) * e_abs / h
    paths = np.zeros((n_paths, h))
    for i in range(n_paths):
        idx = rng.integers(0, len(r) - block, size=int(np.ceil(h / block)))
        block_samples = np.concatenate([r[j:j+block] for j in idx])[:h]
        paths[i] = block_samples + drift_paths[i]
    cum = np.cumsum(paths, axis=1)
    tp = tp_mult * sigma_h
    sl = sl_mult * sigma_h
    tp_mkt = tp + spread
    sl_mkt = max(1e-6, sl - spread)
    wins, losses, net_pts = 0, 0, []
    for p in cum:
        hit_tp = np.where(p >= tp_mkt)[0]
        hit_sl = np.where(p <= -sl_mkt)[0]
        t_tp = hit_tp[0] if len(hit_tp) else 10**9
        t_sl = hit_sl[0] if len(hit_sl) else 10**9
        if t_tp < t_sl:
            wins += 1; net_pts.append(tp)
        elif t_sl < t_tp:
            losses += 1; net_pts.append(-sl)
        else:
            net_pts.append(float(p[-1]) - spread)
    arr = np.array(net_pts)
    gp = arr[arr > 0].sum(); gl = -arr[arr < 0].sum()
    return {"pf": float(gp/gl) if gl > 0 else 0.0,
            "P_tp": float(wins/n_paths*100),
            "P_sl": float(losses/n_paths*100),
            "E_pts": float(arr.mean())}

header = "{:<8} | {:<8} | {:<8} | {:<8} | {:<10} | {:<10}".format(
    "tp_mult", "sl_mult", "PF", "P(TP)%", "P(SL)%", "E[pts]")
print(header)
print("-" * len(header))

combos = [
    (1.0, 1.0), (1.2, 1.0), (1.5, 1.0), (2.0, 1.0), (2.5, 1.0),
    (1.5, 0.8), (2.0, 0.8), (2.5, 0.8), (3.0, 0.8),
    (2.0, 0.6), (2.5, 0.6), (3.0, 0.6), (3.5, 0.6),
    (3.0, 0.5), (4.0, 0.5), (5.0, 0.5),
]
h = 120
for tp_m, sl_m in combos:
    m = mc_uncertain(ret_n, price, spread, h, 0.54, 0.02, tp_m, sl_m)
    verdict = " <-- POSITIVO" if m["E_pts"] > 0 else ""
    line = "{:<8.1f} | {:<8.1f} | {:<8.3f} | {:<8.1f} | {:<10.1f} | {:<10.5f}{}".format(
        tp_m, sl_m, m["pf"], m["P_tp"], m["P_sl"], m["E_pts"], verdict)
    print(line)
