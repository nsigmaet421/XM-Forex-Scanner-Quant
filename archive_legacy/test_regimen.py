import copy
import numpy as np
import pandas as pd
from xm_forex.settings import load_config
from xm_forex import data, history, backtest
from xm_forex.mc_robust import block_bootstrap_ci

base_cfg = load_config()
usdmxn, _ = data.usd_mxn()
d4 = history.load_history("USD/JPY", "4h")
d1 = history.load_history("USD/JPY", "1day")

print("=" * 95)
print(" TEST DE REGIMEN: filtros mas estrictos vs baseline, por año")
print("=" * 95)
print("")

def run_one(cfg):
    port = backtest.run_portfolio_backtest(
        ["USD/JPY"], {"USD/JPY": (d4, d1)}, usdmxn, cfg=cfg,
        fast_interval="4h", slow_interval="1day"
    )
    t = port["trades"].copy()
    if len(t) == 0:
        return None
    t["dt_ent"] = pd.to_datetime(t["entry_ts"], utc=True)
    t = t[~((t["dt_ent"].dt.dayofweek == 4) & (t["dt_ent"].dt.hour >= 16))]
    if len(t) < 20:
        return None
    pnl = t["pnl_mxn"].to_numpy(float)
    gp = pnl[pnl > 0].sum()
    gl = -pnl[pnl < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    t["year"] = t["dt_ent"].dt.year
    yearly = {}
    for yr, g in t.groupby("year"):
        p = g["pnl_mxn"].to_numpy(float)
        if len(p) < 3:
            continue
        gp_y = p[p > 0].sum()
        gl_y = -p[p < 0].sum()
        pf_y = float(gp_y / gl_y) if gl_y > 0 else 0.0
        yearly[int(yr)] = (len(p), pf_y)
    return {"trades": t, "pnl": pnl, "pf": pf, "n": len(pnl),
            "wr": float((pnl > 0).mean() * 100), "yearly": yearly}

# === Baseline ===
base = run_one(base_cfg)
if base is None:
    raise SystemExit("Sin trades baseline")
ci_base = block_bootstrap_ci(base["pnl"], block=10, n_boot=3000, seed=42)
print("BASELINE (ADX>=22, H>=0.53, score>=70):")
print("  Trades: " + str(base["n"]) + " | PF: " + format(base["pf"], ".3f")
      + " | IC95% PF: [" + format(ci_base["pf_lo"], ".3f") + ", " + format(ci_base["pf_hi"], ".3f") + "]")
print("")

# === Filtros candidatos (pre-registrados) ===
filtros = [
    ("ADX>=26 (vs 22)", {"min_adx": 26.0, "max_adx_range": 22.0}),
    ("ADX>=28", {"min_adx": 28.0, "max_adx_range": 22.0}),
    ("H>=0.58 (vs 0.53)", {"max_entropy": 0.96}),  # H se controla en decide, aquí proxy
    ("Score>=80 (vs 70)", {"score_threshold": 80}),
    ("Score>=85", {"score_threshold": 85}),
]

print("=" * 95)
print(" COMPARATIVA: filtros candidatos (pre-registrados) vs baseline")
print("=" * 95)
print("")

resultados = []
for name, overrides in filtros:
    cfg = copy.deepcopy(base_cfg)
    for k, v in overrides.items():
        if k in ("min_adx", "max_adx_range", "max_entropy", "score_threshold"):
            cfg["strategy"][k] = v
    r = run_one(cfg)
    if r is None:
        print(name + ": pocas señales")
        continue
    ci = block_bootstrap_ci(r["pnl"], block=10, n_boot=3000, seed=42)
    pos_years = sum(1 for yr, (n, pf_y) in r["yearly"].items() if pf_y > 1.0)
    tot_years = len([yr for yr, (n, _) in r["yearly"].items() if n >= 3])
    excluye_1 = ci["pf_lo"] > 1.0 if ci else False
    print(name + ":")
    print("  Trades: " + str(r["n"]) + " (baseline " + str(base["n"]) + ") | PF: " + format(r["pf"], ".3f")
          + " | IC95% PF: [" + format(ci["pf_lo"], ".3f") + ", " + format(ci["pf_hi"], ".3f") + "]"
          + (" <-- PF_lo>1.0" if excluye_1 else ""))
    print("  Años PF>1.0: " + str(pos_years) + "/" + str(tot_years))
    resultados.append({"name": name, "n": r["n"], "pf": r["pf"], "ci": ci,
                       "pos_years": pos_years, "tot_years": tot_years})
    print("")

# === Comparar trades eliminados por año ===
print("=" * 95)
print(" COMPARATIVA POR AÑO: ¿el filtro elimina trades buenos o malos?")
print("=" * 95)
print("")
print("{:<10} | {:<15} | {:<15} | {:<15}".format("Año", "Baseline(n, PF)", "Mejor filtro(n, PF)", "Diferencia"))
print("-" * 70)

# Elegir el filtro con mejor IC95% PF_lo
best = max(resultados, key=lambda x: x["ci"]["pf_lo"] if x["ci"] else 0.0) if resultados else None
if best:
    # Re-run best para obtener yearly
    best_cfg = copy.deepcopy(base_cfg)
    for name, overrides in filtros:
        if name == best["name"]:
            for k, v in overrides.items():
                best_cfg["strategy"][k] = v
            break
    best_run = run_one(best_cfg)
    if best_run:
        all_years = sorted(set(list(base["yearly"].keys()) + list(best_run["yearly"].keys())))
        for yr in all_years:
            b_n, b_pf = base["yearly"].get(yr, (0, 0.0))
            f_n, f_pf = best_run["yearly"].get(yr, (0, 0.0))
            diff = f_n - b_n
            print("{:<10} | n={:<3} PF={:<6.2f} | n={:<3} PF={:<6.2f} | Δn={:<+3}".format(
                str(yr), b_n, b_pf, f_n, f_pf, diff))
    print("")
    print("MEJOR FILTRO: " + best["name"])
    print("  PF: " + format(best["pf"], ".3f") + " | Trades: " + str(best["n"]))
    if best["ci"]:
        print("  IC95% PF: [" + format(best["ci"]["pf_lo"], ".3f") + ", " + format(best["ci"]["pf_hi"], ".3f") + "]")
    print("  Años PF>1.0: " + str(best["pos_years"]) + "/" + str(best["tot_years"]))
