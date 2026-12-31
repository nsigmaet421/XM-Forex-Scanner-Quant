import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.simulacion_7_activos_v66 import PIP_SIZE, extraer_senales_portafolio
from estudio_probabilidad_grafica.kaizen_v67_2_ram import evaluar_boveda_y_20x

def simular_hibrido_asimetrico(canales_top5: dict, pct_cierre_tp1: float, gatillo_tp1_r: float, con_piramide_segura: bool) -> pd.DataFrame:
    eventos = []
    for cname, (df_tf, sens) in canales_top5.items():
        hi = df_tf["high"].values
        lo = df_tf["low"].values
        cl = df_tf["close"].values
        dates = df_tf["date"].values
        cooldown = 0

        for s in sens:
            i = s["idx"]
            if i < cooldown or (i + 40) >= len(df_tf):
                continue

            sym = s["sym"]
            pip_sz = PIP_SIZE[sym]
            p0, atr, sig = s["p0"], s["atr14"], s["sig"]

            sl_d = max(10.0 * pip_sz, min(3.50 * atr, max(1.75 * atr, s["rc"])))
            esc = min(1.25, max(0.80, (s["rl"] / max(1e-9, sl_d)) / 2.20))
            g1, g2, g3 = gatillo_tp1_r * esc, 2.00 * esc, 3.20 * esc

            sl_px = p0 - sig * sl_d
            tp1_px = p0 + sig * (g1 * sl_d)
            tp2_px = p0 + sig * (g2 * sl_d)
            tp3_px = p0 + sig * (g3 * sl_d)

            tramos = [[p0, sl_px, 1.00]]
            pnl_r = -0.05
            t1_ok = t2_ok = False
            dur = 40

            for k in range(1, 41):
                hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])

                vivos = []
                for p_in, sl_t, peso in tramos:
                    if (sig == 1 and lk <= sl_t) or (sig == -1 and hk >= sl_t):
                        pnl_r += peso * (sig * (sl_t - p_in) / sl_d - 0.03)
                    else:
                        vivos.append([p_in, sl_t, peso])
                tramos = vivos
                if not tramos:
                    dur = k
                    break

                if k >= 12 and not t1_ok:
                    flot = sum(peso * (sig * (ck - p_in) / sl_d) for p_in, _, peso in tramos)
                    if flot < 0:
                        pnl_r += flot - 0.03 * sum(x[2] for x in tramos)
                        dur = k
                        break

                if not t1_ok and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                    t1_ok = True
                    pnl_r += pct_cierre_tp1 * (g1 - 0.03)
                    tramos[0][2] = 1.00 - pct_cierre_tp1
                    be1 = p0 + sig * (0.15 * sl_d)
                    tramos[0][1] = be1
                    if con_piramide_segura:
                        tramos.append([ck, be1, 1.00])

                if t1_ok and not t2_ok and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                    t2_ok = True
                    sl_2 = p0 + sig * (1.10 * sl_d)
                    for tr in tramos:
                        cierre_p = tr[2] * 0.35
                        pnl_r += cierre_p * (sig * (tp2_px - tr[0]) / sl_d - 0.03)
                        tr[2] -= cierre_p
                        tr[1] = max(tr[1], sl_2) if sig == 1 else min(tr[1], sl_2)

                if t2_ok and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                    for tr in tramos:
                        pnl_r += tr[2] * (sig * (tp3_px - tr[0]) / sl_d - 0.03)
                    dur = k
                    break

                if t2_ok:
                    cand = ck - sig * (0.55 * atr)
                    for tr in tramos:
                        tr[1] = max(tr[1], cand) if sig == 1 else min(tr[1], cand)
            else:
                ck_f = float(cl[i + 40])
                for tr in tramos:
                    pnl_r += tr[2] * (sig * (ck_f - tr[0]) / sl_d - 0.03)

            eventos.append({
                "date_in": pd.Timestamp(dates[i]),
                "sym": sym,
                "p_tp1": 0.52,
                "pnl_r": pnl_r,
            })
            cooldown = i + max(4, dur // 2)

    return pd.DataFrame(eventos).sort_values("date_in").reset_index(drop=True)

if __name__ == "__main__":
    t0 = time.perf_counter()
    canales = extraer_senales_portafolio()
    top5 = {k: v for k, v in canales.items() if any(k.startswith(s) for s in ("GOLD_", "CADJPY_", "EURJPY_", "CHFJPY_", "GBPJPY_"))}

    configs = [
        ("H1_Parcial25%_TP1(0.85R) + BE (Sin Pyr)", 0.25, 0.85, False),
        ("H2_Parcial30%_TP1(0.85R) + BE + 1PyrSegura", 0.30, 0.85, True),
        ("H3_Parcial20%_TP1(0.95R) + BE + 1PyrSegura", 0.20, 0.95, True),
    ]

    print("=" * 114)
    print(" KAIZEN v67.4 EN RAM: HIBRIDO ASIMETRICO (ALTA TASA DE ACIERTO + COLAS LARGAS + BOVEDA $3,000)")
    print("=" * 114)
    print(" Configuracion                            | Trades | WinRate |   PF | Expectancy | Suma_R  | Retiro$3K% (Med) | Surv% | Meta20x%")
    print("-" * 114)
    for nom, pct1, g1, pyr in configs:
        df_h = simular_hibrido_asimetrico(top5, pct1, g1, pyr)
        r = evaluar_boveda_y_20x(df_h, False)
        print(f" {nom:40s} | {r['trades']:6d} | {r['wr']:6.1f}% | {r['pf']:4.2f} | {r['exp_r']:+9.3f}R | "
              f"{r['suma_r']:+7.1f}R | {r['rescate_3000_pct']:5.1f}% ({r['med_dias_3000']:4.1f}d) | {r['surv_pct']:4.1f}% | {r['meta_20x_pct']:6.1f}%")
    print("=" * 114)
    print(f"[TIEMPO TOTAL KAIZEN v67.4 EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
