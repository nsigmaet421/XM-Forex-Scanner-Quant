from xm_forex.settings import load_config
from xm_forex import data, history, backtest
from xm_forex.science_suite import full_risk_metrics, probability_of_overfitting, hour_performance_table

cfg = load_config()
pairs = ["USD/JPY", "USD/CHF"]
usdmxn, _ = data.usd_mxn()
frames = {p: (history.load_history(p, "4h"), history.load_history(p, "1day")) for p in pairs}

port = backtest.run_portfolio_backtest(pairs, frames, usdmxn, cfg=cfg, fast_interval="4h", slow_interval="1day")
t = port["trades"]
rm = full_risk_metrics(t, start_balance=3000.0)
pbo, pbo_lbl = probability_of_overfitting(t["pnl_mxn"].to_numpy(dtype=float))

print("=================================================================")
print(" AUDITORIA CIENTIFICA INSTITUCIONAL (FUSION LAB FINAL + v12.0)")
print("=================================================================")
print(f"Sharpe Anualizado  : {rm.get('sharpe_annual', 0):.2f}")
print(f"Sortino Anualizado : {rm.get('sortino_annual', 0):.2f}")
print(f"Calmar Ratio       : {rm.get('calmar_annual', 0):.2f}")
print(f"VaR 95% Diario     : {rm.get('var_95_daily_pct', 0):.2f}% | CVaR 95%: {rm.get('cvar_95_daily_pct', 0):.2f}%")
print(f"Bootstrap Exp (P5 / P50 / P95): ${rm.get('boot_exp_p5', 0):+.2f} / ${rm.get('boot_exp_p50', 0):+.2f} / ${rm.get('boot_exp_p95', 0):+.2f} MXN")
print(f"Probabilidad Real Expectancy > 0: {rm.get('prob_exp_gt_0', 0):.1f}%")
print(f"Probabilidad Overfitting (PBO)  : {pbo:.1f}% ({pbo_lbl})")
print("\n--- MAPA DE RENDIMIENTO POR HORA DE ENTRADA (UTC) ---")
print(hour_performance_table(t))
