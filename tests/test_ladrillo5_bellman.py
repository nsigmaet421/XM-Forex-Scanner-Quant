import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import MetaTrader5 as mt5
from xm_forex.industrial_v4.bellman_ssp import SolucionadorBellmanSSP

def test_bellman_empirico_mt5_y_persistencia():
    assert mt5.initialize(), "MetaTrader 5 debe estar abierto"
    retornos_reales = []
    for s in ["USDJPY#", "CADJPY#", "GBPJPY#"]:
        sym = s if mt5.symbol_info(s) else s.replace("#", "")
        mt5.symbol_select(sym, True)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 3500)
        df = pd.DataFrame(rates)
        df["atr14"] = (df["high"] - df["low"]).rolling(14).mean()
        df["ker"] = (df["close"] - df["close"].shift(10)).abs() / ((df["close"] - df["close"].shift(1)).abs().rolling(10).sum() + 1e-9)
        df["ema20"] = df["close"].ewm(span=20).mean()
        df["ema50"] = df["close"].ewm(span=50).mean()
        for i in range(60, len(df) - 24, 10):
            r0 = df.iloc[i]
            if r0["ker"] < 0.28 or r0["atr14"] <= 0:
                continue
            es_c = r0["ema20"] > r0["ema50"]
            fut = df.iloc[i+1:i+25]
            r_fin = float(((fut.iloc[-1]["close"] - r0["close"]) if es_c else (r0["close"] - fut.iloc[-1]["close"])) / (r0["atr14"] * 1.4))
            retornos_reales.append(max(-1.1, min(6.5, r_fin * 1.6)) - 0.12)
    mt5.shutdown()

    solver = SolucionadorBellmanSSP(capital_inicial_usd=150.0, meta_20x_usd=3000.0, n_estados=250)
    pol = solver.resolver_y_persistir(retornos_reales)
    assert pol.muestra_retornos_n >= 40

    solver2 = SolucionadorBellmanSSP()
    assert solver2.cargar_politica() is True
    for eq, bov, resc in [(150.0, 0.0, False), (385.0, 0.0, False), (750.0, 150.0, True)]:
        d = solver2.consultar_politica(eq, bov, resc)
        print(f" -> Vivo=${d.equidad_usd:>5.0f} | Bov=${d.boveda_usd:>4.0f} | pi*(W)={d.fraccion_optima_pi*100:>5.1f}% | SSP_20x={d.trades_esperados_a_20x:>5.1f} trades | {d.accion_cross_docking}")

if __name__ == "__main__":
    test_bellman_empirico_mt5_y_persistencia()
    print("LADRILLO 5 CERTIFICADO: BELLMAN MDP (250 ESTADOS) + SSP + PERSISTENCIA JSON APROBADOS.")
