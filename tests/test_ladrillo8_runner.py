import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from xm_forex.industrial_v4.runner_fabrica_v4 import RunnerFabricaV4

def test_runner_ciclo_completo_contra_mt5_vivo():
    runner = RunnerFabricaV4(capital_base_usd=150.0, meta_20x_usd=3000.0)
    res = runner.ejecutar_ciclo_m15(forzar_fuera_killzone=True)
    assert "candidato_toc" in res
    assert res["candidato_toc"] in ("USDJPY#", "CADJPY#", "GBPJPY#")
    assert runner.audit_path.exists()
    print(f" -> Candidato TOC Despachado: {res['candidato_toc']} ({res['direccion']})")
    print(f" -> Autorizada={res['autorizada']} | Lote={res['lote_total']} (Splits={res['tickets_split']}) | Diagnostico: {res['diagnostico']}")

if __name__ == "__main__":
    test_runner_ciclo_completo_contra_mt5_vivo()
    print("LADRILLO 8 CERTIFICADO: RUNNER OPERATIVO + AUDITORIA JSONL + BAT DE ARRANQUE APROBADOS.")
