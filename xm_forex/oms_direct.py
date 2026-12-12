"""
OMS DIRECTO v16.5 (MODO PARETO 80/20: BREAK-EVEN +1.5R + PIRAMIDACION 0.75x + TRAILING 2.2x ATR)
Ejecuta y reconcilia ordenes directamente en MetaTrader 5 sin intermediarios JSON.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import MetaTrader5 as mt5

MAGIC_V16 = 16022026
PYR_STATE_FILE = Path(__file__).resolve().parent.parent / "logs" / "piramidacion_pareto.json"

def _cargar_pyr_tickets() -> dict:
    PYR_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    if PYR_STATE_FILE.exists():
        try:
            return json.loads(PYR_STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"piramidados": []}

def _guardar_pyr_tickets(data: dict):
    PYR_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    PYR_STATE_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")

def _filling_valido(simbolo: str) -> int:
    tick = mt5.symbol_info_tick(simbolo)
    inf = mt5.symbol_info(simbolo)
    if tick and inf:
        for fm in (1, 0, 2):
            chk = mt5.order_check({
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": simbolo,
                "volume": inf.volume_min,
                "type": mt5.ORDER_TYPE_BUY,
                "price": tick.ask,
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": fm,
            })
            if chk and chk.retcode == 0:
                return fm
    return 1

def _atr_actual_4h(simbolo: str, periodos: int = 14) -> float:
    rates = mt5.copy_rates_from_pos(simbolo, mt5.TIMEFRAME_H4, 0, periodos + 5)
    if rates is None or len(rates) < periodos + 2:
        return 0.0
    hi = np.array([r["high"] for r in rates[:-1]], dtype=float)
    lo = np.array([r["low"] for r in rates[:-1]], dtype=float)
    cl = np.array([r["close"] for r in rates[:-1]], dtype=float)
    tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
    return float(np.mean(tr[-periodos:]))

def enviar_orden_directa(simbolo: str, direccion: int, lote: float, sl: float, tp: float, comentario: str = "v16.5_Pareto") -> bool:
    if not mt5.initialize():
        return False
    mt5.symbol_select(simbolo, True)
    info = mt5.symbol_info(simbolo)
    tick = mt5.symbol_info_tick(simbolo)
    if info is None or tick is None:
        return False

    dig = info.digits
    vol = round(max(info.volume_min, min(info.volume_max, lote)), 2)
    if direccion == 1:
        tipo, px = mt5.ORDER_TYPE_BUY, tick.ask
    else:
        tipo, px = mt5.ORDER_TYPE_SELL, tick.bid

    res = mt5.order_send({
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": simbolo,
        "volume": vol,
        "type": tipo,
        "price": px,
        "sl": round(sl, dig),
        "tp": round(tp, dig),
        "deviation": 30,
        "magic": MAGIC_V16,
        "comment": comentario[:30],
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": _filling_valido(simbolo),
    })
    return bool(res and res.retcode == mt5.TRADE_RETCODE_DONE)

def manage_breakeven_direct():
    """
    Gestiona las 3 fases Pareto 80/20 sobre posiciones v16 (magic=16022026):
      1) En +1.5R: Sube SL a +0.20R (riesgo $0) y abre 2do bloque de refuerzo (0.75x) protegido.
      2) En +2.2R+: Activa Trailing Stop dinamico de 2.2x ATR(4H).
    """
    if not mt5.initialize():
        return
    posiciones = [p for p in (mt5.positions_get() or []) if p.magic == MAGIC_V16]
    if not posiciones:
        return

    pyr_data = _cargar_pyr_tickets()
    ya_piramidados = set(pyr_data.get("piramidados", []))

    for p in posiciones:
        sym = p.symbol
        info = mt5.symbol_info(sym)
        tick = mt5.symbol_info_tick(sym)
        if info is None or tick is None or p.sl == 0.0:
            continue

        dig = info.digits
        es_compra = (p.type == mt5.POSITION_TYPE_BUY)
        px_act = tick.bid if es_compra else tick.ask
        riesgo_dist = abs(p.price_open - p.sl)
        if riesgo_dist <= 0:
            continue

        avance = (px_act - p.price_open) if es_compra else (p.price_open - px_act)
        r_actual = avance / riesgo_dist

        # Extiende techo TP a 7.5R para dejar correr el 20% ganador
        tp_pareto = round((p.price_open + 7.5 * riesgo_dist) if es_compra else (p.price_open - 7.5 * riesgo_dist), dig)
        nuevo_sl = None

        # Fase 1: Break-Even +0.20R al tocar +1.5R
        if r_actual >= 1.5:
            be_sl = round((p.price_open + 0.20 * riesgo_dist) if es_compra else (p.price_open - 0.20 * riesgo_dist), dig)
            if (es_compra and p.sl < be_sl) or ((not es_compra) and p.sl > be_sl):
                nuevo_sl = be_sl

            # Piramidacion antifragil (0.75x lote) una sola vez por ticket principal
            if p.ticket not in ya_piramidados and "PYR_" not in (p.comment or ""):
                lote_refuerzo = round(max(info.volume_min, p.volume * 0.75), 2)
                sl_ref = round((p.price_open + 0.10 * riesgo_dist) if es_compra else (p.price_open - 0.10 * riesgo_dist), dig)
                ok_pyr = enviar_orden_directa(sym, 1 if es_compra else -1, lote_refuerzo, sl_ref, tp_pareto, f"PYR_{p.ticket}")
                if ok_pyr:
                    ya_piramidados.add(p.ticket)
                    pyr_data["piramidados"] = list(ya_piramidados)
                    _guardar_pyr_tickets(pyr_data)
                    print(f"[PARETO PIRAMIDACION +1.5R] Refuerzo {lote_refuerzo} en {sym} (Ticket base {p.ticket})")

        # Fase 2: Trailing Stop 2.2x ATR a partir de +2.2R
        if r_actual >= 2.2:
            atr4 = _atr_actual_4h(sym)
            if atr4 > 0:
                trail_sl = round((px_act - 2.2 * atr4) if es_compra else (px_act + 2.2 * atr4), dig)
                base_cmp = nuevo_sl if nuevo_sl is not None else p.sl
                if (es_compra and trail_sl > base_cmp) or ((not es_compra) and trail_sl < base_cmp):
                    nuevo_sl = trail_sl

        if nuevo_sl is not None or abs(p.tp - tp_pareto) > (2 * info.point):
            sl_final = nuevo_sl if nuevo_sl is not None else p.sl
            mt5.order_send({
                "action": mt5.TRADE_ACTION_SLTP,
                "symbol": sym,
                "position": p.ticket,
                "sl": sl_final,
                "tp": tp_pareto,
            })
