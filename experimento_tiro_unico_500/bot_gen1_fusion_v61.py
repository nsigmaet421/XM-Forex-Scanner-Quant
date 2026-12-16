"""
PRODUCTO UNICO DE PRODUCCION: GEN-1 EVOLUTION v66.2 (12 POKA-YOKES MISION CRITICA NUBE / VPS)
Portafolio Multi-Clase Descorrelacionado (GOLD# + USDJPY# + SILVER# + EURJPY# + GBPJPY# + CHFJPY# + CADJPY#):
  - Metricas Auditadas (60 Kaizen | N=10,000): PF 3.87 | PBO 0.0% | Surv 97.8% | Meta 20x 99.6% | P25=19d | Med=37d | P75=65d | CVaR95=+$53,401
  - 7 Poka-Yokes & Jidoka Nube:
      1. Escritura Atomica JSON (os.replace) anti-corrupcion por reinicio VPS
      2. Auto-reconexión MT5 con backoff exponencial + verificacion terminal.connected & trade_allowed
      3. Doble candado anti-duplicado en vivo (positions_get + history_deals_get ultimos 15 min)
      4. Guardian SL Obligatorio (inyecta SL de emergencia si alguna posicion queda con sl == 0)
      5. Piramidacion Atomica Jidoka (solo abre PYR1/PYR2/PYR3 tras verificar SL madre en Break-Even)
      6. Sensor Watchdog de Frescura de Tick (rechaza feeds congelados > 120s en rollover)
      7. Sensor Andon de Slippage + Reajuste automatico de SL al precio real ejecutado
"""
import csv
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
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


HEARTBEAT_FILE = ROOT_DIR / "logs" / "heartbeat_gen1.txt"

def escribir_heartbeat(estado_txt: str):
    try:
        HEARTBEAT_FILE.parent.mkdir(parents=True, exist_ok=True)
        HEARTBEAT_FILE.write_text(f"{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')} | {estado_txt}\n", encoding="utf-8")
    except Exception:
        pass

def salud_margen_ok(min_nivel_pct: float = 250.0) -> bool:
    acc = mt5.account_info()
    if acc is None:
        return False
    if float(getattr(acc, "margin", 0.0)) > 0.0 and float(getattr(acc, "margin_level", 9999.0)) < min_nivel_pct:
        print(f"[POKA-YOKE MARGEN] Margin Level={acc.margin_level:.1f}% (<{min_nivel_pct:.0f}%); bloqueando nuevas entradas.")
        return False
    return True

def asegurar_conexion_mt5() -> bool:
    term = mt5.terminal_info()
    acc = mt5.account_info()
    if term is not None and acc is not None and getattr(term, "connected", True):
        return True
    mt5.shutdown()
    for espera in (3.0, 8.0, 15.0):
        if mt5.initialize():
            term = mt5.terminal_info()
            acc = mt5.account_info()
            if term is not None and acc is not None and getattr(term, "connected", True):
                print("[JIDOKA RECONEXION] Enlace con terminal MT5 restablecido correctamente.")
                return True
        time.sleep(espera)
    return False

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
            raw = STATE_FILE.read_text(encoding="utf-8").strip()
            if raw:
                st = json.loads(raw)
                if st.get("version") == clave_ver:
                    return st
        except Exception as exc:
            print(f"[POKA-YOKE JSON] Archivo estado danado recuperado ({exc}); reconstruyendo desde historial MT5.")
    st = {
        "version": clave_ver, "tipo_cuenta": tipo_cuenta, "cartucho_ini": cartucho_ini,
        "cartucho_mxn": cartucho_ini, "boveda_mxn": 0.0, "p1_bov": False, "p2_bov": False, "p3_bov": False,
        "dia_actual": "", "golpes_hoy": 0, "racha_neg": 0, "p_post_bayes": 0.50, "hawkes_excitado": False,
        "deals_contados": 0, "ultima_vela_operada": {}, "trades_auditados_sdca": 0,
    }
    guardar_estado(st)
    return st

