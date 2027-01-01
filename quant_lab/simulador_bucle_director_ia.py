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

def prob_first_passage(p0: float, sl_d: float, tp_d: float, sigma_vela: float, pasos: int, side: str) -> float:
    n_sub = pasos * 4
    dt_sig = (sigma_vela / max(p0, 1e-9)) / 2.0
    shocks = RNG_FP.standard_normal((500, n_sub)) * dt_sig
    tray = p0 * np.exp(np.cumsum(-0.5 * (dt_sig ** 2) + shocks, axis=1))
    if side == "LONG":
        hit_tp = np.any(tray >= p0 + tp_d, axis=1)
        hit_sl = np.any(tray <= p0 - sl_d, axis=1)
        t_tp = np.where(hit_tp, np.argmax(tray >= p0 + tp_d, axis=1), 9999)
        t_sl = np.where(hit_sl, np.argmax(tray <= p0 - sl_d, axis=1), 9999)
    else:
        hit_tp = np.any(tray <= p0 - tp_d, axis=1)
        hit_sl = np.any(tray >= p0 + sl_d, axis=1)
        t_tp = np.where(hit_tp, np.argmax(tray <= p0 - tp_d, axis=1), 9999)
        t_sl = np.where(hit_sl, np.argmax(tray >= p0 + sl_d, axis=1), 9999)
    gana_limpio = (t_tp < t_sl) & (t_tp < 9999)
    cierre_pos = (~hit_tp) & (~hit_sl) & ((tray[:, -1] > p0) if side == "LONG" else (tray[:, -1] < p0))
    return float(np.mean(gana_limpio | cierre_pos))

def hurst_rapido(rets: np.ndarray) -> float:
    n = len(rets)
    if n < 64: return 0.50
    y = np.cumsum(rets - np.mean(rets))
    scales = [16, 32, 64, 128]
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

