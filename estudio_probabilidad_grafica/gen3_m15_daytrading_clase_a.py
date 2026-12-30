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

ACTIVOS_DT = {
    "GOLD":   {"pip": 0.10, "spread_pips": 2.5, "sl_min": 2.2},
    "CADJPY": {"pip": 0.01, "spread_pips": 1.6, "sl_min": 0.14},
    "EURJPY": {"pip": 0.01, "spread_pips": 1.5, "sl_min": 0.14},
    "GBPJPY": {"pip": 0.01, "spread_pips": 1.8, "sl_min": 0.18},
    "USDJPY": {"pip": 0.01, "spread_pips": 1.1, "sl_min": 0.13},
}

def preparar_m15_daytrading(sym: str) -> pd.DataFrame:
    df = pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet").sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]
    vol = df["tick_volume"].astype(float).replace(0, 1.0) if "tick_volume" in df.columns else pd.Series(1.0, index=df.index)

    # VWAP Intradia Diario + Bandas Institucionales (+-1.85 sigma)
    df["dia"] = df["date"].dt.normalize()
    tp = (hi + lo + cl) / 3.0
    cum_pv = (tp * vol).groupby(df["dia"]).cumsum()
    cum_v = vol.groupby(df["dia"]).cumsum()
    vwap = cum_pv / cum_v
    df["vwap"] = vwap
    var_vwap = np.maximum((((tp ** 2) * vol).groupby(df["dia"]).cumsum() / cum_v) - (vwap ** 2), 1e-10)
    df["vwap_z"] = (cl - vwap) / np.sqrt(var_vwap)

    # Order Flow Imbalance (OFI) + Absorcion de Mecha
    rango = (hi - lo).replace(0, 1e-9)
    cuerpo = (cl - op).abs()
    mecha_inf = np.minimum(op, cl) - lo
    mecha_sup = hi - np.maximum(op, cl)
    vol_rel = vol / vol.rolling(20).median().replace(0, 1.0)
    df["ofi3"] = (((cl - op) / rango) * vol_rel).rolling(3).sum().fillna(0.0)
    df["mecha_up"] = (mecha_inf > 1.4 * cuerpo) & (mecha_inf > 0.42 * rango) & (vol_rel >= 1.15)
    df["mecha_dn"] = (mecha_sup > 1.4 * cuerpo) & (mecha_sup > 0.42 * rango) & (vol_rel >= 1.15)

    # Compresion de Cono EWMA + Entropia
    r = np.log(cl / cl.shift(1))
    sig_f = r.ewm(span=12, adjust=False).std(bias=False)
    sig_s = r.ewm(span=80, adjust=False).std(bias=False)
    df["ratio_cono"] = (sig_f / sig_s.replace(0, 1e-9)).fillna(1.0)
    df["sig_f"] = sig_f.fillna(0.0005)
    df["ent"] = perm_entropy(cl, 24).fillna(1.0)
    df["hi_90m"] = hi.shift(1).rolling(6).max()
    df["lo_90m"] = lo.shift(1).rolling(6).min()
    return df

