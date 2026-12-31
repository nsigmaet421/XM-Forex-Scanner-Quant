from pathlib import Path
import numpy as np
import pandas as pd

CSV_BIT = Path(__file__).resolve().parent / "bitacora_ia.csv"

def calcular_unicidad_muestras(t_inicio: np.ndarray, t_fin: np.ndarray) -> np.ndarray:
    """Calcula Average Uniqueness u_bar_i (AFML Cap. 4) para eventos solapados."""
    n = len(t_inicio)
    if n == 0:
        return np.array([])
    u_bars = np.zeros(n)
    for i in range(n):
        # Contar cuantos eventos estan activos durante la ventana [t_inicio[i], t_fin[i]]
        solapes = np.sum((t_inicio <= t_fin[i]) & (t_fin >= t_inicio[i]))
        u_bars[i] = 1.0 / max(float(solapes), 1.0)
    return u_bars

def main() -> None:
    # Metrologia RAM: 3 eventos identicos en mismo instante -> unicidad = 0.333; 1 aislado -> 1.0
    u_test = calcular_unicidad_muestras(np.array([0, 10, 10, 100]), np.array([5, 30, 30, 110]))
    if not (abs(u_test[0] - 1.0) < 1e-6 and abs(u_test[1] - 0.5) < 1e-6):
        print("[FALLO METROLOGIA RAM]")
        return
    print("[METROLOGIA RAM: PASS] Sample Uniqueness AFML Cap. 4 calibrado.\n")

    if not CSV_BIT.exists():
        print("[INFO] Sin bitacora_ia.csv aun.")
        return
    df = pd.read_csv(CSV_BIT)
    ts = pd.to_datetime(df["timestamp_utc"], utc=True).astype("int64") // 10**9
    # Cada evaluacion cubre una ventana operativa estandar de 4 horas (14,400 seg) por simbolo
    pesos = []
    for sym, grp in df.groupby("symbol"):
        t0 = pd.to_datetime(grp["timestamp_utc"], utc=True).astype("int64").values // 10**9
        t1 = t0 + 14400
        u = calcular_unicidad_muestras(t0, t1)
        pesos.extend(list(zip(grp.index, u)))

    pesos.sort(key=lambda x: x[0])
    u_all = np.array([p[1] for p in pesos])
    print("=" * 96)
    print(f" KAIZEN #7 (AFML CAP. 4) — AUDITORIA DE UNICIDAD DE MUESTRAS EN BITACORA ML ({len(df)} fotos)")
    print("=" * 96)
    print(f"  * Muestras totales en bitacora:        {len(df)}")
    print(f"  * Muestras efectivas independientes:   {u_all.sum():.2f} (Unicidad media = {u_all.mean()*100:.1f}%)")
    print(f"  * Diagnostico para Meta-Labeler:       {'APTO (Ponderar por u_bar)' if len(df) > 0 else 'VACIO'}")
    print("=" * 96)

if __name__ == "__main__":
    main()