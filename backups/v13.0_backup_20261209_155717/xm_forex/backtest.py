# Backtester CAUSAL. Sin lookahead: senal en t, entrada en apertura de t+1.
# v6.0.0:
# - La vela lenta se alinea por su hora de CIERRE (Twelve Data da la apertura).
# - run_portfolio_backtest(): una sola cuenta compartida para todos los pares,
#   con las mismas reglas de cartera que main.py / simulator.py.
# - Comision por lote opcional.
import numpy as np
import pandas as pd
from . import indicators as ind
from .decide import decide
from .ml_filter import predict_batch
from .risk import pip_value_mxn, to_pips, size_position, stopout_pips, pip_size
from .settings import CFG
from .walkforward import metrics_from_trades

_TF_HOURS = {"15min": 0.25, "1h": 1.0, "4h": 4.0, "1day": 24.0}


def _tf_hours(interval):
    return float(_TF_HOURS.get(interval, 4.0))


def _trend_series(df, fast, slow, min_bars):
    ef = ind.ema(df["close"], fast)
    es = ind.ema(df["close"], slow)
    slope = es - es.shift(10)

    up = (ef > es) & (slope > 0)
    dn = (ef < es) & (slope < 0)

    tr = np.where(up, "ALCISTA", np.where(dn, "BAJISTA", "LATERAL"))
    s = pd.Series(tr, index=df.index, dtype=object)

    if min_bars > 0:
        s.iloc[:min_bars] = "INDEFINIDO"

    return s


def build_features(pair, df_fast, df_slow, cfg, fast_interval=None, slow_interval=None):
    s = cfg["strategy"]
    fast_interval = fast_interval or cfg["market"].get("tf_fast", "4h")
    slow_interval = slow_interval or cfg["market"].get("tf_slow", "1day")

    fast = int(s.get("ema_fast", 20))
    slow = int(s.get("ema_slow", 50))
    rsi_p = int(s.get("rsi_period", 14))
    atr_p = int(s.get("atr_period", 14))
    adx_p = int(s.get("adx_period", 14))
    n_sw = int(s.get("swing_lookback", 20))
    min_bars = slow + 12

    m = df_fast.copy()
    m["ema_fast"] = ind.ema(m["close"], fast)
    m["ema_slow"] = ind.ema(m["close"], slow)
    m["ema200"] = ind.ema(m["close"], int(s.get("ema_macro", 200)))
    m["rsi"] = ind.rsi(m["close"], rsi_p)
    m["atr"] = ind.atr(m, atr_p)
    _, m["kalman_vel"] = ind.kalman_filter(m["close"])
    m["ou_hl"] = ind.ou_halflife(m["close"])
    m["hurst"] = ind.hurst_exponent(m["close"])
    m["entropy"] = ind.perm_entropy(m["close"])
    m["atr_ratio"] = m["atr"] / m["atr"].rolling(50).mean().replace(0.0, 1e-12)
    m["adx"] = ind.adx(m, adx_p)
    m["trend_fast"] = _trend_series(m, fast, slow, min_bars)
    m["swing_low"] = m["low"].rolling(n_sw).min()
    m["swing_high"] = m["high"].rolling(n_sw).max()
    m["n_bars_fast"] = np.arange(1, len(m) + 1)

    d = df_slow.copy()
    d["trend_slow"] = _trend_series(d, fast, slow, min_bars)
    d["n_bars_slow"] = np.arange(1, len(d) + 1)
    d = d[["datetime", "trend_slow", "n_bars_slow"]].rename(columns={"datetime": "dt_slow"})

    # CRITICO: Twelve Data entrega el datetime de APERTURA de la vela.
    # Se desplaza al CIERRE real para que una vela rapida a las 12:00 del dia D
    # solo pueda leer la vela lenta del dia D-1, nunca la del dia D.
    d["dt_slow"] = d["dt_slow"] + pd.Timedelta(hours=_tf_hours(slow_interval))

    m = pd.merge_asof(
        m.sort_values("datetime"),
        d.sort_values("dt_slow"),
        left_on="datetime",
        right_on="dt_slow",
        direction="backward"
    )

    m["trend_slow"] = m["trend_slow"].fillna("INDEFINIDO")
    m["n_bars_slow"] = m["n_bars_slow"].fillna(0).astype(int)
    m = m.drop(columns=["dt_slow"], errors="ignore")
    m["fast_label"] = fast_interval
    m["slow_label"] = slow_interval

    return m.reset_index(drop=True)