def simular_daytrading_clase_a() -> None:
    t0 = time.perf_counter()
    todos = []

    for sym, cfg in ACTIVOS_DT.items():
        df = preparar_m15_daytrading(sym)
        cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
        vwap_z, ofi3 = df["vwap_z"].values, df["ofi3"].values
        m_up, m_dn = df["mecha_up"].values, df["mecha_dn"].values
        r_cono, sig_f, ent = df["ratio_cono"].values, df["sig_f"].values, df["ent"].values
        hi90, lo90 = df["hi_90m"].values, df["lo_90m"].values
        dates = df["date"].values

        cooldown = 0
        for i in range(100, len(df) - 24):
            if i < cooldown:
                continue
            dt = pd.Timestamp(dates[i])
            # Operar Lun-Jue en sesiones liquidas (07:00-17:00 UTC = 01:00-11:00 AM Puebla)
            if dt.weekday() > 3 or not (7 <= dt.hour < 17):
                continue

            c, o = float(cl[i]), float(op[i])
            motor_usado = None
            sig = 0

            # Motor A: Regresion Institucional VWAP (+-1.85 sigma + giro de vela)
            if vwap_z[i] <= -1.85 and c > o and (m_up[i] or ofi3[i] > -0.8):
                sig, motor_usado = 1, "VWAP_REV"
            elif vwap_z[i] >= 1.85 and c < o and (m_dn[i] or ofi3[i] < 0.8):
                sig, motor_usado = -1, "VWAP_REV"

            # Motor B: Compresion de Cono EWMA + Ruptura OFI
            elif r_cono[i] <= 0.78 and ent[i] <= 0.90:
                if c > hi90[i] and ofi3[i] > 1.25:
                    sig, motor_usado = 1, "CONO_SQUEEZE"
                elif c < lo90[i] and ofi3[i] < -1.25:
                    sig, motor_usado = -1, "CONO_SQUEEZE"

            if sig == 0:
                continue

            # SL hibrido de 1.5 horas (6 velas M15) + TP1 (1.0R 50%+BE) + TP2 (2.2R 50%)
            rad_90m = c * (np.exp(1.15 * float(sig_f[i]) * np.sqrt(6.0)) - 1.0)
            sl_d = max(cfg["sl_min"], min(2.2 * cfg["sl_min"], rad_90m))
            sl_px = c - sig * sl_d
            tp1_px = c + sig * (1.00 * sl_d)
            tp2_px = c + sig * (2.20 * sl_d)

            fric_r = (cfg["spread_pips"] * cfg["pip"]) / sl_d
            pnl_r = -fric_r
            peso = 1.00
            sl_act = sl_px
            t1 = False
            dur = 20  # max 20 velas M15 = 5 horas (cierre intradia obligatorio)

            for k in range(1, 21):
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
                    pnl_r += 0.50 * 2.20
                    dur = k
                    break
            else:
                pnl_r += peso * (sig * (float(cl[i + 20]) - c) / sl_d)

            palanca_ef = 0.05 / max(sl_d / c, 1e-6)
            todos.append({
                "dt": dt, "sym": sym, "motor": motor_usado,
                "sl_pips": sl_d / cfg["pip"], "palanca": palanca_ef,
                "dur_h": dur * 0.25, "pnl_r": pnl_r,
            })
            cooldown = i + max(3, dur // 2)

    df_res = pd.DataFrame(todos).sort_values("dt").reset_index(drop=True)
    dias_op = max(1, df_res["dt"].dt.date.nunique())
    r = df_res["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum()))

    print("=" * 112)
    print(" GEN-3 DAY TRADING INTRADIA (<= 5 HORAS) — REGRESION VWAP + COMPRESION CONO EWMA (CLASE A XM)")
    print("=" * 112)
    print(f"  * Total Trades Intradia:  {len(r):,d} ({len(r)/dias_op:.2f} trades/dia operativo | {len(r)/(dias_op/4.0):.1f} trades/semana)")
    print(f"  * Duracion Media Trade:   {df_res['dur_h'].mean():.2f} horas (100% cerrados en el mismo dia)")
    print(f"  * Palanca Efectiva Media: {df_res['palanca'].mean():.1f}x (para arriesgar 5% por tiro)")
    print(f"  * Rendimiento Global:     WinRate = {len(w)/len(r)*100:.1f}% | ProfitFactor = {pf:.2f} | Expectancy = {np.mean(r):+.3f}R | Suma = {np.sum(r):+.1f}R")

    print("\n  Desglose por Motor Disruptivo:")
    for mot, grp in df_res.groupby("motor"):
        rm = grp["pnl_r"].values
        wm, lm = rm[rm > 0], rm[rm <= 0]
        pfm = float(wm.sum() / abs(lm.sum())) if len(lm) > 0 else 99.0
        print(f"    - {mot:15s}: {len(rm):4d} trades | WR={len(wm)/len(rm)*100:5.1f}% | PF={pfm:4.2f} | Exp={np.mean(rm):+6.3f}R | Suma={np.sum(rm):+7.1f}R")

    print("\n  Desglose por Activo:")
    for sym, grp in df_res.groupby("sym"):
        rs = grp["pnl_r"].values
        ws, ls = rs[rs > 0], rs[rs <= 0]
        pfs = float(ws.sum() / abs(ls.sum())) if len(ls) > 0 else 99.0
        print(f"    - {sym:7s}: {len(rs):4d} trades | SL_Medio={grp['sl_pips'].mean():5.1f}p | WR={len(ws)/len(rs)*100:5.1f}% | PF={pfs:4.2f} | Suma={np.sum(rs):+7.1f}R")
    print("=" * 112)
    print(f"[TIEMPO TOTAL GEN-3 M15 EN RAM]: {(time.perf_counter() - t0):.2f} segundos")

if __name__ == "__main__":
    simular_daytrading_clase_a()
