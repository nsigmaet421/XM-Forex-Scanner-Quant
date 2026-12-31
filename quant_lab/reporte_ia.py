import csv
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT_LAB = Path(__file__).resolve().parent
OUT_JSON = ROOT_LAB / "reporte_ia.json"
CSV_BITACORA = ROOT_LAB / "bitacora_ia.csv"

ACTIVOS_CORE = ["GOLD#", "BTCUSD#"]
SENSORES_MACRO = [
    ("EURUSD", ["EURUSD#", "EURUSD"]),
    ("USDJPY", ["USDJPY#", "USDJPY"]),
    ("ETHUSD", ["ETHUSD#", "ETHUSD"]),
    ("GOLD",   ["GOLD#", "GOLD", "XAUUSD#", "XAUUSD"]),
    ("BTCUSD", ["BTCUSD#", "BTCUSD"]),
]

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
    delta_ratio = (buy_v - sell_v) / tot_v

    return {
        "vwap_daily": round(v_act, digits),
        "z_vwap": round(float(z_vwap), 2),
        "band_2sigma": [round(v_act - 2.0 * s_act, digits), round(v_act + 2.0 * s_act, digits)],
        "order_flow_delta": round(float(delta_ratio), 3),
        "buy_pressure_pct": round((buy_v / tot_v) * 100.0, 1),
    }

def calcular_poc_y_absorcion_m5(df_m5: pd.DataFrame, digits: int) -> dict:
    """Calcula el Point of Control (POC) de 6h (72 velas M5) y la absorcion institucional reciente (ultimas 8 velas M5)."""
    sub_6h = df_m5.tail(72).copy()
    cl_6h = sub_6h["close"].astype(float)
    vol_6h = sub_6h["tick_volume"].astype(float)

    if cl_6h.max() > cl_6h.min():
        bins = pd.cut(cl_6h, bins=12)
        poc_interval = vol_6h.groupby(bins, observed=False).sum().idxmax()
        poc_low, poc_high = float(poc_interval.left), float(poc_interval.right)
    else:
        poc_low = poc_high = float(cl_6h.iloc[-1])

    # Absorcion en ultimas 8 velas M5 (40 minutos)
    rec = df_m5.tail(8).copy()
    op = rec["open"].astype(float)
    hi = rec["high"].astype(float)
    lo = rec["low"].astype(float)
    cl = rec["close"].astype(float)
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

def simular_cono_mc(p0: float, sig_dir: int, z_pool: np.ndarray, sig_act: float, sl_d: float) -> dict:
    rng = np.random.default_rng(42)
    z_clean = z_pool[~np.isnan(z_pool)]
    shocks = rng.choice(z_clean, size=(3000, 32), replace=True) * sig_act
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

    # Test sintetico M5: mecha inferior 75% (open=103, high=104, low=100, close=104)
    df_m5_t = pd.DataFrame({"open": [103.0], "high": [104.0], "low": [100.0], "close": [104.0], "tick_volume": [500.0]})
    m5_res = calcular_poc_y_absorcion_m5(df_m5_t, 2)

    ok = (
        (0.47 <= h_rw <= 0.53)
        and (0.85 <= vr_gbm <= 1.15)
        and (abs(vw_res["vwap_daily"] - 101.0) < 1e-4)
        and (abs(m5_res["m5_lower_wick_max_pct"] - 75.0) < 1e-4)
    )
    return ok, {
        "dfa_rw_mean": round(h_rw, 3),
        "parkinson_gbm_mean": round(vr_gbm, 3),
        "vwap_calib": vw_res["vwap_daily"],
        "m5_wick_calib": m5_res["m5_lower_wick_max_pct"],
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

    core_out = {}
    registros_csv = []
    riesgo_usd = acc.balance * 0.015

    for a_pref in ACTIVOS_CORE:
        cands = [a_pref, a_pref.replace("#", "")]
        sym, rm5 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_M5, dias_atras=3, n_fallback=150)
        _, rm15 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_M15, dias_atras=10, n_fallback=500)
        _, rh1 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_H1, dias_atras=35, n_fallback=500)
        _, rh4 = sincronizar_y_obtener_velas(cands, mt5.TIMEFRAME_H4, dias_atras=45, n_fallback=150)

        if not sym or rm5 is None or rm15 is None or rh1 is None or rh4 is None:
            continue

        tk = mt5.symbol_info_tick(sym)
        info = mt5.symbol_info(sym)
        if not tk or not info:
            continue

        df5, df15, df1h, df4h = pd.DataFrame(rm5[:-1]), pd.DataFrame(rm15[:-1]), pd.DataFrame(rh1[:-1]), pd.DataFrame(rh4[:-1])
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
        vr_park, efic = calcular_parkinson(df1h, 24)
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

        mc_long = simular_cono_mc(float(tk.ask), 1, z_pool, sig_act, sl_d)
        mc_short = simular_cono_mc(float(tk.bid), -1, z_pool, sig_act, sl_d)

        regimen = "TRENDING" if h_dfa > 0.58 else ("MEAN_REVERTING" if h_dfa < 0.42 else "RANDOM_WALK")

        core_out[sym] = {
            "status": "OK" if peaje < 12.0 else "HIGH_SPREAD_TOLL",
            "sync_lag_min": round(antig_h * 60.0, 1),
            "price": {"bid": round(float(tk.bid), info.digits), "ask": round(float(tk.ask), info.digits), "peaje_atr_pct": round(peaje, 1)},
            "regime": {"hurst_dfa1": round(h_dfa, 3), "type": regimen, "ar1": round(ar1, 3), "rvol_hour": round(rvol, 2), "z1h": round(z1h, 2), "z4h": round(z4h, 2)},
            "liquidity_vwap": liq_data,
            "volume_profile_m5": poc_m5_data,
            "microstructure": {"vr_parkinson": round(vr_park, 2), "body_efficiency": round(efic, 2), "kurtosis": round(kurt, 2), "skew": round(skew, 2), "sl_mult": mult_sl},
            "sizing_1_5pct": {"sl_dist": sl_d, "lot": lote},
            "monte_carlo_cone": {"LONG": mc_long, "SHORT": mc_short},
        }

        registros_csv.append({
            "timestamp_utc": ahora_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "symbol": sym,
            "bid": round(float(tk.bid), info.digits),
            "hurst_dfa1": round(h_dfa, 3),
            "rvol": round(rvol, 2),
            "z_vwap": liq_data["z_vwap"],
            "flow_delta": liq_data["order_flow_delta"],
            "ev_long_2r": mc_long["ev_2r"],
            "ev_short_2r": mc_short["ev_2r"],
        })

    reporte = {
        "schema_version": "quant_desk_ia_v2.2_poc_m5",
        "timestamp_utc": ahora_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "timestamp_puebla": ahora_pue.strftime("%Y-%m-%d %H:%M:%S"),
        "account": {"login": acc.login, "currency": acc.currency, "balance": round(acc.balance, 2), "leverage": acc.leverage, "open_positions": pos_list},
        "metrology_ram": met_cal,
        "macro_sensors": sensores_out,
        "core_production_assets": core_out,
    }

    guardar_bitacora(registros_csv)
    texto_json = json.dumps(reporte, indent=2)
    OUT_JSON.write_text(texto_json, encoding="utf-8")
    print(texto_json)
    mt5.shutdown()

if __name__ == "__main__":
    main()
