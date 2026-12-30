import json
import os
import sys
import time
import winsound
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy
from motor_estrella_usdjpy import (
    calcular_cono_escala,
    calcular_reloj_aceleracion_regimen,
    probabilidades_first_passage,
)

ALMACEN_CLASE_A = {
    "GOLD#":   {"pip": 0.10, "base": "GOLD"},
    "CADJPY#": {"pip": 0.01, "base": "CADJPY"},
    "EURJPY#": {"pip": 0.01, "base": "EURJPY"},
    "GBPJPY#": {"pip": 0.01, "base": "GBPJPY"},
    "USDJPY#": {"pip": 0.01, "base": "USDJPY"},
}

META_RETIRO_BOVEDA_MXN = 3000.0
ESTADO_COPILOTO = ROOT / "logs" / "copiloto_v67_estado.json"

def resolver_simbolo_mt5(sym_pref: str) -> str | None:
    if mt5.symbol_info(sym_pref) is not None:
        mt5.symbol_select(sym_pref, True)
        return sym_pref
    alt = sym_pref.replace("#", "")
    if mt5.symbol_info(alt) is not None:
        mt5.symbol_select(alt, True)
        return alt
    return None

def normalizar_lote_floor(info, vol: float) -> float:
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos = int(np.floor((vol + 1e-9) / paso))
    v = min(info.volume_max, max(info.volume_min, pasos * paso))
    dec = max(0, len(f"{paso:.6f}".rstrip("0").split(".")[1])) if "." in f"{paso:.6f}".rstrip("0") else 0
    return round(float(v), dec)

def calcular_lote_sugerido(sym: str, sig: int, riesgo_dinero: float, sl_dist: float) -> float:
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    if not info or not tk or sl_dist <= 0 or riesgo_dinero <= 0:
        return 0.0
    pr = tk.ask if sig == 1 else tk.bid
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0
    lote_rk = riesgo_dinero / max(1e-9, (sl_dist / info.trade_tick_size) * tick_val)
    acc = mt5.account_info()
    margen_disp = float(getattr(acc, "margin_free", 0.0)) * 0.85 if acc else 0.0
    mg_1 = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, sym, 1.0, pr)
    if mg_1 and mg_1 > 0 and margen_disp > 0:
        lote_rk = min(lote_rk, margen_disp / mg_1)
    return normalizar_lote_floor(info, lote_rk) if lote_rk >= info.volume_min else 0.0

def cargar_estado_copiloto(balance_actual: float) -> dict:
    ESTADO_COPILOTO.parent.mkdir(parents=True, exist_ok=True)
    if ESTADO_COPILOTO.exists():
        try:
            return json.loads(ESTADO_COPILOTO.read_text(encoding="utf-8"))
        except Exception:
            pass
    st = {"balance_inicio": balance_actual, "alerta_retiro_3000_emitida": False, "ultimas_alertas": {}}
    ESTADO_COPILOTO.write_text(json.dumps(st, indent=2), encoding="utf-8")
    return st

def guardar_estado_copiloto(st: dict) -> None:
    tmp = ESTADO_COPILOTO.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, indent=2), encoding="utf-8")
    os.replace(str(tmp), str(ESTADO_COPILOTO))

