from datetime import datetime
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ACTIVOS_EVAL = ["GOLD#", "BTCUSD#", "ETHUSD#", "USDJPY#"]

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", ""), sym_pref.upper()):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_hurst_dfa(ts: np.ndarray) -> float:
    n = len(ts)
    if n < 80:
        return 0.50
    y = np.cumsum(ts - np.mean(ts))
    scales = np.array([8, 12, 18, 26, 38, 50])
    scales = scales[scales <= n // 4]
    flucts, valid_s = [], []
    for s in scales:
        n_segs = n // s
        if n_segs < 2:
            continue
        x = np.arange(s)
        rms = [np.sqrt(np.mean((y[v*s:(v+1)*s] - np.polyval(np.polyfit(x, y[v*s:(v+1)*s], 1), x))**2)) for v in range(n_segs)]
        m = np.mean(rms)
        if m > 1e-12:
            flucts.append(m)
            valid_s.append(s)
    if len(valid_s) < 3:
        return 0.50
    return float(np.clip(np.polyfit(np.log(valid_s), np.log(flucts), 1)[0], 0.05, 0.95))

def evaluar_tramo(df: pd.DataFrame, spread_px: float) -> dict:
    cl = df["close"].astype(float).values
    hi = df["high"].astype(float).values
    lo = df["low"].astype(float).values
    vol = df["tick_volume"].astype(float).values

    r = np.log(cl[1:] / cl[:-1])
    tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
    atr = pd.Series(tr).rolling(14).mean().values
    tp = (hi + lo + cl) / 3.0
    # VWAP movil de 24 horas (sesion diaria)
    vwap24 = pd.Series(tp * vol).rolling(24).sum().values / np.maximum(pd.Series(vol).rolling(24).sum().values, 1.0)

    trades_r = []
    i = 210
    n = len(cl) - 36

    while i < n:
        h_exp = calcular_hurst_dfa(r[i-200:i])
        # Order flow sintetico ultimas 12 horas
        diffs = np.diff(cl[i-12:i+1])
        vols = vol[i-11:i+1]
        buy_v = np.sum(vols[diffs > 0])
        sell_v = np.sum(vols[diffs < 0])
        delta_r = (buy_v - sell_v) / max(buy_v + sell_v, 1.0)

        atr_act = atr[i - 1]
        if np.isnan(atr_act) or atr_act <= 0 or (spread_px / atr_act) > 0.15:
            i += 1
            continue

        sig = 0
        if h_exp > 0.55:
            if cl[i] > vwap24[i] and delta_r > 0.15:
                sig = 1
            elif cl[i] < vwap24[i] and delta_r < -0.15:
                sig = -1

        if sig == 0:
            i += 1
            continue

        sl_d = 1.3 * atr_act
        tp_d = 2.0 * sl_d
        costo_r = spread_px / sl_d
        sl_px = cl[i] - sig * sl_d
        tp_px = cl[i] + sig * tp_d

        res_r = 0.0
        salto = 1
        for k in range(1, 36):
            salto = k
            if sig == 1:
                if lo[i + k] <= sl_px:
                    res_r = -1.0 - costo_r
                    break
                if hi[i + k] >= tp_px:
                    res_r = 2.0 - costo_r
                    break
            else:
                if hi[i + k] >= sl_px:
                    res_r = -1.0 - costo_r
                    break
                if lo[i + k] <= tp_px:
                    res_r = 2.0 - costo_r
                    break
        else:
            res_r = (((cl[i + 35] - cl[i]) * sig) / sl_d) - costo_r

        trades_r.append(res_r)
        i += salto

    if not trades_r:
        return {"n": 0, "pf": 0.0, "ev": 0.0, "net": 0.0}
    arr = np.array(trades_r)
    gp = float(np.sum(arr[arr > 0]))
    gl = abs(float(np.sum(arr[arr < 0])))
    return {"n": len(arr), "pf": round(gp / gl, 2) if gl > 0 else 99.9, "ev": round(float(np.mean(arr)), 3), "net": round(float(np.sum(arr)), 2)}

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar la prueba anti-overfitting.")
        return

    print("=" * 118)
    print(" QUANT LAB — PRUEBA ANTI-OVERFITTING (IN-SAMPLE 60% vs OUT-OF-SAMPLE CIEGO 40%) | Regla: DFA + VWAP + OrderFlow")
    print("=" * 118)
    print(f" {'ACTIVO':<8} | {'IS (Trades / PF / EV)':<26} | {'OOS CIEGO (Trades / PF / EV)':<28} | {'DICTAMEN TESTING VERTICAL'}")
    print("-" * 118)

    for a_pref in ACTIVOS_EVAL:
        sym = resolver_simbolo(a_pref)
        if not sym:
            continue
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 2600)
        tk = mt5.symbol_info_tick(sym)
        if rh1 is None or len(rh1) < 1000 or not tk:
            continue

        df = pd.DataFrame(rh1[:-1])
        corte = int(len(df) * 0.60)
        df_is = df.iloc[:corte].reset_index(drop=True)
        df_oos = df.iloc[corte:].reset_index(drop=True)

        sp = float(tk.ask - tk.bid)
        m_is = evaluar_tramo(df_is, sp)
        m_oos = evaluar_tramo(df_oos, sp)

        if m_is["pf"] >= 1.15 and m_oos["pf"] >= 1.15 and m_oos["ev"] > 0.08:
            dictamen = "APROBADO (Robusto Out-of-Sample)"
        elif m_is["pf"] >= 1.15 and m_oos["pf"] < 1.0:
            dictamen = "RECHAZADO (Overfitting detectado)"
        else:
            dictamen = "SIN VENTAJA CONSISTENTE"

        is_str = f"{m_is['n']}t | PF={m_is['pf']:.2f} | EV={m_is['ev']:+.3f}R"
        oos_str = f"{m_oos['n']}t | PF={m_oos['pf']:.2f} | EV={m_oos['ev']:+.3f}R"
        print(f" {sym:<8} | {is_str:<26} | {oos_str:<28} | {dictamen}")

    print("=" * 118)
    mt5.shutdown()

if __name__ == "__main__":
    main()
