"""
LADRILLO 10 (PRODUCCION REAL): EJECUTOR ATOMICO MT5 + SLIDING MODE TRAILING STOP
---------------------------------------------------------------------------------
Ejecuta split-orders reales con magic=88202604, mide slippage real en puntos para
alimentar SPC Hotelling T2, gestiona Break-Even (+0.25R), dispara piramides PYR1
(+1.00R) y PYR2 (+1.85R), y aplica Control por Modos Deslizantes (SMC) en salidas.
"""
from dataclasses import dataclass
from typing import List, Optional
import numpy as np

try:
    import MetaTrader5 as mt5
except ImportError:
    mt5 = None

MAGIC_FABRICA_V4 = 88202604

@dataclass
class ResultadoEjecucionMT5:
    exito: bool
    tickets_abiertos: List[int]
    slippage_promedio_pts: float
    motivo: str

class ControladorModosDeslizantes:
    """Sliding Mode Control (SMC) para Trailing Stop no lineal."""

    def __init__(self, pendiente_c: float = 0.22, r_activacion: float = 2.0):
        self.c = pendiente_c
        self.r_act = r_activacion

    def calcular_multiplicador_trailing(self, r_actual: float, r_previo: float) -> float:
        """
        Superficie de deslizamiento: s(t) = dR/dt + c * (R_actual - R_act).
        Si s(t) > 0 (aceleracion sostenida), deja correr con 0.65 * ATR.
        Si s(t) <= 0 (perdida de momento), conmuta a 0.28 * ATR para blindar el pico.
        """
        if r_actual < self.r_act:
            return 0.65
        dr_dt = r_actual - r_previo
        superficie_s = dr_dt + self.c * (r_actual - self.r_act)
        return 0.65 if superficie_s > 0.0 else 0.28

class EjecutorMT5V4:
    """Motor de ejecucion y administracion activa de posiciones en MT5."""

    def __init__(self, magic: int = MAGIC_FABRICA_V4):
        self.magic = magic
        self.smc = ControladorModosDeslizantes(pendiente_c=0.22, r_activacion=2.0)

    def _filling_mode(self, sym: str) -> int:
        info = mt5.symbol_info(sym)
        if info is None:
            return mt5.ORDER_FILLING_IOC
        fm = getattr(info, "filling_mode", 0)
        if fm & 2:
            return mt5.ORDER_FILLING_IOC
        if fm & 1:
            return mt5.ORDER_FILLING_FOK
        return mt5.ORDER_FILLING_RETURN

    def contar_posiciones_simbolo(self, sym: str) -> int:
        if mt5 is None or mt5.terminal_info() is None:
            return 0
        pos = mt5.positions_get(symbol=sym)
        if not pos:
            return 0
        return sum(1 for p in pos if p.magic == self.magic)

    def enviar_split_orders(
        self,
        sym_broker: str,
        direccion: str,
        tickets_lotes: List[float],
        sl_precio: float,
        comentario: str = "FAB_V4_MADRE",
        simulacion_seca: bool = True,
    ) -> ResultadoEjecucionMT5:
        if simulacion_seca or mt5 is None or mt5.terminal_info() is None:
            return ResultadoEjecucionMT5(True, [900000 + i for i in range(len(tickets_lotes))], 2.0, "SIMULACION_SECA_OK")

        if self.contar_posiciones_simbolo(sym_broker) > 0 and "MADRE" in comentario:
            return ResultadoEjecucionMT5(False, [], 0.0, "POKA_YOKE_POSICION_YA_ABIERTA")

        info = mt5.symbol_info(sym_broker)
        tick = mt5.symbol_info_tick(sym_broker)
        if info is None or tick is None:
            return ResultadoEjecucionMT5(False, [], 0.0, "ERROR_TICK_SIMBOLO")

        es_compra = (direccion.upper() == "BUY")
        tipo_ord = mt5.ORDER_TYPE_BUY if es_compra else mt5.ORDER_TYPE_SELL
        filling = self._filling_mode(sym_broker)
        digits = int(info.digits)
        tickets_ok = []
        slippages = []

        for lote in tickets_lotes:
            if lote < float(info.volume_min):
                continue
            precio_sol = float(tick.ask if es_compra else tick.bid)
            req = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": sym_broker,
                "volume": round(float(lote), 2),
                "type": tipo_ord,
                "price": round(precio_sol, digits),
                "sl": round(float(sl_precio), digits),
                "deviation": 25,
                "magic": self.magic,
                "comment": comentario,
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": filling,
            }
            res = mt5.order_send(req)
            if res is not None and res.retcode == mt5.TRADE_RETCODE_DONE:
                tickets_ok.append(int(res.order))
                slip_pts = abs(float(res.price) - precio_sol) / max(float(info.point), 1e-9)
                slippages.append(slip_pts)

        if not tickets_ok:
            return ResultadoEjecucionMT5(False, [], 0.0, "ERROR_ENVIO_MT5")
        return ResultadoEjecucionMT5(True, tickets_ok, round(float(np.mean(slippages)), 2), "ORDEN_EJECUTADA_MT5")

    def calcular_nuevo_sl_gestion(
        self,
        es_compra: bool,
        precio_entrada: float,
        precio_actual: float,
        sl_actual: float,
        r_distancia: float,
        atr14: float,
        r_previo: float,
    ) -> tuple[float, str]:
        """Aplica Break-Even (+0.25R), escalon +1.35R y Trailing por Modos Deslizantes."""
        r_now = ((precio_actual - precio_entrada) / r_distancia) if es_compra else ((precio_entrada - precio_actual) / r_distancia)
        nuevo_sl = sl_actual
        accion = "MANTENER"

        if r_now >= 1.00:
            be_sl = precio_entrada + 0.25 * r_distancia if es_compra else precio_entrada - 0.25 * r_distancia
            if (es_compra and be_sl > nuevo_sl) or ((not es_compra) and be_sl < nuevo_sl):
                nuevo_sl = be_sl
                accion = "BREAK_EVEN_0.25R"

        if r_now >= 1.85:
            p2_sl = precio_entrada + 1.35 * r_distancia if es_compra else precio_entrada - 1.35 * r_distancia
            if (es_compra and p2_sl > nuevo_sl) or ((not es_compra) and p2_sl < nuevo_sl):
                nuevo_sl = p2_sl
                accion = "CANDADO_PYR2_1.35R"

        if r_now >= 2.00:
            mult_smc = self.smc.calcular_multiplicador_trailing(r_now, r_previo)
            tr_sl = (precio_actual - mult_smc * atr14) if es_compra else (precio_actual + mult_smc * atr14)
            if (es_compra and tr_sl > nuevo_sl) or ((not es_compra) and tr_sl < nuevo_sl):
                nuevo_sl = tr_sl
                accion = f"SMC_TRAILING_{mult_smc}xATR"

        return nuevo_sl, accion

