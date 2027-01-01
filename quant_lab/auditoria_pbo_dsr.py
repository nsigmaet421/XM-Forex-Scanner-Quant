import sys
from itertools import combinations
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

class AuditoriaCuantitativaPBO_DSR:
    """
    Implementacion exacta y vectorizada de:
    1) Combinatorially Symmetric Cross-Validation (CSCV) -> PBO (Bailey et al., 2015)
    2) Deflated Sharpe Ratio (DSR) & Implied Independent Trials (Bailey & Lopez de Prado, 2014)
    """

    def __init__(self, S: int = 16, periodos_anual: int = 252, umbral_pbo: float = 0.05, umbral_dsr: float = 0.95):
        if S % 2 != 0:
            raise ValueError("S debe ser un numero par (recomendado S=16 para 12,780 combinaciones).")
        self.S = S
        self.periodos_anual = periodos_anual
        self.umbral_pbo = umbral_pbo
        self.umbral_dsr = umbral_dsr

    @staticmethod
    def _sharpe_vectorizado(matriz_retornos: np.ndarray) -> np.ndarray:
        media = np.mean(matriz_retornos, axis=0)
        std = np.std(matriz_retornos, axis=0, ddof=1)
        return np.where(std > 1e-12, media / std, 0.0)

    def ejecutar_cscv_pbo(self, M: np.ndarray) -> dict:
        T_orig, N = M.shape
        if N < 10:
            raise ValueError("Se requieren al menos N >= 10 configuraciones probadas para granularidad de rangos.")

        resto = T_orig % self.S
        if resto != 0:
            M = M[resto:, :]
        T = M.shape[0]
        tam_bloque = T // self.S
        bloques = M.reshape(self.S, tam_bloque, N)

        n_obs_sub = (self.S // 2) * tam_bloque
        sum_bloques = np.sum(bloques, axis=1)
        sum_sq_bloques = np.sum(bloques ** 2, axis=1)
        total_sum = np.sum(sum_bloques, axis=0)
        total_sum_sq = np.sum(sum_sq_bloques, axis=0)

        combos = list(combinations(range(self.S), self.S // 2))
        n_combos = len(combos)

        sr_is_opt = np.zeros(n_combos)
        sr_oos_opt = np.zeros(n_combos)
        logits = np.zeros(n_combos)

        for idx, c in enumerate(combos):
            c_idx = list(c)
            s_is = np.sum(sum_bloques[c_idx], axis=0)
            sq_is = np.sum(sum_sq_bloques[c_idx], axis=0)
            mean_is = s_is / n_obs_sub
            var_is = (sq_is - (s_is ** 2) / n_obs_sub) / max(n_obs_sub - 1, 1)
            sr_is = np.where(var_is > 1e-18, mean_is / np.sqrt(np.maximum(var_is, 1e-18)), -np.inf)

            s_oos = total_sum - s_is
            sq_oos = total_sum_sq - sq_is
            mean_oos = s_oos / n_obs_sub
            var_oos = (sq_oos - (s_oos ** 2) / n_obs_sub) / max(n_obs_sub - 1, 1)
            sr_oos = np.where(var_oos > 1e-18, mean_oos / np.sqrt(np.maximum(var_oos, 1e-18)), -np.inf)

            n_star = int(np.argmax(sr_is))
            sr_is_opt[idx] = sr_is[n_star]
            sr_oos_opt[idx] = sr_oos[n_star]

            ranks_oos = stats.rankdata(sr_oos, method="average")
            omega_bar = np.clip(ranks_oos[n_star] / (N + 1.0), 1e-6, 1.0 - 1e-6)
            logits[idx] = np.log(omega_bar / (1.0 - omega_bar))

        pbo = float(np.mean(logits < 0.0))
        prob_perdida_oos = float(np.mean(sr_oos_opt < 0.0))
        slope, _, _, _, _ = stats.linregress(sr_is_opt, sr_oos_opt)

        return {
            "PBO": round(pbo, 4),
            "Prob_Perdida_OOS": round(prob_perdida_oos, 4),
            "Pendiente_Degradacion_Beta": round(float(slope), 4),
            "SR_IS_Promedio_Anual": round(float(np.mean(sr_is_opt) * np.sqrt(self.periodos_anual)), 3),
            "SR_OOS_Promedio_Anual": round(float(np.mean(sr_oos_opt) * np.sqrt(self.periodos_anual)), 3),
            "Combinaciones_Evaluadas": n_combos,
            "Logits": logits,
        }

    def estimar_intentos_independientes(self, M: np.ndarray) -> tuple:
        _, M_trials = M.shape
        if M_trials <= 1:
            return 1.0, 0.0
        corr_matrix = np.nan_to_num(np.corrcoef(M, rowvar=False), nan=0.0)
        np.fill_diagonal(corr_matrix, 1.0)
        suma_off_diag = np.sum(corr_matrix) - M_trials
        rho_hat = float(np.clip(suma_off_diag / (M_trials * (M_trials - 1.0)), 0.0, 1.0))
        n_hat = float(rho_hat + (1.0 - rho_hat) * M_trials)
        return n_hat, rho_hat

    def calcular_dsr(self, M: np.ndarray) -> dict:
        T, N_total = M.shape
        sr_todos = self._sharpe_vectorizado(M)
        idx_mejor = int(np.argmax(sr_todos))
        sr_mejor = float(sr_todos[idx_mejor])
        serie_mejor = M[:, idx_mejor]

        n_hat, rho_hat = self.estimar_intentos_independientes(M)
        var_sr = float(np.var(sr_todos, ddof=1))
        emc = 0.5772156649015329

        if n_hat > 1.0 and var_sr > 0:
            z1 = stats.norm.ppf(1.0 - 1.0 / n_hat)
            z2 = stats.norm.ppf(1.0 - (1.0 / n_hat) * np.exp(-1.0))
            sr_0 = float(np.sqrt(var_sr) * ((1.0 - emc) * z1 + emc * z2))
        else:
            sr_0 = 0.0

        gamma_3 = float(stats.skew(serie_mejor, bias=False))
        gamma_4 = float(stats.kurtosis(serie_mejor, fisher=False, bias=False))

        denominador_sq = max(1.0 - gamma_3 * sr_mejor + ((gamma_4 - 1.0) / 4.0) * (sr_mejor ** 2), 1e-12)
        estadistico_z = ((sr_mejor - sr_0) * np.sqrt(T - 1.0)) / np.sqrt(denominador_sq)
        dsr = float(stats.norm.cdf(estadistico_z))

        return {
            "Mejor_Config_Columna": idx_mejor,
            "SR_Observado_Anual": round(float(sr_mejor * np.sqrt(self.periodos_anual)), 3),
            "SR0_Umbral_Azar_Anual": round(float(sr_0 * np.sqrt(self.periodos_anual)), 3),
            "Ensayos_Totales_M": N_total,
            "Correlacion_Media_Rho": round(rho_hat, 4),
            "Ensayos_Independientes_N_hat": round(n_hat, 1),
            "Asimetria_Skew": round(gamma_3, 3),
            "Curtosis_Total": round(gamma_4, 3),
            "DSR_Probabilidad": round(dsr, 4),
        }

    def auditar_sistema(self, M: np.ndarray) -> dict:
        res_pbo = self.ejecutar_cscv_pbo(M)
        res_dsr = self.calcular_dsr(M)

        pasa_pbo = res_pbo["PBO"] <= self.umbral_pbo
        pasa_dsr = res_dsr["DSR_Probabilidad"] >= self.umbral_dsr

        if pasa_pbo and pasa_dsr:
            dictamen = "APROBADO: Estrategia robusta con validez estadistica."
        elif not pasa_pbo and not pasa_dsr:
            dictamen = "RECHAZADO (CRITICO): Alto Overfitting (PBO) y falso positivo (DSR)."
        elif not pasa_pbo:
            dictamen = "RECHAZADO (PBO): Degradacion severa fuera de muestra (Overfit)."
        else:
            dictamen = "RECHAZADO (DSR): El Sharpe no supera el umbral de pruebas multiples / colas pesadas."

        n_tot = M.shape[1]
        parada_optima = int(np.ceil(n_tot / np.e))

        return {
            "DICTAMEN": dictamen,
            "Regla_Parada_Optima_1_e": f"Evaluar primeras {parada_optima} de {n_tot} configs y parar al superarlas",
            "Metricas_CSCV_PBO": {k: v for k, v in res_pbo.items() if k != "Logits"},
            "Metricas_DSR": res_dsr,
        }

def metrologia_pbo_dsr() -> None:
    rng = np.random.default_rng(123)
    T, N = 960, 40
    auditor = AuditoriaCuantitativaPBO_DSR(S=16, periodos_anual=252, umbral_pbo=0.05, umbral_dsr=0.95)

    # 1. Prueba negativa: Ruido puro (debe RECHAZAR)
    m_ruido = rng.normal(0.0, 0.01, size=(T, N))
    rep_ruido = auditor.auditar_sistema(m_ruido)
    assert "RECHAZADO" in rep_ruido["DICTAMEN"], f"Fallo metrologia ruido: {rep_ruido}"

    # 2. Prueba positiva: Estrategia con edge genuino (debe APROBAR)
    medias = np.linspace(-0.0005, 0.0025, N)`n    m_edge = rng.normal(medias, 0.01, size=(T, N))
    rep_edge = auditor.auditar_sistema(m_edge)
    assert "APROBADO" in rep_edge["DICTAMEN"], f"Fallo metrologia edge: {rep_edge}"

    print("=" * 102)
    print(" [METROLOGIA CSCV-PBO + DSR: 2/2 PASS] BAILEY & LOPEZ DE PRADO (2014 / 2015)")
    print("=" * 102)
    print(f"  1. Ruido Puro (40 trials)  -> PBO={rep_ruido['Metricas_CSCV_PBO']['PBO']:.4f} | DSR={rep_ruido['Metricas_DSR']['DSR_Probabilidad']:.4f} -> {rep_ruido['DICTAMEN']}")
    print(f"  2. Edge Genuino (40 trials)-> PBO={rep_edge['Metricas_CSCV_PBO']['PBO']:.4f} | DSR={rep_edge['Metricas_DSR']['DSR_Probabilidad']:.4f} -> {rep_edge['DICTAMEN']}")
    print("=" * 102)

if __name__ == "__main__":
    metrologia_pbo_dsr()