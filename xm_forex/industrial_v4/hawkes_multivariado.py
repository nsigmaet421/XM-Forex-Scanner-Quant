"""
LADRILLO 3 (PRODUCCION REAL): PROCESO DE HAWKES MULTIVARIADO 3x3 (MLE CONJUNTO OGATA)
-------------------------------------------------------------------------------------
Estima conjuntamente el vector base mu (3), la matriz completa de contagio cruzado
alpha_ij (3x3) y el decaimiento beta mediante Maxima Verosimilitud exacta (L-BFGS-B)
sobre eventos ordenados de los 3 pares JPY, con persistencia JSON en disco.
"""
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
import math
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import numpy as np
from scipy.optimize import minimize

@dataclass
class CalibracionHawkes3x3:
    fecha_utc: str
    activos: List[str]
    mu: List[float]
    alpha: List[List[float]]
    beta: float
    radio_espectral: float
    total_eventos: int

@dataclass
class EstadoHawkesMultivariado:
    simbolo: str
    intensidad_lambda: float
    ratio_excitacion: float
    radio_espectral: float
    factor_amortiguacion: float
    bloqueo_cascada: bool

class MotorHawkesMultivariado:
    """Proceso puntual multivariado 3x3 con estimacion MLE conjunta y persistencia."""

    def __init__(self, activos: Tuple[str, ...] = ("USDJPY#", "CADJPY#", "GBPJPY#"), ruta_calib: Optional[Path] = None):
        self.activos = tuple(activos)
        self.n = len(self.activos)
        self.idx_map = {s: i for i, s in enumerate(self.activos)}
        base_dir = Path(__file__).resolve().parent.parent.parent
        self.ruta_calib = ruta_calib or (base_dir / "logs" / "hawkes_calib_3x3.json")

        self.mu = np.array([0.008, 0.008, 0.009], dtype=float)
        self.alpha = np.array([
            [0.018, 0.010, 0.009],
            [0.010, 0.019, 0.010],
            [0.009, 0.010, 0.020],
        ], dtype=float)
        self.beta = 0.065

    def radio_espectral(self, alpha_mat: Optional[np.ndarray] = None, beta_val: Optional[float] = None) -> float:
        a = self.alpha if alpha_mat is None else alpha_mat
        b = self.beta if beta_val is None else beta_val
        eigvals = np.linalg.eigvals(a / max(float(b), 1e-6))
        return float(np.max(np.abs(eigvals)))

    def calibrar_mle_conjunto(self, eventos_por_activo: Dict[str, List[float]], horizonte_min: float) -> CalibracionHawkes3x3:
        """
        Ajusta conjuntamente (mu_1..3, alpha_11..33, beta) maximizando la log-verosimilitud
        exacta de Hawkes multivariado mediante recursion de Ogata O(N).
        """
        eventos_globales = []
        for s, idx in self.idx_map.items():
            for t_ev in eventos_por_activo.get(s, []):
                if 0.0 <= t_ev < horizonte_min:
                    eventos_globales.append((float(t_ev), idx))
        eventos_globales.sort(key=lambda x: x[0])

        if len(eventos_globales) >= 18:
            tiempos = np.array([x[0] for x in eventos_globales], dtype=float)
            dims = np.array([x[1] for x in eventos_globales], dtype=int)
            dts = np.diff(tiempos, prepend=tiempos[0])

            def neg_loglik_3x3(theta: np.ndarray) -> float:
                mu_v = theta[:3]
                alpha_v = theta[3:12].reshape((3, 3))
                beta_v = theta[12]

                if self.radio_espectral(alpha_v, beta_v) >= 0.92:
                    return 1e9

                R = np.zeros(3, dtype=float)
                ll = 0.0
                for k in range(len(tiempos)):
                    if k > 0:
                        R *= math.exp(-beta_v * dts[k])
                    d_k = dims[k]
                    lam_k = mu_v[d_k] + float(np.dot(alpha_v[d_k, :], R))
                    if lam_k <= 1e-12:
                        return 1e9
                    ll += math.log(lam_k)
                    R[d_k] += 1.0

                integral = float(np.sum(mu_v)) * horizonte_min
                col_sums = np.sum(alpha_v, axis=0) / beta_v
                for k in range(len(tiempos)):
                    integral += float(col_sums[dims[k]]) * (1.0 - math.exp(-beta_v * (horizonte_min - tiempos[k])))
                return -(ll - integral)

            x0 = np.concatenate([self.mu, self.alpha.flatten(), [self.beta]])
            bounds = [(1e-5, 0.20)] * 3 + [(1e-5, 0.15)] * 9 + [(0.005, 0.045)]
            opt = minimize(neg_loglik_3x3, x0, method="L-BFGS-B", bounds=bounds, options={"maxiter": 350})
            if opt.success and self.radio_espectral(opt.x[3:12].reshape((3, 3)), opt.x[12]) < 0.92:
                self.mu = np.asarray(opt.x[:3], dtype=float)
                self.alpha = np.asarray(opt.x[3:12].reshape((3, 3)), dtype=float)
                self.beta = float(opt.x[12])

        calib = CalibracionHawkes3x3(
            fecha_utc=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            activos=list(self.activos),
            mu=[round(float(x), 6) for x in self.mu],
            alpha=[[round(float(v), 6) for v in row] for row in self.alpha],
            beta=round(float(self.beta), 6),
            radio_espectral=round(self.radio_espectral(), 4),
            total_eventos=len(eventos_globales),
        )
        self._guardar_calibracion(calib)
        return calib

    def evaluar_intensidad(
        self,
        simbolo: str,
        t_actual_min: float,
        historial_eventos_min: Dict[str, List[float]],
    ) -> EstadoHawkesMultivariado:
        i = self.idx_map.get(simbolo, 0)
        lam = float(self.mu[i])
        for s_j, j in self.idx_map.items():
            for t_ev in historial_eventos_min.get(s_j, []):
                dt = t_actual_min - t_ev
                if 0.0 <= dt <= 720.0:
                    lam += float(self.alpha[i, j]) * math.exp(-float(self.beta) * dt)

        ratio = lam / max(float(self.mu[i]), 1e-6)
        rho = self.radio_espectral()
        bloqueo = (ratio >= 3.5) or (rho >= 0.95)
        if bloqueo:
            factor = 0.0
        elif ratio >= 2.2:
            factor = 0.45
        elif ratio >= 1.5:
            factor = 0.70
        else:
            factor = 1.00

        return EstadoHawkesMultivariado(
            simbolo=simbolo,
            intensidad_lambda=round(lam, 5),
            ratio_excitacion=round(ratio, 2),
            radio_espectral=round(rho, 3),
            factor_amortiguacion=factor,
            bloqueo_cascada=bloqueo,
        )

    def _guardar_calibracion(self, calib: CalibracionHawkes3x3) -> None:
        self.ruta_calib.parent.mkdir(parents=True, exist_ok=True)
        self.ruta_calib.write_text(json.dumps(asdict(calib), indent=2), encoding="utf-8")

    def cargar_calibracion(self) -> bool:
        if not self.ruta_calib.exists():
            return False
        try:
            data = json.loads(self.ruta_calib.read_text(encoding="utf-8"))
            self.mu = np.asarray(data["mu"], dtype=float)
            self.alpha = np.asarray(data["alpha"], dtype=float)
            self.beta = float(data["beta"])
            return True
        except Exception:
            return False

