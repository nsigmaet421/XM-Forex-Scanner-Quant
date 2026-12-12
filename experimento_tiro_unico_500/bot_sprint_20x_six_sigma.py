"""
BOT SPRINT 20x SIX SIGMA v21.0 (M15-34A / BLINDAJE A+ CONGELADO - REGLA LEAN ACTIVA)
Activo Unico Pareto: USDJPY# (M15 | Lun-Jue 13:00-15:59 UTC / 07:00-09:59 AM Puebla).
Auditado XM 1:1000 ($3,000 -> $60,000 MXN): PF 2.00 | Meta 20x: 77.0% | Rec. Principal: 96.9% | $12k Banco: 81.9% | EV: +$72,646.89 MXN.
REGLA LEAN: No modificar parametros durante 4 semanas (o primeros 20 trades) para auditar slippage real XM.
"""
import json, time
from datetime import datetime, timezone
from pathlib import Path
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from xm_forex.indicators import perm_entropy

MAGIC_20X = 20262020
CARTUCHO_INI = 3000.0  # Cambiar a 1000.0 si el cartucho inicial es de $1,000 MXN
STATE_FILE = Path(__file__).resolve().parent.parent / "logs" / "sprint_20x_state.json"

def cargar_estado() -> dict:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    if STATE_FILE.exists():
        try:
            st = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            if st.get("version") == "M15-34A":
                return st
        except Exception:
            pass
    st = {
        "version": "M15-34A",
        "cartucho_mxn": CARTUCHO_INI,
        "boveda_mxn": 0.0,
        "rec_prin": False,
        "hito_10x": False,
        "dia_actual": "",
        "golpes_hoy": 0,
        "ultima_vela_operada": 0,
        "trades_auditados_lean": 0,
    }
    guardar_estado(st)
    return st

def guardar_estado(st: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(st, indent=2, ensure_ascii=False), encoding="utf-8")

def evaluar_m15_34a(sym: str):
    ahora = datetime.now(timezone.utc)
    if ahora.weekday() >= 4 or not (13 <= ahora.hour < 16):
        return 0, "FUERA_VENTANA_NY(Lun-Jue_13-16UTC)", 0.0, 0

    rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 70)
    if rd1 is not None and len(rd1) >= 62:
        d1_df = pd.DataFrame(rd1[:-1])
        h1, l1, c1 = d1_df["high"].astype(float), d1_df["low"].astype(float), d1_df["close"].astype(float)
        tr1 = np.maximum(h1 - l1, np.maximum((h1 - c1.shift(1)).abs(), (l1 - c1.shift(1)).abs()))
        v1d = float(tr1.rolling(14).mean().iloc[-1]) / max(1e-9, float(tr1.rolling(60).mean().iloc[-1]))
        if v1d < 0.75:
            return 0, f"VOL_DIARIA_BAJA({v1d:.2f}<0.75)", 0.0, 0

    r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 250)
    if r15 is None or len(r15) < 210:
        return 0, "HIST_M15_INSUFICIENTE", 0.0, 0

    df = pd.DataFrame(r15[:-1])
    bar_ts = int(df["time"].iloc[-1])
    cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)

    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = float(tr.rolling(14).mean().iloc[-1])
    atr60 = float(tr.rolling(60).mean().iloc[-1])
    if (atr14 / max(1e-9, atr60)) <= 1.15:
        return 0, "SIN_EXPANSION_M15(<=1.15)", atr14, bar_ts

    ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
    ent = float(perm_entropy(cl, 30).iloc[-1])
    if ent > 0.96 or ker < 0.25:
        return 0, f"RUIDO_SIX_SIGMA(KER={ker:.2f},Ent={ent:.2f})", atr14, bar_ts

    c_act, o_act = float(cl.iloc[-1]), float(op.iloc[-1])
    if abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
        return 0, "VELA_AGOTADA(>0.85ATR)", atr14, bar_ts

    ef = float(cl.ewm(span=20).mean().iloc[-1])
    es = float(cl.ewm(span=50).mean().iloc[-1])
    e200 = float(cl.ewm(span=200).mean().iloc[-1])
    if abs(ef - es) < 0.15 * atr14:
        return 0, "BANDA_MUERTA_SIX_SIGMA(<0.15ATR)", atr14, bar_ts

    sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
    return sig, ("COMPRA_M15_34A" if sig == 1 else ("VENTA_M15_34A" if sig == -1 else "SIN_CRUCE")), atr14, bar_ts

