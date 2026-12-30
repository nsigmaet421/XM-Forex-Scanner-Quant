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

ESTADO_ESTRELLA = ROOT / "logs" / "usdjpy_estrella_estado.json"
META_RETIRO_BOVEDA_MXN = 3000.0

def resolver_usdjpy() -> str | None:
    for s in ("USDJPY#", "USDJPY"):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_cono_escala(cl_arr: np.ndarray, horizonte_velas: int, span_ewma: int = 60) -> dict:
    """Calcula Cono EWMA + Cuantiles Empiricos exactos para cualquier escala (D1, H1 o M15)."""
    p0 = float(cl_arr[-1])
    r = np.log(cl_arr[1:] / cl_arr[:-1])
    sig_ew = pd.Series(r).ewm(span=span_ewma, adjust=False).std(bias=False).values
    sig_act = float(sig_ew[-1])

    # Z-score del ultimo movimiento de 1 vela y de H velas
    z_1 = float(r[-1] / max(sig_ew[-2], 1e-12)) if len(r) >= 2 else 0.0
    ret_h = float(np.log(cl_arr[-1] / cl_arr[-1 - horizonte_velas])) if len(cl_arr) > horizonte_velas else 0.0
    z_h = ret_h / max(sig_act * np.sqrt(horizonte_velas), 1e-12)

    # Cuantiles empiricos historicos estandarizados
    acc_r = pd.Series(r).rolling(horizonte_velas).sum().values
    sig_base = np.roll(sig_ew, horizonte_velas)
    valid = (~np.isnan(acc_r)) & (np.arange(len(acc_r)) >= span_ewma + horizonte_velas)
    z_emp = acc_r[valid] / np.maximum(sig_base[valid] * np.sqrt(horizonte_velas), 1e-12)

    q68 = np.nanquantile(z_emp, [0.16, 0.84])
    q95 = np.nanquantile(z_emp, [0.025, 0.975])
    q99 = np.nanquantile(z_emp, [0.005, 0.995])
    vol_h = sig_act * np.sqrt(horizonte_velas)

    return {
        "p0": p0,
        "sig_ewma_pct": round(sig_act * 100.0, 4),
        "z_1": round(z_1, 2),
        "z_h": round(z_h, 2),
        "ruptura": abs(z_1) > 1.96 or abs(z_h) > 1.96,
        "banda_68": (round(float(p0 * np.exp(q68[0] * vol_h)), 3), round(float(p0 * np.exp(q68[1] * vol_h)), 3)),
        "banda_95": (round(float(p0 * np.exp(q95[0] * vol_h)), 3), round(float(p0 * np.exp(q95[1] * vol_h)), 3)),
        "banda_99": (round(float(p0 * np.exp(q99[0] * vol_h)), 3), round(float(p0 * np.exp(q99[1] * vol_h)), 3)),
        "radio_68_up": float(p0 * (np.exp(q68[1] * vol_h) - 1.0)),
        "radio_68_dn": float(p0 * (1.0 - np.exp(q68[0] * vol_h))),
        "z_innov": (r[span_ewma:] / np.maximum(sig_ew[span_ewma:], 1e-12)),
        "sig_act": sig_act,
    }

