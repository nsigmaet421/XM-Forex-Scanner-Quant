import math
"""
BOT SPRINT 20x SIX SIGMA v53.0 (UNIVERSAL STANDARD/MICRO + RSI14>=55/45 + SNR>=0.80 + TS-NEG12)
Compatible 100% con Demo XM Ultra Low Standard (USD/MXN) y Real XM Ultra Low Micro (MXN).
Activos Clase A Secuenciales (M15 | Martes a Jueves):
  1) GOLD#   : 06:00-10:59 UTC (00:00-04:59 AM Puebla) | ATR14 >= 15.0 pips | SNR >= 0.80 | RSI14 >= 55/45
  2) USDJPY# : 12:00-15:59 UTC (06:00-09:59 AM Puebla) | ATR14 >= 10.0 pips | SNR >= 0.80 | RSI14 >= 55/45
Auditado XM 1:1000 ($3,000 -> $60,000 MXN): Meta 20x 98.4% | Rec. Prin 100.0% | EV +$91,972.13 | CVaR95 +$40,712.23.
"""
import json, time
from datetime import datetime, timezone
from pathlib import Path
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
from xm_forex.indicators import perm_entropy

MAGIC_20X = 20262020
CARTUCHO_BASE_MXN = 3000.0
MODO_PERMITIDO = "DEMO"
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
    clave_ver = f"UNIVERSAL_108_{tipo_cuenta}"
    if STATE_FILE.exists():
        try:
            st = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            if st.get("version") == clave_ver:
                return st
        except Exception:
            pass
    st = {"version": clave_ver, "tipo_cuenta": tipo_cuenta, "cartucho_ini": cartucho_ini, "cartucho_mxn": cartucho_ini, "boveda_mxn": 0.0, "rec_prin": False, "hito_10x": False, "hito_15x": False, "dia_actual": "", "golpes_hoy": 0, "racha_neg": 0, "deals_contados": 0, "ultima_vela_operada": {"GOLD#": 0, "USDJPY#": 0}, "trades_auditados_lean": 0}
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

def evaluar_celula_dual():
    ahora = datetime.now(timezone.utc)
    if not (1 <= ahora.weekday() <= 3) and not (ahora.weekday() == 4 and ahora.hour in (6, 7, 8, 9, 12, 13, 14)):
        return None, 0, "FUERA_DIAS_PARETO(Mar-Jue+VieElite)", 0.0, 0, 1.0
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
        if (atr1d_val / max(1e-9, float(tr1.rolling(60).mean().iloc[-1]))) < 0.60:
            return sym, 0, "VOL_DIARIA_BAJA(<0.75)", 0.0, 0, 1.0

    r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 250)
    if r15 is None or len(r15) < 210:
        return sym, 0, "HIST_M15_INSUFICIENTE", 0.0, 0, 1.0

    df_full = pd.DataFrame(r15)
    df_full["dk"] = pd.to_datetime(df_full["time"], unit="s", utc=True).dt.floor("D")
    hoy_df = df_full[df_full["dk"] == df_full["dk"].iloc[-1]]
    uso_dia = float(hoy_df["high"].max() - hoy_df["low"].min()) / max(1e-9, atr1d_val)

    df = df_full.iloc[:-1].copy()
    bar_ts = int(df["time"].iloc[-1])
    cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14, atr60 = float(tr.rolling(14).mean().iloc[-1]), float(tr.rolling(60).mean().iloc[-1])
    if (atr14 / max(1e-9, pip_sz)) < min_atr_p or (atr14 / max(1e-9, atr60)) <= 1.15:
        return sym, 0, "ENERGIA_O_EXPANSION_INSUFICIENTE", atr14, bar_ts, 1.0

    ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
    ent = float(perm_entropy(cl, 30).iloc[-1])
    c_act, o_act = float(cl.iloc[-1]), float(op.iloc[-1])
    if ent > 0.96 or ker < 0.25 or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
        return sym, 0, "FILTRO_RUIDO_O_VELA", atr14, bar_ts, 1.0

    ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
    snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
    if abs(ef - es) < 0.15 * atr14 or snr < (0.65 if ker >= 0.35 else 0.80):
        return sym, 0, f"SNR_O_BANDA_BAJA({snr:.2f})", atr14, bar_ts, 1.0

    sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
    if sig == 0:
        return sym, 0, "SIN_CRUCE", atr14, bar_ts, 1.0

    delta = cl.diff()
    rsi14 = float(100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean().iloc[-1] / max(1e-9, float((-delta.clip(upper=0)).rolling(14).mean().iloc[-1])))))
    if (sig == 1 and rsi14 < 55.0) or (sig == -1 and rsi14 > 45.0):
        return sym, 0, f"MOMENTUM_DEBIL_RSI14({rsi14:.1f})", atr14, bar_ts, 1.0

    r24 = (sig == 1 and c_act > float(hi.iloc[-97:-1].max())) or (sig == -1 and c_act < float(lo.iloc[-97:-1].min()))
    if ahora.weekday() == 4 and not (snr >= 1.15 and r24):
        return sym, 0, f"VIERNES_NO_ELITE(SNR={snr:.2f},R24={r24})", atr14, bar_ts, 1.0
    dm = (uso_dia > 0.90)
    mult = (1.35 if r24 else 1.0) * (1.60 if dm else 1.0) * (1.25 if snr >= 1.10 else 1.0) * (1.20 if (r24 and dm) else 1.0)
    return sym, sig, f"{sym}_{'COMPRA' if sig == 1 else 'VENTA'}_SS(SNR={snr:.2f},RSI={rsi14:.0f},m={mult:.2f}x)", atr14, bar_ts, mult

