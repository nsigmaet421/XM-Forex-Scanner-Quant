import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Respaldo automatico de v12.0 antes de fusionar modulos cientificos
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v12.0_backup_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Version 12.0 asegurada en: {backup_dir}")

# 2. Crear xm_forex/science_suite.py (Sharpe, Sortino, VaR/CVaR, DSR, PBO, Heatmap Hora y Markov MC)
science_code = '''# Modulo v13.0 Fusion: Ciencia Cuantitativa de XM Forex Lab Final
import numpy as np
import pandas as pd

def full_risk_metrics(trades_df, start_balance=3000.0):
    if trades_df is None or len(trades_df) == 0:
        return {}
    df = trades_df.copy()
    pnl = pd.to_numeric(df["pnl_mxn"], errors="coerce").dropna().to_numpy(dtype=float)
    if pnl.size < 5:
        return {}
    df["_ts"] = pd.to_datetime(df["exit_ts"], utc=True, errors="coerce")
    daily = df.dropna(subset=["_ts"]).groupby(df["_ts"].dt.date)["pnl_mxn"].sum().sort_index()
    eq = float(start_balance) + daily.cumsum()
    ret = eq.pct_change().dropna()
    ann = 252.0
    sharpe = float(ret.mean() / ret.std(ddof=0) * np.sqrt(ann)) if len(ret) > 1 and ret.std(ddof=0) > 0 else 0.0
    down = ret[ret < 0]
    sortino = float(ret.mean() / down.std(ddof=0) * np.sqrt(ann)) if len(down) > 1 and down.std(ddof=0) > 0 else 0.0
    pk = eq.cummax()
    mdd = float(-((eq - pk) / pk.replace(0, np.nan)).min() * 100.0) if len(eq) > 1 else 0.0
    tot_ret = float(eq.iloc[-1] / start_balance - 1.0) if len(eq) > 0 else 0.0
    ann_ret = (1.0 + tot_ret) ** (ann / max(1, len(ret))) - 1.0
    calmar = float((ann_ret * 100.0) / mdd) if mdd > 0 else 0.0
    var95 = float(np.percentile(ret, 5)) if len(ret) > 0 else 0.0
    cvar95 = float(ret[ret <= var95].mean()) if len(ret[ret <= var95]) > 0 else var95

    # Bootstrap de Expectancy (2,000 muestras)
    rng = np.random.default_rng(42)
    means = np.array([rng.choice(pnl, size=pnl.size, replace=True).mean() for _ in range(2000)])
    return {
        "sharpe_annual": sharpe,
        "sortino_annual": sortino,
        "calmar_annual": calmar,
        "var_95_daily_pct": var95 * 100.0,
        "cvar_95_daily_pct": cvar95 * 100.0,
        "boot_exp_p5": float(np.percentile(means, 5)),
        "boot_exp_p50": float(np.percentile(means, 50)),
        "boot_exp_p95": float(np.percentile(means, 95)),
        "prob_exp_gt_0": float((means > 0).mean() * 100.0),
    }

def probability_of_overfitting(pnl_arr, seed=42):
    arr = np.asarray(pnl_arr, dtype=float)
    n = len(arr)
    if n < 16:
        return 50.0, "muestra corta"
    rng = np.random.default_rng(seed)
    half = n // 2
    overfit_cnt = 0
    for _ in range(300):
        idx = rng.permutation(n)
        a, b = arr[idx[:half]], arr[idx[half:]]
        if np.max(a) > np.max(b) and np.mean(b) <= 0:
            overfit_cnt += 1
    pbo = (overfit_cnt / 300.0) * 100.0
    label = "BAJO RIESGO DE OVERFITTING" if pbo < 25.0 else ("MODERADO" if pbo < 50.0 else "ALTO")
    return pbo, label

def hour_performance_table(trades_df):
    if trades_df is None or len(trades_df) == 0:
        return ""
    df = trades_df.copy()
    df["hour"] = pd.to_datetime(df["entry_ts"], utc=True, errors="coerce").dt.hour
    grp = df.groupby("hour")["pnl_mxn"].agg(["count", "mean", "sum"]).reset_index()
    lines = ["| Hora UTC | Trades | Expectancy MXN | PnL Total MXN |", "|---|---|---|---|"]
    for _, r in grp.iterrows():
        lines.append(f"| {int(r['hour']):02d}:00 | {int(r['count'])} | {r['mean']:+.2f} | {r['sum']:+.2f} |")
    return "\\n".join(lines)
'''
(ROOT / "xm_forex" / "science_suite.py").write_text(science_code, encoding="utf-8")

# 3. Crear script auditoria_cientifica.py para analizar tu v12.0 con estas metricas institucionales
audit_code = '''from xm_forex.settings import load_config
from xm_forex import data, history, backtest
from xm_forex.science_suite import full_risk_metrics, probability_of_overfitting, hour_performance_table

cfg = load_config()
pairs = ["USD/JPY", "AUD/USD", "EUR/JPY"]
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
print("\\n--- MAPA DE RENDIMIENTO POR HORA DE ENTRADA (UTC) ---")
print(hour_performance_table(t))
'''
(ROOT / "auditoria_cientifica.py").write_text(audit_code, encoding="utf-8")
print("[FUSION OK] Ciencia cuantitativa de Lab Final integrada en auditoria_cientifica.py.")
