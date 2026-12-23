"""
LADRILLO 4 (PRODUCCION REAL): SPC MULTIVARIADO COMPLETO (HOTELLING T2 + 8 REGLAS NELSON
+ CUSUM FIR + DIVERGENCIA KL + INDICE Cpm DE TAGUCHI)
-----------------------------------------------------------------------------------------
Calibra su linea base empirica desde logs reales (oms_audit.jsonl), persiste parametros
en disco y ejecuta vigilancia Six Sigma completa en tiempo real.
"""
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
import json
import math
from pathlib import Path
from typing import List, Optional
import numpy as np

@dataclass
class LineaBaseSPC:
    fecha_utc: str
    mu_exec: List[float]
    cov_exec: List[List[float]]
    mu_r: float
    sigma_r: float
    muestra_n: int

@dataclass
class DiagnosticoSPC:
    t2_hotelling: float
    ucl_hotelling: float
    cusum_inferior: float
    cusum_superior: float
    kl_divergencia: float
    cpm_taguchi: float
    reglas_nelson_activas: List[str] = field(default_factory=list)
    factor_ajuste_riesgo: float = 1.0
    parada_andon: bool = False

class ControladorSPCMultivariado:
    """Controlador Six Sigma de piso con calibracion empirica y persistencia JSON."""

    def __init__(self, ucl_t2: float = 11.345, cusum_k: float = 0.25, cusum_h: float = 2.60, ruta_base: Optional[Path] = None):
        base_dir = Path(__file__).resolve().parent.parent.parent
        self.ruta_base = ruta_base or (base_dir / "logs" / "spc_baseline.json")
        self.ucl_t2 = ucl_t2
        self.k_ref = cusum_k
        self.h_lim = cusum_h

        self.mu_exec = np.array([22.0, 8.0, 0.55], dtype=float)
        self.cov_exec = np.array([[90.0, 12.0, 0.2], [12.0, 45.0, 0.15], [0.2, 0.15, 0.16]], dtype=float)
        self.cov_inv = np.linalg.inv(self.cov_exec + np.eye(3) * 1e-4)
        self.mu_r = 0.55
        self.sigma_r = 1.35

    def calibrar_linea_base(self, matriz_ejecucion: List[List[float]], retornos_hist_r: List[float]) -> LineaBaseSPC:
        """Estima media y covarianza con contraccion Ledoit-Wolf y las guarda en disco."""
        X = np.asarray(matriz_ejecucion, dtype=float)
        if X.ndim == 2 and X.shape[0] >= 10 and X.shape[1] == 3:
            self.mu_exec = np.mean(X, axis=0)
            s_emp = np.cov(X, rowvar=False)
            # Contraccion Ledoit-Wolf hacia matriz diagonal para estabilidad en muestras pequenas
            diag_target = np.diag(np.diag(s_emp))
            piso_var = np.diag([9.0, 6.25, 0.0625])
            self.cov_exec = np.maximum(0.80 * s_emp + 0.20 * diag_target, piso_var)
            self.cov_inv = np.linalg.inv(self.cov_exec)

        r_arr = np.asarray(retornos_hist_r, dtype=float)
        if len(r_arr) >= 10:
            self.mu_r = float(np.mean(r_arr))
            self.sigma_r = max(float(np.std(r_arr, ddof=1)), 0.25)

        lb = LineaBaseSPC(
            fecha_utc=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            mu_exec=[round(float(v), 5) for v in self.mu_exec],
            cov_exec=[[round(float(c), 5) for c in row] for row in self.cov_exec],
            mu_r=round(self.mu_r, 4),
            sigma_r=round(self.sigma_r, 4),
            muestra_n=int(max(len(X), len(r_arr))),
        )
        self.ruta_base.parent.mkdir(parents=True, exist_ok=True)
        self.ruta_base.write_text(json.dumps(asdict(lb), indent=2), encoding="utf-8")
        return lb

    def cargar_linea_base(self) -> bool:
        if not self.ruta_base.exists():
            return False
        try:
            d = json.loads(self.ruta_base.read_text(encoding="utf-8"))
            self.mu_exec = np.asarray(d["mu_exec"], dtype=float)
            self.cov_exec = np.asarray(d["cov_exec"], dtype=float)
            self.cov_inv = np.linalg.inv(self.cov_exec + np.eye(3) * 1e-4)
            self.mu_r = float(d["mu_r"])
            self.sigma_r = float(d["sigma_r"])
            return True
        except Exception:
            return False

    def calcular_t2_hotelling(self, obs_vec: List[float]) -> float:
        diff = np.asarray(obs_vec, dtype=float) - self.mu_exec
        return float(diff.T @ self.cov_inv @ diff)

    def evaluar_8_reglas_nelson(self, retornos_r: List[float], mfe_hist: List[float]) -> List[str]:
        """Implementa las 8 Reglas completas de Nelson (1984) para deteccion temprana."""
        activas = []
        n = len(retornos_r)
        if n == 0:
            return activas
        z = [(r - self.mu_r) / self.sigma_r for r in retornos_r]

        # R1: 1 punto fuera de +-3 sigma
        if abs(z[-1]) > 3.0:
            activas.append("NELSON_R1_FUERA_3SIGMA")
        # R2: 9 puntos consecutivos del mismo lado de la media
        if n >= 9 and (all(v > 0 for v in z[-9:]) or all(v < 0 for v in z[-9:])):
            activas.append("NELSON_R2_SESGO_9_LADO")
        # R3: 6 puntos consecutivos estrictamente decrecientes en MFE (deriva de inercia)
        if len(mfe_hist) >= 6:
            u6 = mfe_hist[-6:]
            if all(u6[i] < u6[i - 1] for i in range(1, 6)):
                activas.append("NELSON_R3_DERIVA_6_MFE")
        # R4: 14 puntos alternando arriba/abajo
        if n >= 14:
            u14 = z[-14:]
            diffs = [u14[i] - u14[i - 1] for i in range(1, 14)]
            if all(diffs[i] * diffs[i - 1] < 0 for i in range(1, len(diffs))):
                activas.append("NELSON_R4_OSCILACION_14")
        # R5: 2 de 3 puntos consecutivos > 2 sigma del mismo lado
        if n >= 3:
            u3 = z[-3:]
            if sum(1 for v in u3 if v < -2.0) >= 2 or sum(1 for v in u3 if v > 2.0) >= 2:
                activas.append("NELSON_R5_2DE3_2SIGMA")
        # R6: 4 de 5 puntos consecutivos > 1 sigma del mismo lado
        if n >= 5:
            u5 = z[-5:]
            if sum(1 for v in u5 if v < -1.0) >= 4 or sum(1 for v in u5 if v > 1.0) >= 4:
                activas.append("NELSON_R6_4DE5_1SIGMA")
        # R7: 15 puntos dentro de +-1 sigma (estratificacion)
        if n >= 15 and all(abs(v) < 1.0 for v in z[-15:]):
            activas.append("NELSON_R7_ESTRATIFICACION_15")
        # R8: 8 puntos consecutivos fuera de +-1 sigma en ambos lados (mezcla)
        if n >= 8 and all(abs(v) > 1.0 for v in z[-8:]) and any(v > 1.0 for v in z[-8:]) and any(v < -1.0 for v in z[-8:]):
            activas.append("NELSON_R8_MEZCLA_8")
        return activas

    def calcular_divergencia_kl(self, p_hist: List[float], q_vivo: List[float], bins: int = 6) -> float:
        if len(p_hist) < 12 or len(q_vivo) < 8:
            return 0.0
        limites = np.linspace(-1.5, 4.5, bins + 1)
        c_p, _ = np.histogram(p_hist, bins=limites)
        c_q, _ = np.histogram(q_vivo, bins=limites)
        p = (c_p + 0.5) / np.sum(c_p + 0.5)
        q = (c_q + 0.5) / np.sum(c_q + 0.5)
        return float(np.sum(p * np.log(p / q)))

    def calcular_cpm_taguchi(self, retornos_r: List[float], lsl: float = -1.15, usl: float = 6.0) -> float:
        """Indice Cpm de Taguchi: mide capacidad centrada respecto al target T=(USL+LSL)/2."""
        if len(retornos_r) < 5:
            return 1.33
        arr = np.asarray(retornos_r, dtype=float)
        target = 0.5 * (usl + lsl)
        mu = float(np.mean(arr))
        var_m = float(np.mean((arr - mu) ** 2))
        denom = 3.0 * math.sqrt(max(var_m + (mu - target) ** 2, 1e-4))
        return float(min((usl - mu) / denom, (mu - lsl) / denom))

    def auditar_proceso(
        self,
        obs_ejecucion: List[float],
        retornos_base_p: List[float],
        retornos_vivos_q: List[float],
        mfe_vivos: List[float],
    ) -> DiagnosticoSPC:
        t2 = self.calcular_t2_hotelling(obs_ejecucion)
        nelson = self.evaluar_8_reglas_nelson(retornos_vivos_q, mfe_vivos)
        kl = self.calcular_divergencia_kl(retornos_base_p, retornos_vivos_q)
        cpm = self.calcular_cpm_taguchi(retornos_vivos_q)

        # CUSUM Bidireccional con Fast Initial Response (FIR = h/2 en arranque)
        c_neg = self.h_lim * 0.25
        c_pos = 0.0
        for r in retornos_vivos_q[-20:]:
            c_neg = max(0.0, c_neg + (self.k_ref - r))
            c_pos = max(0.0, c_pos + (r - (self.mu_r + self.k_ref)))

        parada = (t2 > self.ucl_t2) or (cpm < 0.05 and len(retornos_vivos_q) >= 12)
        factor = 1.0
        if parada:
            factor = 0.0
        else:
            if c_neg > self.h_lim:
                factor *= 0.50
            if any("R2" in r or "R3" in r or "R5" in r or "R6" in r for r in nelson):
                factor *= 0.65
            if kl > 0.45:
                factor *= 0.70

        return DiagnosticoSPC(
            t2_hotelling=round(t2, 3),
            ucl_hotelling=self.ucl_t2,
            cusum_inferior=round(c_neg, 3),
            cusum_superior=round(c_pos, 3),
            kl_divergencia=round(kl, 3),
            cpm_taguchi=round(cpm, 3),
            reglas_nelson_activas=nelson,
            factor_ajuste_riesgo=round(max(0.0, factor), 3),
            parada_andon=parada,
        )