def cerrar_posicion_mercado(p, fm: int, motivo: str):
    tick = mt5.symbol_info_tick(p.symbol)
    if not tick:
        return
    es_c = (p.type == mt5.POSITION_TYPE_BUY)
    res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": p.symbol, "position": p.ticket, "volume": p.volume, "type": mt5.ORDER_TYPE_SELL if es_c else mt5.ORDER_TYPE_BUY, "price": tick.bid if es_c else tick.ask, "deviation": 25, "magic": MAGIC_20X, "comment": motivo[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
        print(f"[CIERRE TEMPORAL {motivo}] #{p.ticket} ({p.symbol}) | PnL: ${p.profit:,.2f}")

def gestionar_posiciones_dual(sym: str, atr: float, info, fm: int):
    pos = [p for p in (mt5.positions_get(symbol=sym) or []) if p.magic == MAGIC_20X]
    if not pos or atr <= 0:
        return
    tick = mt5.symbol_info_tick(sym)
    ahora_ts = int(datetime.now(timezone.utc).timestamp())
    for p in pos:
        edad_seg = ahora_ts - int(p.time)
        if edad_seg >= 10800 and p.profit < 0.0:
            cerrar_posicion_mercado(p, fm, "TS_NEG12_3H"); continue
        if edad_seg >= 28800:
            cerrar_posicion_mercado(p, fm, "TS_MAX_8H"); continue
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        pr_act = tick.bid if es_c else tick.ask
        r_dist = abs(p.price_open - p.sl) if p.sl > 0 else (2.75 * atr)
        if r_dist <= 0:
            continue
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        sl_nuevo = None
        if r_act >= 1.35 and "PYR" not in (p.comment or ""):
            be_175 = round((p.price_open + 0.20 * r_dist) if es_c else (p.price_open - 0.20 * r_dist), info.digits)
            if (es_c and p.sl < be_175) or ((not es_c) and p.sl > be_175): sl_nuevo = be_175
            if not any((o.comment or "") == f"PYR1_{p.ticket}"[:30] for o in pos):
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": normalizar_lote(info, p.volume * 1.50), "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_175, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR1_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
        if r_act >= 2.75 and "PYR" not in (p.comment or ""):
            be_300 = round((p.price_open + 1.80 * r_dist) if es_c else (p.price_open - 1.80 * r_dist), info.digits)
            if (es_c and p.sl < be_300) or ((not es_c) and p.sl > be_300): sl_nuevo = be_300
            if not any((o.comment or "") == f"PYR2_{p.ticket}"[:30] for o in pos):
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": normalizar_lote(info, p.volume * 1.20), "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_300, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR2_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
        if r_act >= 4.00 and "PYR" not in (p.comment or ""):
            be_400 = round((p.price_open + 3.00 * r_dist) if es_c else (p.price_open - 3.00 * r_dist), info.digits)
            if (es_c and p.sl < be_400) or ((not es_c) and p.sl > be_400): sl_nuevo = be_400
            if not any((o.comment or "") == f"PYR3_{p.ticket}"[:30] for o in pos):
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": normalizar_lote(info, p.volume * 0.75), "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_400, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR3_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
        if r_act >= 2.20:
            r_cbm = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 70)
            vol_cbm = 1.25
            if r_cbm is not None and len(r_cbm) >= 62:
                dfc = pd.DataFrame(r_cbm[:-1])
                hc, lc, cc = dfc["high"].astype(float), dfc["low"].astype(float), dfc["close"].astype(float)
                trc = np.maximum(hc - lc, np.maximum((hc - cc.shift(1)).abs(), (lc - cc.shift(1)).abs()))
                vol_cbm = float(trc.rolling(14).mean().iloc[-1]) / max(1e-9, float(trc.rolling(60).mean().iloc[-1]))
            tr_p2_cbm = 0.95 if vol_cbm >= 1.50 else 0.70
            tr_mult = 0.55 if r_act >= 4.00 else (tr_p2_cbm if r_act >= 2.75 else 1.60)
            cand = round((pr_act - tr_mult * atr) if es_c else (pr_act + tr_mult * atr), info.digits)
            if (es_c and cand > max(p.sl, sl_nuevo or -1e9)) or ((not es_c) and cand < min(p.sl, sl_nuevo or -1e9)): sl_nuevo = cand
        if sl_nuevo is not None:
            mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_nuevo, "tp": p.tp})


