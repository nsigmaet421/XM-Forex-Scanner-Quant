"""
PLANIFICADOR DE TURNOS APICS CRP + TOC + JIDOKA + INGENIERIA INDUSTRIAL ISO
Cadena End-to-End: T1 Investigacion Kaizen -> T2 Construccion MT5 -> T3 Mantenimiento Jidoka -> T4 Ing. Industrial & ISO
"""
import json, sys, time, urllib.request
from datetime import datetime
from pathlib import Path

sys.path.insert(0, r"C:\Users\net42\combo_router")
sys.path.insert(0, r"C:\Users\net42\combo_router\incubadora_gen2")

from planta_completa_50 import REPO_DIR, despachar_con_reintento
import fabrica_evolutiva_kaizen as turno1_teoria
import orquestador_incubadora_gen2 as turno2_mt5
from taller_tpm import procesar_taller_tpm
from ingenieria_industrial_iso import auditar_y_estandarizar_proceso, ejecutar_mejora_continua_jidoka
from destilador_ejecutivo_sop import destilar_boletin_unico
from auditor_rrhh_65 import auditar_capital_humano

ESTADO_ISO = Path(r"C:\Users\net42\combo_router\estado_auditoria_iso.json")

def calcular_punto_dulce_crp(cuota_llamadas_ciclo: int = 520) -> tuple[int, int, float]:
    rpm_efectivo = 24.5
    try:
        data = json.loads(urllib.request.urlopen("http://localhost:8318/health", timeout=4).read().decode("utf-8"))
        rpms = [r["rpm_aimd"] for r in data.get("rutas", {}).values() if r.get("estado") == "VERDE_ACTIVO"]
        if rpms:
            rpm_efectivo = max(12.0, min(25.0, sum(rpms) * 0.65))
    except Exception:
        pass
    seg_t1 = 540  # Punto Dulce medido: 3 rondas Kaizen x 6 celulas
    seg_t2 = 500  # Punto Dulce medido: 6 estrategias MT5 + Smoke Causal
    return seg_t1, seg_t2, round(rpm_efectivo, 2)

def _debe_ejecutar_ing_industrial(hubo_andon: bool) -> tuple[bool, str]:
    hoy = datetime.now().strftime("%Y-%m-%d")
    est = json.loads(ESTADO_ISO.read_text(encoding="utf-8")) if ESTADO_ISO.exists() else {}
    if hubo_andon:
        return True, "ALERTA_ANDON_ACTIVA (Analisis Causa Raiz 5-Porques y Rediseno de Flujo)"
    if est.get("ultima_auditoria_diaria") != hoy:
        est["ultima_auditoria_diaria"] = hoy
        ESTADO_ISO.write_text(json.dumps(est, indent=2), encoding="utf-8")
        return True, "CIERRE_DIARIO_ISO (Auditoria Integral de Procesos, Remanentes y Armonia Multi-Bot)"
    return False, ""

def _verificar_router_vivo() -> bool:
    try:
        r = urllib.request.urlopen("http://localhost:8318/health", timeout=4).read().decode("utf-8")
        return '"ok"' in r
    except Exception:
        return False

def correr_jornada_crp(ciclos: int = 2):
    if not _verificar_router_vivo():
        print('[PARO ANDON INICIAL] El router en puerto 8318 NO esta encendido. Abre una pestana y ejecuta router_multi.py primero.')
        return
    sumario = (REPO_DIR / "SUMARIO_ARQUITECTURA_KAIZEN.md").read_text(encoding="utf-8")
    for c in range(1, ciclos + 1):
        seg_t1, seg_t2, rpm_ef = calcular_punto_dulce_crp(cuota_llamadas_ciclo=520)
        print("\n" + "=" * 95)
        print(f" JORNADA APICS CRP + JIDOKA | CICLO #{c}/{ciclos} | RPM={rpm_ef} | T1={seg_t1//60}m{seg_t1%60:02d}s | T2={seg_t2//60}m{seg_t2%60:02d}s")
        print("=" * 95)

        # TURNO 1: Investigacion & Evolucion Kaizen
        turno1_teoria.DURACION_OLA_SEG = seg_t1
        turno1_teoria.ejecutar_piloto()
        time.sleep(4.0)

        # TURNO 2: Construccion & Incubadora MT5
        turno2_mt5.DURACION_SESION_SEG = seg_t2
        turno2_mt5.correr()
        time.sleep(4.0)

        # TURNO 3: Taller TPM + Jidoka Carril Profundo (Auto-reparacion verificada)
        print("\n>>> [TURNO 3/4 - MANTENIMIENTO JIDOKA] Ejecutando reparaciones en Sandbox y verificando...")
        hubo_andon = False
        for _ in range(5):
            msg_tpm = procesar_taller_tpm(despachar_con_reintento, sumario)
            print(f"    {msg_tpm}")
            if "ANDON_ROJO" in msg_tpm: hubo_andon = True
            if "Cola limpia" in msg_tpm: break
            time.sleep(3.0)

        # TURNO 4: Departamento Rector de Ingenieria Industrial, Logistica & ISO (Pull por eventos / cierre diario)
        correr_iso, motivo_iso = _debe_ejecutar_ing_industrial(hubo_andon)
        if correr_iso:
            print(f"\n>>> [TURNO 4/4 - ING. INDUSTRIAL & ISO] Trigger activo: {motivo_iso}...")
            dict_iso = auditar_y_estandarizar_proceso(despachar_con_reintento, motivo_iso, sumario_planta=sumario)
            print("   ", ejecutar_mejora_continua_jidoka(despachar_con_reintento, dict_iso, sumario))

        destilar_boletin_unico()
        auditar_capital_humano()

if __name__ == "__main__":
    correr_jornada_crp(ciclos=2)
