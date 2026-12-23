import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import MetaTrader5 as mt5
from xm_forex.industrial_v4.hawkes_multivariado import MotorHawkesMultivariado

def test_mle_conjunto_3x3_y_persistencia():
    assert mt5.initialize(), "MetaTrader 5 debe estar abierto"
    motor = MotorHawkesMultivariado()
    eventos_min = {}
    t0 = None
    horizonte = 10000.0

    for s in ["USDJPY#", "CADJPY#", "GBPJPY#"]:
        sym = s if mt5.symbol_info(s) else s.replace("#", "")
        mt5.symbol_select(sym, True)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 3000)
        df = pd.DataFrame(rates)
        df["dt"] = pd.to_datetime(df["time"], unit="s", utc=True)
        if t0 is None:
            t0 = df["dt"].iloc[0]
        horizonte = max(horizonte, (df["dt"].iloc[-1] - t0).total_seconds() / 60.0)
        df["rango"] = df["high"] - df["low"]
        spikes = df[df["rango"] > df["rango"].quantile(0.95)]["dt"]
        eventos_min[s] = [max(0.0, (ts - t0).total_seconds() / 60.0) for ts in spikes]

    mt5.shutdown()
    calib = motor.calibrar_mle_conjunto(eventos_min, horizonte)
    assert calib.radio_espectral < 0.95
    assert calib.total_eventos >= 30

    motor2 = MotorHawkesMultivariado()
    assert motor2.cargar_calibracion() is True
    st_contagio = motor2.evaluar_intensidad("USDJPY#", 1000.0, {"USDJPY#": [], "CADJPY#": [990.0], "GBPJPY#": [980.0, 994.0]})
    print(f" -> MLE 3x3 Calibrado: Eventos={calib.total_eventos} | Beta={calib.beta} | RadioEspectral={calib.radio_espectral}")
    print(f" -> Matriz Alpha[0] (USDJPY<-JPYs): {calib.alpha[0]} | RatioContagio={st_contagio.ratio_excitacion}x | Factor={st_contagio.factor_amortiguacion}")

if __name__ == "__main__":
    test_mle_conjunto_3x3_y_persistencia()
    print("LADRILLO 3 CERTIFICADO: HAWKES MULTIVARIADO 3x3 MLE CONJUNTO + PERSISTENCIA APROBADOS.")
