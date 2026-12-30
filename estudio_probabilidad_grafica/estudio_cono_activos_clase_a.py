import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from motor_estrella_usdjpy import calcular_reloj_aceleracion_regimen

ACTIVOS_CLASE_A = ("GOLD", "CADJPY", "EURJPY", "CHFJPY", "GBPJPY", "USDJPY")

def evaluar_cono_vectorizado(df: pd.DataFrame, col_p: str, warmup: int = 60) -> dict:
    p = df.sort_values("date").drop_duplicates("date")[col_p].astype(float).values
    r = np.log(p[1:] / p[:-1])
    sig_ew = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).values

    r_ev = r[warmup:]
    s_ew = sig_ew[warmup - 1 : -1]
    z_ew = (r_ev + 0.5 * (s_ew ** 2)) / np.maximum(s_ew, 1e-12)

    zs = pd.Series(z_ew)
    q68_lo = zs.shift(1).rolling(1000, min_periods=100).quantile(0.16).fillna(-1.0).values
    q68_hi = zs.shift(1).rolling(1000, min_periods=100).quantile(0.84).fillna(1.0).values
    q95_lo = zs.shift(1).rolling(1000, min_periods=100).quantile(0.025).fillna(-1.96).values
    q95_hi = zs.shift(1).rolling(1000, min_periods=100).quantile(0.975).fillna(1.96).values
    q99_lo = zs.shift(1).rolling(1000, min_periods=100).quantile(0.005).fillna(-2.576).values
    q99_hi = zs.shift(1).rolling(1000, min_periods=100).quantile(0.995).fillna(2.576).values

    return {
        "n": len(r_ev),
        "cob68": float(np.mean((z_ew >= q68_lo) & (z_ew <= q68_hi))) * 100.0,
        "cob95": float(np.mean((z_ew >= q95_lo) & (z_ew <= q95_hi))) * 100.0,
        "cob99": float(np.mean((z_ew >= q99_lo) & (z_ew <= q99_hi))) * 100.0,
        "sig_actual_pct": float(sig_ew[-1]) * 100.0,
    }

def main() -> None:
    t0 = time.perf_counter()
    print("=" * 108)
    print(" AUDITORIA DEL CONO EWMA EMPIRICO EN TODOS LOS ACTIVOS ESTRELLA (CLASE A — DATOS REALES XM)")
    print("=" * 108)
    print(" Activo  | Escala | Pasos Evaluados | Cob 68% (meta 68%) | Cob 95% (meta 95%) | Cob 99% (meta 99%) | Estado Weibull H1")
    print("-" * 108)

    for sym in ACTIVOS_CLASE_A:
        df_d1 = pd.read_parquet(DATA_DIR / f"{sym}_D1.parquet")
        df_h1 = pd.read_parquet(DATA_DIR / f"{sym}_H1.parquet")
        df_m15 = pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet")

        rb = calcular_reloj_aceleracion_regimen(df_h1["close"].astype(float).values, span_ewma=60)
        estado_w = f"Edad {rb['edad_h']}h/{rb['vida_proy_h']}h (Riesgo {rb['riesgo_weibull_pct']}%)"

        for esc_nom, df_sc, w_min in [("D1", df_d1, 60), ("H1", df_h1, 120), ("M15", df_m15, 200)]:
            res = evaluar_cono_vectorizado(df_sc, "close", warmup=w_min)
            etiqueta_w = estado_w if esc_nom == "H1" else ""
            print(f" {sym:7s} | {esc_nom:6s} | {res['n']:15,d} | {res['cob68']:16.2f}% | {res['cob95']:16.2f}% | "
                  f"{res['cob99']:16.2f}% | {etiqueta_w}")
        print("-" * 108)

    print(f"[TIEMPO TOTAL AUDITORIA CLASE A EN RAM]: {(time.perf_counter() - t0)*1000:.1f} ms")

if __name__ == "__main__":
    main()
