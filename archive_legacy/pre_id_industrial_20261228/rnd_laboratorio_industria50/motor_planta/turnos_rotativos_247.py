"""
PLANIFICADOR DE TURNOS APICS CRP + TOC (PUNTO DULCE MATEMATICO SIN TANTEO)
"""
import json, sys, time, urllib.request
sys.path.insert(0, r"C:\Users\net42\combo_router")
sys.path.insert(0, r"C:\Users\net42\combo_router\incubadora_gen2")

from planta_completa_50 import REPO_DIR, despachar_con_reintento
import fabrica_evolutiva_kaizen as turno1_teoria
import orquestador_incubadora_gen2 as turno2_mt5
from taller_tpm import procesar_taller_tpm
from destilador_ejecutivo_sop import destilar_boletin_unico
from auditor_rrhh_65 import auditar_capital_humano

def calcular_punto_dulce_crp(cuota_llamadas_ciclo: int = 220) -> tuple[int, int, float]:
    rpm_efectivo = 8.5
    try:
        data = json.loads(urllib.request.urlopen("http://localhost:8318/health", timeout=4).read().decode("utf-8"))
        rpms = [r["rpm_aimd"] for r in data.get("rutas", {}).values() if r.get("estado") == "VERDE_ACTIVO"]
        if rpms:
            rpm_efectivo = max(4.0, min(14.0, sum(rpms) / len(rpms) * 0.75))
    except Exception:
        pass
    seg_t1 = max(300, int(((cuota_llamadas_ciclo * 0.50) / rpm_efectivo) * 60))
    seg_t2 = max(300, int(((cuota_llamadas_ciclo * 0.40) / rpm_efectivo) * 60))
    return seg_t1, seg_t2, round(rpm_efectivo, 2)

def correr_jornada_crp(ciclos: int = 2):
    sumario = (REPO_DIR / "SUMARIO_ARQUITECTURA_KAIZEN.md").read_text(encoding="utf-8")
    for c in range(1, ciclos + 1):
        seg_t1, seg_t2, rpm_ef = calcular_punto_dulce_crp(cuota_llamadas_ciclo=220)
        print("\n" + "?" * 95)
        print(f" JORNADA APICS CRP ? CICLO #{c}/{ciclos} | RPM={rpm_ef} | T1={seg_t1//60}m{seg_t1%60:02d}s | T2={seg_t2//60}m{seg_t2%60:02d}s | Buffer TPM=10%")
        print("?" * 95)

        turno1_teoria.DURACION_OLA_SEG = seg_t1
        turno1_teoria.ejecutar_piloto()
        time.sleep(5.0)

        turno2_mt5.DURACION_SESION_SEG = seg_t2
        turno2_mt5.correr()
        time.sleep(5.0)

        print("\n>>> [TURNO 3/3 ? BUFFER TOC 10%] PARADA TECNICA TPM + DESTILADOR + RR.HH. 6.5...")
        for _ in range(3):
            msg_tpm = procesar_taller_tpm(despachar_con_reintento, sumario)
            print(f"    {msg_tpm}")
            if "Cola limpia" in msg_tpm: break
            time.sleep(4.0)
        destilar_boletin_unico()
        auditar_capital_humano()

if __name__ == "__main__":
    correr_jornada_crp(ciclos=2)