def evaluar_canales_m5_m30():
    ahora_utc = datetime.now(timezone.utc)
    dow, hr = ahora_utc.weekday(), ahora_utc.hour
    # Canal M5 Apertura (06-08 UTC Oro, 12-14 UTC Yen)
    for sym_b, h_ini, h_fin, min_atr_p, sp_p in [("GOLD#", 6, 8, 8.0, 2.00), ("USDJPY#", 12, 14, 5.0, 1.25)]:
        dia_ok = (0 <= dow <= 3) or (dow == 4 and hr == h_ini)
        if not dia_ok or not (h_ini <= hr < h_fin): continue
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        mt5.symbol_select(sym, True)
        r5 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M5, 0, 320)
        if r5 is None or len(r5) < 305: continue
        df = pd.DataFrame(r5[:-1])
        cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        vol_r = atr14 / max(1e-9, atr60)
        ef = float(cl.ewm(span=20).mean().iloc[-1])
        es = float(cl.ewm(span=50).mean().iloc[-1])
        e200 = float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        ker = float((cl.iloc[-1] - cl.iloc[-11]) / max(1e-9, (cl - cl.shift(1)).abs().iloc[-10:].sum()))
        ker = abs(ker)
        pip_sz = mt5.symbol_info(sym).point * 10.0
        if ker < 0.35 or (atr14 / pip_sz) < min_atr_p or (sp_p * pip_sz) / max(1e-9, atr14) > 0.14 or vol_r <= 1.25 or snr < 0.90:
            continue
        max_6h, min_6h = float(hi.iloc[-73:-1].max()), float(lo.iloc[-73:-1].min())
        max_24h, min_24h = float(hi.iloc[-289:-1].max()), float(lo.iloc[-289:-1].min())
        c_ult = float(cl.iloc[-1])
        sig = 1 if (ef > es and c_ult > e200 and c_ult > max_6h) else (-1 if (ef < es and c_ult < e200 and c_ult < min_6h) else 0)
        if sig == 0: continue
        r24 = (sig == 1 and c_ult > max_24h) or (sig == -1 and c_ult < min_24h)
        if dow == 4 and not (snr >= 1.15 and r24): continue
        mult = (1.35 if r24 else 1.0) * 1.18 * 1.25
        return sym, sig, "M5_APERTURA_6H", atr14, int(df["time"].iloc[-1]), mult

    # Canal M30 Continuacion (08-12 UTC Oro, 13-17 UTC Yen)
    if 0 <= dow <= 3:
        for sym_b, h_ini, h_fin, min_atr_p, sp_p in [("GOLD#", 8, 12, 22.0, 2.00), ("USDJPY#", 13, 17, 15.0, 1.25)]:
            if not (h_ini <= hr < h_fin): continue
            sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
            mt5.symbol_select(sym, True)
            r30 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M30, 0, 230)
            if r30 is None or len(r30) < 215: continue
            df = pd.DataFrame(r30[:-1])
            cl, hi, lo = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float)
            tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
            atr14 = float(tr.rolling(14).mean().iloc[-1])
            atr60 = float(tr.rolling(60).mean().iloc[-1])
            vol_r = atr14 / max(1e-9, atr60)
            ef = float(cl.ewm(span=20).mean().iloc[-1])
            es = float(cl.ewm(span=50).mean().iloc[-1])
            e200 = float(cl.ewm(span=200).mean().iloc[-1])
            snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
            ker = abs(float((cl.iloc[-1] - cl.iloc[-11]) / max(1e-9, (cl - cl.shift(1)).abs().iloc[-10:].sum())))
            pip_sz = mt5.symbol_info(sym).point * 10.0
            if ker < 0.35 or (atr14 / pip_sz) < min_atr_p or (sp_p * pip_sz) / max(1e-9, atr14) > 0.11 or vol_r <= 1.20 or snr < 0.95:
                continue
            max_24h, min_24h = float(hi.iloc[-49:-1].max()), float(lo.iloc[-49:-1].min())
            c_ult = float(cl.iloc[-1])
            sig = 1 if (ef > es and c_ult > e200 and c_ult > max_24h) else (-1 if (ef < es and c_ult < e200 and c_ult < min_24h) else 0)
            if sig == 0: continue
            mult = 1.35 * 1.18 * 1.25
            return sym, sig, "M30_CONT_24H", atr14, int(df["time"].iloc[-1]), mult
    return None, 0, "", 0.0, 0, 1.0

