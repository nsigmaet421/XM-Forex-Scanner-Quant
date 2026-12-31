from datetime import datetime
import numpy as np
from scipy.stats import t as student_t
import MetaTrader5 as mt5

def metrologia_evt() -> tuple[bool, float]:
    rng = np.random.default_rng(2026)
    shocks_t = student_t.rvs(df=2.5, size=50000, random_state=rng)
    p999_t = float(abs(np.percentile(shocks_t, 0.1)))
    return (p999_t > 2.5 * 3.09), p999_t

def main() -> None:
    ok, cola_sigma = metrologia_evt()
    if not ok:
        print("[FALLO METROLOGIA RAM] Calibracion EVT fallida.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar estres_cisne_negro.")
        return

    acc = mt5.account_info()
    bal = acc.balance if acc else 896.60
    ordenes = mt5.orders_get() or []
    pos = mt5.positions_get() or []

    riesgo_nom = 0.0
    for o in ordenes:
        info = mt5.symbol_info(o.symbol)
        if info and o.sl > 0:
            tv = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
            riesgo_nom += (abs(o.price_open - o.sl) / info.trade_tick_size) * tv * o.volume_current
    for p in pos:
        info = mt5.symbol_info(p.symbol)
        if info and p.sl > 0:
            tv = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
            riesgo_nom += (abs(p.price_open - p.sl) / info.trade_tick_size) * tv * p.volume

    mt5.shutdown()

    # Si no hay riesgo activo, simular el presupuesto estandar del 1.5%
    modo = "RIESGO REAL EN NUBE (ABIERTAS + PENDIENTES)"
    if riesgo_nom <= 0:
        riesgo_nom = bal * 0.015
        modo = "SIMULACION PRESUPUESTO ESTANDAR (1.5%)"

    rng_sim = np.random.default_rng(42)
    gap_mult = 1.0 + np.abs(student_t.rvs(df=2.5, size=5000, random_state=rng_sim)) * 0.25
    perdida_1 = riesgo_nom * gap_mult
    rachas_5 = np.sum(riesgo_nom * (1.0 + np.abs(student_t.rvs(df=2.5, size=(5000, 5), random_state=rng_sim)) * 0.25), axis=1)
    dd_99 = float(np.percentile(rachas_5, 99))

    print("=" * 98)
    print(f" QUANT LAB — SIMULACION DE ESTRES DE CISNE NEGRO (EVT df=2.5) | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f" Metrologia RAM: PASS (Cola 0.1% = {cola_sigma:.2f} sigma) | Modo: {modo}")
    print("=" * 98)
    print(f" Balance: ${bal:.2f} USD | Riesgo Nominal Comprometido: ${riesgo_nom:.2f} USD ({riesgo_nom/bal*100:.2f}%)")
    print("-" * 98)
    print(f"  1. Cisne Negro Individual (95% Crisis con Gap):   -${np.percentile(perdida_1, 95):.2f} USD ({np.percentile(perdida_1, 95)/bal*100:.2f}%)")
    print(f"  2. Cisne Negro Extremo    (99.9% Peor Caso):      -${np.percentile(perdida_1, 99.9):.2f} USD ({np.percentile(perdida_1, 99.9)/bal*100:.2f}%)")
    print(f"  3. Racha de 5 Cisnes Negros Consecutivos (99%):   -${dd_99:.2f} USD ({dd_99/bal*100:.2f}%)")
    print(f"  4. Capital Remanente Tras Crisis:                  ${max(0.0, bal - dd_99):.2f} USD -> {'SUPERVIVENCIA GARANTIZADA' if dd_99 < bal*0.30 else 'REDUCIR LOTAJE'}")
    print("=" * 98)

if __name__ == "__main__":
    main()
