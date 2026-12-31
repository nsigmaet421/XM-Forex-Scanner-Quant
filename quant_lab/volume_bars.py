from datetime import datetime
import numpy as np
import pandas as pd
from scipy.stats import kurtosis, jarque_bera
import MetaTrader5 as mt5

ACTIVOS_VBARS = ["GOLD#", "BTCUSD#", "US100Cash#", "US500Cash#", "OILCash#"]

def construir_volume_bars(df_m1: pd.DataFrame, n_target_bars: int = 300) -> tuple[pd.DataFrame, float]:
    """Convierte velas M1 en Barras de Volumen Constante (Lopez de Prado, AFML Cap. 2)."""
    vol_total = float(df_m1["tick_volume"].sum())
    vol_umbral = max(vol_total / max(n_target_bars, 1), 1.0)
    cum_vol = np.cumsum(df_m1["tick_volume"].astype(float).values)
    df = df_m1.copy()
    df["bar_id"] = np.floor(cum_vol / vol_umbral).astype(int)

    vbars = df.groupby("bar_id", as_index=False).agg(
        time_open=("time", "first"),
        time_close=("time", "last"),
        open=("open", "first"),
        high=("high", "max"),
        low=("low", "min"),
        close=("close", "last"),
        volume=("tick_volume", "sum"),
        n_mins=("time", "count"),
    )
    # Descartar la ultima barra incompleta en formacion
    if len(vbars) > 2:
        vbars = vbars.iloc[:-1].reset_index(drop=True)
    return vbars, vol_umbral

def calcular_hurst_dfa(ts: np.ndarray) -> float:
    n = len(ts)
    if n < 80:
        return 0.50
    y = np.cumsum(ts - np.mean(ts))
    scales = np.unique(np.logspace(np.log10(8), np.log10(n // 4), num=10).astype(int))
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

def metrologia_volume_bars() -> bool:
    df_syn = pd.DataFrame({
        "time": np.arange(100) * 60,
        "open": np.linspace(100, 110, 100),
        "high": np.linspace(101, 111, 100),
        "low": np.linspace(99, 109, 100),
        "close": np.linspace(100.5, 110.5, 100),
        "tick_volume": np.full(100, 10.0),
    })
    vb, umbral = construir_volume_bars(df_syn, n_target_bars=10)
    return abs(umbral - 100.0) < 1e-6 and len(vb) == 10 and abs(vb["volume"].iloc[1] - 100.0) < 1e-6

def main() -> None:
    if not metrologia_volume_bars():
        print("[FALLO METROLOGIA RAM] Error en construccion de Volume Bars.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar volume_bars.")
        return

    print("=" * 116)
    print(f" QUANT LAB — INFORMATION-DRIVEN VOLUME BARS (AFML CAP. 2) | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(" Metrologia RAM: PASS | Muestreo por Flujo Real de Transacciones (Elimina distorsion de horas muertas)")
    print("=" * 116)
    print(f" {'ACTIVO':<11} | {'UMBRAL VOL':<11} | {'KURT TIME':<9} | {'KURT VBAR':<9} | {'MEJORA IID':<11} | {'HURST VBAR':<10} | {'RITMO ACTUAL (Min/Barra)'}")
    print("-" * 116)

    for sym in ACTIVOS_VBARS:
        if not mt5.symbol_info(sym):
            continue
        mt5.symbol_select(sym, True)
        r_m1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 0, 5000)
        r_m15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 350)
        if r_m1 is None or r_m15 is None or len(r_m1) < 2000:
            continue

        df1 = pd.DataFrame(r_m1[:-1])
        df15 = pd.DataFrame(r_m15[:-1])
        ret_time = np.log(df15["close"] / df15["close"].shift(1)).dropna().values

        vbars, umbral = construir_volume_bars(df1, n_target_bars=len(ret_time))
        ret_vol = np.log(vbars["close"].values[1:] / vbars["close"].values[:-1])

        k_t, jb_t = float(kurtosis(ret_time)), float(jarque_bera(ret_time)[0])
        k_v, jb_v = float(kurtosis(ret_vol)), float(jarque_bera(ret_vol)[0])
        mejora = ((jb_t - jb_v) / max(jb_t, 1.0)) * 100.0
        h_vbar = calcular_hurst_dfa(ret_vol[-250:])
        mins_ult = float(vbars["n_mins"].tail(5).mean())

        ritmo = f"{mins_ult:4.1f}m ({'ACELERADO' if mins_ult < 11 else ('LENTO' if mins_ult > 20 else 'NORMAL')})"
        print(
            f" {sym:<11} | {umbral:9.0f}t  | {k_t:7.2f}   | {k_v:7.2f}   | {mejora:+8.1f}%   | "
            f"{h_vbar:^10.3f} | {ritmo}"
        )

    print("=" * 116)
    mt5.shutdown()

if __name__ == "__main__":
    main()

