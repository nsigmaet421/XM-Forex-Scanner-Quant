import sys
import numpy as np
import pandas as pd
from scipy.stats import kurtosis, jarque_bera
import MetaTrader5 as mt5

def construir_tick_imbalance_bars(df_m1: pd.DataFrame, init_ticks: float = 800.0, alpha_ewm: float = 0.05) -> pd.DataFrame:
    """Construye Tick Imbalance Bars (AFML Cap. 2) usando regla de ticks ponderados por volumen."""
    cl = df_m1["close"].astype(float).values
    vol = df_m1["tick_volume"].astype(float).values
    ts = df_m1["time"].values

    dp = np.diff(cl, prepend=cl[0])
    b = np.zeros(len(cl))
    last_b = 1.0
    for i in range(len(cl)):
        if dp[i] > 0:
            last_b = 1.0
        elif dp[i] < 0:
            last_b = -1.0
        b[i] = last_b

    signed_vol = b * vol
    exp_t = float(init_ticks)
    exp_b = max(abs(float(np.mean(b[:min(50, len(b))]))), 0.15)

    bars = []
    cum_theta = 0.0
    cum_ticks = 0.0
    start_idx = 0

    for i in range(len(cl)):
        cum_theta += signed_vol[i]
        cum_ticks += vol[i]
        umbral = max(exp_t * exp_b, init_ticks * 0.55)

        if abs(cum_theta) >= umbral and (i - start_idx) >= 2:
            bars.append({
                "time": int(ts[i]),
                "open": cl[start_idx],
                "high": float(np.max(cl[start_idx : i + 1])),
                "low": float(np.min(cl[start_idx : i + 1])),
                "close": cl[i],
                "ticks": cum_ticks,
                "imbalance": cum_theta,
                "duration_min": i - start_idx + 1,
            })
            exp_t = alpha_ewm * cum_ticks + (1.0 - alpha_ewm) * exp_t
            b_bar = abs(cum_theta) / max(cum_ticks, 1.0)
            exp_b = np.clip(alpha_ewm * b_bar + (1.0 - alpha_ewm) * exp_b, 0.15, 0.95)
            cum_theta = 0.0
            cum_ticks = 0.0
            start_idx = i + 1

    return pd.DataFrame(bars)

def calcular_vpin(df_m1: pd.DataFrame, n_buckets: int = 20) -> dict:
    """Calcula VPIN (AFML Cap. 19) sobre cubetas sincronizadas por volumen."""
    cl = df_m1["close"].astype(float).values
    op = df_m1["open"].astype(float).values
    vol = df_m1["tick_volume"].astype(float).values
    v_total = float(np.sum(vol))
    if v_total <= 0 or len(cl) < 30:
        return {"vpin": 0.5, "regime_vpin": "INSUFFICIENT_DATA"}

    v_bucket = max(v_total / (n_buckets * 2.0), 10.0)
    imbalances = []
    v_buy, v_sell, v_acc = 0.0, 0.0, 0.0
    for i in range(len(cl)):
        if cl[i] >= op[i]:
            v_buy += vol[i]
        else:
            v_sell += vol[i]
        v_acc += vol[i]
        if v_acc >= v_bucket:
            imbalances.append(abs(v_buy - v_sell) / max(v_acc, 1e-9))
            v_buy, v_sell, v_acc = 0.0, 0.0, 0.0

    if len(imbalances) < 5:
        return {"vpin": 0.5, "regime_vpin": "LOW_SAMPLES"}
    vpin_val = float(np.mean(imbalances[-n_buckets:]))
    estado = "HIGH_INFORMED_FLOW" if vpin_val >= 0.65 else ("LOW_NOISE_FLOW" if vpin_val <= 0.35 else "BALANCED_FLOW")
    return {"vpin": round(vpin_val, 3), "regime_vpin": estado}

def main() -> None:
    # 1. METROLOGIA RAM
    n_sim = 400
    px_alt = 100.0 + np.array([0.1 if i % 2 == 0 else -0.1 for i in range(n_sim)])
    px_dir = 100.0 + np.cumsum(np.full(n_sim, 0.1))
    df_alt = pd.DataFrame({"time": np.arange(n_sim)*60, "close": px_alt, "tick_volume": np.full(n_sim, 50.0)})
    df_dir = pd.DataFrame({"time": np.arange(n_sim)*60, "close": px_dir, "tick_volume": np.full(n_sim, 50.0)})
    tib_alt = construir_tick_imbalance_bars(df_alt, init_ticks=200.0)
    tib_dir = construir_tick_imbalance_bars(df_dir, init_ticks=200.0)
    if len(tib_dir) <= len(tib_alt) * 5:
        print(f"[FALLO METROLOGIA RAM] Dir={len(tib_dir)} vs Alt={len(tib_alt)}")
        return
    print(f"[METROLOGIA RAM: PASS] TIB Direccional={len(tib_dir)} barras vs TIB Alternante={len(tib_alt)} barras.\n")

    if not mt5.initialize():
        print("[ERROR] Abre MT5.")
        return

    print("=" * 104)
    print(" KAIZEN #6 (AFML CAP. 2) — TICK IMBALANCE BARS vs TIME BARS (M15) EN VIVO")
    print("=" * 104)
    activos = [sys.argv[1]] if len(sys.argv) >= 2 else ["GOLD#", "BTCUSD#"]
    for sym in activos:
        rm1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 0, 5000)
        rm15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 350)
        if rm1 is None or rm15 is None:
            continue
        df_m1 = pd.DataFrame(rm1[:-1])
        df_m15 = pd.DataFrame(rm15[:-1])
        tib = construir_tick_imbalance_bars(df_m1, init_ticks=max(float(df_m1["tick_volume"].sum()) / 220.0, 50.0))

        r_time = np.log(df_m15["close"] / df_m15["close"].shift(1)).dropna().values
        r_tib = np.log(tib["close"] / tib["close"].shift(1)).dropna().values
        jb_t, jb_tib = float(jarque_bera(r_time)[0]), float(jarque_bera(r_tib)[0])
        mejora = ((jb_t - jb_tib) / max(jb_t, 1.0)) * 100.0
        vp = calcular_vpin(df_m1); print(f"  * {sym:<8} | VPIN={vp[\x27vpin\x27]:.3f} ({vp[\x27regime_vpin\x27]}) | TIB Generadas={len(tib):3d} (Duracion media={tib['duration_min'].mean():.1f}m) | Kurtosis Time={kurtosis(r_time):5.2f} -> TIB={kurtosis(r_tib):5.2f} | Ganancia IID={mejora:+.1f}%")
    print("=" * 104)
    mt5.shutdown()

if __name__ == "__main__":
    main()