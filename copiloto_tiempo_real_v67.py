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

TOP5_ACTIVOS = {
    "GOLD#":   {"pip": 0.10, "base": "GOLD"},
    "CADJPY#": {"pip": 0.01, "base": "CADJPY"},
    "EURJPY#": {"pip": 0.01, "base": "EURJPY"},
    "CHFJPY#": {"pip": 0.01, "base": "CHFJPY"},
    "GBPJPY#": {"pip": 0.01, "base": "GBPJPY"},
}

CARTUCHO_INICIAL_MXN = 3000.0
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

def analizar_cono_y_probabilidad(cl_arr: np.ndarray, p0: float, sig: int, sl_dist: float, g1: float, g2: float, g3: float) -> dict:
    r = np.log(cl_arr[1:] / cl_arr[:-1])
    sig_ew = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).values
    sig_act = float(sig_ew[-1])

    ret_16 = float(np.log(cl_arr[-1] / cl_arr[-17])) if len(cl_arr) >= 17 else 0.0
    z_reg = ret_16 / max(sig_act * np.sqrt(16.0), 1e-12)
    ruptura = abs(z_reg) > 1.96

    banda95_lo = round(float(p0 * np.exp(-1.96 * sig_act * np.sqrt(32.0))), 3)
    banda95_hi = round(float(p0 * np.exp(+1.96 * sig_act * np.sqrt(32.0))), 3)

    z_pool = r[60:] / np.maximum(sig_ew[60:], 1e-12)
    z_pool = z_pool[~np.isnan(z_pool)]
    rng = np.random.default_rng(42)
    shocks = rng.choice(z_pool, size=(5000, 40), replace=True) * sig_act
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
        "sig_ewma_pct": round(sig_act * 100.0, 4),
        "z_regimen": round(z_reg, 2),
        "ruptura": ruptura,
        "cono95_8h": (banda95_lo, banda95_hi),
        "p_tp1": round(float(np.mean((i_t1 < 99) & (i_t1 < i_sl))) * 100.0, 1),
        "p_tp2": round(float(np.mean((i_t2 < 99) & (i_t2 < i_sl))) * 100.0, 1),
        "p_tp3": round(float(np.mean((i_t3 < 99) & (i_t3 < i_sl))) * 100.0, 1),
    }

def cargar_estado_copiloto(balance_actual: float) -> dict:
    ESTADO_COPILOTO.parent.mkdir(parents=True, exist_ok=True)
    if ESTADO_COPILOTO.exists():
        try:
            return json.loads(ESTADO_COPILOTO.read_text(encoding="utf-8"))
        except Exception:
            pass
    st = {
        "balance_inicio": balance_actual,
        "alerta_retiro_3000_emitida": False,
        "ultimas_alertas": {},
    }
    ESTADO_COPILOTO.write_text(json.dumps(st, indent=2), encoding="utf-8")
    return st

def guardar_estado_copiloto(st: dict) -> None:
    tmp = ESTADO_COPILOTO.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, indent=2), encoding="utf-8")
    os.replace(str(tmp), str(ESTADO_COPILOTO))

