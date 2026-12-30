import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR_7 = ROOT / "data" / "portafolio_7_activos"
DATA_DIR_N = ROOT / "data" / "nuevos_activos_dt"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

ACTIVOS_PRUEBA = {
    "EURJPY": (DATA_DIR_7 / "EURJPY_M15.parquet", 0.015, 0.14),
    "CADJPY": (DATA_DIR_7 / "CADJPY_M15.parquet", 0.016, 0.14),
    "USDJPY": (DATA_DIR_7 / "USDJPY_M15.parquet", 0.011, 0.13),
    "GOLD":   (DATA_DIR_7 / "GOLD_M15.parquet",   0.250, 2.20),
    "BTCUSD": (DATA_DIR_N / "BTCUSD_M15.parquet", 10.00, 180.0),
}

def simular_motor_puro_conos(sym: str, path_pq: Path, spread_px: float, sl_min: float) -> dict:
    """Motor Gen-4: 0 EMAs, 0 RSI. Decision 100% por Cono EWMA + Entropia + Presion de Shock."""
    df = pd.read_parquet(path_pq).sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]

    # 1. Volatilidad EWMA instantanea (span=24 = 6 horas) y estructural (span=96 = 24 horas)
    r = np.log(cl / cl.shift(1))
    sig_fast = r.ewm(span=24, adjust=False).std(bias=False)
    sig_slow = r.ewm(span=96, adjust=False).std(bias=False)

    # 2. Z-score del Cono de 1 hora (4 velas M15) y Cono de 4 horas (16 velas M15)
    z_1h = (np.log(cl / cl.shift(4)) / (sig_fast * 2.0).replace(0, np.nan)).fillna(0.0)
    z_4h = (np.log(cl / cl.shift(16)) / (sig_slow * 4.0).replace(0, np.nan)).fillna(0.0)

    # 3. Asimetria (Skewness) empirica de ultimas 24 velas + Entropia de Permutacion
    skew_24 = r.rolling(24).skew().fillna(0.0)
    ent = perm_entropy(cl, 24).fillna(1.0)

    # 4. Radio del Cono 68% a 1 hora (SL) y Cono 95% a 3 horas (TP)
    rad_sl = (cl * (np.exp(1.05 * sig_fast * 2.0) - 1.0)).values
    rad_tp = (cl * (np.exp(1.96 * sig_fast * np.sqrt(12.0)) - 1.0)).values

    cl_v, hi_v, lo_v, op_v = cl.values, hi.values, lo.values, op.values
    z1_v, z4_v, sk_v, en_v = z_1h.values, z_4h.values, skew_24.values, ent.values
    sf_v, ss_v = sig_fast.values, sig_slow.values
    dates = df["date"].values

    trades = []
    cooldown = 0

    for i in range(100, len(df) - 16):
        if i < cooldown:
            continue
        dt = pd.Timestamp(dates[i])
        if sym != "BTCUSD" and dt.weekday() > 4:
            continue

        # Condicion pura de Cono:
        # - Expansion de volatilidad (cono abriendose: sig_fast > 1.15 * sig_slow)
        # - Orden direccional (entropia < 0.88)
        # - Ruptura limpia del borde 68% del cono de 1h (|z_1h| >= 1.10) sin agotamiento extremo (|z_4h| < 2.20)
        if sf_v[i] <= 1.15 * ss_v[i] or en_v[i] > 0.88:
            continue

        c, o = float(cl_v[i]), float(op_v[i])
        sig = 0
        if 1.10 <= z1_v[i] <= 2.10 and z4_v[i] > 0.50 and sk_v[i] > 0.15 and c > o:
            sig = 1
        elif -2.10 <= z1_v[i] <= -1.10 and z4_v[i] < -0.50 and sk_v[i] < -0.15 and c < o:
            sig = -1

        if sig == 0:
            continue

        # SL = Borde 68% del Cono 1h | TP = Borde 95% del Cono 3h
        sl_d = max(sl_min, float(rad_sl[i]))
        tp_d = max(1.60 * sl_d, min(3.20 * sl_d, float(rad_tp[i])))

        sl_px = c - sig * sl_d
        tp1_px = c + sig * (0.90 * sl_d)
        tp2_px = c + sig * tp_d

        fric_r = spread_px / sl_d
        pnl_r = -fric_r
        peso = 1.00
        sl_act = sl_px
        t1 = False
        dur = 12  # Cierre intradia estricto en max 3 horas (12 velas M15)

        for k in range(1, 13):
            hk, lk, ck = float(hi_v[i + k]), float(lo_v[i + k]), float(cl_v[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.40 * 0.90
                peso = 0.60
                sl_act = c + sig * (0.10 * sl_d)
            if t1 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                pnl_r += peso * (tp_d / sl_d)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl_v[i + 12]) - c) / sl_d)

        trades.append({"dt": dt, "pnl_r": pnl_r})
        cooldown = i + max(3, dur // 2)

    df_t = pd.DataFrame(trades)
    semanas = max(1.0, (df["date"].iloc[-1] - df["date"].iloc[0]).days / 7.0)
    r = df_t["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum())) if len(l) > 0 and abs(l.sum()) > 0 else 99.0
    return {
        "trades": len(r),
        "por_sem": len(r) / semanas,
        "wr": len(w) / len(r) * 100.0,
        "pf": pf,
        "exp_r": float(np.mean(r)),
        "suma_r": float(np.sum(r)),
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    print("=" * 106)
    print(" GEN-4 MOTOR PURO DE CONOS EN RAM (0 EMAs, 0 RSI, 0 HORARIOS VIEJOS | CIERRE <= 3 HORAS)")
    print("=" * 106)
    print(" Activo   | Trades | Trades/Sem | WinRate | ProfitFactor | Expectancy | Suma_R")
    print("-" * 106)
    tot_r = []
    for sym, (p_pq, sp, slm) in ACTIVOS_PRUEBA.items():
        res = simular_motor_puro_conos(sym, p_pq, sp, slm)
        print(f" {sym:8s} | {res['trades']:6d} | {res['por_sem']:10.2f} | {res['wr']:6.1f}% | {res['pf']:12.2f} | "
              f"{res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
    print("=" * 106)
    print(f"[TIEMPO TOTAL GEN-4 PURO CONOS EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
