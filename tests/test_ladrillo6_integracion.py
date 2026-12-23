import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import MetaTrader5 as mt5
from xm_forex.industrial_v4.apics_knapsack import EspecificacionActivoXM
from xm_forex.industrial_v4.orquestador_fabrica_v4 import FabricaCuantitativaV4

def test_integracion_completa_fabrica_v4():
    assert mt5.initialize(), "MetaTrader 5 debe estar abierto"
    fabrica = FabricaCuantitativaV4(capital_inicial_usd=150.0, meta_20x_usd=3000.0)
    assert len(fabrica.calibs_evt) == 3, "Faltan calibraciones EVT persistidas"

    sym = "USDJPY#" if mt5.symbol_info("USDJPY#") else "USDJPY"
    mt5.symbol_select(sym, True)
    info = mt5.symbol_info(sym)
    tick = mt5.symbol_info_tick(sym)
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 500)
    df = pd.DataFrame(rates)
    atr14 = float((df["high"] - df["low"]).rolling(14).mean().iloc[-1])

    spec = EspecificacionActivoXM(sym, tick.ask, info.point, info.trade_tick_value / 100.0, 1000.0, 0.10, 100.0, 0.01, 14, 100)
    base_p = [2.2, -1.0, 1.9, 3.1, -1.0, 2.5, 1.6, -0.8, 2.8, 2.0, -1.0, 2.6, 1.8, 2.1]

    # 1. Evaluacion completa en linea de produccion con datos reales persistidos
    dec = fabrica.evaluar_senal_v4(
        spec=spec, direccion="BUY", equidad_viva_usd=150.0, margen_libre_usd=150.0,
        boveda_usd=0.0, principal_rescatado=False, atr14=atr14, ker_actual=0.35,
        vol_rel_actual=1.25, f_stat_actual=2.15, concordancia_h1=True,
        t_actual_min=1000.0, historial_spikes_min={"USDJPY#": [100.0], "CADJPY#": [], "GBPJPY#": []},
        obs_ejecucion_reciente=[16.0, 5.0, 0.42], retornos_base_p=base_p,
        retornos_vivos_q=base_p[:8], mfe_vivos=[2.4, 2.1, 2.8, 1.9, 2.6, 2.3]
    )
    assert dec.autorizada is True
    assert dec.orden_mrp is not None and dec.orden_mrp.lote_madre_total > 0
    print(f" -> Integracion Total ($150 USD): {dec.diagnostico}")
    print(f"    Lote={dec.orden_mrp.lote_madre_total} | PYR1={dec.orden_mrp.lote_pyr1} | PYR2={dec.orden_mrp.lote_pyr2} | UsoMargen={dec.orden_mrp.ratio_uso_margen*100:.1f}% | SSP_20x={dec.trades_ssp_20x} trades")

    # 2. Bloqueo por Test F insuficiente (ruido termico M15)
    dec_ruido = fabrica.evaluar_senal_v4(
        spec=spec, direccion="BUY", equidad_viva_usd=150.0, margen_libre_usd=150.0,
        boveda_usd=0.0, principal_rescatado=False, atr14=atr14, ker_actual=0.35,
        vol_rel_actual=1.25, f_stat_actual=1.10, concordancia_h1=True,
        t_actual_min=1000.0, historial_spikes_min={"USDJPY#": [], "CADJPY#": [], "GBPJPY#": []},
        obs_ejecucion_reciente=[16.0, 5.0, 0.42], retornos_base_p=base_p,
        retornos_vivos_q=base_p[:8], mfe_vivos=[2.4, 2.1, 2.8, 1.9, 2.6, 2.3]
    )
    assert dec_ruido.autorizada is False
    print(f" -> Defensa Ruido Termico (Test F=1.10): Autorizada={dec_ruido.autorizada} | {dec_ruido.diagnostico}")
    mt5.shutdown()

if __name__ == "__main__":
    test_integracion_completa_fabrica_v4()
    print("LADRILLO 6 CERTIFICADO: TODOS LOS 6 LADRILLOS DE PRODUCCION REAL INTEGRADOS Y VERIFICADOS.")
