import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from xm_forex.industrial_v4.apics_knapsack import EspecificacionActivoXM, OrquestadorAPICS

def test_knapsack_respeta_buffer_toc_30_porciento():
    orq = OrquestadorAPICS(buffer_toc_margen=0.30, mult_pyr1=1.80, mult_pyr2=0.90)
    spec = EspecificacionActivoXM("USDJPY#", 155.0, 0.001, 0.0065, 1000.0, 0.10, 100.0, 0.01, 14, apalancamiento=100)
    orden = orq.planificar_mrp_crp(spec, 150.0, 150.0, 0.18, 0.35, 22, usar_mt5_vivo=False)
    assert orden.autorizada is True
    assert orden.ratio_uso_margen <= 0.701
    assert orden.lote_madre_total > 0

def test_split_order_multi_ticket_cuando_supera_vol_max():
    orq = OrquestadorAPICS(buffer_toc_margen=0.30, mult_pyr1=1.0, mult_pyr2=0.5, max_splits_ticket=5)
    # Capital grande en linea Micro (vol_max=100.0) obliga a dividir en multiples tickets
    spec = EspecificacionActivoXM("USDJPY#", 155.0, 0.001, 0.0065, 1000.0, 0.10, 100.0, 0.01, 12, apalancamiento=100)
    orden = orq.planificar_mrp_crp(spec, 6000.0, 6000.0, 0.20, 0.35, 22, usar_mt5_vivo=False)
    assert orden.autorizada is True
    assert len(orden.tickets_split) >= 2
    assert all(t <= 100.0 for t in orden.tickets_split)
    assert abs(sum(orden.tickets_split) - orden.lote_madre_total) < 1e-6

def test_poka_yoke_rechaza_spread_alto():
    orq = OrquestadorAPICS()
    spec = EspecificacionActivoXM("CADJPY#", 112.0, 0.001, 0.0065, 1000.0, 0.10, 100.0, 0.01, 55, apalancamiento=100)
    orden = orq.planificar_mrp_crp(spec, 150.0, 150.0, 0.18, 0.35, 40, usar_mt5_vivo=False)
    assert orden.autorizada is False
    assert "POKA-YOKE_SPREAD" in orden.motivo_rechazo

def test_alerta_sop_salto_a_standard_5x():
    orq = OrquestadorAPICS(umbral_salto_standard_usd=750.0)
    spec = EspecificacionActivoXM("GBPJPY#", 198.0, 0.001, 0.0065, 1000.0, 0.10, 100.0, 0.01, 25, apalancamiento=100)
    orden = orq.planificar_mrp_crp(spec, 800.0, 800.0, 0.18, 0.45, 38, usar_mt5_vivo=False)
    assert orden.linea_sop == "S&OP_ALERTA_MIGRAR_A_STANDARD_5X"

if __name__ == "__main__":
    test_knapsack_respeta_buffer_toc_30_porciento()
    test_split_order_multi_ticket_cuando_supera_vol_max()
    test_poka_yoke_rechaza_spread_alto()
    test_alerta_sop_salto_a_standard_5x()
    print("LADRILLO 1 CERTIFICADO: 4/4 PRUEBAS UNITARIAS APROBADAS AL 100%.")
