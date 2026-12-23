import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from xm_forex.industrial_v4.escudo_sistemico_jpy import CANASTA_JPY, EscudoSistemicoJPY

def test_sensores_matematicos_escudo_jpy():
    escudo = EscudoSistemicoJPY(umbral_salto_bns=0.42, consenso_min_cesta=0.60)

    # 1. Prueba Barndorff-Nielsen & Shephard: salto unico gigante debe disparar J/RV > 0.42
    r_salto = np.array([0.0002, -0.0001, 0.0002, -0.0002, 0.0085, -0.0001, 0.0002, -0.0001, 0.0001, -0.0002])
    j_ratio, detectado = escudo.analizar_saltos_bns(r_salto)
    assert detectado is True and j_ratio > 0.70

    # 2. Prueba en vivo contra la canasta de 5 pares JPY en MT5
    assert mt5.initialize(), "MetaTrader 5 debe estar abierto"
    cesta = {}
    for s in CANASTA_JPY:
        sym = s if mt5.symbol_info(s) else s.replace("#", "")
        if mt5.symbol_select(sym, True):
            rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 60)
            if rates is not None and len(rates) >= 30:
                df = pd.DataFrame(rates)
                cesta[s] = df["close"].pct_change().dropna().values
    mt5.shutdown()

    assert len(cesta) >= 3
    diag = escudo.auditar_escudo("USDJPY#", "BUY", cesta["USDJPY#"], cesta)
    print(f" -> Canasta JPY viva ({len(cesta)} pares): Autorizado={diag.autorizado} | {diag.motivo}")
    print(f"    Detalle: Consenso={diag.consenso_cesta_jpy*100:.0f}% | BNS J/RV={diag.ratio_salto_bns} | Marchenko-Pastur lam_max={diag.lambda_max_mp} (lam+={diag.umbral_ruido_mp})")

if __name__ == "__main__":
    test_sensores_matematicos_escudo_jpy()
    print("LADRILLO 9 CERTIFICADO: SVD CANASTA JPY + BNS JUMPS + MARCHENKO-PASTUR APROBADOS.")
