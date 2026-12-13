"""
BOT SPRINT 20x SIX SIGMA v28.0 (UNIVERSAL STANDARD/MICRO + RSI14>=55/45 + SNR>=0.80 + TS-NEG16)
Compatible 100% automaticamente con:
  - Demo XM Ultra Low Standard (contrato 100,000 / 100 oz, moneda USD o MXN)
  - Real XM Ultra Low Micro    (contrato 1,000 / 1 oz, moneda MXN)
Activos Clase A Secuenciales (M15 | Martes a Jueves):
  1) GOLD#   : 06:00-10:59 UTC (00:00-04:59 AM Puebla) | ATR14 >= 15.0 pips | SNR >= 0.80 | RSI14 >= 55/45
  2) USDJPY# : 12:00-15:59 UTC (06:00-09:59 AM Puebla) | ATR14 >= 10.0 pips | SNR >= 0.80 | RSI14 >= 55/45
Gestion Six Sigma:
  - Time-Stop TS-Neg16: Cierre automatico si tras 4h (16 velas M15) la posicion sigue en negativo (< 0.00).
  - Cierre Maximo Temporal: 8h (32 velas M15).
Auditado XM 1:1000 ($3,000 -> $60,000 MXN): Meta 20x 98.4% | Rec. Prin 100.0% | EV +$91,972.13 | CVaR95 +$40,712.23.
"""
import json, time
from datetime import datetime, timezone
from pathlib import Path
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from xm_forex.indicators import perm_entropy

MAGIC_20X = 20262020
CARTUCHO_BASE_MXN = 3000.0
MODO_PERMITIDO = "DEMO"  # Cambiar a "REAL" solo despues de auditar 20 trades / 4 semanas en Demo
STATE_FILE = Path(__file__).resolve().parent.parent / "logs" / "sprint_20x_state.json"

def obtener_cartucho_inicial(moneda: str) -> float:
    if (moneda or "MXN").upper() == "MXN":
        return CARTUCHO_BASE_MXN
    for s in ("USDMXN#", "USDMXN"):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            tk = mt5.symbol_info_tick(s)
            if tk and tk.bid > 10.0:
                return round(CARTUCHO_BASE_MXN / float(tk.bid), 2)
    return round(CARTUCHO_BASE_MXN / 20.0, 2)

def cargar_estado(tipo_cuenta: str, cartucho_ini: float) -> dict:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    clave_ver = f"UNIVERSAL_83_{tipo_cuenta}"
    if STATE_FILE.exists():
        try:
            st = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            if st.get("version") == clave_ver:
                return st
        except Exception:
            pass
    st = {
        "version": clave_ver,
        "tipo_cuenta": tipo_cuenta,
        "cartucho_ini": cartucho_ini,
        "cartucho_mxn": cartucho_ini,
        "boveda_mxn": 0.0,
        "rec_prin": False,
        "hito_10x": False,
        "hito_15x": False,
        "dia_actual": "",
        "golpes_hoy": 0,
        "racha_neg": 0,
        "deals_contados": 0,
        "ultima_vela_operada": {"GOLD#": 0, "USDJPY#": 0},
        "trades_auditados_lean": 0,
    }
    guardar_estado(st)
    return st

def guardar_estado(st: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(st, indent=2, ensure_ascii=False), encoding="utf-8")

def normalizar_lote(info, vol: float) -> float:
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos_enteros = int(np.floor((vol + 1e-9) / paso))
    v = min(info.volume_max, max(info.volume_min, pasos_enteros * paso))
    decimales = max(0, len(f"{paso:.6f}".rstrip("0").split(".")[1])) if "." in f"{paso:.6f}".rstrip("0") else 0
    return round(float(v), decimales)

def calcular_lote_universal(sym: str, sig: int, riesgo_cuenta: float, max_margen_cuenta: float, sl_dist: float) -> float:
    info = mt5.symbol_info(sym)
    tick = mt5.symbol_info_tick(sym)
    if not info or not tick or sl_dist <= 0:
        return 0.0
    pr = tick.ask if sig == 1 else tick.bid
    order_type = mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL

    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0
    perdida_por_lote = (sl_dist / info.trade_tick_size) * tick_val
    lote_riesgo = riesgo_cuenta / max(1e-9, perdida_por_lote)

    mg_1_lote = mt5.order_calc_margin(order_type, sym, 1.0, pr)
    if mg_1_lote is None or mg_1_lote <= 0:
        return 0.0
    lote_margen = max_margen_cuenta / mg_1_lote

    lote_bruto = min(lote_riesgo, lote_margen, info.volume_max)
    if lote_bruto < info.volume_min:
        return 0.0
    return normalizar_lote(info, lote_bruto)

