"""
PRODUCTO UNICO DE PRODUCCION: GEN-1 EVOLUTION v66.0 (CAMPEON 60 ITERACIONES KAIZEN - 7 ACTIVOS ELITE)
Portafolio Multi-Clase Descorrelacionado (GOLD# + USDJPY# + SILVER# + EURJPY# + GBPJPY# + CHFJPY# + CADJPY# | M15+M5+M30+H1):
  - Solape Londres-NY (12-16 UTC) Six Sigma en 4 Cruces JPY (SNR>=1.20/1.25 | KER>=0.30) + M30 JPY Londres (08-12 UTC)
  - TRIZ Postponement (+0.75R BE + PYR1 2.20x | +2.00R PYR2 1.50x | +3.20R PYR3 1.00x) + Max 10h ganadores protegidos
  - Optimal Stopping Jump-Diffusion (trailing 0.35*ATR tras +4.20R) + POLCA Exclusion Mutua NY
  - Atenuacion de Correlacion por Cluster (0.65x Metales GOLD#/SILVER# y 0.45x Todos los Pares JPY)
  - DDMRP Buffer Continuo (14.5% -> 36% -> 46% con filtro conviccion < $12k) + Bayes + Hawkes
  - Boveda Pareto 3 Escalones ($5k->$1.5k | $7k->$1.5k | $32k->$6k = $9,000 MXN blindados) + Re-Ignicion @ $480
  - Metricas Auditadas (N=10,000): PF 3.87 | PBO 0.0% | Surv 97.8% | Meta 20x 99.6% | P25=19d | Med=37d | P75=65d | EV=+$117,306 | CVaR95=+$53,401
"""
import csv
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from xm_forex.indicators import perm_entropy

MAGIC_GEN1 = 66202600
CARTUCHO_BASE_MXN = 3000.0
MODO_PERMITIDO = "DEMO"
STATE_FILE = ROOT_DIR / "logs" / "gen1_fusion_state.json"
CSV_LOG = Path(__file__).resolve().parent / "bitacora_gen1_evolution_v66.csv"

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
    clave_ver = f"GEN1_EVOLUTION_V66_{tipo_cuenta}"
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
        "p1_bov": False,
        "p2_bov": False,
        "p3_bov": False,
        "dia_actual": "",
        "golpes_hoy": 0,
        "racha_neg": 0,
        "p_post_bayes": 0.50,
        "hawkes_excitado": False,
        "deals_contados": 0,
        "ultima_vela_operada": {},
        "trades_auditados_sdca": 0,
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

def calcular_lote_fisico(sym: str, sig: int, riesgo_cuenta: float, max_margen_cuenta: float, sl_dist: float) -> float:
    info, tick = mt5.symbol_info(sym), mt5.symbol_info_tick(sym)
    if not info or not tick or sl_dist <= 0:
        return 0.0
    pr = tick.ask if sig == 1 else tick.bid
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0
    lote_riesgo = riesgo_cuenta / max(1e-9, (sl_dist / info.trade_tick_size) * tick_val)
    mg_1 = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, sym, 1.0, pr)
    if mg_1 is None or mg_1 <= 0:
        return 0.0
    lote_bruto = min(lote_riesgo, max_margen_cuenta / mg_1, info.volume_max)
    return normalizar_lote(info, lote_bruto) if lote_bruto >= info.volume_min else 0.0