def probabilidades_first_passage(cono_m15: dict, p0: float, sig: int, sl_dist: float, g1: float, g2: float, g3: float) -> dict:
    """5,000 trayectorias Bootstrap Empirico escaladas por EWMA para medir P(TP antes SL)."""
    z_pool = cono_m15["z_innov"]
    z_pool = z_pool[~np.isnan(z_pool)]
    rng = np.random.default_rng(42)
    shocks = rng.choice(z_pool, size=(5000, 48), replace=True) * cono_m15["sig_act"]
    paths = p0 * np.exp(np.cumsum(shocks, axis=1))

    sl_px = p0 - sig * sl_dist
    tp1_px = p0 + sig * (g1 * sl_dist)
    tp2_px = p0 + sig * (g2 * sl_dist)
    tp3_px = p0 + sig * (g3 * sl_dist)

    if sig == 1:
        h_sl, h_t1, h_t2, h_t3 = paths <= sl_px, paths >= tp1_px, paths >= tp2_px, paths >= tp3_px
    else:
        h_sl, h_t1, h_t2, h_t3 = paths >= sl_px, paths <= tp1_px, paths <= tp2_px, paths <= tp3_px

    i_sl = np.where(h_sl.any(axis=1), h_sl.argmax(axis=1), 99)
    i_t1 = np.where(h_t1.any(axis=1), h_t1.argmax(axis=1), 99)
    i_t2 = np.where(h_t2.any(axis=1), h_t2.argmax(axis=1), 99)
    i_t3 = np.where(h_t3.any(axis=1), h_t3.argmax(axis=1), 99)

    return {
        "p_tp1": round(float(np.mean((i_t1 < 99) & (i_t1 < i_sl))) * 100.0, 1),
        "p_tp2": round(float(np.mean((i_t2 < 99) & (i_t2 < i_sl))) * 100.0, 1),
        "p_tp3": round(float(np.mean((i_t3 < 99) & (i_t3 < i_sl))) * 100.0, 1),
    }

def calcular_lote_usdjpy(sym: str, sig: int, riesgo_mxn: float, sl_dist: float) -> float:
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    if not info or not tk or sl_dist <= 0 or riesgo_mxn <= 0:
        return 0.0
    pr = tk.ask if sig == 1 else tk.bid
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0
    lote_rk = riesgo_mxn / max(1e-9, (sl_dist / info.trade_tick_size) * tick_val)
    acc = mt5.account_info()
    margen_disp = float(getattr(acc, "margin_free", 0.0)) * 0.85 if acc else 0.0
    mg_1 = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, sym, 1.0, pr)
    if mg_1 and mg_1 > 0 and margen_disp > 0:
        lote_rk = min(lote_rk, margen_disp / mg_1)
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos = int(np.floor((lote_rk + 1e-9) / paso))
    v = min(info.volume_max, max(info.volume_min, pasos * paso))
    return round(float(v), 2) if lote_rk >= info.volume_min else 0.0

def calcular_reloj_aceleracion_regimen(cl_arr: np.ndarray, span_ewma: int = 60) -> dict:
    """Modulo B Completo: Mide duraciones entre picos de regimen D_n, factor q = D_{n+1}/D_n y riesgo Weibull."""
    r = np.log(cl_arr[1:] / cl_arr[:-1])
    sig = pd.Series(r).ewm(span=span_ewma, adjust=False).std(bias=False).dropna().values
    med_sig = float(np.median(sig))
    umbral = 1.85 * med_sig

    picos = []
    ult = -span_ewma
    for i, val in enumerate(sig):
        if val > umbral and (i - ult) >= 24:
            picos.append(i)
            ult = i

    if len(picos) < 3:
        return {"edad_h": len(sig), "vida_proy_h": 240.0, "q_factor": 1.0, "riesgo_weibull_pct": 15.0}

    duraciones = np.diff(picos).astype(float)
    razones_q = duraciones[1:] / np.maximum(duraciones[:-1], 1.0)
    # Factor geometrico de compresion (ultimas 5 transiciones)
    q_recent = float(np.exp(np.mean(np.log(np.clip(razones_q[-5:], 0.25, 2.50)))))
    vida_proy = float(np.clip(duraciones[-1] * q_recent, 12.0, 720.0))
    edad_actual = float(len(sig) - picos[-1])

    # Funcion de riesgo acumulado Weibull (k=2.5 riesgo creciente por maduracion)
    k = 2.5
    prob_ruptura = float(1.0 - np.exp(-((edad_actual / max(vida_proy, 1.0)) ** k))) * 100.0
    return {
        "edad_h": int(edad_actual),
        "vida_proy_h": round(vida_proy, 1),
        "q_factor": round(q_recent, 3),
        "riesgo_weibull_pct": round(min(99.9, prob_ruptura), 1),
    }

