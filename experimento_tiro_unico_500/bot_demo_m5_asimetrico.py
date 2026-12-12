"""
BOT EXPERIMENTAL DEMO M5 - GEOMETRIA ASIMETRICA (TP 1 : SL 3) + KILL SWITCH AUTOMATICO
Aislado en experimento_tiro_unico_500/ (magic = 202105). No interfiere con v16.3 (magic = 16022026).
"""
import time
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import MetaTrader5 as mt5

# ==============================================================================
# CONFIGURACION DEL EXPERIMENTO EN VIVO (SOLO CUENTA DEMO)
# ==============================================================================
MODO = "TIRO_500"          # "TIRO_500" (meta +$500 MXN y apagado) | "RACHA_20K" (meta +$17,000 MXN)
CARTUCHO_BASE_MXN = 3000.0
META_GANANCIA_MXN = 500.0 if MODO == "TIRO_500" else 17000.0
MAX_PERDIDA_MXN = -1500.0  # Kill Switch Inferior: apaga el bot si pierde -$1,500 MXN
RIESGO_POR_TIRO = 0.25     # Arriesga 25% del cartucho en el SL (gana ~8% rapido en TP 1:3)
MAGIC_EXP = 202105
CANDIDATOS_SIMBOLO = ["USDJPYm#", "USDJPY#", "USDJPY"]

STATE_FILE = Path(__file__).resolve().parent / "estado_demo_m5.json"

def detectar_simbolo() -> str:
    for s in CANDIDATOS_SIMBOLO:
        info = mt5.symbol_info(s)
        if info is not None:
            mt5.symbol_select(s, True)
            return s
    raise RuntimeError(f"No se encontro USDJPY en MT5. Revisa Observacion de Mercado: {CANDIDATOS_SIMBOLO}")

def cargar_estado() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    st = {
        "inicio_utc": datetime.now(timezone.utc).isoformat(),
        "modo": MODO,
        "pnl_realizado_mxn": 0.0,
        "tiros_totales": 0,
        "ganados": 0,
        "perdidos": 0,
        "ultimo_ticket_cerrado": 0,
        "activo": True,
    }
    STATE_FILE.write_text(json.dumps(st, indent=2), encoding="utf-8")
    return st

def guardar_estado(st: dict):
    STATE_FILE.write_text(json.dumps(st, indent=2), encoding="utf-8")

def actualizar_pnl_deals(st: dict, simbolo: str):
    desde = datetime(2026, 1, 1, tzinfo=timezone.utc)
    deals = mt5.history_deals_get(desde, datetime.now(timezone.utc)) or []
    pnl_tot = 0.0
    wins, losses = 0, 0
    for d in deals:
        if d.magic == MAGIC_EXP and d.entry == mt5.DEAL_ENTRY_OUT:
            net = float(d.profit + d.swap + d.commission)
            pnl_tot += net
            if net > 0:
                wins += 1
            elif net < 0:
                losses += 1
    st["pnl_realizado_mxn"] = round(pnl_tot, 2)
    st["ganados"] = wins
    st["perdidos"] = losses
    st["tiros_totales"] = wins + losses
    guardar_estado(st)

def cerrar_posiciones_experimento(simbolo: str):
    pos = mt5.positions_get(symbol=simbolo) or []
    for p in pos:
        if p.magic != MAGIC_EXP:
            continue
        tick = mt5.symbol_info_tick(simbolo)
        tipo = mt5.ORDER_TYPE_SELL if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_BUY
        precio = tick.bid if p.type == mt5.POSITION_TYPE_BUY else tick.ask
        mt5.order_send({
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": simbolo,
            "volume": p.volume,
            "type": tipo,
            "position": p.ticket,
            "price": precio,
            "deviation": 25,
            "magic": MAGIC_EXP,
            "comment": "KillSwitch_M5_Exp",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        })

def horario_liquido_ok() -> bool:
    now = datetime.now(timezone.utc)
    # Bloquear fin de semana y cierre de viernes (>= 15:00 UTC)
    if now.weekday() >= 5 or (now.weekday() == 4 and now.hour >= 15):
        return False
    # Bloquear rollover bancario (21:00 - 23:59 UTC) donde sube el spread
    if now.hour >= 21:
        return False
    return True

def calcular_parametros_m5(simbolo: str, cartucho_actual: float):
    rates = mt5.copy_rates_from_pos(simbolo, mt5.TIMEFRAME_M5, 0, 40)
    if rates is None or len(rates) < 25:
        return None
    hi = np.array([r["high"] for r in rates[:-1]], dtype=float)
    lo = np.array([r["low"] for r in rates[:-1]], dtype=float)
    cl = np.array([r["close"] for r in rates[:-1]], dtype=float)
    op = np.array([r["open"] for r in rates[:-1]], dtype=float)

    # Rango reciente de 15 velas M5 (minimo 15 pips para cubrir spread)
    rango_pips = (np.max(hi[-15:]) - np.min(lo[-15:])) / 0.01
    if rango_pips < 15.0:
        return None

    # Geometria asimetrica probada en RAM: TP = 30% del rango (~6-9 pips), SL = 90% (~18-27 pips)
    tp_pips = max(6.5, round(rango_pips * 0.30, 1))
    sl_pips = max(19.5, round(rango_pips * 0.90, 1))

    # Direccion: impulso de ultima vela cerrada
    direccion = 1 if cl[-1] >= op[-1] else -1

    # Lote Micro ajustado al riesgo por tiro (~$1.00 MXN por pip en 1.0 Micro USDJPY)
    riesgo_mxn = max(50.0, cartucho_actual * RIESGO_POR_TIRO)
    lote = np.floor((riesgo_mxn / (sl_pips * 1.00)) * 100.0) / 100.0
    lote = max(0.01, min(lote, 5.00))
    return direccion, lote, tp_pips, sl_pips