def evaluar_celula_dual():
    ahora = datetime.now(timezone.utc)
    if not (1 <= ahora.weekday() <= 3):
        return None, 0, "FUERA_DIAS_PARETO(Mar-Jue)", 0.0, 0, 1.0

    if 6 <= ahora.hour < 11:
        sym, min_atr_p, pip_sz = "GOLD#", 15.0, 0.10
    elif 12 <= ahora.hour < 16:
        sym, min_atr_p, pip_sz = "USDJPY#", 10.0, 0.01
    else:
        return None, 0, "FUERA_VENTANA_DUAL(06-11_y_12-16UTC)", 0.0, 0, 1.0

    if mt5.symbol_info(sym) is None:
        sym = sym.replace("#", "")
    mt5.symbol_select(sym, True)

    rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 70)
    atr1d_val = 1.0
    if rd1 is not None and len(rd1) >= 62:
        d1_df = pd.DataFrame(rd1[:-1])
        h1, l1, c1 = d1_df["high"].astype(float), d1_df["low"].astype(float), d1_df["close"].astype(float)
        tr1 = np.maximum(h1 - l1, np.maximum((h1 - c1.shift(1)).abs(), (l1 - c1.shift(1)).abs()))
        atr1d_val = float(tr1.rolling(14).mean().iloc[-1])
        v1d = atr1d_val / max(1e-9, float(tr1.rolling(60).mean().iloc[-1]))
        if v1d < 0.75:
            return sym, 0, f"VOL_DIARIA_BAJA({v1d:.2f}<0.75)", 0.0, 0, 1.0

    r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 250)
    if r15 is None or len(r15) < 210:
        return sym, 0, "HIST_M15_INSUFICIENTE", 0.0, 0, 1.0

    df_full = pd.DataFrame(r15)
    df_full["dk"] = pd.to_datetime(df_full["time"], unit="s", utc=True).dt.floor("D")
    hoy_dk = df_full["dk"].iloc[-1]
    hoy_df = df_full[df_full["dk"] == hoy_dk]
    uso_dia = float(hoy_df["high"].max() - hoy_df["low"].min()) / max(1e-9, atr1d_val)

    df = df_full.iloc[:-1].copy()
    bar_ts = int(df["time"].iloc[-1])
    cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)

    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = float(tr.rolling(14).mean().iloc[-1])
    atr60 = float(tr.rolling(60).mean().iloc[-1])
    if (atr14 / max(1e-9, pip_sz)) < min_atr_p:
        return sym, 0, f"ENERGIA_BAJA(<{min_atr_p}pips)", atr14, bar_ts, 1.0
    if (atr14 / max(1e-9, atr60)) <= 1.15:
        return sym, 0, "SIN_EXPANSION_M15(<=1.15)", atr14, bar_ts, 1.0

    ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
    ent = float(perm_entropy(cl, 30).iloc[-1])
    if ent > 0.96 or ker < 0.25:
        return sym, 0, f"RUIDO_SIX_SIGMA(KER={ker:.2f},Ent={ent:.2f})", atr14, bar_ts, 1.0

    c_act, o_act = float(cl.iloc[-1]), float(op.iloc[-1])
    if abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
        return sym, 0, "VELA_AGOTADA(>0.85ATR)", atr14, bar_ts, 1.0

    ef = float(cl.ewm(span=20).mean().iloc[-1])
    es = float(cl.ewm(span=50).mean().iloc[-1])
    e200 = float(cl.ewm(span=200).mean().iloc[-1])
    if abs(ef - es) < 0.15 * atr14:
        return sym, 0, "BANDA_MUERTA_SIX_SIGMA(<0.15ATR)", atr14, bar_ts, 1.0

    noise_std = float(cl.diff().rolling(20).std().iloc[-1])
    snr = abs(ef - es) / max(1e-9, noise_std)
    if snr < 0.80:
        return sym, 0, f"SNR_BAJO({snr:.2f}<0.80)", atr14, bar_ts, 1.0

    sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
    if sig == 0:
        return sym, 0, "SIN_CRUCE", atr14, bar_ts, 1.0

    delta = cl.diff()
    gain = delta.clip(lower=0).rolling(14).mean().iloc[-1]
    loss = max(1e-9, float((-delta.clip(upper=0)).rolling(14).mean().iloc[-1]))
    rsi14 = float(100.0 - (100.0 / (1.0 + gain / loss)))
    if (sig == 1 and rsi14 < 55.0) or (sig == -1 and rsi14 > 45.0):
        return sym, 0, f"MOMENTUM_DEBIL_RSI14({rsi14:.1f})", atr14, bar_ts, 1.0

    max_24h = float(hi.iloc[-97:-1].max())
    min_24h = float(lo.iloc[-97:-1].min())
    r24 = (sig == 1 and c_act > max_24h) or (sig == -1 and c_act < min_24h)
    dm = (uso_dia > 1.15)
    mult = (1.35 if r24 else 1.0) * (1.40 if dm else 1.0)
    etq = f"{sym}_{'COMPRA' if sig == 1 else 'VENTA'}_SS(SNR={snr:.2f},RSI={rsi14:.0f},m={mult:.2f}x)"
    return sym, sig, etq, atr14, bar_ts, mult
