# Modulo v13.0 Fusion: Ciencia Cuantitativa de XM Forex Lab Final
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
    return "\n".join(lines)
