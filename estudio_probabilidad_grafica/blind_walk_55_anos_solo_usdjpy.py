import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CSV_55 = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from motor_estrella_usdjpy import calcular_reloj_aceleracion_regimen

def ejecutar_55_anos_usdjpy() -> None:
    t0 = time.perf_counter()
    df = pd.read_csv(CSV_55)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)

    cl = df["price"].astype(float).values
    dates = df["date"].values

    # Indicadores causales diarios de tendencia + Cono EWMA diario
    s_cl = pd.Series(cl)
    ef = s_cl.ewm(span=20, adjust=False).mean().values
    es = s_cl.ewm(span=50, adjust=False).mean().values
    e200 = s_cl.ewm(span=200, adjust=False).mean().values

    ret_abs = np.abs(np.diff(cl, prepend=cl[0]))
    atr14 = pd.Series(ret_abs).rolling(14).mean().values
    atr60 = pd.Series(ret_abs).rolling(60).mean().values
    ker = ((s_cl - s_cl.shift(10)).abs() / pd.Series(ret_abs).rolling(10).sum().replace(0, 1e-9)).values
    snr = ((s_cl.ewm(span=20).mean() - s_cl.ewm(span=50).mean()).abs() / s_cl.diff().rolling(20).std().replace(0, 1e-9)).values

    delta = s_cl.diff()
    rsi14 = (100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))).values

    r = np.log(cl[1:] / cl[:-1])
    sig_ew = pd.Series(r).ewm(span=30, adjust=False).std(bias=False).values
    # Radio empirico 68% de 5 dias (1 semana) para SL y 20 dias (1 mes) para TP
    rc_5d = cl[1:] * (np.exp(1.0 * sig_ew * np.sqrt(5.0)) - 1.0)
    rl_20d = cl[1:] * (np.exp(1.0 * sig_ew * np.sqrt(20.0)) - 1.0)

    trades = []
    cooldown = 0

    for i in range(210, len(df) - 35):
        if i < cooldown:
            continue

        a14, a60 = float(atr14[i]), float(atr60[i])
        if np.isnan(a14) or a14 <= 0 or (a14 / max(1e-9, a60)) <= 1.05:
            continue
        if ker[i] < 0.25 or snr[i] < 0.65:
            continue

        c_act = float(cl[i])
        sig = 0
        if ef[i] > es[i] and c_act > e200[i] and rsi14[i] >= 55.0:
            sig = 1
        elif ef[i] < es[i] and c_act < e200[i] and rsi14[i] <= 45.0:
            sig = -1
        if sig == 0:
            continue

        # Reloj Weibull causal hasta dia i
        rb = calcular_reloj_aceleracion_regimen(cl[: i + 1], span_ewma=30)

        # Dimensionamiento Cono V2 + Acelerador Weibull
        rad_5d = float(rc_5d[i - 1])
        sl_d = max(0.25, min(3.50 * a14, max(1.75 * a14, rad_5d)))
        esp_20d = float(rl_20d[i - 1])
        esc_tp = min(1.35, max(0.85, (esp_20d / max(1e-9, sl_d)) / 2.00))
        g1, g2, g3 = 0.85 * esc_tp, 2.00 * esc_tp, (3.60 if rb["riesgo_weibull_pct"] >= 70.0 else 3.00) * esc_tp

        sl_px = c_act - sig * sl_d
        tp1_px = c_act + sig * g1 * sl_d
        tp2_px = c_act + sig * g2 * sl_d
        tp3_px = c_act + sig * g3 * sl_d

        # Simulacion Regla H1 (25% cierre parcial TP1 + BE, 35% TP2, 40% TP3, horizonte max 30 dias)
        pnl_r = -0.04
        peso = 1.00
        sl_act = sl_px
        t1 = t2 = False
        dur = 30

        for k in range(1, 31):
            pk = float(cl[i + k])
            if (sig == 1 and pk <= sl_act) or (sig == -1 and pk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c_act) / sl_d - 0.02)
                dur = k
                break
            if k >= 10 and not t1 and (sig * (pk - c_act) / sl_d) < 0:
                pnl_r += peso * (sig * (pk - c_act) / sl_d - 0.02)
                dur = k
                break
            if not t1 and ((sig == 1 and pk >= tp1_px) or (sig == -1 and pk <= tp1_px)):
                t1 = True
                pnl_r += 0.25 * (g1 - 0.02)
                peso = 0.75
                sl_act = c_act + sig * 0.15 * sl_d
            if t1 and not t2 and ((sig == 1 and pk >= tp2_px) or (sig == -1 and pk <= tp2_px)):
                t2 = True
                c2 = peso * 0.35
                pnl_r += c2 * (g2 - 0.02)
                peso -= c2
                sl_act = c_act + sig * 1.10 * sl_d
            if t2 and ((sig == 1 and pk >= tp3_px) or (sig == -1 and pk <= tp3_px)):
                pnl_r += peso * (g3 - 0.02)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl[i + 30]) - c_act) / sl_d - 0.02)

        dt_in = pd.Timestamp(dates[i])
        trades.append({
            "date": dt_in,
            "decada": (dt_in.year // 10) * 10,
            "dir": "BUY" if sig == 1 else "SELL",
            "dur_dias": dur,
            "pnl_r": pnl_r,
        })
        cooldown = i + max(3, dur // 2)

    df_t = pd.DataFrame(trades)
    dias_entre = df_t["date"].diff().dt.days.dropna().values
    anios = (df_t["date"].iloc[-1] - df_t["date"].iloc[0]).days / 365.25
    r_arr = df_t["pnl_r"].values
    w, l = r_arr[r_arr > 0], r_arr[r_arr <= 0]
    pf = float(w.sum() / abs(l.sum()))

    print("=" * 100)
    print(f" BLIND WALK-FORWARD 55 ANOS SOLO USD/JPY ({df_t['date'].iloc[0].date()} -> {df_t['date'].iloc[-1].date()})")
    print("=" * 100)
    print(f"  * TOTAL TRADES EN 55 ANOS:      {len(df_t):,d} operaciones ({len(df_t)/anios:4.1f} trades/ano | {len(df_t)/(anios*12):4.2f} trades/mes)")
    print(f"  * Tiempo entre Trades:          Mediana = {np.median(dias_entre):.0f} dias naturales (P25 = {np.percentile(dias_entre, 25):.0f}d | P75 = {np.percentile(dias_entre, 75):.0f}d)")
    print(f"  * Duracion Media por Trade:     {df_t['dur_dias'].mean():.1f} dias habiles")
    print(f"  * Rendimiento Global 55 Anos:   WinRate = {len(w)/len(r_arr)*100:5.1f}% | ProfitFactor = {pf:4.2f} | Expectancy = {np.mean(r_arr):+6.3f}R | Suma = {np.sum(r_arr):+7.1f}R")

    print("\n  DESGLOSE DECADA POR DECADA (1970s -> 2020s):")
    print("  Decada | Trades | Trades/Ano | WinRate | ProfitFactor | Expectancy | Suma_R")
    print("  " + "-" * 76)
    for dec, grp in df_t.groupby("decada"):
        rs = grp["pnl_r"].values
        ws, ls = rs[rs > 0], rs[rs <= 0]
        pfs = float(ws.sum() / abs(ls.sum())) if len(ls) > 0 and abs(ls.sum()) > 0 else 99.0
        n_an = 5.0 if dec == 2020 else (9.0 if dec == 1970 else 10.0)
        print(f"  {dec}s  | {len(rs):6d} | {len(rs)/n_an:10.1f} | {len(ws)/len(rs)*100:6.1f}% | {pfs:12.2f} | {np.mean(rs):+9.3f}R | {np.sum(rs):+7.1f}R")
    print("=" * 100)
    print(f"[TIEMPO DE EJECUCION EN RAM]: {(time.perf_counter() - t0)*1000:.1f} ms")

if __name__ == "__main__":
    ejecutar_55_anos_usdjpy()
