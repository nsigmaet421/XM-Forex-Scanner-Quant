"""
LADRILLO 12 (PRODUCCION REAL): SOVIET GUARD (OTK METROLOGIA + SHIRYAEV-ROBERTS
+ CONJUNTO VIABLE KRASOVSKII + BALANCE MATERIAL GOSPLAN / SPU)
------------------------------------------------------------------------------
Aduana de control previo (Gate 0) para Fabrica Cuantitativa v4.2:
  1. OTK & Fiabilidad Metrologica: audita antiguedad del tick, continuidad de velas
     M15 y salud del instrumento antes de permitir calculo estadistico.
  2. Detector Secuencial de Desorden (Shiryaev-Roberts): R_n = (1 + R_{n-1}) * Lambda_n,
     detecta cambio de regimen con retardo esperado minimo.
  3. Conjunto Viable de Krasovskii: garantiza que el peor choque acotado (-2.2R + slip)
     mantiene la cuenta dentro del conjunto recuperable (W_peor >= W_suelo).
  4. Balance Material (Gosplan) + Red SPU: libro mayor cerrado de exposicion neta por
     divisa (JPY) y control de latencia critica (< 1500 ms).
"""
from dataclasses import dataclass
import math
from typing import Dict, List, Optional
import numpy as np

@dataclass
class DiagnosticoSovietGuard:
    otk_aprobado: bool
    estadistico_sr: float
    desorden_detectado: bool
    viabilidad_krasovskii_ok: bool
    lote_max_krasovskii: float
    balance_jpy_usado: float
    latencia_spu_ms: float
    factor_ajuste_sr: float
    autorizado: bool
    motivo: str

