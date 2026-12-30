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

ALMACEN_CLASE_A = {
    "GOLD":   0.10,
    "CADJPY": 0.01,
    "EURJPY": 0.01,
    "CHFJPY": 0.01,
    "GBPJPY": 0.01,
    "USDJPY": 0.01,
}

def _preparar_tf(df: pd.DataFrame, p_corto: int) -> pd.DataFrame:
    df = df.copy().sort_values("date").reset_index(drop=True)
    cl, hi, lo = df["close"], df["high"], df["low"]
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    df["atr14"] = tr.rolling(14).mean()
    df["atr60"] = tr.rolling(60).mean()
    df["ef"] = cl.ewm(span=20).mean()
    df["es"] = cl.ewm(span=50).mean()
    df["e200"] = cl.ewm(span=200).mean()
    df["snr"] = (df["ef"] - df["es"]).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)
    df["ker"] = (cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)
    df["r"] = np.log(cl / cl.shift(1))
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    df["rc"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_corto)) - 1.0)
    return df

def ejecutar_blind_walk_v68() -> None:
    t0 = time.perf_counter()

    specs = [
        ("M15_BASE", "M15", 96, "GOLD",   6, 16, 15.0, 0.26, 0.68, 8),
        ("M15_BASE", "M15", 96, "EURJPY", 7, 16, 10.0, 0.26, 0.98, 8),
        ("M15_BASE", "M15", 96, "GBPJPY", 7, 16, 14.0, 0.26, 0.98, 8),
        ("M15_BASE", "M15", 96, "CHFJPY", 7, 16, 10.0, 0.26, 1.03, 8),
        ("M15_BASE", "M15", 96, "CADJPY", 7, 16, 10.0, 0.26, 1.03, 8),
        ("M15_BASE", "M15", 96, "USDJPY", 12, 16, 10.0, 0.26, 0.68, 8),
        ("M5_APER",  "M5",  72, "GOLD",   6,  8,  8.0, 0.35, 0.90, 24),
        ("M5_APER",  "M5",  72, "EURJPY", 7,  9,  6.0, 0.35, 1.00, 24),
        ("M5_APER",  "M5",  72, "GBPJPY", 7,  9,  8.0, 0.35, 1.00, 24),
        ("M5_APER",  "M5",  72, "CHFJPY", 7,  9,  6.0, 0.35, 1.00, 24),
        ("M5_APER",  "M5",  72, "CADJPY", 7,  9,  6.0, 0.35, 1.00, 24),
        ("M5_APER",  "M5",  72, "USDJPY", 12, 14,  5.0, 0.35, 0.90, 24),
        ("M30_CONT", "H1",  24, "GOLD",   8, 12, 22.0, 0.35, 0.95, 2),
        ("M30_CONT", "H1",  24, "EURJPY", 8, 12, 12.0, 0.35, 1.00, 2),
        ("M30_CONT", "H1",  24, "GBPJPY", 8, 12, 16.0, 0.35, 1.00, 2),
        ("M30_CONT", "H1",  24, "CHFJPY", 8, 12, 12.0, 0.35, 1.00, 2),
        ("M30_CONT", "H1",  24, "CADJPY", 8, 12, 12.0, 0.35, 1.00, 2),
        ("M30_CONT", "H1",  24, "USDJPY", 13, 17, 15.0, 0.35, 0.95, 2),
        ("H1_TEND",  "H1",  24, "GOLD",   7, 17, 30.0, 0.35, 1.00, 2),
    ]

    cache = {}
    for sym in ALMACEN_CLASE_A:
        for tf_c, pc in (("M5", 24), ("M15", 8), ("H1", 2)):
            df_t = _preparar_tf(pd.read_parquet(DATA_DIR / f"{sym}_{tf_c}.parquet"), pc)
            if tf_c == "M15":
                df_t["ent"] = perm_entropy(df_t["close"], 30)
                delta = df_t["close"].diff()
                df_t["rsi14"] = 100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))
            else:
                m_w = 72 if tf_c == "M5" else 24
                df_t["max24"] = df_t["high"].shift(1).rolling(m_w).max()
                df_t["min24"] = df_t["low"].shift(1).rolling(m_w).min()
            cache[(sym, tf_c)] = df_t

    alertas = []
    for canal, tf_c, m24, sym, h_ini, h_fin, min_pips, ker_m, snr_m, pc in specs:
        df = cache[(sym, tf_c)]
        pip_sz = ALMACEN_CLASE_A[sym]
        cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
        atr14, atr60 = df["atr14"].values, df["atr60"].values
        ker, snr = df["ker"].values, df["snr"].values
        ef, es, e200 = df["ef"].values, df["es"].values, df["e200"].values
        rc = df["rc"].values
        dates = df["date"].values

        if tf_c == "M15":
            ent, rsi = df["ent"].values, df["rsi14"].values
        else:
            max24, min24 = df["max24"].values, df["min24"].values

        cooldown = 0
        for i in range(210, len(df) - 42):
            if i < cooldown:
                continue
            dt = pd.Timestamp(dates[i])
            if not (0 <= dt.weekday() <= 3 and h_ini <= dt.hour < h_fin):
                continue
            a14, a60 = float(atr14[i]), float(atr60[i])
            if np.isnan(a14) or (a14 / pip_sz) < min_pips or (a14 / max(1e-9, a60)) <= 1.18:
                continue
            if ker[i] < ker_m or snr[i] < snr_m:
                continue

            c_act, o_act = float(cl[i]), float(op[i])
            if tf_c == "M15":
                if ent[i] > 0.96 or abs(c_act - o_act) / max(1e-9, a14) > 0.85:
                    continue
                sig = 1 if (ef[i] > es[i] and c_act > e200[i] and c_act > o_act and rsi[i] >= 55.0) else (-1 if (ef[i] < es[i] and c_act < e200[i] and c_act < o_act and rsi[i] <= 45.0) else 0)
            else:
                sig = 1 if (ef[i] > es[i] and c_act > e200[i] and c_act > max24[i]) else (-1 if (ef[i] < es[i] and c_act < e200[i] and c_act < min24[i]) else 0)

            if sig == 0:
                continue

            sl_d = max(10.0 * pip_sz, min(3.50 * a14, max(1.75 * a14, float(rc[i]))))
            sl_px = c_act - sig * sl_d
            tp1_px = c_act + sig * 0.85 * sl_d
            tp2_px = c_act + sig * 2.00 * sl_d
            tp3_px = c_act + sig * 3.20 * sl_d

            pnl_r = -0.05
            peso = 1.00
            sl_act = sl_px
            t1 = t2 = False
            dur = 40
            for k in range(1, 41):
                hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])
                if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                    pnl_r += peso * (sig * (sl_act - c_act) / sl_d - 0.03)
                    dur = k
                    break
                if k >= 12 and not t1 and (sig * (ck - c_act) / sl_d) < 0:
                    pnl_r += peso * (sig * (ck - c_act) / sl_d - 0.03)
                    dur = k
                    break
                if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                    t1 = True
                    pnl_r += 0.25 * (0.85 - 0.03)
                    peso = 0.75
                    sl_act = c_act + sig * 0.15 * sl_d
                if t1 and not t2 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                    t2 = True
                    c2 = peso * 0.35
                    pnl_r += c2 * (2.00 - 0.03)
                    peso -= c2
                    sl_act = c_act + sig * 1.10 * sl_d
                if t2 and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                    pnl_r += peso * (3.20 - 0.03)
                    dur = k
                    break
            else:
                pnl_r += peso * (sig * (float(cl[i + 40]) - c_act) / sl_d - 0.03)

            dt_puebla = dt - pd.Timedelta(hours=6)
            alertas.append({
                "dt_utc": dt,
                "hora_puebla": dt_puebla.hour,
                "sym": sym,
                "canal": canal,
                "pnl_r": pnl_r,
            })
            cooldown = i + max(4, dur // 2)

    df_al = pd.DataFrame(alertas).sort_values("dt_utc").reset_index(drop=True)
    df_al["diff_min"] = df_al.groupby("sym")["dt_utc"].diff().dt.total_seconds().div(60.0).fillna(999.0)
    df_al = df_al[df_al["diff_min"] >= 30.0].reset_index(drop=True)

    esperas_horas = []
    for k in range(1, len(df_al)):
        d_prev = df_al["dt_utc"].iloc[k - 1]
        d_curr = df_al["dt_utc"].iloc[k]
        if d_prev.date() == d_curr.date():
            esperas_horas.append((d_curr - d_prev).total_seconds() / 3600.0)

    dias_totales = max(1, (df_al["dt_utc"].iloc[-1] - df_al["dt_utc"].iloc[0]).days)
    semanas_totales = max(1.0, dias_totales / 7.0)
    meses_totales = max(1.0, dias_totales / 30.4)

    r = df_al["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum()))

    print("=" * 102)
    print(f" BLIND WALK-FORWARD DE FRECUENCIA REAL — COPILOTO MULTI-CONO v68.0 ({df_al['dt_utc'].iloc[0].date()} -> {df_al['dt_utc'].iloc[-1].date()})")
    print("=" * 102)
    print(f"  * Total Alertas Generadas:     {len(df_al):,d} senales limpias en {dias_totales} dias naturales")
    print(f"  * Frecuencia Promedio:         {len(df_al)/semanas_totales:5.2f} senales/semana | {len(df_al)/meses_totales:5.1f} senales/mes | {len(df_al)/(semanas_totales*4):5.2f} senales/dia operativo (Lun-Jue)")
    print(f"  * Tiempo entre Senales (mismo dia): Mediana = {np.median(esperas_horas):.1f} horas | P25 = {np.percentile(esperas_horas, 25):.1f}h | P75 = {np.percentile(esperas_horas, 75):.1f}h")
    print(f"  * Rendimiento Blind Walk:      WinRate = {len(w)/len(r)*100:5.1f}% | ProfitFactor = {pf:4.2f} | Expectancy = {np.mean(r):+6.3f}R | Suma = {np.sum(r):+7.1f}R")

    print("\n  [1] DISTRIBUCION POR ACTIVO CLASE A:")
    for sym, grp in df_al.groupby("sym"):
        rs = grp["pnl_r"].values
        ws, ls = rs[rs > 0], rs[rs <= 0]
        pfs = float(ws.sum() / abs(ls.sum())) if len(ls) > 0 else 99.0
        print(f"      - {sym:7s}: {len(rs):3d} senales ({len(rs)/semanas_totales:4.2f}/sem) | WR={len(ws)/len(rs)*100:5.1f}% | PF={pfs:4.2f} | Suma={np.sum(rs):+6.1f}R")

    print("\n  [2] HORARIO DE MAYOR ACTIVIDAD EN TU RELOJ LOCAL (PUEBLA CST):")
    por_hr = df_al.groupby("hora_puebla").agg(senales=("sym", "count"), wr=("pnl_r", lambda s: round((s > 0).mean() * 100, 1)))
    for hr_p, row in por_hr.iterrows():
        barra = "#" * max(1, int(row["senales"] / 4))
        print(f"      - {hr_p:02d}:00 - {hr_p:02d}:59 Puebla | {int(row['senales']):3d} senales (WR {row['wr']:4.1f}%) | {barra}")

    print("=" * 102)
    print(f"[TIEMPO TOTAL BLIND WALK EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
    return df_al

if __name__ == "__main__":
    ejecutar_blind_walk_v68()
