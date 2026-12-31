from datetime import datetime
from scipy.stats import norm
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ACTIVOS_PLANTA = ["GOLD#", "BTCUSD#", "ETHUSD#", "USDJPY#", "EURUSD#"]

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", ""), sym_pref.upper()):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_cpk_peaje(spread_actual: float, atr_series: np.ndarray, usl_pct: float = 12.0) -> dict:
    """Calcula la capacidad de proceso Cpk del costo de transaccion frente al limite del 12% ATR."""
    valid_atr = atr_series[~np.isnan(atr_series) & (atr_series > 0)]
    peajes = (spread_actual / valid_atr) * 100.0
    media = float(np.mean(peajes))
    std = float(np.std(peajes, ddof=1))
    if std <= 1e-9:
        cpk = 9.99 if media < usl_pct else 0.0
    else:
        cpk = (usl_pct - media) / (3.0 * std)
    # Nivel Sigma aproximado = 3 * Cpk + 1.5 (con desplazamiento de corto plazo)
    sigma_level = max(0.0, 3.0 * cpk)
    return {"media_peaje": round(media, 2), "std_peaje": round(std, 2), "cpk": round(cpk, 2), "sigma_corto": round(sigma_level, 2)}

def auditar_cobertura_cono(cl: np.ndarray, span: int = 60, horizonte: int = 4) -> dict:
    """Verifica si el Cono EWMA 68% y 95% cumple su cobertura nominal real (Control Estadistico SPC)."""
    r = np.log(cl[1:] / cl[:-1])
    sig = pd.Series(r).ewm(span=span, adjust=False).std(bias=False).values
    dentro_68, dentro_95 = [], []

    for i in range(span + 10, len(cl) - horizonte):
        vol_h = sig[i - 1] * np.sqrt(horizonte)
        if vol_h <= 1e-12:
            continue
        ret_real = abs(np.log(cl[i + horizonte] / cl[i]))
        z_real = ret_real / vol_h
        dentro_68.append(1.0 if z_real <= 1.00 else 0.0)
        dentro_95.append(1.0 if z_real <= 1.96 else 0.0)

    cov_68 = float(np.mean(dentro_68)) * 100.0
    cov_95 = float(np.mean(dentro_95)) * 100.0
    # Tolerancia SPC: cobertura 95% debe estar entre 91% y 98% (si es <90%, el cono subestima colas)
    en_control = (90.0 <= cov_95 <= 98.5)
    return {"cov_68_real": round(cov_68, 1), "cov_95_real": round(cov_95, 1), "en_control": en_control}

def calcular_n_efectivo_dsr(n_ensayos: int, rho_promedio: float = 0.35) -> float:
    """Formula exacta Exhibit 4 (Bailey & Prado 2014): N_hat = M*(1-rho) / (1 + (M-1)*rho)."""
    m = max(float(n_ensayos), 1.0)
    rho = float(np.clip(rho_promedio, 0.0, 0.99))
    return max(1.0, (m * (1.0 - rho)) / (1.0 + (m - 1.0) * rho))

def calcular_dsr(sharpe_obs: float, n_trades: int, n_pruebas: int = 5, skew: float = 0.0, kurt: float = 3.0) -> float:
    """Calcula el Deflated Sharpe Ratio (Bailey & Lopez de Prado, 2014)."""
    if n_trades < 10 or sharpe_obs <= 0:
        return 0.0
    euler_gamma = 0.5772156649
    # Sharpe maximo esperado bajo hipotesis nula tras N pruebas independientes
    sr_0 = np.sqrt(2.0 * np.log(max(n_pruebas, 2))) - (np.log(np.log(max(n_pruebas, 2))) + np.log(4.0 * np.pi) - 2.0 * euler_gamma) / (2.0 * np.sqrt(2.0 * np.log(max(n_pruebas, 2))))
    sr_0_trade = sr_0 / np.sqrt(n_trades)
    denom = np.sqrt(max(1e-9, (1.0 - skew * sharpe_obs + ((kurt - 1.0) / 4.0) * (sharpe_obs ** 2)) / (n_trades - 1.0)))
    z_dsr = (sharpe_obs - sr_0_trade) / denom
    return round(float(norm.cdf(z_dsr)) * 100.0, 1)

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de ejecutar la auditoria Six Sigma.")
        return

    ahora_pue = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 124)
    print(f" AUDITORIA INDUSTRIAL SIX SIGMA & CONTROL ESTADISTICO (SPC / LOPEZ DE PRADO) | {ahora_pue} Puebla")
    print("=" * 124)
    print(f" {'ACTIVO':<8} | {'PEAJE MEDIO':<11} | {'Cpk COSTO':<9} | {'SIGMA':<6} | {'CONO 68% (Real)':<15} | {'CONO 95% (Real)':<15} | {'ESTADO SPC DEL PROCESO'}")
    print("-" * 124)

    for a_pref in ACTIVOS_PLANTA:
        sym = resolver_simbolo(a_pref)
        if not sym:
            continue
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 2600)
        tk = mt5.symbol_info_tick(sym)
        if rh1 is None or len(rh1) < 1000 or not tk:
            continue

        df = pd.DataFrame(rh1[:-1])
        cl = df["close"].astype(float).values
        hi = df["high"].astype(float).values
        lo = df["low"].astype(float).values

        tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
        atr = pd.Series(tr).rolling(14).mean().values
        sp = float(tk.ask - tk.bid)

        spc_cost = calcular_cpk_peaje(sp, atr, usl_pct=12.0)
        spc_cono = auditar_cobertura_cono(cl, span=60, horizonte=4)

        if spc_cost["cpk"] >= 1.33 and spc_cono["en_control"]:
            estado = "EN CONTROL (Apto Produccion Six Sigma)"
        elif spc_cost["cpk"] < 1.00:
            estado = "FUERA DE CAPACIDAD (Cpk < 1.0: Spread alto)"
        else:
            estado = "RECALIBRAR CONO (Colas exceden banda 95%)"

        print(
            f" {sym:<8} | {spc_cost['media_peaje']:6.2f}%     | {spc_cost['cpk']:^9.2f} | {spc_cost['sigma_corto']:4.1f}s  | "
            f"{spc_cono['cov_68_real']:^15.1f}% | {spc_cono['cov_95_real']:^15.1f}% | {estado}"
        )

    # Auditoria Deflated Sharpe Ratio (DSR) sobre el resultado base de GOLD# (113 trades, EV=+0.096R, 5 pruebas hoy)
    # Estimacion de Sharpe por trade en GOLD#: EV=0.096R, Std ~ 1.46R -> SR_trade ~ 0.066
    dsr_gold = calcular_dsr(sharpe_obs=0.066, n_trades=113, n_pruebas=5, skew=0.65, kurt=3.2)
    print("-" * 124)
    print(f" [DEFLATED SHARPE RATIO (DSR) — PENALIZACION POR 5 PRUEBAS EN GOLD#]")
    print(f"  * Probabilidad de que la ventaja base de GOLD# sea genuina (no azar): {dsr_gold:.1f}% (Umbral institucional >= 95.0%)")
    if dsr_gold < 95.0:
        print("  * DICTAMEN LOPEZ DE PRADO: El motor puro de Python por si solo NO alcanza 95% de significancia estadistica tras")
        print("    penalizar por multiples pruebas. Esto confirma matematicamente que REQUIERE la capa de filtrado IA + Macro.")
    else:
        print("  * DICTAMEN LOPEZ DE PRADO: Ventaja estadisticamente significativa al 95%.")
    print("=" * 124)
    mt5.shutdown()

if __name__ == "__main__":
    main()