def _profit_factor(gross_profit, gross_loss):
    if gross_loss > 0:
        return gross_profit / gross_loss
    if gross_profit > 0:
        return float("inf")
    return 0.0


def _metrics_from_pnls(pnl_mxn, start_balance, max_dd_pct):
    pnl = np.asarray(pnl_mxn, dtype=float)
    if pnl.size == 0:
        return {
            "trades": 0,
            "win_rate_pct": 0.0,
            "profit_factor": 0.0,
            "expectancy_mxn": 0.0,
            "net_pnl_mxn": 0.0,
            "max_drawdown_pct": 0.0,
            "final_equity_mxn": float(start_balance),
        }

    wins = pnl[pnl > 0]
    losses = pnl[pnl < 0]
    gp = float(wins.sum())
    gl = float(-losses.sum())
    return {
        "trades": int(pnl.size),
        "win_rate_pct": float(wins.size / pnl.size * 100.0),
        "profit_factor": _profit_factor(gp, gl),
        "expectancy_mxn": float(pnl.mean()),
        "net_pnl_mxn": float(pnl.sum()),
        "max_drawdown_pct": float(max_dd_pct),
        "final_equity_mxn": float(start_balance + pnl.sum()),
    }


def run_backtest(pair, df_fast, df_slow, usdmxn=19.85, cfg=None,
                 fast_interval=None, slow_interval=None):
    cfg = cfg or CFG

    co = cfg.get("costs", {}) or {}
    rk = cfg.get("risk", {}) or {}
    mk = cfg.get("market", {}) or {}

    fast_interval = fast_interval or mk.get("tf_fast", "4h")
    slow_interval = slow_interval or mk.get("tf_slow", "1day")

    start = float(cfg["account"]["starting_balance_mxn"])
    costs_pips = float(co.get("spread_pips_est", 0.8)) + float(co.get("slippage_pips_est", 0.3))
    commission = float(co.get("commission_per_lot", 0.0) or 0.0)
    max_hold = float(rk.get("max_holding_hours", 336))
    daily_pct = float(rk.get("max_daily_loss_pct", 2.0)) / 100.0

    tf_h = _tf_hours(fast_interval)
    max_bars = max(1, int(max_hold / tf_h))

    m = build_features(pair, df_fast, df_slow, cfg, fast_interval, slow_interval)

    trades = []
    equity_arr = [start]

    peak = start
    max_dd = 0.0

    current_date = None
    day_start_equity = start
    daily_pnl = 0.0
    blocked_daily = False

    i = 0
    while i < len(m) - 1:
        row = m.iloc[i]

        bar_date = row["datetime"].date()
        if bar_date != current_date:
            current_date = bar_date
            day_start_equity = equity_arr[-1]
            daily_pnl = 0.0
            blocked_daily = False

        if blocked_daily:
            i += 1
            continue

        atr = row["atr"]
        close = row["close"]

        if pd.isna(atr) or float(atr) <= 0:
            i += 1
            continue

        if pd.isna(close) or float(close) <= 0:
            i += 1
            continue

        if pd.isna(row["swing_low"]) or pd.isna(row["swing_high"]):
            i += 1
            continue

        feats = {
            "fast_label": row["fast_label"],
            "slow_label": row["slow_label"],
            "trend_fast": row["trend_fast"],
            "trend_slow": row["trend_slow"],
            "rsi": float(row["rsi"]) if not pd.isna(row["rsi"]) else 50.0,
            "atr": float(atr),
            "adx": float(row["adx"]) if "adx" in row and not pd.isna(row["adx"]) else 0.0,
            "open": float(row["open"]),
            "close": float(close),
            "ema20": float(row["ema_fast"]),
                "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
                "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
            "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "swing_low": float(row["swing_low"]),
            "swing_high": float(row["swing_high"]),
            "n_bars_fast": int(row["n_bars_fast"]),
            "n_bars_slow": int(row["n_bars_slow"]),
                "kalman_vel": float(row["kalman_vel"]) if not pd.isna(row["kalman_vel"]) else 0.0,
                "ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,
                "hurst": float(row["hurst"]) if not pd.isna(row["hurst"]) else 0.50,
                "entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,
        }

        sig = decide(pair, feats, cfg)

        if sig["direction"] not in ("BUY", "SELL") or sig["blocks"]:
            i += 1
            continue

        pos = size_position(pair, sig["entry"], sig["sl"], equity_arr[-1], usdmxn)

        if not pos["ok"]:
            i += 1
            continue

        # Entrada en la apertura de la vela siguiente: sin lookahead.
        next_row = m.iloc[i + 1]
        entry_px = float(next_row["open"])
        entry_ts = next_row["datetime"]

        if pd.isna(entry_px) or entry_px <= 0:
            i += 1
            continue

        exit_px = None
        exit_reason = None
        exit_ts = None

        j = i + 1
        bars_checked = 0
        be_trigger_rr = float(rk.get("breakeven_trigger_rr", 1.0))
        initial_risk_dist = abs(entry_px - sig["sl"])
        cost_dist = costs_pips * pip_size(pair)
        current_sl = sig["sl"]
        be_triggered = False

        while j < len(m) and bars_checked < max_bars:
            b = m.iloc[j]
            hi = float(b["high"])
            lo = float(b["low"])

            if sig["direction"] == "BUY":
                # SL primero: conservador.
                if lo <= current_sl:
                    exit_px, exit_reason = current_sl, "SL"
                elif hi >= sig["tp1"]:
                    exit_px, exit_reason = sig["tp1"], "TP1"
                elif be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if hi >= entry_px + be_trigger_rr * initial_risk_dist:
                        current_sl = entry_px + cost_dist
                        be_triggered = True
                        if lo <= current_sl:
                            exit_px, exit_reason = current_sl, "SL"
            else:
                if hi >= current_sl:
                    exit_px, exit_reason = current_sl, "SL"
                elif lo <= sig["tp1"]:
                    exit_px, exit_reason = sig["tp1"], "TP1"
                elif be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if lo <= entry_px - be_trigger_rr * initial_risk_dist:
                        current_sl = entry_px - cost_dist
                        be_triggered = True
                        if hi >= current_sl:
                            exit_px, exit_reason = current_sl, "SL"

            if exit_px is not None:
                exit_ts = b["datetime"]
                break

            j += 1
            bars_checked += 1

        if exit_px is None:
            last_j = min(j, len(m) - 1)
            exit_px = float(m.iloc[last_j]["close"])
            exit_reason = "TIEMPO"
            exit_ts = m.iloc[last_j]["datetime"]

        pv, _ = pip_value_mxn(pair, pos["lot"], entry_px, usdmxn)

        if sig["direction"] == "BUY":
            raw_pips = to_pips(pair, exit_px - entry_px)
        else:
            raw_pips = to_pips(pair, entry_px - exit_px)

        net_pips = raw_pips - costs_pips
        pnl_mxn = net_pips * pv
        if commission > 0:
            pnl_mxn -= commission * float(pos["lot"])

        daily_pnl += pnl_mxn
        eq_new = equity_arr[-1] + pnl_mxn
        equity_arr.append(eq_new)

        peak = max(peak, eq_new)
        if peak > 0:
            max_dd = max(max_dd, (peak - eq_new) / peak)

        if daily_pct > 0 and daily_pnl <= -day_start_equity * daily_pct:
            blocked_daily = True

        trades.append({
            "pair": pair,
            "direction": sig["direction"],
            "entry": entry_px,
            "entry_ts": str(entry_ts),
            "sl": sig["sl"],
            "tp1": sig["tp1"],
            "tp2": sig["tp2"],
            "exit": exit_px,
            "exit_ts": str(exit_ts),
            "lot": pos["lot"],
            "risk_mxn": pos["risk_mxn"],
            "margin_mxn": pos["margin_mxn"],
            "pnl_pips": net_pips,
            "pnl_mxn": pnl_mxn,
            "status": "CLOSED",
            "exit_reason": exit_reason,
            "score": sig["score"],
            "reasons": " | ".join(sig["reasons"]),
            "tf_fast": fast_interval,
            "tf_slow": slow_interval,
        })

        i = j + 1

    tdf = pd.DataFrame(trades)
    eqd = pd.Series(equity_arr)

    if len(tdf) > 0:
        wins_sum = float(tdf[tdf["pnl_mxn"] > 0]["pnl_mxn"].sum())
        losses_sum = float(-tdf[tdf["pnl_mxn"] < 0]["pnl_mxn"].sum())
        pf = _profit_factor(wins_sum, losses_sum)
        win_rate = float((tdf["pnl_mxn"] > 0).mean() * 100.0)
        expectancy = float(tdf["pnl_mxn"].mean())
        net_pnl = float(tdf["pnl_mxn"].sum())
    else:
        pf = 0.0
        win_rate = 0.0
        expectancy = 0.0
        net_pnl = 0.0

    metrics = {
        "trades": len(tdf),
        "win_rate_pct": win_rate,
        "profit_factor": pf,
        "expectancy_mxn": expectancy,
        "net_pnl_mxn": net_pnl,
        "max_drawdown_pct": max_dd * 100.0,
        "final_equity_mxn": equity_arr[-1],
    }

    return tdf, eqd, metrics


