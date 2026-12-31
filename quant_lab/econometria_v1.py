from datetime import datetime, timezone
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ACTIVOS_CORE = ["USDJPY#", "EURJPY#", "GBPJPY#", "GOLD#", "BTCUSD#", "ETHUSD#", "EURUSD#", "AUDUSD#"]
DRIVERS_CANDIDATOS = [
    ("EURUSD", ["EURUSD#", "EURUSD"]),
    ("USDJPY", ["USDJPY#", "USDJPY"]),
    ("GOLD",   ["GOLD#", "GOLD", "XAUUSD#", "XAUUSD"]),
    ("BTCUSD", ["BTCUSD#", "BTCUSD"]),
]

def resolver_simbolo(lista_nombres: list[str]) -> str | None:
    for s in lista_nombres:
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_hurst_dfa(ts: np.ndarray) -> float:
    """Estima el Exponente de Hurst mediante Detrended Fluctuation Analysis (DFA-1)."""
    n = len(ts)
    if n < 100:
        return 0.50
    y = np.cumsum(ts - np.mean(ts))
    scales = np.unique(np.logspace(np.log10(8), np.log10(n // 4), num=10).astype(int))
    flucts = []
    valid_scales = []

    for s in scales:
        n_segs = n // s
        if n_segs < 2:
            continue
        rms = []
        x = np.arange(s)
        for v in range(n_segs):
            seg = y[v * s:(v + 1) * s]
            coef = np.polyfit(x, seg, 1)
            fit = coef[0] * x + coef[1]
            rms.append(np.sqrt(np.mean((seg - fit) ** 2)))
        mean_rms = np.mean(rms)
        if mean_rms > 1e-12:
            flucts.append(mean_rms)
            valid_scales.append(s)

    if len(valid_scales) < 4:
        return 0.50
    slope = np.polyfit(np.log(valid_scales), np.log(flucts), 1)[0]
    return float(np.clip(slope, 0.10, 0.95))

def self_test_kaizen() -> tuple[bool, str]:
    rng = np.random.default_rng(2026)
    muestras = [calcular_hurst_dfa(rng.normal(0.0, 1.0, size=300)) for _ in range(30)]
    media_h = float(np.mean(muestras))
    ok = (0.47 <= media_h <= 0.53)
    return ok, f"Calibracion DFA (30 sims N=300): Media_RW={media_h:.3f}"

def calcular_rvol_horario(df_h1: pd.DataFrame) -> float:
    if len(df_h1) < 48 or "tick_volume" not in df_h1.columns:
        return 1.0
    df = df_h1.copy()
    df["hora"] = pd.to_datetime(df["time"], unit="s").dt.hour
    hora_actual = int(df["hora"].iloc[-1])
    vol_actual = float(df["tick_volume"].iloc[-1])
    hist_misma_hora = df[df["hora"] == hora_actual]["tick_volume"].iloc[:-1].tail(20)
    if len(hist_misma_hora) < 3:
        return 1.0
    return vol_actual / max(float(hist_misma_hora.mean()), 1.0)

def main() -> None:
    ok_cal, msg_cal = self_test_kaizen()
    if not ok_cal:
        print(f"[FALLO CALIBRACION KAIZEN] {msg_cal}. Abortando.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar el laboratorio.")
        return

    acc = mt5.account_info()
    if not acc:
        mt5.shutdown()
        return

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ahora_utc = datetime.now(timezone.utc).strftime("%H:%M UTC")

    print("=" * 124)
    print(f" QUANT LAB v1.3 — CAZADOR DE REGIMEN (H > 0.58) | Cuenta #{acc.login} ({acc.currency}) | Balance: ${acc.balance:,.2f}")
    print(f" {msg_cal} | {ahora_pue} Puebla ({ahora_utc})")
    print("=" * 124)

    print("\n[1. CONTEXTO INTER-MERCADO (DRIVERS MACRO)]")
    drivers_str = []
    for etiqueta, candidatos in DRIVERS_CANDIDATOS:
        sym = resolver_simbolo(candidatos)
        if not sym:
            continue
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 30)
        if rh1 is None or len(rh1) < 25:
            continue
        c = pd.DataFrame(rh1[:-1])["close"].astype(float)
        ret_4h = (c.iloc[-1] / c.iloc[-5] - 1.0) * 100.0
        ret_24h = (c.iloc[-1] / c.iloc[-25] - 1.0) * 100.0
        drivers_str.append(f"{etiqueta}: 4h={ret_4h:+.2f}% | 24h={ret_24h:+.2f}%")
    print("  " + "  ||  ".join(drivers_str))

    print("\n[2. ESCANEO DE REGIMEN CALIBRADO (H1 / M15)]")
    print(f" {'ACTIVO':<8} | {'PRECIO':<10} | {'PEAJE':<6} | {'HURST(DFA)':<10} | {'RVOL_H':<6} | {'AR(1)':<6} | {'z1h':<6} | {'z4h':<6} | {'LOTE 1.5%':<9} | {'ESTADO'}")
    print("-" * 124)

    riesgo_usd = acc.balance * 0.015
    candidatos_activos = []

    for a_pref in ACTIVOS_CORE:
        sym = resolver_simbolo([a_pref, a_pref.replace("#", "")])
        if not sym:
            continue
        rm15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 350)
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 500)
        rh4 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H4, 0, 120)
        tk = mt5.symbol_info_tick(sym)
        info = mt5.symbol_info(sym)

        if rm15 is None or rh1 is None or rh4 is None or not tk or not info:
            continue

        df15 = pd.DataFrame(rm15[:-1])
        df1h = pd.DataFrame(rh1[:-1])
        df4h = pd.DataFrame(rh4[:-1])

        c15 = df15["close"].astype(float)
        c1h = df1h["close"].astype(float)
        c4h = df4h["close"].astype(float)

        r15 = np.log(c15 / c15.shift(1)).dropna().values
        r1h = np.log(c1h / c1h.shift(1)).fillna(0.0)
        r4h = np.log(c4h / c4h.shift(1)).fillna(0.0)

        h_exp = calcular_hurst_dfa(r15[-300:])
        ar1 = float(pd.Series(r15[-100:]).autocorr(lag=1))
        rvol = calcular_rvol_horario(df1h)

        z1h = float(np.log(c1h.iloc[-1] / c1h.iloc[-2]) / max(float(r1h.ewm(span=24).std().iloc[-1]), 1e-12))
        z4h = float(np.log(c4h.iloc[-1] / c4h.iloc[-2]) / max(float(r4h.ewm(span=24).std().iloc[-1]), 1e-12))

        tr1h = np.maximum(df1h["high"] - df1h["low"], np.maximum((df1h["high"] - c1h.shift(1)).abs(), (df1h["low"] - c1h.shift(1)).abs()))
        atr1h = float(tr1h.rolling(14).mean().iloc[-1])
        spread = float(tk.ask - tk.bid)
        peaje = (spread / max(atr1h, 1e-9)) * 100.0

        sl_est = 1.2 * atr1h
        tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
        lote = 0.0
        if tick_val > 0 and info.trade_tick_size > 0 and sl_est > 0:
            raw = riesgo_usd / ((sl_est / info.trade_tick_size) * tick_val)
            paso = info.volume_step if info.volume_step > 0 else 0.01
            lote = round(max(info.volume_min, np.floor(raw / paso) * paso), 2)

        if h_exp > 0.58 and peaje < 12.0 and rvol >= 1.0:
            estado = ">>> SETUP H > 0.58 <<<"
            candidatos_activos.append(sym)
        elif h_exp > 0.58:
            estado = "H>0.58 (Filtro Costo/Vol)"
        elif h_exp < 0.42:
            estado = "REVERSION (H < 0.42)"
        else:
            estado = "RUIDO (Esperar)"

        dig = info.digits
        print(
            f" {sym:<8} | {tk.bid:<10.{dig}f} | {peaje:4.1f}%  | {h_exp:^10.2f} | "
            f"{rvol:4.2f}x  | {ar1:+5.2f}  | {z1h:+5.2f}  | {z4h:+5.2f}  | {lote:6.2f}    | {estado}"
        )

    print("=" * 124)
    if candidatos_activos:
        print(f"[ALERTA QUANT] Activos listos para Zoom Profundo: {', '.join(candidatos_activos)}")
    else:
        print("[VEREDICTO QUANT] Ningun activo supera H > 0.58 con volumen y spread limpios en este momento.")
    mt5.shutdown()

if __name__ == "__main__":
    main()
