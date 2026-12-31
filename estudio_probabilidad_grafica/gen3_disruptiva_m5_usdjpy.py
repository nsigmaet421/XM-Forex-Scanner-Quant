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

def preparar_microestructura_m5() -> pd.DataFrame:
    """Construye herramientas cuantitativas intradia puras sobre USDJPY M5 (sin EMA/RSI/MACD)."""
    df = pd.read_parquet(DATA_DIR / "USDJPY_M5.parquet").sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]
    vol = df["tick_volume"].astype(float).replace(0, 1.0) if "tick_volume" in df.columns else pd.Series(1.0, index=df.index)

    # 1. VWAP Diario + Desviacion Estandar Ponderada por Volumen (Bandas Institucionales +-2 sigma)
    df["dia"] = df["date"].dt.normalize()
    tp = (hi + lo + cl) / 3.0
    cum_pv = (tp * vol).groupby(df["dia"]).cumsum()
    cum_v = vol.groupby(df["dia"]).cumsum()
    vwap = cum_pv / cum_v
    df["vwap"] = vwap

    cum_pv2 = ((tp ** 2) * vol).groupby(df["dia"]).cumsum()
    var_vwap = np.maximum((cum_pv2 / cum_v) - (vwap ** 2), 1e-10)
    df["vwap_z"] = (cl - vwap) / np.sqrt(var_vwap)

    # 2. Order Flow Imbalance (OFI) y Absorcion Institucional de Mecha
    rango = (hi - lo).replace(0, 1e-9)
    cuerpo = (cl - op).abs()
    mecha_inf = np.minimum(op, cl) - lo
    mecha_sup = hi - np.maximum(op, cl)
    vol_rel = vol / vol.rolling(24).median().replace(0, 1.0)

    ofi_vela = ((cl - op) / rango) * vol_rel
    df["ofi_acum4"] = ofi_vela.rolling(4).sum().fillna(0.0)
    df["abs_alcista"] = (mecha_inf > 2.2 * cuerpo) & (mecha_inf > 0.55 * rango) & (vol_rel >= 1.5)
    df["abs_bajista"] = (mecha_sup > 2.2 * cuerpo) & (mecha_sup > 0.55 * rango) & (vol_rel >= 1.5)

    # 3. Compresion de Cono EWMA (Volatilidad rapida 12 velas vs lenta 96 velas) + Entropia
    r = np.log(cl / cl.shift(1))
    sig_fast = r.ewm(span=12, adjust=False).std(bias=False)
    sig_slow = r.ewm(span=96, adjust=False).std(bias=False)
    df["ratio_cono"] = (sig_fast / sig_slow.replace(0, 1e-9)).fillna(1.0)
    df["sig_fast"] = sig_fast.fillna(0.0003)
    df["entropia"] = perm_entropy(cl, 24).fillna(1.0)

    # Rango de compresion de ultimas 6 velas M5 (30 minutos)
    df["hi_30m"] = hi.shift(1).rolling(6).max()
    df["lo_30m"] = lo.shift(1).rolling(6).min()
    return df

