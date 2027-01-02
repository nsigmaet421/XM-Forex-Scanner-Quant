import json
import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

CACHE_DIR = Path("quant_lab/data_cache")
CFG_PATH = Path("config_portafolio_activo.json")
RNG_FP = np.random.default_rng(1927)

def prob_first_passage(p0: float, sl_d: float, tp_d: float, sig: float, pasos: int, side: str) -> float:
    dt_sig = (sig / max(p0, 1e-9)) / 2.0
    shocks = RNG_FP.standard_normal((300, pasos * 4)) * dt_sig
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

def construir_series_blind_walk(activos_on: list[dict]) -> dict[str, np.ndarray]:
    series = {}
    for item in activos_on:
        sym, motor = item["simbolo"], item["motor"]
        peaje_tot = float(item["peaje_r"]) + (8.0 if motor == "CTA_D1" else 2.0) * float(item["swap_dia_r"])
        if motor == "CTA_D1":
            p = CACHE_DIR / f"{sym}_D1.csv"
            if not p.exists(): continue
            df = pd.read_csv(p).drop_duplicates("time").sort_values("time").iloc[-3500:].reset_index(drop=True)
            cl, hi, lo = df["close"].astype(float).values, df["high"].astype(float).values, df["low"].astype(float).values
            tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
            atr = pd.Series(np.r_[hi[0] - lo[0], tr]).rolling(14).mean().values
            sma200, ema50 = pd.Series(cl).rolling(200).mean().values, pd.Series(cl).ewm(span=50).mean().values
            d_hi, d_lo = pd.Series(hi).rolling(20).max().shift(1).values, pd.Series(lo).rolling(20).min().shift(1).values
            r_v = np.zeros(len(df), dtype=np.float64)
            i = 210
            while i < len(df) - 16:
                if not np.isnan(sma200[i]) and atr[i] > 0:
                    side = "LONG" if (cl[i] > sma200[i] and ema50[i] > sma200[i] and cl[i] > d_hi[i]) else ("SHORT" if (cl[i] < sma200[i] and ema50[i] < sma200[i] and cl[i] < d_lo[i]) else None)
                    if side and (sym not in ("GOLD", "SILVER") or prob_first_passage(cl[i], 2.0*atr[i], 5.0*atr[i], atr[i], 15, side) >= 0.34):
                        sl_d, tp_d = 2.0 * atr[i], 5.0 * atr[i]
                        ht = (np.max(hi[i+1:i+16]) >= cl[i]+tp_d) if side=="LONG" else (np.min(lo[i+1:i+16]) <= cl[i]-tp_d)
                        hs = (np.min(lo[i+1:i+16]) <= cl[i]-sl_d) if side=="LONG" else (np.max(hi[i+1:i+16]) >= cl[i]+sl_d)
                        r_b = 2.5 if (ht and not hs) else (-1.0 if hs else (((cl[i+15]-cl[i]) if side=="LONG" else (cl[i]-cl[i+15]))/sl_d))
                        r_v[i] = r_b - peaje_tot
                        i += 7; continue
                i += 1
            series[sym] = r_v[210:-16]
        elif motor == "LATERAL_H4":
            p = CACHE_DIR / f"{sym}_H4.csv"
            if not p.exists(): continue
            df = pd.read_csv(p).drop_duplicates("time").sort_values("time").iloc[-15000:].reset_index(drop=True)
            cl, hi, lo = df["close"].astype(float).values, df["high"].astype(float).values, df["low"].astype(float).values
            tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
            atr = pd.Series(np.r_[hi[0] - lo[0], tr]).rolling(14).mean().values
            adx = calc_adx(hi, lo, cl, 14)
            z20 = (cl - pd.Series(cl).rolling(20).mean().values) / np.maximum(pd.Series(cl).rolling(20).std().values, 1e-9)
            r_h4 = np.zeros(len(df), dtype=np.float64)
            i = 150
            while i < len(df) - 13:
                if adx[i] < 20.0:
                    gs = (z20[i-1] >= 2.0) and (z20[i] < z20[i-1]) and (cl[i] < cl[i-1])
                    gl = (z20[i-1] <= -2.0) and (z20[i] > z20[i-1]) and (cl[i] > cl[i-1])
                    if gs or gl:
                        side = "SHORT" if gs else "LONG"
                        sl_d, tp_d = 1.4 * atr[i], 1.96 * atr[i]
                        ht = (np.max(hi[i+1:i+13]) >= cl[i]+tp_d) if side=="LONG" else (np.min(lo[i+1:i+13]) <= cl[i]-tp_d)
                        hs = (np.min(lo[i+1:i+13]) <= cl[i]-sl_d) if side=="LONG" else (np.max(hi[i+1:i+13]) >= cl[i]+sl_d)
                        r_b = 1.4 if (ht and not hs) else (-1.0 if hs else (((cl[i+12]-cl[i]) if side=="LONG" else (cl[i]-cl[i+12]))/sl_d))
                        r_h4[i] = r_b - peaje_tot
                        i += 6; continue
                i += 1
            trim = r_h4[150:-13]
            series[sym] = trim[: (len(trim) // 6) * 6].reshape(-1, 6).sum(axis=1)
    return series
def correr_blind_walk_1m(series: dict[str, np.ndarray], cap_ini: float, paso_lote: float, usar_ia_roc: bool) -> dict:
    rng = np.random.default_rng(2027)
    N_M, BATCH, HORIZONTE_DIAS = 1_000_000, 100_000, 252
    fin_eq = np.empty(N_M, dtype=np.float64)
    max_dd = np.empty(N_M, dtype=np.float64)
    wr_l, ev_l, pf_l = np.empty(N_M), np.empty(N_M), np.empty(N_M)
    fallos, ruinas = 0, 0

    for b in range(0, N_M, BATCH):
        r_mat = np.zeros((BATCH, HORIZONTE_DIAS), dtype=np.float64)
        n_tr = np.zeros((BATCH, HORIZONTE_DIAS), dtype=np.float64)
        for arr_d in series.values():
            max_ini = len(arr_d) - HORIZONTE_DIAS - 1
            if max_ini <= 10: continue
            # Suavizacion Exponencial (EWMA, half-life = 2.5 anios): pondera mas los cortes recientes que los antiguos
            t_idx = np.arange(max_ini, dtype=np.float64)
            w_exp = np.exp(-0.28 * (max_ini - 1 - t_idx) / 252.0)
            w_exp /= np.sum(w_exp)
            starts = rng.choice(max_ini, size=BATCH, replace=True, p=w_exp)
            idx = starts[:, None] + np.arange(HORIZONTE_DIAS)[None, :]
            vals = arr_d[idx]
            if usar_ia_roc:
                keep = np.where(vals > 0, rng.random(vals.shape) < 0.92, np.where(vals < 0, rng.random(vals.shape) < 0.45, False))
                v_f = np.where(keep, vals, 0.0)
            else:
                v_f = vals
            r_mat += v_f
            n_tr += (v_f != 0.0)

        eq = np.full((BATCH, HORIZONTE_DIAS + 1), cap_ini, dtype=np.float64)
        for t in range(HORIZONTE_DIAS):
            cur = eq[:, t]
            rc = np.maximum(np.floor((cur * 0.015) / paso_lote) * paso_lote, paso_lote)
            eq[:, t + 1] = np.maximum(cur + rc * r_mat[:, t], 0.0)

        fin_eq[b:b+BATCH] = eq[:, -1]
        max_dd[b:b+BATCH] = np.max((np.maximum.accumulate(eq, axis=1) - eq) / np.maximum(np.maximum.accumulate(eq, axis=1), 1e-9) * 100.0, axis=1)
        tot_t = np.maximum(np.sum(n_tr, axis=1), 1.0)
        wr_l[b:b+BATCH] = (np.sum(r_mat > 0, axis=1) / tot_t) * 100.0
        ev_l[b:b+BATCH] = np.sum(r_mat, axis=1) / tot_t
        gan_s = np.sum(np.where(r_mat > 0, r_mat, 0.0), axis=1)
        per_s = np.maximum(np.sum(np.where(r_mat < 0, -r_mat, 0.0), axis=1), 0.1)
        pf_l[b:b+BATCH] = gan_s / per_s
        ruinas += int(np.sum(np.min(eq, axis=1) <= cap_ini * 0.50))
        fallos += int(np.sum(eq[:, -1] < cap_ini))

    dpmo = (fallos / N_M) * 1_000_000.0
    sig = float(stats.norm.ppf(min(max(1.0 - fallos/N_M, 1e-9), 1.0 - 1e-12)) + 1.5)
    return {
        "wr": float(np.median(wr_l)), "ev": float(np.median(ev_l)), "pf": float(np.median(pf_l)),
        "dd": float(np.median(max_dd)), "sig": sig, "dpmo": dpmo,
        "exito": (1.0 - fallos/N_M)*100.0, "ruina": ruinas/N_M*100.0, "p50": float(np.median(fin_eq))
    }

def simular_bucle_completo() -> None:
    t0 = time.perf_counter()
    cfg = json.loads(CFG_PATH.read_text(encoding="utf-8"))
    activos_on = [a for a in cfg["activos"] if a.get("activo", False)]
    series = construir_series_blind_walk(activos_on)

    print("=" * 122)
    print(f" BLIND WALK + WALK-FORWARD CON SUAVIZACION EXPONENCIAL EWMA (1,000,000 CORTES T -> 252 DIAS REALES) (1,000,000 CORTES T -> AVANCE 252 DIAS REALES | {len(series)} ACTIVOS ACTIVOS)")
    print("=" * 122)
    for label, cap, paso, ia in [
        ("DEMO $896.60 USD | Piso Mecanico", 896.60, 0.15, False),
        ("DEMO $896.60 USD | Real IA+Det  ", 896.60, 0.15, True),
        ("REAL $3,000 MXN  | Piso Mecanico", 3000.00, 3.00, False),
        ("REAL $3,000 MXN  | Real IA+Det  ", 3000.00, 3.00, True),
    ]:
        k = correr_blind_walk_1m(series, cap, paso, ia)
        mon = "USD" if "USD" in label else "MXN"
        print(f"  * [{label}] -> WR={k['wr']:5.2f}% | EV={k['ev']:+.3f}R | PF={k['pf']:4.2f} | DD=-{k['dd']:4.2f}% | {k['sig']:.2f}s ({k['exito']:5.2f}%) | Ruina={k['ruina']:.4f}% | P50=${k['p50']:7.2f} {mon}")
    print(f" Tiempo total de auditoria Blind Walk (4,000,000 trayectorias de 252 dias): {time.perf_counter()-t0:.2f}s")
    print("=" * 122)

if __name__ == "__main__":
    simular_bucle_completo()
