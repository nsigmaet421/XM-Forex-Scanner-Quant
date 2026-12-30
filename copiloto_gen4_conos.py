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
from xm_forex.gjr_garch import fit_gjr_garch_simple
from xm_forex.har_rv import fit_har_rv
from xm_forex.kelly import kelly_bayesian

ACTIVOS_GEN4 = {
    "USDJPY#": {"sl_min": 0.13, "es_24_7": False, "nu_t": 2.75},
    "BTCUSD#": {"sl_min": 180.0, "es_24_7": True, "nu_t": 2.50},
}

META_RETIRO_BOVEDA_MXN = 3000.0
ESTADO_GEN4 = ROOT / "logs" / "gen4_conos_estado.json"

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", "")):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_lote_y_palanca(sym: str, sig: int, riesgo_mxn: float, sl_dist: float, balance_mxn: float) -> tuple[float, float]:
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    if not info or not tk or sl_dist <= 0 or riesgo_mxn <= 0:
        return 0.0, 0.0
    pr = tk.ask if sig == 1 else tk.bid
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0, 0.0
    lote_rk = riesgo_mxn / max(1e-9, (sl_dist / info.trade_tick_size) * tick_val)
    acc = mt5.account_info()
    margen_disp = float(getattr(acc, "margin_free", 0.0)) * 0.85 if acc else 0.0
    mg_1 = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, sym, 1.0, pr)
    if mg_1 and mg_1 > 0 and margen_disp > 0:
        lote_rk = min(lote_rk, margen_disp / mg_1)
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos = int(np.floor((lote_rk + 1e-9) / paso))
    lote = round(float(min(info.volume_max, max(info.volume_min, pasos * paso))), 2) if lote_rk >= info.volume_min else 0.0
    palanca_ef = round((riesgo_mxn / max(balance_mxn, 1.0)) / max(sl_dist / max(pr, 1e-9), 1e-6), 1)
    return lote, palanca_ef

def mc_first_passage_t_student(p0: float, sig: int, vol_bar: float, nu_t: float, sl_d: float, tp1_d: float, tp2_d: float) -> tuple[float, float]:
    rng = np.random.default_rng(42)
    escala_t = np.sqrt(max(nu_t - 2.0, 0.5) / nu_t)
    shocks = rng.standard_t(df=nu_t, size=(3000, 12)) * escala_t * vol_bar
    paths = p0 * np.exp(np.cumsum(shocks, axis=1))

    sl_px = p0 - sig * sl_d
    tp1_px = p0 + sig * tp1_d
    tp2_px = p0 + sig * tp2_d

    if sig == 1:
        h_sl, h_t1, h_t2 = paths <= sl_px, paths >= tp1_px, paths >= tp2_px
    else:
        h_sl, h_t1, h_t2 = paths >= sl_px, paths <= tp1_px, paths <= tp2_px

    i_sl = np.where(h_sl.any(axis=1), h_sl.argmax(axis=1), 99)
    i_t1 = np.where(h_t1.any(axis=1), h_t1.argmax(axis=1), 99)
    i_t2 = np.where(h_t2.any(axis=1), h_t2.argmax(axis=1), 99)

    p1 = round(float(np.mean((i_t1 < 99) & (i_t1 < i_sl))) * 100.0, 1)
    p2 = round(float(np.mean((i_t2 < 99) & (i_t2 < i_sl))) * 100.0, 1)
    return p1, p2

