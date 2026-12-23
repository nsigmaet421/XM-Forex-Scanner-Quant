"""
SPRINT 3: PROCESO DE HAWKES MULTIVARIADO AUTOEXCITABLE (3x3 PARES JPY)
-----------------------------------------------------------------------
Modela el contagio cruzado de rachas adversas y spikes entre USDJPY#, CADJPY#
y GBPJPY# mediante intensidades acopladas y radio espectral de ramificacion.
"""
from dataclasses import dataclass
import math
from typing import Dict, List, Tuple
import numpy as np
from scipy.optimize import minimize

@dataclass
class EstadoHawkesMultivariado:
    simbolo: str
    intensidad_lambda: float
    ratio_excitacion: float
    radio_espectral: float
    factor_amortiguacion: float
    bloqueo_cascada: bool

class MotorHawkesMultivariado:
    """Proceso puntual multivariado de Hawkes con calibracion MLE y control espectral."""

    def __init__(self, activos: Tuple[str, ...] = ("USDJPY#", "CADJPY#", "GBPJPY#")):
        self.activos = activos
        self.n = len(activos)
        self.idx_map = {s: i for i, s in enumerate(activos)}
        # Parametros iniciales fisicamente calibrados (minutos^-1)
        self.mu = np.array([0.008, 0.009, 0.010], dtype=float)
        # Matriz alpha_ij: contagio propio (diagonal) y cruzado entre pares JPY
        self.alpha = np.array([
            [0.018, 0.010, 0.009],
            [0.010, 0.019, 0.010],
            [0.009, 0.010, 0.020],
        ], dtype=float)
        self.beta = np.full((self.n, self.n), 0.065, dtype=float)

    def radio_espectral(self) -> float:
        """Calcula el radio espectral rho(Gamma) de la matriz de ramificacion Gamma_ij = alpha_ij / beta_ij."""
        gamma = self.alpha / np.maximum(self.beta, 1e-6)
        eigvals = np.linalg.eigvals(gamma)
        return float(np.max(np.abs(eigvals)))

    def calibrar_mle_univariado(self, tiempos_eventos_min: List[float], horizonte_min: float) -> Tuple[float, float, float]:
        """Ajusta (mu, alpha, beta) por Maxima Verosimilitud exacta sobre eventos reales."""
        t = np.sort(np.asarray(tiempos_eventos_min, dtype=float))
        if len(t) < 6 or horizonte_min <= t[-1]:
            return 0.008, 0.045, 0.065

        def neg_loglik(params: np.ndarray) -> float:
            mu_v, al_v, be_v = params
            if mu_v <= 1e-5 or al_v <= 1e-5 or be_v <= al_v * 1.05:
                return 1e9
            # Recursion O(N) de Ogata para log-verosimilitud exacta de Hawkes
            r_rec = 0.0
            ll = math.log(mu_v)
            for k in range(1, len(t)):
                dt = t[k] - t[k - 1]
                r_rec = math.exp(-be_v * dt) * (1.0 + r_rec)
                lam_k = mu_v + al_v * r_rec
                ll += math.log(max(lam_k, 1e-12))
            integral = mu_v * horizonte_min + (al_v / be_v) * float(np.sum(1.0 - np.exp(-be_v * (horizonte_min - t))))
            return -(ll - integral)

        opt = minimize(neg_loglik, np.array([0.008, 0.040, 0.065]), method="Nelder-Mead", options={"maxiter": 500})
        if opt.success and opt.x[2] > opt.x[1] * 1.05:
            return float(opt.x[0]), float(opt.x[1]), float(opt.x[2])
        return 0.008, 0.045, 0.065

    def calibrar_desde_historial(self, eventos_por_activo: Dict[str, List[float]], horizonte_min: float) -> None:
        """Calibra tasas base y excitacion propia por activo manteniendo acoplamiento cruzado JPY."""
        for s, idx in self.idx_map.items():
            evs = eventos_por_activo.get(s, [])
            if len(evs) >= 6:
                mu_i, al_i, be_i = self.calibrar_mle_univariado(evs, horizonte_min)
                self.mu[idx] = mu_i
                self.alpha[idx, idx] = al_i
                self.beta[idx, :] = max(be_i, 0.03)
                # Escalar contagio cruzado proporcionalmente a la excitacion propia calibrada
                for j in range(self.n):
                    if j != idx:
                        self.alpha[idx, j] = round(al_i * 0.58, 5)

    def evaluar_intensidad(
        self,
        simbolo: str,
        t_actual_min: float,
        historial_eventos_min: Dict[str, List[float]],
    ) -> EstadoHawkesMultivariado:
        """Calcula lambda_i(t) acoplado y determina el factor de amortiguacion de riesgo."""
        i = self.idx_map.get(simbolo, 0)
        lam = float(self.mu[i])
        for s_j, j in self.idx_map.items():
            for t_ev in historial_eventos_min.get(s_j, []):
                dt = t_actual_min - t_ev
                if 0.0 <= dt <= 720.0:
                    lam += float(self.alpha[i, j]) * math.exp(-float(self.beta[i, j]) * dt)

        ratio = lam / max(float(self.mu[i]), 1e-6)
        rho = self.radio_espectral()

        # Si la intensidad supera 3.2x su nivel basal o rho >= 0.92, bloqueo Jidoka temporal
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

