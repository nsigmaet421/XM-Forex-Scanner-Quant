import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
CSV_55 = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"
PARQUET_H1 = ROOT / "data" / "portafolio_7_activos" / "USDJPY_H1.parquet"

def correr_estudio_vectorizado(nombre: str, df: pd.DataFrame, col_precio: str, factor_anual: float, warmup: int = 60) -> None:
    """Evalua paso a paso (dia a dia o hora a hora) de forma 100% vectorizada y causal."""
    t0 = time.perf_counter()
    df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)
    p = df[col_precio].astype(float).values
    fechas = df["date"].values

    r = np.log(p[1:] / p[:-1])
    fechas_r = fechas[1:]
    n = len(r)

    # 1. Estadisticos expansivos exactos hasta t-1 (sin mirar el futuro)
    idx = np.arange(1, n + 1, dtype=float)
    csum = np.cumsum(r)
    csum2 = np.cumsum(r ** 2)

    mean_exp = csum[:-1] / idx[:-1]
    var_exp = (csum2[:-1] - (csum[:-1] ** 2) / idx[:-1]) / np.maximum(idx[:-1] - 1.0, 1.0)
    std_exp = np.sqrt(np.maximum(var_exp, 1e-16))

    # 2. Volatilidad EWMA causal hasta t-1 (span=60)
    sig_ewma_full = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).values
    std_ew = sig_ewma_full[:-1]

    # Recortar desde warmup
    r_eval = r[warmup:]
    f_eval = fechas_r[warmup:]
    m_exp = mean_exp[warmup - 1 :]
    s_exp = std_exp[warmup - 1 :]
    s_ew = std_ew[warmup - 1 :]

    # Z-scores realizados paso a paso (1 dia o 1 hora adelante)
    drift_exp = m_exp - 0.5 * (s_exp ** 2)
    z_exp = (r_eval - drift_exp) / np.maximum(s_exp, 1e-12)

    drift_ew = -0.5 * (s_ew ** 2)
    z_ew = (r_eval - drift_ew) / np.maximum(s_ew, 1e-12)

    # Cuantiles empiricos walk-forward (usando ventana causal de 1,000 pasos previos)
    z_series = pd.Series(z_ew)
    q68_lo = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.16).fillna(-1.0).values
    q68_hi = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.84).fillna(1.0).values
    q95_lo = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.025).fillna(-1.96).values
    q95_hi = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.975).fillna(1.96).values
    q99_lo = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.005).fillna(-2.576).values
    q99_hi = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.995).fillna(2.576).values

    ok68_emp = (z_ew >= q68_lo) & (z_ew <= q68_hi)
    ok95_emp = (z_ew >= q95_lo) & (z_ew <= q95_hi)
    ok99_emp = (z_ew >= q99_lo) & (z_ew <= q99_hi)

    dt_ms = (time.perf_counter() - t0) * 1000.0
    total = len(r_eval)

    print("=" * 102)
    print(f" ESTUDIO EXTREMO VECTORIZADO: {nombre} | Pasos evaluados: {total:,d} | Tiempo: {dt_ms:.1f} ms")
    print("=" * 102)
    print(" Metodo                      | Cob 68% (meta 68%) | Cob 95% (meta 95%) | Cob 99% (meta 99%) | Rupturas |z|>1.96")
    print("-" * 102)
    for m_nom, z_arr in [("1. GBM Expansivo Clasico", z_exp), ("2. Cono EWMA Dinamico", z_ew)]:
        c68 = float(np.mean(np.abs(z_arr) <= 1.000)) * 100.0
        c95 = float(np.mean(np.abs(z_arr) <= 1.960)) * 100.0
        c99 = float(np.mean(np.abs(z_arr) <= 2.576)) * 100.0
        rup = int(np.sum(np.abs(z_arr) > 1.960))
        print(f" {m_nom:27s} | {c68:16.2f}% | {c95:16.2f}% | {c99:16.2f}% | {rup:6d} ({rup/total*100:4.2f}%)")

    rup_emp = int(np.sum(~ok95_emp))
    print(f" {'3. EWMA + Cuantil Empirico':27s} | {np.mean(ok68_emp)*100:16.2f}% | {np.mean(ok95_emp)*100:16.2f}% | "
          f"{np.mean(ok99_emp)*100:16.2f}% | {rup_emp:6d} ({rup_emp/total*100:4.2f}%)")

    # Top 8 eventos mas extremos de toda la historia
    top_idx = np.argsort(np.abs(z_ew))[::-1][:8]
    print("\n Top 8 eventos individuales mas extremos (|z* EWMA|):")
    for k in top_idx:
        ts_str = str(pd.Timestamp(f_eval[k]))[:16]
        print(f"   {ts_str} | Retorno={r_eval[k]*100:+6.2f}% | Vol_EWMA={s_ew[k]*100:5.3f}% | z*={z_ew[k]:+6.2f}")
    print("=" * 102 + "\n")

if __name__ == "__main__":
    if CSV_55.exists():
        df_d = pd.read_csv(CSV_55)
        df_d["date"] = pd.to_datetime(df_d["date"])
        correr_estudio_vectorizado("USD/JPY DIA POR DIA (1971-01-04 -> 2026-12-09)", df_d, "price", 252.0, warmup=60)

    if PARQUET_H1.exists():
        df_h = pd.read_parquet(PARQUET_H1)
        correr_estudio_vectorizado("USD/JPY HORA POR HORA (XM REAL 1H)", df_h, "close", 6048.0, warmup=120)
