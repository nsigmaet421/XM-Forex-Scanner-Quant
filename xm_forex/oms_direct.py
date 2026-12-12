from xm_forex import material_constraints
"""
OMS Directo Idempotente v16.3 (Order Management System Python <-> XM Global MT5).
Elimina archivos JSON intermediarios y usa MetaTrader 5 como unica fuente de verdad:
  - Reconciliacion continua de posiciones activas por MAGIC_NUMBER (16022026)
  - Idempotencia estricta (anti-duplicados tras cortes de luz o reinicios)
  - Envio nativo mt5.order_send() con deteccion automatica de filling mode (IOC/FOK)
  - Gestion nativa de Break-Even (+1.5R) via TRADE_ACTION_SLTP
  - Bitacora estructurada en logs/oms_audit.jsonl
"""
import json
from datetime import datetime, timezone
from pathlib import Path
import MetaTrader5 as mt5

MAGIC_QUANT = 16022026
AUDIT_LOG = Path("logs/oms_audit.jsonl")

def _log_event(event_type: str, payload: dict):
    AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)
    rec = {
        "ts_utc": datetime.now(timezone.utc).isoformat(),
        "event": event_type,
        **payload,
    }
    with AUDIT_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

def _resolve_symbol(pair: str) -> str:
    clean = pair.replace("/", "")
    for cand in (clean + "#", clean, clean + "m", clean + ".a"):
        if mt5.symbol_select(cand, True):
            return cand
    return clean + "#"

def _filling_mode(symbol: str) -> int:
    info = mt5.symbol_info(symbol)
    if info is None:
        return mt5.ORDER_FILLING_IOC
    fm = int(getattr(info, "filling_mode", 0))
    if fm & 2:
        return mt5.ORDER_FILLING_IOC
    if fm & 1:
        return mt5.ORDER_FILLING_FOK
    return mt5.ORDER_FILLING_RETURN

def reconcile_positions() -> list:
    """Consulta directamente al broker XM las posiciones activas con nuestro MAGIC_QUANT."""
    if not mt5.initialize():
        return []
    positions = mt5.positions_get()
    if positions is None:
        return []
    active = []
    for p in positions:
        if int(p.magic) == MAGIC_QUANT:
            active.append({
                "ticket": int(p.ticket),
                "symbol": str(p.symbol),
                "direction": "BUY" if int(p.type) == mt5.POSITION_TYPE_BUY else "SELL",
                "volume": float(p.volume),
                "price_open": float(p.price_open),
                "sl": float(p.sl),
                "tp": float(p.tp),
                "profit_mxn": float(p.profit),
            })
    _log_event("RECONCILE", {"active_count": len(active), "positions": active})
    return active

def execute_signal_direct(pair: str, direction: str, lot: float, sl: float, tp: float, dry_run: bool = False) -> dict:
    """Envia orden directa a XM MT5 verificando idempotencia y estado real del broker."""
    if direction not in ("BUY", "SELL") or lot <= 0:
        return {"status": "SKIPPED", "reason": "Senal WAIT o lote <= 0"}

    if not mt5.initialize():
        return {"status": "ERROR", "reason": "MT5 no inicializado"}

    term = mt5.terminal_info()
    if term is None or not getattr(term, "trade_allowed", False):
        return {"status": "BLOCKED", "reason": "Boton Algo Trading desactivado en MT5"}

    symbol = _resolve_symbol(pair)
    active = reconcile_positions()
    for pos in active:
        if pos["symbol"] == symbol:
            _log_event("BLOCKED_DUPLICATE", {"symbol": symbol, "existing_ticket": pos["ticket"]})
            return {"status": "BLOCKED_DUPLICATE", "reason": f"Ya existe posicion abierta #{pos['ticket']} en {symbol}"}

    tick = mt5.symbol_info_tick(symbol)
    if tick is None:
        return {"status": "ERROR", "reason": f"Sin cotizacion en vivo para {symbol}"}

    order_type = mt5.ORDER_TYPE_BUY if direction == "BUY" else mt5.ORDER_TYPE_SELL
    price = float(tick.ask) if direction == "BUY" else float(tick.bid)

    req = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": round(float(lot), 2),
        "type": order_type,
        "price": price,
        "sl": float(sl),
        "tp": float(tp),
        "deviation": 20,
        "magic": MAGIC_QUANT,
        "comment": "QuantCore_v16_OMS",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": _filling_mode(symbol),
    }

    if dry_run:
        _log_event("DRY_RUN_READY", req)
        return {"status": "DRY_RUN_OK", "request": req}

    res = mt5.order_send(req)
    if res is None or res.retcode != mt5.TRADE_RETCODE_DONE:
        code = getattr(res, "retcode", -1)
        msg = getattr(res, "comment", "Sin respuesta")
        _log_event("ORDER_REJECTED", {"symbol": symbol, "retcode": code, "comment": msg})
        return {"status": "REJECTED", "retcode": code, "reason": msg}

    out = {
        "status": "FILLED",
        "ticket": int(res.order),
        "symbol": symbol,
        "direction": direction,
        "volume": float(res.volume),
        "fill_price": float(res.price),
        "sl": float(sl),
        "tp": float(tp),
    }
    _log_event("ORDER_FILLED", out)
    return out

def manage_breakeven_direct(rr_trigger: float = 1.5, lock_r: float = 0.15) -> list:
    """Mueve SL a Break-Even (+lock_r) directamente en XM MT5 cuando la posicion alcanza +rr_trigger."""
    if not mt5.initialize():
        return []
    actions = []
    for p in (mt5.positions_get() or []):
        if int(p.magic) != MAGIC_QUANT or float(p.tp) <= 0 or float(p.sl) <= 0:
            continue
        is_buy = int(p.type) == mt5.POSITION_TYPE_BUY
        entry = float(p.price_open)
        cur_sl = float(p.sl)
        tp = float(p.tp)
        # Estimar riesgo inicial desde distancia TP (RR = 2.50)
        init_risk = abs(tp - entry) / 2.50
        if init_risk <= 0:
            continue

        tick = mt5.symbol_info_tick(p.symbol)
        if tick is None:
            continue
        cur_px = float(tick.bid) if is_buy else float(tick.ask)
        gain = (cur_px - entry) if is_buy else (entry - cur_px)

        if gain >= rr_trigger * init_risk:
            info = mt5.symbol_info(p.symbol)
            digits = int(info.digits) if info else 3
            new_sl = round(entry + lock_r * init_risk, digits) if is_buy else round(entry - lock_r * init_risk, digits)
            need_move = (new_sl > cur_sl) if is_buy else (new_sl < cur_sl)
            if need_move:
                mod_req = {
                    "action": mt5.TRADE_ACTION_SLTP,
                    "symbol": p.symbol,
                    "position": int(p.ticket),
                    "sl": new_sl,
                    "tp": tp,
                }
                res = mt5.order_send(mod_req)
                if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                    ev = {"ticket": int(p.ticket), "symbol": p.symbol, "new_sl": new_sl}
                    _log_event("BE_MOVED", ev)
                    actions.append(ev)
    return actions