def evaluar_almacen_clase_a() -> tuple[list[dict], dict]:
    ahora = datetime.now(timezone.utc)
    dow, hr = ahora.weekday(), ahora.hour
    es_dia_op = (0 <= dow <= 3)

    radiografia = {}
    for sym_pref in ALMACEN_CLASE_A:
        sym = resolver_simbolo_mt5(sym_pref)
        if not sym:
            continue
        rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 1200)
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 2500)
        rm15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 2500)
        if rd1 is None or rh1 is None or rm15 is None or len(rm15) < 300:
            continue
        cd1 = calcular_cono_escala(pd.DataFrame(rd1[:-1])["close"].astype(float).values, 1, 30)
        cl_h1 = pd.DataFrame(rh1[:-1])["close"].astype(float).values
        ch1 = calcular_cono_escala(cl_h1, 8, 60)
        rb = calcular_reloj_aceleracion_regimen(cl_h1, 60)
        cm15 = calcular_cono_escala(pd.DataFrame(rm15[:-1])["close"].astype(float).values, 8, 60)
        radiografia[sym_pref] = {
            "sym": sym, "d1": cd1, "h1": ch1, "m15": cm15, "weibull": rb,
        }

    specs = [
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "GOLD#",   6, 16, 15.0, 0.26, 0.68),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "EURJPY#", 7, 11, 10.0, 0.26, 0.98),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "GBPJPY#", 7, 11, 14.0, 0.26, 0.98),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "CHFJPY#", 7, 16, 10.0, 0.26, 1.03),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "CADJPY#", 7, 11, 10.0, 0.26, 1.03),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "USDJPY#", 12, 16, 10.0, 0.26, 0.68),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GOLD#",   6,  8,  8.0, 0.35, 0.90),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "EURJPY#", 7,  9,  6.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GBPJPY#", 7,  9,  8.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CHFJPY#", 7,  9,  6.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CADJPY#", 7,  9,  6.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "USDJPY#", 12, 14,  5.0, 0.35, 0.90),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GOLD#",   8, 12, 22.0, 0.35, 0.95),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "EURJPY#", 8, 12, 12.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GBPJPY#", 8, 12, 16.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CHFJPY#", 8, 12, 12.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CADJPY#", 8, 12, 12.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "USDJPY#", 13, 17, 15.0, 0.35, 0.95),
        ("H1_TEND",  mt5.TIMEFRAME_H1,  220, 24, "GOLD#",   7, 17, 30.0, 0.35, 1.00),
    ]

    hallazgos = []
    for canal, tf, n_bars, m24, sym_pref, h_ini, h_fin, min_pips, ker_m, snr_m in specs:
        if not (es_dia_op and h_ini <= hr < h_fin) or sym_pref not in radiografia:
            continue
        rad = radiografia[sym_pref]
        sym = rad["sym"]
        rates = mt5.copy_rates_from_pos(sym, tf, 0, n_bars)
        if rates is None or len(rates) < 210:
            continue

        df = pd.DataFrame(rates[:-1])
        bar_ts = int(df["time"].iloc[-1])
        cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        pip_sz = ALMACEN_CLASE_A[sym_pref]["pip"]

        if (atr14 / pip_sz) < min_pips or (atr14 / max(1e-9, atr60)) <= 1.18:
            continue

        ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
        ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        if ker < ker_m or snr < snr_m:
            continue

        c_ult, o_ult = float(cl.iloc[-1]), float(op.iloc[-1])
        if canal == "M15_BASE":
            ent = float(perm_entropy(cl, 30).iloc[-1])
            delta = cl.diff()
            rsi = float(100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean().iloc[-1] / max(1e-9, float((-delta.clip(upper=0)).rolling(14).mean().iloc[-1])))))
            if ent > 0.96 or abs(c_ult - o_ult) / max(1e-9, atr14) > 0.85:
                continue
            sig = 1 if (ef > es and c_ult > e200 and c_ult > o_ult and rsi >= 55.0) else (-1 if (ef < es and c_ult < e200 and c_ult < o_ult and rsi <= 45.0) else 0)
        else:
            max_24 = float(hi.iloc[-(m24 + 1):-1].max())
            min_24 = float(lo.iloc[-(m24 + 1):-1].min())
            sig = 1 if (ef > es and c_ult > e200 and c_ult > max_24) else (-1 if (ef < es and c_ult < e200 and c_ult < min_24) else 0)

        if sig == 0:
            continue

        tk = mt5.symbol_info_tick(sym)
        if not tk or tk.ask <= 0 or tk.bid <= 0:
            continue
        p_ent = float(tk.ask if sig == 1 else tk.bid)

        cm15, ch1, cd1, rb = rad["m15"], rad["h1"], rad["d1"], rad["weibull"]
        rad_m15 = cm15["radio_68_up"] if sig == 1 else cm15["radio_68_dn"]
        sl_d = max(10.0 * pip_sz, min(3.50 * atr14, max(1.75 * atr14, rad_m15)))

        esp_h1 = ch1["radio_68_up"] if sig == 1 else ch1["radio_68_dn"]
        esc_tp = min(1.25, max(0.80, (esp_h1 / max(1e-9, sl_d)) / 2.00))
        g1, g2, g3 = round(0.85 * esc_tp, 2), round(2.00 * esc_tp, 2), round(3.20 * esc_tp, 2)

        techo_d1 = cd1["banda_95"][1] if sig == 1 else cd1["banda_95"][0]
        tp3_raw = p_ent + sig * g3 * sl_d
        tp3_px = tp3_raw if rb["riesgo_weibull_pct"] >= 70.0 else (min(tp3_raw, techo_d1) if sig == 1 else max(tp3_raw, techo_d1))

        info = mt5.symbol_info(sym)
        dig = info.digits if info else 3
        fp = probabilidades_first_passage(cm15, p_ent, sig, sl_d, g1, g2, g3)

        hallazgos.append({
            "clave": f"{sym}_{canal}_{bar_ts}",
            "sym": sym, "canal": canal, "sig": sig,
            "accion": "COMPRAR (BUY)" if sig == 1 else "VENDER (SELL)",
            "entrada": round(p_ent, dig),
            "sl": round(p_ent - sig * sl_d, dig),
            "tp1": round(p_ent + sig * g1 * sl_d, dig),
            "tp2": round(p_ent + sig * g2 * sl_d, dig),
            "tp3": round(tp3_px, dig),
            "sl_d": sl_d, "g1": g1, "g2": g2, "g3": g3,
            "fp": fp, "rad": rad,
        })
    return hallazgos, radiografia

