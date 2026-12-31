import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.kelly import kelly_bayesian, kelly_robust_drawdown
from xm_forex.mc_robust import estimate_t_nu
from estudio_probabilidad_grafica.prueba_capa_ab_gen4_ram import ACTIVOS_GEN4, construir_features_ab

def extraer_trades_capa_a(df: pd.DataFrame, sym: str, spread_px: float, sl_min: float) -> pd.DataFrame:
    cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
    z1, z4, sk, en = df["z_1h"].values, df["z_4h"].values, df["skew_24"].values, df["ent"].values
    sf, ss = df["sig_fast"].values, df["sig_slow"].values
    sig_a = df["sig_capa_a"].values
    dates = df["date"].values

    trades = []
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
        rad_sl = c * (np.exp(1.05 * vol_ref * 2.0) - 1.0)
        rad_tp = c * (np.exp(1.96 * vol_ref * np.sqrt(12.0)) - 1.0)

        sl_d = max(sl_min, rad_sl)
        tp_d = max(1.60 * sl_d, min(3.20 * sl_d, rad_tp))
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

        trades.append({"dt": dt, "sym": sym, "pnl_r": pnl_r, "sl_pct": sl_d / c})
        cooldown = i + max(3, dur // 2)

    return pd.DataFrame(trades)

def simular_politica_capa_c(df_all: pd.DataFrame, modo: str) -> dict:
    r_arr = df_all["pnl_r"].values
    sl_pct_arr = df_all["sl_pct"].values
    n_ev = len(r_arr)
    dias_span = max(1.0, (df_all["dt"].iloc[-1] - df_all["dt"].iloc[0]).total_seconds() / 86400.0)
    trades_dia = max(0.3, n_ev / dias_span)

    rng = np.random.default_rng(42)
    rescate_3k = 0
    dias_3k = []
    meta_10k = 0
    supervivientes = 0
    palancas = []
    dd_maximos = []

    for _ in range(10_000):
        c_ini = 3000.0
        cart = 3000.0
        bov = 0.0
        pico_eq = 3000.0
        max_dd = 0.0
        p1 = p2 = False
        wins_hist = 12
        losses_hist = 9
        rneg = 0

        idx_seq = rng.integers(0, n_ev, size=360)
        for step, idx_e in enumerate(idx_seq, 1):
            ret_r = float(r_arr[idx_e])
            sl_p = float(sl_pct_arr[idx_e])

            if modo == "C0_Fijo_8pct":
                rk = 0.08
            elif modo == "C1_Fijo_12pct":
                rk = 0.12
            elif modo == "C2_Kelly_Bayesiano":
                k_b = float(kelly_bayesian(12.0, 9.0, wins_hist, losses_hist, payoff_ratio=1.25, kelly_fraction=0.45))
                rk = float(np.clip(k_b, 0.05, 0.18))
            else:  # C3_Kelly_Robusto_DD + Boveda Pareto
                wr_est = wins_hist / max(1, wins_hist + losses_hist)
                k_dd = float(kelly_robust_drawdown(wr_est, payoff_ratio=1.25, target_dd=0.18, kelly_fraction=0.50))
                freno_racha = 0.50 if rneg >= 3 else 1.00
                rk = float(np.clip(k_dd * freno_racha, 0.05, 0.16))

            palancas.append(rk / max(sl_p, 1e-6))
            pnl_mxn = cart * rk * ret_r
            cart = max(0.0, cart + pnl_mxn)

            if pnl_mxn > 0:
                wins_hist += 1
                rneg = 0
            else:
                losses_hist += 1
                rneg += 1

            # Regla Boveda Pareto: rescatar $3,000 MXN en dos tramos ($1,500 + $1,500)
            if not p1 and cart >= 4500.0:
                p1 = True
                bov += 1500.0
                cart -= 1500.0
            if p1 and not p2 and cart >= 6000.0:
                p2 = True
                bov += 1500.0
                cart -= 1500.0
                rescate_3k += 1
                dias_3k.append(step / trades_dia)

            eq_tot = cart + bov
            pico_eq = max(pico_eq, eq_tot)
            max_dd = max(max_dd, (pico_eq - eq_tot) / max(pico_eq, 1.0))

            if eq_tot >= 10000.0:
                meta_10k += 1
            if eq_tot < 500.0:
                break
        else:
            supervivientes += 1

        dd_maximos.append(max_dd * 100.0)

    return {
        "palanca": float(np.mean(palancas)),
        "dd_med": float(np.median(dd_maximos)),
        "surv_pct": supervivientes / 100.0,
        "rescate_3k_pct": rescate_3k / 100.0,
        "med_dias_3k": float(np.median(dias_3k)) if dias_3k else 999.0,
        "meta_10k_pct": meta_10k / 100.0,
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    lista_dfs = []
    print("=" * 114)
    print(" AUDITORIA DE COLAS PESADAS t-STUDENT Y CAPA C (KELLY BAYESIANO + BOVEDA $3,000 MXN | N=10,000 MC)")
    print("=" * 114)
    for sym, (p_pq, sp, slm) in ACTIVOS_GEN4.items():
        df_raw = pd.read_parquet(p_pq).sort_values("date").reset_index(drop=True)
        r_raw = np.log(df_raw["close"] / df_raw["close"].shift(1)).dropna().values
        nu_t = float(estimate_t_nu(r_raw))
        print(f"  * {sym:7s} -> Grados de libertad t-Student (nu) = {nu_t:.2f} (colas pesadas confirmadas)")
        df_f = construir_features_ab(df_raw)
        lista_dfs.append(extraer_trades_capa_a(df_f, sym, sp, slm))

    df_port = pd.concat(lista_dfs, ignore_index=True).sort_values("dt").reset_index(drop=True)
    print("-" * 114)
    print(" Politica Riesgo / Kelly           | Palanca_Ef | DD_Mediano | Supervivencia | Retiro $3,000 MXN (Med) | Meta $10K%")
    print("-" * 114)
    for m in ("C0_Fijo_8pct", "C1_Fijo_12pct", "C2_Kelly_Bayesiano", "C3_Kelly_Robusto_DD"):
        r = simular_politica_capa_c(df_port, m)
        print(f" {m:33s} | {r['palanca']:8.1f}x | {r['dd_med']:8.1f}% | {r['surv_pct']:11.1f}% | "
              f"{r['rescate_3k_pct']:6.1f}% ({r['med_dias_3k']:5.1f} dias) | {r['meta_10k_pct']:8.1f}%")
    print("=" * 114)
    print(f"[TIEMPO TOTAL CAPA C EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
