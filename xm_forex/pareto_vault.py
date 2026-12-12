"""
MODO BECA PARETO 80/20 (EXTRACCIONES TEMPRANAS: 2.2x PRINCIPAL + TRAMO BECA $8,100)
Conecta el riesgo fraccional (6.0% acotado / 9.0% agresivo) con main.py y genera alerta
visible en el Escritorio de Windows cuando se alcanza un hito de retiro bancario.
"""
import json
from datetime import datetime, timezone
from pathlib import Path

STATE_PATH = Path(__file__).resolve().parent.parent / "logs" / "boveda_pareto.json"
DESKTOP_ALERT = Path.home() / "Desktop" / "ALERTA_RETIRO_PARETO.txt"

def cargar_boveda(capital_base: float = 3000.0, riesgo_pct: float = 6.0) -> dict:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    if STATE_PATH.exists():
        try:
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    estado = {
        "activo": True,
        "inicio_utc": datetime.now(timezone.utc).isoformat(),
        "capital_inicial_mxn": float(capital_base),
        "riesgo_pareto_pct": float(riesgo_pct),
        "hito_2_2x_recuperado": False,
        "hito_8100_beca_asegurada": False,
        "hito_meta_maxima_8x": False,
        "total_extraido_banco_mxn": 0.0,
        "historial_alertas": [],
    }
    guardar_boveda(estado)
    return estado

def guardar_boveda(estado: dict):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(estado, indent=2, ensure_ascii=False), encoding="utf-8")

def obtener_riesgo_activo_pct(default_pct: float = 1.0) -> float:
    st = cargar_boveda()
    if st.get("activo", False) and not st.get("hito_meta_maxima_8x", False):
        return float(st.get("riesgo_pareto_pct", default_pct))
    return float(default_pct)

def _notificar_escritorio(msg: str):
    try:
        prev = DESKTOP_ALERT.read_text(encoding="utf-8") if DESKTOP_ALERT.exists() else ""
        DESKTOP_ALERT.write_text(prev + msg + "\n" + ("=" * 80) + "\n", encoding="utf-8")
    except Exception:
        pass

def evaluar_hitos_pareto(balance_actual: float) -> dict:
    st = cargar_boveda()
    if not st.get("activo", True):
        return st

    cap_ini = float(st.get("capital_inicial_mxn", 3000.0))
    umbral_2_2x = cap_ini * 2.20   # $6,600.00 MXN
    umbral_beca1 = 8100.00         # $8,100.00 MXN
    umbral_8x = cap_ini * 8.00     # $24,000.00 MXN
    ahora = datetime.now(timezone.utc).isoformat()
    cambio = False

    if not st["hito_2_2x_recuperado"] and balance_actual >= umbral_2_2x:
        st["hito_2_2x_recuperado"] = True
        st["total_extraido_banco_mxn"] += cap_ini
        msg = f"[{ahora}] RETIRO PARETO HITO 1 (2.2x): Balance ${balance_actual:,.2f} >= ${umbral_2_2x:,.2f} MXN -> RETIRA ${cap_ini:,.2f} MXN AL BANCO (Principal a salvo)."
        st["historial_alertas"].append({"ts": ahora, "msg": msg})
        print(f"\n{'='*96}\n{msg}\n{'='*96}")
        _notificar_escritorio(msg)
        cambio = True

    if not st["hito_8100_beca_asegurada"] and balance_actual >= umbral_beca1:
        st["hito_8100_beca_asegurada"] = True
        st["total_extraido_banco_mxn"] += 4500.00
        msg = f"[{ahora}] RETIRO PARETO TRAMO 1 BECA: Balance ${balance_actual:,.2f} >= ${umbral_beca1:,.2f} MXN -> RETIRA $4,500.00 MXN LIMPIOS AL BANCO."
        st["historial_alertas"].append({"ts": ahora, "msg": msg})
        print(f"\n{'='*96}\n{msg}\n{'='*96}")
        _notificar_escritorio(msg)
        cambio = True

    if not st["hito_meta_maxima_8x"] and (balance_actual + st["total_extraido_banco_mxn"]) >= umbral_8x:
        st["hito_meta_maxima_8x"] = True
        msg = f"[{ahora}] META MAXIMA PARETO 8x CORONADA: Patrimonio acumulado >= ${umbral_8x:,.2f} MXN."
        st["historial_alertas"].append({"ts": ahora, "msg": msg})
        print(f"\n{'='*96}\n{msg}\n{'='*96}")
        _notificar_escritorio(msg)
        cambio = True

    if cambio:
        guardar_boveda(st)
    return st