def calcular_reloj_aceleracion_regimen(cl_arr: np.ndarray, span_ewma: int = 60) -> dict:
    """Modulo B Completo: Mide duraciones entre picos de regimen D_n, factor q = D_{n+1}/D_n y riesgo Weibull."""
    r = np.log(cl_arr[1:] / cl_arr[:-1])
    sig = pd.Series(r).ewm(span=span_ewma, adjust=False).std(bias=False).dropna().values
    med_sig = float(np.median(sig))
    umbral = 1.85 * med_sig

    picos = []
    ult = -span_ewma
    for i, val in enumerate(sig):
        if val > umbral and (i - ult) >= 24:
            picos.append(i)
            ult = i

    if len(picos) < 3:
        return {"edad_h": len(sig), "vida_proy_h": 240.0, "q_factor": 1.0, "riesgo_weibull_pct": 15.0}

    duraciones = np.diff(picos).astype(float)
    razones_q = duraciones[1:] / np.maximum(duraciones[:-1], 1.0)
    # Factor geometrico de compresion (ultimas 5 transiciones)
    q_recent = float(np.exp(np.mean(np.log(np.clip(razones_q[-5:], 0.25, 2.50)))))
    vida_proy = float(np.clip(duraciones[-1] * q_recent, 12.0, 720.0))
    edad_actual = float(len(sig) - picos[-1])

    # Funcion de riesgo acumulado Weibull (k=2.5 riesgo creciente por maduracion)
    k = 2.5
    prob_ruptura = float(1.0 - np.exp(-((edad_actual / max(vida_proy, 1.0)) ** k))) * 100.0
    return {
        "edad_h": int(edad_actual),
        "vida_proy_h": round(vida_proy, 1),
        "q_factor": round(q_recent, 3),
        "riesgo_weibull_pct": round(min(99.9, prob_ruptura), 1),
    }

