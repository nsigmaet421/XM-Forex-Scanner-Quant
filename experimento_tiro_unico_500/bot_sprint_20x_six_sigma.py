import time, sys, json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from xm_forex.indicators import perm_entropy, hurst_exponent

SIMBOLOS = ["USDJPY#", "USDJPYm#", "USDJPY"]
MAGIC_20X = 20262020
CARTUCHO_INI = 3000.0
STATE_FILE = Path(__file__).resolve().parent.parent / "logs" / "sprint_20x_state.json"

def cargar_estado() -> dict:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"boveda_mxn": 0.0, "rec_1k": False, "beca_5x": False, "meta_20x": False, "ultima_vela": 0, "dia_id": "", "golpes_hoy": 0, "pyr": []}

def guardar_estado(st: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(st, indent=2), encoding="utf-8")

def detectar_simbolo() -> str:
    for s in SIMBOLOS:
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    raise RuntimeError("No se encontro simbolo liquido en MT5.")

def filling_valido(sym: str) -> int:
    tk, inf = mt5.symbol_info_tick(sym), mt5.symbol_info(sym)
    if tk and inf:
        for fm in (1, 0, 2):
            chk = mt5.order_check({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": inf.volume_min, "type": mt5.ORDER_TYPE_BUY, "price": tk.ask, "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
            if chk and chk.retcode == 0:
                return fm
    return 1

def evaluar_senal_20x(sym: str):
    rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 70)
    if rd1 is not None and len(rd1) >= 62:
        d1_df = pd.DataFrame(rd1[:-1])
        h1, l1, c1 = d1_df["high"].astype(float), d1_df["low"].astype(float), d1_df["close"].astype(float)
        tr1 = np.maximum(h1 - l1, np.maximum((h1 - c1.shift(1)).abs(), (l1 - c1.shift(1)).abs()))
        v1d = float(tr1.rolling(14).mean().iloc[-1]) / max(1e-9, float(tr1.rolling(60).mean().iloc[-1]))
        if v1d < 0.75:
            return 0, f"VOL_DIARIA_BAJA({v1d:.2f}<0.75)", 0.0, 0.50, 0
    r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 250)
    r4h = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H4, 0, 120)
    if r15 is None or r4h is None or len(r15) < 210 or len(r4h) < 105:
        return 0, "DATOS_INSUF", 0.0, 0.50, 0

    df, d4 = pd.DataFrame(r15[:-1]), pd.DataFrame(r4h[:-1])
    bar_ts = int(df["time"].iloc[-1])
    cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)

    neto = abs(float(cl.iloc[-1]) - float(cl.iloc[-11]))
    pasos = float(cl.diff().abs().iloc[-10:].sum())
    ker = (neto / pasos) if pasos > 1e-9 else 0.0
    if ker < 0.25:
        return 0, f"KER_BAJO({ker:.2f})", 0.0, 0.50, bar_ts

    ent = float(perm_entropy(cl, 30).fillna(1.0).iloc[-1])
    if ent > 0.96:
        return 0, f"ENTROPIA({ent:.2f})", 0.0, 0.50, bar_ts

    ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
    c_act, o_act = float(cl.iloc[-1]), float(op.iloc[-1])
    tr_tmp = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr_chk = float(tr_tmp.rolling(14).mean().iloc[-1])
    if abs(ef - es) < 0.15 * atr_chk:
        return 0, "BANDA_MUERTA_SIX_SIGMA(<0.15ATR)", 0.0, 0.50, bar_ts
    sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
    if sig == 0:
        return 0, "SIN_ALINEACION", 0.0, 0.50, bar_ts

    y = cl.iloc[-20:].to_numpy(float)
    x = np.arange(20, dtype=float)
    b, a = np.polyfit(x, y, 1)
    res = y - (a + b * x)
    z = float(res[-1] / max(1e-6, float(np.std(res))))
    if abs(z) > 3.2:
        return 0, f"CAUSA_ESPECIAL(Z={z:.2f})", 0.0, 0.50, bar_ts

    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = float(tr.rolling(14).mean().iloc[-1])
    if atr14 > 0 and (abs(c_act - o_act) / atr14) > 0.85:
        return 0, "VELA_AGOTADA(>0.85ATR)", 0.0, 0.50, bar_ts
    hurst = float(hurst_exponent(d4["close"].astype(float), 100).fillna(0.50).iloc[-1])
    return sig, f"OK(KER={ker:.2f},H={hurst:.2f})", atr14, hurst, bar_ts
def gestionar_20x(sym: str, atr: float, hurst: float, st: dict):
    pos = [p for p in (mt5.positions_get(symbol=sym) or []) if p.magic == MAGIC_20X]
    info, tk = mt5.symbol_info(sym), mt5.symbol_info_tick(sym)
    if not pos or not info or not tk:
        return
    tp_m = 7.0
    tr_m = 1.6
    ya_pyr = set(st.get("pyr", []))

    for p in pos:
        if p.sl == 0.0: continue
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        px = tk.bid if es_c else tk.ask
        r_dist = abs(p.price_open - p.sl)
        if r_dist <= 0: continue
        r_act = ((px - p.price_open) if es_c else (p.price_open - px)) / r_dist
        tp_new = round((p.price_open + tp_m * r_dist) if es_c else (p.price_open - tp_m * r_dist), info.digits)
        sl_new = None

        if r_act >= 1.75:
            be = round((p.price_open + 0.20 * r_dist) if es_c else (p.price_open - 0.20 * r_dist), info.digits)
            if (es_c and p.sl < be) or ((not es_c) and p.sl > be):
                sl_new = be
            if p.ticket not in ya_pyr and "PYR_" not in (p.comment or ""):
                vol_r = round(max(info.volume_min, p.volume * 1.00), 2)
                sl_r = round((p.price_open + 0.10 * r_dist) if es_c else (p.price_open - 0.10 * r_dist), info.digits)
                res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": vol_r, "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tk.ask if es_c else tk.bid, "sl": sl_r, "tp": tp_new, "deviation": 30, "magic": MAGIC_20X, "comment": f"PYR_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": filling_valido(sym)})
                if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                    ya_pyr.add(p.ticket); st["pyr"] = list(ya_pyr); guardar_estado(st)

        if r_act >= 2.2 and atr > 0:
            tr_sl = round((px - tr_m * atr) if es_c else (px + tr_m * atr), info.digits)
            base_c = sl_new if sl_new is not None else p.sl
            if (es_c and tr_sl > base_c) or ((not es_c) and tr_sl < base_c):
                sl_new = tr_sl

        if sl_new is not None:
            mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_new, "tp": tp_new})

