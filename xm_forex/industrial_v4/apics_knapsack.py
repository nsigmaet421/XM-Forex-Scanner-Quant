"""
SPRINT 1: APICS MPC + MOCHILA ENTERA DE MARGEN (KNAPSACK 1:100) + TOC DRUM-BUFFER-ROPE
-------------------------------------------------------------------------------------
Modulo de planificacion de capacidad y materiales (MRP/CRP) para ejecucion real en XM.
"""
from dataclasses import dataclass, field
import math
from typing import Dict, List, Optional

@dataclass
class EspecificacionActivoXM:
    simbolo: str
    precio_actual: float
    point: float
    tick_value: float
    contract_size: float
    vol_min: float
    vol_max: float
    vol_step: float
    spread_pts: int
    apalancamiento: int = 100

    def margen_por_lote(self) -> float:
        valor_nocional_usd = self.contract_size if self.simbolo.startswith('USD') else (self.contract_size * self.precio_actual if self.simbolo.startswith(('GOLD','SILVER')) else (self.contract_size * 1.26 if self.simbolo.startswith('GBP') else (self.contract_size * 1.08 if self.simbolo.startswith('EUR') else self.contract_size)))
        return valor_nocional_usd / max(float(self.apalancamiento), 1.0)

    def valor_tick_moneda_cuenta(self) -> float:
        return max(self.tick_value, 1e-6)

@dataclass
class OrdenPlanificadaMRP:
    autorizada: bool
    simbolo: str
    linea_sop: str
    lote_madre_total: float
    tickets_split: List[float] = field(default_factory=list)
    lote_pyr1: float = 0.0
    lote_pyr2: float = 0.0
    riesgo_monetario_real: float = 0.0
    margen_madre_usd: float = 0.0
    margen_total_con_pyr_usd: float = 0.0
    ratio_uso_margen: float = 0.0
    motivo_rechazo: str = ""

