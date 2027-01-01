import sys
import numpy as np
import pandas as pd
from scipy.stats import norm

def calcular_nivel_sigma_process(mu: float, sigma: float, lie: float, lse: float) -> dict:
    """Calcula Z_sup, Z_inf, DPMO y Nivel Sigma a largo plazo (con desplazamiento 1.5 sigma)."""
    sig = max(float(sigma), 1e-9)
    z_sup = (float(lse) - float(mu)) / sig
    z_inf = (float(mu) - float(lie)) / sig
    p_def = float((1.0 - norm.cdf(z_sup)) + norm.cdf(-z_inf))
    p_def = float(np.clip(p_def, 1e-12, 1.0 - 1e-12))
    dpmo = p_def * 1_000_000.0
    z_cp = float(norm.ppf(1.0 - p_def))
    z_lp = z_cp + 1.5
    rendimiento_pct = (1.0 - p_def) * 100.0
    return {
        "z_sup": round(z_sup, 3),
        "z_inf": round(z_inf, 3),
        "dpmo": round(dpmo, 1),
        "nivel_sigma_lp": round(z_lp, 2),
        "rendimiento_pct": round(rendimiento_pct, 4),
    }

def medir_varianza_institucional_pips(df: pd.DataFrame, point_size: float = 0.01) -> dict:
    """Mide mediana, varianza, desviacion estandar, Yang-Zhang, HAR-RV y Nivel Sigma en pips/puntos."""
    op = df["open"].astype(float).values
    hi = df["high"].astype(float).values
    lo = df["low"].astype(float).values
    cl = df["close"].astype(float).values
    pt = max(float(point_size), 1e-12)

    rangos = (hi - lo) / pt
    r_win = rangos[-60:]
    mediana_pips = float(np.median(r_win))
    media_pips = float(np.mean(r_win))
    varianza_pips = float(np.var(r_win, ddof=1))
    std_pips = float(np.std(r_win, ddof=1))

    n = len(cl[-60:])
    log_ho = np.log(np.maximum(hi[-60:] / np.maximum(op[-60:], 1e-12), 1e-12))
    log_lo = np.log(np.maximum(lo[-60:] / np.maximum(op[-60:], 1e-12), 1e-12))
    log_co = np.log(np.maximum(cl[-60:] / np.maximum(op[-60:], 1e-12), 1e-12))
    log_oc = np.log(np.maximum(op[-60:] / np.maximum(cl[-61:-1], 1e-12), 1e-12))

    sig_rs2 = float(np.mean(log_ho * (log_ho - log_co) + log_lo * (log_lo - log_co)))
    sig_o2 = float(np.var(log_oc, ddof=1))
    sig_c2 = float(np.var(log_co, ddof=1))
    k = 0.34 / (1.34 + (n + 1.0) / max(n - 1.0, 1.0))
    sig_yz = float(np.sqrt(max(sig_o2 + k * sig_c2 + (1.0 - k) * sig_rs2, 1e-12)))
    yz_pips = sig_yz * (float(cl[-1]) / pt)

    har_raw = 0.50 * float(r_win[-1]) + 0.30 * float(np.mean(r_win[-4:])) + 0.20 * float(np.mean(r_win[-24:]))
    har_forecast_pips = 0.80 * har_raw + 0.20 * mediana_pips

    lie = max(0.25 * mediana_pips, 0.0)
    lse = mediana_pips + 2.2 * std_pips
    spc = calcular_nivel_sigma_process(media_pips, std_pips, lie, lse)

    return {
        "mediana_pips": round(mediana_pips, 2),
        "media_pips": round(media_pips, 2),
        "varianza_pips2": round(varianza_pips, 2),
        "std_pips": round(std_pips, 2),
        "yang_zhang_pips": round(yz_pips, 2),
        "har_rv_forecast_pips": round(har_forecast_pips, 2),
        "six_sigma_spc": spc,
    }

def main() -> None:
    sym = sys.argv[1].replace("#", "") if len(sys.argv) > 1 else "GOLD"
    pt = 0.0001 if any(x in sym for x in ["EUR", "GBP", "AUD", "USDCHF"]) else (0.01 if "JPY" in sym or "GOLD" in sym else 1.0)
    df = pd.read_csv(f"quant_lab/data_cache/{sym}_H1.csv").iloc[-120:]
    res = medir_varianza_institucional_pips(df, point_size=pt)
    print(f"=== VOLATILIDAD & NIVEL SIGMA PIPS | {sym}# | Mediana={res['mediana_pips']} | Std={res['std_pips']} | YZ={res['yang_zhang_pips']} | HAR-RV={res['har_rv_forecast_pips']} | Sigma={res['six_sigma_spc']['nivel_sigma_lp']}s ===")

if __name__ == "__main__":
    main()