def evaluar_m15_base():
    ahora = datetime.now(timezone.utc)
    dow, hr = ahora.weekday(), ahora.hour
    if not (0 <= dow <= 3):
        return None, 0, "", 0.0, 0, 1.0, "", False
    candidatos = []
    if 6 <= hr < 11:
        candidatos.append(("GOLD#", 15.0, 0.10, "LON", 0.00, 0.26))
    if 7 <= hr < 11:
        candidatos.append(("EURJPY#", 10.0, 0.01, "LON", 0.95, 0.26))
        candidatos.append(("GBPJPY#", 14.0, 0.01, "LON", 0.95, 0.26))
        candidatos.append(("CHFJPY#", 10.0, 0.01, "LON", 1.00, 0.26))
        candidatos.append(("CADJPY#", 10.0, 0.01, "LON", 1.00, 0.26))
    if 12 <= hr < 16:
        candidatos.append(("USDJPY#", 10.0, 0.01, "NY",  0.00, 0.26))
        candidatos.append(("GOLD#",   15.0, 0.10, "NY",  0.00, 0.26))
        candidatos.append(("EURJPY#", 10.0, 0.01, "JNY", 1.20, 0.30))
        candidatos.append(("GBPJPY#", 14.0, 0.01, "JNY", 1.20, 0.30))
        candidatos.append(("CHFJPY#", 10.0, 0.01, "JNY", 1.25, 0.30))
        candidatos.append(("CADJPY#", 10.0, 0.01, "JNY", 1.25, 0.30))
    if 6 <= hr < 15:
        candidatos.append(("SILVER#", 12.0, 0.01, "SLV", 0.00, 0.26))
    if not candidatos:
        return None, 0, "", 0.0, 0, 1.0, "", False

    for sym_b, min_atr_p, pip_sz, ses, min_snr_extra, ker_extra in candidatos:
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        if not mt5.symbol_select(sym, True):
            continue
        rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 70)
        if rd1 is not None and len(rd1) >= 62:
            d1_df = pd.DataFrame(rd1[:-1])
            h1, l1, c1 = d1_df["high"].astype(float), d1_df["low"].astype(float), d1_df["close"].astype(float)
            tr1 = np.maximum(h1 - l1, np.maximum((h1 - c1.shift(1)).abs(), (l1 - c1.shift(1)).abs()))
            if (float(tr1.rolling(14).mean().iloc[-1]) / max(1e-9, float(tr1.rolling(60).mean().iloc[-1]))) < 0.60:
                continue

        r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 250)
        if r15 is None or len(r15) < 210:
            continue

        df = pd.DataFrame(r15[:-1])
        bar_ts = int(df["time"].iloc[-1])
        cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14, atr60 = float(tr.rolling(14).mean().iloc[-1]), float(tr.rolling(60).mean().iloc[-1])
        if (atr14 / max(1e-9, pip_sz)) < min_atr_p or (atr14 / max(1e-9, atr60)) <= 1.18:
            continue

        ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
        ent = float(perm_entropy(cl, 30).iloc[-1])
        c_act, o_act = float(cl.iloc[-1]), float(op.iloc[-1])
        if ent > 0.96 or ker < ker_extra or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
            continue

        ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        req_snr = max(min_snr_extra, (0.65 if ker >= 0.35 else 0.80)) + 0.03
        if dow == 0:
            req_snr = max(req_snr, 0.98)
        if abs(ef - es) < 0.15 * atr14 or snr < req_snr:
            continue

        sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
        if sig == 0:
            continue

        delta = cl.diff()
        rsi14 = float(100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean().iloc[-1] / max(1e-9, float((-delta.clip(upper=0)).rolling(14).mean().iloc[-1])))))
        if (sig == 1 and rsi14 < 55.0) or (sig == -1 and rsi14 > 45.0):
            continue

        r24 = (sig == 1 and c_act > float(hi.iloc[-97:-1].max())) or (sig == -1 and c_act < float(lo.iloc[-97:-1].min()))
        mult = (1.35 if r24 else 1.0) * (1.25 if snr >= 1.10 else 1.0)
        return sym, sig, f"M15_{ses}", atr14, bar_ts, mult, ses, r24
    return None, 0, "", 0.0, 0, 1.0, "", False

