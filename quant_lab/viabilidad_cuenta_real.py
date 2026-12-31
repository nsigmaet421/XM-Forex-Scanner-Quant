from datetime import datetime
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

CAPITAL_REAL_MXN = 3000.0
RIESGO_MAX_PCT = 2.5   # $75.00 MXN maximo ideal por disparo
RIESGO_LIMITE_PCT = 4.0  # $120.00 MXN limite absoluto permitido

ACTIVOS_REAL = ["GOLD#", "BTCUSD#", "ETHUSD#", "US100Cash#", "US500Cash#", "US30Cash#", "OILCash#", "USDJPY#", "EURUSD#"]
MARCOS = [("M5", mt5.TIMEFRAME_M5), ("M15", mt5.TIMEFRAME_M15), ("H1", mt5.TIMEFRAME_H1)]

def metrologia_viabilidad() -> bool:
    # Caso sintetico: Capital $3,000 MXN, TC=20.0, Lote min=0.01, SL=3.0 USD, TickVal=1.0, TickSize=0.01 -> Riesgo = 300 * 1.0 * 0.01 * 20 = $60 MXN (2.0%)
    riesgo_usd = (3.0 / 0.01) * 1.0 * 0.01
    riesgo_mxn = riesgo_usd * 20.0
    pct = (riesgo_mxn / 3000.0) * 100.0
    return abs(riesgo_mxn - 60.0) < 1e-6 and abs(pct - 2.0) < 1e-6

def obtener_usd_mxn() -> float:
    for s in ("USDMXN#", "USDMXN"):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            tk = mt5.symbol_info_tick(s)
            if tk and tk.bid > 10.0:
                return float(tk.bid)
    return 20.00

def main() -> None:
    if not metrologia_viabilidad():
        print("[FALLO METROLOGIA RAM] Error en calculo base de riesgo MXN.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar viabilidad_cuenta_real.")
        return

    tc_mxn = obtener_usd_mxn()
    cap_usd = CAPITAL_REAL_MXN / tc_mxn

    print("=" * 116)
    print(f" SIMULADOR DE VIABILIDAD PARA CUENTA REAL ($3,000.00 MXN ≈ ${cap_usd:.2f} USD | TC USDMXN = {tc_mxn:.2f})")
    print(f" Metrologia RAM: PASS | Presupuesto Ideal (<=2.5%): ${CAPITAL_REAL_MXN*0.025:.2f} MXN | Limite Duro (<=4.0%): ${CAPITAL_REAL_MXN*0.04:.2f} MXN")
    print("=" * 116)
    print(f" {'ACTIVO':<11} | {'MARCO':<5} | {'MIN_LOT':<7} | {'SL (1.2xATR)':<13} | {'RIESGO ($ MXN)':<14} | {'% CUENTA':<8} | {'DICTAMEN CUENTA REAL'}")
    print("-" * 116)

    for sym in ACTIVOS_REAL:
        info = mt5.symbol_info(sym)
        if not info:
            continue
        mt5.symbol_select(sym, True)
        tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
        if tick_val <= 0 or info.trade_tick_size <= 0:
            continue

        for etq_tf, tf_id in MARCOS:
            r = mt5.copy_rates_from_pos(sym, tf_id, 0, 50)
            if r is None or len(r) < 20:
                continue
            df = pd.DataFrame(r[:-1])
            tr = np.maximum(df["high"] - df["low"], np.maximum((df["high"] - df["close"].shift(1)).abs(), (df["low"] - df["close"].shift(1)).abs()))
            atr = float(tr.rolling(14).mean().iloc[-1])
            sl_d = 1.2 * atr

            riesgo_usd = (sl_d / info.trade_tick_size) * tick_val * info.volume_min
            riesgo_mxn = riesgo_usd * tc_mxn
            pct_cta = (riesgo_mxn / CAPITAL_REAL_MXN) * 100.0

            if pct_cta <= RIESGO_MAX_PCT:
                dictamen = "APTO OPTIMO (<= 2.5%)"
            elif pct_cta <= RIESGO_LIMITE_PCT:
                dictamen = "APTO AL LIMITE (2.5% - 4.0%)"
            else:
                dictamen = "PROHIBIDO (Excede 4% al lote minimo)"

            print(
                f" {sym:<11} | {etq_tf:<5} | {info.volume_min:<7.2f} | {sl_d:<13.{info.digits}f} | "
                f"${riesgo_mxn:7.2f} MXN   | {pct_cta:5.2f}%   | {dictamen}"
            )
        print("-" * 116)

    mt5.shutdown()

if __name__ == "__main__":
    main()