def evaluar_cono_gen4_v2(sym: str, cfg: dict) -> dict:
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 600)
    if rates is None or len(rates) < 350:
        return {}

    df = pd.DataFrame(rates[:-1])
    bar_ts = int(df["time"].iloc[-1])
    cl, op = df["close"].astype(float), df["open"].astype(float)

    r = np.log(cl / cl.shift(1)).fillna(0.0)
    sig_fast = float(r.ewm(span=24, adjust=False).std(bias=False).iloc[-1])
    sig_slow = float(r.ewm(span=96, adjust=False).std(bias=False).iloc[-1])

    z_1h = float(np.log(cl.iloc[-1] / cl.iloc[-5]) / max(sig_fast * 2.0, 1e-12))
    z_4h = float(np.log(cl.iloc[-1] / cl.iloc[-17]) / max(sig_slow * 4.0, 1e-12))
    skew_24 = float(r.rolling(24).skew().iloc[-1])
    ent = float(perm_entropy(cl, 24).iloc[-1])

    r_arr = r.values
    rv_arr = np.abs(r_arr)
    p_gjr = fit_gjr_garch_simple(r_arr[-350:])
    om, al, gm, bt = p_gjr["omega"], p_gjr["alpha"], p_gjr["gamma"], p_gjr["beta"]
    h2 = float(np.var(r_arr[-350:]))
    for t in range(len(r_arr) - 100, len(r_arr)):
        ind = 1.0 if r_arr[t - 1] < 0 else 0.0
        h2 = max(1e-12, om + (al + gm * ind) * (r_arr[t - 1] ** 2) + bt * h2)
    sig_gjr = float(np.sqrt(h2))

    p_har = fit_har_rv(rv_arr[-350:-1], rv_arr[-349:])
    w_h = np.asarray(p_har.get("weights", p_har.get("coef", [0.0002, 0.3, 0.3, 0.3])), dtype=float)
    b0_h = float(p_har.get("intercept", p_har.get("b0", w_h[0] if len(w_h) == 4 else 0.0)))
    bv = w_h[1:] if len(w_h) == 4 else w_h[:3]
    sig_har = float(max(1e-6, b0_h + bv[0] * rv_arr[-1] + bv[1] * np.mean(rv_arr[-5:]) + bv[2] * np.mean(rv_arr[-22:])))

    vol_hibrida = 0.45 * sig_fast + 0.35 * sig_gjr + 0.20 * sig_har

    tk = mt5.symbol_info_tick(sym)
    c = float(tk.ask if z_1h >= 0 else tk.bid) if tk else float(cl.iloc[-1])
    spread_px = float(tk.ask - tk.bid) if (tk and tk.ask > 0 and tk.bid > 0) else 0.0
    c_vela, o_vela = float(cl.iloc[-1]), float(op.iloc[-1])

    cono_expandiendo = sig_fast > 1.15 * sig_slow
    orden_direccional = ent <= 0.88

    sig = 0
    if cono_expandiendo and orden_direccional:
        if 1.10 <= z_1h <= 2.10 and z_4h > 0.50 and skew_24 > 0.15 and c_vela > o_vela:
            sig = 1
        elif -2.10 <= z_1h <= -1.10 and z_4h < -0.50 and skew_24 < -0.15 and c_vela < o_vela:
            sig = -1

    rad_sl = c * (np.exp(1.05 * vol_hibrida * 2.0) - 1.0)
    rad_tp = c * (np.exp(1.96 * vol_hibrida * np.sqrt(12.0)) - 1.0)
    sl_d = max(cfg["sl_min"], rad_sl)
    tp_d = max(1.60 * sl_d, min(3.20 * sl_d, rad_tp))

    peaje_pct = (spread_px / max(sl_d, 1e-9)) * 100.0
    spread_ok = peaje_pct <= 12.0

    dir_e = 1 if sig >= 0 else -1
    p_tp1, p_tp2 = mc_first_passage_t_student(c, dir_e, vol_hibrida, cfg["nu_t"], sl_d, 0.90 * sl_d, tp_d)

    info = mt5.symbol_info(sym)
    dig = info.digits if info else 3

    return {
        "sym": sym, "bar_ts": bar_ts, "sig": sig if spread_ok else 0,
        "bloqueo_spread": (sig != 0 and not spread_ok),
        "peaje_pct": round(peaje_pct, 1),
        "p_ent": round(c, dig),
        "sl": round(c - dir_e * sl_d, dig),
        "tp1": round(c + dir_e * 0.90 * sl_d, dig),
        "tp2": round(c + dir_e * tp_d, dig),
        "sl_d": sl_d,
        "p_tp1": p_tp1, "p_tp2": p_tp2,
        "z_1h": round(z_1h, 2), "skew": round(skew_24, 2), "ent": round(ent, 3),
        "exp_ratio": round(sig_fast / max(sig_slow, 1e-12), 2),
    }

def vigilar_posiciones_gen4() -> None:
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
        be_px = round((p.price_open + 0.10 * r_dist) if es_c else (p.price_open - 0.10 * r_dist), dig_p)

        if r_act >= 0.90 and ((es_c and p.sl < be_px) or ((not es_c) and p.sl > be_px)):
            winsound.Beep(1100, 350)
            print(f"\n  [>>> ACCION REQUERIDA GEN-4 <<<] #{p.ticket} ({p.symbol}) lleva +{r_act:.2f}R -> CIERRA 40% Y MUEVE SL A {be_px} (BE)")

        if (ahora_ts - int(p.time)) >= 10800:
            winsound.Beep(850, 450)
            print(f"\n  [>>> CIERRE INTRADIA 3H GEN-4 <<<] #{p.ticket} ({p.symbol}) cumplio 3 horas (${p.profit:,.2f}) -> CIERRA POSICION HOY")

