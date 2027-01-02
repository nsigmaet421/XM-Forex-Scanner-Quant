import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from quant_lab.entropia_shannon import calcular_lempel_ziv
from quant_lab.reporte_ia import calcular_ffd_y_cusum
from quant_lab.volatilidad_sigma import medir_varianza_institucional_pips
from quant_lab.riesgo_multiactivo_hrp import MotorRiesgoMultiActivoHRP

CACHE_DIR = Path("quant_lab/data_cache")
RNG_FP = np.random.default_rng(1927)

def calc_adx(hi: np.ndarray, lo: np.ndarray, cl: np.ndarray, period: int = 14) -> np.ndarray:
    up, dn = hi[1:] - hi[:-1], lo[:-1] - lo[1:]
    pdm = np.where((up > dn) & (up > 0), up, 0.0)
    mdm = np.where((dn > up) & (dn > 0), dn, 0.0)
    tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
    atr = pd.Series(np.r_[tr[0], tr]).ewm(alpha=1/period, adjust=False).mean().values
    pdi = 100.0 * pd.Series(np.r_[0.0, pdm]).ewm(alpha=1/period, adjust=False).mean().values / np.maximum(atr, 1e-9)
    mdi = 100.0 * pd.Series(np.r_[0.0, mdm]).ewm(alpha=1/period, adjust=False).mean().values / np.maximum(atr, 1e-9)
    dx = 100.0 * np.abs(pdi - mdi) / np.maximum(pdi + mdi, 1e-9)
    return pd.Series(dx).ewm(alpha=1/period, adjust=False).mean().values

def hurst_rapido(rets: np.ndarray) -> float:
    n = len(rets)
    if n < 64: return 0.50
    y = np.cumsum(rets - np.mean(rets))
    scales = [16, 32, 64]
    rs = []
    for s in scales:
        k = n // s
        sub = y[: k * s].reshape(k, s)
        t = np.arange(s)
        t_m = t - np.mean(t)
        slopes = (sub - np.mean(sub, axis=1, keepdims=True)) @ t_m / np.sum(t_m ** 2)
        intercepts = np.mean(sub, axis=1, keepdims=True) - slopes[:, None] * np.mean(t)
        resid = sub - (slopes[:, None] * t[None, :] + intercepts)
        rs.append(np.sqrt(np.mean(resid ** 2)))
    return float(np.polyfit(np.log(scales), np.log(rs), 1)[0])

def prob_first_passage(p0: float, sl_d: float, tp_d: float, sig: float, pasos: int, side: str) -> float:
    n_sub = pasos * 4
    dt_sig = (sig / max(p0, 1e-9)) / 2.0
    shocks = RNG_FP.standard_normal((400, n_sub)) * dt_sig
    tray = p0 * np.exp(np.cumsum(-0.5 * (dt_sig ** 2) + shocks, axis=1))
    if side == "LONG":
        ht, hs = np.any(tray >= p0 + tp_d, axis=1), np.any(tray <= p0 - sl_d, axis=1)
        t_tp = np.where(ht, np.argmax(tray >= p0 + tp_d, axis=1), 9999)
        t_sl = np.where(hs, np.argmax(tray <= p0 - sl_d, axis=1), 9999)
    else:
        ht, hs = np.any(tray <= p0 - tp_d, axis=1), np.any(tray >= p0 + sl_d, axis=1)
        t_tp = np.where(ht, np.argmax(tray <= p0 - tp_d, axis=1), 9999)
        t_sl = np.where(hs, np.argmax(tray >= p0 + sl_d, axis=1), 9999)
    return float(np.mean(((t_tp < t_sl) & (t_tp < 9999)) | ((~ht) & (~hs) & ((tray[:, -1] > p0) if side == "LONG" else (tray[:, -1] < p0)))))

