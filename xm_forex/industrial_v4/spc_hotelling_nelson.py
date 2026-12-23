"""
SPRINT 4: CONTROL ESTADISTICO MULTIVARIADO (T2 HOTELLING + NELSON + CUSUM + D_KL + Cpk)
--------------------------------------------------------------------------------------
Sensor de calidad Six Sigma en tiempo real para detectar degradacion de ejecucion
en XM o mutacion de regimen antes de acumular perdidas severas.
"""
from dataclasses import dataclass, field
import math
from typing import List
import numpy as np

@dataclass
class DiagnosticoSPC:
    t2_hotelling: float
    ucl_hotelling: float
    cusum_inferior: float
    kl_divergencia: float
    cpk_proceso: float
    reglas_nelson_activas: List[str] = field(default_factory=list)
    factor_ajuste_riesgo: float = 1.0
    parada_andon: bool = False

class ControladorSPCMultivariado:
    """Implementa Hotelling T2, Reglas de Nelson 1-3, CUSUM Tabular, D_KL y Cpk."""

    def __init__(
        self,
        mu_exec_base: List[float] = None,
        cov_exec_base: List[List[float]] = None,
        ucl_t2: float = 11.345,
        cusum_k_ref: float = 0.25,
        cusum_h_lim: float = 2.60,
    ):
        # Vector base [Spread_pts, Slippage_abs_pts, MAE_R]
        self.mu_base = np.asarray(mu_exec_base or [22.0, 8.0, 0.55], dtype=float)
        cov = np.asarray(cov_exec_base or [[90.0, 12.0, 0.2], [12.0, 45.0, 0.15], [0.2, 0.15, 0.16]], dtype=float)
        # Regularizacion Tikhonov para inversion estable
        self.cov_inv = np.linalg.inv(cov + np.eye(len(self.mu_base)) * 1e-4)
        self.ucl_t2 = ucl_t2
        self.k_ref = cusum_k_ref
        self.h_lim = cusum_h_lim

    def calcular_t2_hotelling(self, obs_vec: List[float]) -> float:
        x = np.asarray(obs_vec, dtype=float)
        diff = x - self.mu_base
        return float(diff.T @ self.cov_inv @ diff)

    def evaluar_reglas_nelson(self, retornos_r: List[float], mfe_hist: List[float], mu_obj: float = 0.45, sigma_obj: float = 1.25) -> List[str]:
        activas = []
        if len(retornos_r) >= 1 and abs(retornos_r[-1] - mu_obj) > 3.0 * sigma_obj:
            activas.append("NELSON_R1_OUTLIER_3SIGMA")
        if len(retornos_r) >= 7:
            ult7 = retornos_r[-7:]
            if all(r < mu_obj for r in ult7):
                activas.append("NELSON_R2_SESGO_7_BAJO_MEDIA")
        if len(mfe_hist) >= 5:
            u5 = mfe_hist[-5:]
            if u5[-1] < u5[-2] < u5[-3] < u5[-4] < u5[-5]:
                activas.append("NELSON_R3_DERIVA_MFE_DECRECIENTE")
        return activas

    def calcular_divergencia_kl(self, p_hist: List[float], q_vivo: List[float], bins: int = 6) -> float:
        """Calcula D_KL(P || Q) discretizada con suavizado de Laplace."""
        if len(p_hist) < 12 or len(q_vivo) < 8:
            return 0.0
        limites = np.linspace(-1.5, 4.5, bins + 1)
        c_p, _ = np.histogram(p_hist, bins=limites)
        c_q, _ = np.histogram(q_vivo, bins=limites)
        p = (c_p + 0.5) / np.sum(c_p + 0.5)
        q = (c_q + 0.5) / np.sum(c_q + 0.5)
        return float(np.sum(p * np.log(p / q)))

    def calcular_cpk(self, retornos_r: List[float], lsl: float = -1.15, usl: float = 6.0) -> float:
        if len(retornos_r) < 5:
            return 1.33
        arr = np.asarray(retornos_r, dtype=float)
        mu = float(np.mean(arr))
        sd = max(float(np.std(arr, ddof=1)), 0.15)
        cpu = (usl - mu) / (3.0 * sd)
        cpl = (mu - lsl) / (3.0 * sd)
        return float(min(cpu, cpl))

    def auditar_proceso(
        self,
        obs_ejecucion: List[float],
        retornos_base_p: List[float],
        retornos_vivos_q: List[float],
        mfe_vivos: List[float],
    ) -> DiagnosticoSPC:
        t2 = self.calcular_t2_hotelling(obs_ejecucion)
        nelson = self.evaluar_reglas_nelson(retornos_vivos_q, mfe_vivos)
        kl = self.calcular_divergencia_kl(retornos_base_p, retornos_vivos_q)
        cpk = self.calcular_cpk(retornos_vivos_q)

        # CUSUM tabular unilateral inferior
        c_neg = 0.0
        for r in retornos_vivos_q[-20:]:
            c_neg = max(0.0, c_neg + (self.k_ref - r))

        parada = (t2 > self.ucl_t2) or (cpk < 0.10 and len(retornos_vivos_q) >= 10)
        factor = 1.0
        if parada:
            factor = 0.0
        else:
            if c_neg > self.h_lim:
                factor *= 0.50
            if len(nelson) >= 1:
                factor *= 0.65
            if kl > 0.45:
                factor *= 0.70

        return DiagnosticoSPC(
            t2_hotelling=round(t2, 3),
            ucl_hotelling=self.ucl_t2,
            cusum_inferior=round(c_neg, 3),
            kl_divergencia=round(kl, 3),
            cpk_proceso=round(cpk, 3),
            reglas_nelson_activas=nelson,
            factor_ajuste_riesgo=round(max(0.0, factor), 3),
            parada_andon=parada,
        )
