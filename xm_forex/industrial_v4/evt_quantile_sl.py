"""
LADRILLO 2 (PRODUCCION REAL): REGRESION CUANTILICA EXACTA (LINPROG) + EVT-GPD
-----------------------------------------------------------------------------
Resuelve la Regresion Cuantilica (Koenker & Bassett) mediante Programacion Lineal
exacta (scipy.optimize.linprog HiGHS), modela colas extremas con Distribucion
Generalizada de Pareto (GPD) y persiste los parametros calibrados en disco.
"""
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
import math
from pathlib import Path
from typing import Dict, List, Optional
import numpy as np
from scipy.optimize import linprog
from scipy.stats import genpareto

@dataclass
class CalibracionEVTActivo:
    simbolo: str
    fecha_utc: str
    xi_pareto: float
    sigma_pareto: float
    umbral_pot_r: float
    var_99_r: float
    es_99_r: float
    beta_cuantil_90: List[float]
    factor_castigo_cola: float
    muestra_excesos: int
    muestra_ganadores: int

class MotorEVTQuantile:
    """Motor econométrico de Regresion Cuantilica exacta (LP) y Valores Extremos (GPD)."""

    def __init__(self, tau_sl: float = 0.90, umbral_pot_q: float = 0.80, ruta_calib: Optional[Path] = None):
        self.tau_sl = tau_sl
        self.umbral_pot_q = umbral_pot_q
        base_dir = Path(__file__).resolve().parent.parent.parent
        self.ruta_calib = ruta_calib or (base_dir / "logs" / "evt_quantile_calib.json")

    def resolver_regresion_cuantilica_lp(self, X: np.ndarray, y: np.ndarray, tau: float = 0.90) -> np.ndarray:
        """
        Resuelve exactamente min tau*1'u+ + (1-tau)*1'u- s.a. X*beta + u+ - u- = y, u+,u- >= 0
        usando Programacion Lineal (HiGHS).
        """
        n, p = X.shape
        if n < max(12, p + 3):
            b = np.zeros(p)
            b[0] = float(np.quantile(y, tau)) if n > 0 else 1.50
            return b

        # Variables: [beta (p), u_pos (n), u_neg (n)]
        c = np.concatenate([np.zeros(p), np.full(n, tau), np.full(n, 1.0 - tau)])
        A_eq = np.hstack([X, np.eye(n), -np.eye(n)])
        b_eq = y
        bounds = [(None, None)] * p + [(0.0, None)] * (2 * n)

        res = linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
        if res.success and res.x is not None:
            return np.asarray(res.x[:p], dtype=float)

        b_fallback = np.zeros(p)
        b_fallback[0] = float(np.quantile(y, tau))
        return b_fallback

    def calibrar_activo(
        self,
        simbolo: str,
        perdidas_abs_r: List[float],
        mae_ganadores_atr: List[float],
        ker_ganadores: List[float],
        vol_rel_ganadores: List[float],
    ) -> CalibracionEVTActivo:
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
            u, n_exc = 1.0, 0
            xi, sigma, var_99, es_99 = 0.12, 0.35, 1.35, 1.65

        mae_arr = np.asarray(mae_ganadores_atr, dtype=float)
        ker_arr = np.asarray(ker_ganadores, dtype=float)
        vol_arr = np.asarray(vol_rel_ganadores, dtype=float)
        n_win = len(mae_arr)

        if n_win >= 12 and len(ker_arr) == n_win and len(vol_arr) == n_win:
            X = np.column_stack([np.ones(n_win), ker_arr, vol_arr])
            beta = self.resolver_regresion_cuantilica_lp(X, mae_arr, tau=self.tau_sl)
        else:
            beta = np.array([1.50, 0.0, 0.0])

        exceso_cola = max(0.0, xi - 0.15) * 0.8 + max(0.0, es_99 - 1.75) * 0.25
        factor_castigo = round(min(1.40, 1.0 + exceso_cola), 3)

        calib = CalibracionEVTActivo(
            simbolo=simbolo,
            fecha_utc=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            xi_pareto=round(xi, 4),
            sigma_pareto=round(sigma, 4),
            umbral_pot_r=round(u, 4),
            var_99_r=round(float(var_99), 4),
            es_99_r=round(float(es_99), 4),
            beta_cuantil_90=[round(float(b), 5) for b in beta],
            factor_castigo_cola=factor_castigo,
            muestra_excesos=n_exc,
            muestra_ganadores=n_win,
        )
        self._guardar_calibracion(calib)
        return calib

    def predecir_mult_sl(self, calib: CalibracionEVTActivo, ker_actual: float, vol_rel_actual: float) -> float:
        b = calib.beta_cuantil_90
        pred = b[0] + (b[1] * ker_actual if len(b) > 1 else 0.0) + (b[2] * vol_rel_actual if len(b) > 2 else 0.0)
        return round(float(np.clip(pred, 0.95, 2.50)), 3)

    def _guardar_calibracion(self, calib: CalibracionEVTActivo) -> None:
        self.ruta_calib.parent.mkdir(parents=True, exist_ok=True)
        data = {}
        if self.ruta_calib.exists():
            try:
                data = json.loads(self.ruta_calib.read_text(encoding="utf-8"))
            except Exception:
                data = {}
        data[calib.simbolo] = asdict(calib)
        self.ruta_calib.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def cargar_calibracion(self, simbolo: str) -> Optional[CalibracionEVTActivo]:
        if not self.ruta_calib.exists():
            return None
        try:
            data = json.loads(self.ruta_calib.read_text(encoding="utf-8"))
            if simbolo in data:
                return CalibracionEVTActivo(**data[simbolo])
        except Exception:
            return None
        return None
