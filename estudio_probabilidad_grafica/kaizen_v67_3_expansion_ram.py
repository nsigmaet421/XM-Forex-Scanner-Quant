import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy
from estudio_probabilidad_grafica.simulacion_7_activos_v66 import PIP_SIZE, simular_portafolio_completo

TOP5_SYMS = ("GOLD", "CADJPY", "EURJPY", "CHFJPY", "GBPJPY")

def calcular_hurst_rapido(series_cl: np.ndarray, ventana: int = 64) -> np.ndarray:
    """Calcula Exponente de Hurst rolling (H > 0.52 = tendencia persistente, H < 0.48 = reversion)."""
    n = len(series_cl)
    hurst = np.full(n, 0.50, dtype=float)
    log_p = np.log(series_cl)
    lags = np.array([2, 4, 8, 16], dtype=float)
    log_lags = np.log(lags)
    x_mean = np.mean(log_lags)
    x_var = np.sum((log_lags - x_mean) ** 2)

    for i in range(ventana, n):
        seg = log_p[i - ventana : i]
        taus = [np.std(seg[int(lag):] - seg[:-int(lag)]) for lag in lags]
        if min(taus) <= 1e-12:
            continue
        y = np.log(taus)
        slope = np.sum((log_lags - x_mean) * (y - np.mean(y))) / x_var
        hurst[i] = float(np.clip(slope, 0.10, 0.90))
    return hurst

def preparar_features_cuantitativas(df: pd.DataFrame, p_corto: int, p_largo: int) -> pd.DataFrame:
    df = df.copy().sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    df["atr14"] = tr.rolling(14).mean()
    df["atr60"] = tr.rolling(60).mean()
    df["ef"] = cl.ewm(span=20).mean()
    df["es"] = cl.ewm(span=50).mean()
    df["e200"] = cl.ewm(span=200).mean()
    df["snr"] = (df["ef"] - df["es"]).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)
    df["ker"] = (cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)

    # Cono EWMA + Z-Score de 2 horas (8 velas)
    df["r"] = np.log(cl / cl.shift(1))
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    df["rc"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_corto)) - 1.0)
    df["rl"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_largo)) - 1.0)
    ret_8 = np.log(cl / cl.shift(8))
    df["z_8"] = (ret_8 / (df["sig_ewma"] * np.sqrt(8.0)).replace(0, np.nan)).fillna(0.0)

    # Flujo de Presion Compradora/Vendedora (VPIN proxy basado en cuerpo vs rango)
    rango_vela = (hi - lo).replace(0, np.nan)
    presion_vela = ((cl - lo) / rango_vela).fillna(0.5)
    df["flujo_buy"] = presion_vela.rolling(8).mean().fillna(0.5)

    # Exponente de Hurst rolling
    df["hurst"] = calcular_hurst_rapido(cl.values, ventana=64)

    # RSI14
    delta = cl.diff()
    up = delta.clip(lower=0).rolling(14).mean()
    dn = (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)
    df["rsi14"] = 100.0 - (100.0 / (1.0 + up / dn))
    df["max96"] = hi.shift(1).rolling(96).max()
    df["min96"] = lo.shift(1).rolling(96).min()
    return df

