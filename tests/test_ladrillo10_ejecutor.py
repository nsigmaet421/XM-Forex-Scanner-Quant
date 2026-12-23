import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from xm_forex.industrial_v4.ejecutor_mt5_v4 import EjecutorMT5V4

def test_sliding_mode_control_y_gestion_jidoka():
    ejec = EjecutorMT5V4()

    # 1. Aceleracion fuerte (+2.4R -> +3.1R): SMC debe dejar correr con 0.65 * ATR
    mult_acel = ejec.smc.calcular_multiplicador_trailing(r_actual=3.1, r_previo=2.4)
    assert mult_acel == 0.65

    # 2. Agotamiento de velocidad (+3.1R -> +2.85R): SMC debe conmutar a 0.28 * ATR para blindar el pico
    mult_freno = ejec.smc.calcular_multiplicador_trailing(r_actual=2.85, r_previo=3.1)
    assert mult_freno == 0.28

    # 3. Gestion completa Break-Even -> Candado +1.35R -> Trailing SMC
    sl1, act1 = ejec.calcular_nuevo_sl_gestion(True, 155.00, 155.40, 154.65, 0.35, 0.25, 0.5)
    assert act1 == "BREAK_EVEN_0.25R" and sl1 > 155.00

    sl2, act2 = ejec.calcular_nuevo_sl_gestion(True, 155.00, 156.00, sl1, 0.35, 0.25, 3.1)
    assert "SMC_TRAILING_0.28xATR" in act2 and sl2 > sl1

    # 4. Simulacion seca de split-orders
    res = ejec.enviar_split_orders("USDJPY#", "BUY", [1.50, 1.25], 154.65, simulacion_seca=True)
    assert res.exito is True and len(res.tickets_abiertos) == 2
    print(f" -> SMC Aceleracion={mult_acel}xATR | SMC Agotamiento={mult_freno}xATR | Gestion={act2} (SL={sl2:.3f}) | SplitTickets={res.tickets_abiertos}")

if __name__ == "__main__":
    test_sliding_mode_control_y_gestion_jidoka()
    print("LADRILLO 10 CERTIFICADO: EJECUTOR ATOMICO MT5 + SLIDING MODE CONTROL APROBADOS.")