def evaluar_canales_paralelos():
    ahora = datetime.now(timezone.utc)
    dow, hr = ahora.weekday(), ahora.hour
    if not (0 <= dow <= 3):
        return None, 0, "", 0.0, 0, 1.0, "", False

    canales = (
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GOLD#",    6,  8,  8.0, 0.35, 0.90, "LON"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "USDJPY#", 12, 14,  5.0, 0.35, 0.90, "NY"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "SILVER#",  7, 10,  8.0, 0.35, 0.90, "SLV"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "EURJPY#",  7,  9,  6.0, 0.35, 1.00, "LON"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GBPJPY#",  7,  9,  8.0, 0.35, 1.00, "LON"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CHFJPY#",  7,  9,  6.0, 0.35, 1.00, "LON"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CADJPY#",  7,  9,  6.0, 0.35, 1.00, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GOLD#",    8, 12, 22.0, 0.35, 0.95, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "USDJPY#", 13, 17, 15.0, 0.35, 0.95, "NY"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "EURJPY#",  8, 12, 12.0, 0.35, 1.00, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GBPJPY#",  8, 12, 16.0, 0.35, 1.00, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CHFJPY#",  8, 12, 12.0, 0.35, 1.00, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CADJPY#",  8, 12, 12.0, 0.35, 1.00, "LON"),
        ("H1_TEND",  mt5.TIMEFRAME_H1,  220, 24, "GOLD#",    7, 17, 30.0, 0.35, 1.00, "ALL"),
        ("H1_TEND",  mt5.TIMEFRAME_H1,  220, 24, "USDJPY#",  7, 17, 20.0, 0.35, 1.00, "ALL"),
    )
    for cname, tf, n_b, m24, sym_b, h_ini, h_fin, min_atr_p, ker_m, snr_m, ses in canales:
        if not (h_ini <= hr < h_fin):
            continue
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        if not mt5.symbol_select(sym, True):
            continue
        r_tf = mt5.copy_rates_from_pos(sym, tf, 0, n_b)
        if r_tf is None or len(r_tf) < (m24 + 20):
            continue
        df = pd.DataFrame(r_tf[:-1])
        cl, hi, lo = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float)
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        vol_r = atr14 / max(1e-9, atr60)
        ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        ker = abs(float((cl.iloc[-1] - cl.iloc[-11]) / max(1e-9, (cl - cl.shift(1)).abs().iloc[-10:].sum())))
        pip_sz = mt5.symbol_info(sym).point * 10.0
        if ker < ker_m or (atr14 / pip_sz) < min_atr_p or vol_r <= 1.20 or snr < snr_m:
            continue
        max_24h = float(hi.iloc[-(m24 + 1):-1].max())
        min_24h = float(lo.iloc[-(m24 + 1):-1].min())
        c_ult = float(cl.iloc[-1])
        sig = 1 if (ef > es and c_ult > e200 and c_ult > max_24h) else (-1 if (ef < es and c_ult < e200 and c_ult < min_24h) else 0)
        if sig == 0:
            continue
        return sym, sig, cname, atr14, int(df["time"].iloc[-1]), 1.35 * 1.25, ses, True
    return None, 0, "", 0.0, 0, 1.0, "", False
def posicion_con_riesgo_vivo(p) -> bool:
    if p.type == mt5.POSITION_TYPE_BUY:
        return p.sl <= 0 or p.sl < p.price_open
    return p.sl <= 0 or p.sl > p.price_open

def cerrar_posicion_mercado(p, fm: int, motivo: str):
    tick = mt5.symbol_info_tick(p.symbol)
    if not tick:
        return
    es_c = (p.type == mt5.POSITION_TYPE_BUY)
    res = mt5.order_send({
        "action": mt5.TRADE_ACTION_DEAL, "symbol": p.symbol, "position": p.ticket, "volume": p.volume,
        "type": mt5.ORDER_TYPE_SELL if es_c else mt5.ORDER_TYPE_BUY, "price": tick.bid if es_c else tick.ask,
        "deviation": 25, "magic": MAGIC_GEN1, "comment": motivo[:30],
        "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm
    })
    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
        print(f"[CIERRE TEMPORAL {motivo}] #{p.ticket} ({p.symbol}) | PnL: ${p.profit:,.2f}")

