import json, math
from pathlib import Path
import numpy as np

MODO_EJECUCION = "SIMULACION_MICRO"
MAGIC_REAL_MICRO = 66202699
APALANCAMIENTO_CUENTA = 100

# 1. CLASIFICACION ABC/XYZ (Solo activos Clase AX validados en Taguchi L9-3)
ACTIVOS_CLASE_AX = {
    "USDJPY#": {"prioridad": 1, "spread_max_pts": 22, "contrato_micro": 1000.0},
    "CADJPY#": {"prioridad": 2, "spread_max_pts": 42, "contrato_micro": 1000.0},
    "GBPJPY#": {"prioridad": 3, "spread_max_pts": 38, "contrato_micro": 1000.0},
}

# 2. PARAMETROS CAMPEON TAGUCHI L9-3 + BELLMAN MDP + TOC DBR
KER_MIN = 0.28
VOL_REL_MIN = 1.15
MULT_PYR1 = 1.80
MULT_PYR2 = 0.90
CUSUM_K = 2.60
BUFFER_TOC_MARGEN = 0.30
MAX_LOTES_TICKET_MICRO = 100.0
MAX_SPLITS_ORDEN = 5

GRID_W_BELLMAN = np.array([100.0, 150.0, 250.0, 450.0, 900.0, 2000.0])
PI_F_BELLMAN = np.array([0.135, 0.173, 0.226, 0.230, 0.215, 0.150])

def intensidad_hawkes_jpy(perdidas_recientes_min: list, alpha: float = 0.45, beta: float = 0.03) -> float:
    """Calcula contagio cruzado entre pares JPY (USDJPY, CADJPY, GBPJPY)."""
    return sum(alpha * math.exp(-beta * max(dt_min, 0.0)) for dt_min in perdidas_recientes_min)

def evt_cola_extrema(retornos_r: list, umbral_u: float = -0.8) -> float:
    """Estima factor de castigo por colas pesadas (Peaks Over Threshold)."""
    excesos = [abs(r - umbral_u) for r in retornos_r if r < umbral_u]
    if len(excesos) < 3:
        return 1.0
    media_exc = float(np.mean(excesos))
    return round(min(1.35, 1.0 + 0.25 * media_exc), 3)

def planificar_mrp_crp(sym: str, capital_usd: float, sl_dist: float, point: float,
                       tick_val_std: float, spread_pts: int, cusum_neg: float = 0.0,
                       perdidas_jpy_min: list = None, retornos_hist: list = None) -> dict:
    """APICS MRP/CRP + Poka-Yoke + TOC Drum-Buffer-Rope."""
    if sym not in ACTIVOS_CLASE_AX:
        return {"autorizado": False, "motivo": "POKA-YOKE: Activo fuera de Clase AX"}
    cfg = ACTIVOS_CLASE_AX[sym]
    if spread_pts > cfg["spread_max_pts"]:
        return {"autorizado": False, "motivo": f"POKA-YOKE: Spread {spread_pts} > {cfg['spread_max_pts']}"}

    # MPS Bellman + Amortiguadores Hawkes, CUSUM y EVT
    f_base = float(np.interp(capital_usd, GRID_W_BELLMAN, PI_F_BELLMAN))
    lam_hawkes = intensidad_hawkes_jpy(perdidas_jpy_min or [])
    castigo_evt = evt_cola_extrema(retornos_hist or [])
    factor_seg = 1.0
    if cusum_neg > CUSUM_K or lam_hawkes > 0.65:
        factor_seg *= 0.50
    f_opt = round((f_base * factor_seg) / castigo_evt, 4)

    # CRP Mochila de Margen 1:100 con Buffer TOC del 30%
    ticks_sl = max(sl_dist / max(point, 1e-9), 1.0)
    tv_micro = max(tick_val_std / 100.0, 1e-5)
    margen_usable = capital_usd * (1.0 - BUFFER_TOC_MARGEN)
    lote_riesgo = (capital_usd * f_opt) / (ticks_sl * tv_micro)
    lote_crp = margen_usable / (10.0 * (1.0 + MULT_PYR1 + MULT_PYR2))
    techo_total = MAX_LOTES_TICKET_MICRO * MAX_SPLITS_ORDEN

    lote_madre = max(0.10, math.floor(min(lote_riesgo, lote_crp, techo_total) * 100) / 100.0)
    hito_sop = "MIGRAR_A_STANDARD_5X" if capital_usd >= 750.0 else "OPERAR_MICRO_100X"

    return {
        "autorizado": True,
        "sym": sym,
        "hito_sop": hito_sop,
        "f_efectiva": f_opt,
        "hawkes_lambda": round(lam_hawkes, 3),
        "evt_factor": castigo_evt,
        "lote_madre": round(lote_madre, 2),
        "tickets_split": math.ceil(lote_madre / MAX_LOTES_TICKET_MICRO),
        "lote_pyr1": round(min(lote_madre * MULT_PYR1, techo_total), 2),
        "lote_pyr2": round(min(lote_madre * MULT_PYR2, techo_total), 2),
        "riesgo_usd": round(lote_madre * ticks_sl * tv_micro, 2),
    }

def cross_docking_pareto(st: dict, nuevo_saldo_usd: float) -> dict:
    """Cross-Docking logistico: extrae principal ($150 USD) al cruzar 2.5x ($375 USD)."""
    st["cartucho_vivo_usd"] = round(nuevo_saldo_usd, 2)
    if not st["principal_rescatado"] and st["cartucho_vivo_usd"] >= st["cartucho_ini_usd"] * 2.5:
        rescate = st["cartucho_ini_usd"]
        st["cartucho_vivo_usd"] = round(st["cartucho_vivo_usd"] - rescate, 2)
        st["boveda_pareto_usd"] = round(st["boveda_pareto_usd"] + rescate, 2)
        st["principal_rescatado"] = True
    return st

def autoprueba_v3():
    print("=== AUTOPRUEBA APICS + SCOR + HAWKES + EVT + TAGUCHI L9-3 (v3.0) ===")
    print("[1] Normal USDJPY# ($150):", planificar_mrp_crp("USDJPY#", 150.0, 0.35, 0.001, 0.65, 14))
    print("[2] Contagio Hawkes CADJPY#:", planificar_mrp_crp("CADJPY#", 150.0, 0.35, 0.001, 0.65, 25, perdidas_jpy_min=[5, 18]))
    print("[3] Poka-Yoke GOLD# (Clase CZ):", planificar_mrp_crp("GOLD#", 150.0, 18.0, 0.01, 0.10, 26))
    print("[4] Hito S&OP 5x ($800 USD):", planificar_mrp_crp("USDJPY#", 800.0, 0.35, 0.001, 0.65, 14))
    st = cross_docking_pareto({"cartucho_ini_usd": 150.0, "cartucho_vivo_usd": 150.0, "boveda_pareto_usd": 0.0, "principal_rescatado": False}, 380.0)
    print("[5] Cross-Docking 2.5x ($380 ->):", st)

if __name__ == "__main__":
    autoprueba_v3()
