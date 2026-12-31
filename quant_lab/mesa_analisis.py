import csv
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT_LAB = Path(__file__).resolve().parent
CSV_BITACORA = ROOT_LAB / "historial_escaneos.csv"

ACTIVOS_CORE = ["USDJPY#", "EURJPY#", "GBPJPY#", "GOLD#", "BTCUSD#", "ETHUSD#", "EURUSD#", "AUDUSD#"]
DRIVERS_CANDIDATOS = [
    ("EURUSD", ["EURUSD#", "EURUSD"]),
    ("USDJPY", ["USDJPY#", "USDJPY"]),
    ("GOLD",   ["GOLD#", "GOLD", "XAUUSD#", "XAUUSD"]),
    ("BTCUSD", ["BTCUSD#", "BTCUSD"]),
]
PARES_HERMANOS = [
    ("BTCUSD#", "ETHUSD#"),
    ("EURJPY#", "GBPJPY#"),
    ("USDJPY#", "EURJPY#"),
    ("EURUSD#", "AUDUSD#"),
    ("GOLD#",   "AUDUSD#"),
]

def resolver_simbolo(lista_nombres: list[str]) -> str | None:
    for s in lista_nombres:
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_hurst_dfa(ts: np.ndarray, min_scale: int = 8) -> float:
    n = len(ts)
    if n < 80:
        return 0.50
    y = np.cumsum(ts - np.mean(ts))
    scales = np.unique(np.logspace(np.log10(min_scale), np.log10(n // 4), num=10).astype(int))
    flucts, valid_scales = [], []
    for s in scales:
        n_segs = n // s
        if n_segs < 2:
            continue
        x = np.arange(s)
        rms = [np.sqrt(np.mean((y[v*s:(v+1)*s] - np.polyval(np.polyfit(x, y[v*s:(v+1)*s], 1), x))**2)) for v in range(n_segs)]
        m = np.mean(rms)
        if m > 1e-12:
            flucts.append(m)
            valid_scales.append(s)
    if len(valid_scales) < 3:
        return 0.50
    return float(np.clip(np.polyfit(np.log(valid_scales), np.log(flucts), 1)[0], 0.05, 0.95))

def estimar_half_life_kendall(spread: np.ndarray) -> float:
    n = len(spread)
    lag = spread[:-1]
    curr = spread[1:]
    lag_c = lag - np.mean(lag)
    denom = np.dot(lag_c, lag_c)
    if denom <= 1e-12:
        return 999.0
    phi_ols = np.dot(lag_c, curr - np.mean(curr)) / denom
    phi_corr = (n * phi_ols + 1.0) / max(n - 3.0, 1.0)
    if phi_corr >= 0.995 or phi_corr <= 0.01:
        return 999.0
    return float(np.clip(-np.log(2.0) / np.log(phi_corr), 0.5, 999.0))

def self_test_global() -> tuple[bool, str]:
    rng = np.random.default_rng(2026)
    h_rw = float(np.mean([calcular_hurst_dfa(rng.normal(0.0, 1.0, size=300)) for _ in range(30)]))
    hls = []
    for _ in range(30):
        x = np.cumsum(rng.normal(0, 0.01, 150)) + 10.0
        eps = np.zeros(150)
        for t in range(1, 150):
            eps[t] = 0.85 * eps[t - 1] + rng.normal(0, 0.005)
        beta, alpha = np.polyfit(x, 1.5 * x + eps, 1)
        hls.append(estimar_half_life_kendall((1.5 * x + eps) - (alpha + beta * x)))
    hl_med = float(np.mean(hls))
    ok = (0.47 <= h_rw <= 0.53) and (3.5 <= hl_med <= 5.2)
    return ok, f"Kaizen RAM OK -> DFA_RW={h_rw:.3f} (0.47-0.53) | Kendall_HL={hl_med:.2f}v (Teorico 4.27v)"

def calcular_rvol_horario(df_h1: pd.DataFrame) -> float:
    if len(df_h1) < 48 or "tick_volume" not in df_h1.columns:
        return 1.0
    df = df_h1.copy()
    df["hora"] = pd.to_datetime(df["time"], unit="s").dt.hour
    hora_act = int(df["hora"].iloc[-1])
    vol_act = float(df["tick_volume"].iloc[-1])
    hist = df[df["hora"] == hora_act]["tick_volume"].iloc[:-1].tail(20)
    if len(hist) < 3:
        return 1.0
    return vol_act / max(float(hist.mean()), 1.0)

def guardar_bitacora_csv(registros: list[dict]) -> None:
    if not registros:
        return
    existe = CSV_BITACORA.exists()
    campos = list(registros[0].keys())
    with CSV_BITACORA.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        if not existe:
            w.writeheader()
        w.writerows(registros)

def main() -> None:
    ok_cal, msg_cal = self_test_global()
    if not ok_cal:
        print(f"[FALLO CALIBRACION KAIZEN] {msg_cal}. Abortando.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de iniciar la Mesa de Analisis.")
        return

    acc = mt5.account_info()
    if not acc:
        mt5.shutdown()
        return

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ahora_utc = datetime.now(timezone.utc).strftime("%H:%M UTC")

    print("=" * 126)
    print(f" MESA DE ANALISIS QUANT LAB v2.0 | Cuenta #{acc.login} ({acc.currency}) | Balance: ${acc.balance:,.2f}")
    print(f" {msg_cal} | {ahora_pue} Puebla ({ahora_utc})")
    print("=" * 126)

    print("\n[1. CONTEXTO MACRO INTER-MERCADO]")
    drivers_str = []
    for etq, cands in DRIVERS_CANDIDATOS:
        sym = resolver_simbolo(cands)
        if not sym:
            continue
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 30)
        if rh1 is not None and len(rh1) >= 25:
            c = pd.DataFrame(rh1[:-1])["close"].astype(float)
            drivers_str.append(f"{etq}: 4h={(c.iloc[-1]/c.iloc[-5]-1)*100:+.2f}% | 24h={(c.iloc[-1]/c.iloc[-25]-1)*100:+.2f}%")
    print("  " + "  ||  ".join(drivers_str))

    print("\n[2. ESCANEO INDIVIDUAL DE REGIMEN (H1 / M15)]")
    print(f" {'ACTIVO':<8} | {'PRECIO':<10} | {'PEAJE':<6} | {'HURST(DFA)':<10} | {'RVOL_H':<6} | {'AR(1)':<6} | {'z1h':<6} | {'z4h':<6} | {'LOTE 1.5%':<9} | {'ESTADO'}")
    print("-" * 126)

    riesgo_usd = acc.balance * 0.015
    registros_csv = []
    candidatos_zoom = []

    for a_pref in ACTIVOS_CORE:
        sym = resolver_simbolo([a_pref, a_pref.replace("#", "")])
        if not sym:
            continue
        rm15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 350)
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 500)
        rh4 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H4, 0, 120)
        tk = mt5.symbol_info_tick(sym)
        info = mt5.symbol_info(sym)
        if rm15 is None or rh1 is None or rh4 is None or not tk or not info:
            continue

        df15, df1h, df4h = pd.DataFrame(rm15[:-1]), pd.DataFrame(rh1[:-1]), pd.DataFrame(rh4[:-1])
        c15, c1h, c4h = df15["close"].astype(float), df1h["close"].astype(float), df4h["close"].astype(float)
        r15 = np.log(c15 / c15.shift(1)).dropna().values
        r1h = np.log(c1h / c1h.shift(1)).fillna(0.0)
        r4h = np.log(c4h / c4h.shift(1)).fillna(0.0)

        h_exp = calcular_hurst_dfa(r15[-300:], min_scale=8)
        ar1 = float(pd.Series(r15[-100:]).autocorr(lag=1))
        rvol = calcular_rvol_horario(df1h)
        z1h = float(np.log(c1h.iloc[-1] / c1h.iloc[-2]) / max(float(r1h.ewm(span=24).std().iloc[-1]), 1e-12))
        z4h = float(np.log(c4h.iloc[-1] / c4h.iloc[-2]) / max(float(r4h.ewm(span=24).std().iloc[-1]), 1e-12))

        tr1h = np.maximum(df1h["high"] - df1h["low"], np.maximum((df1h["high"] - c1h.shift(1)).abs(), (df1h["low"] - c1h.shift(1)).abs()))
        atr1h = float(tr1h.rolling(14).mean().iloc[-1])
        peaje = (float(tk.ask - tk.bid) / max(atr1h, 1e-9)) * 100.0

        sl_est = 1.2 * atr1h
        tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
        lote = 0.0
        if tick_val > 0 and info.trade_tick_size > 0 and sl_est > 0:
            raw = riesgo_usd / ((sl_est / info.trade_tick_size) * tick_val)
            paso = info.volume_step if info.volume_step > 0 else 0.01
            lote = round(max(info.volume_min, np.floor(raw / paso) * paso), 2)

        if h_exp > 0.58 and peaje < 12.0 and rvol >= 1.0:
            estado = ">>> SETUP TENDENCIA <<<"
            candidatos_zoom.append(sym)
        elif h_exp < 0.42 and abs(z1h) >= 1.8 and peaje < 12.0:
            estado = ">>> SETUP REVERSION <<<"
            candidatos_zoom.append(sym)
        else:
            estado = "RUIDO (Esperar)"

        dig = info.digits
        print(
            f" {sym:<8} | {tk.bid:<10.{dig}f} | {peaje:4.1f}%  | {h_exp:^10.2f} | "
            f"{rvol:4.2f}x  | {ar1:+5.2f}  | {z1h:+5.2f}  | {z4h:+5.2f}  | {lote:6.2f}    | {estado}"
        )

        registros_csv.append({
            "timestamp_pue": ahora_pue,
            "timestamp_utc": ahora_utc,
            "symbol": sym,
            "precio": round(float(tk.bid), dig),
            "peaje_pct": round(peaje, 2),
            "hurst_dfa": round(h_exp, 3),
            "rvol_h": round(rvol, 2),
            "ar1": round(ar1, 3),
            "z1h": round(z1h, 2),
            "z4h": round(z4h, 2),
            "estado": estado,
        })

    print("\n[3. ESCANEO DE COINTEGRACION (PARES HERMANOS H1)]")
    print(f" {'PAR (Y / X)':<18} | {'CORR':<5} | {'BETA':<6} | {'Z_SPREAD':<8} | {'HALF-LIFE':<10} | {'H_SPREAD':<8} | {'DIAGNOSTICO'}")
    print("-" * 126)

    for y_pref, x_pref in PARES_HERMANOS:
        sym_y = resolver_simbolo([y_pref, y_pref.replace("#", "")])
        sym_x = resolver_simbolo([x_pref, x_pref.replace("#", "")])
        if not sym_y or not sym_x:
            continue
        ry = mt5.copy_rates_from_pos(sym_y, mt5.TIMEFRAME_H1, 0, 130)
        rx = mt5.copy_rates_from_pos(sym_x, mt5.TIMEFRAME_H1, 0, 130)
        if ry is None or rx is None or len(ry) < 120 or len(rx) < 120:
            continue
        df_y = pd.DataFrame(ry[:-1]).set_index("time")["close"].astype(float)
        df_x = pd.DataFrame(rx[:-1]).set_index("time")["close"].astype(float)
        df_m = pd.concat([df_y, df_x], axis=1, join="inner").dropna().tail(120)
        if len(df_m) < 100:
            continue
        ly, lx = np.log(df_m.iloc[:, 0].values), np.log(df_m.iloc[:, 1].values)
        beta, alpha = np.polyfit(lx, ly, 1)
        spread = ly - (alpha + beta * lx)
        z_sp = float((spread[-1] - np.mean(spread)) / max(np.std(spread, ddof=1), 1e-12))
        hl = estimar_half_life_kendall(spread)
        h_sp = calcular_hurst_dfa(np.diff(spread), min_scale=6)
        corr = float(np.corrcoef(np.diff(ly), np.diff(lx))[0, 1])

        coint_ok = (hl <= 20.0) and (h_sp <= 0.48) and (corr >= 0.50)
        if coint_ok and abs(z_sp) >= 1.80:
            diag = f">>> DIVERGENCIA ({'SHORT '+sym_y+'/LONG '+sym_x if z_sp > 0 else 'LONG '+sym_y+'/SHORT '+sym_x}) <<<"
        elif coint_ok:
            diag = "Cointegrado (En equilibrio)"
        else:
            diag = "No estacionario"

        print(f" {sym_y+'/'+sym_x:<18} | {corr:4.2f}  | {beta:5.3f}  | {z_sp:+6.2f}   | {hl:5.1f} hrs  | {h_sp:^8.2f} | {diag}")

    guardar_bitacora_csv(registros_csv)
    print("=" * 126)
    print(f"[BITACORA] {len(registros_csv)} registros guardados en -> {CSV_BITACORA.name}")
    if candidatos_zoom:
        print(f"[ACCION SUGERIDA] Corre zoom profundo sobre: {', '.join(candidatos_zoom)}")
    else:
        print("[VEREDICTO MESA] Mercado en equilibrio/ruido. Sin setups activos en este corte.")
    mt5.shutdown()

if __name__ == "__main__":
    main()