def _portfolio_blocks(pair, margin_mxn, equity, open_pos, cfg, daily_pnl, day_start_equity):
    # Mismas reglas que xm_forex/simulator.py:can_open() + main.py.
    rk = cfg.get("risk", {}) or {}
    blocks = []

    max_open = int(rk.get("max_open_positions", 3))
    max_same = int(rk.get("max_simultaneous_same_currency", 1))

    if len(open_pos) >= max_open:
        blocks.append("maximo de posiciones abiertas")

    if pair in open_pos:
        blocks.append("ya hay posicion en este par")

    counts = {}
    for p in open_pos.values():
        for cur in p["pair"].split("/"):
            counts[cur] = counts.get(cur, 0) + 1

    for cur in pair.split("/"):
        if counts.get(cur, 0) >= max_same:
            blocks.append("exposicion maxima a " + cur)
            break

    used = sum(float(p.get("margin_mxn") or 0.0) for p in open_pos.values())
    if equity <= 0:
        blocks.append("equity agotado")
    elif used + float(margin_mxn) > 0.5 * float(equity):
        blocks.append("margen total > 50% del equity")

    daily_pct = float(rk.get("max_daily_loss_pct", 2.0)) / 100.0
    if daily_pct > 0 and daily_pnl <= -float(day_start_equity) * daily_pct:
        blocks.append("limite de perdida diaria alcanzado")

    return blocks