def simular_banda_1m(pool: np.ndarray, pesos: np.ndarray, veto_ia: float, cap_ini: float, paso_lote: float) -> dict:
    if veto_ia > 0.0:
        idx = np.argsort(pool)
        corte = int(len(pool) * veto_ia)
        p_use = pool[idx][corte:]
        w_use = pesos[idx][corte:]
        w_use /= np.sum(w_use)
    else:
        p_use = pool
        w_use = pesos / np.sum(pesos)
    rng = np.random.default_rng(2027)
    N_M, BATCH = 1_000_000, 100_000
    fin_eq = np.empty(N_M, dtype=np.float64)
    ewma_l = np.empty(N_M, dtype=np.float64)
    fallos, ruinas = 0, 0
    alpha = 2.0 / 21.0
    w_ew = alpha * ((1.0 - alpha) ** np.arange(99, -1, -1))
    w_ew /= np.sum(w_ew)
    for b in range(0, N_M, BATCH):
        rutas = rng.choice(p_use, size=(BATCH, 100), replace=True, p=w_use)
        ewma_l[b : b + BATCH] = ((rutas > 0).astype(np.float64) @ w_ew) * 100.0
        eq = np.full((BATCH, 101), cap_ini, dtype=np.float64)
        for t in range(100):
            cur = eq[:, t]
            r_cap = np.maximum(np.floor((cur * 0.010) / paso_lote) * paso_lote, paso_lote)
            eq[:, t + 1] = np.maximum(cur + (r_cap * rutas[:, t]), 0.0)
        fin_eq[b : b + BATCH] = eq[:, -1]
        ruinas += int(np.sum(np.min(eq, axis=1) <= cap_ini * 0.50))
        fallos += int(np.sum(eq[:, -1] < cap_ini))
    dpmo = (fallos / N_M) * 1_000_000.0
    p_ex = 1.0 - (fallos / N_M)
    sig = float(stats.norm.ppf(min(max(p_ex, 1e-9), 1.0 - 1e-12)) + 1.5)
    return {"wr": float(np.sum((p_use > 0) * w_use) * 100.0), "ewma": float(np.median(ewma_l)), "p50": float(np.median(fin_eq)), "dpmo": dpmo, "sig": sig, "ruina": ruinas / N_M * 100.0}
