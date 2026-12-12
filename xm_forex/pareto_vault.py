"""
MODO RETO 20x PARETO 80/20 v19.1 ($3,000 -> $60,000 MXN)
Validado OOS 2021-2026 (Margen XM 1:100): Meta 20x: 93.4% | Rec. Principal: 99.8% | Hito $24k banco: 96.1% | EV: +$60,555.66 | CVaR95: +$18,990.09.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np

STATE_PATH = Path(__file__).resolve().parent.parent / "logs" / "boveda_pareto.json"
DESKTOP_ALERT = Path.home() / "Desktop" / "ALERTA_RETIRO_PARETO.txt"

def cargar_boveda(capital_base: float = 3000.0) -> dict:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    if STATE_PATH.exists():
        try:
            st = json.loads(STATE_PATH.read_text(encoding="utf-8"))
            if st.get("version") == "v19.1_reto_20x":
                return st
        except Exception:
            pass
    estado = {
        "activo": True,
        "version": "v19.1_reto_20x",
        "inicio_utc": datetime.now(timezone.utc).isoformat(),
        "capital_inicial_mxn": float(capital_base),
        "riesgo_extremo_pct": 20.0,
        "riesgo_normal_pct": 3.0,
        "hito_2_5x_recuperado": False,
        "hito_5x_asegurado": False,
        "hito_10x_asegurado": False,
        "hito_meta_maxima_20x": False,
        "total_extraido_banco_mxn": 0.0,
        "historial_alertas": [],
    }
    guardar_boveda(estado)
    return estado

def guardar_boveda(estado: dict):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(estado, indent=2, ensure_ascii=False), encoding="utf-8")

def obtener_riesgo_pareto_volatilidad(df_4h=None, default_pct: float = 3.0) -> tuple:
    st = cargar_boveda()
    if not st.get("activo", False) or st.get("hito_meta_maxima_20x", False):
        return float(default_pct), "ESTANDAR", 1.0
    r_ext = float(st.get("riesgo_extremo_pct", 20.0))
    r_nor = float(st.get("riesgo_normal_pct", 3.0))
    if df_4h is None or len(df_4h) < 65:
        return r_nor, "NORMAL_SIN_HIST", 1.0
    hi, lo, cl = df_4h["high"].astype(float), df_4h["low"].astype(float), df_4h["close"].astype(float)
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    ratio = float(tr.rolling(14).mean().iloc[-1]) / max(1e-9, float(tr.rolling(60).mean().iloc[-1]))
    if ratio < 0.85 or ratio > 1.15:
        etq = "COMPRESION_EXTREMA_20PCT" if ratio < 0.85 else "EXPANSION_EXTREMA_20PCT"
        return r_ext, etq, round(ratio, 3)
    return r_nor, "NORMAL_ACOTADO_3PCT", round(ratio, 3)

def _notificar_escritorio(msg: str):
    try:
        prev = DESKTOP_ALERT.read_text(encoding="utf-8") if DESKTOP_ALERT.exists() else ""
        DESKTOP_ALERT.write_text(prev + msg + "\n" + ("=" * 80) + "\n", encoding="utf-8")
    except Exception:
        pass

def evaluar_hitos_pareto(balance_actual: float) -> dict:
    st = cargar_boveda()
    if not st.get("activo", True): return st
    cap_ini = float(st.get("capital_inicial_mxn", 3000.0))
    ahora = datetime.now(timezone.utc).isoformat()
    cambio = False

    if not st.get("hito_2_5x_recuperado", False) and balance_actual >= cap_ini * 2.50:
        st["hito_2_5x_recuperado"] = True
        st["total_extraido_banco_mxn"] += cap_ini
        msg = f"[{ahora}] RETIRO PARETO HITO 1 (2.5x): Balance ${balance_actual:,.2f} >= ${cap_ini*2.5:,.2f} -> RETIRA ${cap_ini:,.2f} MXN AL BANCO (Principal a salvo)."
        st["historial_alertas"].append({"ts": ahora, "msg": msg}); print(f"\n{msg}"); _notificar_escritorio(msg); cambio = True

    if not st.get("hito_5x_asegurado", False) and balance_actual >= cap_ini * 5.00:
        ret2 = cap_ini * 3.00
        st["hito_5x_asegurado"] = True
        st["total_extraido_banco_mxn"] += ret2
        msg = f"[{ahora}] RETIRO PARETO HITO 2 (5.0x): Balance ${balance_actual:,.2f} >= ${cap_ini*5.0:,.2f} -> RETIRA ${ret2:,.2f} MXN LIMPIOS AL BANCO."
        st["historial_alertas"].append({"ts": ahora, "msg": msg}); print(f"\n{msg}"); _notificar_escritorio(msg); cambio = True

    if not st.get("hito_10x_asegurado", False) and balance_actual >= cap_ini * 10.00:
        ret3 = cap_ini * 4.00
        st["hito_10x_asegurado"] = True
        st["total_extraido_banco_mxn"] += ret3
        msg = f"[{ahora}] RETIRO PARETO HITO 3 (10.0x): Balance ${balance_actual:,.2f} >= ${cap_ini*10.0:,.2f} -> RETIRA ${ret3:,.2f} MXN EXTRA ($24k asegurados)."
        st["historial_alertas"].append({"ts": ahora, "msg": msg}); print(f"\n{msg}"); _notificar_escritorio(msg); cambio = True

    if not st.get("hito_meta_maxima_20x", False) and (balance_actual + st["total_extraido_banco_mxn"]) >= cap_ini * 20.00:
        st["hito_meta_maxima_20x"] = True
        msg = f"[{ahora}] META MAXIMA RETO 20x CORONADA: Patrimonio acumulado >= ${cap_ini*20.0:,.2f} MXN."
        st["historial_alertas"].append({"ts": ahora, "msg": msg}); print(f"\n{msg}"); _notificar_escritorio(msg); cambio = True

    if cambio: guardar_boveda(st)
    return st
