import sys
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.upper(), sym_pref.upper() + "#"):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_bandas_empiricas(cl_arr: np.ndarray, horizonte: int, span: int = 60) -> dict:
    p0 = float(cl_arr[-1])
    r = np.log(cl_arr[1:] / cl_arr[:-1])
    sig_ew = pd.Series(r).ewm(span=span, adjust=False).std(bias=False).values
    sig_act = float(sig_ew[-1])

    acc_r = pd.Series(r).rolling(horizonte).sum().values
    sig_base = np.roll(sig_ew, horizonte)
    valid = (~np.isnan(acc_r)) & (np.arange(len(acc_r)) >= span + horizonte)
    z_emp = acc_r[valid] / np.maximum(sig_base[valid] * np.sqrt(horizonte), 1e-12)

    q68 = np.nanquantile(z_emp, [0.16, 0.84])
    q95 = np.nanquantile(z_emp, [0.025, 0.975])
    vol_h = sig_act * np.sqrt(horizonte)

    z_innov_1bar = r[span:] / np.maximum(sig_ew[span:], 1e-12)

    return {
        "b68": (float(p0 * np.exp(q68[0] * vol_h)), float(p0 * np.exp(q68[1] * vol_h))),
        "b95": (float(p0 * np.exp(q95[0] * vol_h)), float(p0 * np.exp(q95[1] * vol_h))),
        "z_innov": z_innov_1bar,
        "sig_act": sig_act,
    }

def simular_mc_matriz(p0: float, sig_dir: int, z_pool: np.ndarray, sig_act: float, sl_d: float) -> list[dict]:
    rng = np.random.default_rng(42)
    z_clean = z_pool[~np.isnan(z_pool)]
    # 5,000 trayectorias a 48 velas M15 (12 horas de horizonte intradia)
    shocks = rng.choice(z_clean, size=(5000, 48), replace=True) * sig_act
    paths = p0 * np.exp(np.cumsum(shocks, axis=1))

    sl_px = p0 - sig_dir * sl_d
    h_sl = (paths <= sl_px) if sig_dir == 1 else (paths >= sl_px)
    i_sl = np.where(h_sl.any(axis=1), h_sl.argmax(axis=1), 999)

    resultados = []
    for rr in [1.0, 1.5, 2.0, 2.5, 3.0]:
        tp_px = p0 + sig_dir * (rr * sl_d)
        h_tp = (paths >= tp_px) if sig_dir == 1 else (paths <= tp_px)
        i_tp = np.where(h_tp.any(axis=1), h_tp.argmax(axis=1), 999)
        prob_win = float(np.mean((i_tp < 999) & (i_tp < i_sl))) * 100.0
        prob_loss = float(np.mean((i_sl < 999) & (i_sl <= i_tp))) * 100.0
        ev_r = (prob_win / 100.0) * rr - (prob_loss / 100.0) * 1.0
        resultados.append({"rr": rr, "tp_px": tp_px, "prob": prob_win, "loss": prob_loss, "ev": ev_r})
    return resultados

