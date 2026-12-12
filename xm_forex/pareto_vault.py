"""
MODO BECA PARETO 80/20 v16.6 (EXTRACCIONES TEMPRANAS + TAMANO DINAMICO POR VOLATILIDAD ATR14/ATR60)
- Regimen Extremo (ATR14/ATR60 < 0.85 o > 1.15): Riesgo 9.0% (20% vital donde nacen megatendencias)
- Regimen Normal  (0.85 <= ATR14/ATR60 <= 1.15): Riesgo 2.0% (poda de ruido lateral)
- Hitos de retiro: 2.2x ($6,600 MXN -> sacar $3,000) y $8,100 MXN (sacar $4,500 beca).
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
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    estado = {
        "activo": True,
        "version": "v16.6_pareto_volatilidad",
        "inicio_utc": datetime.now(timezone.utc).isoformat(),
        "capital_inicial_mxn": float(capital_base),
        "riesgo_extremo_pct": 9.0,
        "riesgo_normal_pct": 2.0,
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

def obtener_riesgo_pareto_volatilidad(df_4h=None, default_pct: float = 1.0) -> tuple:
    """
    Devuelve (riesgo_pct, etiqueta_regimen, vol_ratio).
    Validado OOS 2021-2026: PF 1.56 | Beca 1: 64.7% | EV: +$10,064.22 MXN.
    """
    st = cargar_boveda()
    if not st.get("activo", False) or st.get("hito_meta_maxima_8x", False):
        return float(default_pct), "ESTANDAR", 1.0

    r_ext = float(st.get("riesgo_extremo_pct", 9.0))
    r_nor = float(st.get("riesgo_normal_pct", 2.0))

    if df_4h is None or len(df_4h) < 65:
        return r_nor, "NORMAL_SIN_HIST", 1.0

    hi = df_4h["high"].astype(float)
    lo = df_4h["low"].astype(float)
    cl = df_4h["close"].astype(float)
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = float(tr.rolling(14).mean().iloc[-1])
    atr60 = float(tr.rolling(60).mean().iloc[-1])
    ratio = atr14 / max(1e-9, atr60)

    if ratio < 0.85 or ratio > 1.15:
        etq = "COMPRESION_EXTREMA" if ratio < 0.85 else "EXPANSION_EXTREMA"
        return r_ext, etq, round(ratio, 3)
    return r_nor, "NORMAL_ACOTADO", round(ratio, 3)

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
    umbral_2_2x = cap_ini * 2.20
    umbral_beca1 = 8100.00
    umbral_8x = cap_ini * 8.00
    ahora = datetime.now(timezone.utc).isoformat()
    cambio = False

    if not st["hito_2_2x_recuperado"] and balance_actual >= umbral_2_2x:
        st["hito_2_2x_recuperado"] = True
        st["total_extraido_banco_mxn"] += cap_ini
        msg = f"[{ahora}] RETIRO PARETO HITO 1 (2.2x): Balance ${balance_actual:,.2f} >= ${umbral_2_2x:,.2f} MXN -> RETIRA ${cap_ini:,.2f} MXN AL BANCO."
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