def vigilar_posiciones_manuales() -> None:
    pos_abiertas = mt5.positions_get() or []
    ahora_ts = int(datetime.now(timezone.utc).timestamp())
    for p in pos_abiertas:
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        if p.sl <= 0:
            winsound.Beep(1400, 500)
            print(f"\n  [!!! POKA-YOKE ERROR HUMANO !!!] #{p.ticket} ({p.symbol}) SIN STOP LOSS -> PON SL INMEDIATAMENTE")
            continue
        r_dist = abs(p.price_open - p.sl)
        if r_dist <= 0:
            continue
        tk_p = mt5.symbol_info_tick(p.symbol)
        if not tk_p:
            continue
        pr_act = tk_p.bid if es_c else tk_p.ask
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        dig_p = mt5.symbol_info(p.symbol).digits if mt5.symbol_info(p.symbol) else 3
        be_px = round((p.price_open + 0.15 * r_dist) if es_c else (p.price_open - 0.15 * r_dist), dig_p)

        if r_act >= 0.85 and ((es_c and p.sl < be_px) or ((not es_c) and p.sl > be_px)):
            winsound.Beep(1100, 350)
            print(f"\n  [>>> ACCION REQUERIDA H1 <<<] #{p.ticket} ({p.symbol}) lleva +{r_act:.2f}R -> CIERRA 25% Y MUEVE SL A {be_px} (BE)")

        if (ahora_ts - int(p.time)) >= 10800 and p.profit < 0:
            winsound.Beep(800, 450)
            print(f"\n  [>>> ALERTA TIEMPO 3H <<<] #{p.ticket} ({p.symbol}) >3h en negativo (${p.profit:,.2f}) -> CIERRA POSICION")

def correr_copiloto() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 en tu PC antes de iniciar el Copiloto.")
        return

    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO SEGURIDAD] Copiloto SOLO permitido en cuentas DEMO (Modo SOLO LECTURA / SENALES).")
        mt5.shutdown()
        return

    bal_ini = float(acc.balance)
    st = cargar_estado_copiloto(bal_ini)

    print("=" * 102)
    print(" COPILOTO MULTI-CONO v68.1 — CLASE A DEPURADO (GOLD, CADJPY, EURJPY, GBPJPY, USDJPY | 3.23/sem)")
    print(f" Cuenta DEMO #{acc.login} | Balance=${bal_ini:,.2f} {acc.currency} | Regla H1 (25% TP1+BE) + Reloj Weibull")
    print("=" * 102)

    ciclo = 0
    while True:
        try:
            acc = mt5.account_info()
            bal = float(acc.balance)
            gan = bal - float(st["balance_inicio"])
            vigilar_posiciones_manuales()

            if gan >= META_RETIRO_BOVEDA_MXN and not st.get("alerta_retiro_3000_emitida", False):
                st["alerta_retiro_3000_emitida"] = True
                guardar_estado_copiloto(st)
                winsound.Beep(1200, 700)
                print(f"\n[!!! BOVEDA PARETO LISTA !!!] Ganancia = +${gan:,.2f} -> RETIRA $3,000 MXN AL BANCO AHORA\n")

            senales, rad_all = evaluar_almacen_clase_a()
            ahora_loc = datetime.now().strftime("%H:%M:%S")

            if ciclo % 4 == 0 and rad_all:
                print(f"\n[{ahora_loc} Puebla] Radiografia Multi-Cono Clase A | Balance=${bal:,.2f} (Gan=${gan:+,.2f})")
                for sp, info_r in rad_all.items():
                    wb = info_r["weibull"]
                    print(f"  - {info_r['sym']:7s} @ {info_r['m15']['p0']:<8} | D1_95%={info_r['d1']['banda_95']} | "
                          f"H1_95%={info_r['h1']['banda_95']} | Weibull={wb['riesgo_weibull_pct']:4.1f}% ({wb['edad_h']}h/{wb['vida_proy_h']}h)")

            for s in senales:
                if s["clave"] in st["ultimas_alertas"]:
                    continue
                st["ultimas_alertas"][s["clave"]] = ahora_loc
                guardar_estado_copiloto(st)

                riesgo_mxn = max(150.0, bal * 0.15)
                lote = calcular_lote_sugerido(s["sym"], s["sig"], riesgo_mxn, s["sl_d"])
                fp, wb = s["fp"], s["rad"]["weibull"]

                winsound.Beep(950, 450)
                print("\n" + "!" * 102)
                print(f" >>> SENAL CLASE A [{ahora_loc}] | {s['sym']} ({s['canal']}) -> {s['accion']} | Lote: {lote} <<<")
                print(f"     Cono D1 95%={s['rad']['d1']['banda_95']} | Cono H1 95%={s['rad']['h1']['banda_95']} | Weibull={wb['riesgo_weibull_pct']}%")
                print(f"     ENTRADA: {s['entrada']} | SL: {s['sl']} | TP1(25%+BE): {s['tp1']} ({fp['p_tp1']}%) | TP2: {s['tp2']} ({fp['p_tp2']}%) | TP3: {s['tp3']} ({fp['p_tp3']}%)")
                print("!" * 102 + "\n")

            ciclo += 1
            time.sleep(15)
        except KeyboardInterrupt:
            print("\n[SALIDA] Copiloto Multi-Cono detenido.")
            break
        except Exception as ex:
            print(f"[WARN] Reintentando lectura MT5 ({ex})...")
            time.sleep(10)

    mt5.shutdown()

if __name__ == "__main__":
    correr_copiloto()
