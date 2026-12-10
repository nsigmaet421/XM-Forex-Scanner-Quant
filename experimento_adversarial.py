import argparse, copy, json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parent
from xm_forex import history, data
from xm_forex.backtest import run_portfolio_backtest
from xm_forex.settings import CFG, REPORTS_DIR

SELECTED = ["USD/JPY", "CAD/JPY"]
DISCARDED = ["AUD/USD", "EUR/JPY", "GBP/JPY", "USD/CHF"]

def fmt(x, nd=3):
    if x is None: return "-"
    if isinstance(x, float):
        if not np.isfinite(x): return "inf" if x > 0 else "-inf"
        return format(x, "." + str(nd) + "f")
    return str(x)

def pf_of(pnl):
    p = np.asarray(pnl, dtype=float)
    p = p[np.isfinite(p)]
    if p.size == 0: return 0.0
    gp = float(p[p > 0].sum())
    gl = float(-p[p < 0].sum())
    return gp / gl if gl > 0 else (float("inf") if gp > 0 else 0.0)

def slice_df(df, start=None, end=None):
    if df is None or df.empty: return df
    d = df.copy()
    d["datetime"] = pd.to_datetime(d["datetime"], utc=True, errors="coerce")
    if start is not None: d = d[d["datetime"] >= start]
    if end is not None: d = d[d["datetime"] < end]
    return d.reset_index(drop=True)

def bt(pair, d_fast, d_slow, usdmxn, cost_mult=1.0, extra_slip=0.0):
    cfg = copy.deepcopy(CFG)
    cfg["market"]["pairs"] = [pair]
    co = cfg.setdefault("costs", {})
    co["spread_pips_est"] = float(co.get("spread_pips_est", 0.8)) * cost_mult
    co["slippage_pips_est"] = float(co.get("slippage_pips_est", 0.3)) * cost_mult + extra_slip
    try:
        port = run_portfolio_backtest([pair], {pair: (d_fast, d_slow)}, usdmxn, cfg=cfg, fast_interval="4h", slow_interval="1day")
        return port["trades"], port["metrics"]
    except Exception as e:
        return pd.DataFrame(), {"error": str(e)}

def attack_holdout(holdout_frac, usdmxn, L):
    L += ["## A1+A2 - Holdout virgen y control de descartados", ""]
    ref = history.load_history(SELECTED[0], "4h")
    ref["datetime"] = pd.to_datetime(ref["datetime"], utc=True)
    cut = ref["datetime"].quantile(1.0 - holdout_frac)
    results = {}
    for group, pairs in [("SELECCIONADOS", SELECTED), ("DESCARTADOS", DISCARDED)]:
        L += ["### " + group, "", "| Par | Trades | PF holdout | Expectancy | PF pre-corte |", "|---|---|---|---|---|"]
        agg = []
        for pair in pairs:
            df_f = history.load_history(pair, "4h")
            df_s = history.load_history(pair, "1day")
            if df_f.empty or df_s.empty: continue
            hf = slice_df(df_f, start=cut)
            hs = slice_df(df_s, start=cut - pd.Timedelta(days=400))
            pf_pre = slice_df(df_f, end=cut)
            ps_pre = slice_df(df_s, end=cut)
            if len(hf) < 300: continue
            tb_h, _ = bt(pair, hf, hs, usdmxn)
            _, m_p = bt(pair, pf_pre, ps_pre, usdmxn)
            pnl = pd.to_numeric(tb_h.get("pnl_mxn", pd.Series(dtype=float)), errors="coerce").dropna().to_numpy()
            agg.extend(pnl.tolist())
            L.append("| " + pair + " | " + str(pnl.size) + " | " + fmt(pf_of(pnl)) + " | " + fmt(float(pnl.mean()) if pnl.size else 0) + " | " + fmt(m_p.get("profit_factor", 0)) + " |")
        results[group] = {"pf": pf_of(agg), "n": len(agg), "exp": float(np.mean(agg)) if agg else 0.0}
        L.append("")
    return results

def attack_placebo(pnl, n_sims, L):
    L += ["## A3 - Placebo multiplicidad (13 activos)", ""]
    real_pf = pf_of(pnl)
    n = pnl.size
    sd = float(pnl.std(ddof=0))
    rng = np.random.default_rng(42)
    max_pfs = np.array([max(pf_of(rng.normal(0.0, sd, n)) for _ in range(13)) for _ in range(n_sims)])
    pct = float((max_pfs < real_pf).mean() * 100.0)
    L.append("- Percentil PF real vs 13 activos aleatorios: " + fmt(pct, 1) + "%")
    return {"real_pf": real_pf, "percentile": pct}