def run_portfolio_backtest(pairs, frames_dict, usdmxn, cfg=None,
                           fast_interval=None, slow_interval=None):
    # Backtest de UNA sola cuenta compartida, sincronizado por timestamp.
    # frames_dict: {pair: (df_fast, df_slow)}. Devuelve dict con trades,
    # equity, metrics, per_pair y stats.
    cfg = cfg or CFG
    co = cfg.get("costs", {}) or {}
    rk = cfg.get("risk", {}) or {}
    mk = cfg.get("market", {}) or {}

    fast_interval = fast_interval or mk.get("tf_fast", "4h")
    slow_interval = slow_interval or mk.get("tf_slow", "1day")

    start = float(cfg["account"]["starting_balance_mxn"])
    costs_pips = float(co.get("spread_pips_est", 0.8)) + float(co.get("slippage_pips_est", 0.3))
    commission = float(co.get("commission_per_lot", 0.0) or 0.0)
    max_hold = float(rk.get("max_holding_hours", 336))
    daily_pct = float(rk.get("max_daily_loss_pct", 2.0)) / 100.0
    tf_h = _tf_hours(fast_interval)

    feats = {}
    for pair in pairs:
        pair_frames = frames_dict.get(pair)
        if not pair_frames:
            continue
        df_fast, df_slow = pair_frames
        if df_fast is None or df_slow is None:
            continue
        if len(df_fast) == 0 or len(df_slow) == 0:
            continue
        m = build_features(pair, df_fast, df_slow, cfg, fast_interval, slow_interval)
        m = m.reset_index(drop=True)
        m["next_dt"] = m["datetime"].shift(-1)
        m["ml_prob_buy"] = predict_batch(m, "BUY")
        m["ml_prob_sell"] = predict_batch(m, "SELL")
        feats[pair] = m

    stats = {
        "signals": 0,
        "entries": 0,
        "blocked_daily": 0,
        "blocked_maxpos": 0,
        "blocked_currency": 0,
        "blocked_margin": 0,
        "blocked_same_pair": 0,
        "blocked_stopout": 0,
        "blocked_size": 0,
        "exits_sl": 0,
        "exits_tp": 0,
        "exits_time": 0,
    }

    if not feats:
        empty = pd.DataFrame()
        return {
            "trades": empty,
            "equity": pd.Series([start]),
            "metrics": _metrics_from_pnls([], start, 0.0),
            "per_pair": [],
            "stats": stats,
        }

    timestamps = sorted({ts for m in feats.values() for ts in m["datetime"].tolist()})
    pos_by_ts = {
        pair: {ts: i for i, ts in enumerate(m["datetime"].tolist())}
        for pair, m in feats.items()
    }

    equity = start
    equity_events = [start]
    peak = start
    max_dd = 0.0

    trades = []
    open_pos = {}
    pending = {}

    current_date = None
    day_start_equity = start
    daily_pnl = 0.0
    blocked_daily = False

    def close_position(pos, exit_px, reason, exit_ts):
        nonlocal equity, peak, max_dd, daily_pnl, blocked_daily

        pair = pos["pair"]
        if pos["direction"] == "BUY":
            raw_pips = to_pips(pair, exit_px - pos["entry"])
        else:
            raw_pips = to_pips(pair, pos["entry"] - exit_px)

        net_pips = raw_pips - costs_pips
        pv, _ = pip_value_mxn(pair, pos["lot"], pos["entry"], usdmxn)
        pnl_mxn = net_pips * pv
        if commission > 0:
            pnl_mxn -= commission * float(pos["lot"])

        equity += pnl_mxn
        equity_events.append(equity)
        daily_pnl += pnl_mxn

        peak = max(peak, equity)
        if peak > 0:
            max_dd = max(max_dd, (peak - equity) / peak)

        if daily_pct > 0 and daily_pnl <= -day_start_equity * daily_pct:
            blocked_daily = True

        if reason == "SL":
            stats["exits_sl"] += 1
        elif reason == "TP1":
            stats["exits_tp"] += 1
        else:
            stats["exits_time"] += 1

        trades.append({
            "pair": pair,
            "direction": pos["direction"],
            "entry": pos["entry"],
            "entry_ts": str(pos["entry_ts"]),
            "sl": pos["sl"],
            "tp1": pos["tp1"],
            "tp2": pos["tp2"],
            "exit": exit_px,
            "exit_ts": str(exit_ts),
            "lot": pos["lot"],
            "risk_mxn": pos["risk_mxn"],
            "margin_mxn": pos["margin_mxn"],
            "pnl_pips": net_pips,
            "pnl_mxn": pnl_mxn,
            "status": "CLOSED",
            "exit_reason": reason,
            "score": pos["score"],
            "reasons": " | ".join(pos["reasons"]),
            "tf_fast": fast_interval,
            "tf_slow": slow_interval,
        })

    be_trigger_rr = float(rk.get("breakeven_trigger_rr", 1.0))

    def bar_exit(pos, bar, allow_time=False):
        # SL primero: si SL y TP caen en la misma vela, se asume SL.
        hi = float(bar["high"])
        lo = float(bar["low"])
        pair = pos["pair"]

        if pos["direction"] == "BUY":
            if lo <= pos["sl"]:
                return pos["sl"], "SL"
            if hi >= pos["tp1"]:
                return pos["tp1"], "TP1"
            if be_trigger_rr > 0 and not pos.get("be_triggered", False) and pos.get("initial_risk_dist", 0.0) > 0:
                trig_dist = be_trigger_rr * pos["initial_risk_dist"]
                if hi >= pos["entry"] + trig_dist:
                    cost_dist = costs_pips * pip_size(pair)
                    pos["sl"] = pos["entry"] + cost_dist
                    pos["be_triggered"] = True
                    if lo <= pos["sl"]:
                        return pos["sl"], "SL"
        else:
            if hi >= pos["sl"]:
                return pos["sl"], "SL"
            if lo <= pos["tp1"]:
                return pos["tp1"], "TP1"
            if be_trigger_rr > 0 and not pos.get("be_triggered", False) and pos.get("initial_risk_dist", 0.0) > 0:
                trig_dist = be_trigger_rr * pos["initial_risk_dist"]
                if lo <= pos["entry"] - trig_dist:
                    cost_dist = costs_pips * pip_size(pair)
                    pos["sl"] = pos["entry"] - cost_dist
                    pos["be_triggered"] = True
                    if hi >= pos["sl"]:
                        return pos["sl"], "SL"

        if allow_time:
            pos["held_h"] += tf_h
            if pos["held_h"] >= max_hold:
                return float(bar["close"]), "TIEMPO"
        return None, None

    for ts in timestamps:
        bar_date = pd.Timestamp(ts).date()
        if bar_date != current_date:
            current_date = bar_date
            day_start_equity = equity
            daily_pnl = 0.0
            blocked_daily = False

        # 1) Cierres de posiciones abiertas (SL primero, conservador).
        for pair in list(open_pos.keys()):
            pos = open_pos[pair]
            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue

            bar = feats[pair].iloc[i]
            exit_px, reason = bar_exit(pos, bar, allow_time=True)

            if exit_px is not None:
                close_position(pos, exit_px, reason, ts)
                del open_pos[pair]

        # 2) Entradas pendientes: se ejecutan en la apertura de esta vela.
        newly_opened = []
        for pair in pairs:
            item = pending.get(pair)
            if item is None:
                continue
            if item["ts"] != ts:
                continue

            pending.pop(pair, None)
            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue

            if blocked_daily:
                stats["blocked_daily"] += 1
                continue

            sig = item["sig"]
            bar = feats[pair].iloc[i]
            entry_px = float(bar["open"])
            if pd.isna(entry_px) or entry_px <= 0:
                continue

            pos = size_position(pair, entry_px, sig["sl"], equity, usdmxn)
            if not pos["ok"]:
                stats["blocked_size"] += 1
                continue

            so = stopout_pips(
                pair, pos["lot"], entry_px, equity, pos["margin_mxn"], usdmxn
            )
            if so <= 0 or pos["sl_pips"] > 0.25 * so:
                stats["blocked_stopout"] += 1
                continue

            blocks = _portfolio_blocks(
                pair, pos["margin_mxn"], equity, open_pos,
                cfg, daily_pnl, day_start_equity
            )
            if blocks:
                text = " ".join(blocks)
                if "perdida diaria" in text:
                    stats["blocked_daily"] += 1
                if "posiciones abiertas" in text:
                    stats["blocked_maxpos"] += 1
                if "este par" in text:
                    stats["blocked_same_pair"] += 1
                if "exposicion" in text:
                    stats["blocked_currency"] += 1
                if "margen" in text:
                    stats["blocked_margin"] += 1
                continue

            open_pos[pair] = {
                "pair": pair,
                "direction": sig["direction"],
                "entry": entry_px,
                "entry_ts": ts,
                "sl": sig["sl"],
                "initial_sl": sig["sl"],
                "initial_risk_dist": abs(entry_px - sig["sl"]),
                "tp1": sig["tp1"],
                "tp2": sig["tp2"],
                "lot": pos["lot"],
                "risk_mxn": pos["risk_mxn"],
                "margin_mxn": pos["margin_mxn"],
                "score": sig["score"],
                "reasons": sig["reasons"],
                "held_h": 0.0,
                "be_triggered": False,
            }
            newly_opened.append(pair)
            stats["entries"] += 1

        # 2b) La vela de entrada tambien puede tocar SL/TP (sin contar tiempo).
        for pair in newly_opened:
            pos = open_pos.get(pair)
            if pos is None:
                continue
            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue
            bar = feats[pair].iloc[i]
            exit_px, reason = bar_exit(pos, bar, allow_time=False)
            if exit_px is not None:
                close_position(pos, exit_px, reason, ts)
                del open_pos[pair]

        # 3) Nuevas senales al cierre de la vela; entrada en la siguiente apertura.
        if blocked_daily:
            stats["blocked_daily"] += 1
            continue

        for pair in pairs:
            m = feats.get(pair)
            if m is None:
                continue

            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue

            if pair in open_pos or pair in pending:
                continue

            row = m.iloc[i]
            atr = row["atr"]
            close = row["close"]

            if pd.isna(atr) or float(atr) <= 0:
                continue
            if pd.isna(close) or float(close) <= 0:
                continue
            if pd.isna(row["swing_low"]) or pd.isna(row["swing_high"]):
                continue

            feats_row = {
                "fast_label": row["fast_label"],
                "slow_label": row["slow_label"],
                "trend_fast": row["trend_fast"],
                "trend_slow": row["trend_slow"],
                "rsi": float(row["rsi"]) if not pd.isna(row["rsi"]) else 50.0,
                "atr": float(atr),
                "adx": float(row["adx"]) if "adx" in row and not pd.isna(row["adx"]) else 0.0,
                "open": float(row["open"]),
            "close": float(close),
                "ema20": float(row["ema_fast"]),
                "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
                "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
            "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
                "swing_low": float(row["swing_low"]),
                "swing_high": float(row["swing_high"]),
                "n_bars_fast": int(row["n_bars_fast"]),
                "n_bars_slow": int(row["n_bars_slow"]),
                "kalman_vel": float(row["kalman_vel"]) if not pd.isna(row["kalman_vel"]) else 0.0,
                "ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,
                "hurst": float(row["hurst"]) if not pd.isna(row["hurst"]) else 0.50,
                "entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,
            }

            sig = decide(pair, feats_row, cfg)
            stats["signals"] += 1

            if sig["direction"] not in ("BUY", "SELL") or sig["blocks"]:
                continue

            if cfg.get("strategy", {}).get("use_ml_filter", False):
                prob = float(row["ml_prob_buy"] if sig["direction"] == "BUY" else row["ml_prob_sell"])
                if prob < float(cfg["strategy"].get("ml_min_prob", 0.44)):
                    continue

            next_dt = row["next_dt"]
            if pd.isna(next_dt):
                continue

            pending[pair] = {"sig": sig, "ts": next_dt}

    # Cierre forzado al final de la muestra: ninguna posicion queda abierta.
    for pair in list(open_pos.keys()):
        pos = open_pos[pair]
        m = feats.get(pair)
        if m is None or len(m) == 0:
            continue
        last = m.iloc[-1]
        close_position(pos, float(last["close"]), "FIN", last["datetime"])
        del open_pos[pair]

    tdf = pd.DataFrame(trades)
    if len(tdf) > 0:
        pnl = pd.to_numeric(tdf["pnl_mxn"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
    else:
        pnl = np.array([], dtype=float)

    metrics = _metrics_from_pnls(pnl, start, max_dd * 100.0)
    if len(tdf) > 0:
        metrics["win_rate_pct"] = float((pnl > 0).mean() * 100.0)
        metrics["net_pnl_mxn"] = float(pnl.sum())
        metrics["final_equity_mxn"] = float(equity)

    per_pair = []
    for pair in pairs:
        sub = tdf[tdf["pair"] == pair] if len(tdf) else tdf
        per_pair.append({
            "pair": pair,
            "metrics": metrics_from_trades(sub, start),
            "portfolio_trades": int(len(sub)),
        })

    return {
        "trades": tdf,
        "equity": pd.Series(equity_events),
        "metrics": metrics,
        "per_pair": per_pair,
        "stats": stats,
    }
