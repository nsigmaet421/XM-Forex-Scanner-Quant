import sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from quant_lab.filtro_causal_purged_cv import ejecutar_filtro_causal_completo
from quant_lab.riesgo_multiactivo_hrp import MotorRiesgoMultiActivoHRP
from quant_lab.auditoria_pbo_dsr import AuditoriaCuantitativaPBO_DSR

def auditar_planta_integrada_h1() -> None:
    activos = {"GOLD": 100.0, "OILCash": 100.0, "US30Cash": 1.0}
    dfs = {s: pd.read_csv(f"quant_lab/data_cache/{s}_H1.csv").iloc[-800:].reset_index(drop=True) for s in activos}

    # 1. Auditoria Causal + Purged K-Fold sobre GOLD# H1 real
    df_g = dfs["GOLD"]
    sig = MotorRiesgoMultiActivoHRP.volatilidad_yang_zhang_pips(df_g, 100.0, ventana=20)[0]
    mom = ((df_g["close"] - df_g["close"].shift(8)) * 100.0 / max(sig, 1.0)).fillna(0.0)
    rng_rel = ((df_g["high"] - df_g["low"]) * 100.0 / max(sig, 1.0)).fillna(0.0)
    y_bin = (df_g["close"].shift(-8) < df_g["close"]).fillna(False).astype(int).values
    t1 = np.clip(np.arange(len(df_g)) + 8, 0, len(df_g) - 1)
    rep_causal = ejecutar_filtro_causal_completo(pd.DataFrame({"Mom_8h": mom, "Rango_H1": rng_rel}), y_bin, t1)

    # 2. Asignacion HRP + Poka-Yoke (1.5% sobre $896.60 USD)
    rets = pd.DataFrame({s: np.log(d["close"] / d["close"].shift(1)).fillna(0.0) for s, d in dfs.items()})
    motor_hrp = MotorRiesgoMultiActivoHRP(riesgo_total_pct=0.015, k_sl=1.5)
    pesos = motor_hrp.calcular_pesos_hrp(rets.iloc[-120:])

    print("=" * 102)
    print(" ORQUESTADOR INTEGRADO H1 (CAUSAL LINGAM + PURGED CV + HRP) | DATOS REALES DATA_CACHE")
    print("=" * 102)
    print(f"  1. Variables Causales GOLD# H1 : {rep_causal['Auditoria_Causal']['VARIABLES_CAUSALMENTE_VALIDAS']} (Colliders={rep_causal['Auditoria_Causal']['COLLIDERS_O_EFECTOS_PROHIBIDOS']})")
    print(f"  2. Pesos Riesgo HRP (3 Motores): {pesos}")
    print("=" * 102)

if __name__ == "__main__":
    auditar_planta_integrada_h1()
