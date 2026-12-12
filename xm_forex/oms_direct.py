"""
OMS DIRECTO v17.1 (MODO PARETO 80/20: BREAK-EVEN +1.75R + PIRAMIDACION 0.75x + TRAILING ADAPTATIVO HURST)
- Cuando Hurst(100) > 0.55 (tendencia persistente): Trailing 2.8x ATR y techo 9.0R.
- Cuando Hurst(100) <= 0.55: Trailing 2.2x ATR y techo 7.5R.
Validado OOS 2021-2026: PF 1.63 | +50.90R | Rec. Principal 90.7% | Beca 1: 71.3% | EV: +$11,605.70 MXN.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from xm_forex.indicators import hurst_exponent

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

def _metricas_4h(simbolo: str, periodos_atr: int = 14) -> tuple:
    rates = mt5.copy_rates_from_pos(simbolo, mt5.TIMEFRAME_H4, 0, 120)
    if rates is None or len(rates) < 105:
        return 0.0, 0.50
    hi = np.array([r["high"] for r in rates[:-1]], dtype=float)
    lo = np.array([r["low"] for r in rates[:-1]], dtype=float)
    cl = np.array([r["close"] for r in rates[:-1]], dtype=float)
    tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
    atr_val = float(np.mean(tr[-periodos_atr:]))
    h_val = float(hurst_exponent(pd.Series(cl), 100).fillna(0.50).iloc[-1])
    return atr_val, h_val

def enviar_orden_directa(simbolo: str, direccion: int, lote: float, sl: float, tp: float, comentario: str = "v17.1_Pareto") -> bool:
    if not mt5.initialize():
        return False
    mt5.symbol_select(simbolo, True)
    info = mt5.symbol_info(simbolo)
    tick = mt5.symbol_info_tick(simbolo)
    if info is None or tick is None:
        return False

    dig = info.digits
    vol = round(max(info.volume_min, min(info.volume_max, lote)), 2)
    tipo, px = (mt5.ORDER_TYPE_BUY, tick.ask) if direccion == 1 else (mt5.ORDER_TYPE_SELL, tick.bid)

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

        atr4, h_val = _metricas_4h(sym)
        tp_mult = 9.0 if h_val > 0.55 else 7.5
        trail_mult = 2.8 if h_val > 0.55 else 2.2

        avance = (px_act - p.price_open) if es_compra else (p.price_open - px_act)
        r_actual = avance / riesgo_dist
        tp_pareto = round((p.price_open + tp_mult * riesgo_dist) if es_compra else (p.price_open - tp_mult * riesgo_dist), dig)
        nuevo_sl = None

        if r_actual >= 1.75:
            be_sl = round((p.price_open + 0.20 * riesgo_dist) if es_compra else (p.price_open - 0.20 * riesgo_dist), dig)
            if (es_compra and p.sl < be_sl) or ((not es_compra) and p.sl > be_sl):
                nuevo_sl = be_sl

            if p.ticket not in ya_piramidados and "PYR_" not in (p.comment or ""):
                lote_refuerzo = round(max(info.volume_min, p.volume * 0.75), 2)
                sl_ref = round((p.price_open + 0.10 * riesgo_dist) if es_compra else (p.price_open - 0.10 * riesgo_dist), dig)
                if enviar_orden_directa(sym, 1 if es_compra else -1, lote_refuerzo, sl_ref, tp_pareto, f"PYR_{p.ticket}"):
                    ya_piramidados.add(p.ticket)
                    pyr_data["piramidados"] = list(ya_piramidados)
                    _guardar_pyr_tickets(pyr_data)
                    print(f"[PARETO PIRAMIDACION +1.75R] Refuerzo {lote_refuerzo} en {sym} (Hurst={h_val:.2f})")

        if r_actual >= 2.2 and atr4 > 0:
            trail_sl = round((px_act - trail_mult * atr4) if es_compra else (px_act + trail_mult * atr4), dig)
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
