"""
LADRILLO 11 (ENSAMBLAJE FINAL v4.1): ORQUESTADOR INTEGRAL DE 10 LADRILLOS REALES
---------------------------------------------------------------------------------
Integra en linea de produccion continua los 10 motores industriales certificados:
  1. APICS MPC (S&OP / MRP-CRP Knapsack 1:100 / 1:1000) + TOC Drum-Buffer-Rope
  2. EVT-GPD + Regresion Cuantilica Exacta LP (tau=0.90)
  3. Proceso de Hawkes Multivariado 3x3 (MLE Ogata)
  4. SPC Multivariado (T2 Hotelling + 8 Reglas Nelson + CUSUM FIR + D_KL + Cpm)
  5. Bellman MDP (250 estados) + SSP + Cross-Docking 2.5x
  6. Test F de Fisher + Concordancia M15/H1 + Filtro KER
  7. Escudo Sistemico JPY (SVD Canasta 5 pares + Saltos BNS + Marchenko-Pastur)
  8. Ejecutor Atomico MT5 + Sliding Mode Control (SMC Trailing Stop)
"""
from dataclasses import dataclass
from typing import Dict, List, Optional
import numpy as np

from xm_forex.industrial_v4.apics_knapsack import EspecificacionActivoXM, OrdenPlanificadaMRP, OrquestadorAPICS
from xm_forex.industrial_v4.evt_quantile_sl import CalibracionEVTActivo, MotorEVTQuantile
from xm_forex.industrial_v4.hawkes_multivariado import MotorHawkesMultivariado
from xm_forex.industrial_v4.spc_hotelling_nelson import ControladorSPCMultivariado
from xm_forex.industrial_v4.bellman_ssp import SolucionadorBellmanSSP
from xm_forex.industrial_v4.escudo_sistemico_jpy import EscudoSistemicoJPY

CLASE_AX_CONFIG = {
    "USDJPY#": {"spread_max_pts": 22},
    "CADJPY#": {"spread_max_pts": 42},
    "GBPJPY#": {"spread_max_pts": 38},
}

@dataclass
class DecisionFabricaV4:
    autorizada: bool
    simbolo: str
    direccion: str
    orden_mrp: Optional[OrdenPlanificadaMRP]
    sl_distancia_precio: float
    fraccion_final_riesgo: float
    trades_ssp_20x: float
    accion_boveda: str
    diagnostico: str

