import json, math, sys
from pathlib import Path
import numpy as np

MODO_EJECUCION = "SIMULACION_MICRO"
MAGIC_REAL_MICRO = 66202699
APALANCAMIENTO_CUENTA = 100

# Parametros Campeon Robusto Taguchi L9-3 (S/N = 10.99 dB | Max DD Ruido = 7.9%)
PARES_PARETO_80_20 = ["USDJPY#", "CADJPY#", "GBPJPY#"]
KER_MIN = 0.28
VOL_REL_MIN = 1.15
MULT_PYR1 = 1.80
MULT_PYR2 = 0.90
CUSUM_K = 2.60
BUFFER_TOC_MARGEN = 0.30        # 30% margen intocable (Drum-Buffer-Rope)
MAX_LOTES_TICKET_MICRO = 100.0  # Techo fisico por ticket XM Ultra Low Micro
MAX_SPLITS_ORDEN = 5            # Permite hasta 500 lotes Micro dividiendo tickets

BASE_DIR = Path(__file__).resolve().parent.parent
LOGS_DIR = BASE_DIR / "logs"
DEMO_STATE_PATH = LOGS_DIR / "gen1_fusion_state.json"

# Tabla de Politica Optima Bellman MDP pi*(W_t) resuelta en RAM
GRID_W_BELLMAN = np.array([100.0, 150.0, 250.0, 450.0, 900.0, 2000.0])
PI_F_BELLMAN = np.array([0.135, 0.173, 0.226, 0.230, 0.215, 0.150])

def fraccion_optima_bellman(equidad_usd: float, cusum_neg: float = 0.0) -> float:
    f = float(np.interp(equidad_usd, GRID_W_BELLMAN, PI_F_BELLMAN))
    return round(f * 0.50 if cusum_neg > CUSUM_K else f, 4)

def asignar_mochila_toc_100x(capital_usd, sl_dist, point, tick_value_std, leverage=100, cusum_neg=0.0):
    f_opt = fraccion_optima_bellman(capital_usd, cusum_neg)
    ticks_sl = max(sl_dist / max(point, 1e-9), 1.0)
    tv_micro = max(tick_value_std / 100.0, 1e-5)

    # Knapsack con Buffer TOC (70% margen usable) y techo multi-ticket XM Micro
    margen_usable = capital_usd * (1.0 - BUFFER_TOC_MARGEN)
    lote_riesgo = (capital_usd * f_opt) / (ticks_sl * tv_micro)
    lote_margen = margen_usable / (10.0 * (1.0 + MULT_PYR1 + MULT_PYR2))
    techo_total = MAX_LOTES_TICKET_MICRO * MAX_SPLITS_ORDEN

    lote_madre = max(0.10, math.floor(min(lote_riesgo, lote_margen, techo_total) * 100) / 100.0)
    tickets_necesarios = math.ceil(lote_madre / MAX_LOTES_TICKET_MICRO)
    return {
        "f_bellman": f_opt,
        "lote_madre_total": round(lote_madre, 2),
        "tickets_split": tickets_necesarios,
        "lote_pyr1": round(min(lote_madre * MULT_PYR1, techo_total), 2),
        "lote_pyr2": round(min(lote_madre * MULT_PYR2, techo_total), 2),
        "riesgo_usd": round(lote_madre * ticks_sl * tv_micro, 2),
    }

def autoprueba_v2():
    print("=== PROTOTIPO INDUSTRIAL v2.0 (BELLMAN MDP + TAGUCHI L9-3 + TOC DBR) ===")
    print("Universo Pareto 80/20:", PARES_PARETO_80_20)
    for eq in [150.0, 300.0, 750.0, 1500.0]:
        res_ok = asignar_mochila_toc_100x(eq, 0.35, 0.001, 0.65, 100, cusum_neg=0.0)
        res_cu = asignar_mochila_toc_100x(eq, 0.35, 0.001, 0.65, 100, cusum_neg=3.0)
        print(f" -> Equidad ${eq:>6.1f} | Normal: {res_ok} | Alerta CUSUM: f={res_cu['f_bellman']*100:.1f}%")

if __name__ == "__main__":
    autoprueba_v2()
