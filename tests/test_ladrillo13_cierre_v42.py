import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from xm_forex.industrial_v4.apics_knapsack import EspecificacionActivoXM
from xm_forex.industrial_v4.escudo_sistemico_jpy import CANASTA_JPY
from xm_forex.industrial_v4.orquestador_fabrica_v4 import FabricaCuantitativaV4
from xm_forex.industrial_v4.sobol_qmc_audit import auditar_sobol_qmc

def test_cierre_fabrica_v42_y_sobol_qmc():
    assert mt5.initialize(), "MetaTrader 5 debe estar abierto"
    fab = FabricaCuantitativaV4(capital_inicial_usd=150.0, meta_20x_usd=3000.0)
    sym = "USDJPY#" if mt5.symbol_info("USDJPY#") else "USDJPY"
    mt5.symbol_select(sym, True)
    info = mt5.symbol_info(sym)
    tick = mt5.symbol_info_tick(sym)
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 100)
    df = pd.DataFrame(rates)
    atr14 = float((df["high"] - df["low"]).rolling(14).mean().iloc[-1])
    mt5.shutdown()

    cesta_alcista = {k: np.full(30, 0.0008) for k in CANASTA_JPY}
    spec = EspecificacionActivoXM(sym, tick.ask, info.point, info.trade_tick_value / 100.0, 1000.0, 0.01, 100.0, 0.01, 15, 1000)
    base_p = [2.2, -1.0, 1.9, 3.1, -1.0, 2.5, 1.6, -0.8, 2.8, 2.0, -1.0, 2.6, 1.8, 2.1]

    dec = fab.evaluar_senal_v4(
        spec=spec, direccion="BUY", equidad_viva_usd=150.0, margen_libre_usd=150.0,
        boveda_usd=0.0, principal_rescatado=False, atr14=atr14, ker_actual=0.36,
        vol_rel_actual=1.25, f_stat_actual=2.20, concordancia_h1=True,
        t_actual_min=1000.0, historial_spikes_min={"USDJPY#": [], "CADJPY#": [], "GBPJPY#": []},
        obs_ejecucion_reciente=[15.0, 5.0, 0.42], retornos_base_p=base_p,
        retornos_vivos_q=base_p[:8], mfe_vivos=[2.4, 2.1, 2.8, 1.9, 2.6, 2.3],
        retornos_activo_m15=cesta_alcista["USDJPY#"], retornos_cesta_jpy=cesta_alcista,
        edad_tick_seg=0.9, latencia_ciclo_ms=32.0
    )
    assert dec.autorizada is True

    sobol_res = auditar_sobol_qmc([0.22, -0.11, 0.19, 0.31, -0.11, 0.25, -0.10, 0.28], n_potencia_2=12, horizonte_trades=55)
    assert sobol_res["rutas_sobol"] == 4096
    print(f" -> FABRICA v4.2 COMPLETA (13 LADRILLOS): {dec.diagnostico}")
    print(f" -> SOBOL QMC (4,096 rutas): Ruina={sobol_res['prob_ruina']}% | RescatePrincipal={sobol_res['prob_rescate_principal']}% | Meta20x={sobol_res['prob_meta_20x']}%")

if __name__ == "__main__":
    test_cierre_fabrica_v42_y_sobol_qmc()
    print("LADRILLO 13 CERTIFICADO: FABRICA CUANTITATIVA v4.2 (13/13 MODULOS) + SOBOL QMC APROBADOS.")
