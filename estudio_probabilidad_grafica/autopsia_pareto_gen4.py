import sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.prueba_capa_ab_gen4_ram import ACTIVOS_GEN4, construir_features_ab

def ejecutar_autopsia_pareto() -> None:
    registros = []
    for sym, (p_pq, spread_px, sl_min) in ACTIVOS_GEN4.items():
        df = construir_features_ab(pd.read_parquet(p_pq))
        cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
        z1, z4, sk, en = df["z_1h"].values, df["z_4h"].values, df["skew_24"].values, df["ent"].values
        sf, ss, sig_a = df["sig_fast"].values, df["sig_slow"].values, df["sig_capa_a"].values
        dates = df["date"].values

        cooldown = 0
        for i in range(2050, len(df) - 16):
            if i < cooldown:
                continue
            dt = pd.Timestamp(dates[i])
            if sym != "BTCUSD" and dt.weekday() > 4:
                continue
            if sf[i] <= 1.15 * ss[i] or en[i] > 0.88:
                continue

            c, o = float(cl[i]), float(op[i])
            sig = 0
            if 1.10 <= z1[i] <= 2.10 and z4[i] > 0.50 and sk[i] > 0.15 and c > o:
                sig = 1
            elif -2.10 <= z1[i] <= -1.10 and z4[i] < -0.50 and sk[i] < -0.15 and c < o:
                sig = -1
            if sig == 0:
                continue

            vol_ref = float(sig_a[i])
            sl_d = max(sl_min, c * (np.exp(1.05 * vol_ref * 2.0) - 1.0))
            tp_d = max(1.60 * sl_d, min(3.20 * sl_d, c * (np.exp(1.96 * vol_ref * np.sqrt(12.0)) - 1.0)))
            sl_px, tp1_px, tp2_px = c - sig * sl_d, c + sig * (0.90 * sl_d), c + sig * tp_d

            pnl_r = -(spread_px / sl_d)
            peso, sl_act, t1, dur = 1.00, sl_px, False, 12
            for k in range(1, 13):
                hk, lk = float(hi[i + k]), float(lo[i + k])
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
                pnl_r += peso * (sig * (float(cl[i + 12]) - c) / sl_d)

            dt_pue = dt - pd.Timedelta(hours=6)
            registros.append({
                "sym": sym,
                "dia": dt_pue.day_name()[:3],
                "hr_pue": dt_pue.hour,
                "exp_ratio": sf[i] / max(ss[i], 1e-12),
                "ent": en[i],
                "abs_z1": abs(z1[i]),
                "abs_sk": abs(sk[i]),
                "pnl_r": pnl_r,
                "gano": int(pnl_r > 0),
            })
            cooldown = i + max(3, dur // 2)

    df_a = pd.DataFrame(registros)
    print("=" * 102)
    print(" AUTOPSIA PARETO 80/20 — DIAGNOSTICO DE ACIERTOS VS FALLOS EN GEN-4 (196 TRADES REALES XM)")
    print("=" * 102)

    for sym, grp in df_a.groupby("sym"):
        print(f"\n >>> ACTIVO: {sym} (Total={len(grp)} | WinRate={grp['gano'].mean()*100:.1f}% | Suma={grp['pnl_r'].sum():+.1f}R)")
        # 1. Por Dia de la Semana
        d_tab = grp.groupby("dia").agg(n=("pnl_r", "count"), wr=("gano", lambda s: round(s.mean()*100, 1)), suma=("pnl_r", lambda s: round(s.sum(), 1)))
        print("   [Por Dia Puebla]: " + " | ".join([f"{idx}:{r['n']}t({r['wr']}%/{r['suma']:+.1f}R)" for idx, r in d_tab.iterrows()]))

        # 2. Por Franja Horaria Puebla (bloques de 4h)
        grp = grp.copy()
        grp["franja"] = pd.cut(grp["hr_pue"], bins=[-1, 5, 11, 17, 23], labels=["00-05h(Madrug)", "06-11h(Manana)", "12-17h(Tarde)", "18-23h(Noche)"])
        f_tab = grp.groupby("franja", observed=False).agg(n=("pnl_r", "count"), wr=("gano", lambda s: round(s.mean()*100, 1)), suma=("pnl_r", lambda s: round(s.sum(), 1)))
        print("   [Por Franja CST]: " + " | ".join([f"{idx}:{r['n']}t({r['wr']}%/{r['suma']:+.1f}R)" for idx, r in f_tab.iterrows() if r["n"] > 0]))

        # 3. Por Intensidad de Expansion del Cono (mediana)
        med_exp = grp["exp_ratio"].median()
        baja_e = grp[grp["exp_ratio"] <= med_exp]
        alta_e = grp[grp["exp_ratio"] > med_exp]
        print(f"   [Expansion Cono]: <= {med_exp:.2f}x -> {len(baja_e)}t (WR={baja_e['gano'].mean()*100:.1f}%, {baja_e['pnl_r'].sum():+.1f}R) || > {med_exp:.2f}x -> {len(alta_e)}t (WR={alta_e['gano'].mean()*100:.1f}%, {alta_e['pnl_r'].sum():+.1f}R)")

        # 4. Por Orden Direccional (Entropia <= 0.80 vs > 0.80)
        e_baja = grp[grp["ent"] <= 0.80]
        e_alta = grp[grp["ent"] > 0.80]
        print(f"   [Orden Entropia]: <= 0.80 -> {len(e_baja)}t (WR={e_baja['gano'].mean()*100:.1f}%, {e_baja['pnl_r'].sum():+.1f}R) || > 0.80 -> {len(e_alta)}t (WR={e_alta['gano'].mean()*100:.1f}%, {e_alta['pnl_r'].sum():+.1f}R)")

    print("=" * 102)

if __name__ == "__main__":
    ejecutar_autopsia_pareto()