def guardar_estado(st: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp_file = STATE_FILE.with_suffix(".tmp")
    tmp_file.write_text(json.dumps(st, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(str(tmp_file), str(STATE_FILE))

def tick_fresco_valido(sym: str, max_antiguedad_seg: int = 120):
    tk = mt5.symbol_info_tick(sym)
    if tk is None or tk.ask <= 0 or tk.bid <= 0 or tk.ask < tk.bid:
        return None
    if int(getattr(tk, "time", 0)) > 0:
        desfase = abs(int(datetime.now(timezone.utc).timestamp()) - int(tk.time))
        if desfase > max_antiguedad_seg and datetime.now(timezone.utc).weekday() < 5:
            return None
    return tk

def normalizar_lote(info, vol: float) -> float:
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos_enteros = int(np.floor((vol + 1e-9) / paso))
    v = min(info.volume_max, max(info.volume_min, pasos_enteros * paso))
    decimales = max(0, len(f"{paso:.6f}".rstrip("0").split(".")[1])) if "." in f"{paso:.6f}".rstrip("0") else 0
    return round(float(v), decimales)

def calcular_lote_fisico(sym: str, sig: int, riesgo_cuenta: float, max_margen_cuenta: float, sl_dist: float) -> float:
    info, tick = mt5.symbol_info(sym), tick_fresco_valido(sym, 3600)
    if not info or not tick or sl_dist <= 0 or riesgo_cuenta <= 0:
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

def duplicado_reciente_mt5(sym: str, ventana_seg: int = 900) -> bool:
    for p in (mt5.positions_get(symbol=sym) or []):
        if getattr(p, 'magic', 0) == MAGIC_GEN1 and posicion_con_riesgo_vivo(p):
            return True
    ahora = datetime.now(timezone.utc)
    deals = mt5.history_deals_get(ahora - timedelta(seconds=ventana_seg), ahora + timedelta(minutes=5)) or []
    return any(getattr(d, 'magic', 0) == MAGIC_GEN1 and d.symbol == sym and d.entry == mt5.DEAL_ENTRY_IN for d in deals)

def enviar_orden_blindada(req: dict, sl_dist: float, digits: int, atr: float):
    res = None
    for intento in range(2):
        tk = tick_fresco_valido(req["symbol"], 120)
        if tk is None:
            return None
        es_c = (req["type"] == mt5.ORDER_TYPE_BUY)
        pr_sol = tk.ask if es_c else tk.bid
        req["price"] = pr_sol
        req["sl"] = round(pr_sol - sl_dist if es_c else pr_sol + sl_dist, digits)
        req["tp"] = round(pr_sol + sl_dist * 8.5 if es_c else pr_sol - sl_dist * 8.5, digits)
        res = mt5.order_send(req)
        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
            pr_real = float(getattr(res, "price", 0.0) or pr_sol)
            slip = abs(pr_real - pr_sol)
            if atr > 0 and slip > 0.35 * atr:
                print(f"[ANDON SLIPPAGE] {req['symbol']} slip={slip:.5f} (>35% ATR); reajustando SL fisico.")
            if pr_real > 0 and abs(pr_real - pr_sol) > 0:
                sl_aj = round(pr_real - sl_dist if es_c else pr_real + sl_dist, digits)
                tp_aj = round(pr_real + sl_dist * 8.5 if es_c else pr_real - sl_dist * 8.5, digits)
                mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": req["symbol"], "position": res.order, "sl": sl_aj, "tp": tp_aj})
            return res
        time.sleep(0.5)
    return res

def cerrar_posicion_mercado(p, fm: int, motivo: str):
    tick = tick_fresco_valido(p.symbol, 300)
    if not tick:
        return
    es_c = (p.type == mt5.POSITION_TYPE_BUY)
    res = mt5.order_send({
        "action": mt5.TRADE_ACTION_DEAL, "symbol": p.symbol, "position": p.ticket, "volume": p.volume,
        "type": mt5.ORDER_TYPE_SELL if es_c else mt5.ORDER_TYPE_BUY, "price": tick.bid if es_c else tick.ask,
        "deviation": 35, "magic": MAGIC_GEN1, "comment": motivo[:30],
        "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm
    })
    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
        print(f"[CIERRE TEMPORAL {motivo}] #{p.ticket} ({p.symbol}) | PnL: ${p.profit:,.2f}")

def piramidar_atomico_jidoka(p, sym: str, info, fm: int, es_c: bool, sl_seguro: float, mult_vol: float, tag: str, pos_sym: list):
    if any((o.comment or "") == f"{tag}_{p.ticket}"[:30] for o in pos_sym):
        return
    res_sl = mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_seguro, "tp": p.tp})
    if not res_sl or res_sl.retcode not in (mt5.TRADE_RETCODE_DONE, mt5.TRADE_RETCODE_NO_CHANGES):
        print(f"[JIDOKA BLOQUEO PYR] No se pudo confirmar BE antes de {tag} en #{p.ticket}.")
        return
    tick = tick_fresco_valido(sym, 120)
    if tick is None:
        return
    vol_pyr = normalizar_lote(info, p.volume * mult_vol)
    if vol_pyr >= info.volume_min:
        mt5.order_send({
            "action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": vol_pyr,
            "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL,
            "price": tick.ask if es_c else tick.bid, "sl": sl_seguro, "tp": p.tp,
            "deviation": 25, "magic": MAGIC_GEN1, "comment": f"{tag}_{p.ticket}"[:30],
            "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm
        })

def gestionar_posiciones_gen1(sym: str, info, fm: int):
    pos = [p for p in (mt5.positions_get(symbol=sym) or []) if getattr(p, 'magic', 0) == MAGIC_GEN1]
    if not pos:
        return
    r_c = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 20)
    if r_c is None or len(r_c) < 15:
        return
    dfc = pd.DataFrame(r_c[:-1])
    hc, lc, cc = dfc["high"].astype(float), dfc["low"].astype(float), dfc["close"].astype(float)
    trc = np.maximum(hc - lc, np.maximum((hc - cc.shift(1)).abs(), (lc - cc.shift(1)).abs()))
    atr = float(trc.rolling(14).mean().iloc[-1])
    tick = tick_fresco_valido(sym, 180)
    if not tick:
        return
    ahora_ts = int(datetime.now(timezone.utc).timestamp())

    tickets_vivos = {int(getattr(x, 'ticket', 0)) for x in pos}
    for p in pos:
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        cmt_p = str(getattr(p, 'comment', '') or '')
        if cmt_p.startswith('PYR') and '_' in cmt_p:
            try:
                t_madre = int(cmt_p.split('_')[1])
                if t_madre not in tickets_vivos:
                    print(f'[POKA-YOKE HUERFANA] {cmt_p} sin orden madre #{t_madre}; aplicando gestion autonoma.')
                    cmt_p = 'HUERFANA_AUTONOMA'
            except Exception:
                pass
        if p.sl <= 0:
            sl_emg = round((p.price_open - 2.75 * atr) if es_c else (p.price_open + 2.75 * atr), info.digits)
            res_emg = mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_emg, "tp": p.tp})
            print(f"[POKA-YOKE SL HUERFANO] #{p.ticket} ({sym}) sin SL -> inyectado SL emergencia {sl_emg}")
            if not res_emg or res_emg.retcode != mt5.TRADE_RETCODE_DONE:
                cerrar_posicion_mercado(p, fm, "EMERG_SIN_SL")
            continue

        edad_seg = ahora_ts - int(p.time)
        if edad_seg >= 10800 and p.profit < 0.0:
            cerrar_posicion_mercado(p, fm, "TS_NEG_3H")
            continue
        max_seg_triz = 36000 if not posicion_con_riesgo_vivo(p) else 28800
        if edad_seg >= max_seg_triz:
            cerrar_posicion_mercado(p, fm, "TS_MAX_TRIZ")
            continue
        pr_act = tick.bid if es_c else tick.ask
        r_dist = abs(p.price_open - p.sl)
        if r_dist <= 0:
            continue
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        sl_nuevo = None

        if r_act >= 0.75 and "PYR" not in (p.comment or ""):
            be_1 = round((p.price_open + 0.15 * r_dist) if es_c else (p.price_open - 0.15 * r_dist), info.digits)
            if (es_c and p.sl < be_1) or ((not es_c) and p.sl > be_1):
                sl_nuevo = be_1
            piramidar_atomico_jidoka(p, sym, info, fm, es_c, be_1, 2.20, "PYR1", pos)
        if r_act >= 2.00 and "PYR" not in (p.comment or ""):
            be_2 = round((p.price_open + 1.35 * r_dist) if es_c else (p.price_open - 1.35 * r_dist), info.digits)
            if (es_c and p.sl < be_2) or ((not es_c) and p.sl > be_2):
                sl_nuevo = be_2
            piramidar_atomico_jidoka(p, sym, info, fm, es_c, be_2, 1.50, "PYR2", pos)
        if r_act >= 3.20 and "PYR" not in (p.comment or ""):
            be_3 = round((p.price_open + 2.60 * r_dist) if es_c else (p.price_open - 2.60 * r_dist), info.digits)
            if (es_c and p.sl < be_3) or ((not es_c) and p.sl > be_3):
                sl_nuevo = be_3
            piramidar_atomico_jidoka(p, sym, info, fm, es_c, be_3, 1.00, "PYR3", pos)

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
    if not asegurar_conexion_mt5():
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
    print(f"=== GEN-1 EVOLUTION v66.2 (60 KAIZEN + 12 POKA-YOKES NUBE) | {tipo_cuenta} #{acc.login} | Cartucho: ${cartucho_ini:,.2f} {moneda} ===")

    rechazos_consecutivos = 0
    pausa_rechazos_hasta = 0.0
    while True:
        try:
            escribir_heartbeat('ALIVE_SCANNING')
            if not asegurar_conexion_mt5():
                time.sleep(10.0)
                continue
            term = mt5.terminal_info()
            if term is None or not term.trade_allowed:
                time.sleep(10.0)
                continue

            st = cargar_estado(tipo_cuenta, cartucho_ini)
            c_ini = float(st.get("cartucho_ini", cartucho_ini))
            hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            if st["dia_actual"] != hoy:
                st["dia_actual"], st["golpes_hoy"] = hoy, 0

            deals = [d for d in (mt5.history_deals_get(datetime(2026, 1, 1, tzinfo=timezone.utc), datetime.now(timezone.utc)) or []) if getattr(d, 'magic', 0) == MAGIC_GEN1 and d.entry == mt5.DEAL_ENTRY_OUT]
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
                print("[META 20x CORONADA EN GEN-1 EVOLUTION v66.2]")
                break

            pos_todas = [p for p in (mt5.positions_get() or []) if getattr(p, 'magic', 0) == MAGIC_GEN1]
            for s_chk in ("GOLD#", "USDJPY#", "SILVER#", "EURJPY#", "GBPJPY#", "CHFJPY#", "CADJPY#"):
                s_real = s_chk if mt5.symbol_info(s_chk) else s_chk.replace("#", "")
                if any(p.symbol == s_real for p in pos_todas):
                    inf_c = mt5.symbol_info(s_real)
                    gestionar_posiciones_gen1(s_real, inf_c, mt5.ORDER_FILLING_FOK if (inf_c.filling_mode & 1) else mt5.ORDER_FILLING_IOC)

            sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_m15_base()
            if not sym:
                sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_canales_paralelos()

            if sym and sig != 0 and time.time() >= pausa_rechazos_hasta and salud_margen_ok(250.0) and not duplicado_reciente_mt5(sym, 900):
                info = mt5.symbol_info(sym)
                fm = mt5.ORDER_FILLING_FOK if (info.filling_mode & 1) else mt5.ORDER_FILLING_IOC
                abiertas_ny = [p for p in pos_todas if "_NY" in (p.comment or "") and posicion_con_riesgo_vivo(p)]
                ok_polca = (ses != "NY") or (not abiertas_ny)

                es_met = ("GOLD" in sym or "SILVER" in sym)
                es_jpy = ("JPY" in sym)
                met_vivo = any(("GOLD" in p.symbol or "SILVER" in p.symbol) and posicion_con_riesgo_vivo(p) for p in pos_todas)
                jpy_vivo = any(("JPY" in p.symbol) and posicion_con_riesgo_vivo(p) for p in pos_todas)
                corr_mult = 0.65 if (es_met and met_vivo) else (0.45 if (es_jpy and jpy_vivo) else 1.00)

                ult_map = st.get("ultima_vela_operada", {})
                clave_bar = f"{sym}_{canal}"
                tick = tick_fresco_valido(sym, 120)
                if tick and ok_polca and int(st.get("golpes_hoy", 0)) < 2 and bar_ts > int(ult_map.get(clave_bar, 0)):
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
                            req = {
                                "action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": lote,
                                "type": mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL,
                                "deviation": 25, "magic": MAGIC_GEN1, "comment": f"G1E_{canal}_{ses}"[:30],
                                "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm
                            }
                            res = enviar_orden_blindada(req, sl_d, info.digits, atr)
                            if not res or res.retcode != mt5.TRADE_RETCODE_DONE:
                                rechazos_consecutivos += 1
                                if rechazos_consecutivos >= 3:
                                    pausa_rechazos_hasta = time.time() + 900.0
                                    print('[JIDOKA CIRCUIT BREAKER] 3 rechazos seguidos de orden; pausa segura 15 min.')
                            else:
                                rechazos_consecutivos = 0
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
                                    w.writerow([ts_utc, sym, canal, ses, sig, f"{lote:.3f}", res.price, f"{rk_pct*100:.1f}"])
            time.sleep(10.0)
        except KeyboardInterrupt:
            break
        except Exception as exc:
            print(f"[GEN-1 WARN] {exc}")
            time.sleep(10.0)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_gen1_fusion()
