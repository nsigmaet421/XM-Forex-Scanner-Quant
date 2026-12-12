# Tarea 5 - Reportes y puertas de aceptacion.
# Si falla UNA puerta, la estrategia sigue siendo hipotesis.
from datetime import datetime, timezone
from .settings import ROOT, REPORTS_DIR


def fmt(x, nd=2):
    if x is None:
        return "-"
    if isinstance(x, float):
        if x != x:
            return "-"
        if x == float("inf"):
            return "inf"
        return format(x, "." + str(nd) + "f")
    return str(x)


def evaluate_gates(res, cfg):
    g = cfg.get("validation", {}) or {}
    min_pf = float(g.get("min_profit_factor", 1.2))
    min_trades = int(g.get("min_oos_trades", 100))
    max_dd = float(g.get("max_dd_pct", 15.0))
    max_ruin = float(g.get("max_ruin_pct", 5.0))

    oos = res.get("oos") or {}
    stress = res.get("stress_oos") or {}
    mc = res.get("montecarlo") or {}
    mc_ok = bool(mc.get("ok"))

    gates = [
        ("profit_factor OOS >= " + fmt(min_pf), oos.get("profit_factor", 0.0) >= min_pf),
        ("expectancy OOS > 0 MXN", oos.get("expectancy_mxn", 0.0) > 0.0),
        ("operaciones OOS >= " + str(min_trades), oos.get("trades", 0) >= min_trades),
        ("max drawdown OOS <= " + fmt(max_dd, 1) + "%", oos.get("max_drawdown_pct", 100.0) <= max_dd),
        ("expectancy con costos x" + fmt(res.get("cost_stress", 2.0), 1) + " > 0 MXN",
         stress.get("expectancy_mxn", 0.0) > 0.0),
        ("prob. ruina Monte Carlo <= " + fmt(max_ruin, 1) + "%",
         mc_ok and mc.get("prob_ruin_pct", 100.0) <= max_ruin),
    ]

    passed = all(ok for _, ok in gates)

    return {
        "gates": gates,
        "passed": passed,
        "mc_evaluable": mc_ok,
        "verdict": (
            "CANDIDATA A PAPER TRADING (no es garantia de rentabilidad)"
            if passed else "NO VALIDADA - sigue siendo hipotesis"
        )
    }