def evaluar_usdjpy_multicono(sym: str) -> dict:
    r_d1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 1200)
    r_h1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 2500)
    r_m15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 2500)
    if r_d1 is None or r_h1 is None or r_m15 is None or len(r_m15) < 300:
        return {}

    df_d1 = pd.DataFrame(r_d1[:-1])
    df_h1 = pd.DataFrame(r_h1[:-1])
    df_m15 = pd.DataFrame(r_m15[:-1])

    # 1. Calcular los 3 Conos Empiricos simultaneamente: D1 (1 dia), H1 (8 horas), M15 (2 horas = 8 velas)
    cono_d1 = calcular_cono_escala(df_d1["close"].astype(float).values, horizonte_velas=1, span_ewma=30)
    cl_h1_vals = df_h1["close"].astype(float).values
    cono_h1 = calcular_cono_escala(cl_h1_vals, horizonte_velas=8, span_ewma=60)
    reloj_b = calcular_reloj_aceleracion_regimen(cl_h1_vals, span_ewma=60)
    cono_m15 = calcular_cono_escala(df_m15["close"].astype(float).values, horizonte_velas=8, span_ewma=60)

    # 2. Evaluar gatillo tecnico M15 de USDJPY
    cl, hi, lo, op = df_m15["close"].astype(float), df_m15["high"].astype(float), df_m15["low"].astype(float), df_m15["open"].astype(float)
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = float(tr.rolling(14).mean().iloc[-1])
    atr60 = float(tr.rolling(60).mean().iloc[-1])
    ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
    ent = float(perm_entropy(cl, 30).iloc[-1])
    ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
    snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))

    delta = cl.diff()
    rsi14 = float(100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean().iloc[-1] / max(1e-9, float((-delta.clip(upper=0)).rolling(14).mean().iloc[-1])))))

    c_act, o_act = float(cl.iloc[-1]), float(op.iloc[-1])
    bar_ts = int(df_m15["time"].iloc[-1])

    ahora_utc = datetime.now(timezone.utc)
    en_sesion_ny = (0 <= ahora_utc.weekday() <= 3) and (12 <= ahora_utc.hour < 16)
    cond_vol = en_sesion_ny and (atr14 / 0.01) >= 10.0 and (atr14 / max(1e-9, atr60)) > 1.18
    cond_cal = ent <= 0.96 and ker >= 0.26 and snr >= 0.68
    sig = 0
    if cond_vol and cond_cal:
        if ef > es and c_act > e200 and c_act > o_act and rsi14 >= 55.0:
            sig = 1
        elif ef < es and c_act < e200 and c_act < o_act and rsi14 <= 45.0:
            sig = -1

    tk = mt5.symbol_info_tick(sym)
    p_ent = float(tk.ask if sig >= 0 else tk.bid) if tk else c_act

    # 3. Dimensionar SL por Cono M15 (2h) y TP1/TP2/TP3 encajados dentro del Cono H1 (8h) y D1 (1d)
    radio_m15 = cono_m15["radio_68_up"] if sig >= 0 else cono_m15["radio_68_dn"]
    sl_d = max(0.10, min(3.50 * atr14, max(1.75 * atr14, radio_m15)))

    espacio_h1 = cono_h1["radio_68_up"] if sig >= 0 else cono_h1["radio_68_dn"]
    esc_tp = min(1.25, max(0.80, (espacio_h1 / max(1e-9, sl_d)) / 2.00))
    g1, g2, g3 = round(0.85 * esc_tp, 2), round(2.00 * esc_tp, 2), round(3.20 * esc_tp, 2)

    # Weibull >= 70% libera TP3 para capturar rupturas; Weibull < 70% acota TP3 al borde 95% Diario D1
    techo_d1 = cono_d1["banda_95"][1] if sig >= 0 else cono_d1["banda_95"][0]
    dir_eval = 1 if sig >= 0 else -1
    tp1_px = round(p_ent + dir_eval * g1 * sl_d, 3)
    tp2_px = round(p_ent + dir_eval * g2 * sl_d, 3)
    tp3_raw = p_ent + dir_eval * g3 * sl_d
    if reloj_b["riesgo_weibull_pct"] >= 70.0:
        tp3_px = round(tp3_raw, 3)
    else:
        tp3_px = round(min(tp3_raw, techo_d1) if dir_eval == 1 else max(tp3_raw, techo_d1), 3)
    sl_px = round(p_ent - dir_eval * sl_d, 3)

    fp = probabilidades_first_passage(cono_m15, p_ent, dir_eval, sl_d, g1, g2, g3)

    return {
        "sym": sym,
        "bar_ts": bar_ts,
        "sig": sig,
        "p_ent": round(p_ent, 3),
        "sl": sl_px,
        "tp1": tp1_px,
        "tp2": tp2_px,
        "tp3": tp3_px,
        "sl_d": sl_d,
        "g1": g1, "g2": g2, "g3": g3,
        "cono_d1": cono_d1,
        "cono_h1": cono_h1,
        "cono_m15": cono_m15, "reloj_b": reloj_b, "reloj_b": reloj_b,
        "fp": fp,
        "ker": round(ker, 2),
        "snr": round(snr, 2),
        "rsi": round(rsi14, 1),
    }

