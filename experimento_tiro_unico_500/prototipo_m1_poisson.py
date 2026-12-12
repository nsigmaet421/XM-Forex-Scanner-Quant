import time
import sys
from datetime import datetime
import numpy as np
from scipy.stats import poisson
import MetaTrader5 as mt5

# ==============================================================================
# PROTOTIPO M1 (ALTA VELOCIDAD): POISSON + RACHAS + INTERES COMPUESTO + KILL SWITCH
# ==============================================================================
CANDIDATOS_SIMBOLO = ["USDJPY#", "USDJPYm#", "USDJPY"]
TIMEFRAME = mt5.TIMEFRAME_M1    # Velas de 1 minuto
CARTUCHO_INICIAL = 1000.0       # Cartucho virtual de $1,000 MXN
META_KILL_SWITCH = 20000.0      # Apagado automatico al llegar a $20,000 MXN
PISO_KILL_SWITCH = 200.0        # Apagado automatico al caer a $200 MXN
APUESTA_BASE_PCT = 0.30         # Arriesga 30% del cartucho en el primer tiro
TP_PIPS = 6.0                   # Objetivo rapido en M1 (+6 pips)
SL_PIPS = 6.0                   # Corte rapido en M1 (-6 pips)
REVISAR_SEG = 1.0               # Revision cada segundo
MAGIC_M1 = 202101

def detectar_simbolo():
    for s in CANDIDATOS_SIMBOLO:
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    raise RuntimeError(f"No se encontro USDJPY en MT5: {CANDIDATOS_SIMBOLO}")

def evaluar_senal_m1(rates):
    op = np.array([r["open"] for r in rates], dtype=float)
    cl = np.array([r["close"] for r in rates], dtype=float)

    ema8 = np.zeros_like(cl)
    ema8[0] = cl[0]
    k = 2.0 / 9.0
    for i in range(1, len(cl)):
        ema8[i] = cl[i] * k + ema8[i - 1] * (1.0 - k)

    cuerpos = np.abs(cl - op)
    cuerpo_medio = np.mean(cuerpos[-30:-1])
    impulso = (cuerpos > cuerpo_medio * 0.85).astype(int)

    lam = max(np.mean(impulso[-45:-5]) * 5.0, 0.4)
    k_obs = int(np.sum(impulso[-6:-1]))
    prob_poisson = poisson.cdf(k_obs, mu=lam)

    if prob_poisson < 0.75:
        return 0

    if (cl[-2] > op[-2] and cl[-3] > op[-3] and cl[-4] > op[-4]) and (cl[-2] > ema8[-2]):
        return 1
    if (cl[-2] < op[-2] and cl[-3] < op[-3] and cl[-4] < op[-4]) and (cl[-2] < ema8[-2]):
        return -1
    return 0

def enviar_orden_m1(simbolo, direccion, lote, tp_pips, sl_pips):
    info = mt5.symbol_info(simbolo)
    tick = mt5.symbol_info_tick(simbolo)
    if info is None or tick is None:
        return False

    pip_size = 0.01 if "JPY" in simbolo else 0.0001
    digitos = info.digits
    min_stop = info.trade_stops_level * info.point

    tp_dist = max(tp_pips * pip_size, min_stop * 1.5)
    sl_dist = max(sl_pips * pip_size, min_stop * 1.5)

    if direccion == 1:
        tipo = mt5.ORDER_TYPE_BUY
        precio = tick.ask
        sl = round(precio - sl_dist, digitos)
        tp = round(precio + tp_dist, digitos)
    else:
        tipo = mt5.ORDER_TYPE_SELL
        precio = tick.bid
        sl = round(precio + sl_dist, digitos)
        tp = round(precio - tp_dist, digitos)

    res = mt5.order_send({
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": simbolo,
        "volume": lote,
        "type": tipo,
        "price": precio,
        "sl": sl,
        "tp": tp,
        "deviation": 20,
        "magic": MAGIC_M1,
        "comment": "Rafaga_M1_Poisson_Demo",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    })
    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
        lado = "COMPRA" if direccion == 1 else "VENTA"
        print(f"\n[DISPARO M1] {lado} | Lote: {lote:.2f} | Entrada: {precio} | TP: {tp} | SL: {sl}")
        return True
    return False

