from datetime import datetime, timezone
"""
TABLERO DE EFICIENCIA GENERAL DEL EQUIPO (OEE - TPM) & CAPACIDAD SIX SIGMA (Cpk)
Mide en tiempo real la calidad operativa de v17.0 Pareto sobre MetaTrader 5:
  - Disponibilidad: Estado de conexion MT5 y salud Andon/Jidoka.
  - Rendimiento: % de ordenes ejecutadas sin rechazo de margen/spread.
  - Calidad: Slippage promedio (Implementation Shortfall) e indice Cpk sobre historial cerrado.
"""
import json
from pathlib import Path
import numpy as np
import MetaTrader5 as mt5

ANDON_STATE = Path(__file__).resolve().parent.parent / "logs" / "andon_quality.json"
BOVEDA_STATE = Path(__file__).resolve().parent.parent / "logs" / "boveda_pareto.json"

def generar_reporte_oee(magic: int = 16022026) -> dict:
    disponibilidad = 100.0 if mt5.initialize() else 0.0
    calidad_slip = 100.0
    slip_prom = 0.0
    parada_jidoka = False

    if ANDON_STATE.exists():
        try:
            st = json.loads(ANDON_STATE.read_text(encoding="utf-8"))
            parada_jidoka = bool(st.get("parada_jidoka", False))
            if parada_jidoka:
                disponibilidad = 0.0
            regs = st.get("registro_slippage_pips", [])
            if regs:
                slip_prom = float(np.mean([r["slip_pips"] for r in regs]))
                calidad_slip = max(0.0, min(100.0, 100.0 - (slip_prom * 15.0)))
        except Exception:
            pass

    cpk_vivo = 0.0
    trades_cerrados = 0
    win_rate = 0.0
    pnl_neto = 0.0

    if disponibilidad > 0:
        desde = datetime(2026, 1, 1, tzinfo=timezone.utc)
        deals = mt5.history_deals_get(desde, datetime.now(timezone.utc)) or []
        pnls = [float(d.profit + d.swap + d.commission) for d in deals if d.magic == magic and d.entry == mt5.DEAL_ENTRY_OUT]
        trades_cerrados = len(pnls)
        if trades_cerrados >= 2:
            arr = np.array(pnls, dtype=float)
            pnl_neto = float(np.sum(arr))
            win_rate = float(np.mean(arr > 0) * 100.0)
            sd = float(np.std(arr))
            if sd > 1e-6:
                cpk_vivo = float(np.mean(arr) / (3.0 * sd))

    oee_total = (disponibilidad / 100.0) * (calidad_slip / 100.0) * 100.0
    return {
        "oee_pct": round(oee_total, 1),
        "disponibilidad_pct": round(disponibilidad, 1),
        "calidad_ejecucion_pct": round(calidad_slip, 1),
        "slippage_prom_pips": round(slip_prom, 2),
        "parada_jidoka": parada_jidoka,
        "trades_cerrados": trades_cerrados,
        "win_rate_pct": round(win_rate, 1),
        "pnl_neto_mxn": round(pnl_neto, 2),
        "cpk_vivo": round(cpk_vivo, 3),
    }

from xm_forex import scor_supply

def imprimir_tablero_industrial(magic: int = 16022026):
    r = generar_reporte_oee(magic)
    bov_info = ""
    if BOVEDA_STATE.exists():
        try:
            b = json.loads(BOVEDA_STATE.read_text(encoding="utf-8"))
            bov_info = f" | Boveda Retirada: ${b.get('total_extraido_banco_mxn', 0.0):,.2f} MXN"
        except Exception:
            pass
    print(f"[SCOR/OEE v17.7] POF:{scor_supply.calcular_perfect_order_fulfillment():.0f}% | OEE:{r['oee_pct']:5.1f}% (Disp:{r['disponibilidad_pct']:.0f}% | Cal:{r['calidad_ejecucion_pct']:.0f}% | Slip:{r['slippage_prom_pips']:.2f}p) | Trades:{r['trades_cerrados']} | WR:{r['win_rate_pct']:.1f}% | Cpk:{r['cpk_vivo']:+.3f}{bov_info}")
