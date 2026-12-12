import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from xm_forex.mc_robust import mc_first_passage, block_bootstrap_ci, estimate_t_nu
from xm_forex.hft_stochastic import fit_rv_ridge, predict_sigma_h

if not mt5.initialize():
    raise SystemExit("Abre primero XM Global MT5.")

print("=" * 100)
print(" COMPARATIVO: MC GAUSSIANO vs BLOCK BOOTSTRAP vs STUDENT-T  |  RIDGE sigma_h")
print("=" * 100)

sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
pip = 0.01
spread_price = float(info.spread) * float(info.point)
spread_pips = spread_price / pip
price = float(df["close"].iloc[-1])
ret = df["close"].astype(float).diff().dropna().to_numpy(float)
nu_est = estimate_t_nu(ret)

print("Activo: " + sym + " | Velas M1: " + str(len(df)) + " | Spread: " + format(spread_pips, ".2f") + " pips | price: " + format(price, ".3f"))
print("Student-t nu estimada por MLE: " + format(nu_est, ".2f"))
print("")

rv = fit_rv_ridge(df, target_h=10, train_frac=0.65, purge=10)
if rv:
    sigma_pred = predict_sigma_h(df, rv)
    print("Ridge sigma_h=10m: R2 OOS = " + format(rv["r2_oos"], "+.3f") + " | MAE = " + format(rv["mae_oos"], ".6f") + " | sigma_pred = " + format(sigma_pred, ".6f"))
else:
    print("[WARN] Ridge no pudo entrenar")

print("")
header = "{:<8} | {:<12} | {:<10} | {:<10} | {:<12} | {:<12}".format(
    "H", "Mode", "PF", "P(win)%", "E[pts]", "Spread/TP%"
)
print(header)
print("-" * len(header))

HORIZONS = [1, 10, 60, 120]
for h in HORIZONS:
    for mode in ["gaussian", "block", "student_t"]:
        mc = mc_first_passage(ret, price, spread_price, horizon_mins=h,
                              tp_mult=1.35, sl_mult=1.15, n_paths=2000,
                              block=10, seed=42, mode=mode)
        if mc is None:
            continue
        line = "{:<8} | {:<12} | {:<10.3f} | {:<10.1f} | {:<12.4f} | {:<12.1f}".format(
            str(h) + "m", mode, mc["mc_pf"], mc["prob_win_pct"],
            mc["expected_pts"], mc["spread_to_tp_pct"])
        print(line)
    print("")

print("=" * 100)
print(" DEMO: Ancho de IC95% con autocorrelacion (block) vs iid (naive)")
print("=" * 100)
rng = np.random.default_rng(7)
n_sim = 200
p_base = 0.55
prev = 0
streak = np.zeros(n_sim)
for i in range(n_sim):
    if prev == 1:
        p = p_base + 0.15
    else:
        p = p_base - 0.10
    streak[i] = 1 if rng.random() < p else 0
    prev = int(streak[i])
pnls = np.where(streak == 1, 1.5, -1.0)

ci_block = block_bootstrap_ci(pnls, block=10, n_boot=3000, seed=42)
pfs_iid = []
for _ in range(3000):
    s = rng.choice(pnls, size=len(pnls), replace=True)
    gp = s[s > 0].sum()
    gl = -s[s < 0].sum()
    if gl > 0:
        pfs_iid.append(gp / gl)
ci_iid = (float(np.percentile(pfs_iid, 2.5)), float(np.percentile(pfs_iid, 97.5)))
pf_obs = pnls[pnls > 0].sum() / -pnls[pnls < 0].sum()
print("PF observado: " + format(pf_obs, ".3f"))
print("IC95% iid (naive)   : [" + format(ci_iid[0], ".3f") + ", " + format(ci_iid[1], ".3f") + "]  ancho=" + format(ci_iid[1]-ci_iid[0], ".3f"))
if ci_block:
    print("IC95% block(10)     : [" + format(ci_block["pf_lo"], ".3f") + ", " + format(ci_block["pf_hi"], ".3f") + "]  ancho=" + format(ci_block["pf_hi"]-ci_block["pf_lo"], ".3f"))
    diff = (ci_block["pf_hi"]-ci_block["pf_lo"]) - (ci_iid[1]-ci_iid[0])
    print("Diferencia de ancho : " + format(diff, "+.3f"))
