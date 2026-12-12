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
spread_price = float(info.spread) * float(info.point)
price = float(df["close"].iloc[-1])
ret = df["close"].astype(float).diff().dropna().to_numpy(float)
sd = float(np.std(ret, ddof=1))
ret_neutral = ret - ret.mean()

print("Spread: " + format(spread_price, ".5f") + " | sd: " + format(sd, ".5f") + " | price: " + format(price, ".3f"))
print("")

def mc_uncertain_drift(returns, price, spread, h, p_mean, p_std, n_paths=3000, block=10, seed=42):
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
    tp = 1.5 * sigma_h
    sl = 1.0 * sigma_h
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
    return {"pf": float(gp / gl) if gl > 0 else 0.0,
            "P_tp": float(wins / n_paths * 100.0),
            "P_sl": float(losses / n_paths * 100.0),
            "P_green": float((arr > 0).mean() * 100.0),
            "E_pts": float(arr.mean())}

print("DIFERENCIA: drift perfecto vs drift incierto N(0.54, 0.02)")
print("")
header = "{:<6} | {:<12} | {:<8} | {:<8} | {:<8} | {:<10}".format(
    "H", "escenario", "PF", "P(TP)%", "P(SL)%", "E[pts]")
print(header)
print("-" * len(header))

for h in [10, 60, 120]:
    sigma_h = sd * np.sqrt(h)
    e_abs = 0.8 * sigma_h
    drift_perfect = (2 * 0.54 - 1) * e_abs / h
    mc_perfect = mc_first_passage(ret_neutral, price, spread_price, horizon_mins=h,
                                   tp_mult=1.5, sl_mult=1.0, n_paths=3000,
                                   block=10, seed=42, mode="block",
                                   drift_override=drift_perfect)
    mc_uncertain = mc_uncertain_drift(ret_neutral, price, spread_price, h,
                                       p_mean=0.54, p_std=0.02, n_paths=3000, block=10, seed=42)
    line_a = "{:<6} | {:<12} | {:<8.3f} | {:<8.1f} | {:<8.1f} | {:<10.4f}".format(
        str(h) + "m", "perfecto", mc_perfect["mc_pf"], mc_perfect["prob_tp_pct"],
        mc_perfect["prob_sl_pct"], mc_perfect["expected_pts"])
    line_b = "{:<6} | {:<12} | {:<8.3f} | {:<8.1f} | {:<8.1f} | {:<10.4f}".format(
        "", "incierto", mc_uncertain["pf"], mc_uncertain["P_tp"],
        mc_uncertain["P_sl"], mc_uncertain["E_pts"])
    print(line_a)
    print(line_b)
    print("")
