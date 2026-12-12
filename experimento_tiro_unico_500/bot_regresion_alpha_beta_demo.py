"""
BOT EXPERIMENTAL INTRADIA PARETO (3 CAPAS: EXPECTATIVA ASIMETRICA + KILLZONE + DOS GOLPES Y FUERA + BOVEDA 2.5x/5x)
Exclusivo para Cuenta Demo MT5 (magic = 202109). No interfiere con v16.7 (magic = 16022026).
"""
import time
import sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
from scipy.stats import poisson
import MetaTrader5 as mt5

CANDIDATOS_SIMBOLO = ["USDJPY#", "USDJPYm#", "USDJPY", "EURUSD#", "EURUSDm#"]
TIMEFRAME = mt5.TIMEFRAME_M5
VENTANA_REG = 30
MAX_SPREAD_PIPS = 1.5
UMBRAL_SIGMA = 1.35
CARTUCHO_INICIAL = 1000.0
MAX_PERDIDAS_DIA = 2            # Regla "Dos golpes y fuera" (Circuit Breaker diario)
APUESTA_BASE_PCT = 0.15
MAGIC_REG = 202109

def detectar_simbolo():
    for s in CANDIDATOS_SIMBOLO:
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    raise RuntimeError(f"No se encontro simbolo liquido en MT5: {CANDIDATOS_SIMBOLO}")

def en_killzone_pareto() -> bool:
    # Solapamiento Londres - Nueva York (12:00 a 16:00 UTC = 06:00 a 10:00 AM hora Puebla)
    now = datetime.now(timezone.utc)
    if now.weekday() >= 5:
        return False
    return 12 <= now.hour < 16

def calcular_canal_pareto(rates, pip_size, spread_pips):
    cl = np.array([r["close"] for r in rates], dtype=float)
    op = np.array([r["open"] for r in rates], dtype=float)
    hi = np.array([r["high"] for r in rates], dtype=float)
    lo = np.array([r["low"] for r in rates], dtype=float)

    tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
    atr_pips = float(np.mean(tr[-14:]) / pip_size)

    y = cl[-VENTANA_REG:]
    x = np.arange(VENTANA_REG, dtype=float)
    beta_raw, alpha = np.polyfit(x, y, 1)
    residuos = y - (alpha + beta_raw * x)

    sigma = max(float(np.std(residuos)), pip_size * 0.5)
    z_canal = float(residuos[-1] / sigma)
    beta_pips = float(beta_raw / pip_size)

    # Pareto Expectativa: SL = 1.5x ATR, TP = 3.0x SL (outliers positivos)
    sl_pips = round(max(8.0, atr_pips * 1.5), 1)
    tp_pips = round(sl_pips * 3.0, 1)

    # Filtro volatilidad: bloquear si spread > 15% del objetivo TP
    vol_ok = (spread_pips <= tp_pips * 0.15) and (spread_pips <= MAX_SPREAD_PIPS)

    cuerpos = np.abs(cl - op)
    impulsos = (cuerpos > np.mean(cuerpos[:-1]) * 1.05).astype(int)
    prob_poisson = float(poisson.cdf(int(np.sum(impulsos[-5:])), mu=max(float(np.mean(impulsos[:-5]) * 5.0), 0.4)))

    sig = 0
    if vol_ok and abs(z_canal) >= UMBRAL_SIGMA:
        if abs(beta_pips) >= 0.25 and prob_poisson >= 0.65:
            sig = 1 if (z_canal > 0 and beta_pips > 0) else (-1 if (z_canal < 0 and beta_pips < 0) else 0)
        else:
            sig = -1 if z_canal > 0 else 1

    return sig, z_canal, beta_pips, prob_poisson, tp_pips, sl_pips, vol_ok

def gestionar_be_intradia(simbolo):
    for p in (mt5.positions_get(symbol=simbolo) or []):
        if p.magic != MAGIC_REG or p.sl == 0.0:
            continue
        info = mt5.symbol_info(simbolo)
        tick = mt5.symbol_info_tick(simbolo)
        if not info or not tick:
            continue
        es_compra = (p.type == mt5.POSITION_TYPE_BUY)
        px = tick.bid if es_compra else tick.ask
        riesgo = abs(p.price_open - p.sl)
        avance = (px - p.price_open) if es_compra else (p.price_open - px)
        if riesgo > 0 and (avance / riesgo) >= 1.2:
            be_sl = round((p.price_open + 0.15 * riesgo) if es_compra else (p.price_open - 0.15 * riesgo), info.digits)
            if (es_compra and p.sl < be_sl) or ((not es_compra) and p.sl > be_sl):
                mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": simbolo, "position": p.ticket, "sl": be_sl, "tp": p.tp})

