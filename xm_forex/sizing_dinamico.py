"""
Wrapper Aislado de Sizing Dinamico y Escudo de Regimen (Propuesta A).
Combina:
  - Volatilidad Rugosa RFSV (rough_vol.py) + Ridge
  - Termometro Horario UTC (medidor_volatilidad_liquidacion.py v2.0)
  - Fisica exacta XM Ultra Low Micro ($3,000 MXN, 1:100, hasta 3 activos con tope 8% margen/activo)
100% aislado: NO modifica main.py, decide.py ni risk.py mientras corre v15.1 en Demo.
"""
import numpy as np
import pandas as pd
from xm_forex.rough_vol import compute_rough_vol_features

def compute_dynamic_lot(pair, entry_price, sl_price, balance_mxn=3000.0, usdmxn=19.80,
                        base_risk_mxn=35.0, max_margin_pct_per_asset=0.08,
                        df_m1=None, tod_regime="NORMAL", safety_prob=0.90):
    if str(tod_regime).upper() == "EXPLOSIVO":
        return {"lot": 0.0, "blocked": True, "reason": "Regimen diario UTC EXPLOSIVO (>=P85)", "margin_pct": 0.0}
    if float(safety_prob) < 0.85:
        return {"lot": 0.0, "blocked": True, "reason": f"Safety M1 baja ({safety_prob:.2f} < 0.85)", "margin_pct": 0.0}

    pip = 0.01 if "JPY" in pair else 0.0001
    stop_pips = abs(float(entry_price) - float(sl_price)) / pip
    if stop_pips <= 0.5:
        return {"lot": 0.0, "blocked": True, "reason": "Stop Loss invalido", "margin_pct": 0.0}

    vol_mult = 1.0
    if df_m1 is not None and len(df_m1) >= 120:
        rv_df = compute_rough_vol_features(df_m1.tail(200))
        pred_sd = float(rv_df["rfsv_pred_sd"].iloc[-1])
        med_sd = float(rv_df["rfsv_pred_sd"].median())
        if pred_sd > 0 and med_sd > 0:
            vol_mult = float(np.clip(med_sd / pred_sd, 0.75, 1.15))

    if str(tod_regime).upper() == "MOVIDO":
        vol_mult *= 0.85

    adj_risk_mxn = float(base_risk_mxn) * vol_mult
    margin_1micro = (1000.0 / 100.0) * float(usdmxn)
    pip_val_1micro = (1000.0 * pip / float(entry_price)) * float(usdmxn)

    lot_by_risk = adj_risk_mxn / (stop_pips * pip_val_1micro)
    max_lot_margin = (float(balance_mxn) * float(max_margin_pct_per_asset)) / margin_1micro

    final_lot = round(max(0.01, min(lot_by_risk, max_lot_margin)), 2)
    margin_used = final_lot * margin_1micro
    margin_pct = (margin_used / max(1.0, float(balance_mxn))) * 100.0

    return {
        "lot": final_lot,
        "blocked": False,
        "reason": f"OK (vol_mult={vol_mult:.2f}, reg={tod_regime})",
        "risk_mxn": round(final_lot * stop_pips * pip_val_1micro, 2),
        "margin_mxn": round(margin_used, 2),
        "margin_pct": round(margin_pct, 2),
    }
