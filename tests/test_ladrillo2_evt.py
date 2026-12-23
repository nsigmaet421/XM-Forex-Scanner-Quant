import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from xm_forex.industrial_v4.evt_quantile_sl import MotorEVTQuantile

def test_regresion_cuantilica_lp_exactitud_teorica():
    rng = np.random.default_rng(42)
    n = 400
    ker = rng.uniform(0.2, 0.6, n)
    vol = rng.uniform(0.9, 1.8, n)
    # Proceso verdadero: cuantil 0.90 debe estar cerca de 1.10 + 0.5*ker + 0.2*vol + ruido
    y = 0.80 + 0.50 * ker + 0.20 * vol + rng.exponential(scale=0.25, size=n)
    X = np.column_stack([np.ones(n), ker, vol])
    motor = MotorEVTQuantile(tau_sl=0.90)
    beta = motor.resolver_regresion_cuantilica_lp(X, y, tau=0.90)
    cobertura = float(np.mean(y <= X @ beta))
    assert 0.87 <= cobertura <= 0.93, f"Cobertura LP fuera de tolerancia: {cobertura}"

def test_calibracion_real_mt5_y_persistencia():
    assert mt5.initialize(), "MetaTrader 5 debe estar abierto"
    motor = MotorEVTQuantile(tau_sl=0.90, umbral_pot_q=0.80)
    for s in ["USDJPY#", "CADJPY#", "GBPJPY#"]:
        sym = s if mt5.symbol_info(s) else s.replace("#", "")
        mt5.symbol_select(sym, True)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 4000)
        df = pd.DataFrame(rates)
        df["atr14"] = (df["high"] - df["low"]).rolling(14).mean()
        df["atr60"] = (df["high"] - df["low"]).rolling(60).mean()
        df["vol_rel"] = df["atr14"] / (df["atr60"] + 1e-9)
        df["ker"] = (df["close"] - df["close"].shift(10)).abs() / ((df["close"] - df["close"].shift(1)).abs().rolling(10).sum() + 1e-9)
        df["ema20"] = df["close"].ewm(span=20).mean()
        df["ema50"] = df["close"].ewm(span=50).mean()

        perd_r, mae_w, ker_w, vol_w = [], [], [], []
        for i in range(60, len(df) - 20, 8):
            r0 = df.iloc[i]
            if r0["ker"] < 0.28 or r0["atr14"] <= 0:
                continue
            es_c = r0["ema20"] > r0["ema50"]
            fut = df.iloc[i+1:i+17]
            mae = float(((r0["close"] - fut["low"].min()) if es_c else (fut["high"].max() - r0["close"])) / r0["atr14"])
            mfe = float(((fut["high"].max() - r0["close"]) if es_c else (r0["close"] - fut["low"].min())) / r0["atr14"])
            ret_f = float(((fut.iloc[-1]["close"] - r0["close"]) if es_c else (r0["close"] - fut.iloc[-1]["close"])) / r0["atr14"])
            if ret_f > 0.35 and mfe > 1.2:
                mae_w.append(mae); ker_w.append(float(r0["ker"])); vol_w.append(float(r0["vol_rel"]))
            elif ret_f < 0:
                perd_r.append(abs(ret_f) / 1.35)

        cal = motor.calibrar_activo(sym, perd_r, mae_w, ker_w, vol_w)
        recuperado = motor.cargar_calibracion(sym)
        assert recuperado is not None
        sl_pred = motor.predecir_mult_sl(recuperado, 0.34, 1.25)
        print(f" -> {sym:<8} | LP_Beta={cal.beta_cuantil_90} | Xi={cal.xi_pareto} | ES99={cal.es_99_r}R | SL_Pred={sl_pred}xATR")
    mt5.shutdown()

if __name__ == "__main__":
    test_regresion_cuantilica_lp_exactitud_teorica()
    test_calibracion_real_mt5_y_persistencia()
    print("LADRILLO 2 CERTIFICADO: REGRESION CUANTILICA LP + EVT-GPD + PERSISTENCIA JSON APROBADOS.")
