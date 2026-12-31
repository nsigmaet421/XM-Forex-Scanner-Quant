from datetime import datetime
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

PARES_HERMANOS = [
    ("BTCUSD#", "ETHUSD#", "Cripto Majors"),
    ("EURJPY#", "GBPJPY#", "Cruces Yen Europa"),
    ("USDJPY#", "EURJPY#", "Yen vs Euro-Yen"),
    ("EURUSD#", "AUDUSD#", "Dolar vs Comodities"),
    ("GOLD#",   "AUDUSD#", "Oro vs Dolar Australiano"),
]

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", ""), sym_pref.upper()):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_hurst_dfa(ts: np.ndarray) -> float:
    n = len(ts)
    if n < 80:
        return 0.50
    y = np.cumsum(ts - np.mean(ts))
    scales = np.unique(np.logspace(np.log10(6), np.log10(n // 4), num=8).astype(int))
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
    """Calcula Half-Life con correccion de sesgo de muestra finita de Kendall."""
    n = len(spread)
    lag = spread[:-1]
    curr = spread[1:]
    lag_c = lag - np.mean(lag)
    denom = np.dot(lag_c, lag_c)
    if denom <= 1e-12:
        return 999.0
    phi_ols = np.dot(lag_c, curr - np.mean(curr)) / denom
    # Correccion analitica de Kendall para procesos AR(1) en muestras cortas
    phi_corr = (n * phi_ols + 1.0) / max(n - 3.0, 1.0)
    if phi_corr >= 0.995 or phi_corr <= 0.01:
        return 999.0
    hl = -np.log(2.0) / np.log(phi_corr)
    return float(np.clip(hl, 0.5, 999.0))

def analizar_par_cointegrado(log_y: np.ndarray, log_x: np.ndarray) -> dict:
    beta, alpha = np.polyfit(log_x, log_y, 1)
    spread = log_y - (alpha + beta * log_x)
    z_spread = float((spread[-1] - np.mean(spread)) / max(np.std(spread, ddof=1), 1e-12))
    hl_velas = estimar_half_life_kendall(spread)
    h_spread = calcular_hurst_dfa(np.diff(spread))
    corr = float(np.corrcoef(np.diff(log_y), np.diff(log_x))[0, 1])
    return {
        "beta": round(float(beta), 3),
        "z_spread": round(z_spread, 2),
        "half_life": round(hl_velas, 1),
        "h_spread": round(h_spread, 2),
        "corr": round(corr, 2),
    }

def self_test_kaizen_coint() -> tuple[bool, str]:
    """Valida en RAM sobre 30 simulaciones AR(1) (phi=0.85 -> HL teorico = 4.27v)."""
    rng = np.random.default_rng(777)
    hls, hs = [], []
    for _ in range(30):
        n = 150
        x = np.cumsum(rng.normal(0, 0.01, n)) + 10.0
        eps = np.zeros(n)
        for t in range(1, n):
            eps[t] = 0.85 * eps[t - 1] + rng.normal(0, 0.005)
        res = analizar_par_cointegrado(1.5 * x + eps, x)
        hls.append(res["half_life"])
        hs.append(res["h_spread"])
    hl_med = float(np.mean(hls))
    h_med = float(np.mean(hs))
    ok = (3.5 <= hl_med <= 5.2) and (h_med <= 0.48)
    return ok, f"Calibracion Kendall (30 sims): HL_medio={hl_med:.2f}v (Teorico=4.27v) | H_spread={h_med:.2f}"

def main() -> None:
    ok_cal, msg_cal = self_test_kaizen_coint()
    if not ok_cal:
        print(f"[FALLO CALIBRACION KAIZEN] {msg_cal}. Abortando.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar el modulo.")
        return

    acc = mt5.account_info()
    if not acc:
        mt5.shutdown()
        return

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 122)
    print(f" QUANT LAB — COINTEGRACION ESTADISTICA CALIBRADA (H1 - 120v) | Balance: ${acc.balance:,.2f} {acc.currency}")
    print(f" {msg_cal} | {ahora_pue} Puebla")
    print("=" * 122)
    print(f" {'PAR (Y / X)':<18} | {'CORR':<5} | {'BETA':<6} | {'Z_SPREAD':<8} | {'HALF-LIFE':<10} | {'H_SPREAD':<8} | {'DIAGNOSTICO ECONOMETRICO'}")
    print("-" * 122)

    for y_pref, x_pref, _ in PARES_HERMANOS:
        sym_y = resolver_simbolo(y_pref)
        sym_x = resolver_simbolo(x_pref)
        if not sym_y or not sym_x:
            continue

        ry = mt5.copy_rates_from_pos(sym_y, mt5.TIMEFRAME_H1, 0, 130)
        rx = mt5.copy_rates_from_pos(sym_x, mt5.TIMEFRAME_H1, 0, 130)
        if ry is None or rx is None or len(ry) < 120 or len(rx) < 120:
            continue

        df_y = pd.DataFrame(ry[:-1]).set_index("time")["close"].astype(float)
        df_x = pd.DataFrame(rx[:-1]).set_index("time")["close"].astype(float)
        df_m = pd.concat([df_y, df_x], axis=1, join="inner").dropna().tail(120)
        df_m.columns = ["y", "x"]

        if len(df_m) < 100:
            continue

        res = analizar_par_cointegrado(np.log(df_m["y"].values), np.log(df_m["x"].values))

        coint_valida = (res["half_life"] <= 20.0) and (res["h_spread"] <= 0.48) and (res["corr"] >= 0.50)
        if coint_valida and abs(res["z_spread"]) >= 1.80:
            accion = f"LONG {sym_x} / SHORT {sym_y}" if res["z_spread"] > 0 else f"LONG {sym_y} / SHORT {sym_x}"
            diag = f">>> DIVERGENCIA ({accion}) <<<"
        elif coint_valida:
            diag = "Cointegrado (En equilibrio, esperar |Z|>1.8)"
        else:
            diag = "No estacionario (Riesgo de ruptura de par)"

        par_lbl = f"{sym_y}/{sym_x}"
        print(
            f" {par_lbl:<18} | {res['corr']:4.2f}  | {res['beta']:5.3f}  | {res['z_spread']:+6.2f}   | "
            f"{res['half_life']:5.1f} hrs  | {res['h_spread']:^8.2f} | {diag}"
        )

    print("=" * 122)
    mt5.shutdown()

if __name__ == "__main__":
    main()
