import csv
import json
import math
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
import numpy as np
from quant_lab.volatilidad_sigma import medir_varianza_institucional_pips
import pandas as pd
from scipy.cluster.hierarchy import linkage, leaves_list, fcluster
from scipy.spatial.distance import squareform
from scipy.stats import f as f_dist, t as student_t, kurtosis, jarque_bera
import MetaTrader5 as mt5

ROOT_LAB = Path(__file__).resolve().parent
OUT_JSON = ROOT_LAB / "reporte_ia.json"
CSV_BITACORA = ROOT_LAB / "bitacora_ia.csv"

def cargar_portafolio_unico() -> tuple[list[str], float, dict]:
    p_cfg = Path(__file__).resolve().parent.parent / "config_portafolio_activo.json"
    if p_cfg.exists():
        data = json.loads(p_cfg.read_text(encoding="utf-8"))
        activos = [f"{a['simbolo']}#" for a in data.get("activos", []) if a.get("activo", False)]
        riesgo = float(data.get("riesgo_por_operacion_pct", 1.0)) / 100.0
        mapa = {a["simbolo"]: a for a in data.get("activos", []) if a.get("activo", False)}
        if activos:
            return activos, riesgo, mapa
    return ["GOLD#", "SILVER#", "NZDCAD#", "EURCHF#", "AI_INDX#", "ChinaInternet#", "Crypto_10#", "TrumpWinners#"], 0.010, {}

ACTIVOS_CORE, RIESGO_PORTAFOLIO_PCT, MAPA_FACTORES_ACTIVOS = cargar_portafolio_unico()
UNIVERSO_SISTEMICO = ["GOLD#", "BTCUSD#", "ETHUSD#", "US100Cash#", "US500Cash#", "US30Cash#", "OILCash#", "USDJPY#", "EURJPY#", "NZDCAD#", "EURCHF#", "AI_INDX#", "ChinaInternet#", "Crypto_10#", "EURUSD#"]
SENSORES_MACRO = [
    ("EURUSD", ["EURUSD#", "EURUSD"]),
    ("USDJPY", ["USDJPY#", "EURJPY#", "NZDCAD#", "EURCHF#", "AI_INDX#", "ChinaInternet#", "Crypto_10#", "USDJPY"]),
    ("ETHUSD", ["ETHUSD#", "ETHUSD"]),
    ("GOLD",   ["GOLD#", "GOLD", "XAUUSD#", "XAUUSD"]),
    ("BTCUSD", ["BTCUSD#", "BTCUSD"]),
]

def calcular_alineacion_mtf(r15: np.ndarray, r1h: np.ndarray, r4h: np.ndarray, c15: pd.Series, c1h: pd.Series, c4h: pd.Series) -> dict:
    h15 = calcular_hurst_dfa(r15[-250:])
    h1h = calcular_hurst_dfa(r1h[-200:])
    h4h = calcular_hurst_dfa(r4h[-120:])
    s15 = 1.0 if float(c15.iloc[-1]) > float(c15.ewm(span=32).mean().iloc[-1]) else -1.0
    s1h = 1.0 if float(c1h.iloc[-1]) > float(c1h.ewm(span=24).mean().iloc[-1]) else -1.0
    s4h = 1.0 if float(c4h.iloc[-1]) > float(c4h.ewm(span=18).mean().iloc[-1]) else -1.0
    score = round((s15 * 0.25 + s1h * 0.35 + s4h * 0.40), 2)
    estado = "ALINEADO_ALCISTA" if score >= 0.60 else ("ALINEADO_BAJISTA" if score <= -0.60 else "CONFLICTO_TEMPORAL")
    return {"hurst_m15": round(h15, 3), "hurst_h1": round(h1h, 3), "hurst_h4": round(h4h, 3), "mtf_alignment_score": score, "mtf_status": estado}

def clasificar_sesion_utc(dt_utc: datetime) -> dict:
    mins = dt_utc.hour * 60 + dt_utc.minute
    if dt_utc.weekday() >= 5:
        return {"session": "FIN_DE_SEMANA_CRYPTO_ONLY", "liquidity_grade": "BAJA", "allow_new_entries": False}
    if 1305 <= mins <= 1395:
        return {"session": "ROLLOVER_BANCARIO_ALERTA", "liquidity_grade": "CRITICA_SPREAD_ALTO", "allow_new_entries": False}
    if 780 <= mins <= 1019:
        return {"session": "SOLAPAMIENTO_LONDRES_NY", "liquidity_grade": "MAXIMA_INSTITUCIONAL", "allow_new_entries": True}
    if 420 <= mins <= 779:
        return {"session": "SESION_LONDRES", "liquidity_grade": "ALTA", "allow_new_entries": True}
    if 1020 <= mins <= 1304:
        return {"session": "SESION_NUEVA_YORK_TARDE", "liquidity_grade": "MODERADA", "allow_new_entries": True}
    return {"session": "SESION_ASIA_RANGO", "liquidity_grade": "BAJA_ASIA", "allow_new_entries": True}

def sincronizar_y_obtener_velas(cands: list[str], tf_id: int, dias_atras: int, n_fallback: int) -> tuple[str | None, np.ndarray | None]:
    ahora_utc = datetime.now(timezone.utc)
    desde = ahora_utc - timedelta(days=dias_atras)
    for s in cands:
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            rates = mt5.copy_rates_range(s, tf_id, desde, ahora_utc)
            if rates is None or len(rates) < 50:
                rates = mt5.copy_rates_from_pos(s, tf_id, 0, n_fallback)
            if rates is not None and len(rates) > 0:
                return s, rates
    return None, None

