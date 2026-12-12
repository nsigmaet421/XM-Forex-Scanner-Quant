"""
JIDOKA & POKA-YOKE INDUSTRIAL (xm_forex/andon_quality.py)
Mitiga los modos de fallo Clase A identificados en el AMFE/FMEA de v16.7 Pareto:
  - NPR 300 (Duplicacion de ordenes): Candado idempotente por vela (bar_ts) y limite de 1 posicion base.
  - NPR 240 (Slippage / Falla MT5): Auditoria Andon de deslizamiento real tras cada ejecucion.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
import MetaTrader5 as mt5

ANDON_STATE = Path(__file__).resolve().parent.parent / "logs" / "andon_quality.json"

def _cargar_andon() -> dict:
    ANDON_STATE.parent.mkdir(parents=True, exist_ok=True)
    if ANDON_STATE.exists():
        try:
            return json.loads(ANDON_STATE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {
        "parada_jidoka": False,
        "motivo_parada": "",
        "ultimas_velas_operadas": {},
        "registro_slippage_pips": [],
    }

def _guardar_andon(st: dict):
    ANDON_STATE.parent.mkdir(parents=True, exist_ok=True)
    ANDON_STATE.write_text(json.dumps(st, indent=2, ensure_ascii=False), encoding="utf-8")

def poka_yoke_puede_abrir(simbolo: str, bar_ts: int, magic: int = 16022026) -> tuple:
    """
    Verifica antes de enviar orden:
      1) Que no exista alarma Jidoka activa.
      2) Que no haya posiciones base abiertas de este magic.
      3) Que no se haya disparado ya en esta misma vela 4H (idempotencia).
    """
    st = _cargar_andon()
    if st.get("parada_jidoka", False):
        return False, f"JIDOKA_STOP: {st.get('motivo_parada', 'Anomalia detectada')}"

    if not mt5.initialize():
        return False, "MT5_NO_INICIALIZADO"

    pos = [p for p in (mt5.positions_get(symbol=simbolo) or []) if p.magic == magic]
    if len(pos) > 0:
        return False, f"POKA_YOKE_POS_ABIERTA ({len(pos)} activa)"

    ultimo_ts = int(st.get("ultimas_velas_operadas", {}).get(simbolo, 0))
    if bar_ts > 0 and bar_ts == ultimo_ts:
        return False, f"POKA_YOKE_VELA_YA_OPERADA (ts={bar_ts})"

    return True, "OK"

def registrar_ejecucion_andon(simbolo: str, bar_ts: int, precio_teorico: float, precio_real: float, pip_size: float):
    st = _cargar_andon()
    st.setdefault("ultimas_velas_operadas", {})[simbolo] = int(bar_ts)

    slip_pips = abs(precio_real - precio_teorico) / max(1e-9, pip_size)
    hist = st.setdefault("registro_slippage_pips", [])
    hist.append({
        "ts": datetime.now(timezone.utc).isoformat(),
        "simbolo": simbolo,
        "slip_pips": round(slip_pips, 2),
    })
    st["registro_slippage_pips"] = hist[-50:]

    # Jidoka: si el deslizamiento supera 2.5 pips, enciende alerta Andon y detiene nuevas entradas
    if slip_pips > 2.5:
        st["parada_jidoka"] = True
        st["motivo_parada"] = f"Slippage extremo ({slip_pips:.2f} pips > 2.5p) en {simbolo}"
        print(f"\n[ANDON JIDOKA ALERTA] {st['motivo_parada']} -> Nuevas entradas pausadas.")

    _guardar_andon(st)