def build_markdown(res, cfg):
    a = cfg.get("account", {}) or {}
    rk = cfg.get("risk", {}) or {}
    co = cfg.get("costs", {}) or {}
    st = cfg.get("strategy", {}) or {}
    mk = cfg.get("market", {}) or {}

    L = []
    L.append("# Reporte Etapa 5 - Backtest / Walk-Forward / Monte Carlo")
    L.append("")
    L.append("Generado (UTC): " + str(res.get("generated_utc", "")))
    L.append("Modo: SOLO SIMULACION. Feed externo (Twelve Data), no bid/ask de XM.")
    L.append("")
    L.append("## Configuracion")
    L.append("")
    L.append("- Perfil/mode: " + str(cfg.get("mode", "mediano_plazo")))
    L.append("- Cuenta: " + str(a.get("entity")) + " / " + str(a.get("account_type"))
             + " / " + str(a.get("currency")) + " / 1:" + str(a.get("leverage")))
    L.append("- Swap-free: " + str(a.get("swap_free", co.get("swap_free", False))))
    L.append("- Balance inicial: $" + fmt(a.get("starting_balance_mxn")) + " MXN")
    L.append("- Riesgo por operacion: " + fmt(rk.get("risk_per_trade_pct")) + "%")
    L.append("- Costos: spread " + fmt(co.get("spread_pips_est")) + " + slippage "
             + fmt(co.get("slippage_pips_est")) + " pips")
    L.append("- USD/MXN: " + fmt(res.get("usdmxn"))
             + (" (real)" if res.get("fx_live") else " (FALLBACK)"))
    L.append("- Temporalidades: fast=" + str(mk.get("tf_fast"))
             + " slow=" + str(mk.get("tf_slow")))
    L.append("- Pares: " + ", ".join(mk.get("pairs", [])))
    if res.get("portfolio"):
        L.append("- Backtest: cartera compartida (una sola cuenta de $"
                 + fmt(a.get("starting_balance_mxn")) + " MXN)")
    L.append("- Estrategia: EMA" + str(st.get("ema_fast")) + "/" + str(st.get("ema_slow"))
             + ", RSI" + str(st.get("rsi_period")) + ", ATR" + str(st.get("atr_period"))
             + ", SL " + fmt(st.get("sl_atr_multiplier")) + "xATR, RR "
             + fmt(st.get("tp_rr")) + ", swing " + str(st.get("swing_lookback"))
             + ", umbral " + str(st.get("score_threshold")))
    L.append("")
    L.append("## Cobertura de datos")
    L.append("")
    L.append("| Par | TF rapida | Velas rapida | TF lenta | Velas lenta | Desde | Hasta |")
    L.append("|---|---|---|---|---|---|---|")
    for c in res.get("coverage", []):
        L.append("| " + str(c.get("pair")) + " | " + str(c.get("tf_fast")) + " | "
                 + str(c.get("bars_fast")) + " | " + str(c.get("tf_slow")) + " | "
                 + str(c.get("bars_slow")) + " | " + str(c.get("from")) + " | "
                 + str(c.get("to")) + " |")
    if res.get("coverage_warning"):
        L.append("")
        L.append("> AVISO: " + str(res["coverage_warning"]))
    L.append("")
    L.append("## Desglose por par (informativo)")
    L.append("")
    L.append("Los trades se ejecutaron sobre UNA sola cuenta compartida; "
             "este desglose NO es una curva independiente por par.")
    L.append("")
    L.append("| Par | Trades | Win % | PF | Expectancy MXN | PnL MXN |")
    L.append("|---|---|---|---|---|---|")
    for item in res.get("per_pair", []):
        m = item.get("metrics") or {}
        L.append("| " + str(item.get("pair")) + " | " + str(m.get("trades", 0)) + " | "
                 + fmt(m.get("win_rate_pct")) + " | " + fmt(m.get("profit_factor"))
                 + " | " + fmt(m.get("expectancy_mxn")) + " | "
                 + fmt(m.get("net_pnl_mxn")) + " |")
    L.append("")
    L.append("## Walk-forward (agregado)")
    L.append("")
    L.append("Holdout: ultimo " + fmt(float(res.get("test_frac", 0.3)) * 100.0, 0)
             + "% cronologico. NO se uso para ajustar nada.")
    L.append("")
    L.append("| Muestra | Trades | Win % | PF | Expectancy MXN | PnL MXN | Max DD % |")
    L.append("|---|---|---|---|---|---|---|")
    for name, key in (("In-sample", "in_sample"), ("OUT-OF-SAMPLE", "oos")):
        m = res.get(key) or {}
        L.append("| " + name + " | " + str(m.get("trades", 0)) + " | "
                 + fmt(m.get("win_rate_pct")) + " | " + fmt(m.get("profit_factor"))
                 + " | " + fmt(m.get("expectancy_mxn")) + " | "
                 + fmt(m.get("net_pnl_mxn")) + " | " + fmt(m.get("max_drawdown_pct")) + " |")
    L.append("")
    L.append("### Stress de costos x" + fmt(res.get("cost_stress", 2.0), 1))
    L.append("")
    s = res.get("stress_oos") or {}
    L.append("Trades " + str(s.get("trades", 0)) + " | PF " + fmt(s.get("profit_factor"))
             + " | Expectancy $" + fmt(s.get("expectancy_mxn")) + " MXN")
    L.append("")
    L.append("## Monte Carlo")
    L.append("")
    mc = res.get("montecarlo") or {}
    if not mc.get("ok"):
        L.append("NO EVALUABLE: " + str(mc.get("reason", "sin datos")))
    else:
        L.append("Trayectorias: " + str(mc.get("n_paths")) + " | bloque: "
                 + str(mc.get("block_size")) + " | semilla: " + str(mc.get("seed")))
        L.append("Limite diario: $" + fmt(mc.get("daily_limit_mxn")) + " MXN")
        L.append("Piso de ruina: $" + fmt(mc.get("ruin_floor_mxn")) + " MXN")
        L.append("")
        L.append("| Metrica | P5 | P50 | P95 |")
        L.append("|---|---|---|---|")
        L.append("| Equity final (MXN) | " + fmt(mc.get("final_equity_p5")) + " | "
                 + fmt(mc.get("final_equity_p50")) + " | " + fmt(mc.get("final_equity_p95")) + " |")
        L.append("| Max DD (%) | - | " + fmt(mc.get("max_dd_pct_p50")) + " | "
                 + fmt(mc.get("max_dd_pct_p95")) + " |")
        L.append("")
        L.append("- Prob. ruina: " + fmt(mc.get("prob_ruin_pct")) + "%")
        L.append("- Peor racha (P50/P95): " + fmt(mc.get("worst_streak_p50"), 0)
                 + " / " + fmt(mc.get("worst_streak_p95"), 0))
        L.append("- Limite diario activado (prom./trayectoria): "
                 + fmt(mc.get("avg_daily_blocks_per_path")))
        L.append("")
        L.append("> REMUESTREA operaciones pasadas. NO es prediccion.")
    L.append("")
    L.append("## Puertas de aceptacion")
    L.append("")
    L.append("| Criterio | Resultado |")
    L.append("|---|---|")
    for label, ok in (res.get("gates", {}) or {}).get("gates", []):
        L.append("| " + label + " | " + ("PASS" if ok else "FAIL") + " |")
    L.append("")
    L.append("### Veredicto: " + str((res.get("gates", {}) or {}).get("verdict", "-")))
    L.append("")
    L.append("## Limitaciones")
    L.append("")
    L.append("- Feed externo composite, no bid/ask de XM.")
    L.append("- margin_levels_verified=false. specs_verified=false.")
    L.append("- Relleno conservador: SL primero si SL y TP caen en la misma vela.")
    L.append("- Backtest de cartera compartida: un solo equity, margen y limites globales.")
    L.append("- Vela lenta alineada por su cierre real (sin look-ahead).")
    L.append("- Cache historico local (MT5 + Twelve Data incremental) con frescura de 3 dias habiles.")
    L.append("- Nada de esto es rentabilidad esperada ni asesoramiento financiero.")
    return "\n".join(L) + "\n"


def save_report(text, name=None):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    name = name or ("etapa5_" + datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S") + ".md")
    p = REPORTS_DIR / name
    p.write_text(text, encoding="utf-8")
    return p
