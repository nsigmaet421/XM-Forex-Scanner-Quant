from datetime import datetime, timezone
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ACTIVOS = ["GOLD#", "BTCUSD#", "ETHUSD#", "USDJPY#", "EURUSD#"]

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", ""), sym_pref.upper()):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_vwap_sesion(df_m15: pd.DataFrame, hora_inicio_utc: int = 0) -> dict:
    """Calcula VWAP anclado desde la apertura de sesion UTC y sus bandas +-1 y +-2 sigma."""
    df = df_m15.copy()
    dt = pd.to_datetime(df["time"], unit="s", utc=True)
    df["dt"] = dt
    # Tomar velas desde el ultimo corte de hora_inicio_utc
    hoy_corte = dt.iloc[-1].replace(hour=hora_inicio_utc, minute=0, second=0, microsecond=0)
    if dt.iloc[-1] < hoy_corte:
        hoy_corte = hoy_corte - pd.Timedelta(days=1)

    sub = df[df["dt"] >= hoy_corte]
    if len(sub) < 2:
        sub = df.tail(24)

    tp = (sub["high"].astype(float) + sub["low"].astype(float) + sub["close"].astype(float)) / 3.0
    vol = sub["tick_volume"].astype(float).clip(lower=1.0)

    cum_v = vol.cumsum()
    vwap = (tp * vol).cumsum() / cum_v
    var = (((tp ** 2) * vol).cumsum() / cum_v) - (vwap ** 2)
    std = np.sqrt(np.maximum(var, 1e-12))

    v_act = float(vwap.iloc[-1])
    s_act = float(std.iloc[-1])
    px_act = float(sub["close"].iloc[-1])
    z_vwap = (px_act - v_act) / max(s_act, 1e-9)

    return {
        "vwap": v_act,
        "std": s_act,
        "z_vwap": float(z_vwap),
        "upper_2s": v_act + 2.0 * s_act,
        "lower_2s": v_act - 2.0 * s_act,
    }

def calcular_order_flow_sintetico(df_m15: pd.DataFrame, ventana: int = 16) -> dict:
    """Estima desequilibrio comprador/vendedor mediante Tick Rule sobre velas recientes."""
    sub = df_m15.tail(ventana + 1).copy()
    diff = sub["close"].astype(float).diff().dropna()
    vol = sub["tick_volume"].astype(float).iloc[1:]

    buy_v = float(vol[diff > 0].sum())
    sell_v = float(vol[diff < 0].sum())
    tot_v = max(buy_v + sell_v, 1.0)
    delta_ratio = (buy_v - sell_v) / tot_v
    return {"delta_ratio": float(delta_ratio), "buy_pct": round((buy_v / tot_v) * 100.0, 1)}

def metrologia_vwap_y_flujo() -> tuple[bool, str]:
    """Valida en RAM que VWAP y Delta Ratio coincidan con su solucion analitica exacta."""
    # Caso sintetico: 4 velas con precios 100, 102, 100, 102 y volumenes iguales -> VWAP exacto = 101.0
    ts_base = int(datetime(2026, 12, 30, 1, 0, tzinfo=timezone.utc).timestamp())
    df_test = pd.DataFrame({
        "time": [ts_base + i * 900 for i in range(4)],
        "high": [100.0, 102.0, 100.0, 102.0],
        "low":  [100.0, 102.0, 100.0, 102.0],
        "close":[100.0, 102.0, 100.0, 102.0],
        "tick_volume": [100.0, 100.0, 100.0, 100.0],
    })
    res_v = calcular_vwap_sesion(df_test, hora_inicio_utc=0)
    res_f = calcular_order_flow_sintetico(df_test, ventana=3)
    # 2 subidas (+100 vol c/u = 200) y 1 bajada (100 vol) -> delta_ratio = (200 - 100)/300 = +0.3333
    ok_v = abs(res_v["vwap"] - 101.0) < 1e-6 and abs(res_v["std"] - 1.0) < 1e-6
    ok_f = abs(res_f["delta_ratio"] - (1.0 / 3.0)) < 1e-4
    ok = ok_v and ok_f
    return ok, f"Metrologia RAM OK -> VWAP={res_v['vwap']:.2f} (101.00) | Std={res_v['std']:.2f} (1.00) | Delta={res_f['delta_ratio']:+.3f} (+0.333)"

def main() -> None:
    ok_cal, msg_cal = metrologia_vwap_y_flujo()
    if not ok_cal:
        print(f"[FALLO METROLOGIA RAM] {msg_cal}. Abortando.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar sensores_liquidez.")
        return

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 124)
    print(f" QUANT LAB — SENSORES DE LIQUIDEZ INSTITUCIONAL (VWAP SESION + ORDER FLOW SINTETICO) | {ahora_pue} Puebla")
    print(f" {msg_cal}")
    print("=" * 124)
    print(f" {'ACTIVO':<8} | {'PRECIO':<10} | {'VWAP_DIA':<10} | {'Z_VWAP':<7} | {'BANDA +-2 SIGMA':<23} | {'DELTA_FLOW':<10} | {'DIAGNOSTICO LIQUIDEZ'}")
    print("-" * 124)

    for a_pref in ACTIVOS:
        sym = resolver_simbolo(a_pref)
        if not sym:
            continue
        rm15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 200)
        tk = mt5.symbol_info_tick(sym)
        info = mt5.symbol_info(sym)
        if rm15 is None or len(rm15) < 50 or not tk or not info:
            continue

        df15 = pd.DataFrame(rm15[:-1])
        dig = info.digits
        vw = calcular_vwap_sesion(df15, hora_inicio_utc=0)
        fl = calcular_order_flow_sintetico(df15, ventana=16)

        z_v = vw["z_vwap"]
        d_r = fl["delta_ratio"]

        if z_v > 1.8 and d_r < 0:
            diag = "DIVERGENCIA BAJISTA (Caro +sin compradores)"
        elif z_v < -1.8 and d_r > 0:
            diag = "ABSORCION ALCISTA (Barato + compradores entrando)"
        elif abs(z_v) <= 0.6:
            diag = "EN EQUILIBRIO INSTITUTIONAL (Zona VWAP)"
        elif z_v > 0.6 and d_r > 0.25:
            diag = "IMPULSO RESPALDADO POR FLUJO COMPRADOR"
        elif z_v < -0.6 and d_r < -0.25:
            diag = "IMPULSO RESPALDADO POR FLUJO VENDEDOR"
        else:
            diag = "FLUJO NEUTRAL / TRANSICION"

        banda_str = f"[{vw['lower_2s']:.{dig}f} - {vw['upper_2s']:.{dig}f}]"
        print(
            f" {sym:<8} | {tk.bid:<10.{dig}f} | {vw['vwap']:<10.{dig}f} | {z_v:+6.2f}  | "
            f"{banda_str:<23} | {d_r:+6.2f} ({fl['buy_pct']:4.1f}%) | {diag}"
        )

    print("=" * 124)
    mt5.shutdown()

if __name__ == "__main__":
    main()
