# Tarea 4 - Monte Carlo por block bootstrap. Remuestreo historico, NO prediccion.
import numpy as np
import pandas as pd
from .walkforward import detect_pnl_col, detect_ts_col

MIN_TRADES = 30


def trades_per_day(trades):
    ts_col = detect_ts_col(trades)
    if ts_col is None or trades is None or len(trades) == 0:
        return None

    t = pd.to_datetime(trades[ts_col], errors="coerce", utc=True)
    if t.notna().sum() == 0:
        return None

    per_day = t.dt.date.value_counts().sort_index()
    per_day = per_day[per_day > 0]

    if len(per_day) == 0:
        return None

    return max(1, int(round(float(per_day.median()))))


def block_bootstrap(pnl, block, rng):
    n = pnl.size
    if n == 0:
        return pnl

    b = max(1, min(block, n))
    starts = rng.integers(0, n - b + 1, size=int(np.ceil(n / b)))
    return np.concatenate([pnl[s:s + b] for s in starts])[:n]


def simulate_path(pnl, start_balance, day_size, daily_limit_mxn, ruin_floor_mxn):
    eq = peak = start_balance
    max_dd = 0.0
    streak = 0
    worst_streak = 0
    daily_blocks = 0
    ruined = False

    n = pnl.size
    i = 0
    step = day_size if day_size and day_size > 0 else n

    while i < n:
        day = pnl[i:i + step]
        i += step
        day_pnl = 0.0
        blocked = False

        for x in day:
            if blocked:
                continue

            eq += x
            day_pnl += x

            if x < 0:
                streak += 1
                worst_streak = max(worst_streak, streak)
            else:
                streak = 0

            peak = max(peak, eq)
            if peak > 0:
                max_dd = max(max_dd, (peak - eq) / peak)

            if eq <= ruin_floor_mxn:
                ruined = True
                break

            if daily_limit_mxn and day_pnl <= -daily_limit_mxn:
                blocked = True
                daily_blocks += 1

        if ruined:
            break

    return {
        "final_equity": eq,
        "max_dd_pct": max_dd * 100.0,
        "worst_streak": worst_streak,
        "ruined": ruined,
        "daily_blocks": daily_blocks,
        "trades_used": min(i, n)
    }


def run_montecarlo(trades, start_balance=3000.0, max_daily_loss_pct=2.0, ruin_pct=50.0,
                   n_paths=2000, block=10, seed=42, pnl_col=None):
    pnl_col = pnl_col or detect_pnl_col(trades)

    if pnl_col is None or trades is None or len(trades) == 0:
        return {"ok": False, "reason": "sin operaciones que remuestrear"}

    pnl = pd.to_numeric(trades[pnl_col], errors="coerce").fillna(0.0).to_numpy(dtype=float)

    if pnl.size < MIN_TRADES:
        return {
            "ok": False,
            "trades": int(pnl.size),
            "min_trades": MIN_TRADES,
            "reason": (
                "muestra insuficiente (" + str(pnl.size) + " trades < "
                + str(MIN_TRADES) + "). Monte Carlo no significativo."
            )
        }

    day_size = trades_per_day(trades)
    daily_limit = start_balance * max_daily_loss_pct / 100.0
    ruin_floor = start_balance * ruin_pct / 100.0
    rng = np.random.default_rng(seed)

    finals, dds, streaks, ruins, blocks = [], [], [], [], []

    for _ in range(int(n_paths)):
        r = simulate_path(
            block_bootstrap(pnl, block, rng),
            start_balance,
            day_size,
            daily_limit,
            ruin_floor
        )
        finals.append(r["final_equity"])
        dds.append(r["max_dd_pct"])
        streaks.append(r["worst_streak"])
        ruins.append(1.0 if r["ruined"] else 0.0)
        blocks.append(r["daily_blocks"])

    finals, dds, streaks = np.asarray(finals), np.asarray(dds), np.asarray(streaks)

    return {
        "ok": True,
        "trades_in_sample": int(pnl.size),
        "n_paths": int(n_paths),
        "block_size": int(block),
        "seed": int(seed),
        "day_size": day_size,
        "daily_limit_mxn": daily_limit,
        "ruin_floor_mxn": ruin_floor,
        "ruin_pct_of_start": ruin_pct,
        "max_daily_loss_pct": max_daily_loss_pct,
        "start_balance": start_balance,
        "final_equity_p5": float(np.percentile(finals, 5)),
        "final_equity_p50": float(np.percentile(finals, 50)),
        "final_equity_p95": float(np.percentile(finals, 95)),
        "max_dd_pct_p50": float(np.percentile(dds, 50)),
        "max_dd_pct_p95": float(np.percentile(dds, 95)),
        "max_dd_pct_worst": float(dds.max()),
        "worst_streak_p50": float(np.percentile(streaks, 50)),
        "worst_streak_p95": float(np.percentile(streaks, 95)),
        "prob_ruin_pct": float(np.mean(ruins) * 100.0),
        "avg_daily_blocks_per_path": float(np.mean(blocks)),
        "note": "remuestreo de trades historicos; NO es una prediccion"
    }
