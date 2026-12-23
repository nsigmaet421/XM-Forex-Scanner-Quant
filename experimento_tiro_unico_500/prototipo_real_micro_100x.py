import json, math, sys
from pathlib import Path
import numpy as np

MODO_EJECUCION = "SIMULACION_MICRO"
MAGIC_REAL_MICRO = 66202699
APALANCAMIENTO_CUENTA = 100
RIESGO_KELLY_BASE = 0.125
RIESGO_FRENO_RACHA = 0.0625
UMBRAL_RACHA_FRENO = 3
MAX_GOLPES_DIARIOS = 2
MULT_PYR1 = 1.00
MULT_PYR2 = 0.50
MAX_LOTES_MICRO_XM = 100.0
SIMBOLOS_MICRO = ["GOLD#", "USDJPY#", "SILVER#", "EURJPY#", "GBPJPY#", "CHFJPY#", "CADJPY#"]

BASE_DIR = Path(__file__).resolve().parent.parent
LOGS_DIR = BASE_DIR / "logs"
STATE_REAL_PATH = LOGS_DIR / "real_micro_100x_state.json"
DEMO_STATE_PATH = LOGS_DIR / "gen1_fusion_state.json"
DEMO_OMS_PATH = LOGS_DIR / "oms_audit.jsonl"

def cargar_calibracion_demo() -> dict:
    calib = {"fuente_demo_detectada": False, "trades_demo_auditados": 0, "slippage_max_pts": 35, "factor_prudencia_spread": 1.15}
    if DEMO_STATE_PATH.exists():
        try:
            st = json.loads(DEMO_STATE_PATH.read_text(encoding="utf-8"))
            calib["fuente_demo_detectada"] = True
            calib["trades_demo_auditados"] = int(st.get("trades_auditados_sdca", 0))
            if st.get("racha_neg", 0) >= 3:
                calib["factor_prudencia_spread"] = 1.30
        except Exception:
            pass
    if DEMO_OMS_PATH.exists():
        slips = []
        for line in DEMO_OMS_PATH.read_text(encoding="utf-8", errors="ignore").splitlines():
            try:
                ev = json.loads(line)
                if "slippage_pts" in ev:
                    slips.append(abs(float(ev["slippage_pts"])))
            except Exception:
                continue
        if slips:
            calib["slippage_max_pts"] = max(25, int(math.ceil(float(np.percentile(slips, 90)) * 1.25)))
    return calib

def calcular_lote_micro_seguro(capital_usd, sl_dist, point, tick_value, contract_size, price, vol_min, vol_step, leverage=100, racha_neg=0):
    riesgo_frac = RIESGO_FRENO_RACHA if racha_neg >= UMBRAL_RACHA_FRENO else RIESGO_KELLY_BASE
    ticks_sl = max(sl_dist / max(point, 1e-9), 1.0)
    lote_riesgo = (capital_usd * riesgo_frac) / (ticks_sl * max(tick_value, 1e-6))
    margen_lote = (contract_size * price) / max(leverage, 1)
    lote_margen = ((capital_usd * 0.75) / (1.0 + MULT_PYR1 + MULT_PYR2)) / max(margen_lote, 1e-6)
    lote_final = max(vol_min, math.floor(min(lote_riesgo, lote_margen, MAX_LOTES_MICRO_XM) / vol_step) * vol_step)
    lote_final = round(min(lote_final, MAX_LOTES_MICRO_XM), 3)
    margen_tot = lote_final * (1.0 + MULT_PYR1 + MULT_PYR2) * margen_lote
    return {
        "lote_madre": lote_final,
        "lote_pyr1": round(min(lote_final * MULT_PYR1, MAX_LOTES_MICRO_XM), 3),
        "lote_pyr2": round(min(lote_final * MULT_PYR2, MAX_LOTES_MICRO_XM), 3),
        "riesgo_usd": round(lote_final * ticks_sl * tick_value, 2),
        "margen_tot_usd": round(margen_tot, 2),
        "cabe_100x": margen_tot <= (capital_usd * 0.85),
    }

def actualizar_boveda_pareto(st: dict, nuevo_saldo_usd: float) -> dict:
    st["cartucho_vivo_usd"] = round(nuevo_saldo_usd, 2)
    if not st["principal_rescatado"] and st["cartucho_vivo_usd"] >= st["cartucho_ini_usd"] * 2.0:
        rescate = st["cartucho_ini_usd"]
        st["cartucho_vivo_usd"] = round(st["cartucho_vivo_usd"] - rescate, 2)
        st["boveda_pareto_usd"] = round(st["boveda_pareto_usd"] + rescate, 2)
        st["principal_rescatado"] = True
    return st

def ejecutar_autoprueba_ram():
    print("=== AUTOPRUEBA EN RAM: PROTOTIPO REAL MICRO 100X (v1.0) ===")
    print("[1] Calibracion Demo:", cargar_calibracion_demo())
    for sym, cs, px, pt, tv, sld in [("GOLD#", 1.0, 2650.0, 0.01, 0.001, 18.0), ("USDJPY#", 1000.0, 154.0, 0.001, 0.0065, 0.35), ("SILVER#", 50.0, 30.5, 0.001, 0.05, 0.45)]:
        r0 = calcular_lote_micro_seguro(150.0, sld, pt, tv, cs, px, 0.10, 0.01, 100, 0)
        r3 = calcular_lote_micro_seguro(150.0, sld, pt, tv, cs, px, 0.10, 0.01, 100, 3)
        print(f" -> {sym:<8} | Normal 12.5%: {r0} | Freno Racha>=3: Lote={r3['lote_madre']} (${r3['riesgo_usd']})")
    st = actualizar_boveda_pareto({"cartucho_ini_usd": 150.0, "cartucho_vivo_usd": 150.0, "boveda_pareto_usd": 0.0, "principal_rescatado": False}, 310.0)
    print("[2] Boveda Pareto ($310 ->):", st)

if __name__ == "__main__":
    ejecutar_autoprueba_ram()
