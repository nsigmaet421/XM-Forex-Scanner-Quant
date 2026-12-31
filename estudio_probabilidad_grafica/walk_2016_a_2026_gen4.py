import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CSV_55 = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy
from xm_forex.gjr_garch import fit_gjr_garch_simple
from xm_forex.har_rv import fit_har_rv
from xm_forex.kelly import kelly_bayesian

def simular_walk_2016_2026() -> None:
    t0 = time.perf_counter()
    df = pd.read_csv(CSV_55)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)

    # Calibrar econometria (GJR-GARCH + HAR-RV) exclusivamente con datos PRE-2016 (sin mirar el futuro)
    df_pre = df[df["date"] < "2016-01-01"].copy()
    r_pre = np.log(df_pre["price"] / df_pre["price"].shift(1)).dropna().values
    rv_pre = np.abs(r_pre)

    p_gjr = fit_gjr_garch_simple(r_pre[-2500:])
    p_har = fit_har_rv(rv_pre[-2500:-1], rv_pre[-2499:])
    w_h = np.asarray(p_har.get("weights", p_har.get("coef", [0.0002, 0.3, 0.3, 0.3])), dtype=float)
    b0_h = float(p_har.get("intercept", p_har.get("b0", w_h[0] if len(w_h) == 4 else 0.0)))
    bv = w_h[1:] if len(w_h) == 4 else w_h[:3]

    # Calcular features causales en toda la serie
    cl = df["price"].astype(float).values
    dates = df["date"].values
    s_cl = pd.Series(cl)
    r = np.log(s_cl / s_cl.shift(1)).fillna(0.0).values
    rv = np.abs(r)

    sig_fast = pd.Series(r).ewm(span=15, adjust=False).std(bias=False).fillna(0.005).values
    sig_slow = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).fillna(0.005).values

    om, al, gm, bt = p_gjr["omega"], p_gjr["alpha"], p_gjr["gamma"], p_gjr["beta"]
    h2 = np.full(len(r), float(np.var(r_pre[-2500:])), dtype=float)
    for t in range(1, len(r)):
        ind = 1.0 if r[t - 1] < 0 else 0.0
        h2[t] = max(1e-12, om + (al + gm * ind) * (r[t - 1] ** 2) + bt * h2[t - 1])
    sig_gjr = np.sqrt(h2)

    rv5 = pd.Series(rv).rolling(5).mean().bfill().values
    rv22 = pd.Series(rv).rolling(22).mean().bfill().values
    sig_har = np.maximum(1e-6, b0_h + bv[0] * rv + bv[1] * rv5 + bv[2] * rv22)
    vol_hibrida = 0.45 * sig_fast + 0.35 * sig_gjr + 0.20 * sig_har

    z_3d = (np.log(s_cl / s_cl.shift(3)) / (pd.Series(sig_fast) * np.sqrt(3.0)).replace(0, np.nan)).fillna(0.0).values
    z_10d = (np.log(s_cl / s_cl.shift(10)) / (pd.Series(sig_slow) * np.sqrt(10.0)).replace(0, np.nan)).fillna(0.0).values
    skew_20 = pd.Series(r).rolling(20).skew().fillna(0.0).values
    ent = perm_entropy(s_cl, 20).fillna(1.0).values

    # Iniciar cuenta en Enero 2016 con $3,000.00 MXN
    idx_2016 = int(np.searchsorted(dates, np.datetime64("2016-01-01")))
    cartucho = 3000.0
    boveda_retirada = 0.0
    pico_patrimonio = 3000.0
    max_dd = 0.0

    wins = 0
    losses = 0
    racha_neg = 0
    max_racha_neg = 0
    cooldown = 0
    registro_trades = []
    resumen_anual = {}

    for i in range(idx_2016, len(df) - 15):
        dt = pd.Timestamp(dates[i])
        anio = dt.year
        if anio not in resumen_anual:
            resumen_anual[anio] = {"trades": 0, "wins": 0, "losses": 0, "cartucho": cartucho, "boveda": boveda_retirada}

        if i < cooldown:
            resumen_anual[anio]["cartucho"] = cartucho
            resumen_anual[anio]["boveda"] = boveda_retirada
            continue

        # Regla Gen-4: Expansion del Cono + Orden direccional (Entropia <= 0.90) + Ruptura borde 68% + Asimetria
        if sig_fast[i] <= 1.10 * sig_slow[i] or ent[i] > 0.90:
            resumen_anual[anio]["cartucho"] = cartucho
            resumen_anual[anio]["boveda"] = boveda_retirada
            continue

        c = float(cl[i])
        sig = 0
        if 1.05 <= z_3d[i] <= 2.20 and z_10d[i] > 0.40 and skew_20[i] > 0.10:
            sig = 1
        elif -2.20 <= z_3d[i] <= -1.05 and z_10d[i] < -0.40 and skew_20[i] < -0.10:
            sig = -1

        if sig == 0:
            resumen_anual[anio]["cartucho"] = cartucho
            resumen_anual[anio]["boveda"] = boveda_retirada
            continue

        # SL y TP fijados por Cono Econometrico (GJR-GARCH + HAR-RV + EWMA)
        vol_h = float(vol_hibrida[i])
        sl_d = max(0.35, c * (np.exp(1.05 * vol_h * np.sqrt(3.0)) - 1.0))
        tp_d = max(1.60 * sl_d, min(3.20 * sl_d, c * (np.exp(1.96 * vol_h * np.sqrt(10.0)) - 1.0)))

        sl_px = c - sig * sl_d
        tp1_px = c + sig * (0.90 * sl_d)
        tp2_px = c + sig * tp_d

        # Friccion real XM (spread 1.2 pips = 0.012 JPY)
        pnl_r = -(0.012 / sl_d)
        peso = 1.00
        sl_act = sl_px
        t1 = False
        dur = 10

        for k in range(1, 11):
            pk = float(cl[i + k])
            if (sig == 1 and pk <= sl_act) or (sig == -1 and pk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and pk >= tp1_px) or (sig == -1 and pk <= tp1_px)):
                t1 = True
                pnl_r += 0.40 * 0.90  # Cobra 40% y mueve SL a Break-Even
                peso = 0.60
                sl_act = c + sig * (0.10 * sl_d)
            if t1 and ((sig == 1 and pk >= tp2_px) or (sig == -1 and pk <= tp2_px)):
                pnl_r += peso * (tp_d / sl_d)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl[i + 10]) - c) / sl_d)

        # Dimensionamiento Kelly Bayesiano + Boveda Pareto ($3,000 MXN)
        k_b = float(kelly_bayesian(12.0, 9.0, wins + 12, losses + 9, payoff_ratio=1.30, kelly_fraction=0.45))
        rk_pct = float(np.clip(k_b if boveda_retirada < 3000.0 else k_b * 1.25, 0.05, 0.10))

        pnl_mxn = cartucho * rk_pct * pnl_r
        cartucho = max(0.0, cartucho + pnl_mxn)

        resumen_anual[anio]["trades"] += 1
        if pnl_mxn > 0:
            wins += 1
            resumen_anual[anio]["wins"] += 1
            racha_neg = 0
        else:
            losses += 1
            resumen_anual[anio]["losses"] += 1
            racha_neg += 1
            max_racha_neg = max(max_racha_neg, racha_neg)

        # Regla Boveda Pareto: cada vez que el cartucho supera $6,000 MXN, retira $3,000 MXN limpios al banco
        while cartucho >= 6000.0:
            boveda_retirada += 3000.0
            cartucho -= 3000.0

        patrimonio = cartucho + boveda_retirada
        pico_patrimonio = max(pico_patrimonio, patrimonio)
        max_dd = max(max_dd, (pico_patrimonio - patrimonio) / max(pico_patrimonio, 1.0))

        resumen_anual[anio]["cartucho"] = cartucho
        resumen_anual[anio]["boveda"] = boveda_retirada
        registro_trades.append({"dt": dt, "pnl_r": pnl_r, "pnl_mxn": pnl_mxn})
        cooldown = i + max(2, dur // 2)

    tot_trades = wins + losses
    r_arr = np.array([x["pnl_r"] for x in registro_trades])
    w_r, l_r = r_arr[r_arr > 0], r_arr[r_arr <= 0]
    pf = float(w_r.sum() / abs(l_r.sum())) if len(l_r) > 0 else 99.0

    print("=" * 102)
    print(" WALK-FORWARD REAL 2016 -> 2026 (11 ANOS) — SISTEMA GEN-4 (CONO + GJR-GARCH + HAR-RV + BOVEDA $3,000)")
    print("=" * 102)
    print(f"  * Capital Inicial (Ene 2016):   $3,000.00 MXN")
    print(f"  * Total Operaciones Ejecutadas: {tot_trades} trades ({tot_trades/11.0:.1f} trades/ano)")
    print(f"  * Operaciones Ganadas (Wins):   {wins} ({wins/max(1,tot_trades)*100:.1f}%)")
    print(f"  * Operaciones Perdidas (Losses):{losses} ({losses/max(1,tot_trades)*100:.1f}%)")
    print(f"  * Profit Factor / Expectancy:   PF = {pf:.2f} | Expectancy = {np.mean(r_arr):+.3f}R | Suma = {np.sum(r_arr):+.1f}R")
    print(f"  * Racha Maxima Perdidas:        {max_racha_neg} seguidas | Drawdown Maximo Patrimonio = {max_dd*100:.1f}%")
    print(f"  * RESULTADO FINAL (Dic 2026):   Cartucho = ${cartucho:,.2f} + Retirado en Banco = ${boveda_retirada:,.2f} -> TOTAL = ${cartucho + boveda_retirada:,.2f} MXN")
    print("-" * 102)
    print("  Ano  | Trades | Ganados | Perdidos | WinRate | Saldo Cartucho | Retirado en Banco | Patrimonio Total")
    print("-" * 102)
    for an in sorted(resumen_anual.keys()):
        d = resumen_anual[an]
        wr_a = (d["wins"] / d["trades"] * 100.0) if d["trades"] > 0 else 0.0
        tot_a = d["cartucho"] + d["boveda"]
        print(f"  {an} | {d['trades']:6d} | {d['wins']:7d} | {d['losses']:8d} | {wr_a:6.1f}% | "
              f"${d['cartucho']:13,.2f} | ${d['boveda']:16,.2f} | ${tot_a:15,.2f}")
    print("=" * 102)
    print(f"[TIEMPO DE SIMULACION 11 ANOS EN RAM]: {(time.perf_counter() - t0)*1000:.1f} ms")

if __name__ == "__main__":
    simular_walk_2016_2026()
