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

from xm_forex.gjr_garch import fit_gjr_garch_simple, gjr_volatility_forecast
from xm_forex.har_rv import fit_har_rv, predict_har_rv
from xm_forex.indicators import kalman_filter, hurst_exponent, perm_entropy
from xm_forex.entropy_complexity import entropy_complexity_features

ACTIVOS_GEN4 = {
    "USDJPY": (DATA_DIR_7 / "USDJPY_M15.parquet", 0.011, 0.13),
    "BTCUSD": (DATA_DIR_N / "BTCUSD_M15.parquet", 10.00, 180.0),
}

def construir_features_ab(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy().sort_values("date").reset_index(drop=True)
    cl = df["close"]
    r = np.log(cl / cl.shift(1)).fillna(0.0)

    # Base EWMA
    sig_fast = r.ewm(span=24, adjust=False).std(bias=False).fillna(0.0005)
    sig_slow = r.ewm(span=96, adjust=False).std(bias=False).fillna(0.0005)
    df["sig_fast"] = sig_fast
    df["sig_slow"] = sig_slow
    df["z_1h"] = (np.log(cl / cl.shift(4)) / (sig_fast * 2.0).replace(0, np.nan)).fillna(0.0)
    df["z_4h"] = (np.log(cl / cl.shift(16)) / (sig_slow * 4.0).replace(0, np.nan)).fillna(0.0)
    df["skew_24"] = r.rolling(24).skew().fillna(0.0)
    df["ent"] = perm_entropy(cl, 24).fillna(1.0)

    # Capa A: Pronostico causal GJR-GARCH(1,1) y HAR-RV
    r_arr = r.values
    rv_arr = np.abs(r_arr)
    params_gjr = fit_gjr_garch_simple(r_arr[:2000])
    params_har = fit_har_rv(rv_arr[:1999], rv_arr[1:2000])

    # Ecuacion recursiva GJR-GARCH vectorizada para toda la serie
    om, al, gm, bt = params_gjr["omega"], params_gjr["alpha"], params_gjr["gamma"], params_gjr["beta"]
    h2 = np.full(len(r_arr), float(np.var(r_arr[:2000])), dtype=float)
    for t in range(1, len(r_arr)):
        ind = 1.0 if r_arr[t - 1] < 0 else 0.0
        h2[t] = max(1e-12, om + (al + gm * ind) * (r_arr[t - 1] ** 2) + bt * h2[t - 1])
    sig_gjr = np.sqrt(h2)

    # Pronostico HAR-RV vectorizado para toda la serie
    rv1 = rv_arr
    rv5 = pd.Series(rv_arr).rolling(5).mean().bfill().values
    rv22 = pd.Series(rv_arr).rolling(22).mean().bfill().values
    w_har = np.asarray(params_har.get("weights", params_har.get("coef", [0.0002, 0.3, 0.3, 0.3])), dtype=float)
    b0_har = float(params_har.get("intercept", params_har.get("b0", w_har[0] if len(w_har) == 4 else 0.0)))
    b_vec = w_har[1:] if len(w_har) == 4 else w_har[:3]
    sig_har = np.maximum(1e-6, b0_har + b_vec[0] * rv1 + b_vec[1] * rv5 + b_vec[2] * rv22)

    df["sig_capa_a"] = 0.45 * sig_fast.values + 0.35 * sig_gjr + 0.20 * sig_har

    # Capa B: Filtro de Kalman (nivel, velocidad) + Complejidad Estadistica (CJS) + Hurst
    _, kf_vel = kalman_filter(cl)
    df["kf_vel"] = kf_vel.fillna(0.0)
    _, comp_arr = entropy_complexity_features(cl, window=32)
    df["complejidad"] = comp_arr
    df["hurst"] = hurst_exponent(cl, window=64).fillna(0.50)
    return df

def simular_variante_ab(df: pd.DataFrame, sym: str, spread_px: float, sl_min: float, usar_capa_a: bool, usar_capa_b: bool) -> dict:
    cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
    z1, z4, sk, en = df["z_1h"].values, df["z_4h"].values, df["skew_24"].values, df["ent"].values
    sf, ss = df["sig_fast"].values, df["sig_slow"].values
    sig_a = df["sig_capa_a"].values
    kf_v, comp, hurst = df["kf_vel"].values, df["complejidad"].values, df["hurst"].values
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

        if usar_capa_b:
            if (sig == 1 and kf_v[i] <= 0) or (sig == -1 and kf_v[i] >= 0):
                continue
            if comp[i] < 0.11 or hurst[i] < 0.48:
                continue

        vol_ref = float(sig_a[i]) if usar_capa_a else float(sf[i])
        rad_sl = c * (np.exp(1.05 * vol_ref * 2.0) - 1.0)
        rad_tp = c * (np.exp(1.96 * vol_ref * np.sqrt(12.0)) - 1.0)

        sl_d = max(sl_min, rad_sl)
        tp_d = max(1.60 * sl_d, min(3.20 * sl_d, rad_tp))

        sl_px = c - sig * sl_d
        tp1_px = c + sig * (0.90 * sl_d)
        tp2_px = c + sig * tp_d

        fric_r = spread_px / sl_d
        pnl_r = -fric_r
        peso = 1.00
        sl_act = sl_px
        t1 = False
        dur = 12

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

        trades.append({"dt": dt, "pnl_r": pnl_r})
        cooldown = i + max(3, dur // 2)

    df_t = pd.DataFrame(trades)
    semanas = max(1.0, (df["date"].iloc[-1] - df["date"].iloc[2050]).days / 7.0)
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
    print("=" * 112)
    print(" TORNEO ABLATIVO EN RAM: GEN-4 PURO CONOS + CAPA A (GJR-GARCH/HAR-RV) + CAPA B (KALMAN/COMPLEJIDAD/HURST)")
    print("=" * 112)
    print(" Activo   | Configuracion               | Trades | Trades/Sem | WinRate | ProfitFactor | Expectancy | Suma_R")
    print("-" * 112)

    for sym, (p_pq, sp, slm) in ACTIVOS_GEN4.items():
        df_f = construir_features_ab(pd.read_parquet(p_pq))
        for cfg_nom, ua, ub in [
            ("0. Gen-4 Base (Solo EWMA)",       False, False),
            ("1. +Capa A (GJR-GARCH + HAR-RV)", True,  False),
            ("2. +Capa A+B (+Kalman/Comp/Hurst)",True,  True),
        ]:
            res = simular_variante_ab(df_f, sym, sp, slm, ua, ub)
            print(f" {sym:8s} | {cfg_nom:27s} | {res['trades']:6d} | {res['por_sem']:10.2f} | {res['wr']:6.1f}% | "
                  f"{res['pf']:12.2f} | {res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
        print("-" * 112)

    print(f"[TIEMPO TOTAL TORNEO CAPA A+B EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
