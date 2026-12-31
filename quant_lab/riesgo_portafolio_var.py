import sys
from datetime import datetime
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

UNIVERSO_VAR = ["USDJPY#", "EURJPY#", "GBPJPY#", "CHFJPY#", "GOLD#", "BTCUSD#", "ETHUSD#", "EURUSD#"]

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", ""), sym_pref.upper()):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def valor_nocional_usd(sym: str, lotes: float, tipo_dir: int) -> float:
    """Calcula la exposicion nocional equivalente en USD para 1 movimiento porcentual."""
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    if not info or not tk:
        return 0.0
    px = tk.ask if tipo_dir == 1 else tk.bid
    # Valor monetario de 1 punto de precio por lote * precio actual = Nocional en moneda de cuenta (USD)
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if info.trade_tick_size <= 0 or tick_val <= 0:
        return 0.0
    usd_por_unidad_precio = (tick_val / info.trade_tick_size) * lotes
    return float(tipo_dir * px * usd_por_unidad_precio)

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de calcular el VaR de portafolio.")
        return

    acc = mt5.account_info()
    if not acc:
        mt5.shutdown()
        return

    exposiciones = {}
    posiciones = mt5.positions_get() or []
    ordenes_pend = mt5.orders_get() or []
    for o in ordenes_pend:
        d = 1 if o.type in (mt5.ORDER_TYPE_BUY_LIMIT, mt5.ORDER_TYPE_BUY_STOP) else -1
        exposiciones[o.symbol] = exposiciones.get(o.symbol, 0.0) + valor_nocional_usd(o.symbol, o.volume_current, d)

    # 1. Leer posiciones reales abiertas en MT5
    for p in posiciones:
        d = 1 if p.type == mt5.POSITION_TYPE_BUY else -1
        exposiciones[p.symbol] = exposiciones.get(p.symbol, 0.0) + valor_nocional_usd(p.symbol, p.volume, d)

    # Modo simulacion si no hay posiciones abiertas (o si se pasa argumento ej: GOLD#:0.01:BUY)
    modo_sim = False
    if not exposiciones:
        modo_sim = True
        # Simular portafolio hipotetico estandar de laboratorio para medir riesgo marginal
        for s_pref, lot, d in [("GOLD#", 0.01, 1), ("BTCUSD#", 0.02, 1)]:
            s_real = resolver_simbolo(s_pref)
            if s_real:
                exposiciones[s_real] = valor_nocional_usd(s_real, lot, d)

    # Descargar retornos H1 sincronizados (500 velas ~ 30 dias)
    series_ret = {}
    for sym in exposiciones.keys():
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 500)
        if rh1 is not None and len(rh1) > 100:
            df = pd.DataFrame(rh1[:-1]).set_index("time")["close"].astype(float)
            series_ret[sym] = np.log(df / df.shift(1)).dropna()

    df_ret = pd.DataFrame(series_ret).dropna()
    activos = list(df_ret.columns)
    w_usd = np.array([exposiciones[a] for a in activos])  # Vector de exposicion nocional en USD

    # Retornos historicos del portafolio en USD (1 hora)
    pnl_hist_1h = df_ret.values @ w_usd
    var_95_1h = float(-np.percentile(pnl_hist_1h, 5))
    var_99_1h = float(-np.percentile(pnl_hist_1h, 1))
    cvar_95_1h = float(-np.mean(pnl_hist_1h[pnl_hist_1h <= -var_95_1h]))

    # Escalado raiz de tiempo a 24 horas (Riesgo diario)
    var_95_24h = var_95_1h * np.sqrt(24.0)
    var_99_24h = var_99_1h * np.sqrt(24.0)

    # Suma de VaR individuales (sin diversificacion) vs VaR Portafolio real
    vars_ind_1h = [-np.percentile(df_ret[a].values * exposiciones[a], 5) for a in activos]
    suma_sin_div = float(np.sum(vars_ind_1h))
    ahorro_div = max(0.0, suma_sin_div - var_95_1h)

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 110)
    print(f" QUANT LAB — GESTION DE RIESGO DE PORTAFOLIO (VaR & CVaR) | Cuenta #{acc.login} | Balance: ${acc.balance:,.2f}")
    print(f" Modo: {'SIMULACION PORTAFOLIO HIPOTETICO (Sin pos. ni ordenes)' if modo_sim else 'EXPOSICION REAL (POSICIONES + ORDENES PENDIENTES)'} | {ahora_pue}")
    print("=" * 110)
    print("\n[1. EXPOSICION NOCIONAL EQUIVALENTE EN USD]")
    for a, val in zip(activos, w_usd):
        lado = "LONG (+)" if val >= 0 else "SHORT (-)"
        print(f"  * {a:<10} | {lado:<9} | Exposicion Nocional = ${abs(val):,.2f} USD")

    print("\n[2. METRICAS DE RIESGO SISTEMICO (HISTORICAL SIMULATION 500H)]")
    print(f"  * VaR 95% (1 Hora)   : -${var_95_1h:,.2f} USD ({var_95_1h/acc.balance*100:.2f}% de cuenta)")
    print(f"  * VaR 99% (1 Hora)   : -${var_99_1h:,.2f} USD ({var_99_1h/acc.balance*100:.2f}% de cuenta)")
    print(f"  * CVaR / Expected Shortfall 95% (1H): -${cvar_95_1h:,.2f} USD (Perdida media en escenario extremo)")
    print(f"  * VaR 95% (24 Horas) : -${var_95_24h:,.2f} USD ({var_95_24h/acc.balance*100:.2f}% de cuenta)")
    print(f"  * VaR 99% (24 Horas) : -${var_99_24h:,.2f} USD ({var_99_24h/acc.balance*100:.2f}% de cuenta)")
    print(f"  * Beneficio por Diversificacion (1H): +${ahorro_div:,.2f} USD ahorrados frente a riesgo aislado")
    print("=" * 110)
    mt5.shutdown()

if __name__ == "__main__":
    main()