class SovietGuardIndustrial:
    """Controlador normativo, secuencial y de viabilidad ante peor choque."""

    def __init__(
        self,
        umbral_sr_alerta: float = 18.0,
        umbral_sr_bloqueo: float = 65.0,
        suelo_viabilidad_usd: float = 45.0,
        peor_choque_r: float = 2.25,
        max_latencia_spu_ms: float = 1500.0,
        cuota_max_jpy_pct: float = 0.25,
    ):
        self.umbral_sr_alerta = umbral_sr_alerta
        self.umbral_sr_bloqueo = umbral_sr_bloqueo
        self.suelo_usd = suelo_viabilidad_usd
        self.peor_choque_r = peor_choque_r
        self.max_latencia_ms = max_latencia_spu_ms
        self.cuota_max_jpy = cuota_max_jpy_pct

    def auditar_otk_metrologia(
        self,
        edad_tick_seg: float,
        deltas_velas_seg: List[int],
        spread_pts: int,
        spread_max_pts: int,
    ) -> tuple[bool, str]:
        """OTK desacoplado: verifica calibracion temporal y continuidad del flujo de datos."""
        if edad_tick_seg > 15.0:
            return False, f"OTK_TICK_OBSOLETO: {edad_tick_seg:.1f}s > 15s"
        if spread_pts <= 0 or spread_pts > spread_max_pts:
            return False, f"OTK_SPREAD_FUERA_NORMA: {spread_pts} pts"
        if len(deltas_velas_seg) >= 3:
            # En sesion activa M15 (900s), detecta huecos de barras faltantes (> 2700s sin salto fin de semana)
            huecos = sum(1 for d in deltas_velas_seg[-5:] if 900 < d <= 7200)
            if huecos >= 2:
                return False, f"OTK_HUECO_BARRAS_M15: {huecos} velas perdidas"
        return True, "OTK_CALIBRACION_OK"

    def calcular_shiryaev_roberts(
        self,
        retornos_r: List[float],
        mu_0: float = 1.15,
        mu_1: float = -0.45,
        sigma: float = 2.20,
    ) -> tuple[float, bool, float]:
        """
        Estadistico recursivo de Shiryaev-Roberts:
          R_n = (1 + R_{n-1}) * exp(((mu_1 - mu_0) / sigma^2) * (r_n - (mu_0 + mu_1)/2))
        Minimiza el tiempo medio de deteccion (ARL_1) ante cambio de regimen.
        """
        r_sr = 0.0
        var_s = max(sigma ** 2, 0.25)
        punto_medio = 0.5 * (mu_0 + mu_1)
        coef = (mu_1 - mu_0) / var_s

        for r_n in retornos_r[-25:]:
            exponent = max(-10.0, min(10.0, coef * (float(r_n) - punto_medio)))
            lambda_n = math.exp(exponent)
            r_sr = (1.0 + r_sr) * lambda_n
            r_sr = min(r_sr, 1e6)

        if r_sr >= self.umbral_sr_bloqueo:
            return round(r_sr, 2), True, 0.0
        if r_sr >= self.umbral_sr_alerta:
            return round(r_sr, 2), True, 0.50
        return round(r_sr, 2), False, 1.00

    def calcular_viabilidad_krasovskii(
        self,
        equidad_usd: float,
        riesgo_monetario_propuesto_usd: float,
        ticks_sl: float,
        valor_tick_usd: float,
        vol_step: float = 0.01,
    ) -> tuple[bool, float]:
        """
        Conjunto Viable de Krasovskii:
          W_peor = W_t - Riesgo_t * peor_choque_r >= W_suelo
        Garantiza que incluso bajo un gap/slippage extremo (-2.25R) la cuenta siga viva.
        """
        colchon_viable = max(0.0, equidad_usd - self.suelo_usd)
        riesgo_max_viable = colchon_viable / max(self.peor_choque_r, 1.0)
        denom = max(ticks_sl * valor_tick_usd, 1e-9)
        lote_max_viable = math.floor((riesgo_max_viable / denom) / vol_step) * vol_step
        lote_max_viable = round(max(0.0, lote_max_viable), 4)
        es_viable = (riesgo_monetario_propuesto_usd <= riesgo_max_viable + 1e-6) and (lote_max_viable >= vol_step)
        return es_viable, lote_max_viable

    def evaluar_guardia(
        self,
        equidad_usd: float,
        riesgo_propuesto_usd: float,
        ticks_sl: float,
        valor_tick_usd: float,
        retornos_vivos_r: List[float],
        edad_tick_seg: float = 1.0,
        deltas_velas_seg: Optional[List[int]] = None,
        spread_pts: int = 15,
        spread_max_pts: int = 25,
        exposicion_jpy_actual_usd: float = 0.0,
        latencia_ciclo_ms: float = 45.0,
    ) -> DiagnosticoSovietGuard:
        # 1. Red SPU: abortar si la latencia de red excedio la ventana valida
        if latencia_ciclo_ms > self.max_latencia_ms:
            return DiagnosticoSovietGuard(
                False, 0.0, False, False, 0.0, exposicion_jpy_actual_usd, latencia_ciclo_ms, 0.0,
                False, f"SPU_LATENCIA_CRITICA: {latencia_ciclo_ms:.0f}ms > {self.max_latencia_ms:.0f}ms"
            )

        # 2. OTK Metrologia
        otk_ok, msg_otk = self.auditar_otk_metrologia(edad_tick_seg, deltas_velas_seg or [], spread_pts, spread_max_pts)
        if not otk_ok:
            return DiagnosticoSovietGuard(
                False, 0.0, False, False, 0.0, exposicion_jpy_actual_usd, latencia_ciclo_ms, 0.0,
                False, msg_otk
            )

        # 3. Balance Material Gosplan (cuota maxima agregada de riesgo en JPY)
        carga_total_jpy = (exposicion_jpy_actual_usd + riesgo_propuesto_usd) / max(equidad_usd, 1e-6)
        if carga_total_jpy > self.cuota_max_jpy + 1e-6:
            return DiagnosticoSovietGuard(
                True, 0.0, False, False, 0.0, round(carga_total_jpy, 3), latencia_ciclo_ms, 0.0,
                False, f"GOSPLAN_BALANCE_JPY_EXCEDIDO: {carga_total_jpy*100:.1f}% > {self.cuota_max_jpy*100:.0f}%"
            )

        # 4. Shiryaev-Roberts (deteccion secuencial de desorden)
        r_sr, desorden, factor_sr = self.calcular_shiryaev_roberts(retornos_vivos_r)
        if factor_sr == 0.0:
            return DiagnosticoSovietGuard(
                True, r_sr, True, False, 0.0, round(carga_total_jpy, 3), latencia_ciclo_ms, 0.0,
                False, f"SHIRYAEV_ROBERTS_DESORDEN_CRITICO: R_n={r_sr} >= {self.umbral_sr_bloqueo}"
            )

        # 5. Conjunto Viable de Krasovskii
        viable, lote_max_k = self.calcular_viabilidad_krasovskii(
            equidad_usd, riesgo_propuesto_usd * factor_sr, ticks_sl, valor_tick_usd
        )
        if not viable:
            return DiagnosticoSovietGuard(
                True, r_sr, desorden, False, lote_max_k, round(carga_total_jpy, 3), latencia_ciclo_ms, factor_sr,
                False, f"KRASOVSKII_FUERA_CONJUNTO_VIABLE (LoteMax={lote_max_k})"
            )

        return DiagnosticoSovietGuard(
            otk_aprobado=True,
            estadistico_sr=r_sr,
            desorden_detectado=desorden,
            viabilidad_krasovskii_ok=True,
            lote_max_krasovskii=lote_max_k,
            balance_jpy_usado=round(carga_total_jpy, 3),
            latencia_spu_ms=latencia_ciclo_ms,
            factor_ajuste_sr=factor_sr,
            autorizado=True,
            motivo=f"SOVIET_GUARD_OK (SR={r_sr} | FactorSR={factor_sr} | LoteMaxKrasovskii={lote_max_k})",
        )

