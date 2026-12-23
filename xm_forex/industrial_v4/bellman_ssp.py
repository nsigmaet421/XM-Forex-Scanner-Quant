"""
LADRILLO 5 (PRODUCCION REAL): BELLMAN MDP (250 ESTADOS) + STOCHASTIC SHORTEST PATH (SSP)
+ CROSS-DOCKING NEWSVENDOR CON PERSISTENCIA JSON
-----------------------------------------------------------------------------------------
Resuelve Iteracion de Valores de Bellman sobre 250 estados de riqueza usando retornos
empiricos con colas EVT, integra Cross-Docking 2.5x en la transicion, calcula tiempo
esperado de absorcion (I - P) tau = 1 y persiste la politica en disco.
"""
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
import math
from pathlib import Path
from typing import List, Optional, Tuple
import numpy as np

@dataclass
class PoliticaBellmanPersistida:
    fecha_utc: str
    capital_inicial_usd: float
    meta_20x_usd: float
    n_estados: int
    muestra_retornos_n: int
    grid_w: List[float]
    politica_f: List[float]
    tau_ssp: List[float]

@dataclass
class DecisionBellmanSSP:
    equidad_usd: float
    boveda_usd: float
    fraccion_optima_pi: float
    trades_esperados_a_20x: float
    prob_ruina_condicional: float
    accion_cross_docking: str