def main() -> None:
    sym_arg = sys.argv[1] if len(sys.argv) > 1 else "BTCUSD#"
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar el auditor.")
        return

    acc = mt5.account_info()
    sym = resolver_simbolo(sym_arg)
    if not acc or not sym:
        print(f"[ERROR] No se pudo cargar cuenta o simbolo {sym_arg}.")
        mt5.shutdown()
        return

    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    dig = info.digits

    rm15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 1000)
    rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 1000)
    rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 300)

    df15 = pd.DataFrame(rm15[:-1])
    df1h = pd.DataFrame(rh1[:-1])
    dfd1 = pd.DataFrame(rd1[:-1])

    c15 = df15["close"].astype(float)
    c1h = df1h["close"].astype(float)
    cd1 = dfd1["close"].astype(float)

    tr1h = np.maximum(df1h["high"] - df1h["low"], np.maximum((df1h["high"] - c1h.shift(1)).abs(), (df1h["low"] - c1h.shift(1)).abs()))
    atr1h = float(tr1h.rolling(14).mean().iloc[-1])

    tr15 = np.maximum(df15["high"] - df15["low"], np.maximum((df15["high"] - c15.shift(1)).abs(), (df15["low"] - c15.shift(1)).abs()))
    atr15 = float(tr15.rolling(14).mean().iloc[-1])

    b_m15 = calcular_bandas_empiricas(c15.values, horizonte=8, span=60)
    b_h1 = calcular_bandas_empiricas(c1h.values, horizonte=8, span=60)
    b_d1 = calcular_bandas_empiricas(cd1.values, horizonte=1, span=30)

    hi_24h, lo_24h = float(df1h["high"].tail(24).max()), float(df1h["low"].tail(24).min())
    hi_72h, lo_72h = float(df1h["high"].tail(72).max()), float(df1h["low"].tail(72).min())

    hi_24 = df1h["high"].astype(float).tail(24)
    lo_24 = df1h["low"].astype(float).tail(24)
    cl_25 = df1h["close"].astype(float).tail(25)
    var_p = float(np.mean(np.log(hi_24 / np.maximum(lo_24, 1e-12)) ** 2) / (4.0 * np.log(2.0)))
    r_cc = np.log(cl_25 / cl_25.shift(1)).dropna()
    vr_park = float(np.sqrt(var_p / max(float(np.var(r_cc, ddof=1)), 1e-14)))
    kurt_1h = float(np.log(df1h["close"].astype(float) / df1h["close"].astype(float).shift(1)).dropna().tail(60).kurt())
    mult_sl = 1.5 if (vr_park > 1.25 or kurt_1h > 4.0) else 1.2
    sl_base = round(mult_sl * atr1h, dig)
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    paso = info.volume_step if info.volume_step > 0 else 0.01

    def calc_lote_y_riesgo(pct: float) -> tuple[float, float]:
        rk_obj = acc.balance * pct
        riesgo_1lote = (sl_base / max(info.trade_tick_size, 1e-9)) * tick_val
        raw = rk_obj / max(1e-9, riesgo_1lote)
        lote = round(max(info.volume_min, np.floor(raw / paso) * paso), 2)
        riesgo_real = lote * riesgo_1lote
        return lote, riesgo_real

    lote_1, rk_real_1 = calc_lote_y_riesgo(0.01)
    lote_2, rk_real_2 = calc_lote_y_riesgo(0.02)

    print("=" * 102)
    print(f" AUDITOR PROFUNDO v2: {sym} | Bid={tk.bid:.{dig}f} Ask={tk.ask:.{dig}f} | Spread={(tk.ask-tk.bid):.{dig}f}")
    print(f" Cuenta #{acc.login} | Balance=${acc.balance:,.2f} {acc.currency} | ATR_M15={atr15:.{dig}f} | ATR_H1={atr1h:.{dig}f}")
    print("=" * 102)
    print(f" [ESTRUCTURA Y LIQUIDEZ]")
    print(f"  * Rango 24H: Low = {lo_24h:.{dig}f}  <--->  High = {hi_24h:.{dig}f}")
    print(f"  * Rango 72H: Low = {lo_72h:.{dig}f}  <--->  High = {hi_72h:.{dig}f}")
    print(f" [CONOS EMPIRICOS DE PROBABILIDAD]")
    print(f"  * Cono M15 (2h):  68% [{b_m15['b68'][0]:.{dig}f} - {b_m15['b68'][1]:.{dig}f}] | 95% [{b_m15['b95'][0]:.{dig}f} - {b_m15['b95'][1]:.{dig}f}]")
    print(f"  * Cono H1  (8h):  68% [{b_h1['b68'][0]:.{dig}f} - {b_h1['b68'][1]:.{dig}f}] | 95% [{b_h1['b95'][0]:.{dig}f} - {b_h1['b95'][1]:.{dig}f}]")
    print(f"  * Cono D1  (24h): 68% [{b_d1['b68'][0]:.{dig}f} - {b_d1['b68'][1]:.{dig}f}] | 95% [{b_d1['b95'][0]:.{dig}f} - {b_d1['b95'][1]:.{dig}f}]")
    print(f" [DIMENSIONAMIENTO DE RIESGO REAL (SL Estructural = {sl_base:.{dig}f})]")
    print(f"  * Perfil Conservador (~1%): Lote = {lote_1:.2f} -> Riesgo Real = ${rk_real_1:.2f} USD ({rk_real_1/acc.balance*100:.2f}%)")
    print(f"  * Perfil Estandar    (~2%): Lote = {lote_2:.2f} -> Riesgo Real = ${rk_real_2:.2f} USD ({rk_real_2/acc.balance*100:.2f}%)")

    for direccion, label in [(1, "COMPRA (LONG)"), (-1, "VENTA (SHORT)")]:
        p_ref = tk.ask if direccion == 1 else tk.bid
        mc = simular_mc_matriz(p_ref, direccion, b_m15["z_innov"], b_m15["sig_act"], sl_base)
        print(f"\n --- ESCENARIO {label} (Entrada={p_ref:.{dig}f} | SL={(p_ref - direccion*sl_base):.{dig}f}) ---")
        for m in mc:
            print(f"   R:R 1:{m['rr']:<3.1f} | TP={m['tp_px']:<{dig+4}.{dig}f} | Win={m['prob']:5.1f}% | Loss={m['loss']:5.1f}% | EV={m['ev']:+5.2f}R")

    print("=" * 102)
    mt5.shutdown()

if __name__ == "__main__":
    main()

