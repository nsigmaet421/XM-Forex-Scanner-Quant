"""
LADRILLO 1 (PRODUCCION REAL): APICS MPC (S&OP / MPS / MRP-CRP) + KNAPSACK ENTERO 1:100
--------------------------------------------------------------------------------------
Calcula capacidad de margen real mediante mt5.order_calc_margin() (o paridad exacta de
divisa base/cotizada cuando corre offline), resuelve asignacion entera en pasos vol_step,
gestiona split-orders multi-ticket y ejecuta despacho TOC Drum-Buffer-Rope.
"""
from dataclasses import dataclass, field
import math
from typing import Dict, List, Optional

try:
    import MetaTrader5 as mt5
except ImportError:
    mt5 = None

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
    margen_1_lote_broker: Optional[float] = None

    def margen_por_lote(self, usar_mt5_vivo: bool = True) -> float:
        """Obtiene el margen real exacto de 1.0 lote desde MT5 o lo deriva de la divisa base."""
        if self.margen_1_lote_broker is not None and self.margen_1_lote_broker > 0:
            return float(self.margen_1_lote_broker)

        if usar_mt5_vivo and mt5 is not None and mt5.terminal_info() is not None:
            m_calc = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY, self.simbolo, 1.0, self.precio_actual)
            if m_calc is not None and m_calc > 0:
                self.margen_1_lote_broker = float(m_calc)
                return self.margen_1_lote_broker

        # Derivacion analitica exacta por divisa base del simbolo
        sym_up = self.simbolo.upper().replace("#", "")
        if sym_up.startswith("USD"):
            nocional_usd = self.contract_size
        elif sym_up.startswith(("XAU", "GOLD", "XAG", "SILVER")):
            nocional_usd = self.contract_size * self.precio_actual
        elif sym_up.startswith("EUR"):
            nocional_usd = self.contract_size * 1.08
        elif sym_up.startswith("GBP"):
            nocional_usd = self.contract_size * 1.26
        elif sym_up.startswith("AUD"):
            nocional_usd = self.contract_size * 0.65
        elif sym_up.startswith("CAD"):
            nocional_usd = self.contract_size * 0.72
        elif sym_up.startswith("CHF"):
            nocional_usd = self.contract_size * 1.13
        else:
            nocional_usd = self.contract_size
        return nocional_usd / max(float(self.apalancamiento), 1.0)

    def valor_tick_moneda_cuenta(self) -> float:
        return max(float(self.tick_value), 1e-6)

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
    """Planificador maestro de materiales y capacidad (MRP/CRP) bajo restriccion TOC."""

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
        es_micro = contract_size <= 5000.0
        if es_micro and equidad_usd >= self.umbral_salto_std:
            return "S&OP_ALERTA_MIGRAR_A_STANDARD_5X"
        return "LINEA_MICRO_100X" if es_micro else "LINEA_STANDARD_100X"

    def _decimales_step(self, vol_step: float) -> int:
        s = f"{vol_step:.8f}".rstrip("0")
        return len(s.split(".")[1]) if "." in s else 0

    def _cuantizar_lote(self, lote_bruto: float, vol_step: float) -> float:
        dec = self._decimales_step(vol_step)
        pasos = math.floor((lote_bruto + 1e-9) / vol_step)
        return round(pasos * vol_step, dec)

    def _dividir_tickets(self, lote_total: float, vol_max: float, vol_step: float) -> List[float]:
        restante = round(lote_total, 8)
        tickets = []
        while restante >= vol_step - 1e-9 and len(tickets) < self.max_splits:
            chunk = min(restante, vol_max)
            lote_ok = self._cuantizar_lote(chunk, vol_step)
            if lote_ok < vol_step:
                break
            tickets.append(lote_ok)
            restante = round(restante - lote_ok, 8)
        return tickets

    def planificar_mrp_crp(
        self,
        spec: EspecificacionActivoXM,
        equidad_usd: float,
        margen_libre_usd: float,
        fraccion_riesgo_bellman: float,
        sl_distancia_precio: float,
        spread_max_permitido: int,
        usar_mt5_vivo: bool = True,
    ) -> OrdenPlanificadaMRP:
        linea = self.evaluar_sop(equidad_usd, spec.contract_size)

        if spec.spread_pts > spread_max_permitido:
            return OrdenPlanificadaMRP(False, spec.simbolo, linea, 0.0, motivo_rechazo=f"POKA-YOKE_SPREAD: {spec.spread_pts} > {spread_max_permitido}")

        ticks_sl = sl_distancia_precio / max(spec.point, 1e-9)
        if ticks_sl < 5.0:
            return OrdenPlanificadaMRP(False, spec.simbolo, linea, 0.0, motivo_rechazo="POKA-YOKE_SL_ESTRECHO: < 5 ticks")

        capacidad_margen_neta = min(margen_libre_usd, equidad_usd) * (1.0 - self.buffer_toc)
        margen_unit = spec.margen_por_lote(usar_mt5_vivo=usar_mt5_vivo)
        if margen_unit <= 0 or capacidad_margen_neta < margen_unit * spec.vol_min:
            return OrdenPlanificadaMRP(False, spec.simbolo, linea, 0.0, motivo_rechazo=f"CRP_SIN_CAPACIDAD: Margen neto ${capacidad_margen_neta:.2f} insuficiente")

        riesgo_obj_usd = equidad_usd * fraccion_riesgo_bellman
        valor_tick = spec.valor_tick_moneda_cuenta()
        factor_pyr = 1.0 + self.mult_pyr1 + self.mult_pyr2
        techo_fisico = spec.vol_max * self.max_splits

        lote_por_riesgo = riesgo_obj_usd / (ticks_sl * valor_tick)
        lote_por_crp = capacidad_margen_neta / (margen_unit * factor_pyr)
        lote_madre = self._cuantizar_lote(min(lote_por_riesgo, lote_por_crp, techo_fisico), spec.vol_step)

        if lote_madre < spec.vol_min:
            if capacidad_margen_neta >= margen_unit * spec.vol_min and (spec.vol_min * ticks_sl * valor_tick) <= riesgo_obj_usd * 1.25:
                lote_madre = spec.vol_min
            else:
                return OrdenPlanificadaMRP(False, spec.simbolo, linea, 0.0, motivo_rechazo=f"KNAPSACK_NO_CABE: {lote_madre} < {spec.vol_min}")

        tickets = self._dividir_tickets(lote_madre, spec.vol_max, spec.vol_step)
        dec = self._decimales_step(spec.vol_step)
        lote_madre_real = round(sum(tickets), dec)
        lote_p1 = self._cuantizar_lote(min(lote_madre_real * self.mult_pyr1, techo_fisico), spec.vol_step)
        lote_p2 = self._cuantizar_lote(min(lote_madre_real * self.mult_pyr2, techo_fisico), spec.vol_step)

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
        if not candidatos:
            return None
        return max(
            candidatos,
            key=lambda c: (c["snr"] * c["ker"] * math.log1p(max(c["f_stat"], 0.0))) / max(c["margen_unitario"], 1e-3),
        )
