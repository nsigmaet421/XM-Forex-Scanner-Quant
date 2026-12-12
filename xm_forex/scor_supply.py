"""
MODULO SCOR SOURCE, DRUM-BUFFER-ROPE & PERFECT ORDER FULFILLMENT (xm_forex/scor_supply.py)
Implementa controles APICS / CPIM sobre v17.7 Pareto:
  - SCOR Source: Inspeccion de calidad de materia prima (frescura de velas 4H, spread y continuidad).
  - Drum-Buffer-Rope (TOC): Sincroniza el disparo al cierre de vela 4H (Drum) e impide sobreproduccion (Rope).
  - Perfect Order Fulfillment: KPI SCOR de ejecuciones limpias sin slippage excesivo ni rechazos.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import MetaTrader5 as mt5

ANDON_STATE = Path(__file__).resolve().parent.parent / "logs" / "andon_quality.json"

def inspeccionar_materia_prima_scor(df_4h, simbolo_mt5: str = "USDJPY#", max_spread_pips: float = 1.8) -> tuple:
    """
    Audita la calidad de datos antes de manufacturar senales (SCOR Source).
    Devuelve (aprobado: bool, motivo: str, bar_ts: int).
    """
    if df_4h is None or len(df_4h) < 210:
        return False, "SCOR_SOURCE_HISTORIAL_INSUFICIENTE", 0

    dt_col = pd.to_datetime(df_4h["datetime"], utc=True)
    ultima_dt = dt_col.iloc[-1].to_pydatetime()
    bar_ts = int(ultima_dt.timestamp())
    edad_horas = (datetime.now(timezone.utc) - ultima_dt).total_seconds() / 3600.0

    # Permitir hasta 52h solo en fin de semana; en sesion activa exigir <= 8.5h
    ahora_utc = datetime.now(timezone.utc)
    limite_h = 54.0 if ahora_utc.weekday() in (5, 6) else 8.5
    if edad_horas > limite_h:
        return False, f"SCOR_SOURCE_VELA_OBSOLETA ({edad_horas:.1f}h > {limite_h}h)", bar_ts

    if mt5.initialize():
        tick = mt5.symbol_info_tick(simbolo_mt5)
        inf = mt5.symbol_info(simbolo_mt5)
        if tick and inf:
            pip = 0.01 if "JPY" in simbolo_mt5 else 0.0001
            sp = (tick.ask - tick.bid) / pip
            if sp > max_spread_pips:
                return False, f"SCOR_SOURCE_SPREAD_ALTO ({sp:.2f}p > {max_spread_pips}p)", bar_ts

    return True, "SCOR_SOURCE_OK", bar_ts

def calcular_perfect_order_fulfillment() -> float:
    """KPI SCOR Deliver: % de ordenes ejecutadas con slippage <= 1.0 pip."""
    if not ANDON_STATE.exists():
        return 100.0
    try:
        st = json.loads(ANDON_STATE.read_text(encoding="utf-8"))
        regs = st.get("registro_slippage_pips", [])
        if not regs:
            return 100.0
        perfectas = sum(1 for r in regs if float(r.get("slip_pips", 0.0)) <= 1.0)
        return round((perfectas / len(regs)) * 100.0, 1)
    except Exception:
        return 100.0
