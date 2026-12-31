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
        solapes = np.sum((t_inicio <= t_fin[i]) & (t_fin >= t_inicio[i]))
        u_bars[i] = 1.0 / max(float(solapes), 1.0)
    return u_bars

def gate_concurrencia_vivo(ts_nueva_senal: int, ts_activas: list[int], ventana_seg: int = 10800) -> dict:
    """Filtro Poka-Yoke en tiempo real: descarta senal si u_i <= 0.5 (solapamiento redundante)."""
    activos_solapados = sum(1 for t0 in ts_activas if abs(ts_nueva_senal - t0) < ventana_seg)
    u_i = 1.0 / (1.0 + activos_solapados)
    autorizada = u_i > 0.5
    return {
        "u_i": round(u_i, 3),
        "autorizada": autorizada,
        "accion": "EJECUTAR (Peso=1.0)" if autorizada else "DESCARTAR_SENAL (Ruido Redundante u_i<=0.5)",
    }

def purged_embargo_split(n_muestras: int, train_ratio: float = 0.70, embargo_bars: int = 3) -> tuple[np.ndarray, np.ndarray]:
    """Separa Train y Test aplicando Purga y Embargo Temporal (AFML Cap. 7)."""
    corte = int(n_muestras * train_ratio)
    train_idx = np.arange(0, max(corte - embargo_bars, 1))
    test_idx = np.arange(min(corte + embargo_bars, n_muestras), n_muestras)
    return train_idx, test_idx

def main() -> None:
    u_test = calcular_unicidad_muestras(np.array([0, 10, 10, 100]), np.array([5, 30, 30, 110]))
    g_ok = gate_concurrencia_vivo(20000, [1000], ventana_seg=10800)
    g_veto = gate_concurrencia_vivo(2000, [1000], ventana_seg=10800)
    tr_i, te_i = purged_embargo_split(100, 0.70, embargo_bars=3)
    if not (abs(u_test[0] - 1.0) < 1e-6 and g_ok["autorizada"] and not g_veto["autorizada"] and (te_i[0] - tr_i[-1]) == 7):
        print("[FALLO METROLOGIA RAM]")
        return
    print("[METROLOGIA RAM: PASS] Uniqueness AFML4 + Gate Concurrencia (u_i>0.5) + Embargo Temporal (3 barras).\n")

    if not CSV_BIT.exists():
        return
    df = pd.read_csv(CSV_BIT)
    pesos = []
    for sym, grp in df.groupby("symbol"):
        t0 = pd.to_datetime(grp["timestamp_utc"], utc=True).astype("int64").values // 10**9
        u = calcular_unicidad_muestras(t0, t0 + 14400)
        pesos.extend(list(zip(grp.index, u)))
    pesos.sort(key=lambda x: x[0])
    u_all = np.array([p[1] for p in pesos])
    print(f"Bitacora ML: {len(df)} fotos | Muestras efectivas independientes: {u_all.sum():.2f} (Unicidad media={u_all.mean()*100:.1f}%)")

if __name__ == "__main__":
    main()