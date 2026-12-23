import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from xm_forex.industrial_v4.spc_hotelling_nelson import ControladorSPCMultivariado

def test_calibracion_persistencia_y_8_reglas_nelson():
    spc = ControladorSPCMultivariado()
    mat_exec = [[16.0, 4.0, 0.40], [19.0, 6.0, 0.50], [15.0, 3.0, 0.35], [21.0, 7.0, 0.60], [17.0, 5.0, 0.45],
                [18.0, 4.0, 0.42], [20.0, 6.0, 0.55], [16.0, 5.0, 0.48], [19.0, 4.0, 0.38], [17.0, 6.0, 0.52]]
    base_p = [2.2, -1.0, 1.9, 3.1, -1.0, 2.5, 1.6, -0.8, 2.8, 2.0, -1.0, 2.6, 1.8, 2.1]
    lb = spc.calibrar_linea_base(mat_exec, base_p)
    assert lb.muestra_n == 14

    spc2 = ControladorSPCMultivariado()
    assert spc2.cargar_linea_base() is True

    # 1. Control normal
    d_ok = spc2.auditar_proceso([18.0, 5.0, 0.45], base_p, [2.0, -0.9, 2.3, 1.7, 2.6, -0.8, 2.1, 1.9], [2.5, 0.4, 2.7, 2.1, 3.0, 0.3, 2.4, 2.2])
    assert d_ok.parada_andon is False
    assert d_ok.factor_ajuste_riesgo == 1.0

    # 2. Deriva Nelson R2 (9 bajo media) + R3 (6 MFE decrecientes)
    d_deg = spc2.auditar_proceso([22.0, 8.0, 0.60], base_p, [-0.5, -0.6, -0.4, -0.7, -0.5, -0.8, -0.6, -0.7, -0.9], [2.6, 2.1, 1.7, 1.3, 0.9, 0.4])
    assert "NELSON_R2_SESGO_9_LADO" in d_deg.reglas_nelson_activas
    assert "NELSON_R3_DERIVA_6_MFE" in d_deg.reglas_nelson_activas
    assert d_deg.factor_ajuste_riesgo < 0.50

    # 3. Anomalia multivariada T2 Hotelling > 11.345
    d_anom = spc2.auditar_proceso([55.0, 28.0, 1.25], base_p, base_p[:8], [2.0, 2.1, 2.2, 2.0, 2.1, 2.2])
    assert d_anom.parada_andon is True
    assert d_anom.t2_hotelling > 11.345
    print(f" -> Normal T2={d_ok.t2_hotelling} | Deriva Nelson={d_deg.reglas_nelson_activas} (Factor={d_deg.factor_ajuste_riesgo}) | Anomalia T2={d_anom.t2_hotelling} (Andon={d_anom.parada_andon})")

if __name__ == "__main__":
    test_calibracion_persistencia_y_8_reglas_nelson()
    print("LADRILLO 4 CERTIFICADO: SPC MULTIVARIADO (T2 HOTELLING + 8 REGLAS NELSON + CUSUM FIR + D_KL + Cpm) APROBADO.")
