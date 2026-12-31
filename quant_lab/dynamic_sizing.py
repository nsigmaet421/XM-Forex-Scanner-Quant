import sys
import numpy as np
import MetaTrader5 as mt5

def calcular_bet_size_prado(precio_act: float, precio_forecast: float, atr_val: float, riesgo_base_usd: float, sl_dist: float, tick_size: float, tick_value: float, vol_step: float = 0.01, vol_min: float = 0.01, omega: float = 1.0) -> dict:
    """Dimensionamiento dinamico sigmoide (AFML Cap. 10): m = x / sqrt(omega + x^2)."""
    x = (precio_forecast - precio_act) / max(atr_val, 1e-9)
    m = float(x / np.sqrt(omega + x ** 2))  # en (-1, 1)
    # Mapear magnitud |m| a multiplicador de riesgo seguro [0.50x, 1.50x]
    mult_riesgo = round(0.50 + abs(m) * 1.00, 2)
    riesgo_ajustado = riesgo_base_usd * mult_riesgo

    costo_por_lote = (sl_dist / max(tick_size, 1e-12)) * max(tick_value, 1e-12)
    lote_raw = riesgo_ajustado / max(costo_por_lote, 1e-9)
    lote_final = round(max(vol_min, np.floor(lote_raw / vol_step) * vol_step), 2)

    return {
        "divergencia_x_atr": round(float(x), 3),
        "signal_m_sigmoid": round(m, 3),
        "direction": "BUY" if m > 0 else ("SELL" if m < 0 else "FLAT"),
        "risk_multiplier": mult_riesgo,
        "adjusted_risk_usd": round(riesgo_ajustado, 2),
        "recommended_lot": lote_final,
    }

def main() -> None:
    # Metrologia RAM
    r_cerca = calcular_bet_size_prado(100.0, 100.1, 1.0, 15.0, 1.5, 0.01, 1.0)
    r_lejos = calcular_bet_size_prado(100.0, 103.0, 1.0, 15.0, 1.5, 0.01, 1.0)
    if not (r_lejos["risk_multiplier"] > r_cerca["risk_multiplier"] and 0.5 <= r_cerca["risk_multiplier"] <= 1.5):
        print("[FALLO METROLOGIA RAM]")
        return
    print(f"[METROLOGIA RAM: PASS] Dynamic Bet Sizing AFML Cap. 10 (Mult cerca={r_cerca['risk_multiplier']}x vs lejos={r_lejos['risk_multiplier']}x).\n")

    if len(sys.argv) < 4:
        print("Uso: py quant_lab/dynamic_sizing.py <SIMBOLO> <PRECIO_FORECAST> <SL_DIST>")
        return

    sym, p_fore, sl_d = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    if not mt5.initialize():
        return
    acc = mt5.account_info()
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 20)
    mt5.shutdown()
    if not acc or not info or not tk or rh1 is None:
        return

    import pandas as pd
    dfh = pd.DataFrame(rh1[:-1])
    atr1h = float((dfh["high"] - dfh["low"]).tail(14).mean())
    tv = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    p_act = float(tk.ask) if p_fore >= tk.bid else float(tk.bid)
    res = calcular_bet_size_prado(p_act, p_fore, atr1h, acc.balance * 0.015, sl_d, info.trade_tick_size, tv, info.volume_step, info.volume_min)
    print(f"=== DYNAMIC BET SIZING (AFML CAP. 10) | {sym} | Actual={p_act} -> Forecast={p_fore} ===")
    for k, v in res.items():
        print(f"  * {k:<20}: {v}")

if __name__ == "__main__":
    main()