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
from motor_estrella_usdjpy import calcular_reloj_aceleracion_regimen

def test_poder_predictivo_weibull(df_h1: pd.DataFrame) -> None:
    """Test 1: Comprueba en 14,500 horas reales de USDJPY si Riesgo Weibull alto anticipa rupturas reales."""
    cl = df_h1["close"].astype(float).values
    r = np.log(cl[1:] / cl[:-1])
    sig = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).values

    rupturas_zona_tranquila = []
    rupturas_zona_critica = []

    for i in range(500, len(cl) - 25, 4):
        rb = calcular_reloj_aceleracion_regimen(cl[: i + 1], span_ewma=60)
        riesgo_w = rb["riesgo_weibull_pct"]

        # Medir si en las proximas 24 horas ocurre una ruptura formal (|z*| > 1.96)
        sig_act = float(sig[i - 1])
        ret_fut_max = np.max(np.abs(np.log(cl[i + 1 : i + 25] / cl[i])))
        hubo_ruptura_24h = (ret_fut_max / max(sig_act * np.sqrt(12.0), 1e-12)) > 1.96

        if riesgo_w < 40.0:
            rupturas_zona_tranquila.append(hubo_ruptura_24h)
        elif riesgo_w >= 75.0:
            rupturas_zona_critica.append(hubo_ruptura_24h)

    tasa_tranq = float(np.mean(rupturas_zona_tranquila)) * 100.0 if rupturas_zona_tranquila else 0.0
    tasa_crit = float(np.mean(rupturas_zona_critica)) * 100.0 if rupturas_zona_critica else 0.0

    print("=" * 98)
    print(" [TEST 1 EN RAM] PODER PREDICTIVO DEL RELOJ DE ACELERACION WEIBULL (USDJPY H1 XM)")
    print("=" * 98)
    print(f"  * Zona Tranquila (Weibull < 40%, N={len(rupturas_zona_tranquila):4d}): Tasa de ruptura real en 24h = {tasa_tranq:5.1f}%")
    print(f"  * Zona Critica   (Weibull >= 75%, N={len(rupturas_zona_critica):4d}): Tasa de ruptura real en 24h = {tasa_crit:5.1f}%")
    lift = tasa_crit - tasa_tranq
    veredicto = "VALIDADO (+riesgo real detectado)" if lift > 3.0 else "NEUTRO / SIN VENTAJA PREDICTIVA"
    print(f"  * Diferencial (Lift): {lift:+5.1f} puntos porcentuales -> Veredicto: {veredicto}")
    print("=" * 98 + "\n")

