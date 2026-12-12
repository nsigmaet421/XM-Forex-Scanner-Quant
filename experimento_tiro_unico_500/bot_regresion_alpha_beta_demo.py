import time
import sys
from datetime import datetime
import numpy as np
from scipy.stats import poisson
import MetaTrader5 as mt5

# ==============================================================================
# BOT ESTADISTICO DE CANAL DE REGRESION LINEAL (ALFA, BETA, SIGMA, SPREAD, POISSON)
# Exclusivo para Cuenta Demo MT5 (magic = 202109) con Kill Switch automatico
# ==============================================================================
CANDIDATOS_SIMBOLO = ["USDJPY#", "USDJPYm#", "USDJPY", "EURUSD#", "EURUSDm#"]
TIMEFRAME = mt5.TIMEFRAME_M1      # Ventana rapida M1 para ver disparos inmediatos en Demo
VENTANA_REG = 30                  # 30 velas para el Canal de Regresion Lineal
MAX_SPREAD_PIPS = 1.6             # Seguro contra comision inicial (bloquea si spread > 1.6p)
UMBRAL_SIGMA = 1.35               # Dispara al tocar +/- 1.35 desviaciones estandar (sigma)
CARTUCHO_INICIAL = 1000.0         # Cartucho virtual en MXN
META_KILL_SWITCH = 20000.0        # Apagado automatico al llegar a $20,000 MXN
PISO_KILL_SWITCH = 200.0          # Apagado automatico si cae a $200 MXN
APUESTA_BASE_PCT = 0.25           # Riesgo base por tiro (25% del cartucho)
MAGIC_REG = 202109

def detectar_simbolo():
    for s in CANDIDATOS_SIMBOLO:
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    raise RuntimeError(f"No se encontro simbolo liquido en MT5: {CANDIDATOS_SIMBOLO}")

def calcular_canal_estadistico(rates, pip_size):
    cl = np.array([r["close"] for r in rates], dtype=float)
    op = np.array([r["open"] for r in rates], dtype=float)

    y = cl[-VENTANA_REG:]
    x = np.arange(VENTANA_REG, dtype=float)

    # Regresion Lineal Ordinaria: y = alpha + beta * x
    beta_raw, alpha = np.polyfit(x, y, 1)
    linea_reg = alpha + beta_raw * x
    residuos = y - linea_reg

    sigma = max(float(np.std(residuos)), pip_size * 0.5)
    z_canal = float(residuos[-1] / sigma)          # Posicion actual en unidades sigma
    beta_pips = float(beta_raw / pip_size)         # Pendiente en pips por vela
    sigma_pips = float(sigma / pip_size)           # Ancho 1-sigma en pips
    alfa_exceso_pips = float(residuos[-1] / pip_size)

    # Intensidad de Poisson: tasa de toques/impulsos extremos en la ventana
    cuerpos = np.abs(cl - op)
    cuerpo_med = max(float(np.mean(cuerpos[:-1])), pip_size * 0.1)
    impulsos = (cuerpos > cuerpo_med * 1.05).astype(int)
    lam = max(float(np.mean(impulsos[:-5]) * 5.0), 0.4)
    k_obs = int(np.sum(impulsos[-5:]))
    prob_poisson = float(poisson.cdf(k_obs, mu=lam))

    # Decision estadistica:
    # 1) Ruptura con pendiente fuerte (|beta| >= 0.25 pips/vela y Poisson >= 0.65) -> A favor de momentum
    # 2) Reversion de canal (pendiente plana |beta| < 0.25 pips/vela y |Z| >= 1.35 sigma) -> Hacia linea media
    sig = 0
    modo_senal = "ESPERA"
    if abs(z_canal) >= UMBRAL_SIGMA:
        if abs(beta_pips) >= 0.25 and prob_poisson >= 0.65:
            sig = 1 if (z_canal > 0 and beta_pips > 0) else (-1 if (z_canal < 0 and beta_pips < 0) else 0)
            if sig != 0:
                modo_senal = "RUPTURA_BETA"
        else:
            sig = -1 if z_canal > 0 else 1
            modo_senal = "REVERSION_CANAL"

    # Objetivo dinamico >= 6x el spread (minimo 9 pips) y Stop Loss estructural (1.6x TP)
    tp_pips = round(max(9.0, sigma_pips * 1.8), 1)
    sl_pips = round(max(14.0, tp_pips * 1.6), 1)

    return {
        "sig": sig,
        "modo": modo_senal,
        "alfa_pips": alfa_exceso_pips,
        "beta_pips": beta_pips,
        "sigma_pips": sigma_pips,
        "z_sigma": z_canal,
        "poisson": prob_poisson,
        "tp_pips": tp_pips,
        "sl_pips": sl_pips,
    }

def enviar_orden(simbolo, direccion, lote, tp_pips, sl_pips, comentario):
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
        tipo, px = mt5.ORDER_TYPE_BUY, tick.ask
        sl, tp = round(px - sl_dist, digitos), round(px + tp_dist, digitos)
    else:
        tipo, px = mt5.ORDER_TYPE_SELL, tick.bid
        sl, tp = round(px + sl_dist, digitos), round(px - tp_dist, digitos)

    res = mt5.order_send({
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": simbolo,
        "volume": lote,
        "type": tipo,
        "price": px,
        "sl": sl,
        "tp": tp,
        "deviation": 30,
        "magic": MAGIC_REG,
        "comment": comentario[:30],
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": 1,
    })
    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
        lado = "BUY" if direccion == 1 else "SELL"
        print(f"\n[DISPARO {comentario}] {lado} {lote:.2f} {simbolo} @ {px} | TP:{tp} (+{tp_pips}p) | SL:{sl} (-{sl_pips}p)")
        return True
    if res:
        print(f"\n[AVISO XM MT5] retcode={res.retcode} | comment={res.comment}")
    return False

