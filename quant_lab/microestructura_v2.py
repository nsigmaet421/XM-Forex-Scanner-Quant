from datetime import datetime, timezone
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ACTIVOS = ["USDJPY#", "EURJPY#", "GBPJPY#", "GOLD#", "BTCUSD#", "ETHUSD#", "EURUSD#", "AUDUSD#"]

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", ""), sym_pref.upper()):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_parkinson_ratio(df: pd.DataFrame, ventana: int = 24) -> float:
    """Compara volatilidad de rango (Parkinson) vs volatilidad cierre-a-cierre."""
    hi = df["high"].astype(float).tail(ventana)
    lo = df["low"].astype(float).tail(ventana)
    cl = df["close"].astype(float).tail(ventana + 1)
    log_hl = np.log(hi / np.maximum(lo, 1e-12))
    var_parkinson = float(np.mean(log_hl ** 2) / (4.0 * np.log(2.0)))
    r_cc = np.log(cl / cl.shift(1)).dropna()
    var_cc = float(np.var(r_cc, ddof=1))
    if var_cc <= 1e-14:
        return 1.0
    return float(np.sqrt(var_parkinson / var_cc))

def calcular_eficiencia_vela(df: pd.DataFrame, ventana: int = 12) -> float:
    """Mide cuanto del rango total (High-Low) se convierte en avance neto (|Close-Open|)."""
    sub = df.tail(ventana)
    cuerpo = (sub["close"] - sub["open"]).abs()
    rango = (sub["high"] - sub["low"]).replace(0, np.nan)
    ef = (cuerpo / rango).dropna()
    return float(ef.mean()) if not ef.empty else 0.50

def self_test_parkinson() -> tuple[bool, str]:
    """Valida en RAM que sobre un Movimiento Browniano Geometrico sin mechas anomalas VR ~ 1.0."""
    rng = np.random.default_rng(2026)
    ratios = []
    for _ in range(40):
        ticks = 100.0 * np.exp(np.cumsum(rng.normal(0.0, 0.0005, size=30 * 500))).reshape(30, 500); df_sim = pd.DataFrame({"open": ticks[:, 0], "high": np.max(ticks, axis=1), "low": np.min(ticks, axis=1), "close": ticks[:, -1]})
        ratios.append(calcular_parkinson_ratio(df_sim, ventana=24))
    media_vr = float(np.mean(ratios))
    ok = (0.85 <= media_vr <= 1.15)
    return ok, f"Kaizen Parkinson OK -> VR_GBM={media_vr:.3f} (Objetivo: 0.85-1.15)"

def main() -> None:
    ok_cal, msg_cal = self_test_parkinson()
    if not ok_cal:
        print(f"[FALLO CALIBRACION KAIZEN] {msg_cal}. Abortando.")
        return

    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar microestructura_v2.")
        return

    acc = mt5.account_info()
    if not acc:
        mt5.shutdown()
        return

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 122)
    print(f" QUANT LAB v2.1 — MICROESTRUCTURA, PARKINSON Y COLAS PESADAS | Cuenta #{acc.login}")
    print(f" {msg_cal} | {ahora_pue} Puebla")
    print("=" * 122)
    print(f" {'ACTIVO':<8} | {'VR_PARK':<8} | {'EFIC_VELA':<9} | {'KURTOSIS':<8} | {'SKEW':<6} | {'DIAGNOSTICO DE EJECUCION (STOP LOSS)'}")
    print("-" * 122)

    for a_pref in ACTIVOS:
        sym = resolver_simbolo(a_pref)
        if not sym:
            continue
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 100)
        if rh1 is None or len(rh1) < 50:
            continue

        df1h = pd.DataFrame(rh1[:-1])
        c1h = df1h["close"].astype(float)
        r1h = np.log(c1h / c1h.shift(1)).dropna()

        vr_park = calcular_parkinson_ratio(df1h, ventana=24)
        efic = calcular_eficiencia_vela(df1h, ventana=12)
        kurt = float(r1h.tail(60).kurt())  # Exceso de curtosis (>3 = colas muy pesadas)
        skew = float(r1h.tail(60).skew())

        if vr_park > 1.30 or kurt > 4.0:
            diag = "PELIGRO MECHAS/COLAS (Ampliar SL 1.5x ATR o usar Limit)"
        elif vr_park < 0.90 and efic >= 0.55:
            diag = "LIMPIO Y DIRECCIONAL (Ideal entrada a mercado/stop)"
        else:
            diag = "ESTANDAR (SL normal 1.2x ATR)"

        print(
            f" {sym:<8} | {vr_park:^8.2f} | {efic*100:6.1f}%   | {kurt:+6.2f}   | {skew:+5.2f} | {diag}"
        )

    print("=" * 122)
    mt5.shutdown()

if __name__ == "__main__":
    main()