def ejecutar_demo():
    if not mt5.initialize():
        print("[ERROR] No se pudo conectar a MT5:", mt5.last_error())
        return

    acc = mt5.account_info()
    # Seguro anti-accidente: verificar que sea cuenta DEMO (trade_mode == 0)
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO SEGURIDAD] Este bot experimental SOLO puede correr en cuenta DEMO.")
        mt5.shutdown()
        return

    simbolo = detectar_simbolo()
    st = cargar_estado()
    print("=" * 96)
    print(f" BOT EXPERIMENTAL DEMO M5 ACTIVO | MODO: {MODO} | SIMBOLO: {simbolo} | MAGIC: {MAGIC_EXP}")
    print(f" Meta Kill-Switch: +${META_GANANCIA_MXN:,.2f} MXN | Stop Kill-Switch: ${MAX_PERDIDA_MXN:,.2f} MXN")
    print("=" * 96)

    try:
        while True:
            actualizar_pnl_deals(st, simbolo)
            pos_abiertas = [p for p in (mt5.positions_get(symbol=simbolo) or []) if p.magic == MAGIC_EXP]
            flotante = sum(float(p.profit) for p in pos_abiertas)
            pnl_total_vivo = st["pnl_realizado_mxn"] + flotante
            cartucho_actual = CARTUCHO_BASE_MXN + pnl_total_vivo

            # 1. KILL SWITCH SUPERIOR (META ALCANZADA -> APAGADO DEFINITIVO)
            if pnl_total_vivo >= META_GANANCIA_MXN:
                cerrar_posiciones_experimento(simbolo)
                actualizar_pnl_deals(st, simbolo)
                st["activo"] = False
                guardar_estado(st)
                print(f"\n[KILL SWITCH META ALCANZADA] PnL Total: +${pnl_total_vivo:,.2f} MXN -> Bot apagado.")
                break

            # 2. KILL SWITCH INFERIOR (PISO DE PROTECCION -> APAGADO DEFINITIVO)
            if pnl_total_vivo <= MAX_PERDIDA_MXN:
                cerrar_posiciones_experimento(simbolo)
                actualizar_pnl_deals(st, simbolo)
                st["activo"] = False
                guardar_estado(st)
                print(f"\n[KILL SWITCH PISO DE RIESGO] PnL Total: ${pnl_total_vivo:,.2f} MXN -> Bot apagado.")
                break

            # 3. Si no hay posicion abierta y el horario es liquido, abrir siguiente tiro
            if not pos_abiertas and horario_liquido_ok():
                params = calcular_parametros_m5(simbolo, cartucho_actual)
                if params is not None:
                    direccion, lote, tp_pips, sl_pips = params
                    tick = mt5.symbol_info_tick(simbolo)
                    info = mt5.symbol_info(simbolo)
                    if tick and info:
                        dig = info.digits
                        if direccion == 1:
                            tipo, px = mt5.ORDER_TYPE_BUY, tick.ask
                            sl, tp = round(px - sl_pips * 0.01, dig), round(px + tp_pips * 0.01, dig)
                        else:
                            tipo, px = mt5.ORDER_TYPE_SELL, tick.bid
                            sl, tp = round(px + sl_pips * 0.01, dig), round(px - tp_pips * 0.01, dig)

                        res = mt5.order_send({
                            "action": mt5.TRADE_ACTION_DEAL,
                            "symbol": simbolo,
                            "volume": lote,
                            "type": tipo,
                            "price": px,
                            "sl": sl,
                            "tp": tp,
                            "deviation": 25,
                            "magic": MAGIC_EXP,
                            "comment": f"ExpM5_{MODO}",
                            "type_time": mt5.ORDER_TIME_GTC,
                            "type_filling": mt5.ORDER_FILLING_IOC,
                        })
                        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                            lado = "BUY" if direccion == 1 else "SELL"
                            print(f"[{datetime.now().strftime('%H:%M:%S')}] {lado} {lote:.2f} {simbolo} @ {px} | TP:{tp} (+{tp_pips}p) | SL:{sl} (-{sl_pips}p) | PnL Vivo: ${pnl_total_vivo:+,.2f}")

            time.sleep(5.0)
    except KeyboardInterrupt:
        print("\n[PAUSA MANUAL] Bot detenido por el usuario.")
    finally:
        mt5.shutdown()

if __name__ == "__main__":
    ejecutar_demo()