class OrquestadorAPICS:
    """Gobierna S&OP (Micro vs Standard), MRP/CRP (Knapsack 1:100) y TOC Drum-Buffer-Rope."""

    def __init__(
        self,
        buffer_toc_margen: float = 0.30,
        mult_pyr1: float = 1.80,
        mult_pyr2: float = 0.90,
        max_splits_ticket: int = 5,
        umbral_salto_standard_usd: float = 750.0,
    ):
        self.buffer_toc = buffer_toc_margen
        self.mult_pyr1 = mult_pyr1
        self.mult_pyr2 = mult_pyr2
        self.max_splits = max_splits_ticket
        self.umbral_salto_std = umbral_salto_standard_usd

    def evaluar_sop(self, equidad_usd: float, contract_size: float) -> str:
        """Nivel Estrategico S&OP: determina linea activa y alerta de migracion 5x."""
        es_micro = contract_size <= 5000.0
        if es_micro and equidad_usd >= self.umbral_salto_std:
            return "S&OP_ALERTA_MIGRAR_A_STANDARD_5X"
        return "LINEA_MICRO_100X" if es_micro else "LINEA_STANDARD_100X"

    def _dividir_tickets(self, lote_total: float, vol_max: float, vol_step: float) -> List[float]:
        """Divide un lote grande en sub-ordenes discretas <= vol_max (split-order)."""
        restante = round(lote_total, 6)
        tickets = []
        decimales = max(0, len(str(vol_step).split(".")[1])) if "." in str(vol_step) else 0
        while restante >= vol_step - 1e-9 and len(tickets) < self.max_splits:
            chunk = min(restante, vol_max)
            pasos = math.floor((chunk + 1e-9) / vol_step)
            lote_ok = round(pasos * vol_step, decimales)
            if lote_ok < vol_step:
                break
            tickets.append(lote_ok)
            restante = round(restante - lote_ok, 6)
        return tickets

    def planificar_mrp_crp(
        self,
        spec: EspecificacionActivoXM,
        equidad_usd: float,
        margen_libre_usd: float,
        fraccion_riesgo_bellman: float,
        sl_distancia_precio: float,
        spread_max_permitido: int,
    ) -> OrdenPlanificadaMRP:
        """Nivel Operativo MRP/CRP: resuelve mochila discreta exacta de riesgo y margen 1:100."""
        linea = self.evaluar_sop(equidad_usd, spec.contract_size)

        # Poka-Yoke de calidad de ejecucion (Spread)
        if spec.spread_pts > spread_max_permitido:
            return OrdenPlanificadaMRP(
                autorizada=False,
                simbolo=spec.simbolo,
                linea_sop=linea,
                lote_madre_total=0.0,
                motivo_rechazo=f"POKA-YOKE_SPREAD: {spec.spread_pts} > {spread_max_permitido} pts",
            )

        ticks_sl = sl_distancia_precio / max(spec.point, 1e-9)
        if ticks_sl < 5.0:
            return OrdenPlanificadaMRP(
                autorizada=False,
                simbolo=spec.simbolo,
                linea_sop=linea,
                lote_madre_total=0.0,
                motivo_rechazo="POKA-YOKE_SL_ESTRECHO: Distancia SL < 5 ticks",
            )

        # Capacidad neta disponible respetando el Buffer TOC intocable del 30%
        capacidad_margen_neta = min(margen_libre_usd, equidad_usd) * (1.0 - self.buffer_toc)
        margen_unit = spec.margen_por_lote()
        if margen_unit <= 0 or capacidad_margen_neta < margen_unit * spec.vol_min:
            return OrdenPlanificadaMRP(
                autorizada=False,
                simbolo=spec.simbolo,
                linea_sop=linea,
                lote_madre_total=0.0,
                motivo_rechazo=f"CRP_SIN_CAPACIDAD: Margen libre neto ${capacidad_margen_neta:.2f} insuficiente",
            )

        # Busqueda discreta exacta sobre pasos k * vol_step (Knapsack Entero 1D)
        riesgo_obj_usd = equidad_usd * fraccion_riesgo_bellman
        valor_tick = spec.valor_tick_moneda_cuenta()
        factor_exp_pyr = 1.0 + self.mult_pyr1 + self.mult_pyr2
        techo_fisico = spec.vol_max * self.max_splits

        lote_por_riesgo = riesgo_obj_usd / (ticks_sl * valor_tick)
        lote_por_crp = capacidad_margen_neta / (margen_unit * factor_exp_pyr)
        lote_continuo = min(lote_por_riesgo, lote_por_crp, techo_fisico)

        decimales = max(0, len(str(spec.vol_step).split(".")[1])) if "." in str(spec.vol_step) else 0
        pasos_opt = math.floor((lote_continuo + 1e-9) / spec.vol_step)
        lote_madre = round(pasos_opt * spec.vol_step, decimales)

        if lote_madre < spec.vol_min:
            # Verificar si al menos cabe el lote minimo sin piramidacion completa
            if capacidad_margen_neta >= margen_unit * spec.vol_min and (spec.vol_min * ticks_sl * valor_tick) <= riesgo_obj_usd * 1.25:
                lote_madre = spec.vol_min
            else:
                return OrdenPlanificadaMRP(
                    autorizada=False,
                    simbolo=spec.simbolo,
                    linea_sop=linea,
                    lote_madre_total=0.0,
                    motivo_rechazo=f"KNAPSACK_NO_CABE: Lote calc {lote_madre} < vol_min {spec.vol_min}",
                )

        tickets = self._dividir_tickets(lote_madre, spec.vol_max, spec.vol_step)
        lote_madre_real = round(sum(tickets), decimales)
        lote_p1 = round(math.floor(((min(lote_madre_real * self.mult_pyr1, techo_fisico)) + 1e-9) / spec.vol_step) * spec.vol_step, decimales)
        lote_p2 = round(math.floor(((min(lote_madre_real * self.mult_pyr2, techo_fisico)) + 1e-9) / spec.vol_step) * spec.vol_step, decimales)

        margen_madre = lote_madre_real * margen_unit
        margen_total = (lote_madre_real + lote_p1 + lote_p2) * margen_unit

        return OrdenPlanificadaMRP(
            autorizada=True,
            simbolo=spec.simbolo,
            linea_sop=linea,
            lote_madre_total=lote_madre_real,
            tickets_split=tickets,
            lote_pyr1=lote_p1,
            lote_pyr2=lote_p2,
            riesgo_monetario_real=round(lote_madre_real * ticks_sl * valor_tick, 2),
            margen_madre_usd=round(margen_madre, 2),
            margen_total_con_pyr_usd=round(margen_total, 2),
            ratio_uso_margen=round(margen_total / max(equidad_usd, 1e-6), 3),
        )

    def despachar_tambor_toc(self, candidatos: List[Dict]) -> Optional[Dict]:
        """
        TOC Drum-Buffer-Rope: Cuando varios activos Clase AX senalan simultaneamente,
        asigna el recurso cuello de botella (Margen) al de mayor Densidad de Valor.
        """
        if not candidatos:
            return None
        mejor = max(
            candidatos,
            key=lambda c: (c["snr"] * c["ker"] * math.log1p(max(c["f_stat"], 0.0))) / max(c["margen_unitario"], 1e-3),
        )
        return mejor