def construir_canales_expansion(usar_hurst_vpin: bool, ampliar_horario_y_reversion: bool) -> dict:
    canales_out = {}
    h_ini_glob = 1 if ampliar_horario_y_reversion else 6
    h_fin_glob = 21 if ampliar_horario_y_reversion else 16

    for sym in TOP5_SYMS:
        pip_sz = PIP_SIZE[sym]
        m15 = preparar_features_cuantitativas(pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet"), 8, 32)
        m15["ent"] = perm_entropy(m15["close"], 30)

        sens_tend = []
        sens_rev = []
        min_pips = 14.0 if sym in ("GOLD", "GBPJPY") else 9.0

        for i in range(210, len(m15) - 45):
            dt = m15["date"].iloc[i]
            if not (0 <= dt.weekday() <= 4 and h_ini_glob <= dt.hour < h_fin_glob):
                continue
            if dt.weekday() == 4 and dt.hour >= 16:
                continue

            atr14, atr60 = float(m15["atr14"].iloc[i]), float(m15["atr60"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < min_pips:
                continue

            ker, ent = float(m15["ker"].iloc[i]), float(m15["ent"].iloc[i])
            c_act, o_act = float(m15["close"].iloc[i]), float(m15["open"].iloc[i])
            ef, es, e200, snr = float(m15["ef"].iloc[i]), float(m15["es"].iloc[i]), float(m15["e200"].iloc[i]), float(m15["snr"].iloc[i])
            rsi = float(m15["rsi14"].iloc[i])
            hurst = float(m15["hurst"].iloc[i])
            flujo = float(m15["flujo_buy"].iloc[i])
            z8 = float(m15["z_8"].iloc[i])

            # 1. Canal Tendencial M15 (con filtro opcional Hurst > 0.51 + Flujo VPIN >= 0.55)
            if (atr14 / max(1e-9, atr60)) > 1.15 and ent <= 0.96 and ker >= 0.25 and abs(ef - es) >= 0.14 * atr14 and snr >= 0.72:
                sig = 1 if (ef > es and c_act > e200 and c_act > o_act and rsi >= 54.0) else (-1 if (ef < es and c_act < e200 and c_act < o_act and rsi <= 46.0) else 0)
                if sig != 0:
                    ok_hv = True
                    if usar_hurst_vpin:
                        ok_hv = (hurst >= 0.51) and ((sig == 1 and flujo >= 0.54) or (sig == -1 and flujo <= 0.46))
                    if ok_hv:
                        r24 = (sig == 1 and c_act > float(m15["max96"].iloc[i])) or (sig == -1 and c_act < float(m15["min96"].iloc[i]))
                        sens_tend.append({
                            "idx": i, "date": dt, "sym": sym, "ses": "EXP", "sig": sig,
                            "p0": c_act, "atr14": atr14, "mult": 1.25, "r24": r24,
                            "rc": float(m15["rc"].iloc[i]), "rl": float(m15["rl"].iloc[i])
                        })

            # 2. Nuevo Canal de Reversion Estadistica en Extremos del Cono (|z_8| >= 2.10 + Hurst < 0.50)
            if ampliar_horario_y_reversion and abs(z8) >= 2.10 and hurst <= 0.50:
                sig_r = -1 if (z8 >= 2.10 and rsi >= 68.0 and c_act < o_act) else (1 if (z8 <= -2.10 and rsi <= 32.0 and c_act > o_act) else 0)
                if sig_r != 0:
                    sens_rev.append({
                        "idx": i, "date": dt, "sym": sym, "ses": "REV_CONO", "sig": sig_r,
                        "p0": c_act, "atr14": atr14, "mult": 1.0, "r24": False,
                        "rc": float(m15["rc"].iloc[i]), "rl": float(m15["rl"].iloc[i])
                    })

        canales_out[f"{sym}_M15_TEND"] = (m15, sens_tend)
        if ampliar_horario_y_reversion:
            canales_out[f"{sym}_M15_CONO_REV"] = (m15, sens_rev)

        # 3. Canal M5 Apertura Ampliada (Londres + NY + Tokio)
        m5 = preparar_features_cuantitativas(pd.read_parquet(DATA_DIR / f"{sym}_M5.parquet"), 24, 96)
        m5["max72"] = m5["high"].shift(1).rolling(72).max()
        m5["min72"] = m5["low"].shift(1).rolling(72).min()
        sens_m5 = []
        for i in range(210, len(m5) - 45):
            dt = m5["date"].iloc[i]
            if not (0 <= dt.weekday() <= 4 and h_ini_glob <= dt.hour < h_fin_glob):
                continue
            atr14, atr60 = float(m5["atr14"].iloc[i]), float(m5["atr60"].iloc[i])
            ker, snr = float(m5["ker"].iloc[i]), float(m5["snr"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < (min_pips * 0.55) or (atr14 / max(1e-9, atr60)) <= 1.20 or ker < 0.34 or snr < 0.92:
                continue
            c_ult, ef, es, e200 = float(m5["close"].iloc[i]), float(m5["ef"].iloc[i]), float(m5["es"].iloc[i]), float(m5["e200"].iloc[i])
            sig = 1 if (ef > es and c_ult > e200 and c_ult > float(m5["max72"].iloc[i])) else (-1 if (ef < es and c_ult < e200 and c_ult < float(m5["min72"].iloc[i])) else 0)
            if sig != 0:
                if usar_hurst_vpin:
                    h5, f5 = float(m5["hurst"].iloc[i]), float(m5["flujo_buy"].iloc[i])
                    if not (h5 >= 0.51 and ((sig == 1 and f5 >= 0.54) or (sig == -1 and f5 <= 0.46))):
                        continue
                sens_m5.append({
                    "idx": i, "date": dt, "sym": sym, "ses": "M5_EXP", "sig": sig,
                    "p0": c_ult, "atr14": atr14, "mult": 1.35, "r24": True,
                    "rc": float(m5["rc"].iloc[i]), "rl": float(m5["rl"].iloc[i])
                })
        canales_out[f"{sym}_M5_EXP"] = (m5, sens_m5)

    return canales_out

if __name__ == "__main__":
    t0 = time.perf_counter()
    experimentos = [
        ("E0_Horario_Base_Sin_Hurst_VPIN", False, False),
        ("E1_Horario_Base + Hurst + VPIN", True,  False),
        ("E2_20h_Dia + Hurst + VPIN + ConoRev", True, True),
    ]

    print("=" * 114)
    print(" KAIZEN v67.3 EN RAM: MAS TRADES + MAYOR WIN RATE (HURST + VPIN + EXPANSION 20H + REVERSION CONO)")
    print("=" * 114)
    print(" Variante                             | Trades | WinRate |   PF | Expectancy | Suma_R   | Surv% | Meta20x% | Med_Dias")
    print("-" * 114)

    for nom, uhv, amp in experimentos:
        c_dict = construir_canales_expansion(uhv, amp)
        r = simular_portafolio_completo(c_dict, "V2_ModB_Hibrido_Acotado")
        print(f" {nom:36s} | {r['trades']:6d} | {r['wr']:6.1f}% | {r['pf']:4.2f} | {r['exp_r']:+9.3f}R | "
              f"{r['suma_r']:+8.1f}R | {r['surv_pct']:4.1f}% | {r['meta_20x_pct']:7.1f}% | {r['med_d']:6.1f} d")
    print("=" * 114)
    print(f"[TIEMPO TOTAL KAIZEN v67.3 EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
