"""
SPRINT 2: TEORIA DE VALORES EXTREMOS (EVT-GPD) + REGRESION CUANTILICA (TAU = 0.90)
-----------------------------------------------------------------------------------
Modela las colas pesadas mediante Distribucion Generalizada de Pareto (GPD) y calcula
el Stop Loss optimo por Regresion Cuantilica (Pinball Loss) sobre MAE de ganadores.
"""
from dataclasses import dataclass
import math
from typing import List, Tuple
import numpy as np
from scipy.optimize import minimize
from scipy.stats import genpareto

@dataclass
class ResultadoEVTQuantile:
    simbolo: str
    xi_pareto: float
    sigma_pareto: float
    var_99_r: float
    es_99_r: float
    mult_sl_cuantil_90: float
    factor_castigo_cola: float
    muestra_excesos: int

class MotorEVTQuantile:
    """Ajusta GPD por Maxima Verosimilitud y Regresion Cuantilica convexa."""

    def __init__(self, tau_sl: float = 0.90, umbral_pot_q: float = 0.85):
        self.tau_sl = tau_sl
        self.umbral_pot_q = umbral_pot_q

    def ajustar_regresion_cuantilica(self, X: np.ndarray, y: np.ndarray, tau: float = 0.90) -> np.ndarray:
        """Minimiza la funcion Pinball Loss rho_tau(y - X @ beta) sin supuestos gaussianos."""
        n, k = X.shape
        if n < 10:
            return np.array([1.45] + [0.0] * (k - 1))

        def pinball_loss(beta: np.ndarray) -> float:
            res = y - X @ beta
            return float(np.sum(np.where(res >= 0, tau * res, (tau - 1.0) * res)))

        beta0 = np.zeros(k)
        beta0[0] = float(np.quantile(y, tau))
        opt = minimize(pinball_loss, beta0, method="Nelder-Mead", options={"maxiter": 600})
        return opt.x if opt.success else beta0

    def analizar_activo(
        self,
        simbolo: str,
        perdidas_abs_r: List[float],
        mae_ganadores_atr: List[float],
        ker_ganadores: List[float],
        ker_actual: float,
    ) -> ResultadoEVTQuantile:
        """
        1. Ajusta GPD (xi, sigma) sobre perdidas extremas (Peaks Over Threshold).
        2. Calcula VaR_99 y Expected Shortfall (ES_99) en unidades R.
        3. Estima el multiplo exacto de ATR para Stop Loss al cuantil 90 del MAE ganador.
        """
        arr_p = np.asarray([abs(x) for x in perdidas_abs_r if x > 0], dtype=float)
        if len(arr_p) >= 15:
            u = float(np.quantile(arr_p, self.umbral_pot_q))
            excesos = arr_p[arr_p > u] - u
            n_exc = len(excesos)
            if n_exc >= 5:
                xi, _, sigma = genpareto.fit(excesos, floc=0.0)
                xi = float(np.clip(xi, -0.35, 0.75))
                sigma = max(float(sigma), 1e-4)
                p_u = n_exc / len(arr_p)
                alpha_tail = 0.01
                if abs(xi) > 1e-4:
                    var_99 = u + (sigma / xi) * (((alpha_tail / max(p_u, 1e-3)) ** (-xi)) - 1.0)
                else:
                    var_99 = u - sigma * math.log(alpha_tail / max(p_u, 1e-3))
                es_99 = (var_99 + sigma - xi * u) / max(1.0 - xi, 0.25)
            else:
                xi, sigma, var_99, es_99 = 0.10, 0.35, float(np.max(arr_p)), float(np.max(arr_p)) * 1.15
        else:
            n_exc = 0
            xi, sigma, var_99, es_99 = 0.12, 0.35, 1.35, 1.65

        # Regresion Cuantilica tau=0.90 para SL: MAE_atr ~ beta0 + beta1 * KER
        mae_arr = np.asarray(mae_ganadores_atr, dtype=float)
        ker_arr = np.asarray(ker_ganadores, dtype=float)
        if len(mae_arr) >= 10 and len(mae_arr) == len(ker_arr):
            X = np.column_stack([np.ones_like(ker_arr), ker_arr])
            beta = self.ajustar_regresion_cuantilica(X, mae_arr, tau=self.tau_sl)
            mult_sl = float(np.clip(beta[0] + beta[1] * ker_actual, 0.95, 2.40))
        else:
            mult_sl = 1.40

        # Factor de castigo de cola pesada: si xi > 0.20 o ES_99 > 1.8R, amortigua riesgo
        exceso_cola = max(0.0, xi - 0.15) * 0.8 + max(0.0, es_99 - 1.75) * 0.25
        factor_castigo = round(min(1.40, 1.0 + exceso_cola), 3)

        return ResultadoEVTQuantile(
            simbolo=simbolo,
            xi_pareto=round(xi, 3),
            sigma_pareto=round(sigma, 3),
            var_99_r=round(float(var_99), 3),
            es_99_r=round(float(es_99), 3),
            mult_sl_cuantil_90=round(mult_sl, 3),
            factor_castigo_cola=factor_castigo,
            muestra_excesos=n_exc,
        )
