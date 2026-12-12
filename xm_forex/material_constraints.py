"""
Restricciones Materiales de Ejecucion y Dimensionamiento (XM Global MT5).
Implementa:
  - Peaje de spread en tiempo real (bloquea ejecucion si spread > umbral)
  - Sizing acotado por limites materiales: min(riesgo_objetivo, margen_libre, cap_drawdown)
  - Deteccion nativa de filling_mode (FOK/IOC) y contract_size (1,000 Micro vs 100,000 Standard)
"""
from typing import Optional, Tuple
import numpy as np

def evaluar_peaje_spread(ask: float, bid: float, pip_size: float, max_spread_pips: float = 2.8) -> Tuple[bool, float]:
    if ask <= 0 or bid <= 0 or pip_size <= 0:
        return False, 999.0
    spread_pips = (ask - bid) / pip_size
    return (spread_pips <= max_spread_pips), float(round(spread_pips, 3))

def calcular_lote_material(
    balance_mxn: float,
    margen_libre_mxn: float,
    riesgo_pct: float,
    sl_pips: float,
    pip_val_por_1000_mxn: float,
    contract_size: float = 1000.0,
    min_vol: float = 0.01,
    vol_step: float = 0.01,
    max_vol: float = 10.0,
    drawdown_actual_pct: float = 0.0,
) -> float:
    """
    Calcula el lote exacto acotado por restricciones materiales reales:
      1) Riesgo objetivo ajustado por drawdown actual (freno anti-rachas)
      2) Limite fisico de margen libre (maximo 35% del margen libre disponible)
      3) Escala exacta de contrato XM (1,000 Micro vs 100,000 Standard)
    """
    if balance_mxn <= 0 or sl_pips <= 0 or pip_val_por_1000_mxn <= 0:
        return 0.0

    # Freno material por drawdown acumulado
    factor_dd = 0.50 if drawdown_actual_pct >= 10.0 else (0.75 if drawdown_actual_pct >= 6.0 else 1.0)
    riesgo_mxn = balance_mxn * riesgo_pct * factor_dd

    # Unidades ideales y unidades maximas por margen libre (apalancamiento efectivo conservador)
    unidades_riesgo = (riesgo_mxn / (sl_pips * pip_val_por_1000_mxn)) * 1000.0
    unidades_margen = max(0.0, (margen_libre_mxn * 0.35) * 4.5)
    unidades_final = min(unidades_riesgo, unidades_margen)

    lote_bruto = unidades_final / max(1.0, contract_size)
    if lote_bruto < min_vol:
        return 0.0

    pasos = np.floor(lote_bruto / max(1e-6, vol_step))
    lote = round(float(pasos * vol_step), 3)
    return float(min(max_vol, max(min_vol, lote)))

def detectar_filling_mode_mt5(symbol_info) -> int:
    fm = int(getattr(symbol_info, "filling_mode", 0)) if symbol_info is not None else 0
    if fm & 2:
        return 1  # ORDER_FILLING_IOC
    if fm & 1:
        return 0  # ORDER_FILLING_FOK
    return 1