class SolucionadorBellmanSSP:
    """Solucionador de Control Optimo Estocastico con persistencia en disco."""

    def __init__(
        self,
        capital_inicial_usd: float = 150.0,
        meta_20x_usd: float = 3000.0,
        umbral_ruina_usd: float = 25.0,
        n_estados: int = 250,
        gamma: float = 0.992,
        ruta_politica: Optional[Path] = None,
    ):
        self.w_ini = capital_inicial_usd
        self.w_meta = meta_20x_usd
        self.w_ruina = umbral_ruina_usd
        self.n_estados = n_estados
        self.gamma = gamma
        base_dir = Path(__file__).resolve().parent.parent.parent
        self.ruta_politica = ruta_politica or (base_dir / "logs" / "bellman_policy_250.json")

        self.grid_w = np.geomspace(umbral_ruina_usd, meta_20x_usd * 1.25, n_estados)
        self.acciones_f = np.linspace(0.05, 0.25, 41)
        self.politica_f = np.full(n_estados, 0.14, dtype=float)
        self.valor_v = np.log(self.grid_w / capital_inicial_usd)
        self.tau_ssp = np.full(n_estados, 55.0, dtype=float)

    def _cuadratura_empirica_evt(self, retornos_muestra: List[float]) -> Tuple[np.ndarray, np.ndarray]:
        arr = np.asarray(retornos_muestra, dtype=float)
        if len(arr) >= 20:
            cuantiles = np.linspace(0.02, 0.98, 31)
            pts = np.quantile(arr, cuantiles)
            # Anadir escenario de estres extremo (cola EVT) con peso del 3%
            cola_extrema = float(np.min(arr)) * 1.15
            pts = np.append(pts, cola_extrema)
            wts = np.append(np.full(31, 0.97 / 31.0), 0.03)
            return pts, wts
        pts = np.array([-1.25, -1.00, -0.85, 0.15, 1.35, 2.60, 4.40, 6.80], dtype=float)
        wts = np.array([0.08, 0.22, 0.12, 0.10, 0.18, 0.15, 0.10, 0.05], dtype=float)
        return pts, wts

    def resolver_y_persistir(self, retornos_muestra: List[float], penalizacion_ruina: float = 18.0) -> PoliticaBellmanPersistida:
        r_pts, r_wts = self._cuadratura_empirica_evt(retornos_muestra)
        V = np.log(self.grid_w / self.w_ini)
        pi = np.zeros(self.n_estados, dtype=float)

        for _ in range(90):
            V_next = np.copy(V)
            for idx, w in enumerate(self.grid_w):
                if w >= self.w_meta:
                    V_next[idx] = math.log(self.w_meta / self.w_ini) + 2.0
                    pi[idx] = 0.10
                    continue
                if w <= self.w_ruina * 1.05:
                    V_next[idx] = -penalizacion_ruina
                    pi[idx] = 0.05
                    continue

                best_u = -1e9
                best_f = 0.12
                for f in self.acciones_f:
                    w_fut = w * (1.0 + f * r_pts)
                    penal = np.where(w_fut <= self.w_ruina, -penalizacion_ruina, 0.0)
                    bonus_20x = np.where(w_fut >= self.w_meta, 2.5, 0.0)
                    w_clip = np.clip(w_fut, self.w_ruina, self.w_meta * 1.25)
                    v_interp = np.interp(w_clip, self.grid_w, V)
                    ev = float(np.sum(r_wts * (np.log(w_clip / self.w_ini) * 0.15 + self.gamma * v_interp + penal + bonus_20x)))
                    if ev > best_u:
                        best_u = ev
                        best_f = f
                V_next[idx] = best_u
                pi[idx] = best_f
            V = V_next

        self.valor_v = V
        self.politica_f = pi

        # Matriz Markoviana de transicion P bajo pi*(W)
        P = np.zeros((self.n_estados, self.n_estados), dtype=float)
        for idx, w in enumerate(self.grid_w):
            if w >= self.w_meta or w <= self.w_ruina * 1.05:
                P[idx, idx] = 1.0
                continue
            f = pi[idx]
            w_fut = np.clip(w * (1.0 + f * r_pts), self.w_ruina, self.w_meta * 1.25)
            for wf, wt in zip(w_fut, r_wts):
                j_hi = int(np.searchsorted(self.grid_w, wf))
                if j_hi <= 0:
                    P[idx, 0] += wt
                elif j_hi >= self.n_estados:
                    P[idx, self.n_estados - 1] += wt
                else:
                    j_lo = j_hi - 1
                    w_lo, w_hi = self.grid_w[j_lo], self.grid_w[j_hi]
                    alpha = (wf - w_lo) / max(w_hi - w_lo, 1e-9)
                    P[idx, j_lo] += wt * (1.0 - alpha)
                    P[idx, j_hi] += wt * alpha

        trans = [i for i in range(self.n_estados) if self.w_ruina * 1.05 < self.grid_w[i] < self.w_meta]
        if trans:
            P_sub = P[np.ix_(trans, trans)]
            A = np.eye(len(trans)) - 0.995 * P_sub
            tau_sub = np.linalg.solve(A, np.ones(len(trans)))
            self.tau_ssp[self.grid_w >= self.w_meta] = 0.0
            self.tau_ssp[self.grid_w <= self.w_ruina * 1.05] = 999.0
            for k, i_st in enumerate(trans):
                self.tau_ssp[i_st] = float(np.clip(tau_sub[k], 1.0, 250.0))

        pol = PoliticaBellmanPersistida(
            fecha_utc=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            capital_inicial_usd=self.w_ini,
            meta_20x_usd=self.w_meta,
            n_estados=self.n_estados,
            muestra_retornos_n=len(retornos_muestra),
            grid_w=[round(float(x), 4) for x in self.grid_w],
            politica_f=[round(float(x), 5) for x in self.politica_f],
            tau_ssp=[round(float(x), 2) for x in self.tau_ssp],
        )
        self.ruta_politica.parent.mkdir(parents=True, exist_ok=True)
        self.ruta_politica.write_text(json.dumps(asdict(pol), indent=2), encoding="utf-8")
        return pol

    def cargar_politica(self) -> bool:
        if not self.ruta_politica.exists():
            return False
        try:
            d = json.loads(self.ruta_politica.read_text(encoding="utf-8"))
            self.grid_w = np.asarray(d["grid_w"], dtype=float)
            self.politica_f = np.asarray(d["politica_f"], dtype=float)
            self.tau_ssp = np.asarray(d["tau_ssp"], dtype=float)
            self.n_estados = len(self.grid_w)
            return True
        except Exception:
            return False

    def consultar_politica(self, equidad_viva_usd: float, boveda_usd: float, principal_rescatado: bool) -> DecisionBellmanSSP:
        patrimonio = equidad_viva_usd + boveda_usd
        f_opt = float(np.interp(equidad_viva_usd, self.grid_w, self.politica_f))
        tau_est = float(np.interp(patrimonio, self.grid_w, self.tau_ssp))

        accion_cd = "MANTENER_INTERES_COMPUESTO"
        if (not principal_rescatado) and equidad_viva_usd >= self.w_ini * 2.5:
            accion_cd = f"CROSS_DOCKING_EXTRAER_${self.w_ini:.0f}_A_BOVEDA"
        elif patrimonio >= self.w_meta:
            accion_cd = "META_20X_ALCANZADA_ASEGURAR_BOVEDA"

        prob_ruina = round(max(0.01, min(0.50, 0.12 * (self.w_ini / max(equidad_viva_usd, 30.0)))), 3)
        return DecisionBellmanSSP(
            equidad_usd=round(equidad_viva_usd, 2),
            boveda_usd=round(boveda_usd, 2),
            fraccion_optima_pi=round(f_opt, 4),
            trades_esperados_a_20x=round(tau_est, 1),
            prob_ruina_condicional=prob_ruina,
            accion_cross_docking=accion_cd,
        )