def simular_gen3_m5(df: pd.DataFrame, motor: str, sl_pips_min: float, tp_mult_r: float) -> dict:
    """Simula operaciones intradia puras en M5 (duracion max 24 velas = 2 horas, cierre en el mismo dia)."""
    cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
    vwap, vwap_z = df["vwap"].values, df["vwap_z"].values
    ofi4 = df["ofi_acum4"].values
    abs_up, abs_dn = df["abs_alcista"].values, df["abs_bajista"].values
    r_cono, sig_f, ent = df["ratio_cono"].values, df["sig_fast"].values, df["entropia"].values
    hi30, lo30 = df["hi_30m"].values, df["lo_30m"].values
    dates = df["date"].values

    trades = []
    cooldown = 0

    for i in range(100, len(df) - 30):
        if i < cooldown:
            continue
        dt = pd.Timestamp(dates[i])
        # Sesiones activas de liquidez (Londres + NY: 07:00 a 18:00 UTC = 01:00 a 12:00 PM Puebla)
        if dt.weekday() > 4 or not (7 <= dt.hour < 18):
            continue

        c, o = float(cl[i]), float(op[i])
        sig = 0

        if motor == "D1_Absorcion_OFI":
            if abs_up[i] and ofi4[i] > 0.35 and vwap_z[i] < -0.5:
                sig = 1
            elif abs_dn[i] and ofi4[i] < -0.35 and vwap_z[i] > 0.5:
                sig = -1

        elif motor == "D2_Compresion_Cono_Entropia":
            if r_cono[i] <= 0.72 and ent[i] <= 0.88:
                if c > hi30[i] and ofi4[i] > 1.10:
                    sig = 1
                elif c < lo30[i] and ofi4[i] < -1.10:
                    sig = -1

        elif motor == "D3_Regresion_VWAP_2Sigma":
            if vwap_z[i] <= -2.05 and c > o and abs_up[i]:
                sig = 1
            elif vwap_z[i] >= 2.05 and c < o and abs_dn[i]:
                sig = -1

        elif motor == "D4_COMBO_DISRUPTIVO_3M":
            c_up = (abs_up[i] and ofi4[i] > 0.35 and vwap_z[i] < -0.5) or (r_cono[i] <= 0.72 and ent[i] <= 0.88 and c > hi30[i] and ofi4[i] > 1.10) or (vwap_z[i] <= -2.05 and c > o and abs_up[i])
            c_dn = (abs_dn[i] and ofi4[i] < -0.35 and vwap_z[i] > 0.5) or (r_cono[i] <= 0.72 and ent[i] <= 0.88 and c < lo30[i] and ofi4[i] < -1.10) or (vwap_z[i] >= 2.05 and c < o and abs_dn[i])
            sig = 1 if c_up else (-1 if c_dn else 0)

        if sig == 0:
            continue

        # SL ultra-preciso basado en Cono EWMA rapido de 30 min (6 velas M5)
        rad_30m = c * (np.exp(1.25 * float(sig_f[i]) * np.sqrt(6.0)) - 1.0)
        sl_d = max(sl_pips_min * 0.01, min(0.18, rad_30m))
        sl_px = c - sig * sl_d
        tp1_px = c + sig * (1.00 * sl_d)
        tp2_px = c + sig * (tp_mult_r * sl_d)

        # Friccion real XM (spread ~1.1 pips = 0.011 JPY)
        friccion_r = 0.011 / sl_d
        pnl_r = -friccion_r
        peso = 1.00
        sl_act = sl_px
        t1 = False
        dur = 24

        for k in range(1, 25):  # Max 24 velas M5 = 2 horas intradia
            hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.50 * 1.00
                peso = 0.50
                sl_act = c + sig * (0.10 * sl_d)
            if t1 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                pnl_r += 0.50 * tp_mult_r
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl[i + 24]) - c) / sl_d)

        # Calcular palanca efectiva necesaria para arriesgar 4% del cartucho con ese SL corto
        sl_pct = sl_d / c
        palanca_ef = 0.04 / max(sl_pct, 1e-6)
        trades.append({"dt": dt, "pnl_r": pnl_r, "sl_pips": sl_d / 0.01, "palanca": palanca_ef})
        cooldown = i + max(3, dur // 2)

    df_t = pd.DataFrame(trades)
    if len(df_t) == 0:
        return {"trades": 0, "por_dia": 0.0, "sl_pips": 0.0, "palanca": 0.0, "wr": 0.0, "pf": 0.0, "exp_r": 0.0, "suma_r": 0.0}

    dias_op = max(1, df_t["dt"].dt.date.nunique())
    r = df_t["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum())) if len(l) > 0 and abs(l.sum()) > 0 else 99.0
    return {
        "trades": len(r),
        "por_dia": len(r) / dias_op,
        "sl_pips": float(df_t["sl_pips"].mean()),
        "palanca": float(df_t["palanca"].mean()),
        "wr": len(w) / len(r) * 100.0,
        "pf": pf,
        "exp_r": float(np.mean(r)),
        "suma_r": float(np.sum(r)),
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    df = preparar_microestructura_m5()
    print("=" * 116)
    print(" GEN-3 DISRUPTIVA EN RAM: MICROESTRUCTURA M5 USDJPY (OFI + COMPRESION CONO + VWAP 2-SIGMA | <= 2 HORAS)")
    print("=" * 116)
    print(" Motor / Configuracion               | Trades | Trades/Dia | SL_Pips | Palanca_Ef | WinRate |   PF | Expectancy | Suma_R")
    print("-" * 116)
    pruebas = [
        ("D1_Absorcion_OFI (SL 6p, TP 2.0R)",        "D1_Absorcion_OFI",            6.0, 2.0),
        ("D2_Compresion_Cono_Entropia (SL 6p, 2.2R)","D2_Compresion_Cono_Entropia", 6.0, 2.2),
        ("D3_Regresion_VWAP_2Sigma (SL 6p, 1.8R)",   "D3_Regresion_VWAP_2Sigma",    6.0, 1.8),
        ("D4_COMBO_DISRUPTIVO (SL 6p, TP 2.0R)",     "D4_COMBO_DISRUPTIVO_3M",      6.0, 2.0),
        ("D4_COMBO_DISRUPTIVO (SL 8p, TP 2.2R)",     "D4_COMBO_DISRUPTIVO_3M",      8.0, 2.2),
    ]
    for nom, mot, slp, tpm in pruebas:
        res = simular_gen3_m5(df, mot, slp, tpm)
        print(f" {nom:37s} | {res['trades']:6d} | {res['por_dia']:10.2f} | {res['sl_pips']:5.1f} p | "
              f"{res['palanca']:8.1f}x | {res['wr']:6.1f}% | {res['pf']:4.2f} | {res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
    print("=" * 116)
    print(f"[TIEMPO TOTAL GEN-3 DISRUPTIVA EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
