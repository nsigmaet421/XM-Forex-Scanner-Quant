"""
LADRILLO 13B: AUDITOR CUASI-MONTE CARLO DE SOBOL (SECUENCIAS DE BAJA DISCREPANCIA)
"""
from typing import List
import numpy as np
from scipy.stats import qmc

def auditar_sobol_qmc(retornos_por_trade: List[float], n_potencia_2: int = 12, horizonte_trades: int = 55) -> dict:
    """Ejecuta 2^n_potencia_2 trayectorias Cuasi-Monte Carlo de Sobol."""
    rets = np.asarray(retornos_por_trade, dtype=float)
    if len(rets) < 5:
        return {"rutas_sobol": 0, "prob_ruina": 0.0, "prob_rescate_principal": 0.0, "prob_meta_20x": 0.0}

    sampler = qmc.Sobol(d=horizonte_trades, scramble=True, seed=2026)
    u_mat = sampler.random_base2(m=n_potencia_2)
    idx_mat = np.clip(np.floor(u_mat * len(rets)).astype(int), 0, len(rets) - 1)

    n_rutas = idx_mat.shape[0]
    ruina = rec = meta20 = 0
    finals = []
    for i in range(n_rutas):
        eq = 150.0
        bov = 0.0
        resc = False
        for r_step in rets[idx_mat[i]]:
            eq = max(0.0, eq * (1.0 + float(r_step)))
            if (not resc) and eq >= 375.0:
                bov += 150.0
                eq -= 150.0
                resc = True
            if eq < 25.0:
                ruina += 1
                break
        tot = eq + bov
        finals.append(tot * 20.0)
        if resc or tot >= 375.0:
            rec += 1
        if tot >= 3000.0:
            meta20 += 1

    return {
        "rutas_sobol": n_rutas,
        "prob_ruina": round(100.0 * ruina / n_rutas, 2),
        "prob_rescate_principal": round(100.0 * rec / n_rutas, 1),
        "prob_meta_20x": round(100.0 * meta20 / n_rutas, 1),
        "mediana_mxn": round(float(np.median(finals)), 2),
    }
