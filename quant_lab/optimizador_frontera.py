import sys
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

def calibrar_ornstein_uhlenbeck(precios: np.ndarray) -> dict:
    """Calibra parametros O-U continuos (mu, theta, sigma, half_life) segun AFML Cap. 13."""
    x_t = precios[:-1]
    dx = np.diff(precios)
    b, a = np.polyfit(x_t, dx, 1)
    b_clip = float(np.clip(b, -0.99, -1e-4))
    theta = float(-np.log(1.0 + b_clip))
    mu = float(-a / b_clip)
    res = dx - (a + b * x_t)
    sigma = float(np.std(res, ddof=1))
    half_life = float(np.log(2.0) / max(theta, 1e-6))
    return {"mu_eq": round(mu, 4), "theta_rev": round(theta, 4), "sigma_ou": round(sigma, 4), "half_life_bars": round(half_life, 1)}

def optimizar_frontera_sl_tp(p0: float, side: int, z_pool: np.ndarray, sig_act: float, atr_val: float, spread: float, digits: int, pasos: int = 32) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    z_clean = z_pool[~np.isnan(z_pool)]
    shocks = rng.choice(z_clean, size=(5000, pasos), replace=True) * sig_act
    paths = p0 * np.exp(np.cumsum(shocks, axis=1))

    filas = []
    for sl_m in [1.0, 1.3, 1.6, 2.0]:
        sl_d = sl_m * atr_val
        sl_px = p0 - side * sl_d
        h_sl = (paths <= sl_px) if side == 1 else (paths >= sl_px)
        i_sl = np.where(h_sl.any(axis=1), h_sl.argmax(axis=1), 999)

        for tp_r in [1.2, 1.5, 2.0, 2.5]:
            tp_d = tp_r * sl_d
            tp_px = p0 + side * tp_d
            h_tp = (paths >= tp_px) if side == 1 else (paths <= tp_px)
            i_tp = np.where(h_tp.any(axis=1), h_tp.argmax(axis=1), 999)

            win_mask = (i_tp < 999) & (i_tp < i_sl)
            loss_mask = (i_sl < 999) & (i_sl <= i_tp)
            timeout_mask = ~(win_mask | loss_mask)

            cost_r = spread / max(sl_d, 1e-9)
            r_final = np.zeros(5000)
            r_final[win_mask] = tp_r - cost_r
            r_final[loss_mask] = -1.0 - cost_r
            if timeout_mask.any():
                r_to = (side * (paths[timeout_mask, -1] - p0)) / max(sl_d, 1e-9) - cost_r
                r_final[timeout_mask] = r_to

            ev = float(np.mean(r_final))
            sd = float(np.std(r_final, ddof=1))
            sharpe_op = ev / max(sd, 1e-9)
            filas.append({
                "sl_mult": sl_m,
                "tp_rr": tp_r,
                "sl_dist": round(sl_d, digits),
                "sl_px": round(sl_px, digits),
                "tp_px": round(tp_px, digits),
                "win_pct": round(float(win_mask.mean() * 100.0), 1),
                "loss_pct": round(float(loss_mask.mean() * 100.0), 1),
                "ev_r": round(ev, 3),
                "sharpe_op": round(sharpe_op, 3),
            })

    return pd.DataFrame(filas).sort_values(by=["ev_r", "sharpe_op"], ascending=False).reset_index(drop=True)

def main() -> None:
    rng_m = np.random.default_rng(10)
    df_m = optimizar_frontera_sl_tp(100.0, 1, rng_m.normal(0, 1, 500), 0.005, 1.0, 0.10, 2, 32)
    if df_m["ev_r"].max() >= 0.05 or len(df_m) != 16:
        print("[FALLO METROLOGIA RAM]")
        return

    sym = sys.argv[1] if len(sys.argv) >= 2 else "BTCUSD#"
    dir_str = sys.argv[2].upper() if len(sys.argv) >= 3 else "LONG"
    horas = int(sys.argv[3]) if len(sys.argv) >= 4 else 8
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
    res = optimizar_frontera_sl_tp(p0, side, z_pool, float(sig_ewm[-1]), atr1h, float(tk.ask - tk.bid), info.digits, pasos=horas * 4)
    print("=" * 98)
    print(f" OPTIMIZADOR DE FRONTERA SL/TP (5,000 RUTAS MC) | {sym} {dir_str} | Entrada={p0:.{info.digits}f} | Horiz={horas}h")
    print("=" * 98)
    print(res.head(8).to_string(index=False))
    print("=" * 98)

if __name__ == "__main__":
    main()