class FabricaCuantitativaV4:
    """Planta de manufactura cuantitativa v4.1 con los 10 ladrillos reales acoplados."""

    def __init__(self, capital_inicial_usd: float = 150.0, meta_20x_usd: float = 3000.0):
        self.apics = OrquestadorAPICS(buffer_toc_margen=0.30, mult_pyr1=1.80, mult_pyr2=0.90)
        self.evt = MotorEVTQuantile(tau_sl=0.90, umbral_pot_q=0.80)
        self.hawkes = MotorHawkesMultivariado()
        self.spc = ControladorSPCMultivariado()
        self.bellman = SolucionadorBellmanSSP(capital_inicial_usd=capital_inicial_usd, meta_20x_usd=meta_20x_usd, n_estados=250)
        self.escudo_jpy = EscudoSistemicoJPY(umbral_salto_bns=0.42, consenso_min_cesta=0.60)

        self.hawkes.cargar_calibracion()
        self.spc.cargar_linea_base()
        self.bellman.cargar_politica()
        self.calibs_evt: Dict[str, CalibracionEVTActivo] = {}
        for sym in CLASE_AX_CONFIG:
            c = self.evt.cargar_calibracion(sym)
            if c is not None:
                self.calibs_evt[sym] = c

    def evaluar_senal_v4(
        self,
        spec: EspecificacionActivoXM,
        direccion: str,
        equidad_viva_usd: float,
        margen_libre_usd: float,
        boveda_usd: float,
        principal_rescatado: bool,
        atr14: float,
        ker_actual: float,
        vol_rel_actual: float,
        f_stat_actual: float,
        concordancia_h1: bool,
        t_actual_min: float,
        historial_spikes_min: Dict[str, List[float]],
        obs_ejecucion_reciente: List[float],
        retornos_base_p: List[float],
        retornos_vivos_q: List[float],
        mfe_vivos: List[float],
        retornos_activo_m15: Optional[np.ndarray] = None,
        retornos_cesta_jpy: Optional[Dict[str, np.ndarray]] = None,
    ) -> DecisionFabricaV4:
        sym = spec.simbolo
        if sym not in CLASE_AX_CONFIG:
            return DecisionFabricaV4(False, sym, direccion, None, 0.0, 0.0, 999.0, "RECHAZO_ABC", "Fuera de Clase AX")
        if f_stat_actual < 1.75 or not concordancia_h1 or ker_actual < 0.28:
            return DecisionFabricaV4(False, sym, direccion, None, 0.0, 0.0, 999.0, "FILTRO_SENAL", f"F={f_stat_actual:.2f} | H1={concordancia_h1} | KER={ker_actual:.2f}")

        # 1. Escudo Sistemico JPY (SVD Canasta 5 pares + Saltos BNS + Espectro Marchenko-Pastur)
        factor_mp = 1.0
        tag_escudo = "N/A"
        if retornos_activo_m15 is not None and retornos_cesta_jpy is not None:
            diag_esc = self.escudo_jpy.auditar_escudo(sym, direccion, retornos_activo_m15, retornos_cesta_jpy)
            if not diag_esc.autorizado:
                return DecisionFabricaV4(False, sym, direccion, None, 0.0, 0.0, 999.0, "BLOQUEO_ESCUDO_JPY", diag_esc.motivo)
            factor_mp = diag_esc.factor_concentracion_mp
            tag_escudo = f"SVD={diag_esc.consenso_cesta_jpy*100:.0f}%/MP={factor_mp}"

        # 2. SPC Multivariado (Hotelling T2 + 8 Reglas Nelson + CUSUM FIR + D_KL + Cpm)
        diag_spc = self.spc.auditar_proceso(obs_ejecucion_reciente, retornos_base_p, retornos_vivos_q, mfe_vivos)
        if diag_spc.parada_andon:
            return DecisionFabricaV4(False, sym, direccion, None, 0.0, 0.0, 999.0, "ANDON_SPC", f"ANDON: T2={diag_spc.t2_hotelling} | Cpm={diag_spc.cpm_taguchi}")

        # 3. Hawkes Multivariado 3x3 (Contagio Cruzado JPY)
        st_hk = self.hawkes.evaluar_intensidad(sym, t_actual_min, historial_spikes_min)
        if st_hk.bloqueo_cascada:
            return DecisionFabricaV4(False, sym, direccion, None, 0.0, 0.0, 999.0, "BLOQUEO_HAWKES", f"CASCADA_JPY: {st_hk.ratio_excitacion}x")

        # 4. EVT-GPD + Regresion Cuantilica LP (tau=0.90)
        cal_evt = self.calibs_evt.get(sym)
        if cal_evt is not None:
            mult_sl = self.evt.predecir_mult_sl(cal_evt, ker_actual, vol_rel_actual)
            castigo_cola = cal_evt.factor_castigo_cola
        else:
            mult_sl, castigo_cola = 1.65, 1.15
        sl_dist = atr14 * mult_sl

        # 5. Bellman MDP (250 estados) + SSP + Cross-Docking
        dec_b = self.bellman.consultar_politica(equidad_viva_usd, boveda_usd, principal_rescatado)
        f_final = (dec_b.fraccion_optima_pi * diag_spc.factor_ajuste_riesgo * st_hk.factor_amortiguacion * factor_mp) / castigo_cola
        f_final = round(max(0.03, min(f_final, 0.25)), 4)

        # 6. APICS MRP/CRP (Mochila Entera + Split-Order)
        sp_max = CLASE_AX_CONFIG[sym]["spread_max_pts"]
        orden = self.apics.planificar_mrp_crp(spec, equidad_viva_usd, margen_libre_usd, f_final, sl_dist, sp_max)
        if not orden.autorizada:
            return DecisionFabricaV4(False, sym, direccion, orden, sl_dist, f_final, dec_b.trades_esperados_a_20x, dec_b.accion_cross_docking, orden.motivo_rechazo)

        msg = f"OK | pi*={dec_b.fraccion_optima_pi*100:.1f}%->Final={f_final*100:.1f}% | SL_LP={mult_sl}xATR | Escudo={tag_escudo} | T2={diag_spc.t2_hotelling}"
        return DecisionFabricaV4(True, sym, direccion, orden, sl_dist, f_final, dec_b.trades_esperados_a_20x, dec_b.accion_cross_docking, msg)