def correr_motor_estrella() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 en tu PC antes de iniciar el Motor Estrella USDJPY.")
        return

    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO SEGURIDAD] Motor Estrella SOLO permitido en cuentas DEMO (Modo SOLO LECTURA / SENALES).")
        mt5.shutdown()
        return

    sym = resolver_usdjpy()
    if not sym:
        print("[ERROR] No se encontro USDJPY# en tu terminal MT5.")
        mt5.shutdown()
        return

    ESTADO_ESTRELLA.parent.mkdir(parents=True, exist_ok=True)
    if ESTADO_ESTRELLA.exists():
        st = json.loads(ESTADO_ESTRELLA.read_text(encoding="utf-8"))
    else:
        st = {"balance_inicio": float(acc.balance), "ultima_alerta_ts": 0, "retiro_3000_avisado": False}
        ESTADO_ESTRELLA.write_text(json.dumps(st, indent=2), encoding="utf-8")

    print("=" * 98)
    print(f" MOTOR ESTRELLA {sym} — MULTI-CONO EMPIRICO (D1 + H1 + M15) | SOLO DEMO #{acc.login}")
    print("=" * 98)

    ciclo = 0
    while True:
        try:
            acc = mt5.account_info()
            bal = float(acc.balance)
            gan = bal - float(st["balance_inicio"])
            if gan >= META_RETIRO_BOVEDA_MXN and not st.get("retiro_3000_avisado", False):
                st["retiro_3000_avisado"] = True
                ESTADO_ESTRELLA.write_text(json.dumps(st, indent=2), encoding="utf-8")
                winsound.Beep(1200, 700)
                print(f"\n[!!! BOVEDA PARETO LISTA !!!] Ganancia = +${gan:,.2f} -> RETIRA $3,000 MXN AL BANCO AHORA\n")

            res = evaluar_usdjpy_multicono(sym)
            if not res:
                time.sleep(10)
                continue

            ahora_loc = datetime.now().strftime("%H:%M:%S")
            d1, h1, m15 = res["cono_d1"], res["cono_h1"], res["cono_m15"]
            fp = res["fp"]

            # Imprimir radiografia Multi-Cono cada 4 ciclos (1 min) o inmediatamente si hay senal
            if ciclo % 4 == 0 or res["sig"] != 0:
                print(f"\n[{ahora_loc} Puebla] {sym} @ {res['p_ent']} | Balance=${bal:,.2f} (Ganancia=${gan:+,.2f})")
                print(f"  * Cono D1 (1 Dia):  68%={d1['banda_68']} | 95%={d1['banda_95']} | z*_D1={d1['z_1']:+.2f}")
                print(f"  * Cono H1 (8 Hrs):  68%={h1['banda_68']} | 95%={h1['banda_95']} | z*_8h={h1['z_h']:+.2f}")
                print(f"  * Cono M15 (2 Hrs): 68%={m15['banda_68']} | 95%={m15['banda_95']} | z*_2h={m15['z_h']:+.2f}")
                print(f"  * Niveles Calculados: SL={res['sl']} | TP1(25%+BE)={res['tp1']} ({fp['p_tp1']}%) | TP2={res['tp2']} ({fp['p_tp2']}%) | TP3={res['tp3']} ({fp['p_tp3']}%)")

            if res["sig"] != 0 and res["bar_ts"] > int(st.get("ultima_alerta_ts", 0)):
                st["ultima_alerta_ts"] = res["bar_ts"]
                ESTADO_ESTRELLA.write_text(json.dumps(st, indent=2), encoding="utf-8")
                riesgo_mxn = max(150.0, bal * 0.15)
                lote = calcular_lote_usdjpy(sym, res["sig"], riesgo_mxn, res["sl_d"])
                accion = "COMPRAR (BUY)" if res["sig"] == 1 else "VENDER (SELL)"
                winsound.Beep(950, 500)
                print("\n" + "!" * 98)
                print(f" >>> SENAL ESTRELLA {sym} [{ahora_loc}] -> {accion} | Lote Sugerido: {lote} (Riesgo ${riesgo_mxn:,.0f}) <<<")
                print(f"     ENTRADA: {res['p_ent']} | SL: {res['sl']} | TP1 (Cierra 25% + BE): {res['tp1']} | TP2: {res['tp2']} | TP3: {res['tp3']}")
                print("!" * 98 + "\n")

            ciclo += 1
            time.sleep(15)
        except KeyboardInterrupt:
            print("\n[SALIDA] Motor Estrella detenido.")
            break
        except Exception as ex:
            print(f"[WARN] Reintentando lectura MT5 ({ex})...")
            time.sleep(10)

    mt5.shutdown()

if __name__ == "__main__":
    correr_motor_estrella()