def test_backtest_motor_estrella(df_d1: pd.DataFrame, df_h1: pd.DataFrame, df_m15: pd.DataFrame) -> None:
    """Test 2: Backtest en RAM de motor_estrella_usdjpy (3 Conos Encajados + Regla H1 25% TP1 + BE)."""
    cl = df_m15["close"].astype(float)
    hi = df_m15["high"].astype(float)
    lo = df_m15["low"].astype(float)
    op = df_m15["open"].astype(float)

    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = tr.rolling(14).mean().values
    atr60 = tr.rolling(60).mean().values
    ker = ((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).values
    ent = perm_entropy(cl, 30).values
    ef = cl.ewm(span=20).mean().values
    es = cl.ewm(span=50).mean().values
    e200 = cl.ewm(span=200).mean().values
    snr = ((cl.ewm(span=20).mean() - cl.ewm(span=50).mean()).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)).values

    delta = cl.diff()
    rsi14 = (100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))).values

    r_m15 = np.log(cl.values[1:] / cl.values[:-1])
    sig_ew_m15 = pd.Series(r_m15).ewm(span=60, adjust=False).std(bias=False).values

    # Precalcular Riesgo Weibull y Cono 8h en H1 alineado por timestamp
    cl_h1 = df_h1["close"].astype(float).values
    ts_h1 = df_h1["date"].values
    r_h1 = np.log(cl_h1[1:] / cl_h1[:-1])
    sig_ew_h1 = pd.Series(r_h1).ewm(span=60, adjust=False).std(bias=False).values

    # Precalcular Banda 95% diaria D1 causal (hasta dia anterior)
    cl_d1 = df_d1["close"].astype(float).values
    r_d1 = np.log(cl_d1[1:] / cl_d1[:-1])
    sig_ew_d1 = pd.Series(r_d1).ewm(span=30, adjust=False).std(bias=False).values
    mapa_d1_vol = {}
    for j in range(35, len(df_d1) - 1):
        dia_sig = pd.Timestamp(df_d1["date"].iloc[j + 1]).normalize()
        mapa_d1_vol[dia_sig] = float(sig_ew_d1[j - 1])

    eventos = []
    cooldown = 0
    ts_m15 = df_m15["date"].values

    for i in range(300, len(df_m15) - 45):
        if i < cooldown:
            continue
        dt = pd.Timestamp(ts_m15[i])
        if dt.weekday() > 4:
            continue

        a14, a60 = float(atr14[i]), float(atr60[i])
        if np.isnan(a14) or (a14 / 0.01) < 10.0 or (a14 / max(1e-9, a60)) <= 1.15:
            continue
        if ent[i] > 0.96 or ker[i] < 0.26 or snr[i] < 0.68:
            continue

        c_act, o_act = float(cl.iloc[i]), float(op.iloc[i])
        sig = 0
        if ef[i] > es[i] and c_act > e200[i] and c_act > o_act and rsi14[i] >= 55.0:
            sig = 1
        elif ef[i] < es[i] and c_act < e200[i] and c_act < o_act and rsi14[i] <= 45.0:
            sig = -1
        if sig == 0:
            continue

        # Alineacion causal con H1 y D1
        idx_h = int(np.searchsorted(ts_h1, ts_m15[i])) - 1
        if idx_h < 200:
            continue
        rb = calcular_reloj_aceleracion_regimen(cl_h1[: idx_h + 1], span_ewma=60)
        sig_h = float(sig_ew_h1[idx_h - 1])
        z_8h = abs(np.log(cl_h1[idx_h] / cl_h1[idx_h - 8])) / max(sig_h * np.sqrt(8.0), 1e-12)

        sig_m = float(sig_ew_m15[i - 1])
        radio_m15 = c_act * (np.exp(1.0 * sig_m * np.sqrt(8.0)) - 1.0)
        sl_d = max(0.10, min(3.50 * a14, max(1.75 * a14, radio_m15)))

        espacio_h1 = c_act * (np.exp(1.0 * sig_h * np.sqrt(8.0)) - 1.0)
        esc_tp = min(1.25, max(0.80, (espacio_h1 / max(1e-9, sl_d)) / 2.00))
        g1, g2, g3 = 0.85 * esc_tp, 2.00 * esc_tp, 3.20 * esc_tp

        vol_d1 = mapa_d1_vol.get(dt.normalize(), 0.0065)
        techo_d1 = c_act * np.exp(sig * 1.96 * vol_d1)

        sl_px = c_act - sig * sl_d
        tp1_px = c_act + sig * g1 * sl_d
        tp2_px = c_act + sig * g2 * sl_d
        tp3_raw = c_act + sig * g3 * sl_d
        tp3_px = min(tp3_raw, techo_d1) if sig == 1 else max(tp3_raw, techo_d1)

        # Simulacion Regla H1 (25% en TP1 + BE, 35% TP2, 40% TP3/Trailing)
        pnl_r = -0.05
        peso = 1.00
        sl_act = sl_px
        t1 = t2 = False
        dur = 40

        for k in range(1, 41):
            hk, lk, ck = float(hi.iloc[i + k]), float(lo.iloc[i + k]), float(cl.iloc[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c_act) / sl_d - 0.03)
                dur = k
                break
            if k >= 12 and not t1:
                flot = sig * (ck - c_act) / sl_d
                if flot < 0:
                    pnl_r += peso * (flot - 0.03)
                    dur = k
                    break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.25 * (g1 - 0.03)
                peso = 0.75
                sl_act = c_act + sig * 0.15 * sl_d
            if t1 and not t2 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                t2 = True
                cierre2 = peso * 0.35
                pnl_r += cierre2 * (g2 - 0.03)
                peso -= cierre2
                sl_act = c_act + sig * 1.10 * sl_d
            if t2 and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                pnl_r += peso * (sig * (tp3_px - c_act) / sl_d - 0.03)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl.iloc[i + 40]) - c_act) / sl_d - 0.03)

        eventos.append({
            "weibull": rb["riesgo_weibull_pct"],
            "ruptura_h1": z_8h > 1.96,
            "pnl_r": pnl_r,
        })
        cooldown = i + max(4, dur // 2)

    ev = pd.DataFrame(eventos)
    escenarios = {
        "M0_Motor_Estrella_Sin_Filtro_Weibull": ev,
        "M1_Bloqueo_Weibull_Critico (<75%)":   ev[ev["weibull"] < 75.0],
        "M2_Combo_Weibull<75% + SinRupturaH1":  ev[(ev["weibull"] < 75.0) & (~ev["ruptura_h1"])],
    }

    print("=" * 102)
    print(" [TEST 2 EN RAM] BACKTEST MOTOR ESTRELLA USDJPY (3 CONOS D1+H1+M15 + REGLA H1 | 40,000 VELAS XM)")
    print("=" * 102)
    print(" Escenario                            | Trades | WinRate | ProfitFactor | Expectancy | Suma_R")
    print("-" * 102)
    for nom, sub in escenarios.items():
        if len(sub) == 0:
            continue
        r = sub["pnl_r"].values
        w, l = r[r > 0], r[r <= 0]
        pf = float(w.sum() / abs(l.sum())) if len(l) > 0 and abs(l.sum()) > 0 else 99.0
        print(f" {nom:36s} | {len(r):6d} | {len(w)/len(r)*100:6.1f}% | {pf:12.2f} | {np.mean(r):+9.3f}R | {np.sum(r):+7.1f}R")
    print("=" * 102)

if __name__ == "__main__":
    t0 = time.perf_counter()
    d1 = pd.read_parquet(DATA_DIR / "USDJPY_D1.parquet")
    h1 = pd.read_parquet(DATA_DIR / "USDJPY_H1.parquet")
    m15 = pd.read_parquet(DATA_DIR / "USDJPY_M15.parquet")
    test_poder_predictivo_weibull(h1)
    test_backtest_motor_estrella(d1, h1, m15)
    print(f"[TIEMPO TOTAL PRUEBA EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
