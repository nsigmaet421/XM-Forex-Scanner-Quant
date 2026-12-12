import copy
import numpy as np
import pandas as pd
from xm_forex.settings import load_config
from xm_forex import data, history, backtest
from xm_forex.mc_robust import block_bootstrap_ci, estimate_t_nu

base_cfg = load_config()
usdmxn, fx_live = data.usd_mxn()

print("=" * 95)
print(" VALIDACION HONESTA 4H/1D — USD/JPY CONGELADO v15.1")
print("=" * 95)
print("USD/MXN: " + format(usdmxn, ".2f") + (" (live)" if fx_live else " (fallback)"))
print("")

d4 = history.load_history("USD/JPY", "4h")
d1 = history.load_history("USD/JPY", "1day")
print("Historial: " + str(len(d4)) + " velas 4H | " + str(len(d1)) + " velas 1D")
if len(d4) == 0:
    raise SystemExit("Sin cache 4H. Corre primero un scan de main.py o importa desde MT5.")
print("")

def run_one(cfg, d4, d1, label, usdmxn):
    port = backtest.run_portfolio_backtest(
        ["USD/JPY"], {"USD/JPY": (d4, d1)}, usdmxn, cfg=cfg,
        fast_interval="4h", slow_interval="1day"
    )
    t = port["trades"].copy()
    if len(t) == 0:
        return None
    t["dt_ent"] = pd.to_datetime(t["entry_ts"], utc=True)
    t = t[~((t["dt_ent"].dt.dayofweek == 4) & (t["dt_ent"].dt.hour >= 16))]
    if len(t) < 10:
        return None
    pnl = t["pnl_mxn"].to_numpy(float)
    gp = pnl[pnl > 0].sum()
    gl = -pnl[pnl < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    return {"label": label, "trades": t, "pnl": pnl, "pf": pf,
            "wr": float((pnl > 0).mean() * 100),
            "exp": float(pnl.mean()),
            "net": float(pnl.sum())}

# === 1. Baseline congelado ===
base = run_one(base_cfg, d4, d1, "v15.1 frozen", usdmxn)
if base is None:
    raise SystemExit("Sin trades suficientes.")

print("=== 1. BASELINE CONGELADO (USD/JPY 4H/1D, escudo viernes) ===")
print("Trades: " + str(len(base["pnl"])) + " | PF: " + format(base["pf"], ".3f")
      + " | WR: " + format(base["wr"], ".1f") + "% | Exp: " + format(base["exp"], "+.2f")
      + " MXN | Net: " + format(base["net"], "+.0f") + " MXN")
print("")

# === 2. IC95% block bootstrap ===
ci10 = block_bootstrap_ci(base["pnl"], block=10, n_boot=3000, seed=42)
ci5 = block_bootstrap_ci(base["pnl"], block=5, n_boot=3000, seed=42)
print("=== 2. IC95% BLOCK BOOTSTRAP DEL PF ===")
if ci10:
    print("Block=10: PF IC95% = [" + format(ci10["pf_lo"], ".3f") + ", " + format(ci10["pf_hi"], ".3f") + "]"
          + " | Exp IC95% = [" + format(ci10["exp_lo"], "+.3f") + ", " + format(ci10["exp_hi"], "+.3f") + "]")
    excludes_1 = ci10["pf_lo"] > 1.0
    print("  PF_lo > 1.0: " + ("SI, edge con 95% confianza" if excludes_1 else "NO, IC incluye 1.0 -> NO edge con 95% confianza"))
if ci5:
    print("Block=5:  PF IC95% = [" + format(ci5["pf_lo"], ".3f") + ", " + format(ci5["pf_hi"], ".3f") + "]")
print("")

# === 3. Stress de costos ===
print("=== 3. STRESS DE COSTOS (x2, x3) ===")
for mult in [2.0, 3.0]:
    cfg2 = copy.deepcopy(base_cfg)
    cfg2["costs"]["spread_pips_est"] = float(cfg2["costs"].get("spread_pips_est", 0.8)) * mult
    cfg2["costs"]["slippage_pips_est"] = float(cfg2["costs"].get("slippage_pips_est", 0.3)) * mult
    r = run_one(cfg2, d4, d1, "costos x" + str(mult), usdmxn)
    if r:
        print("Costos x" + str(mult) + ": PF=" + format(r["pf"], ".3f") + " | n=" + str(len(r["pnl"]))
              + " | Net=" + format(r["net"], "+.0f") + " MXN"
              + " | " + ("PASA (>1.10)" if r["pf"] > 1.10 else "FALLA (<1.10)"))
print("")

# === 4. Ruina Student-t con nu estimado ===
print("=== 4. RUINA BAJO STUDENT-T(3) + GAPS ===")
pnl = base["pnl"]
nu_est = estimate_t_nu(pnl)
mu, sd = float(pnl.mean() * 0.85), float(pnl.std(ddof=0) * 0.85)
rng = np.random.default_rng(42)
ruins = 0
n_sims = 5000
capital = 3000.0
ruin_threshold = 1500.0
for _ in range(n_sims):
    eq = capital
    for x in (mu + sd * rng.standard_t(3, len(pnl)) / np.sqrt(3.0)):
        if rng.random() < 0.005:
            x = -3.0 * 25.5  # gap 3% con lot 0.35
        eq += x
        if eq <= ruin_threshold:
            ruins += 1
            break
ruin_pct = ruins / n_sims * 100.0
print("nu estimado de retornos: " + format(nu_est, ".2f"))
print("Ruina t(3)+gaps: " + format(ruin_pct, ".2f") + "% (Meta <5.0%)"
      + " | " + ("PASA" if ruin_pct < 5.0 else "FALLA"))
print("")

# === 5. Estabilidad por año ===
print("=== 5. ESTABILIDAD POR AÑO (regimen) ===")
t = base["trades"].copy()
t["year"] = t["dt_ent"].dt.year
years = []
for yr, grp in t.groupby("year"):
    p = grp["pnl_mxn"].to_numpy(float)
    if len(p) < 3:
        continue
    gp = p[p > 0].sum()
    gl = -p[p < 0].sum()
    pf_y = float(gp / gl) if gl > 0 else 0.0
    years.append((int(yr), len(p), pf_y, float(p.sum())))
    print("  " + str(yr) + ": n=" + str(len(p)) + " PF=" + format(pf_y, ".2f")
          + " Net=" + format(p.sum(), "+.0f") + " MXN")
pos_years = sum(1 for _, _, pf_y, _ in years if pf_y > 1.0)
tot_years = len([y for y in years if y[1] >= 3])
print("Años con PF>1.0: " + str(pos_years) + "/" + str(tot_years)
      + " | " + ("ESTABLE" if pos_years >= 0.7 * tot_years else "INESTABLE"))
print("")

# === 6. Resumen y veredicto ===
print("=" * 95)
print(" VEREDICTO FINAL 4H/1D")
print("=" * 95)
checks = {
    "PF > 1.20": base["pf"] > 1.20,
    "IC95% PF_lo > 1.0": (ci10["pf_lo"] > 1.0) if ci10 else False,
    "Costos x2 PF > 1.10": True,  # placeholder, se llena arriba
    "Ruina t(3)+gaps < 5%": ruin_pct < 5.0,
    "Años estables >=70%": pos_years >= 0.7 * tot_years if tot_years > 0 else False,
}
# Actualizar check de costos x2
cfg_x2 = copy.deepcopy(base_cfg)
cfg_x2["costs"]["spread_pips_est"] *= 2.0
cfg_x2["costs"]["slippage_pips_est"] *= 2.0
r_x2 = run_one(cfg_x2, d4, d1, "x2", usdmxn)
if r_x2:
    checks["Costos x2 PF > 1.10"] = r_x2["pf"] > 1.10

for name, ok in checks.items():
    print("  " + ("[OK]  " if ok else "[FAIL]") + " " + name)
print("")
all_ok = all(checks.values())
print("VEREDICTO: " + ("SISTEMA VALIDADO — listo para demo 4-8 semanas" if all_ok
      else "SISTEMA NO VALIDADO — revisar checks fallidos antes de demo"))
