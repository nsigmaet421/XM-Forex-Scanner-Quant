import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from xm_forex.industrial_v4.calibrador_maestro_v4 import CalibradorMaestroV4
from xm_forex.industrial_v4.orquestador_fabrica_v4 import FabricaCuantitativaV4

def test_pipeline_calibracion_maestra():
    cal = CalibradorMaestroV4(velas_m15=5000, velas_h1=1500)
    res = cal.ejecutar_calibracion_completa()
    assert res.activos_calibrados == 3
    assert res.total_eventos_m15 >= 30
    assert res.radio_espectral_hawkes < 0.95

    # Verificar que FabricaCuantitativaV4 levanta los 4 JSON recien calibrados
    fab = FabricaCuantitativaV4(capital_inicial_usd=150.0, meta_20x_usd=3000.0)
    assert len(fab.calibs_evt) == 3
    print(f" -> Activos Calibrados: {res.activos_calibrados} | Eventos M15: {res.total_eventos_m15}")
    print(f" -> Radio Espectral Hawkes 3x3: {res.radio_espectral_hawkes} | SPC mu_R={res.mu_r_spc} (sd={res.sigma_r_spc})")
    print(f" -> Politica Bellman ($150 USD): pi*(W)={res.pi_bellman_150usd*100:.1f}% | Horizonte SSP a 20x: {res.trades_ssp_20x} trades")

if __name__ == "__main__":
    test_pipeline_calibracion_maestra()
    print("LADRILLO 7 CERTIFICADO: CALIBRADOR MAESTRO S&OP + PERSISTENCIA INTEGRAL APROBADOS.")