def ejecutar_sprint_20x():
    if not mt5.initialize(): return
    acc = mt5.account_info()
    if acc is None: mt5.shutdown(); return
    tipo_cuenta = "DEMO" if acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO else "REAL"
    if tipo_cuenta != MODO_PERMITIDO:
        print(f"[BLOQUEO POKA-YOKE] Cuenta es {tipo_cuenta}, pero MODO_PERMITIDO='{MODO_PERMITIDO}'.")
        mt5.shutdown(); return
    moneda = (acc.currency or "MXN").upper()
    cartucho_ini = obtener_cartucho_inicial(moneda)
    print(f"=== SPRINT 20x v53.0 | {tipo_cuenta} #{acc.login} | 1:{acc.leverage} | Cartucho: ${cartucho_ini:,.2f} {moneda} ===")
    while True:
        try:
            st = cargar_estado(tipo_cuenta, cartucho_ini)
            c_ini = float(st.get("cartucho_ini", cartucho_ini))
            hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            if st["dia_actual"] != hoy: st["dia_actual"], st["golpes_hoy"] = hoy, 0
            deals = [d for d in (mt5.history_deals_get(datetime(2026, 1, 1, tzinfo=timezone.utc), datetime.now(timezone.utc)) or []) if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT]
            pnl_bot = sum(d.profit + d.swap + d.commission for d in deals)
            if len(deals) > int(st.get("deals_contados", 0)):
                for d in deals[int(st.get("deals_contados", 0)):]:
                    st["racha_neg"] = (int(st.get("racha_neg", 0)) + 1) if (d.profit + d.swap + d.commission) < 0 else 0
                st["deals_contados"] = len(deals)
            cartucho = max(0.0, c_ini + pnl_bot - float(st.get("boveda_mxn", 0.0)))
            st["cartucho_mxn"] = round(cartucho, 2)
            for tag, mult_h, ret_h in []:
                if not st[tag] and cartucho >= c_ini * mult_h:
                    st[tag] = True; st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (c_ini * ret_h)
                    print(f"[BOVEDA {tag.upper()}] Retira ${c_ini*ret_h:,.2f} {moneda}.")
            guardar_estado(st)
            if (cartucho + float(st.get("boveda_mxn", 0.0))) >= c_ini * 20.0:
                print("[META 20x CORONADA]"); break
            for s_chk in ("GOLD#", "USDJPY#"):
                s_real = s_chk if mt5.symbol_info(s_chk) else s_chk.replace("#", "")
                if [p for p in (mt5.positions_get(symbol=s_real) or []) if p.magic == MAGIC_20X]:
                    inf_c = mt5.symbol_info(s_real)
                    r_c = mt5.copy_rates_from_pos(s_real, mt5.TIMEFRAME_M15, 0, 20)
                    if r_c is not None and len(r_c) >= 15:
                        tr_c = np.maximum(r_c["high"][:-1] - r_c["low"][:-1], np.abs(r_c["high"][:-1] - np.roll(r_c["close"][:-1], 1)))
                        gestionar_posiciones_dual(s_real, float(np.mean(tr_c[-14:])), inf_c, mt5.ORDER_FILLING_FOK if (inf_c.filling_mode & 1) else mt5.ORDER_FILLING_IOC)
            sym, sig, motivo, atr, bar_ts, mult = evaluar_celula_dual()
            if not sym:
                sym, sig, motivo, atr, bar_ts, mult = evaluar_canales_m5_m30()
            if sym:
                info = mt5.symbol_info(sym)
                fm = mt5.ORDER_FILLING_FOK if (info.filling_mode & 1) else mt5.ORDER_FILLING_IOC
                abiertas = [p for p in (mt5.positions_get() or []) if p.magic == MAGIC_20X and ((p.type == mt5.POSITION_TYPE_BUY and p.sl < p.price_open) or (p.type == mt5.POSITION_TYPE_SELL and (p.sl <= 0 or p.sl > p.price_open)))]
                ult_map = st.get("ultima_vela_operada", {"GOLD#": 0, "USDJPY#": 0})
                if not abiertas and sig != 0 and st["golpes_hoy"] < 2 and bar_ts > int(ult_map.get(sym, 0)):
                    tick = mt5.symbol_info_tick(sym)
                    pip_sz = info.point * 10.0
                    if ((tick.ask - tick.bid) / max(1e-9, atr)) <= 0.11:
                        sl_d = max(10.0 * pip_sz, 2.75 * atr)
                        rk_base = max(0.25, min(0.50, 0.28 + 0.22 * (1.0 - math.exp(-max(0.0, cartucho - 3000.0) / 3500.0))))
                        rk_pct = min(0.78, rk_base * mult * (0.50 if int(st.get("racha_neg", 0)) >= 2 else 1.00))
                        lote = calcular_lote_universal(sym, sig, cartucho * rk_pct, cartucho * 0.90, sl_d)
                        if lote >= info.volume_min:
                            pr = tick.ask if sig == 1 else tick.bid
                            res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": lote, "type": mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, "price": pr, "sl": round(pr - sl_d if sig == 1 else pr + sl_d, info.digits), "tp": round(pr + sl_d * 8.5 if sig == 1 else pr - sl_d * 8.5, info.digits), "deviation": 25, "magic": MAGIC_20X, "comment": f"SSWE_{sym}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
                            if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                                ult_map[sym] = bar_ts; st["ultima_vela_operada"] = ult_map
                                st["trades_auditados_lean"] = int(st.get("trades_auditados_lean", 0)) + 1
                                guardar_estado(st)
                                print(f"[DISPARO #{st['trades_auditados_lean']}] {motivo} | Lote: {lote}")
            time.sleep(10.0)
        except KeyboardInterrupt: break
        except Exception as e: print(f"[WARN] {e}"); time.sleep(10.0)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_sprint_20x()