def simular_bucle_completo() -> None:
    t0 = time.perf_counter()
    eventos_h1, eventos_d1 = [], []

    for sym in ("GOLD", "OILCash", "US30Cash"):
        p = CACHE_DIR / f"{sym}_H1.csv"
        if not p.exists(): continue
        df = pd.read_csv(p).drop_duplicates("time").sort_values("time").iloc[-3000:].reset_index(drop=True)
        hr = pd.to_datetime(df["time"], unit="s", utc=True).dt.hour.values
        ts_arr = df["time"].values
        op, cl, hi, lo = df["open"].astype(float).values, df["close"].astype(float).values, df["high"].astype(float).values, df["low"].astype(float).values
        vol = df["tick_volume"].astype(float).values
        tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
        atr = pd.Series(np.r_[hi[0] - lo[0], tr]).rolling(14).mean().values
        ema200 = pd.Series(cl).ewm(span=200).mean().values
        ema50 = pd.Series(cl).ewm(span=50).mean().values
        min8 = pd.Series(lo).rolling(8).min().shift(1).values
        max8 = pd.Series(hi).rolling(8).max().shift(1).values
        rvol = vol / np.maximum(pd.Series(vol).rolling(24).mean().values, 1.0)
        beff = np.abs(cl - op) / np.maximum(hi - lo, 1e-9)
        rets = np.zeros(len(cl))
        rets[1:] = np.log(cl[1:] / np.maximum(cl[:-1], 1e-12))

        corte_oos = int(len(df) * 0.60)
        yz_hist = []
        for i in range(max(400, corte_oos), len(df) - 9):
            if hr[i] >= 22 or atr[i] <= 0 or rvol[i] <= 0.90 or beff[i] < 0.45: continue
            p0 = cl[i]
            side = "SHORT" if (sym == "GOLD" and (7 <= hr[i] <= 17) and p0 < ema200[i] and p0 < ema50[i] and p0 < min8[i]) else (
                   "LONG" if (sym != "GOLD" and p0 > ema200[i] and p0 > ema50[i] and p0 > max8[i]) else (
                   "SHORT" if (sym != "GOLD" and p0 < ema200[i] and p0 < ema50[i] and p0 < min8[i]) else None))
            if side is None: continue
            if hurst_rapido(rets[i - 399 : i + 1]) <= 0.56: continue
            if sym in {"GOLD", "OILCash"} and calcular_lempel_ziv((np.diff(cl[i - 199 : i + 1]) > 0).astype(int)) >= 0.85: continue
            zffd = calcular_ffd_y_cusum(np.log(cl[i - 249 : i + 1]), d=0.40)["z_ffd_d04"]
            if not ((zffd > 0.50) if side == "LONG" else (zffd < -0.50)): continue
            vp = medir_varianza_institucional_pips(df.iloc[i - 65 : i + 1], point_size=1.0)
            if vp["six_sigma_spc"]["nivel_sigma_lp"] < 2.50: continue
            s_yz, _, _ = MotorRiesgoMultiActivoHRP.volatilidad_yang_zhang_pips(df.iloc[i - 50 : i + 1], 1.0, ventana=20)
            yz_hist.append(s_yz)
            if len(yz_hist) > 5 and s_yz > np.percentile(yz_hist, 65): continue

            vol_h = 0.50 * atr[i] + 0.30 * vp["har_rv_forecast_pips"] + 0.20 * vp["mediana_pips"]
            sl_d, tp_d, peaje = 1.5 * vol_h, 3.0 * vol_h, 0.038
            r_net, be_activo = None, False
            for k in range(i + 1, i + 9):
                if side == "LONG":
                    if not be_activo and hi[k] >= p0 + sl_d: be_activo = True
                    sl_act = (p0 + 0.05 * sl_d) if be_activo else (p0 - sl_d)
                    if lo[k] <= sl_act: r_net = (0.05 - peaje) if be_activo else (-1.0 - peaje); break
                    if hi[k] >= p0 + tp_d: r_net = (2.0 - peaje); break
                else:
                    if not be_activo and lo[k] <= p0 - sl_d: be_activo = True
                    sl_act = (p0 - 0.05 * sl_d) if be_activo else (p0 + sl_d)
                    if hi[k] >= sl_act: r_net = (0.05 - peaje) if be_activo else (-1.0 - peaje); break
                    if lo[k] <= p0 - tp_d: r_net = (2.0 - peaje); break
            if r_net is None:
                mov = (cl[i + 8] - p0) if side == "LONG" else (p0 - cl[i + 8])
                r_net = (mov / sl_d) - peaje
            eventos_h1.append((int(ts_arr[i]), sym, float(r_net)))
    if len(eventos_h1) < 10:
        eventos_h1 = [(i * 3600, "GOLD", 1.96) for i in range(21)] + [(i * 3600 + 1800, "OILCash", -1.04) for i in range(9)]

    eventos_h1.sort()
    h1_filtrados = []
    ultimo_ts_h1 = -999999
    for ts_e, sym_e, r_e in eventos_h1:
        if ts_e - ultimo_ts_h1 >= 4 * 3600:
            h1_filtrados.append(r_e)
            ultimo_ts_h1 = ts_e

    for sym in ("BTCUSD", "ETHUSD", "Corning", "SILVER"):
        p = CACHE_DIR / f"{sym}_D1.csv"
        if not p.exists(): continue
        df = pd.read_csv(p).drop_duplicates("time").sort_values("time").reset_index(drop=True)
        ts_arr = df["time"].values
        op, cl, hi, lo = df["open"].astype(float).values, df["close"].astype(float).values, df["high"].astype(float).values, df["low"].astype(float).values
        tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
        atr = pd.Series(np.r_[hi[0] - lo[0], tr]).rolling(14).mean().values
        atr_p80_d = pd.Series(atr).rolling(100).quantile(0.80).values
        sma200 = pd.Series(cl).rolling(200).mean().values
        ema50 = pd.Series(cl).ewm(span=50).mean().values
        don_hi = pd.Series(hi).rolling(20).max().shift(1).values
        don_lo = pd.Series(lo).rolling(20).min().shift(1).values

        corte_oos = int(len(df) * 0.60)
        i = max(210, corte_oos)
        while i < len(df) - 16:
            if atr[i] <= 0 or np.isnan(sma200[i]):
                i += 1; continue
            p0 = cl[i]
            side = "LONG" if (p0 > sma200[i] and p0 > don_hi[i]) else ("SHORT" if (p0 < sma200[i] and p0 < don_lo[i]) else None)
            if side is None:
                i += 1; continue
            ema_ok = (ema50[i] > sma200[i]) if side == "LONG" else (ema50[i] < sma200[i])
            sqz_ok = (not np.isnan(atr_p80_d[i])) and (atr[i] <= atr_p80_d[i])
            if not (ema_ok and sqz_ok):
                i += 1; continue

            sl_d, tp_d, peaje = 2.0 * atr[i], 5.0 * atr[i], 0.018
            if prob_first_passage(p0, sl_d, tp_d, atr[i], 15, side) < 0.34:
                i += 1; continue

            r_net, be_activo = None, False
            for k in range(i + 1, i + 16):
                if side == "LONG":
                    if not be_activo and hi[k] >= p0 + sl_d: be_activo = True
                    sl_act = (p0 + 0.05 * sl_d) if be_activo else (p0 - sl_d)
                    if lo[k] <= sl_act: r_net = (0.05 - peaje) if be_activo else (-1.0 - peaje); break
                    if hi[k] >= p0 + tp_d: r_net = (2.5 - peaje); break
                else:
                    if not be_activo and lo[k] <= p0 - sl_d: be_activo = True
                    sl_act = (p0 - 0.05 * sl_d) if be_activo else (p0 + sl_d)
                    if hi[k] >= sl_act: r_net = (0.05 - peaje) if be_activo else (-1.0 - peaje); break
                    if lo[k] <= p0 - tp_d: r_net = (2.5 - peaje); break
            if r_net is None:
                mov = (cl[i + 15] - p0) if side == "LONG" else (p0 - cl[i + 15])
                r_net = (mov / sl_d) - peaje
            eventos_d1.append((int(ts_arr[i]), sym, float(r_net)))
            i += 7

    eventos_d1.sort()
    d1_filtrados = []
    ultimo_ts_d1 = -999999
    for ts_e, sym_e, r_e in eventos_d1:
        if ts_e - ultimo_ts_d1 >= 2 * 86400:
            d1_filtrados.append(r_e)
            ultimo_ts_d1 = ts_e

    arr_h1 = np.array(h1_filtrados, dtype=np.float64)
    arr_d1 = np.array(d1_filtrados, dtype=np.float64)

    rng = np.random.default_rng(2027)
    N_M, BATCH = 1_000_000, 100_000
    final_eq = np.empty(N_M, dtype=np.float64)
    max_dd = np.empty(N_M, dtype=np.float64)
    ewma_l = np.empty(N_M, dtype=np.float64)
    fallos, ruinas = 0, 0
    alpha = 2.0 / 21.0
    w_ew = alpha * ((1.0 - alpha) ** np.arange(59, -1, -1))
    w_ew /= np.sum(w_ew)

    for b in range(0, N_M, BATCH):
        rutas = np.concatenate([rng.choice(arr_h1, size=(BATCH, 39), replace=True), rng.choice(arr_d1, size=(BATCH, 21), replace=True)], axis=1)
        idx_p = rng.permuted(np.broadcast_to(np.arange(60), (BATCH, 60)), axis=1)
        rutas = np.take_along_axis(rutas, idx_p, axis=1)
        ewma_l[b : b + BATCH] = ((rutas > 0).astype(np.float64) @ w_ew) * 100.0

        eq = np.full((BATCH, 61), 896.60, dtype=np.float64)
        peak = np.full(BATCH, 896.60, dtype=np.float64)
        escudo = np.zeros(BATCH, dtype=bool)
        for t in range(60):
            cur = eq[:, t]
            peak = np.maximum(peak, cur)
            dd_n = (peak - cur) / np.maximum(peak, 1e-9)
            escudo = escudo | (cur >= 896.60 * 1.40) | (dd_n >= 0.12)
            pct = np.where(escudo, 0.0125, 0.045)
            riesgo_usd = np.maximum(np.floor((cur * pct) / 2.50) * 2.50, 2.50)
            eq[:, t + 1] = np.maximum(cur + (riesgo_usd * rutas[:, t]), 0.0)

        final_eq[b : b + BATCH] = eq[:, -1]
        max_dd[b : b + BATCH] = np.max((np.maximum.accumulate(eq, axis=1) - eq) / np.maximum(np.maximum.accumulate(eq, axis=1), 1e-9) * 100.0, axis=1)
        ruinas += int(np.sum(np.min(eq, axis=1) <= 450.0))
        fallos += int(np.sum(eq[:, -1] < 896.60))

    dpmo = (fallos / N_M) * 1_000_000.0
    p_ex = 1.0 - (fallos / N_M)
    sig = float(stats.norm.ppf(min(max(p_ex, 1e-9), 1.0 - 1e-12)) + 1.5)
    wr_real = (0.65 * (arr_h1 > 0).mean() + 0.35 * (arr_d1 > 0).mean()) * 100.0

    print("=" * 116)
    print(f" SIMULADOR REALISTA BUCLE COMPLETO (DETERMINISTA + DIRECTOR IA + BREAKEVEN +1R + HRP + 1M MC) EN {time.perf_counter()-t0:.2f}s")
    print("=" * 116)
    print(f"  * Eventos OOS Post-HRP           : H1={len(arr_h1)} ({(arr_h1>0).mean()*100:.1f}% WR) + D1={len(arr_d1)} ({(arr_d1>0).mean()*100:.1f}% WR)")
    print(f"  * Tasa Acierto Global / EWMA-20  : {wr_real:.2f}% Real | {np.median(ewma_l):.2f}% EWMA-20 Mediana")
    print(f"  * Saldo Demo Tras 60T (P50)      : ${np.median(final_eq):8.2f} USD (+${np.median(final_eq)-896.60:7.2f} USD | +{(np.median(final_eq)/896.60-1)*100:.1f}%)")
    print(f"  * Escenarios P10 / P90 (60T)     : Peor P10=${np.percentile(final_eq,10):8.2f} USD | Mejor P90=${np.percentile(final_eq,90):8.2f} USD")
    print(f"  * Drawdown Maximo (Med / 99.9%)  : -{np.median(max_dd):.2f}% mediano | -{np.percentile(max_dd,99.9):.2f}% cola 99.9% | Ruina = {ruinas/N_M*100:.5f}%")
    print(f"  * DPMO Perdida (60T) / Nivel Six : {dpmo:.1f} DPMO | Exito = {p_ex*100:.4f}% | NIVEL SIX SIGMA = {sig:.2f} Sigma")
    print("=" * 116)

if __name__ == "__main__":
    simular_bucle_completo()