def main():
    if not mt5.initialize(): sys.exit(1)
    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        mt5.shutdown(); sys.exit(1)
    sym = detectar_simbolo()
    desde = datetime(2026, 12, 1, tzinfo=timezone.utc)
    print(f"=== SPRINT 20x PARETO + SIX SIGMA | {sym} | MAGIC {MAGIC_20X} ===")
    try:
        while True:
            st = cargar_estado()
            deals = mt5.history_deals_get(desde, datetime.now(timezone.utc)) or []
            pnl_c = sum(float(d.profit + d.swap + d.commission) for d in deals if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT)
            pos = [p for p in (mt5.positions_get(symbol=sym) or []) if p.magic == MAGIC_20X]
            cartucho = CARTUCHO_INI + pnl_c + sum(float(p.profit + p.swap) for p in pos) - float(st.get("boveda_mxn", 0.0))

            if not st.get("rec_1k", False) and cartucho >= CARTUCHO_INI * 3.0:
                st["rec_1k"] = True; st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + CARTUCHO_INI; guardar_estado(st)
                print("\n[BOVEDA 3.0x] ${CARTUCHO_INI:,.0f} MXN extraidos -> Riesgo bolsillo = $0!")

            if not st.get("meta_20x", False) and (cartucho + float(st.get("boveda_mxn", 0.0))) >= CARTUCHO_INI * 20.0:
                st["meta_20x"] = True; guardar_estado(st); print("\n[META 20x CORONADA] >= ${CARTUCHO_INI*20:,.0f} MXN!"); break

            sig, mot, atr, hurst, bar_ts = evaluar_senal_20x(sym)
            gestionar_20x(sym, atr, hurst, st)
            print(f"\r[{datetime.now().strftime('%H:%M:%S')}] {sym} | {mot:26s} | Cart:${cartucho:7.2f} | Bov:${st['boveda_mxn']:6.2f} | Pos:{len(pos)}  ", end="", flush=True)

            ahora_u = datetime.now(timezone.utc)
            en_vent = (ahora_u.weekday() < 4) and (13 <= ahora_u.hour < 16)
            hoy_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            if st.get("dia_id") != hoy_str:
                st["dia_id"] = hoy_str
                st["golpes_hoy"] = sum(1 for d in deals if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT and datetime.fromtimestamp(d.time, tz=timezone.utc).strftime("%Y-%m-%d") == hoy_str and (d.profit + d.swap + d.commission) < 0)
                guardar_estado(st)
            tk_chk = mt5.symbol_info_tick(sym)
            sp_ok = ((tk_chk.ask - tk_chk.bid) / max(1e-9, atr) <= 0.18) if (tk_chk and atr > 0) else False
            if sig != 0 and en_vent and sp_ok and int(st.get("golpes_hoy", 0)) < 2 and len(pos) == 0 and bar_ts != int(st.get("ultima_vela", 0)) and atr > 0 and cartucho >= CARTUCHO_INI * 0.15:
                info, tk = mt5.symbol_info(sym), mt5.symbol_info_tick(sym)
                sl_d = max((tk.ask - tk.bid) * 3.0, 2.5 * atr)
                tp_d = sl_d * 7.0
                px = tk.ask if sig == 1 else tk.bid
                sl = round(px - sl_d, info.digits) if sig == 1 else round(px + sl_d, info.digits)
                tp = round(px + tp_d, info.digits) if sig == 1 else round(px - tp_d, info.digits)
                r_m15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 70)
                atr60 = float((pd.Series(r_m15["high"]) - pd.Series(r_m15["low"])).mean()) if r_m15 is not None else atr
                if (atr / max(1e-9, atr60)) <= 1.15:
                    time.sleep(5.0)
                    continue
                rk_pct = 0.40 if st.get("rec_1k", False) else 0.30
                lote_calc = round(max(info.volume_min, min((cartucho * 0.85) / 200.5, (cartucho * rk_pct) / max(1.0, (sl_d / 0.01)))), 2)
                res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": lote_calc, "type": mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, "price": px, "sl": sl, "tp": tp, "deviation": 30, "magic": MAGIC_20X, "comment": "Sprint20x_SS"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": filling_valido(sym)})
                if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                    st["ultima_vela"] = bar_ts; guardar_estado(st)
                    print(f"\n[DISPARO 20x] {'BUY' if sig==1 else 'SELL'} {sym} @ {px}")
            time.sleep(5.0)
    except KeyboardInterrupt:
        print("\n[PAUSA] Detenido.")
    finally:
        mt5.shutdown()

if __name__ == "__main__":
    main()
