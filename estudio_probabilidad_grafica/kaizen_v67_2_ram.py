import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.simulacion_7_activos_v66 import PIP_SIZE, extraer_senales_portafolio

def simular_eventos_parciales_v67_2(canales_top5: dict) -> pd.DataFrame:
    """Evalua 1 entrada unica con toma parcial (50% TP1+BE / 30% TP2 / 20% TP3) y probabilidad First-Passage."""
    rng = np.random.default_rng(42)
    eventos = []

    for cname, (df_tf, sens) in canales_top5.items():
        hi = df_tf["high"].values
        lo = df_tf["low"].values
        cl = df_tf["close"].values
        dates = df_tf["date"].values
        r_all = df_tf["r"].values
        sig_all = df_tf["sig_ewma"].values
        cooldown = 0

        for s in sens:
            i = s["idx"]
            if i < cooldown or (i + 40) >= len(df_tf):
                continue

            sym = s["sym"]
            pip_sz = PIP_SIZE[sym]
            p0, atr, sig = s["p0"], s["atr14"], s["sig"]

            # Dimensionador V2_ModB_Hibrido_Acotado
            sl_d = max(10.0 * pip_sz, min(3.50 * atr, max(1.75 * atr, s["rc"])))
            esc = min(1.25, max(0.80, (s["rl"] / max(1e-9, sl_d)) / 2.20))
            g1, g2, g3 = 0.75 * esc, 2.00 * esc, 3.20 * esc

            # Probabilidad First-Passage causal hasta vela i (2,000 trayectorias rapidas)
            sig_act = float(sig_all[i])
            z_pool = r_all[max(60, i - 2500) : i] / np.maximum(sig_all[max(60, i - 2500) : i], 1e-12)
            z_pool = z_pool[~np.isnan(z_pool)]
            shocks = rng.choice(z_pool, size=(2000, 40), replace=True) * sig_act
            paths = p0 * np.exp(np.cumsum(shocks, axis=1))

            sl_px = p0 - sig * sl_d
            tp1_px = p0 + sig * (g1 * sl_d)
            tp2_px = p0 + sig * (g2 * sl_d)
            tp3_px = p0 + sig * (g3 * sl_d)

            if sig == 1:
                h_sl, h_t1 = paths <= sl_px, paths >= tp1_px
            else:
                h_sl, h_t1 = paths >= sl_px, paths <= tp1_px

            i_sl = np.where(h_sl.any(axis=1), h_sl.argmax(axis=1), 99)
            i_t1 = np.where(h_t1.any(axis=1), h_t1.argmax(axis=1), 99)
            p_tp1 = float(np.mean((i_t1 < 99) & (i_t1 < i_sl)))

            # Simulacion fisica de 1 entrada unica con cierres parciales 50% / 30% / 20%
            pnl_r = -0.05  # friccion inicial
            peso_vivo = 1.00
            sl_actual = sl_px
            t1_ok = t2_ok = False
            velas_be = 40
            dur = 40

            for k in range(1, 41):
                hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])

                # 1. Toca Stop Loss
                if (sig == 1 and lk <= sl_actual) or (sig == -1 and hk >= sl_actual):
                    pnl_r += peso_vivo * (sig * (sl_actual - p0) / sl_d - 0.03)
                    dur = k
                    break

                # 2. Cierre temporal TS_NEG_3H (12 velas) si sigue en perdida y sin BE
                if k >= 12 and not t1_ok:
                    flot = sig * (ck - p0) / sl_d
                    if flot < 0:
                        pnl_r += peso_vivo * (flot - 0.03)
                        dur = k
                        break

                # 3. Toma parcial TP1 (50%) + Mueve SL a Break-Even (+0.10R)
                if not t1_ok and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                    t1_ok = True
                    velas_be = k
                    pnl_r += 0.50 * (g1 - 0.03)
                    peso_vivo = 0.50
                    sl_actual = p0 + sig * (0.10 * sl_d)

                # 4. Toma parcial TP2 (30%) + Mueve SL a +1.0R
                if t1_ok and not t2_ok and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                    t2_ok = True
                    pnl_r += 0.30 * (g2 - 0.03)
                    peso_vivo = 0.20
                    sl_actual = p0 + sig * (1.00 * sl_d)

                # 5. Cierre final TP3 (20% Runner)
                if t2_ok and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                    pnl_r += 0.20 * (g3 - 0.03)
                    dur = k
                    break

                # Trailing suave para el 20% runner
                if t2_ok:
                    cand = ck - sig * (0.65 * atr)
                    if (sig == 1 and cand > sl_actual) or (sig == -1 and cand < sl_actual):
                        sl_actual = cand
            else:
                ck_f = float(cl[i + 40])
                pnl_r += peso_vivo * (sig * (ck_f - p0) / sl_d - 0.03)

            eventos.append({
                "date_in": pd.Timestamp(dates[i]),
                "date_be": pd.Timestamp(dates[min(len(dates) - 1, i + velas_be)]),
                "date_out": pd.Timestamp(dates[min(len(dates) - 1, i + dur)]),
                "sym": sym,
                "es_jpy": "JPY" in sym,
                "p_tp1": p_tp1,
                "pnl_r": pnl_r,
            })
            cooldown = i + max(4, dur // 2)

    return pd.DataFrame(eventos).sort_values("date_in").reset_index(drop=True)

def aplicar_filtro_toc_jpy(df_ev: pd.DataFrame) -> pd.DataFrame:
    """TOC: Bloquea abrir otro par JPY si ya existe una posicion JPY con riesgo vivo (antes de llegar a BE)."""
    aceptados = []
    jpy_riesgo_hasta = pd.Timestamp.min

    for _, row in df_ev.iterrows():
        t_in = row["date_in"]
        if row["es_jpy"]:
            if t_in < jpy_riesgo_hasta:
                continue
            # El riesgo vivo en JPY dura hasta que la posicion alcanza BE o cierra
            jpy_riesgo_hasta = min(row["date_be"], row["date_out"])
        aceptados.append(row)

    return pd.DataFrame(aceptados).reset_index(drop=True)

def evaluar_boveda_y_20x(df_sub: pd.DataFrame, usar_kelly_dinamico: bool) -> dict:
    r_arr = df_sub["pnl_r"].values
    p_arr = df_sub["p_tp1"].values
    wins = r_arr[r_arr > 0]
    losses = r_arr[r_arr <= 0]
    wr = len(wins) / max(1, len(r_arr)) * 100.0
    pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0

    dias_span = max(1.0, (df_sub["date_in"].iloc[-1] - df_sub["date_in"].iloc[0]).total_seconds() / 86400.0)
    trades_dia = max(0.3, len(r_arr) / dias_span)

    rng = np.random.default_rng(42)
    n_ev = len(df_sub)
    rescate_3000_ok = 0
    dias_rescate = []
    coronados_20x = 0
    supervivientes = 0
    dias_20x = []

    for _ in range(10_000):
        c_ini = 3000.0
        cart = 3000.0
        bov = 0.0
        p1 = p2 = p3 = False
        rneg = 0

        idx_seq = rng.integers(0, n_ev, size=500)
        for step, idx_e in enumerate(idx_seq, 1):
            ret_r = float(r_arr[idx_e])
            prob_1 = float(p_arr[idx_e])

            if not p2:
                gan = max(0.0, (cart + bov) - c_ini)
                rk_b = 0.16 + (0.34 - 0.16) * min(1.0, gan / 4000.0)
            else:
                rk_b = 0.44 if cart >= 8000.0 else 0.34

            if usar_kelly_dinamico:
                # Escala riesgo entre 0.65x y 1.30x segun probabilidad real First-Passage del cono
                kelly_mult = 1.30 if prob_1 >= 0.54 else (1.05 if prob_1 >= 0.49 else 0.65)
            else:
                kelly_mult = 1.00

            we_m = 0.30 if rneg >= 4 else (0.55 if rneg >= 2 else 1.00)
            rk_pct = min(0.70, rk_b * kelly_mult * we_m)

            pnl_mxn = cart * rk_pct * ret_r
            cart = max(0.0, cart + pnl_mxn)
            rneg = 0 if pnl_mxn > 0 else (rneg + 1)

            # Paso 1: +$1,500 blindados al llegar a $5,000
            if not p1 and cart >= 5000.0:
                p1 = True
                bov += 1500.0
                cart -= 1500.0
            # Paso 2: +$1,500 blindados al llegar a $7,000 -> TOTAL $3,000 MXN RETIRADOS (Riesgo propio = $0)
            if p1 and not p2 and cart >= 7000.0:
                p2 = True
                bov += 1500.0
                cart -= 1500.0
                rescate_3000_ok += 1
                dias_rescate.append(step / trades_dia)
            # Paso 3: +$6,000 blindados al llegar a $32,000
            if p2 and not p3 and cart >= 32000.0:
                p3 = True
                bov += 6000.0
                cart -= 6000.0
            if cart < 480.0 and bov >= 1000.0:
                bov -= 1000.0
                cart += 1000.0
                rneg = 0

            if (cart + bov) >= 60000.0:
                coronados_20x += 1
                supervivientes += 1
                dias_20x.append(step / trades_dia)
                break
            if (cart + bov) < 450.0:
                break
        else:
            supervivientes += 1

    return {
        "trades": n_ev,
        "wr": wr,
        "pf": pf,
        "exp_r": float(np.mean(r_arr)),
        "suma_r": float(np.sum(r_arr)),
        "rescate_3000_pct": rescate_3000_ok / 100.0,
        "med_dias_3000": float(np.median(dias_rescate)) if dias_rescate else 999.0,
        "surv_pct": supervivientes / 100.0,
        "meta_20x_pct": coronados_20x / 100.0,
        "med_dias_20x": float(np.median(dias_20x)) if dias_20x else 999.0,
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    canales = extraer_senales_portafolio()
    top5 = {k: v for k, v in canales.items() if any(k.startswith(s) for s in ("GOLD_", "CADJPY_", "EURJPY_", "CHFJPY_", "GBPJPY_"))}

    df_k1 = simular_eventos_parciales_v67_2(top5)
    df_k2 = aplicar_filtro_toc_jpy(df_k1)

    variantes = [
        ("K1_1Entrada_Parciales_50_30_20", df_k1, False),
        ("K2_Parciales + TOC_JPY (Sin Kelly)", df_k2, False),
        ("K3_Parciales + TOC_JPY + Kelly_Dinamico", df_k2, True),
    ]

    print("=" * 116)
    print(" KAIZEN v67.2 EN RAM: 1 ENTRADA CON PARCIALES + TOC ANTI-CORRELACION JPY + KELLY DINAMICO (TOP 5 XM)")
    print("=" * 116)
    print(" Variante                                | Trades | WinRate |   PF | Expectancy | Suma_R  | Retiro$3K% (Med) | Surv% | Meta20x%")
    print("-" * 116)
    for nom, df_v, use_kelly in variantes:
        r = evaluar_boveda_y_20x(df_v, use_kelly)
        print(f" {nom:39s} | {r['trades']:6d} | {r['wr']:6.1f}% | {r['pf']:4.2f} | {r['exp_r']:+9.3f}R | "
              f"{r['suma_r']:+7.1f}R | {r['rescate_3000_pct']:5.1f}% ({r['med_dias_3000']:4.1f}d) | {r['surv_pct']:4.1f}% | {r['meta_20x_pct']:6.1f}%")
    print("=" * 116)
    print(f"[TIEMPO TOTAL KAIZEN v67.2 EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