def calcular_hurst_dfa(ts: np.ndarray) -> float:
    n = len(ts)
    if n < 80:
        return 0.50
    y = np.cumsum(ts - np.mean(ts))
    scales = np.unique(np.logspace(np.log10(8), np.log10(n // 4), num=10).astype(int))
    flucts, valid_s = [], []
    for s in scales:
        n_segs = n // s
        if n_segs < 2:
            continue
        x = np.arange(s)
        rms = [np.sqrt(np.mean((y[v*s:(v+1)*s] - np.polyval(np.polyfit(x, y[v*s:(v+1)*s], 1), x))**2)) for v in range(n_segs)]
        m = np.mean(rms)
        if m > 1e-12:
            flucts.append(m)
            valid_s.append(s)
    if len(valid_s) < 3:
        return 0.50
    return float(np.clip(np.polyfit(np.log(valid_s), np.log(flucts), 1)[0], 0.05, 0.95))

def calcular_volume_bars_metrics(df_m1: pd.DataFrame, ret_time: np.ndarray) -> dict:
    if df_m1 is None or len(df_m1) < 1500 or len(ret_time) < 100:
        return {"status": "INSUFFICIENT_M1"}
    vol_total = float(df_m1["tick_volume"].sum())
    vol_umbral = max(vol_total / max(len(ret_time), 1), 1.0)
    df = df_m1.copy()
    df["bar_id"] = np.floor(np.cumsum(df["tick_volume"].astype(float).values) / vol_umbral).astype(int)
    vbars = df.groupby("bar_id", as_index=False).agg(close=("close", "last"), n_mins=("time", "count"))
    if len(vbars) > 2:
        vbars = vbars.iloc[:-1]
    if len(vbars) < 90:
        return {"status": "FEW_VBARS"}
    ret_vol = np.log(vbars["close"].values[1:] / vbars["close"].values[:-1])
    jb_t = float(jarque_bera(ret_time)[0])
    jb_v = float(jarque_bera(ret_vol)[0])
    mejora_iid = ((jb_t - jb_v) / max(jb_t, 1.0)) * 100.0
    h_vbar = calcular_hurst_dfa(ret_vol[-250:])
    mins_ult = float(vbars["n_mins"].tail(5).mean())
    return {
        "vol_threshold_ticks": round(vol_umbral, 0),
        "kurtosis_vbar": round(float(kurtosis(ret_vol)), 2),
        "iid_normality_gain_pct": round(mejora_iid, 1),
        "hurst_dfa1_vbar": round(h_vbar, 3),
        "vbar_regime": "TRENDING" if h_vbar > 0.58 else ("MEAN_REVERTING" if h_vbar < 0.42 else "RANDOM_WALK"),
        "info_pace_min_per_bar": round(mins_ult, 1),
    }
def permutation_entropy(ts: np.ndarray, order: int = 4, delay: int = 1) -> float:
    n = len(ts)
    if n < order * delay + 10:
        return 1.0
    perms = [tuple(np.argsort(ts[i : i + order * delay : delay])) for i in range(n - (order - 1) * delay)]
    counts = Counter(perms)
    total = float(len(perms))
    probs = np.array([c / total for c in counts.values()], dtype=float)
    pe = -float(np.sum(probs * np.log2(probs)))
    return float(np.clip(pe / math.log2(math.factorial(order)), 0.0, 1.0))

def calcular_ffd_y_cusum(log_prices: np.ndarray, d: float = 0.40, thres: float = 1e-4, mult_parkinson: float = 1.0) -> dict:
    w = [1.0]
    k = 1
    while True:
        w_k = -w[-1] / k * (d - k + 1)
        if abs(w_k) < thres or k > 100:
            break
        w.append(w_k)
        k += 1
    w = np.array(w[::-1])
    width = len(w)
    if len(log_prices) <= width + 20:
        return {"z_ffd_d04": 0.0, "cusum_break": False, "cusum_dir": "NONE", "jidoka_status": "NORMAL"}

    ffd_vals = np.array([np.dot(w, log_prices[i - width + 1 : i + 1]) for i in range(width - 1, len(log_prices))])
    mu_ffd = float(np.mean(ffd_vals[-120:]))
    sd_ffd = float(np.std(ffd_vals[-120:], ddof=1))
    z_ffd = (float(ffd_vals[-1]) - mu_ffd) / max(sd_ffd, 1e-12)

    rets = np.diff(log_prices[-30:])
    h_umbral = 2.5 * max(mult_parkinson, 1.0) * max(float(np.std(rets[:-4], ddof=1)), 1e-9)
    s_pos, s_neg = 0.0, 0.0
    evento = "NONE"
    for r_i in rets[-6:]:
        s_pos = max(0.0, s_pos + r_i)
        s_neg = min(0.0, s_neg + r_i)
        if s_pos > h_umbral:
            evento = "BULLISH_BREAK"
            s_pos = 0.0
        elif s_neg < -h_umbral:
            evento = "BEARISH_BREAK"
            s_neg = 0.0

    brk = evento != "NONE"
    return {
        "z_ffd_d04": round(z_ffd, 2),
        "cusum_break": brk,
        "cusum_dir": evento,
        "jidoka_status": "ALERTA_RUPTURA_ESTRUCTURAL" if brk else "NORMAL",
    }

def calcular_parkinson(df: pd.DataFrame, ventana: int = 24) -> tuple[float, float]:
    hi = df["high"].astype(float).tail(ventana)
    lo = df["low"].astype(float).tail(ventana)
    cl = df["close"].astype(float).tail(ventana + 1)
    log_hl = np.log(hi / np.maximum(lo, 1e-12))
    var_p = float(np.mean(log_hl ** 2) / (4.0 * np.log(2.0)))
    r_cc = np.log(cl / cl.shift(1)).dropna()
    var_c = float(np.var(r_cc, ddof=1))
    vr = float(np.sqrt(var_p / max(var_c, 1e-14)))
    sub = df.tail(12)
    efic = float(((sub["close"] - sub["open"]).abs() / (sub["high"] - sub["low"]).replace(0, np.nan)).dropna().mean())
    return vr, efic

def calcular_vwap_y_flujo(df_m15: pd.DataFrame, digits: int) -> dict:
    df = df_m15.copy()
    dt = pd.to_datetime(df["time"], unit="s", utc=True)
    df["dt"] = dt
    hoy_corte = dt.iloc[-1].replace(hour=0, minute=0, second=0, microsecond=0)
    if dt.iloc[-1] < hoy_corte:
        hoy_corte = hoy_corte - pd.Timedelta(days=1)
    sub = df[df["dt"] >= hoy_corte]
    if len(sub) < 2:
        sub = df.tail(24)

    tp = (sub["high"].astype(float) + sub["low"].astype(float) + sub["close"].astype(float)) / 3.0
    vol = sub["tick_volume"].astype(float).clip(lower=1.0)
    cum_v = vol.cumsum()
    vwap = (tp * vol).cumsum() / cum_v
    var = (((tp ** 2) * vol).cumsum() / cum_v) - (vwap ** 2)
    std = np.sqrt(np.maximum(var, 1e-12))

    v_act = float(vwap.iloc[-1])
    s_act = float(std.iloc[-1])
    px_act = float(sub["close"].iloc[-1])
    z_vwap = (px_act - v_act) / max(s_act, 1e-9)

    sub_f = df_m15.tail(17).copy()
    diff = sub_f["close"].astype(float).diff().dropna()
    vol_f = sub_f["tick_volume"].astype(float).iloc[1:]
    buy_v = float(vol_f[diff > 0].sum())
    sell_v = float(vol_f[diff < 0].sum())
    tot_v = max(buy_v + sell_v, 1.0)
    return {
        "vwap_daily": round(v_act, digits),
        "z_vwap": round(float(z_vwap), 2),
        "band_2sigma": [round(v_act - 2.0 * s_act, digits), round(v_act + 2.0 * s_act, digits)],
        "order_flow_delta": round(float((buy_v - sell_v) / tot_v), 3),
        "buy_pressure_pct": round((buy_v / tot_v) * 100.0, 1),
    }

def calcular_poc_y_absorcion_m5(df_m5: pd.DataFrame, digits: int) -> dict:
    sub_6h = df_m5.tail(72).copy()
    cl_6h = sub_6h["close"].astype(float)
    vol_6h = sub_6h["tick_volume"].astype(float)
    if cl_6h.max() > cl_6h.min():
        bins = pd.cut(cl_6h, bins=12)
        poc_interval = vol_6h.groupby(bins, observed=False).sum().idxmax()
        poc_low, poc_high = float(poc_interval.left), float(poc_interval.right)
    else:
        poc_low = poc_high = float(cl_6h.iloc[-1])

    rec = df_m5.tail(8).copy()
    op, hi, lo, cl = rec["open"].astype(float), rec["high"].astype(float), rec["low"].astype(float), rec["close"].astype(float)
    rng = (hi - lo).replace(0, np.nan)
    mecha_inf = ((np.minimum(op, cl) - lo) / rng * 100.0).fillna(0.0)
    mecha_sup = ((hi - np.maximum(op, cl)) / rng * 100.0).fillna(0.0)
    return {
        "poc_6h_range": [round(poc_low, digits), round(poc_high, digits)],
        "min_6h": round(float(sub_6h["low"].astype(float).min()), digits),
        "max_6h": round(float(sub_6h["high"].astype(float).max()), digits),
        "m5_lower_wick_max_pct": round(float(mecha_inf.max()), 1),
        "m5_upper_wick_max_pct": round(float(mecha_sup.max()), 1),
        "m5_lower_wick_avg_pct": round(float(mecha_inf.mean()), 1),
    }
def motor_historico_blind_walk(sym_clean: str, precio_act: float) -> dict:
    p_d1 = ROOT_LAB / "data_cache" / f"{sym_clean}_D1.csv"
    if not p_d1.exists():
        return {"status": "NO_CACHE"}
    df_d1 = pd.read_csv(p_d1)
    if len(df_d1) < 70:
        return {"status": "INSUFFICIENT_HISTORY"}

    cl_d1 = df_d1["close"].astype(float).values
    r_5d = np.log(cl_d1[5:] / cl_d1[:-5])
    q16, q84 = np.percentile(r_5d, [16, 84])
    q025, q975 = np.percentile(r_5d, [2.5, 97.5])

    s_d1 = pd.Series(cl_d1)
    z_hist = ((s_d1 - s_d1.rolling(50).mean()) / s_d1.rolling(50).std()).values
    z_act = float(z_hist[-1])

    idx_sim = [i for i in range(50, len(cl_d1) - 10) if abs(z_hist[i] - z_act) < 0.5]
    if len(idx_sim) >= 10:
        fut_5d = np.array([(cl_d1[i + 5] / cl_d1[i] - 1.0) * 100.0 for i in idx_sim])
        prob_up = float((fut_5d > 0).mean() * 100.0)
        med_ret = float(np.median(fut_5d))
        n_muestras = len(idx_sim)
    else:
        prob_up = float((r_5d > 0).mean() * 100.0)
        med_ret = float(np.median((np.exp(r_5d) - 1.0) * 100.0))
        n_muestras = len(r_5d)

    return {
        "d1_bars_used": int(len(df_d1)),
        "analogos_n": int(n_muestras),
        "cono_5d_68pct": [round(precio_act * float(np.exp(q16)), 2), round(precio_act * float(np.exp(q84)), 2)],
        "cono_5d_95pct": [round(precio_act * float(np.exp(q025)), 2), round(precio_act * float(np.exp(q975)), 2)],
        "prob_alcista_5d_pct": round(prob_up, 1),
        "retorno_mediano_5d_pct": round(med_ret, 2),
    }

def analizar_horizonte_macro(df_d1: pd.DataFrame, precio_act: float) -> dict:
    cl = df_d1["close"].astype(float)
    hi = df_d1["high"].astype(float)
    lo = df_d1["low"].astype(float)

    lo_60, hi_60 = float(lo.tail(60).min()), float(hi.tail(60).max())
    pct_60d = ((precio_act - lo_60) / max(hi_60 - lo_60, 1e-9)) * 100.0

    n_1y = min(len(cl), 252)
    lo_1y, hi_1y = float(lo.tail(n_1y).min()), float(hi.tail(n_1y).max())
    pct_1y = ((precio_act - lo_1y) / max(hi_1y - lo_1y, 1e-9)) * 100.0

    n_sma = min(len(cl), 200)
    sma200 = float(cl.tail(n_sma).mean())
    std200 = float(cl.tail(n_sma).std(ddof=1))
    z_sma200 = (precio_act - sma200) / max(std200, 1e-9)

    rets_d = np.log(cl / cl.shift(1)).dropna()
    hv_rolling = rets_d.rolling(20).std() * np.sqrt(252) * 100.0
    hv_act = float(hv_rolling.iloc[-1]) if len(hv_rolling.dropna()) > 0 else 0.0
    hv_hist = hv_rolling.dropna().tail(252)
    vol_pct_1y = float((hv_hist <= hv_act).mean() * 100.0) if len(hv_hist) > 10 else 50.0

    y_log = np.log(cl.tail(60).values)
    x = np.arange(len(y_log))
    slope, intercept = np.polyfit(x, y_log, 1)
    y_hat = slope * x + intercept
    ss_res = float(np.sum((y_log - y_hat) ** 2))
    ss_tot = float(np.sum((y_log - np.mean(y_log)) ** 2))
    r2_60d = 1.0 - (ss_res / max(ss_tot, 1e-14))
    ret_anual_60d = (np.exp(slope * 252) - 1.0) * 100.0

    return {
        "pct_range_60d": round(float(np.clip(pct_60d, 0, 100)), 1),
        "pct_range_1y": round(float(np.clip(pct_1y, 0, 100)), 1),
        "z_sma200": round(z_sma200, 2),
        "hv_20d_pct": round(hv_act, 1),
        "vol_percentile_1y": round(vol_pct_1y, 1),
        "trend_60d_r2": round(float(np.clip(r2_60d, 0, 1)), 3),
        "trend_60d_ann_pct": round(float(ret_anual_60d), 1),
    }

def simular_cono_mc(p0: float, sig_dir: int, z_pool: np.ndarray, sig_act: float, sl_d: float, pasos: int = 32) -> dict:
    rng = np.random.default_rng(42)
    z_clean = z_pool[~np.isnan(z_pool)]
    shocks = rng.choice(z_clean, size=(5000, pasos), replace=True) * sig_act
    paths = p0 * np.exp(np.cumsum(shocks, axis=1))

    sl_px = p0 - sig_dir * sl_d
    tp1_px = p0 + sig_dir * (1.0 * sl_d)
    tp2_px = p0 + sig_dir * (2.0 * sl_d)

    h_sl = (paths <= sl_px) if sig_dir == 1 else (paths >= sl_px)
    h_t1 = (paths >= tp1_px) if sig_dir == 1 else (paths <= tp1_px)
    h_t2 = (paths >= tp2_px) if sig_dir == 1 else (paths <= tp2_px)

    i_sl = np.where(h_sl.any(axis=1), h_sl.argmax(axis=1), 999)
    i_t1 = np.where(h_t1.any(axis=1), h_t1.argmax(axis=1), 999)
    i_t2 = np.where(h_t2.any(axis=1), h_t2.argmax(axis=1), 999)

    p_tp1 = float(np.mean((i_t1 < 999) & (i_t1 < i_sl))) * 100.0
    p_tp2 = float(np.mean((i_t2 < 999) & (i_t2 < i_sl))) * 100.0
    p_sl = float(np.mean((i_sl < 999) & (i_sl <= i_t1))) * 100.0
    ev_2r = (p_tp2 / 100.0) * 2.0 - (float(np.mean((i_sl < 999) & (i_sl <= i_t2))) * 1.0)
    return {
        "prob_tp1_1r_pct": round(p_tp1, 1),
        "prob_tp2_2r_pct": round(p_tp2, 1),
        "prob_sl_pct": round(p_sl, 1),
        "ev_2r": round(ev_2r, 3),
    }

def granger_f_test(y: np.ndarray, x: np.ndarray, lag: int = 1) -> float:
    n = len(y) - lag
    Y = y[lag:]
    X_r = np.column_stack([np.ones(n)] + [y[lag - k : len(y) - k] for k in range(1, lag + 1)])
    beta_r, _, _, _ = np.linalg.lstsq(X_r, Y, rcond=None)
    rss_r = float(np.sum((Y - X_r @ beta_r) ** 2))
    X_u = np.column_stack([X_r] + [x[lag - k : len(x) - k] for k in range(1, lag + 1)])
    beta_u, _, _, _ = np.linalg.lstsq(X_u, Y, rcond=None)
    rss_u = float(np.sum((Y - X_u @ beta_u) ** 2))
    df1, df2 = lag, n - X_u.shape[1]
    if rss_u <= 1e-16 or df2 <= 0:
        return 1.0
    f_stat = ((rss_r - rss_u) / df1) / (rss_u / df2)
    return float(1.0 - f_dist.cdf(max(f_stat, 0.0), df1, df2))
def calcular_artilleria_sistemica(bal: float) -> dict:
    rets_h1, rets_m15 = {}, {}
    for s in UNIVERSO_SISTEMICO:
        if not mt5.symbol_info(s):
            continue
        mt5.symbol_select(s, True)
        tk = mt5.symbol_info_tick(s)
        rh1 = mt5.copy_rates_from_pos(s, mt5.TIMEFRAME_H1, 0, 400)
        rm15 = mt5.copy_rates_from_pos(s, mt5.TIMEFRAME_M15, 0, 300)
        if tk and rh1 is not None and len(rh1) > 200:
            dfh = pd.DataFrame(rh1[:-1]).set_index("time")
            atr = float((dfh["high"] - dfh["low"]).tail(24).mean())
            if ((tk.ask - tk.bid) / max(atr, 1e-9)) * 100.0 <= 7.5:
                rets_h1[s] = np.log(dfh["close"] / dfh["close"].shift(1)).dropna()
        if rm15 is not None and len(rm15) > 200:
            dfm = pd.DataFrame(rm15[:-1]).set_index("time")
            rets_m15[s] = np.log(dfm["close"] / dfm["close"].shift(1)).dropna()

    hrp_out = {}
    df_h = pd.DataFrame(rets_h1).dropna()
    if len(df_h.columns) >= 2 and len(df_h) >= 100:
        cov, corr = df_h.cov() * 24, df_h.corr()
        dist = np.sqrt(np.clip(0.5 * (1.0 - corr.values), 0.0, 1.0))
        np.fill_diagonal(dist, 0.0)
        link = linkage(squareform(dist), method="single")
        sort_ix = corr.index[leaves_list(link)].tolist()
        cov_s = cov.loc[sort_ix, sort_ix]
        cids = {sym: int(cid) for sym, cid in zip(corr.index, fcluster(link, t=0.55, criterion="distance"))}
        w = pd.Series(1.0, index=sort_ix)
        clusters = [sort_ix]
        while clusters:
            clusters = [c[j:k] for c in clusters for j, k in ((0, len(c) // 2), (len(c) // 2, len(c))) if len(c) > 1]
            for i in range(0, len(clusters), 2):
                c0, c1 = clusters[i], clusters[i + 1]
                w0 = 1.0 / np.diag(cov_s.loc[c0, c0].values)
                w0 /= w0.sum()
                v0 = float(w0 @ cov_s.loc[c0, c0].values @ w0)
                w1 = 1.0 / np.diag(cov_s.loc[c1, c1].values)
                w1 /= w1.sum()
                v1 = float(w1 @ cov_s.loc[c1, c1].values @ w1)
                alpha = 1.0 - v0 / max(v0 + v1, 1e-16)
                w[c0] *= alpha
                w[c1] *= (1.0 - alpha)
        for sym, peso in w.sort_values(ascending=False).items():
            hrp_out[sym] = {"cluster": cids[sym], "hrp_weight_pct": round(float(peso * 100.0), 1), "suggested_risk_pct": round(float(peso * 2.0), 2)}

    df_m = pd.DataFrame(rets_m15).dropna().tail(250)
    leads = []
    if len(df_m.columns) >= 2 and len(df_m) >= 100:
        for lid in df_m.columns:
            for rez in df_m.columns:
                if lid == rez:
                    continue
                for lag in (1, 2):
                    pv = granger_f_test(df_m[rez].values, df_m[lid].values, lag=lag)
                    if pv < 0.025:
                        cr = float(np.corrcoef(df_m[lid].iloc[:-lag], df_m[rez].iloc[lag:])[0, 1])
                        leads.append({"leader": lid, "follower": rez, "lag_min": lag * 15, "corr": round(cr, 2), "p_val": round(pv, 4)})
    leads.sort(key=lambda x: x["p_val"])

    riesgo_nom = 0.0
    for o in (mt5.orders_get() or []):
        inf = mt5.symbol_info(o.symbol)
        if inf and o.sl > 0:
            tv = inf.trade_tick_value_loss if inf.trade_tick_value_loss > 0 else inf.trade_tick_value
            riesgo_nom += (abs(o.price_open - o.sl) / inf.trade_tick_size) * tv * o.volume_current
    for p in (mt5.positions_get() or []):
        inf = mt5.symbol_info(p.symbol)
        if inf and p.sl > 0:
            tv = inf.trade_tick_value_loss if inf.trade_tick_value_loss > 0 else inf.trade_tick_value
            riesgo_nom += (abs(p.price_open - p.sl) / inf.trade_tick_size) * tv * p.volume
    if riesgo_nom <= 0:
        riesgo_nom = bal * 0.015

    nu_cal = 2.5
    if len(df_h) >= 120 and "BTCUSD#" in df_h.columns:
        try:
            df_fit, _, _ = student_t.fit(df_h["BTCUSD#"].values[-250:])
            nu_cal = float(np.clip(df_fit, 2.2, 6.0))
        except Exception:
            nu_cal = 2.5

    rng_evt = np.random.default_rng(42)
    p1 = riesgo_nom * (1.0 + np.abs(student_t.rvs(df=nu_cal, size=5000, random_state=rng_evt)) * 0.25)
    r5 = np.sum(riesgo_nom * (1.0 + np.abs(student_t.rvs(df=nu_cal, size=(5000, 5), random_state=rng_evt)) * 0.25), axis=1)
    radar_out = []
    for s in UNIVERSO_SISTEMICO:
        inf_r = mt5.symbol_info(s)
        tk_r = mt5.symbol_info_tick(s)
        rm_r = mt5.copy_rates_from_pos(s, mt5.TIMEFRAME_M15, 0, 320)
        rh_r = mt5.copy_rates_from_pos(s, mt5.TIMEFRAME_H1, 0, 260)
        if not inf_r or not tk_r or rm_r is None or rh_r is None or len(rm_r) < 200:
            continue
        df15_r, df1h_r = pd.DataFrame(rm_r[:-1]), pd.DataFrame(rh_r[:-1])
        tr_r = np.maximum(df1h_r["high"] - df1h_r["low"], np.maximum((df1h_r["high"] - df1h_r["close"].shift(1)).abs(), (df1h_r["low"] - df1h_r["close"].shift(1)).abs()))
        atr_r = float(tr_r.rolling(14).mean().iloc[-1])
        peaje_r = ((tk_r.ask - tk_r.bid) / max(atr_r, 1e-9)) * 100.0
        h_r = calcular_hurst_dfa(np.log(df15_r["close"] / df15_r["close"].shift(1)).dropna().values[-280:])
        vw_r = calcular_vwap_y_flujo(df15_r, inf_r.digits)
        fc_r = calcular_ffd_y_cusum(np.log(df1h_r["close"].values[-250:]), d=0.40)
        sig_r = "VETADO_SPREAD" if peaje_r > 10.0 else (fc_r["cusum_dir"] if fc_r["cusum_break"] else ("EXTREMO_VWAP" if abs(vw_r["z_vwap"]) >= 1.75 else ("TRENDING" if h_r > 0.60 else "NEUTRAL")))
        radar_out.append({"symbol": s, "peaje_pct": round(peaje_r, 1), "hurst": round(h_r, 3), "z_vwap": vw_r["z_vwap"], "signal": sig_r})

    return {
        "opportunity_radar_9_assets": radar_out,
        "hrp_portfolio_clusters": hrp_out,
        "granger_lead_lag_m15": leads[:6],
        "evt_black_swan_stress": {
            "student_t_nu_mle": round(nu_cal, 2), "committed_risk_usd": round(riesgo_nom, 2),
            "single_crisis_95pct_usd": round(-float(np.percentile(p1, 95)), 2),
            "five_black_swans_dd_pct": round(float(np.percentile(r5, 99)) / max(bal, 1.0) * 100.0, 2),
        },
    }
def metrologia_ram() -> tuple[bool, dict]:
    rng = np.random.default_rng(2026)
    h_rw = float(np.mean([calcular_hurst_dfa(rng.normal(0.0, 1.0, size=300)) for _ in range(25)]))
    vrs = []
    for _ in range(25):
        ticks = 100.0 * np.exp(np.cumsum(rng.normal(0.0, 0.0005, size=30 * 500))).reshape(30, 500)
        df_s = pd.DataFrame({"open": ticks[:, 0], "high": np.max(ticks, axis=1), "low": np.min(ticks, axis=1), "close": ticks[:, -1]})
        vrs.append(calcular_parkinson(df_s, 24)[0])
    vr_gbm = float(np.mean(vrs))

    ts_base = int(datetime(2026, 12, 30, 1, 0, tzinfo=timezone.utc).timestamp())
    df_vw = pd.DataFrame({
        "time": [ts_base + i * 900 for i in range(4)],
        "high": [100.0, 102.0, 100.0, 102.0],
        "low":  [100.0, 102.0, 100.0, 102.0],
        "close":[100.0, 102.0, 100.0, 102.0],
        "tick_volume": [100.0, 100.0, 100.0, 100.0],
    })
    vw_res = calcular_vwap_y_flujo(df_vw, 2)
    df_m5_t = pd.DataFrame({"open": [103.0], "high": [104.0], "low": [100.0], "close": [104.0], "tick_volume": [500.0]})
    m5_res = calcular_poc_y_absorcion_m5(df_m5_t, 2)
    lp_salto = np.concatenate([np.log(100.0 + rng.normal(0, 0.05, 160)), np.log(np.array([103.0, 104.0]))])
    ffd_res = calcular_ffd_y_cusum(lp_salto, d=0.40)

    ok = (
        (0.47 <= h_rw <= 0.53)
        and (0.85 <= vr_gbm <= 1.15)
        and (abs(vw_res["vwap_daily"] - 101.0) < 1e-4)
        and (abs(m5_res["m5_lower_wick_max_pct"] - 75.0) < 1e-4)
        and (ffd_res["cusum_break"] is True and ffd_res["cusum_dir"] == "BULLISH_BREAK")
    )
    return ok, {
        "dfa_rw_mean": round(h_rw, 3),
        "parkinson_gbm_mean": round(vr_gbm, 3),
        "vwap_calib": vw_res["vwap_daily"],
        "m5_wick_calib": m5_res["m5_lower_wick_max_pct"],
        "cusum_calib": ffd_res["cusum_dir"],
        "status": "PASS" if ok else "FAIL",
    }

def guardar_bitacora(registros: list[dict]) -> None:
    if not registros:
        return
    existe = CSV_BITACORA.exists()
    with CSV_BITACORA.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(registros[0].keys()))
        if not existe:
            w.writeheader()
        w.writerows(registros)

def main() -> None:
    ok_cal, met_cal = metrologia_ram()
    if not ok_cal:
        print(json.dumps({"error": "FALLO_METROLOGIA_RAM", "detalle": met_cal}, indent=2))
        return

    if not mt5.initialize():
        print(json.dumps({"error": "MT5_NO_CONECTADO"}, indent=2))
        return

    acc = mt5.account_info()
    if not acc:
        mt5.shutdown()
        return

    ahora_utc = datetime.now(timezone.utc)
    ahora_pue = datetime.now()

    sensores_out = {}
    for etq, cands in SENSORES_MACRO:
        s, rh1 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_H1, dias_atras=4, n_fallback=40)
        if s and rh1 is not None and len(rh1) >= 25:
            c = pd.DataFrame(rh1[:-1])["close"].astype(float)
            sensores_out[etq] = {
                "ret_4h_pct": round((c.iloc[-1] / c.iloc[-5] - 1.0) * 100.0, 3),
                "ret_24h_pct": round((c.iloc[-1] / c.iloc[-25] - 1.0) * 100.0, 3),
            }

    pos_abiertas = mt5.positions_get() or []
    pos_list = [
        {"ticket": p.ticket, "symbol": p.symbol, "type": "BUY" if p.type == 0 else "SELL", "vol": p.volume, "pnl": round(p.profit, 2)}
        for p in pos_abiertas
    ]

    sistemico_out = calcular_artilleria_sistemica(acc.balance)

    core_out = {}
    registros_csv = []
    riesgo_usd = acc.balance * RIESGO_PORTAFOLIO_PCT
    for a_pref in ACTIVOS_CORE:
        cands = [a_pref, a_pref.replace("#", "")]
        sym, rm1 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_M1, dias_atras=5, n_fallback=5000)
        _, rm5 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_M5, dias_atras=3, n_fallback=150)
        _, rm15 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_M15, dias_atras=10, n_fallback=500)
        _, rh1 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_H1, dias_atras=35, n_fallback=500)
        _, rh4 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_H4, dias_atras=45, n_fallback=150)
        _, rd1 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_D1, dias_atras=380, n_fallback=270)

        if not sym or rm5 is None or rm15 is None or rh1 is None or rh4 is None:
            continue

        tk = mt5.symbol_info_tick(sym)
        info = mt5.symbol_info(sym)
        if not tk or not info:
            continue

        df5, df15, df1h, df4h = pd.DataFrame(rm5[:-1]), pd.DataFrame(rm15[:-1]), pd.DataFrame(rh1[:-1]), pd.DataFrame(rh4[:-1])
        df1 = pd.DataFrame(rm1[:-1]) if (rm1 is not None and len(rm1) > 100) else None
        ult_ts = datetime.fromtimestamp(int(df15["time"].iloc[-1]) + 900, tz=timezone.utc)
        antig_h = max(0.0, (ahora_utc - ult_ts).total_seconds() / 3600.0)

        if antig_h > 2.5 and ahora_utc.weekday() < 5:
            core_out[sym] = {"status": "BLOCKED_FROZEN_DATA", "lag_hours": round(antig_h, 1)}
            continue

        c15, c1h, c4h = df15["close"].astype(float), df1h["close"].astype(float), df4h["close"].astype(float)
        r15 = np.log(c15 / c15.shift(1)).dropna()
        r1h = np.log(c1h / c1h.shift(1)).dropna()
        r4h = np.log(c4h / c4h.shift(1)).dropna()

        h_dfa = calcular_hurst_dfa(r15.values[-300:])
        ar1 = float(r15.tail(100).autocorr(lag=1))
        pe_info = permutation_entropy(c15.values[-200:], order=4, delay=1)
        vbars_info = calcular_volume_bars_metrics(df1, r15.values[-350:])
        vr_park, efic = calcular_parkinson(df1h, 24)
        ffd_cusum = calcular_ffd_y_cusum(np.log(c1h.values[-250:]), d=0.40, mult_parkinson=vr_park)
        kurt = float(r1h.tail(60).kurt())
        skew = float(r1h.tail(60).skew())
        liq_data = calcular_vwap_y_flujo(df15, info.digits)
        poc_m5_data = calcular_poc_y_absorcion_m5(df5, info.digits)

        df1h_v = df1h.copy()
        df1h_v["hr"] = pd.to_datetime(df1h_v["time"], unit="s").dt.hour
        hr_act = int(df1h_v["hr"].iloc[-1])
        hist_v = df1h_v[df1h_v["hr"] == hr_act]["tick_volume"].iloc[:-1].tail(20)
        rvol = float(df1h_v["tick_volume"].iloc[-1]) / max(float(hist_v.mean()), 1.0) if len(hist_v) >= 3 else 1.0

        z1h = float(np.log(c1h.iloc[-1] / c1h.iloc[-2]) / max(float(r1h.ewm(span=24).std().iloc[-1]), 1e-12))
        z4h = float(np.log(c4h.iloc[-1] / c4h.iloc[-2]) / max(float(r4h.ewm(span=24).std().iloc[-1]), 1e-12))

        tr1h = np.maximum(df1h["high"] - df1h["low"], np.maximum((df1h["high"] - c1h.shift(1)).abs(), (df1h["low"] - c1h.shift(1)).abs()))
        atr1h = float(tr1h.rolling(14).mean().iloc[-1])
        spread = float(tk.ask - tk.bid)
        peaje = (spread / max(atr1h, 1e-9)) * 100.0

        mult_sl = 1.5 if (vr_park > 1.25 or kurt > 4.0) else 1.2
        sl_d = round(mult_sl * atr1h, info.digits)

        tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
        lote = 0.0
        if tick_val > 0 and info.trade_tick_size > 0 and sl_d > 0:
            raw = riesgo_usd / ((sl_d / info.trade_tick_size) * tick_val)
            paso = info.volume_step if info.volume_step > 0 else 0.01
            lote = round(max(info.volume_min, np.floor(raw / paso) * paso), 2)

        sig_m15 = pd.Series(r15.values).ewm(span=60, adjust=False).std().values
        z_pool = r15.values[60:] / np.maximum(sig_m15[60:], 1e-12)
        sig_act = float(sig_m15[-1])

        mc_8h_long = simular_cono_mc(float(tk.ask), 1, z_pool, sig_act, sl_d, pasos=32)
        mc_8h_short = simular_cono_mc(float(tk.bid), -1, z_pool, sig_act, sl_d, pasos=32)
        mc_48h_long = simular_cono_mc(float(tk.ask), 1, z_pool, sig_act, sl_d * 1.5, pasos=192)
        mc_48h_short = simular_cono_mc(float(tk.bid), -1, z_pool, sig_act, sl_d * 1.5, pasos=192)

        regimen = "TRENDING" if h_dfa > 0.58 else ("MEAN_REVERTING" if h_dfa < 0.42 else "RANDOM_WALK")

        core_out[sym] = {
            "status": "OK" if peaje < 12.0 else "HIGH_SPREAD_TOLL",
            "sync_lag_min": round(antig_h * 60.0, 1),
            "price": {"bid": round(float(tk.bid), info.digits), "ask": round(float(tk.ask), info.digits), "peaje_atr_pct": round(peaje, 1)},
            "mtf_fractal_alignment": calcular_alineacion_mtf(r15.values, r1h.values, r4h.values, c15, c1h, c4h), "regime": {"hurst_dfa1": round(h_dfa, 3), "type": regimen, "ar1": round(ar1, 3), "shannon_entropy": round(pe_info, 4), "rvol_hour": round(rvol, 2), "z1h": round(z1h, 2), "z4h": round(z4h, 2)},
            "information_volume_bars": vbars_info,
            "macro_horizon_d1": analizar_horizonte_macro(pd.DataFrame(rd1[:-1]), float(tk.bid)) if (rd1 is not None and len(rd1) >= 65) else {},
            "blind_walk_historical_5d": motor_historico_blind_walk(sym.replace("#", ""), float(tk.bid)),
            "prado_ffd_cusum": ffd_cusum,
            "liquidity_vwap": liq_data,
            "volume_profile_m5": poc_m5_data,
            "pips_variance_six_sigma": medir_varianza_institucional_pips(df15, point_size=float(getattr(info, 'point', 0.01))),
        "microstructure": {"vr_parkinson": round(vr_park, 2), "body_efficiency": round(efic, 2), "kurtosis": round(kurt, 2), "skew": round(skew, 2), "sl_mult": mult_sl},
            "sizing_1_5pct": {"sl_dist": sl_d, "lot": lote},
            "monte_carlo_8h_intraday": {"LONG": mc_8h_long, "SHORT": mc_8h_short},
            "monte_carlo_48h_swing": {"LONG": mc_48h_long, "SHORT": mc_48h_short},
        }

        registros_csv.append({
            "timestamp_utc": ahora_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "symbol": sym,
            "bid": round(float(tk.bid), info.digits),
            "hurst_dfa1": round(h_dfa, 3),
            "z_ffd": ffd_cusum["z_ffd_d04"],
            "cusum_dir": ffd_cusum["cusum_dir"],
            "rvol": round(rvol, 2),
            "z_vwap": liq_data["z_vwap"],
            "flow_delta": liq_data["order_flow_delta"],
            "ev_long_2r": mc_8h_long["ev_2r"],
            "ev_short_2r": mc_8h_short["ev_2r"],
        })

    reporte = {
        "schema_version": "quant_desk_ia_v3.3_complete_prado_artillery",
        "timestamp_utc": ahora_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "timestamp_puebla": ahora_pue.strftime("%Y-%m-%d %H:%M:%S"),
        "session_liquidity_clock": clasificar_sesion_utc(ahora_utc),
        "account": {"login": acc.login, "currency": acc.currency, "balance": round(acc.balance, 2), "leverage": acc.leverage, "open_positions": pos_list},
        "metrology_ram": met_cal,
        "macro_sensors": sensores_out,
        "systemic_portfolio_analytics": sistemico_out,
        "core_production_assets": core_out,
    }

    guardar_bitacora(registros_csv)
    texto_json = json.dumps(reporte, indent=2)
    OUT_JSON.write_text(texto_json, encoding="utf-8")
    print(texto_json)
    mt5.shutdown()

if __name__ == "__main__":
    main()