def cerrar_posiciones_reg(simbolo):
    for p in (mt5.positions_get(symbol=simbolo) or []):
        if p.magic != MAGIC_REG:
            continue
        tick = mt5.symbol_info_tick(simbolo)
        tipo = mt5.ORDER_TYPE_SELL if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_BUY
        px = tick.bid if p.type == mt5.POSITION_TYPE_BUY else tick.ask
        mt5.order_send({
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": simbolo,
            "volume": p.volume,
            "type": tipo,
            "position": p.ticket,
            "price": px,
            "deviation": 25,
            "magic": MAGIC_REG,
            "comment": "KillSwitch_Reg",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        })

def main():
    if not mt5.initialize():
        print("Error conectando a MT5:", mt5.last_error())
        sys.exit(1)

    cuenta = mt5.account_info()
    if cuenta is None or cuenta.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[SEGURIDAD] Bloqueado: este bot estadistico solo corre en cuenta DEMO.")
        mt5.shutdown()
        sys.exit(1)

    simbolo = detectar_simbolo()
    pip_size = 0.01 if "JPY" in simbolo else 0.0001
    saldo_inicio = cuenta.balance
    balance_previo = saldo_inicio
    racha = 0
    ultimo_disparo_ts = 0

    print("=" * 108)
    print(f" BOT ESTADISTICO EN VIVO (ALFA, BETA, SIGMA, SPREAD, POISSON + KILL SWITCH)")
    print(f" Cuenta Demo: {cuenta.login} | Simbolo: {simbolo} | Spread Max: {MAX_SPREAD_PIPS}p | Cartucho: ${CARTUCHO_INICIAL:,.2f}")
    print("=" * 108)

    try:
        while True:
            cuenta = mt5.account_info()
            tick = mt5.symbol_info_tick(simbolo)
            posiciones = [p for p in (mt5.positions_get(symbol=simbolo) or []) if p.magic == MAGIC_REG]
            flotante = sum(p.profit + p.swap for p in posiciones)

            if len(posiciones) == 0 and round(cuenta.balance, 2) != round(balance_previo, 2):
                if cuenta.balance > balance_previo:
                    racha += 1
                    print(f"\n[ACIERTO #{racha}] Saldo subio -> Escalando compuesto en siguiente tiro.")
                else:
                    racha = 0
                    print(f"\n[STOP LOSS] Racha reiniciada al bloque base.")
                balance_previo = cuenta.balance

            cartucho = CARTUCHO_INICIAL + ((cuenta.balance + flotante) - saldo_inicio)
            spread_pips = ((tick.ask - tick.bid) / pip_size) if tick else 99.0

            if cartucho >= META_KILL_SWITCH:
                print(f"\n\n[KILL SWITCH META] Cartucho alcanzo ${cartucho:,.2f}. Bot apagado.")
                cerrar_posiciones_reg(simbolo)
                break
            if cartucho <= PISO_KILL_SWITCH:
                print(f"\n\n[KILL SWITCH PISO] Cartucho llego al piso (${cartucho:,.2f}). Bot apagado.")
                cerrar_posiciones_reg(simbolo)
                break

            rates = mt5.copy_rates_from_pos(simbolo, TIMEFRAME, 0, 60)
            if rates is not None and len(rates) >= 50:
                est = calcular_canal_estadistico(rates, pip_size)
                ahora = datetime.now().strftime("%H:%M:%S")
                sp_ok = "OK" if spread_pips <= MAX_SPREAD_PIPS else "ALTO"
                print(
                    f"\r[{ahora}] Spread:{spread_pips:4.2f}p({sp_ok}) | a:{est['alfa_pips']:+5.1f}p | b:{est['beta_pips']:+5.2f} | "
                    f"Z:{est['z_sigma']:+5.2f}s | Pois:{est['poisson']:.2f} | Cartucho:${cartucho:7.2f} | Pos:{len(posiciones)}   ",
                    end="",
                    flush=True,
                )

                # Disparo inmediato si no hay abierta, spread dentro de limite y canal en +/- 1.35 sigma
                t_actual = int(rates[-1]["time"])
                if len(posiciones) == 0 and spread_pips <= MAX_SPREAD_PIPS and est["sig"] != 0 and t_actual != ultimo_disparo_ts:
                    factor = min(2.2, 1.0 + racha * 0.30)
                    riesgo_mxn = cartucho * APUESTA_BASE_PCT * factor
                    pip_val = 1.00 if "JPY" in simbolo else 1.85
                    inf_s = mt5.symbol_info(simbolo)
                    c_size = float(inf_s.trade_contract_size) if inf_s else 100000.0
                    escala_contrato = 1000.0 / max(1.0, c_size)
                    lote_r = (riesgo_mxn / (est["sl_pips"] * pip_val)) * escala_contrato
                    lote_m = ((cartucho * 0.90) / 200.5) * escala_contrato
                    lote = round(max(0.01, min(1.00, lote_r, lote_m)), 2)
                    if enviar_orden(simbolo, est["sig"], lote, est["tp_pips"], est["sl_pips"], est["modo"]):
                        ultimo_disparo_ts = t_actual

            time.sleep(1.0)
    except KeyboardInterrupt:
        print("\n[DETENIDO] Bot estadistico detenido por el usuario.")
    finally:
        mt5.shutdown()

if __name__ == "__main__":
    main()