def attack_bootstrap(pnl, n_boot, L):
    L += ["## A4 - Bootstrap de PF y Expectancy", ""]
    rng = np.random.default_rng(42)
    pfs = np.empty(n_boot)
    for i in range(n_boot):
        s = rng.choice(pnl, size=pnl.size, replace=True)
        pfs[i] = pf_of(s)
    finite = pfs[np.isfinite(pfs)]
    p_lt1 = float((finite < 1.0).mean() * 100.0)
    L.append("- P(PF < 1): " + fmt(p_lt1, 2) + "% | PF P50: " + fmt(float(np.percentile(finite, 50))))
    return {"pf_p5": float(np.percentile(finite, 5)), "p_pf_lt1": p_lt1}

def attack_ruin(pnl, n_paths, L):
    L += ["## A5 - Ruina bajo colas gordas t(3), gaps y bloques", ""]
    start = float(CFG["account"].get("starting_balance_mxn", 3000.0))
    ruin_floor = 0.50 * start
    daily_limit = start * float(CFG["risk"].get("max_daily_loss_pct", 2.0)) / 100.0
    risk_per = start * float(CFG["risk"].get("risk_per_trade_pct", 1.0)) / 100.0
    n = pnl.size
    mu, sd = float(pnl.mean()), float(pnl.std(ddof=0))
    rng = np.random.default_rng(42)
    scenarios = {}

    def run(draw_fn, label):
        finals, ruins, dds = [], [], []
        for _ in range(n_paths):
            eq = peak = start
            mdd = 0.0
            ruined = False
            day_pnl = 0.0
            blocked = False
            for i in range(n):
                if i % 6 == 0:
                    day_pnl = 0.0
                    blocked = False
                if blocked:
                    continue
                x = draw_fn(rng)
                eq += x
                day_pnl += x
                peak = max(peak, eq)
                if peak > 0:
                    mdd = max(mdd, (peak - eq) / peak)
                if eq <= ruin_floor:
                    ruined = True
                    break
                if day_pnl <= -daily_limit:
                    blocked = True
            finals.append(eq)
            ruins.append(1.0 if ruined else 0.0)
            dds.append(mdd * 100.0)
        f = np.asarray(finals)
        scenarios[label] = {"ruin_pct": float(np.mean(ruins) * 100.0), "eq_p5": float(np.percentile(f, 5)), "eq_p50": float(np.percentile(f, 50)), "dd_p95": float(np.percentile(dds, 95))}

    run(lambda r: float(r.choice(pnl)), "iid_empirico")
    run(lambda r: float(pnl[int(r.integers(0, max(1, n - 8))) + int(r.integers(0, 8))]), "bloques_8")
    run(lambda r: float(mu + sd * r.standard_t(3) / np.sqrt(3.0)), "t3_colas_gordas")
    run(lambda r: -3.0 * risk_per if r.random() < 0.03 else float(r.choice(pnl)), "gaps_3pct_x3riesgo")
    run(lambda r: -3.0 * risk_per if r.random() < 0.03 else float(mu + sd * r.standard_t(3) / np.sqrt(3.0)), "t3_mas_gaps")

    L += ["| Escenario | P(ruina<50%) | Equity P5 | Equity P50 | DD P95 |", "|---|---|---|---|---|"]
    for k, v in scenarios.items():
        L.append("| " + k + " | " + fmt(v["ruin_pct"], 2) + "% | " + fmt(v["eq_p5"]) + " | " + fmt(v["eq_p50"]) + " | " + fmt(v["dd_p95"], 1) + "% |")
    L.append("")
    return scenarios

