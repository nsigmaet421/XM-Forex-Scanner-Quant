import sys
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss
from sklearn.model_selection import KFold

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

class PurgedKFoldEmbargo:
    def __init__(self, n_splits: int = 5, pct_embargo: float = 0.01):
        self.n_splits = n_splits
        self.pct_embargo = pct_embargo

    def split(self, X, t1):
        n_samples = len(X)
        indices = np.arange(n_samples)
        embargo = int(np.ceil(n_samples * self.pct_embargo))
        kf = KFold(n_splits=self.n_splits, shuffle=False)
        for train_idx, test_idx in kf.split(indices):
            test_start, test_end = test_idx[0], test_idx[-1]
            antes_idx = train_idx[train_idx < test_start]
            antes_validos = antes_idx[t1[antes_idx] < test_start]
            despues_validos = train_idx[train_idx > (test_end + embargo)]
            yield np.concatenate([antes_validos, despues_validos]), test_idx

class DetectorCausalLiNGAM:
    def __init__(self, umbral_independencia: float = 0.05, umbral_peso: float = 0.08):
        self.umbral_independencia = umbral_independencia
        self.umbral_peso = umbral_peso

    @staticmethod
    def _medida_independencia_no_gaussiana(x, y) -> float:
        x_std = (x - np.mean(x)) / (np.std(x) + 1e-12)
        y_std = (y - np.mean(y)) / (np.std(y) + 1e-12)
        c1 = abs(np.corrcoef(x_std, y_std)[0, 1])
        c2 = abs(np.corrcoef(np.tanh(x_std), y_std)[0, 1])
        c3 = abs(np.corrcoef(x_std, np.tanh(y_std))[0, 1])
        return float(max(c1, c2, c3))

    def estimar_matriz_adyacencia(self, df_vars: pd.DataFrame) -> tuple:
        X = df_vars.values.astype(float)
        X = (X - np.mean(X, axis=0)) / (np.std(X, axis=0) + 1e-12)
        _, p = X.shape
        U = list(range(p))
        orden_causal = []
        R = X.copy()
        while len(U) > 1:
            mejor_var, menor_dep = None, np.inf
            for i in U:
                dep_total = 0.0
                for j in U:
                    if i == j: continue
                    beta = np.cov(R[:, j], R[:, i])[0, 1] / (np.var(R[:, i]) + 1e-12)
                    res_j = R[:, j] - beta * R[:, i]
                    dep_total += self._medida_independencia_no_gaussiana(R[:, i], res_j)
                if dep_total < menor_dep:
                    menor_dep, mejor_var = dep_total, i
            orden_causal.append(mejor_var)
            U.remove(mejor_var)
            for j in U:
                beta = np.cov(R[:, j], R[:, mejor_var])[0, 1] / (np.var(R[:, mejor_var]) + 1e-12)
                R[:, j] = R[:, j] - beta * R[:, mejor_var]
        orden_causal.append(U[0])

        B = np.zeros((p, p))
        for idx, target in enumerate(orden_causal):
            if idx == 0: continue
            ancestros = orden_causal[:idx]
            coef = np.linalg.lstsq(X[:, ancestros], X[:, target], rcond=None)[0]
            for a_idx, anc in enumerate(ancestros):
                if abs(coef[a_idx]) >= self.umbral_peso:
                    B[target, anc] = coef[a_idx]
        return B, orden_causal

    def auditar_colliders(self, df_vars: pd.DataFrame, col_objetivo: str) -> dict:
        cols = list(df_vars.columns)
        idx_y = cols.index(col_objetivo)
        B, orden = self.estimar_matriz_adyacencia(df_vars)
        causas_y = [cols[j] for j in range(len(cols)) if abs(B[idx_y, j]) > 0]
        colliders, validas = [], []
        for z_name in cols:
            if z_name == col_objetivo: continue
            idx_z = cols.index(z_name)
            if abs(B[idx_z, idx_y]) > 0:
                colliders.append(z_name)
            else:
                validas.append(z_name)
        return {
            "Orden_Causal_Topologico": [cols[i] for i in orden],
            "Causas_Directas_Objetivo": causas_y,
            "COLLIDERS_O_EFECTOS_PROHIBIDOS": colliders,
            "VARIABLES_CAUSALMENTE_VALIDAS": validas,
        }