def gestionar_posiciones_34a(sym: str, atr: float, info, fm: int):
    pos = [p for p in (mt5.positions_get(symbol=sym) or []) if p.magic == MAGIC_20X]
    if not pos or atr <= 0:
        return
    tick = mt5.symbol_info_tick(sym)
    for p in pos:
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        pr_act = tick.bid if es_c else tick.ask
        r_dist = abs(p.price_open - p.sl) if p.sl > 0 else (2.5 * atr)
        if r_dist <= 0:
            continue
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        sl_nuevo = None

        if r_act >= 1.75 and "PYR" not in (p.comment or ""):
            be_175 = round((p.price_open + 0.20 * r_dist) if es_c else (p.price_open - 0.20 * r_dist), info.digits)
            if (es_c and p.sl < be_175) or ((not es_c) and p.sl > be_175):
                sl_nuevo = be_175
            if not any((o.comment or "") == f"PYR1_{p.ticket}"[:30] for o in pos):
                vol_r1 = round(max(info.volume_min, p.volume * 1.00), 2)
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": vol_r1, "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_175, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR1_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})

        if r_act >= 3.00 and "PYR" not in (p.comment or ""):
            be_300 = round((p.price_open + 1.80 * r_dist) if es_c else (p.price_open - 1.80 * r_dist), info.digits)
            if (es_c and p.sl < be_300) or ((not es_c) and p.sl > be_300):
                sl_nuevo = be_300
            if not any((o.comment or "") == f"PYR2_{p.ticket}"[:30] for o in pos):
                vol_r2 = round(max(info.volume_min, p.volume * 0.75), 2)
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": vol_r2, "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_300, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR2_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})

        if r_act >= 2.20:
            tr_mult = 1.0 if r_act >= 3.00 else 1.6
            cand = round((pr_act - tr_mult * atr) if es_c else (pr_act + tr_mult * atr), info.digits)
            if (es_c and cand > max(p.sl, sl_nuevo or -1e9)) or ((not es_c) and cand < min(p.sl, sl_nuevo or 1e9)):
                sl_nuevo = cand

        if sl_nuevo is not None:
            mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_nuevo, "tp": p.tp})

def ejecutar_sprint_20x():
    if not mt5.initialize():
        print("[ERROR] No se pudo conectar a MT5.")
        return
    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO POKA-YOKE] Solo se permite ejecucion en Cuenta DEMO.")
        mt5.shutdown()
        return

    sym = "USDJPY#" if mt5.symbol_info("USDJPY#") else "USDJPY"
    mt5.symbol_select(sym, True)
    info = mt5.symbol_info(sym)
    fm = mt5.ORDER_FILLING_FOK if (info.filling_mode & 1) else mt5.ORDER_FILLING_IOC
    lev = max(100, int(acc.leverage or 1000))
    margen_1m = 20050.0 / lev

    print("=" * 95)
    print(f" SPRINT 20x M15-34A (BLINDAJE A+) | Demo #{acc.login} | Apalancamiento 1:{lev} | {sym} M15")
    print("=" * 95)

    while True:
        try:
            st = cargar_estado()
            hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            if st["dia_actual"] != hoy:
                st["dia_actual"], st["golpes_hoy"] = hoy, 0
                guardar_estado(st)

            deals = mt5.history_deals_get(datetime(2026, 1, 1, tzinfo=timezone.utc), datetime.now(timezone.utc)) or []
            pnl_bot = sum(d.profit + d.swap + d.commission for d in deals if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT)
            cartucho = max(0.0, CARTUCHO_INI + pnl_bot - float(st.get("boveda_mxn", 0.0)))
            st["cartucho_mxn"] = round(cartucho, 2)

            if not st["rec_prin"] and cartucho >= CARTUCHO_INI * 3.0:
                st["rec_prin"] = True
                st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + CARTUCHO_INI
                print(f"[BOVEDA HITO 1 - 3.0x] Retira ${CARTUCHO_INI:,.0f} MXN al banco. Riesgo propio = $0 -> Turbo 45%.")
            if not st["hito_10x"] and cartucho >= CARTUCHO_INI * 10.0:
                st["hito_10x"] = True
                st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (CARTUCHO_INI * 3.0)
                print(f"[BOVEDA HITO 2 - 10.0x] Retira ${CARTUCHO_INI*3:,.0f} MXN limpios (${CARTUCHO_INI*4:,.0f} MXN en banco).")
            guardar_estado(st)

            if (cartucho + float(st.get("boveda_mxn", 0.0))) >= CARTUCHO_INI * 20.0:
                print(f"[META 20x CORONADA] Patrimonio acumulado >= ${CARTUCHO_INI*20:,.0f} MXN!")
                break

            sig, motivo, atr, bar_ts = evaluar_m15_34a(sym)
            gestionar_posiciones_34a(sym, atr, info, fm)

            abiertas = [p for p in (mt5.positions_get(symbol=sym) or []) if p.magic == MAGIC_20X]
            if not abiertas and sig != 0 and st["golpes_hoy"] < 2 and bar_ts > int(st.get("ultima_vela_operada", 0)):
                tick = mt5.symbol_info_tick(sym)
                sp_d = tick.ask - tick.bid
                if (sp_d / max(1e-9, atr)) <= 0.18:
                    sl_d = max(10.0 * info.point * 10.0, 2.5 * atr)
                    tp_d = sl_d * 8.5
                    rk_pct = 0.45 if st.get("rec_prin", False) else 0.24
                    lote = round(max(info.volume_min, min((cartucho * 0.90) / margen_1m, (cartucho * rk_pct) / max(1.0, (sl_d / (info.point * 10.0))))), 2)
                    pr = tick.ask if sig == 1 else tick.bid
                    sl = round(pr - sl_d if sig == 1 else pr + sl_d, info.digits)
                    tp = round(pr + tp_d if sig == 1 else pr - tp_d, info.digits)
                    res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": lote, "type": mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, "price": pr, "sl": sl, "tp": tp, "deviation": 25, "magic": MAGIC_20X, "comment": "SPRINT_M15_34A", "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
                    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                        st["ultima_vela_operada"] = bar_ts
                        st["trades_auditados_lean"] = int(st.get("trades_auditados_lean", 0)) + 1
                        guardar_estado(st)
                        print(f"[DISPARO #{st['trades_auditados_lean']} M15-34A] {motivo} | Lote: {lote} | Cartucho: ${cartucho:,.2f}")
            time.sleep(10.0)
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"[WARN] {e}")
            time.sleep(10.0)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_sprint_20x()