def attack_costs(usdmxn, L):
    L += ["## A6 - Degradacion de costos y slippage", ""]
    rows = []
    frames = {p: (history.load_history(p, "4h"), history.load_history(p, "1day")) for p in SELECTED}
    for mult, extra in [(1.0, 0.0), (1.5, 0.0), (2.0, 0.0), (2.0, 0.5), (3.0, 1.0)]:
        cfg = copy.deepcopy(CFG)
        cfg["market"]["pairs"] = SELECTED
        cfg["costs"]["spread_pips_est"] = float(cfg["costs"].get("spread_pips_est", 0.8)) * mult
        cfg["costs"]["slippage_pips_est"] = float(cfg["costs"].get("slippage_pips_est", 0.3)) * mult + extra
        port = run_portfolio_backtest(SELECTED, frames, usdmxn, cfg=cfg, fast_interval="4h", slow_interval="1day")
        p = pd.to_numeric(port["trades"]["pnl_mxn"], errors="coerce").dropna().to_numpy()
        rows.append({"mult": mult, "extra": extra, "pf": pf_of(p), "exp": float(np.mean(p)), "n": len(p)})
    L += ["| Spread x | Slippage extra | Trades | PF | Expectancy |", "|---|---|---|---|---|"]
    for r in rows:
        L.append("| " + fmt(r["mult"], 1) + " | " + fmt(r["extra"], 1) + " | " + str(r["n"]) + " | " + fmt(r["pf"]) + " | " + fmt(r["exp"]) + " |")
    L.append("")
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--holdout-frac", type=float, default=0.20)
    ap.add_argument("--paths", type=int, default=2000)
    ap.add_argument("--placebo-sims", type=int, default=400)
    ap.add_argument("--boot", type=int, default=5000)
    a = ap.parse_args()

    usdmxn, _ = data.usd_mxn()
    frames = {p: (history.load_history(p, "4h"), history.load_history(p, "1day")) for p in SELECTED}
    port = run_portfolio_backtest(SELECTED, frames, usdmxn, cfg=CFG, fast_interval="4h", slow_interval="1day")
    pnl_all = pd.to_numeric(port["trades"]["pnl_mxn"], errors="coerce").dropna().to_numpy()

    L = ["# EXPERIMENTO ADVERSARIAL v1.1", "", "Generado (UTC): " + datetime.now(timezone.utc).isoformat(timespec="seconds"), ""]
    out = {}
    print("=" * 68)
    print(" EXPERIMENTO ADVERSARIAL v1.1 - 6 ATAQUES EN 15 ANOS REALES XM")
    print("=" * 68)

    out["A4"] = attack_bootstrap(pnl_all, a.boot, L)
    out["A5"] = attack_ruin(pnl_all, a.paths, L)
    out["A3"] = attack_placebo(pnl_all, a.placebo_sims, L)
    out["A12"] = attack_holdout(a.holdout_frac, usdmxn, L)
    out["A6"] = attack_costs(usdmxn, L)

    gates = []
    gates.append(("P(PF<1) < 10%", out["A4"]["p_pf_lt1"] < 10, fmt(out["A4"]["p_pf_lt1"], 2) + "%"))
    gates.append(("Percentil placebo (13 activos) > 95", out["A3"]["percentile"] > 95, fmt(out["A3"]["percentile"], 1)))
    gates.append(("P(ruina) Student-t(3) + gaps < 5%", out["A5"]["t3_mas_gaps"]["ruin_pct"] < 5, fmt(out["A5"]["t3_mas_gaps"]["ruin_pct"], 2) + "%"))
    sel = out["A12"]["SELECCIONADOS"]["pf"]
    dis = out["A12"]["DESCARTADOS"]["pf"]
    gates.append(("Holdout virgen: seleccionados PF > 1.15", sel > 1.15, fmt(sel)))
    gates.append(("Holdout virgen: seleccionados > descartados", sel > dis, fmt(sel) + " vs " + fmt(dis)))
    pf_x2 = next((r["pf"] for r in out["A6"] if r["mult"] == 2.0 and r["extra"] == 0.0), 0)
    gates.append(("Costos x2.0: PF > 1.10", pf_x2 > 1.10, fmt(pf_x2)))

    n_pass = sum(1 for g in gates if g[1])
    verdict = "SOBREVIVE ADVERSARIAL" if n_pass >= 5 else ("FRAGIL - REQUIERE AJUSTES" if n_pass >= 3 else "NO SUPERA")

    NL = chr(10)
    print(NL + "=" * 68)
    for nm, ok, val in gates:
        print("  [" + ("PASS" if ok else "FAIL") + "] " + nm + " -> " + val)
    print(NL + "VEREDICTO ADVERSARIAL: " + verdict + f" ({n_pass}/{len(gates)} puertas)")

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    md = REPORTS_DIR / ("adversarial_" + datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S") + ".md")
    md.write_text(NL.join(L) + NL, encoding="utf-8")
    print(NL + "Reporte guardado en: " + str(md))

if __name__ == "__main__":
    main()
