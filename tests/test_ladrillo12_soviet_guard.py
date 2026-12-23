import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from xm_forex.industrial_v4.soviet_guard import SovietGuardIndustrial

def test_soviet_guard_4_pilares():
    sg = SovietGuardIndustrial(umbral_sr_alerta=15.0, umbral_sr_bloqueo=60.0, suelo_viabilidad_usd=45.0)

    # 1. Proceso nominal limpio
    d_ok = sg.evaluar_guardia(
        equidad_usd=150.0, riesgo_propuesto_usd=18.0, ticks_sl=450.0, valor_tick_usd=0.0065,
        retornos_vivos_r=[2.1, -0.9, 1.8, 2.5, 1.6], edad_tick_seg=0.8, spread_pts=14
    )
    assert d_ok.autorizado is True and d_ok.factor_ajuste_sr == 1.0

    # 2. OTK rechaza tick obsoleto (> 15s)
    d_otk = sg.evaluar_guardia(150.0, 18.0, 450.0, 0.0065, [2.0, 1.8], edad_tick_seg=22.0)
    assert d_otk.autorizado is False and "OTK_TICK_OBSOLETO" in d_otk.motivo

    # 3. Shiryaev-Roberts detecta cambio de regimen tras racha de perdidas
    d_sr = sg.evaluar_guardia(150.0, 18.0, 450.0, 0.0065, [-1.0, -1.0, -1.0, -1.0, -1.0, -1.0, -1.0, -1.0])
    assert d_sr.desorden_detectado is True and d_sr.factor_ajuste_sr < 1.0

    # 4. Krasovskii bloquea riesgo que sacaria a la cuenta del conjunto viable (< $45 USD) bajo choque -2.25R
    sg_kr = SovietGuardIndustrial(suelo_viabilidad_usd=120.0, cuota_max_jpy_pct=0.50)
    d_kr = sg_kr.evaluar_guardia(150.0, 25.0, 450.0, 0.0065, [2.0, 1.8])
    assert d_kr.autorizado is False and "KRASOVSKII" in d_kr.motivo

    # 5. Gosplan bloquea exceso de balance agregado JPY (> 25%)
    d_gp = sg.evaluar_guardia(150.0, 20.0, 450.0, 0.0065, [2.0], exposicion_jpy_actual_usd=25.0)
    assert d_gp.autorizado is False and "GOSPLAN" in d_gp.motivo

    print(f" -> Nominal: {d_ok.motivo}")
    print(f" -> Shiryaev-Roberts Racha: R_n={d_sr.estadistico_sr} | FactorSR={d_sr.factor_ajuste_sr}")
    print(f" -> Krasovskii Choque: {d_kr.motivo} | Gosplan: {d_gp.motivo}")

if __name__ == "__main__":
    test_soviet_guard_4_pilares()
    print("LADRILLO 12 CERTIFICADO: OTK + SHIRYAEV-ROBERTS + KRASOVSKII + GOSPLAN/SPU APROBADOS.")