def gestionar_posiciones_47b(sym: str, atr: float, info, fm: int):
    pos = [p for p in (mt5.positions_get(symbol=sym) or []) if p.magic == MAGIC_20X]
    if not pos or atr <= 0:
        return
    tick = mt5.symbol_info_tick(sym)
    for p in pos:
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        pr_act = tick.bid if es_c else tick.ask
        r_dist = abs(p.price_open - p.sl) if p.sl > 0 else (2.5 * atr)
        if r_dist <= 0:
            continue
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        sl_nuevo = None

        if r_act >= 1.75 and "PYR" not in (p.comment or ""):
            be_175 = round((p.price_open + 0.20 * r_dist) if es_c else (p.price_open - 0.20 * r_dist), info.digits)
            if (es_c and p.sl < be_175) or ((not es_c) and p.sl > be_175):
                sl_nuevo = be_175
            if not any((o.comment or "") == f"PYR1_{p.ticket}"[:30] for o in pos):
                vol_r1 = round(max(info.volume_min, p.volume * 1.00), 2)
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": vol_r1, "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_175, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR1_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})

        if r_act >= 3.00 and "PYR" not in (p.comment or ""):
            be_300 = round((p.price_open + 1.80 * r_dist) if es_c else (p.price_open - 1.80 * r_dist), info.digits)
            if (es_c and p.sl < be_300) or ((not es_c) and p.sl > be_300):
                sl_nuevo = be_300
            if not any((o.comment or "") == f"PYR2_{p.ticket}"[:30] for o in pos):
                vol_r2 = round(max(info.volume_min, p.volume * 0.75), 2)
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": vol_r2, "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_300, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR2_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})

        if r_act >= 2.20:
            tr_mult = 1.0 if r_act >= 3.00 else 1.6
            cand = round((pr_act - tr_mult * atr) if es_c else (pr_act + tr_mult * atr), info.digits)
            if (es_c and cand > max(p.sl, sl_nuevo or -1e9)) or ((not es_c) and cand < min(p.sl, sl_nuevo or 1e9)):
                sl_nuevo = cand

        if sl_nuevo is not None:
            mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_nuevo, "tp": p.tp})