def correr_gen4() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 en tu PC antes de iniciar Gen-4.")
        return

    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO SEGURIDAD] Gen-4 SOLO permitido en cuentas DEMO (Modo SOLO LECTURA / SENALES).")
        mt5.shutdown()
        return

    ESTADO_GEN4.parent.mkdir(parents=True, exist_ok=True)
    if ESTADO_GEN4.exists():
        st = json.loads(ESTADO_GEN4.read_text(encoding="utf-8"))
    else:
        st = {"balance_inicio": float(acc.balance), "ultimas_senales": {}, "retiro_3000_avisado": False}
        ESTADO_GEN4.write_text(json.dumps(st, indent=2), encoding="utf-8")

    print("=" * 106)
    print(" GEN-4 v2.1 PARETO 80/20 EN VIVO (WR 67.6% | PF 2.60 | GJR-GARCH + HAR-RV + t-STUDENT + KELLY)")
    print(f" Cuenta DEMO #{acc.login} | Balance=${acc.balance:,.2f} {acc.currency} | Apalancamiento Cuenta=1:{acc.leverage}")
    print("=" * 106)

    ciclo = 0
    while True:
        try:
            acc = mt5.account_info()
            bal = float(acc.balance)
            gan = bal - float(st["balance_inicio"])
            vigilar_posiciones_gen4()

            if gan >= META_RETIRO_BOVEDA_MXN and not st.get("retiro_3000_avisado", False):
                st["retiro_3000_avisado"] = True
                ESTADO_GEN4.write_text(json.dumps(st, indent=2), encoding="utf-8")
                winsound.Beep(1200, 700)
                print(f"\n[!!! BOVEDA PARETO LISTA !!!] Ganancia = +${gan:,.2f} -> RETIRA $3,000 MXN AL BANCO AHORA\n")

            k_bayes = float(kelly_bayesian(12.0, 9.0, 12, 9, payoff_ratio=1.25, kelly_fraction=0.45))
            rk_pct = float(np.clip(k_bayes if gan < META_RETIRO_BOVEDA_MXN else k_bayes * 1.35, 0.05, 0.11))

            ahora_utc = datetime.now(timezone.utc)
            ahora_loc = datetime.now().strftime("%H:%M:%S")
            resumen = []

            ahora_pue = datetime.now()
            dia_pue = ahora_pue.weekday()  # 0=Lun, 4=Vie
            hr_pue = ahora_pue.hour

            for sym_pref, cfg in ACTIVOS_GEN4.items():
                # Filtro Pareto 80/20 validado en RAM (WR=67.6%, PF=2.60):
                # - BTCUSD#: Noche Puebla (18:00-23:59) y bloquear Lunes (dia_pue == 0)
                # - USDJPY#: Madrugada/Manana Puebla (00:00-11:59) y bloquear Viernes (dia_pue == 4)
                if sym_pref == "BTCUSD#":
                    if dia_pue == 0 or not (18 <= hr_pue <= 23):
                        continue
                elif sym_pref == "USDJPY#":
                    if dia_pue >= 4 or not (0 <= hr_pue <= 11):
                        continue
                sym = resolver_simbolo(sym_pref)
                if not sym:
                    continue
                ev = evaluar_cono_gen4_v2(sym, cfg)
                if not ev:
                    continue

                resumen.append(
                    f"{sym} @ {ev['p_ent']} | Exp={ev['exp_ratio']}x | Ent={ev['ent']} | z1h={ev['z_1h']:+.2f} | P_TP1={ev['p_tp1']}%"
                )

                if ev["bloqueo_spread"]:
                    print(f"  [ESCUDO SIX SIGMA SPREAD] Senal en {sym} bloqueada por peaje spread={ev['peaje_pct']}% (>12%)")

                clave = f"{sym}_{ev['bar_ts']}"
                if ev["sig"] != 0 and clave not in st["ultimas_senales"]:
                    st["ultimas_senales"][clave] = ahora_loc
                    ESTADO_GEN4.write_text(json.dumps(st, indent=2), encoding="utf-8")

                    riesgo_mxn = max(120.0, bal * rk_pct)
                    lote, palanca_ef = calcular_lote_y_palanca(sym, ev["sig"], riesgo_mxn, ev["sl_d"], bal)
                    accion = "COMPRAR (BUY)" if ev["sig"] == 1 else "VENDER (SELL)"

                    winsound.Beep(950, 500)
                    print("\n" + "!" * 106)
                    print(f" >>> SENAL GEN-4 v2.0 [{ahora_loc} Puebla] | {sym} -> {accion} | Lote={lote} | Palanca Efectiva={palanca_ef}x <<<")
                    print(f"     Riesgo Kelly={rk_pct*100:.1f}% (${riesgo_mxn:,.0f} MXN) | Peaje Spread={ev['peaje_pct']}% | ExpCono={ev['exp_ratio']}x | Ent={ev['ent']}")
                    print(f"     ENTRADA: {ev['p_ent']} | SL: {ev['sl']} | TP1(40%+BE): {ev['tp1']} [Prob t-Student={ev['p_tp1']}%] | TP2(<=3h): {ev['tp2']} [Prob={ev['p_tp2']}%]")
                    print("!" * 106 + "\n")

            if ciclo % 4 == 0 and resumen:
                print(f"[{ahora_loc} Puebla] Balance=${bal:,.2f} (Gan=${gan:+,.2f}) | " + " || ".join(resumen))

            ciclo += 1
            time.sleep(15)
        except KeyboardInterrupt:
            print("\n[SALIDA] Copiloto Gen-4 v2.0 detenido.")
            break
        except Exception as ex:
            print(f"[WARN] Reintentando lectura MT5 ({ex})...")
            time.sleep(10)

    mt5.shutdown()

if __name__ == "__main__":
    correr_gen4()