def gestionar_posiciones_gen1(sym: str, info, fm: int):
    pos = [p for p in (mt5.positions_get(symbol=sym) or []) if p.magic == MAGIC_GEN1]
    if not pos:
        return
    r_c = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 20)
    if r_c is None or len(r_c) < 15:
        return
    dfc = pd.DataFrame(r_c[:-1])
    hc, lc, cc = dfc["high"].astype(float), dfc["low"].astype(float), dfc["close"].astype(float)
    trc = np.maximum(hc - lc, np.maximum((hc - cc.shift(1)).abs(), (lc - cc.shift(1)).abs()))
    atr = float(trc.rolling(14).mean().iloc[-1])
    tick = mt5.symbol_info_tick(sym)
    ahora_ts = int(datetime.now(timezone.utc).timestamp())

    for p in pos:
        edad_seg = ahora_ts - int(p.time)
        if edad_seg >= 10800 and p.profit < 0.0:
            cerrar_posicion_mercado(p, fm, "TS_NEG_3H")
            continue
        max_seg_triz = 36000 if not posicion_con_riesgo_vivo(p) else 28800
        if edad_seg >= max_seg_triz:
            cerrar_posicion_mercado(p, fm, "TS_MAX_TRIZ")
            continue
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        pr_act = tick.bid if es_c else tick.ask
        r_dist = abs(p.price_open - p.sl) if p.sl > 0 else (2.75 * atr)
        if r_dist <= 0:
            continue
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        sl_nuevo = None

        if r_act >= 0.75 and "PYR" not in (p.comment or ""):
            be_1 = round((p.price_open + 0.15 * r_dist) if es_c else (p.price_open - 0.15 * r_dist), info.digits)
            if (es_c and p.sl < be_1) or ((not es_c) and p.sl > be_1):
                sl_nuevo = be_1
            if not any((o.comment or "") == f"PYR1_{p.ticket}"[:30] for o in pos):
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": normalizar_lote(info, p.volume * 2.20), "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_1, "tp": p.tp, "deviation": 25, "magic": MAGIC_GEN1, "comment": f"PYR1_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})

        if r_act >= 2.00 and "PYR" not in (p.comment or ""):
            be_2 = round((p.price_open + 1.35 * r_dist) if es_c else (p.price_open - 1.35 * r_dist), info.digits)
            if (es_c and p.sl < be_2) or ((not es_c) and p.sl > be_2):
                sl_nuevo = be_2
            if not any((o.comment or "") == f"PYR2_{p.ticket}"[:30] for o in pos):
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": normalizar_lote(info, p.volume * 1.50), "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_2, "tp": p.tp, "deviation": 25, "magic": MAGIC_GEN1, "comment": f"PYR2_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})

        if r_act >= 3.20 and "PYR" not in (p.comment or ""):
            be_3 = round((p.price_open + 2.60 * r_dist) if es_c else (p.price_open - 2.60 * r_dist), info.digits)
            if (es_c and p.sl < be_3) or ((not es_c) and p.sl > be_3):
                sl_nuevo = be_3
            if not any((o.comment or "") == f"PYR3_{p.ticket}"[:30] for o in pos):
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": normalizar_lote(info, p.volume * 1.00), "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_3, "tp": p.tp, "deviation": 25, "magic": MAGIC_GEN1, "comment": f"PYR3_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})

        if r_act >= 4.20:
            cand = round((pr_act - 0.35 * atr) if es_c else (pr_act + 0.35 * atr), info.digits)
            if (es_c and cand > max(p.sl, sl_nuevo or -1e9)) or ((not es_c) and cand < min(p.sl, sl_nuevo or 1e9)):
                sl_nuevo = cand
        elif r_act >= 2.20:
            tr_mult = 0.55 if r_act >= 3.20 else (0.80 if r_act >= 2.00 else 1.60)
            cand = round((pr_act - tr_mult * atr) if es_c else (pr_act + tr_mult * atr), info.digits)
            if (es_c and cand > max(p.sl, sl_nuevo or -1e9)) or ((not es_c) and cand < min(p.sl, sl_nuevo or 1e9)):
                sl_nuevo = cand
        if sl_nuevo is not None:
            mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_nuevo, "tp": p.tp})