def ejecutar_sprint_20x():
    if not mt5.initialize():
        print("[ERROR] No se pudo conectar a MT5.")
        return
    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO POKA-YOKE] Solo se permite ejecucion en Cuenta DEMO.")
        mt5.shutdown()
        return

    sym = "USDJPY#" if mt5.symbol_info("USDJPY#") else "USDJPY"
    mt5.symbol_select(sym, True)
    info = mt5.symbol_info(sym)
    pip_sz = info.point * 10.0
    fm = mt5.ORDER_FILLING_FOK if (info.filling_mode & 1) else mt5.ORDER_FILLING_IOC
    lev = max(100, int(acc.leverage or 1000))
    margen_1m = 20050.0 / lev

    print("=" * 95)
    print(f" SPRINT 20x KAIZEN 47B CONGELADO | Demo #{acc.login} | Apalancamiento 1:{lev} | {sym} M15")
    print("=" * 95)

    while True:
        try:
            st = cargar_estado()
            hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            if st["dia_actual"] != hoy:
                st["dia_actual"], st["golpes_hoy"] = hoy, 0
                guardar_estado(st)

            deals = mt5.history_deals_get(datetime(2026, 1, 1, tzinfo=timezone.utc), datetime.now(timezone.utc)) or []
            pnl_bot = sum(d.profit + d.swap + d.commission for d in deals if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT)
            cartucho = max(0.0, CARTUCHO_INI + pnl_bot - float(st.get("boveda_mxn", 0.0)))
            st["cartucho_mxn"] = round(cartucho, 2)

            if not st["rec_prin"] and cartucho >= CARTUCHO_INI * 3.0:
                st["rec_prin"] = True
                st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + CARTUCHO_INI
                print(f"[BOVEDA HITO 1 - 3.0x] Retira ${CARTUCHO_INI:,.0f} MXN al banco. Riesgo propio = $0 -> Turbo 45%.")
            if not st["hito_10x"] and cartucho >= CARTUCHO_INI * 10.0:
                st["hito_10x"] = True
                st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (CARTUCHO_INI * 3.0)
                print(f"[BOVEDA HITO 2 - 10.0x] Retira ${CARTUCHO_INI*3:,.0f} MXN limpios (${CARTUCHO_INI*4:,.0f} MXN en banco).")
            if not st["hito_15x"] and cartucho >= CARTUCHO_INI * 15.0:
                st["hito_15x"] = True
                st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (CARTUCHO_INI * 4.0)
                print(f"[BOVEDA HITO 3 - 15.0x] Retira ${CARTUCHO_INI*4:,.0f} MXN limpios (${CARTUCHO_INI*8:,.0f} MXN en banco).")
            guardar_estado(st)

            if (cartucho + float(st.get("boveda_mxn", 0.0))) >= CARTUCHO_INI * 20.0:
                print(f"[META 20x CORONADA] Patrimonio acumulado >= ${CARTUCHO_INI*20:,.0f} MXN!")
                break

            sig, motivo, atr, bar_ts, mult = evaluar_kaizen_47b(sym, pip_sz)
            gestionar_posiciones_47b(sym, atr, info, fm)

            abiertas = [p for p in (mt5.positions_get(symbol=sym) or []) if p.magic == MAGIC_20X]
            if not abiertas and sig != 0 and st["golpes_hoy"] < 2 and bar_ts > int(st.get("ultima_vela_operada", 0)):
                tick = mt5.symbol_info_tick(sym)
                sp_d = tick.ask - tick.bid
                if (sp_d / max(1e-9, atr)) <= 0.18:
                    sl_d = max(10.0 * pip_sz, 2.5 * atr)
                    tp_d = sl_d * 8.5
                    rk_pct = min(0.68, (0.45 if st.get("rec_prin", False) else 0.24) * mult)
                    lote = round(max(info.volume_min, min((cartucho * 0.90) / margen_1m, (cartucho * rk_pct) / max(1.0, (sl_d / pip_sz)))), 2)
                    pr = tick.ask if sig == 1 else tick.bid
                    sl = round(pr - sl_d if sig == 1 else pr + sl_d, info.digits)
                    tp = round(pr + tp_d if sig == 1 else pr - tp_d, info.digits)
                    res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": lote, "type": mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, "price": pr, "sl": sl, "tp": tp, "deviation": 25, "magic": MAGIC_20X, "comment": "SPRINT_47B", "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
                    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                        st["ultima_vela_operada"] = bar_ts
                        st["trades_auditados_lean"] = int(st.get("trades_auditados_lean", 0)) + 1
                        guardar_estado(st)
                        print(f"[DISPARO #{st['trades_auditados_lean']} KAIZEN 47B] {motivo} | Lote: {lote} | Cartucho: ${cartucho:,.2f}")
            time.sleep(10.0)
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"[WARN] {e}")
            time.sleep(10.0)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_sprint_20x()