def cerrar_todo_m1(simbolo):
    for p in (mt5.positions_get(symbol=simbolo) or []):
        if p.magic != MAGIC_M1:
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
            "deviation": 20,
            "magic": MAGIC_M1,
            "comment": "KillSwitch_M1",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        })

def main():
    if not mt5.initialize():
        print("Error conectando a MT5:", mt5.last_error())
        sys.exit(1)

    cuenta = mt5.account_info()
    if cuenta is None or cuenta.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[SEGURIDAD] Bloqueado: este prototipo M1 solo corre en cuenta DEMO.")
        mt5.shutdown()
        sys.exit(1)

    simbolo = detectar_simbolo()
    saldo_inicio = cuenta.balance
    ultima_vela_m1 = None
    racha_ganadora = 0
    balance_previo = saldo_inicio

    print("=" * 88)
    print(f" PROTOTIPO DE ALTA VELOCIDAD M1 (POISSON + INTERES COMPUESTO + KILL SWITCH)")
    print(f" Cuenta Demo: {cuenta.login} | Simbolo: {simbolo} | Cartucho: ${CARTUCHO_INICIAL:,.2f} -> Meta: ${META_KILL_SWITCH:,.2f}")
    print("=" * 88)

    try:
        while True:
            cuenta = mt5.account_info()
            posiciones = [p for p in (mt5.positions_get(symbol=simbolo) or []) if p.magic == MAGIC_M1]
            flotante = sum(p.profit + p.swap for p in posiciones)

            if len(posiciones) == 0 and round(cuenta.balance, 2) != round(balance_previo, 2):
                if cuenta.balance > balance_previo:
                    racha_ganadora += 1
                    print(f"\n[ACIERTO #{racha_ganadora}] Saldo subio. Escalando siguiente tiro...")
                else:
                    racha_ganadora = 0
                    print(f"\n[CORTE SL] Racha reiniciada al lote base.")
                balance_previo = cuenta.balance

            cartucho = CARTUCHO_INICIAL + ((cuenta.balance + flotante) - saldo_inicio)
            ahora = datetime.now().strftime("%H:%M:%S")
            print(f"\r[{ahora}] Cartucho Virtual: ${cartucho:,.2f} | Racha: {racha_ganadora} | Abiertas: {len(posiciones)}   ", end="", flush=True)

            if cartucho >= META_KILL_SWITCH:
                print(f"\n\n[KILL SWITCH META] Cartucho multiplicado a ${cartucho:,.2f}. Bot apagado.")
                cerrar_todo_m1(simbolo)
                break
            if cartucho <= PISO_KILL_SWITCH:
                print(f"\n\n[KILL SWITCH PISO] Cartucho llego al piso (${cartucho:,.2f}). Bot apagado.")
                cerrar_todo_m1(simbolo)
                break

            if len(posiciones) == 0:
                rates = mt5.copy_rates_from_pos(simbolo, TIMEFRAME, 0, 55)
                if rates is not None and len(rates) >= 50:
                    t_vela = rates[-1]["time"]
                    if t_vela != ultima_vela_m1:
                        sig = evaluar_senal_m1(rates)
                        if sig != 0:
                            factor_racha = min(2.5, 1.0 + (racha_ganadora * 0.35))
                            riesgo_mxn = cartucho * APUESTA_BASE_PCT * factor_racha
                            pip_val = 1.00 if "JPY" in simbolo else 1.85
                            lote_riesgo = riesgo_mxn / (SL_PIPS * pip_val)
                            lote_margen = (cartucho * 0.90) / 200.5
                            lote = round(max(0.01, min(15.0, lote_riesgo, lote_margen)), 2)
                            if enviar_orden_m1(simbolo, sig, lote, TP_PIPS, SL_PIPS):
                                ultima_vela_m1 = t_vela

            time.sleep(REVISAR_SEG)

    except KeyboardInterrupt:
        print("\n[DETENIDO] Prototipo detenido manualmente.")
    finally:
        mt5.shutdown()

if __name__ == "__main__":
    main()