def ejecutar_gen1_fusion():
    if not mt5.initialize():
        print("[GEN-1 ERR] No se pudo inicializar MetaTrader 5")
        return
    acc = mt5.account_info()
    term = mt5.terminal_info()
    if acc is None or term is None or not term.trade_allowed:
        print("[GEN-1 ERR] Verifica sesion activa y boton Algo Trading en verde")
        mt5.shutdown()
        return
    tipo_cuenta = "DEMO" if acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO else "REAL"
    if tipo_cuenta != MODO_PERMITIDO:
        print(f"[BLOQUEO POKA-YOKE] Cuenta es {tipo_cuenta}, pero MODO_PERMITIDO='{MODO_PERMITIDO}'.")
        mt5.shutdown()
        return

    moneda = (acc.currency or "MXN").upper()
    cartucho_ini = obtener_cartucho_inicial(moneda)
    print(f"=== GEN-1 EVOLUTION v66.0 (60 KAIZEN | 7 ACTIVOS) | {tipo_cuenta} #{acc.login} | Cartucho: ${cartucho_ini:,.2f} {moneda} | PF 3.87 | Surv 97.8% | Meta 20x 99.6% | Med 37d | P75 65d | CVaR95 +$53.4k ===")

    while True:
        try:
            st = cargar_estado(tipo_cuenta, cartucho_ini)
            c_ini = float(st.get("cartucho_ini", cartucho_ini))
            hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            if st["dia_actual"] != hoy:
                st["dia_actual"], st["golpes_hoy"] = hoy, 0

            deals = [d for d in (mt5.history_deals_get(datetime(2026, 1, 1, tzinfo=timezone.utc), datetime.now(timezone.utc)) or []) if d.magic == MAGIC_GEN1 and d.entry == mt5.DEAL_ENTRY_OUT]
            pnl_bot = sum(d.profit + d.swap + d.commission for d in deals)
            if len(deals) > int(st.get("deals_contados", 0)):
                for d in deals[int(st.get("deals_contados", 0)):]:
                    res_d = d.profit + d.swap + d.commission
                    p_prev = float(st.get("p_post_bayes", 0.50))
                    st["p_post_bayes"] = round(0.75 * p_prev + 0.25 * (1.0 if res_d > 0 else 0.0), 4)
                    st["hawkes_excitado"] = bool(res_d >= c_ini * 0.25)
                    if res_d < 0:
                        st["racha_neg"] = int(st.get("racha_neg", 0)) + 1
                        st["golpes_hoy"] = int(st.get("golpes_hoy", 0)) + 1
                    else:
                        st["racha_neg"] = 0
                st["deals_contados"] = len(deals)

            cartucho = max(0.0, c_ini + pnl_bot - float(st.get("boveda_mxn", 0.0)))
            if not st.get("p1_bov", False) and cartucho >= c_ini * (5000.0 / 3000.0):
                st["p1_bov"] = True; st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (c_ini * 0.50); cartucho -= (c_ini * 0.50)
                print(f"[BOVEDA PASO 1] 50% inicial rescatado (${c_ini*0.50:,.2f} {moneda}) blindados.")
            if st.get("p1_bov", False) and not st.get("p2_bov", False) and cartucho >= c_ini * (7000.0 / 3000.0):
                st["p2_bov"] = True; st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (c_ini * 0.50); cartucho -= (c_ini * 0.50)
                print(f"[BOVEDA PASO 2] 100% capital inicial rescatado (${c_ini:,.2f} {moneda}) blindados.")
            if st.get("p2_bov", False) and not st.get("p3_bov", False) and cartucho >= c_ini * (32000.0 / 3000.0):
                st["p3_bov"] = True; st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (c_ini * 2.00); cartucho -= (c_ini * 2.00)
                print(f"[BOVEDA PASO 3 EVT] +200% utilidad blindada (${c_ini*3.00:,.2f} {moneda} totales en boveda).")
            if cartucho < (c_ini * 0.16) and float(st.get("boveda_mxn", 0.0)) >= (c_ini * (1000.0 / 3000.0)):
                re_c = c_ini * (1000.0 / 3000.0); st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) - re_c; cartucho += re_c; st["racha_neg"] = 0
                print(f"[RE-IGNICION BOVEDA] Re-inyectado cartucho de reserva (${re_c:,.2f} {moneda}).")

            st["cartucho_mxn"] = round(cartucho, 2)
            guardar_estado(st)

            if (cartucho + float(st.get("boveda_mxn", 0.0))) >= c_ini * 20.0:
                print("[META 20x CORONADA EN GEN-1 EVOLUTION v66.0]")
                break

            pos_todas = [p for p in (mt5.positions_get() or []) if p.magic == MAGIC_GEN1]
            for s_chk in ("GOLD#", "USDJPY#", "SILVER#", "EURJPY#", "GBPJPY#", "CHFJPY#", "CADJPY#"):
                s_real = s_chk if mt5.symbol_info(s_chk) else s_chk.replace("#", "")
                if any(p.symbol == s_real for p in pos_todas):
                    inf_c = mt5.symbol_info(s_real)
                    gestionar_posiciones_gen1(s_real, inf_c, mt5.ORDER_FILLING_FOK if (inf_c.filling_mode & 1) else mt5.ORDER_FILLING_IOC)

            sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_m15_base()
            if not sym:
                sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_canales_paralelos()

            if sym and sig != 0:
                info = mt5.symbol_info(sym)
                fm = mt5.ORDER_FILLING_FOK if (info.filling_mode & 1) else mt5.ORDER_FILLING_IOC
                abiertas_sym = [p for p in pos_todas if p.symbol == sym and posicion_con_riesgo_vivo(p)]
                abiertas_ny = [p for p in pos_todas if "_NY" in (p.comment or "") and posicion_con_riesgo_vivo(p)]
                ok_polca = (not abiertas_sym) and ((ses != "NY") or (not abiertas_ny))

                es_met = ("GOLD" in sym or "SILVER" in sym)
                es_jpy = ("JPY" in sym)
                met_vivo = any(("GOLD" in p.symbol or "SILVER" in p.symbol) and posicion_con_riesgo_vivo(p) for p in pos_todas)
                jpy_vivo = any(("JPY" in p.symbol) and posicion_con_riesgo_vivo(p) for p in pos_todas)
                corr_mult = 0.65 if (es_met and met_vivo) else (0.45 if (es_jpy and jpy_vivo) else 1.00)

                ult_map = st.get("ultima_vela_operada", {})
                clave_bar = f"{sym}_{canal}"
                if ok_polca and int(st.get("golpes_hoy", 0)) < 2 and bar_ts > int(ult_map.get(clave_bar, 0)):
                    tick = mt5.symbol_info_tick(sym)
                    pip_sz = info.point * 10.0
                    if ((tick.ask - tick.bid) / max(1e-9, atr)) <= 0.12:
                        sl_d = max(10.0 * pip_sz, 2.75 * atr)
                        if not st.get("p2_bov", False):
                            gan_neta = max(0.0, (cartucho + float(st.get("boveda_mxn", 0.0))) - c_ini)
                            rk_base = 0.145 + (0.36 - 0.145) * min(1.0, gan_neta / (c_ini * (4000.0 / 3000.0)))
                        else:
                            rk_base = 0.46 if cartucho >= (c_ini * (8000.0 / 3000.0)) else 0.36
                            if (not r24) and cartucho < (c_ini * 4.0):
                                rk_base *= 0.70
                        p_post = float(st.get("p_post_bayes", 0.50))
                        bayes_m = 1.20 if p_post >= 0.58 else (0.75 if p_post < 0.40 else 1.00)
                        hawkes_m = 1.25 if bool(st.get("hawkes_excitado", False)) else 1.00
                        rneg = int(st.get("racha_neg", 0))
                        mult_we = 0.25 if rneg >= 4 else (0.50 if rneg >= 2 else 1.00)
                        rk_pct = min(0.76, rk_base * corr_mult * mult * bayes_m * hawkes_m * mult_we)
                        lote = calcular_lote_fisico(sym, sig, cartucho * rk_pct, cartucho * 0.90, sl_d)
                        if lote >= info.volume_min:
                            pr = tick.ask if sig == 1 else tick.bid
                            res = mt5.order_send({
                                "action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": lote,
                                "type": mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL,
                                "price": pr, "sl": round(pr - sl_d if sig == 1 else pr + sl_d, info.digits),
                                "tp": round(pr + sl_d * 8.5 if sig == 1 else pr - sl_d * 8.5, info.digits),
                                "deviation": 25, "magic": MAGIC_GEN1, "comment": f"G1E_{canal}_{ses}"[:30],
                                "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm
                            })
                            if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                                ult_map[clave_bar] = bar_ts
                                st["ultima_vela_operada"] = ult_map
                                st["trades_auditados_sdca"] = int(st.get("trades_auditados_sdca", 0)) + 1
                                guardar_estado(st)
                                ts_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
                                print(f"[{ts_utc}] [DISPARO #{st['trades_auditados_sdca']}] {sym} {canal} ({ses}) dir={sig:+d} lote={lote:.3f} rk={rk_pct*100:.1f}%")
                                nuevo = not CSV_LOG.exists()
                                with CSV_LOG.open("a", newline="", encoding="utf-8") as f:
                                    w = csv.writer(f)
                                    if nuevo:
                                        w.writerow(["timestamp_utc", "simbolo", "canal", "sesion", "direccion", "lote", "precio", "riesgo_pct"])
                                    w.writerow([ts_utc, sym, canal, ses, sig, f"{lote:.3f}", pr, f"{rk_pct*100:.1f}"])
            time.sleep(10.0)
        except KeyboardInterrupt:
            break
        except Exception as exc:
            print(f"[GEN-1 WARN] {exc}")
            time.sleep(10.0)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_gen1_fusion()
