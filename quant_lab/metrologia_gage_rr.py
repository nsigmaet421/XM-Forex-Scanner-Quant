import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np
from quant_lab.reporte_ia import calcular_hurst_dfa
from quant_lab.entropia_shannon import calcular_lempel_ziv

def auditar_instrumentos_gage_rr(n_trials: int = 300, seed: int = 2027) -> dict:
    """Audita repetibilidad, sesgo, PPM de error y Cpk de los calibradores de la planta."""
    rng = np.random.default_rng(seed)
    h_rw, h_tr, lz_ord, lz_rnd = [], [], [], []
    for _ in range(n_trials):
        rw = rng.normal(0, 1, 400)
        h_rw.append(calcular_hurst_dfa(rw))

        tr = np.zeros(400)
        eps = rng.normal(0, 1, 400)
        for t in range(1, 400):
            tr[t] = 0.35 * tr[t - 1] + eps[t]
        h_tr.append(calcular_hurst_dfa(tr))

        b = np.zeros(200, dtype=int)
        for t in range(1, 200):
            b[t] = b[t - 1] if rng.random() < 0.75 else 1 - b[t - 1]
        lz_ord.append(calcular_lempel_ziv(b))
        lz_rnd.append(calcular_lempel_ziv(rng.integers(0, 2, size=200)))

    h_rw, h_tr = np.array(h_rw), np.array(h_tr)
    lz_ord, lz_rnd = np.array(lz_ord), np.array(lz_rnd)
    cpk_h = float(min((0.60 - h_rw.mean()) / max(3 * h_rw.std(), 1e-9), (h_rw.mean() - 0.40) / max(3 * h_rw.std(), 1e-9)))
    ppm_lz = float((lz_ord >= 0.85).mean() * 1_000_000)
    return {
        "hurst_n400_mean_rw": round(float(h_rw.mean()), 4),
        "hurst_n400_std": round(float(h_rw.std()), 4),
        "hurst_cpk": round(cpk_h, 2),
        "lz_n200_orden_mean": round(float(lz_ord.mean()), 3),
        "lz_n200_ruido_mean": round(float(lz_rnd.mean()), 3),
        "lz_n200_ppm_error": round(ppm_lz, 0),
        "status": "PASS" if (cpk_h >= 0.45 and ppm_lz <= 5000) else "WARN",
    }

if __name__ == "__main__":
    res = auditar_instrumentos_gage_rr()
    print("=" * 98)
    print(f" AUDITORIA GAGE R&R (NIVEL 2: METROLOGIA DE INSTRUMENTOS) | STATUS: {res['status']}")
    print("=" * 98)
    for k, v in res.items():
        print(f"  * {k:<24}: {v}")
    print("=" * 98)