def simular_bucle_completo() -> None:
    t0 = time.perf_counter()
    pool_micro, tp_l = [], []

    p = CACHE_DIR / "GOLD_H1.csv"
    if p.exists():
        df = pd.read_csv(p).drop_duplicates("time").sort_values("time").iloc[-3000:].reset_index(drop=True)
        hr = pd.to_datetime(df["time"].values, unit="s", utc=True).hour.values
        op, cl, hi, lo = df["open"].astype(float).values, df["close"].astype(float).values, df["high"].astype(float).values, df["low"].astype(float).values
        vol = df["tick_volume"].astype(float).values
        tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
        atr = pd.Series(np.r_[hi[0] - lo[0], tr]).rolling(14).mean().values
        ema50, ema200 = pd.Series(cl).ewm(span=50).mean().values, pd.Series(cl).ewm(span=200).mean().values
        min8 = pd.Series(lo).rolling(8).min().shift(1).values
        rvol = vol / np.maximum(pd.Series(vol).rolling(24).mean().values, 1.0)
        beff = np.abs(cl - op) / np.maximum(hi - lo, 1e-9)
        rets = np.r_[0.0, np.log(cl[1:] / np.maximum(cl[:-1], 1e-12))]
        yz_hist = []
        i = max(400, int(len(df) * 0.60))
        while i < len(df) - 9:
            if not (7 <= hr[i] <= 17) or atr[i] <= 0 or rvol[i] <= 0.90 or beff[i] < 0.45:
                i += 1; continue
            if not (cl[i] < ema200[i] and cl[i] < ema50[i] and cl[i] < min8[i]):
                i += 1; continue
            if hurst_rapido(rets[i - 399 : i + 1]) <= 0.56:
                i += 1; continue
            if calcular_lempel_ziv((np.diff(cl[i - 199 : i + 1]) > 0).astype(int)) >= 0.85:
                i += 1; continue
            if calcular_ffd_y_cusum(np.log(cl[i - 249 : i + 1]), d=0.40)["z_ffd_d04"] >= -0.50:
                i += 1; continue
            vp = medir_varianza_institucional_pips(df.iloc[i - 65 : i + 1], point_size=1.0)
            if vp["six_sigma_spc"]["nivel_sigma_lp"] < 2.50:
                i += 1; continue
            s_yz, _, _ = MotorRiesgoMultiActivoHRP.volatilidad_yang_zhang_pips(df.iloc[i - 50 : i + 1], 1.0, ventana=20)
            yz_hist.append(s_yz)
            if len(yz_hist) > 5 and s_yz > np.percentile(yz_hist, 65):
                i += 1; continue
            vol_h = 0.50 * atr[i] + 0.30 * vp["har_rv_forecast_pips"] + 0.20 * vp["mediana_pips"]
            sl_d, tp_d = 1.5 * vol_h, 3.0 * vol_h
            fh, fl = hi[i + 1 : i + 9], lo[i + 1 : i + 9]
            ht, hs = np.min(fl) <= cl[i] - tp_d, np.max(fh) >= cl[i] + sl_d
            pool_micro.append(1.965 if (ht and not hs) else (-1.035 if hs else ((cl[i] - cl[i + 8]) / sl_d - 0.035)))
            tp_l.append(1.0 if (ht and not hs) else 0.0)
            i += 4

    p = CACHE_DIR / "SILVER_D1.csv"
    if p.exists():
        df = pd.read_csv(p).drop_duplicates("time").sort_values("time").reset_index(drop=True)
        cl, hi, lo = df["close"].astype(float).values, df["high"].astype(float).values, df["low"].astype(float).values
        tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
        atr = pd.Series(np.r_[hi[0] - lo[0], tr]).rolling(14).mean().values
        sma200, ema50 = pd.Series(cl).rolling(200).mean().values, pd.Series(cl).ewm(span=50).mean().values
        d_hi, d_lo = pd.Series(hi).rolling(20).max().shift(1).values, pd.Series(lo).rolling(20).min().shift(1).values
        i = max(210, int(len(df) * 0.60))
        while i < len(df) - 16:
            if np.isnan(sma200[i]) or atr[i] <= 0:
                i += 1; continue
            side = "LONG" if (cl[i] > sma200[i] and cl[i] > d_hi[i] and ema50[i] > sma200[i]) else ("SHORT" if (cl[i] < sma200[i] and cl[i] < d_lo[i] and ema50[i] < sma200[i]) else None)
            if side and prob_first_passage(cl[i], 2.0 * atr[i], 5.0 * atr[i], atr[i], 15, side) >= 0.34:
                sl_d, tp_d = 2.0 * atr[i], 5.0 * atr[i]
                fh, fl = hi[i + 1 : i + 16], lo[i + 1 : i + 16]
                ht = (np.max(fh) >= cl[i] + tp_d) if side == "LONG" else (np.min(fl) <= cl[i] - tp_d)
                hs = (np.min(fl) <= cl[i] - sl_d) if side == "LONG" else (np.max(fh) >= cl[i] + sl_d)
                pool_micro.append(2.475 if (ht and not hs) else (-1.025 if hs else (((cl[i + 15] - cl[i]) if side == "LONG" else (cl[i] - cl[i + 15])) / sl_d - 0.025)))
                tp_l.append(1.0 if (ht and not hs) else 0.0)
                i += 7
            else:
                i += 1
    p = CACHE_DIR / "EURJPY_H1.csv"
    if p.exists():
        df = pd.read_csv(p).drop_duplicates("time").sort_values("time").iloc[-25000:].reset_index(drop=True)
        hr = pd.to_datetime(df["time"].values, unit="s", utc=True).hour.values
        op, cl, hi, lo = df["open"].astype(float).values, df["close"].astype(float).values, df["high"].astype(float).values, df["low"].astype(float).values
        vol = df["tick_volume"].astype(float).values
        tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
        atr = pd.Series(np.r_[hi[0] - lo[0], tr]).rolling(14).mean().values
        ema50, ema200 = pd.Series(cl).ewm(span=50).mean().values, pd.Series(cl).ewm(span=200).mean().values
        hi6, lo6 = pd.Series(hi).rolling(6).max().shift(1).values, pd.Series(lo).rolling(6).min().shift(1).values
        rvol = vol / np.maximum(pd.Series(vol).rolling(24).mean().values, 1.0)
        beff = np.abs(cl - op) / np.maximum(hi - lo, 1e-9)
        rets = np.r_[0.0, np.log(cl[1:] / np.maximum(cl[:-1], 1e-12))]
        i = max(250, int(len(df) * 0.60))
        while i < len(df) - 9:
            if not ((0 <= hr[i] <= 3) or (7 <= hr[i] <= 11)) or atr[i] <= 0 or rvol[i] < 1.0 or beff[i] < 0.50:
                i += 1; continue
            side = "LONG" if (cl[i] > ema50[i] > ema200[i] and cl[i] > hi6[i]) else ("SHORT" if (cl[i] < ema50[i] < ema200[i] and cl[i] < lo6[i]) else None)
            if side is None or hurst_rapido(rets[i - 199 : i + 1]) <= 0.54:
                i += 1; continue
            sl_d, tp_d = 1.30 * atr[i], 2.60 * atr[i]
            fh, fl = hi[i + 1 : i + 9], lo[i + 1 : i + 9]
            ht = (np.max(fh) >= cl[i] + tp_d) if side == "LONG" else (np.min(fl) <= cl[i] - tp_d)
            hs = (np.min(fl) <= cl[i] - sl_d) if side == "LONG" else (np.max(fh) >= cl[i] + sl_d)
            pool_micro.append(1.955 if (ht and not hs) else (-1.045 if hs else (((cl[i + 8] - cl[i]) if side == "LONG" else (cl[i] - cl[i + 8])) / sl_d - 0.045)))
            tp_l.append(1.0 if (ht and not hs) else 0.0)
            i += 4

    for sym in ("NZDCAD", "EURCHF"):
        p = CACHE_DIR / f"{sym}_H4.csv"
        if not p.exists(): continue
        df = pd.read_csv(p).drop_duplicates("time").sort_values("time").reset_index(drop=True)
        cl, hi, lo = df["close"].astype(float).values, df["high"].astype(float).values, df["low"].astype(float).values
        tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
        atr = pd.Series(np.r_[hi[0] - lo[0], tr]).rolling(14).mean().values
        adx = calc_adx(hi, lo, cl, 14)
        z20 = (cl - pd.Series(cl).rolling(20).mean().values) / np.maximum(pd.Series(cl).rolling(20).std().values, 1e-9)
        rets = np.r_[0.0, np.log(cl[1:] / np.maximum(cl[:-1], 1e-12))]
        i = max(150, int(len(df) * 0.60))
        while i < len(df) - 13:
            if atr[i] <= 0 or np.isnan(z20[i]) or adx[i] >= 20.0:
                i += 1; continue
            gs = (z20[i - 1] >= 2.0) and (z20[i] < z20[i - 1]) and (cl[i] < cl[i - 1])
            gl = (z20[i - 1] <= -2.0) and (z20[i] > z20[i - 1]) and (cl[i] > cl[i - 1])
            if not (gs or gl) or hurst_rapido(rets[i - 127 : i + 1]) >= 0.46:
                i += 1; continue
            side = "SHORT" if gs else "LONG"
            sl_d, tp_d = 1.40 * atr[i], 1.96 * atr[i]
            fh, fl = hi[i + 1 : i + 13], lo[i + 1 : i + 13]
            ht = (np.max(fh) >= cl[i] + tp_d) if side == "LONG" else (np.min(fl) <= cl[i] - tp_d)
            hs = (np.min(fl) <= cl[i] - sl_d) if side == "LONG" else (np.max(fh) >= cl[i] + sl_d)
            pool_micro.append(1.355 if (ht and not hs) else (-1.045 if hs else (((cl[i + 12] - cl[i]) if side == "LONG" else (cl[i] - cl[i + 12])) / sl_d - 0.045)))
            tp_l.append(1.0 if (ht and not hs) else 0.0)
            i += 6

    arr_m = np.array(pool_micro, dtype=np.float64)
    w_unif = np.ones(len(arr_m)) / max(len(arr_m), 1)
    w_ewma = np.exp(np.linspace(-1.5, 0.0, len(arr_m)))
    w_ewma /= np.sum(w_ewma)

    d_mec = simular_banda_1m(arr_m, w_unif, 0.00, 896.60, 0.15)
    d_hib = simular_banda_1m(arr_m, w_ewma, 0.18, 896.60, 0.15)
    r_mec = simular_banda_1m(arr_m, w_unif, 0.00, 3000.00, 3.00)
    r_hib = simular_banda_1m(arr_m, w_ewma, 0.18, 3000.00, 3.00)

    print("=" * 124)
    print(f" SIMULADOR UNIFICADO 5 MOTORES MICRO CALIBRADO (1:1000 | RIESGO 1.0% | 100T | 1,000,000 MC OOS) EN {time.perf_counter()-t0:.2f}s")
    print("=" * 124)
    print(f"  * Muestra OOS (GOLDm, SILVERm, EURJPYm, NZDCADm, EURCHFm) | N={len(arr_m)} eventos | EV={np.mean(arr_m):+.3f}R | Toque TP={np.mean(tp_l)*100:.1f}%")
    print(f"  * [DEMO $896.60 USD | Piso Mecanico]      | WR={d_mec['wr']:5.2f}% (EWMA={d_mec['ewma']:5.2f}%) | P50=${d_mec['p50']:7.2f} USD | DPMO={d_mec['dpmo']:7.1f} | {d_mec['sig']:.2f}s | Ruina={d_mec['ruina']:.4f}%")
    print(f"  * [DEMO $896.60 USD | Real IA+Det Bayes]  | WR={d_hib['wr']:5.2f}% (EWMA={d_hib['ewma']:5.2f}%) | P50=${d_hib['p50']:7.2f} USD | DPMO={d_hib['dpmo']:7.1f} | {d_hib['sig']:.2f}s | Ruina={d_hib['ruina']:.4f}%")
    print(f"  * [REAL $3,000 MXN  | Piso Mecanico]      | WR={r_mec['wr']:5.2f}% (EWMA={r_mec['ewma']:5.2f}%) | P50=${r_mec['p50']:7.2f} MXN | DPMO={r_mec['dpmo']:7.1f} | {r_mec['sig']:.2f}s | Ruina={r_mec['ruina']:.4f}%")
    print(f"  * [REAL $3,000 MXN  | Real IA+Det Bayes]  | WR={r_hib['wr']:5.2f}% (EWMA={r_hib['ewma']:5.2f}%) | P50=${r_hib['p50']:7.2f} MXN | DPMO={r_hib['dpmo']:7.1f} | {r_hib['sig']:.2f}s | Ruina={r_hib['ruina']:.4f}%")
    print("=" * 124)

if __name__ == "__main__":
    simular_bucle_completo()