def ejecutar_filtro_causal_completo(df_features: pd.DataFrame, y_binario: np.ndarray, t1_indices: np.ndarray) -> dict:
    df_estudio = df_features.copy()
    df_estudio["TARGET_Y"] = np.asarray(y_binario, dtype=float)

    detector = DetectorCausalLiNGAM(umbral_peso=0.08)
    auditoria_dag = detector.auditar_colliders(df_estudio, col_objetivo="TARGET_Y")
    vars_seguras = auditoria_dag["VARIABLES_CAUSALMENTE_VALIDAS"]

    if not vars_seguras:
        return {"Estado": "ALERTA: Ninguna variable supero el filtro causal.", "Auditoria_Causal": auditoria_dag}

    X_seguro = df_features[vars_seguras].values
    y = np.asarray(y_binario, dtype=int)
    t1 = np.asarray(t1_indices, dtype=int)

    pkf = PurgedKFoldEmbargo(n_splits=5, pct_embargo=0.02)
    oof_probs = np.zeros(len(y))
    oof_mask = np.zeros(len(y), dtype=bool)
    importancia_pfi = {col: [] for col in vars_seguras}
    rng = np.random.default_rng(42)

    for train_idx, test_idx in pkf.split(X_seguro, t1):
        if len(train_idx) < 30:
            continue
        modelo = LogisticRegression(C=0.5, max_iter=500)
        modelo.fit(X_seguro[train_idx], y[train_idx])
        probs = modelo.predict_proba(X_seguro[test_idx])[:, 1]
        oof_probs[test_idx] = probs
        oof_mask[test_idx] = True
        loss_base = log_loss(y[test_idx], probs, labels=[0, 1])

        for j, col in enumerate(vars_seguras):
            X_perm = X_seguro[test_idx].copy()
            X_perm[:, j] = rng.permutation(X_perm[:, j])
            probs_perm = modelo.predict_proba(X_perm)[:, 1]
            importancia_pfi[col].append(log_loss(y[test_idx], probs_perm, labels=[0, 1]) - loss_base)

    loss_modelo = float(log_loss(y[oof_mask], oof_probs[oof_mask], labels=[0, 1]))
    prob_naive = np.full(int(np.sum(oof_mask)), float(np.mean(y[oof_mask])))
    loss_naive = float(log_loss(y[oof_mask], prob_naive, labels=[0, 1]))

    ranking_pfi = {col: round(float(np.mean(vals)), 5) for col, vals in importancia_pfi.items()}
    vars_aprobadas = [col for col, imp in ranking_pfi.items() if imp > 0.0005]

    return {
        "Auditoria_Causal": auditoria_dag,
        "LogLoss_Modelo_Causal": round(loss_modelo, 4),
        "LogLoss_Naive_Azar": round(loss_naive, 4),
        "Supera_Modelo_Ingenuo": bool(loss_modelo < loss_naive),
        "Importancia_PFI_OutOfSample": ranking_pfi,
        "FEATURES_FINALES_APROBADAS": vars_aprobadas,
    }

def metrologia_causal_lingam() -> None:
    rng = np.random.default_rng(99)
    N = 1500
    u_x = rng.standard_t(df=4, size=N)
    u_y = rng.standard_t(df=4, size=N)
    u_z = rng.standard_t(df=4, size=N)

    senal_real_X = u_x
    retorno_Y = 0.65 * senal_real_X + u_y
    y_bin = (retorno_Y > 0).astype(int)
    trampa_collider_Z = 0.8 * senal_real_X + 0.9 * retorno_Y + 0.3 * u_z
    ruido_W = rng.standard_t(df=4, size=N)

    df_X = pd.DataFrame({
        "Senal_Volatilidad_X": senal_real_X,
        "Trampa_Collider_Z": trampa_collider_Z,
        "Indicador_Ruido_W": ruido_W,
    })
    t1 = np.clip(np.arange(N) + 6, 0, N - 1)
    rep = ejecutar_filtro_causal_completo(df_X, y_bin, t1)

    assert "Trampa_Collider_Z" in rep["Auditoria_Causal"]["COLLIDERS_O_EFECTOS_PROHIBIDOS"], f"Fallo deteccion collider: {rep}"
    assert "Senal_Volatilidad_X" in rep["FEATURES_FINALES_APROBADAS"], f"Fallo aprobacion causa real: {rep}"
    assert "Indicador_Ruido_W" not in rep["FEATURES_FINALES_APROBADAS"], f"Fallo filtro ruido: {rep}"

    print("=" * 102)
    print(" [METROLOGIA DIRECT-LINGAM + PURGED K-FOLD PFI: 3/3 PASS] (FACTOR MIRAGE 2026)")
    print("=" * 102)
    print(f"  * Orden Causal Descubierto : {rep['Auditoria_Causal']['Orden_Causal_Topologico']}")
    print(f"  * Colliders Prohibidos     : {rep['Auditoria_Causal']['COLLIDERS_O_EFECTOS_PROHIBIDOS']} [EXPULSADO]")
    print(f"  * Features Aprobadas (PFI) : {rep['FEATURES_FINALES_APROBADAS']} (LogLoss={rep['LogLoss_Modelo_Causal']} < Naive={rep['LogLoss_Naive_Azar']})")
    print("=" * 102)

if __name__ == "__main__":
    metrologia_causal_lingam()