def evaluar_canales_vivo() -> list[dict]:
    ahora = datetime.now(timezone.utc)
    dow, hr = ahora.weekday(), ahora.hour
    hallazgos = []
    es_dia_operativo = (0 <= dow <= 3)

    specs = [
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "GOLD#",   6, 16, 15.0, 0.26, 0.68),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "EURJPY#", 7, 16, 10.0, 0.26, 0.98),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "GBPJPY#", 7, 16, 14.0, 0.26, 0.98),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "CHFJPY#", 7, 16, 10.0, 0.26, 1.03),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "CADJPY#", 7, 16, 10.0, 0.26, 1.03),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GOLD#",   6,  8,  8.0, 0.35, 0.90),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "EURJPY#", 7,  9,  6.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GBPJPY#", 7,  9,  8.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CHFJPY#", 7,  9,  6.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CADJPY#", 7,  9,  6.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GOLD#",   8, 12, 22.0, 0.35, 0.95),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "EURJPY#", 8, 12, 12.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GBPJPY#", 8, 12, 16.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CHFJPY#", 8, 12, 12.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CADJPY#", 8, 12, 12.0, 0.35, 1.00),
        ("H1_TEND",  mt5.TIMEFRAME_H1,  220, 24, "GOLD#",   7, 17, 30.0, 0.35, 1.00),
    ]

    for canal, tf, n_bars, m24, sym_pref, h_ini, h_fin, min_pips, ker_m, snr_m in specs:
        if not (es_dia_operativo and h_ini <= hr < h_fin):
            continue
        sym = resolver_simbolo_mt5(sym_pref)
        if not sym:
            continue
        rates = mt5.copy_rates_from_pos(sym, tf, 0, n_bars)
        if rates is None or len(rates) < 210:
            continue

        df = pd.DataFrame(rates[:-1])
        bar_ts = int(df["time"].iloc[-1])
        cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        pip_sz = TOP5_ACTIVOS[sym_pref]["pip"]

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
        p_entrada = float(tk.ask if sig == 1 else tk.bid)

        r_tmp = np.log(cl.values[1:] / cl.values[:-1])
        sig_ew = float(pd.Series(r_tmp).ewm(span=60, adjust=False).std(bias=False).iloc[-1])
        radio_2h = p_entrada * (np.exp(1.0 * sig_ew * np.sqrt(8.0)) - 1.0)
        radio_8h = p_entrada * (np.exp(1.0 * sig_ew * np.sqrt(32.0)) - 1.0)

        sl_d = max(10.0 * pip_sz, min(3.50 * atr14, max(1.75 * atr14, radio_2h)))
        esc_tp = min(1.25, max(0.80, (radio_8h / max(1e-9, sl_d)) / 2.20))
        g1, g2, g3 = round(0.85 * esc_tp, 2), round(2.00 * esc_tp, 2), round(3.20 * esc_tp, 2)

        cono = analizar_cono_y_probabilidad(cl.values, p_entrada, sig, sl_d, g1, g2, g3)
        info = mt5.symbol_info(sym)
        dig = info.digits if info else 3

        hallazgos.append({
            "clave": f"{sym}_{canal}_{bar_ts}",
            "sym": sym,
            "canal": canal,
            "sig": sig,
            "accion": "COMPRAR (BUY)" if sig == 1 else "VENDER (SELL)",
            "entrada": round(p_entrada, dig),
            "sl": round(p_entrada - sig * sl_d, dig),
            "tp1_be": round(p_entrada + sig * (g1 * sl_d), dig),
            "tp2": round(p_entrada + sig * (g2 * sl_d), dig),
            "tp3_final": round(p_entrada + sig * (g3 * sl_d), dig),
            "sl_dist": sl_d,
            "g1": g1, "g2": g2, "g3": g3,
            "cono": cono,
        })
    return hallazgos