def main():
    if not mt5.initialize():
        print("Error conectando a MT5:", mt5.last_error())
        sys.exit(1)
    cuenta = mt5.account_info()
    if cuenta is None or cuenta.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[SEGURIDAD] Bloqueado: solo cuenta DEMO.")
        mt5.shutdown()
        sys.exit(1)

    simbolo = detectar_simbolo()
    pip_size = 0.01 if "JPY" in simbolo else 0.0001
    saldo_inicio = cuenta.balance
    balance_previo = saldo_inicio
    perdidas_hoy = 0
    dia_actual = datetime.now(timezone.utc).date()
    extraido_boveda = 0.0
    hito_2_5x, hito_5x = False, False
    ultimo_ts = 0

    print("=" * 108)
    print(f" BOT INTRADIA PARETO 3 CAPAS (KILLZONE + DOS GOLPES Y FUERA + BOVEDA 2.5x/5x) | {simbolo}")
    print("=" * 108)

    try:
        while True:
            hoy = datetime.now(timezone.utc).date()
            if hoy != dia_actual:
                dia_actual = hoy
                perdidas_hoy = 0

            cuenta = mt5.account_info()
            tick = mt5.symbol_info_tick(simbolo)
            pos = [p for p in (mt5.positions_get(symbol=simbolo) or []) if p.magic == MAGIC_REG]
            flotante = sum(p.profit + p.swap for p in pos)

            if len(pos) == 0 and round(cuenta.balance, 2) != round(balance_previo, 2):
                if cuenta.balance < balance_previo:
                    perdidas_hoy += 1
                    print(f"\n[GOLPE #{perdidas_hoy}/{MAX_PERDIDAS_DIA}] Stop Loss alcanzado hoy.")
                balance_previo = cuenta.balance

            cartucho = CARTUCHO_INICIAL + ((cuenta.balance + flotante) - saldo_inicio) - extraido_boveda

            # Pareto Capital: Extracciones escalonadas (2.5x principal, 5x beca, 10x cierre)
            if not hito_2_5x and cartucho >= CARTUCHO_INICIAL * 2.5:
                extraido_boveda += CARTUCHO_INICIAL
                hito_2_5x = True
                print(f"\n[BOVEDA PARETO 2.5x] Extraidos ${CARTUCHO_INICIAL:,.2f} MXN -> Riesgo de bolsillo = $0.00!")
            if not hito_5x and cartucho >= CARTUCHO_INICIAL * 5.0:
                extraido_boveda += CARTUCHO_INICIAL * 2.0
                hito_5x = True
                print(f"\n[BOVEDA PARETO 5.0x] Extraidos ${CARTUCHO_INICIAL*2:,.2f} MXN limpios a beca!")
            if (cartucho + extraido_boveda) >= CARTUCHO_INICIAL * 10.0:
                print(f"\n[CIERRE DE CICLO PARETO 10x] Meta completa alcanzada. Bot apagado.")
                break

            gestionar_be_intradia(simbolo)
            ahora = datetime.now().strftime("%H:%M:%S")
            kz = "KZ_ON" if en_killzone_pareto() else "KZ_OFF"
            sp_p = ((tick.ask - tick.bid) / pip_size) if tick else 99.0
            print(f"\r[{ahora}] {kz} | Golpes:{perdidas_hoy}/{MAX_PERDIDAS_DIA} | Spread:{sp_p:4.2f}p | Cartucho:${cartucho:7.2f} | Boveda:${extraido_boveda:7.2f} | Pos:{len(pos)}   ", end="", flush=True)

            if perdidas_hoy < MAX_PERDIDAS_DIA and en_killzone_pareto() and len(pos) == 0:
                rates = mt5.copy_rates_from_pos(simbolo, TIMEFRAME, 0, 50)
                if rates is not None and len(rates) >= 40:
                    sig, z_c, b_p, pois, tp_p, sl_p, vol_ok = calcular_canal_pareto(rates, pip_size, sp_p)
                    t_bar = int(rates[-1]["time"])
                    if sig != 0 and t_bar != ultimo_ts:
                        inf_s = mt5.symbol_info(simbolo)
                        escala = 1000.0 / max(1.0, float(inf_s.trade_contract_size))
                        pip_v = 1.00 if "JPY" in simbolo else 1.85
                        lote = round(max(0.01, min(1.0, ((cartucho * APUESTA_BASE_PCT) / (sl_p * pip_v)) * escala)), 2)
                        dig = inf_s.digits
                        tipo, px = (mt5.ORDER_TYPE_BUY, tick.ask) if sig == 1 else (mt5.ORDER_TYPE_SELL, tick.bid)
                        sl = round(px - sl_p * pip_size, dig) if sig == 1 else round(px + sl_p * pip_size, dig)
                        tp = round(px + tp_p * pip_size, dig) if sig == 1 else round(px - tp_p * pip_size, dig)
                        res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": simbolo, "volume": lote, "type": tipo, "price": px, "sl": sl, "tp": tp, "deviation": 25, "magic": MAGIC_REG, "comment": "Pareto3Capas_M5", "type_time": mt5.ORDER_TIME_GTC, "type_filling": 1})
                        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                            ultimo_ts = t_bar
                            print(f"\n[DISPARO PARETO] {'BUY' if sig==1 else 'SELL'} {lote} {simbolo} @ {px} | TP:+{tp_p}p (3R) | SL:-{sl_p}p")

            time.sleep(2.0)
    except KeyboardInterrupt:
        print("\n[PAUSA MANUAL] Bot detenido.")
    finally:
        mt5.shutdown()

if __name__ == "__main__":
    main()
