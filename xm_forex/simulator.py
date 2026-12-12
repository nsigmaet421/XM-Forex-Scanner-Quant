# Simulador virtual en vivo. SL/TP con velas rapidas posteriores a la entrada.
# Conservador: si SL y TP caen en la misma vela, cuenta SL primero.
from datetime import datetime, timezone
import pandas as pd
from . import db
from .risk import to_pips, pip_value_mxn, pip_size
from .settings import CFG


def equity():
    return db.equity_summary(float(CFG["account"]["starting_balance_mxn"]))


def can_open(pair, margin_mxn):
    r = CFG["risk"]
    eq = equity()
    opens = db.open_trades()
    blocks = []

    if len(opens) >= int(r["max_open_positions"]):
        blocks.append("maximo de posiciones abiertas")

    if any(t["pair"] == pair for t in opens):
        blocks.append("ya hay posicion en este par")

    daily_limit = eq["balance"] * float(r["max_daily_loss_pct"]) / 100.0
    if eq["daily_pnl"] <= -daily_limit:
        blocks.append("limite de perdida diaria alcanzado")

    cur = {}
    for t in opens:
        for x in t["pair"].split("/"):
            cur[x] = cur.get(x, 0) + 1

    for x in pair.split("/"):
        if cur.get(x, 0) >= int(r["max_simultaneous_same_currency"]):
            blocks.append("exposicion maxima a " + x)
            break

    used = sum(t["margin_mxn"] or 0.0 for t in opens)
    if used + margin_mxn > 0.5 * eq["balance"]:
        blocks.append("margen total > 50% del equity")

    return blocks


def open_trade(sig, sid):
    return db.insert_trade(
        signal_id=sid,
        pair=sig["pair"],
        direction=sig["direction"],
        entry=sig["entry"],
        sl=sig["sl"],
        tp1=sig["tp1"],
        tp2=sig["tp2"],
        lot=sig["lot"],
        risk_mxn=sig["risk_mxn"],
        margin_mxn=sig["margin_mxn"],
        tf_fast=sig.get("fast_label"),
        tf_slow=sig.get("slow_label")
    )


def manage_open(frames, usdmxn):
    closed = []
    be_trigger_rr = float(CFG["risk"].get("breakeven_trigger_rr", 1.0))
    costs_pips = float(CFG["costs"].get("spread_pips_est", 0.8)) + float(CFG["costs"].get("slippage_pips_est", 0.3))

    for t in db.open_trades():
        df = frames.get(t["pair"])
        if df is None or df.empty:
            continue

        entry_ts = pd.Timestamp(t["entry_ts"])
        bars = df[df["datetime"] > entry_ts]
        exit_px = None
        reason = None
        pair = t["pair"]
        current_sl = float(t["sl"])
        initial_risk_dist = abs(float(t["entry"]) - float(t["sl"]))
        cost_dist = costs_pips * pip_size(pair)
        be_triggered = False

        for _, b in bars.iterrows():
            hi, lo = float(b["high"]), float(b["low"])
            if t["direction"] == "BUY":
                if lo <= current_sl:
                    exit_px, reason = current_sl, "SL"
                    break
                if hi >= t["tp1"]:
                    exit_px, reason = t["tp1"], "TP1"
                    break
                if be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if hi >= float(t["entry"]) + be_trigger_rr * initial_risk_dist:
                        current_sl = max(current_sl, float(t["entry"]) + cost_dist)
                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        _sl_mult = float(CFG["strategy"].get("sl_atr_multiplier", 2.2))
                        if _tm > 0 and initial_risk_dist > 0 and _sl_mult > 0:
                            current_sl = max(current_sl, float(b["high"]) - (_tm / _sl_mult) * initial_risk_dist)
                        be_triggered = True
                        if lo <= current_sl:
                            exit_px, reason = current_sl, "SL"
                            break
            else:
                if hi >= current_sl:
                    exit_px, reason = current_sl, "SL"
                    break
                if lo <= t["tp1"]:
                    exit_px, reason = t["tp1"], "TP1"
                    break
                if be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if lo <= float(t["entry"]) - be_trigger_rr * initial_risk_dist:
                        current_sl = min(current_sl, float(t["entry"]) - cost_dist)
                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        _sl_mult = float(CFG["strategy"].get("sl_atr_multiplier", 2.2))
                        if _tm > 0 and initial_risk_dist > 0 and _sl_mult > 0:
                            current_sl = min(current_sl, float(b["low"]) + (_tm / _sl_mult) * initial_risk_dist)
                        be_triggered = True
                        if hi >= current_sl:
                            exit_px, reason = current_sl, "SL"
                            break

        if exit_px is None:
            age_h = (
                datetime.now(timezone.utc) - entry_ts.to_pydatetime()
            ).total_seconds() / 3600.0
            if age_h >= float(CFG["risk"]["max_holding_hours"]):
                exit_px, reason = float(df["close"].iloc[-1]), "TIEMPO"

        if exit_px is None:
            continue

        pv, _ = pip_value_mxn(t["pair"], t["lot"], t["entry"], usdmxn)
        raw = to_pips(
            t["pair"],
            (exit_px - t["entry"]) if t["direction"] == "BUY" else (t["entry"] - exit_px)
        )
        costs = costs_pips
        net = raw - costs
        pnl = net * pv

        db.close_trade(t["id"], exit_px, net, pnl, reason)
        closed.append({"pair": t["pair"], "reason": reason, "pnl_mxn": pnl})

    return closed