def correr_copiloto() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 en tu PC antes de iniciar el Copiloto.")
        return

    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO SEGURIDAD] Este Copiloto SOLO funciona en cuentas DEMO (Modo SOLO LECTURA / SENALES).")
        mt5.shutdown()
        return
    bal_ini = float(acc.balance)
    st = cargar_estado_copiloto(bal_ini)

    print("=" * 94)
    print(" COPILOTO TIEMPO REAL v67.4 (REGLA H1: WR 59.6%) — TOP 5 + CONO EWMA + BOVEDA $3,000 MXN")
    print(f" Cuenta MT5: #{acc.login} ({acc.server}) | Balance: ${acc.balance:,.2f} {acc.currency}")
    print(" Activos Monitoreados: GOLD#, CADJPY#, EURJPY#, CHFJPY#, GBPJPY#")
    print("=" * 94)

    def vigilar_posiciones_manuales():
        pos_abiertas = mt5.positions_get() or []
        ahora_ts = int(datetime.now(timezone.utc).timestamp())
        for p in pos_abiertas:
            es_c = (p.type == mt5.POSITION_TYPE_BUY)
            if p.sl <= 0:
                winsound.Beep(1400, 500)
                print(f"\n  [!!! POKA-YOKE ERROR HUMANO !!!] #{p.ticket} ({p.symbol}) ESTA ABIERTA SIN STOP LOSS -> PON SL INMEDIATAMENTE")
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

            # Aviso mover SL a Break-Even al alcanzar +0.75R
            if r_act >= 0.85 and ((es_c and p.sl < be_px) or ((not es_c) and p.sl > be_px)):
                winsound.Beep(1100, 350)
                print(f"\n  [>>> ACCION REQUERIDA: BREAK-EVEN <<<] #{p.ticket} ({p.symbol}) lleva +{r_act:.2f}R -> CIERRA 25% DE LOTE Y MUEVE TU SL A {be_px} (BREAK-EVEN) AHORA")

            # Aviso cierre temporal TS_NEG_3H si lleva >= 3 horas (10800s) en perdida
            edad_seg = ahora_ts - int(p.time)
            if edad_seg >= 10800 and p.profit < 0:
                winsound.Beep(800, 450)
                print(f"\n  [>>> ALERTA TIEMPO 3H <<<] #{p.ticket} ({p.symbol}) lleva >3h en negativo (${p.profit:,.2f}) -> CIERRA POSICION AHORA")

    while True:
        try:
            acc = mt5.account_info()
            bal = float(acc.balance) if acc else bal_ini
            eq = float(acc.equity) if acc else bal
            ganancia_neta = bal - float(st["balance_inicio"])
            vigilar_posiciones_manuales()

            if ganancia_neta >= META_RETIRO_BOVEDA_MXN and not st.get("alerta_retiro_3000_emitida", False):
                st["alerta_retiro_3000_emitida"] = True
                guardar_estado_copiloto(st)
                winsound.Beep(1200, 700)
                print("\n" + "!" * 94)
                print(f" [BOVEDA PARETO LISTA] GANANCIA NETA = +${ganancia_neta:,.2f} {acc.currency} (>= $3,000 MXN)")
                print(" ACCION OBLIGATORIA: RETIRA $3,000 MXN AL BANCO AHORA PARA DEJAR TU RIESGO EN $0.00")
                print("!" * 94 + "\n")

            senales = evaluar_canales_vivo()
            ahora_loc = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if not senales:
                print(f"[{ahora_loc}] Escaneando Top 5... | Balance=${bal:,.2f} | Equity=${eq:,.2f} | Ganancia=${ganancia_neta:+,.2f} | Sin gatillo activo")
            else:
                for s in senales:
                    if s["clave"] in st["ultimas_alertas"]:
                        continue
                    st["ultimas_alertas"][s["clave"]] = ahora_loc
                    guardar_estado_copiloto(st)

                    c = s["cono"]
                    riesgo_mxn = max(150.0, bal * 0.15)
                    lote = calcular_lote_sugerido(s["sym"], s["sig"], riesgo_mxn, s["sl_dist"])

                    winsound.Beep(950, 400)
                    print("\n" + "=" * 94)
                    print(f" >>> NUEVA SENAL EN VIVO [{ahora_loc}] | {s['sym']} ({s['canal']}) -> {s['accion']} <<<")
                    print("=" * 94)
                    if c["ruptura"]:
                        print(f"  [ALERTA REGIMEN] z*={c['z_regimen']} -> RUPTURA ACTIVA: EVITAR ENTRAR O REDUCIR LOTE")
                    else:
                        print(f"  [REGIMEN ESTABLE] z*={c['z_regimen']} | Vol EWMA={c['sig_ewma_pct']}% | Cono 95% (8h)={c['cono95_8h']}")
                    print(f"  * ENTRADA AHORA:      {s['entrada']}")
                    print(f"  * STOP LOSS (SL):     {s['sl']}   (Riesgo ${riesgo_mxn:,.0f} -> Lote MT5: {lote})")
                    print(f"  * TP1 (Mover a BE):   {s['tp1_be']}   [+{s['g1']}R | Prob. antes SL: {c['p_tp1']}%]")
                    print(f"  * TP2 (Parcial):      {s['tp2']}   [+{s['g2']}R | Prob. antes SL: {c['p_tp2']}%]")
                    print(f"  * TP3 (Take Profit):  {s['tp3_final']}   [+{s['g3']}R | Prob. antes SL: {c['p_tp3']}%]")
                    print("=" * 94 + "\n")

            time.sleep(15)
        except KeyboardInterrupt:
            print("\n[SALIDA] Copiloto detenido por el Operador.")
            break
        except Exception as ex:
            print(f"[WARN] Reintentando lectura MT5 ({ex})...")
            time.sleep(10)

    mt5.shutdown()

if __name__ == "__main__":
    correr_copiloto()
