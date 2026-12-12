# Tarea 3 - Walk-forward / fuera de muestra.
# Sin re-optimizacion: los parametros son los del config.
# El backtest se corre UNA vez sobre toda la serie y aqui se REPARTEN trades por fecha.
import numpy as np
import pandas as pd

PNL_COLS = ("pnl_mxn", "net_pnl_mxn", "pnl_net_mxn", "pnl_mxn_net", "net_pnl", "pnl")
TS_COLS = ("exit_ts", "exit_time", "entry_ts", "entry_time", "datetime")


def detect_pnl_col(trades):
    for c in PNL_COLS:
        if c in trades.columns:
            return c
    cands = [c for c in trades.columns if "pnl" in c.lower()]
    return cands[0] if cands else None


def detect_ts_col(trades):
    for c in TS_COLS:
        if c in trades.columns:
            return c
    return None


def equity_curve(trades, start_balance, pnl_col=None):
    pnl_col = pnl_col or detect_pnl_col(trades)
    if pnl_col is None or trades is None or len(trades) == 0:
        return pd.Series(dtype=float)
    pnl = pd.to_numeric(trades[pnl_col], errors="coerce").fillna(0.0)
    return start_balance + pnl.cumsum()


def metrics_from_trades(trades, start_balance, pnl_col=None):
    pnl_col = pnl_col or detect_pnl_col(trades)
    empty = {
        "trades": 0,
        "win_rate_pct": 0.0,
        "profit_factor": 0.0,
        "expectancy_mxn": 0.0,
        "net_pnl_mxn": 0.0,
        "max_drawdown_pct": 0.0,
        "final_equity_mxn": float(start_balance),
        "worst_loss_mxn": 0.0,
        "best_win_mxn": 0.0
    }

    if pnl_col is None or trades is None or len(trades) == 0:
        return empty

    pnl = pd.to_numeric(trades[pnl_col], errors="coerce").fillna(0.0).to_numpy(dtype=float)
    if pnl.size == 0:
        return empty

    wins, losses = pnl[pnl > 0], pnl[pnl < 0]
    gp, gl = float(wins.sum()), float(-losses.sum())
    pf = (gp / gl) if gl > 0 else (float("inf") if gp > 0 else 0.0)

    eq = start_balance + np.cumsum(pnl)
    peak = np.maximum.accumulate(eq)
    dd = np.where(peak > 0, (eq - peak) / peak, 0.0)

    return {
        "trades": int(pnl.size),
        "win_rate_pct": float(wins.size / pnl.size * 100.0),
        "profit_factor": pf,
        "expectancy_mxn": float(pnl.mean()),
        "net_pnl_mxn": float(pnl.sum()),
        "max_drawdown_pct": float(-dd.min() * 100.0),
        "final_equity_mxn": float(eq[-1]),
        "worst_loss_mxn": float(pnl.min()),
        "best_win_mxn": float(pnl.max())
    }


def split_windows(trades, start_balance, test_frac=0.30, n_windows=4):
    out = {
        "test_frac": test_frac,
        "n_windows": n_windows,
        "cut": None,
        "in_sample": None,
        "holdout": None,
        "windows": [],
        "pnl_col": None,
        "ts_col": None
    }

    pnl_col, ts_col = detect_pnl_col(trades), detect_ts_col(trades)
    out["pnl_col"], out["ts_col"] = pnl_col, ts_col

    if trades is None or len(trades) == 0 or pnl_col is None:
        out["in_sample"] = out["holdout"] = metrics_from_trades(trades, start_balance, pnl_col)
        out["oos_trades"] = trades
        return out

    work = trades.copy()

    if ts_col is not None:
        t = pd.to_datetime(work[ts_col], errors="coerce", utc=True)
        keep = t.notna()
        work, t = work.loc[keep].copy(), t.loc[keep].sort_values()
        work = work.loc[t.index]
        cut = t.quantile(1.0 - test_frac)
        out["cut"] = str(cut)
        in_s, oos = work.loc[t.index[t < cut]], work.loc[t.index[t >= cut]]
        ts_oos = t.loc[oos.index]
    else:
        n = len(work)
        ci = int(n * (1.0 - test_frac))
        in_s, oos, ts_oos = work.iloc[:ci], work.iloc[ci:], None

    out["in_sample"] = metrics_from_trades(in_s, start_balance, pnl_col)
    out["holdout"] = metrics_from_trades(oos, start_balance, pnl_col)
    out["oos_trades"] = oos

    if ts_oos is not None and len(oos) >= n_windows:
        for i, idx in enumerate(np.array_split(np.arange(len(oos)), n_windows), start=1):
            w = oos.iloc[idx]
            m = metrics_from_trades(w, start_balance, pnl_col)
            m["window"] = i
            wt = ts_oos.iloc[idx]
            m["from"] = str(wt.min())
            m["to"] = str(wt.max())
            out["windows"].append(m)

    return out
