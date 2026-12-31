import sys
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

def evaluar_curva_limite(p0: float, side: int, z_pool: np.ndarray, sig_act: float, atr_val: float, sl_mult: float, tp_rr: float, spread: float, digits: int) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    z_clean = z_pool[~np.isnan(z_pool)]
    shocks = rng.choice(z_clean, size=(5000, 32), replace=True) * sig_act
    paths = p0 * np.exp(np.cumsum(shocks, axis=1))

    sl_d = sl_mult * atr_val
    tp_d = tp_rr * sl_d
    cost_r = spread / max(sl_d, 1e-9)

    filas = []
    for dist_atr in [0.0, 0.25, 0.50, 0.75, 1.00, 1.25]:
        entry_lim = p0 - side * (dist_atr * atr_val)
        sl_px = entry_lim - side * sl_d
        tp_px = entry_lim + side * tp_d

        if dist_atr == 0.0:
            i_fill = np.zeros(5000, dtype=int)
        else:
            hit_lim = (paths <= entry_lim) if side == 1 else (paths >= entry_lim)
            i_fill = np.where(hit_lim.any(axis=1), hit_lim.argmax(axis=1), 999)

        p_fill_2h = float(np.mean(i_fill < 8)) * 100.0
        p_fill_4h = float(np.mean(i_fill < 16)) * 100.0
        p_fill_8h = float(np.mean(i_fill < 32)) * 100.0

        r_cond = []
        for idx in range(5000):
            f_step = int(i_fill[idx])
            if f_step >= 32:
                continue
            rem_path = paths[idx, f_step:]
            if side == 1:
                h_s = np.where(rem_path <= sl_px)[0]
                h_t = np.where(rem_path >= tp_px)[0]
            else:
                h_s = np.where(rem_path >= sl_px)[0]
                h_t = np.where(rem_path <= tp_px)[0]
            t_s = int(h_s[0]) if len(h_s) > 0 else 999
            t_t = int(h_t[0]) if len(h_t) > 0 else 999
            if t_t < 999 and t_t < t_s:
                r_cond.append(tp_rr - cost_r)
            elif t_s < 999 and t_s <= t_t:
                r_cond.append(-1.0 - cost_r)
            else:
                r_cond.append((side * (float(rem_path[-1]) - entry_lim)) / max(sl_d, 1e-9) - cost_r)

        ev_cond = float(np.mean(r_cond)) if len(r_cond) > 0 else 0.0
        ev_compuesto = (p_fill_4h / 100.0) * ev_cond

        filas.append({
            "dist_atr": dist_atr,
            "entry_px": round(entry_lim, digits),
            "sl_px": round(sl_px, digits),
            "tp_px": round(tp_px, digits),
            "fill_2h_pct": round(p_fill_2h, 1),
            "fill_4h_pct": round(p_fill_4h, 1),
            "fill_8h_pct": round(p_fill_8h, 1),
            "ev_si_llena": round(ev_cond, 3),
            "ev_comp_4h": round(ev_compuesto, 3),
        })
    return pd.DataFrame(filas)

def main() -> None:
    sym = sys.argv[1] if len(sys.argv) >= 2 else "BTCUSD#"
    dir_str = sys.argv[2].upper() if len(sys.argv) >= 3 else "LONG"
    side = 1 if dir_str == "LONG" else -1

    if not mt5.initialize():
        print("[ERROR] Abre MT5.")
        return

    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 400)
    rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 100)
    mt5.shutdown()

    if not info or not tk or r15 is None or rh1 is None:
        print(f"[ERROR] Datos insuficientes para {sym}.")
        return

    df15, df1h = pd.DataFrame(r15[:-1]), pd.DataFrame(rh1[:-1])
    r_log = np.log(df15["close"] / df15["close"].shift(1)).dropna()
    sig_ewm = r_log.ewm(span=60, adjust=False).std().values
    z_pool = r_log.values[60:] / np.maximum(sig_ewm[60:], 1e-12)
    tr1h = np.maximum(df1h["high"] - df1h["low"], np.maximum((df1h["high"] - df1h["close"].shift(1)).abs(), (df1h["low"] - df1h["close"].shift(1)).abs()))
    atr1h = float(tr1h.rolling(14).mean().iloc[-1])

    p0 = float(tk.ask) if side == 1 else float(tk.bid)
    res = evaluar_curva_limite(p0, side, z_pool, float(sig_ewm[-1]), atr1h, 1.5, 2.0, float(tk.ask - tk.bid), info.digits)
    print("=" * 108)
    print(f" LIMIT ORDER FILL ESTIMATOR (5,000 RUTAS) | {sym} {dir_str}_LIMIT | Ref={p0:.{info.digits}f}")
    print("=" * 108)
    print(res.to_string(index=False))
    print("=" * 108)

if __name__ == "__main__":
    main()