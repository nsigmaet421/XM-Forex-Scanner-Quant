"""
SPRINT 6: ORQUESTADOR DE FABRICA CUANTITATIVA v4.0 (ENSAMBLAJE INTEGRAL)
------------------------------------------------------------------------
Integra en linea de produccion los 5 modulos industriales validados:
  1. EVT-GPD + Regresion Cuantilica (tau=0.90)
  2. Proceso de Hawkes Multivariado 3x3 (Contagio JPY)
  3. SPC Multivariado (T2 Hotelling + Nelson + CUSUM + D_KL + Cpk)
  4. Bellman MDP (200 estados) + SSP + Cross-Docking 2.5x
  5. APICS MPC (S&OP / MRP-CRP Knapsack 1:100) + TOC Drum-Buffer-Rope
"""
from dataclasses import dataclass
from typing import Dict, List, Optional
from xm_forex.industrial_v4.apics_knapsack import EspecificacionActivoXM, OrdenPlanificadaMRP, OrquestadorAPICS
from xm_forex.industrial_v4.evt_quantile_sl import MotorEVTQuantile
from xm_forex.industrial_v4.hawkes_multivariado import MotorHawkesMultivariado
from xm_forex.industrial_v4.spc_hotelling_nelson import ControladorSPCMultivariado
from xm_forex.industrial_v4.bellman_ssp import SolucionadorBellmanSSP

@dataclass
class DecisionFabricaV4:
    autorizada: bool
    simbolo: str
    orden_mrp: Optional[OrdenPlanificadaMRP]
    sl_cuantil_atr: float
    fraccion_final_riesgo: float
    trades_ssp_20x: float
    accion_boveda: str
    diagnostico: str

class FabricaCuantitativaV4:
    """Linea de manufactura cuantitativa de precision para XM Real Micro/Standard."""

    def __init__(self, capital_inicial_usd: float = 150.0, meta_20x_usd: float = 3000.0):
        self.apics = OrquestadorAPICS(buffer_toc_margen=0.30, mult_pyr1=1.80, mult_pyr2=0.90)
        self.evt = MotorEVTQuantile(tau_sl=0.90, umbral_pot_q=0.80)
        self.hawkes = MotorHawkesMultivariado()
        self.spc = ControladorSPCMultivariado()
        self.bellman = SolucionadorBellmanSSP(capital_inicial_usd=capital_inicial_usd, meta_20x_usd=meta_20x_usd, n_estados=200)
        self.bellman.resolver_bellman_y_ssp()

    def evaluar_oportunidad(
        self,
        spec: EspecificacionActivoXM,
        equidad_viva_usd: float,
        boveda_usd: float,
        principal_rescatado: bool,
        atr14: float,
        ker_actual: float,
        spread_max_pts: int,
        t_actual_min: float,
        historial_spikes_min: Dict[str, List[float]],
        obs_ejecucion_reciente: List[float],
        retornos_base_p: List[float],
        retornos_vivos_q: List[float],
        mfe_vivos: List[float],
        perdidas_abs_r: List[float],
        mae_ganadores_atr: List[float],
        ker_ganadores: List[float],
    ) -> DecisionFabricaV4:
        # 1. Sensor Calidad SPC Multivariado (Hotelling T2 + Nelson + CUSUM + D_KL + Cpk)
        diag_spc = self.spc.auditar_proceso(obs_ejecucion_reciente, retornos_base_p, retornos_vivos_q, mfe_vivos)
        if diag_spc.parada_andon:
            return DecisionFabricaV4(False, spec.simbolo, None, 1.4, 0.0, 999.0, "PAUSA_ANDON", f"ANDON_SPC: T2={diag_spc.t2_hotelling} | Cpk={diag_spc.cpk_proceso}")

        # 2. Sensor Contagio Cruzado JPY (Hawkes Multivariado 3x3)
        st_hawkes = self.hawkes.evaluar_intensidad(spec.simbolo, t_actual_min, historial_spikes_min)
        if st_hawkes.bloqueo_cascada:
            return DecisionFabricaV4(False, spec.simbolo, None, 1.4, 0.0, 999.0, "BLOQUEO_HAWKES", f"CASCADA_JPY: Lambda={st_hawkes.intensidad_lambda} ({st_hawkes.ratio_excitacion}x)")

        # 3. Teoria de Valores Extremos (EVT-GPD) + Regresion Cuantilica (SL tau=0.90)
        res_evt = self.evt.analizar_activo(spec.simbolo, perdidas_abs_r, mae_ganadores_atr, ker_ganadores, ker_actual)
        sl_distancia = atr14 * res_evt.mult_sl_cuantil_90

        # 4. Control Optimo Bellman MDP + SSP + Cross-Docking
        dec_bellman = self.bellman.consultar_politica(equidad_viva_usd, boveda_usd, principal_rescatado)
        f_ajustada = (dec_bellman.fraccion_optima_pi * diag_spc.factor_ajuste_riesgo * st_hawkes.factor_amortiguacion) / res_evt.factor_castigo_cola
        f_ajustada = round(max(0.03, min(f_ajustada, 0.25)), 4)

        # 5. Planificacion Discreta APICS MRP/CRP (Mochila 1:100 + Split-Order)
        orden = self.apics.planificar_mrp_crp(spec, equidad_viva_usd, equidad_viva_usd, f_ajustada, sl_distancia, spread_max_pts)
        if not orden.autorizada:
            return DecisionFabricaV4(False, spec.simbolo, orden, res_evt.mult_sl_cuantil_90, f_ajustada, dec_bellman.trades_esperados_a_20x, dec_bellman.accion_cross_docking, orden.motivo_rechazo)

        resumen = f"OK | Bellman={dec_bellman.fraccion_optima_pi*100:.1f}%->Final={f_ajustada*100:.1f}% | SL_Q90={res_evt.mult_sl_cuantil_90}xATR | Hawkes={st_hawkes.ratio_excitacion}x | T2={diag_spc.t2_hotelling}"
        return DecisionFabricaV4(True, spec.simbolo, orden, res_evt.mult_sl_cuantil_90, f_ajustada, dec_bellman.trades_esperados_a_20x, dec_bellman.accion_cross_docking, resumen)
