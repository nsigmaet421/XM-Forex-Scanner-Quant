"""
ORQUESTADOR DE CONSTRUCCION INTENSIVA - FASE I (MODELO V DE 9 DIAS | 2 TURNOS DIARIOS DE 2 HORAS)
"""
import json, sys, time
from datetime import datetime
from pathlib import Path
try:
    import winsound
except Exception:
    winsound = None

sys.path.insert(0, r"C:\Users\net42\combo_router")
from planta_completa_50 import REPO_DIR, OUT_DIR, despachar_con_reintento
from supervisor_supply_chain import verificar_salud_suministro, registrar_consumo, cargar_estado_mrp
from ingenieria_industrial_iso import auditar_y_estandarizar_proceso
from ing_sistemas import disenar_y_construir_software
from inspector_antialucinaciones import auditoria_cruzada_dos_ojos
from taller_tpm import procesar_taller_tpm

BITACORA_FASE1 = OUT_DIR / "BITACORA_CONSTRUCCION_FASE1.md"

ROADMAP_MODELO_V = {
    1: [
        "ETAPA A (Dia 1/9 - Intralogistica): Crear `departamentos_construidos/bus_intralogistica.py` con deduplicacion Jaccard/SHA-256 (0 tokens), Cross-Docking ligero/pesado y control Kanban WIP <= 3.",
        "ETAPA A (Dia 1/9 - Contratos ISO 9001): Estandarizar el contrato de entrada/salida JSON entre Aduanas Bivia, Gerencia, Kaizen e Incubadora MT5."
    ],
    2: [
        "ETAPA A (Dia 2/9 - Perfeccionamiento WI): Calibrar las Instrucciones de Trabajo ISO 9001 de los 12 especialistas existentes (occidentales y escuela sovietica OGAS/GOST/Kantorovich).",
        "ETAPA A (Dia 2/9 - Aduanas IV&V): Optimizar velocidad y cobertura de `bivia_gate.py` e `inspector_antialucinaciones.py` bajo IEEE 1012."
    ],
    3: [
        "ETAPA A (Dia 3/9 - Diseno Expansion TOC): Definir especificaciones formales de los 4 nuevos especialistas (completando el optimo de 16) y los 3 motores MT5.",
        "ETAPA A (Dia 3/9 - Continuidad ISO 22301): Blindar checkpoints atomicos y recuperacion ante fallos de red en `supervisor_supply_chain.py`."
    ],
    4: [
        "ETAPA B (Dia 4/9 - Infraestructura Sovietica): Crear `departamentos_construidos/bus_ogas_kantorovich.py` con homeostasis de planta, asignacion optima Kantorovich y sello metrologico GOST SHA-256.",
        "ETAPA B (Dia 4/9 - Mejora Sistemas): Optimizar manejo de excepciones y pruebas en `ing_sistemas.py`."
    ],
    5: [
        "ETAPA B (Dia 5/9 - Nuevos Motores MT5): Crear `departamentos_construidos/walk_forward_causal.py` y `departamentos_construidos/portafolio_multiactivo.py`.",
        "ETAPA B (Dia 5/9 - Nuevos Especialistas): Crear `departamentos_construidos/especialistas_expandidos.py` con los 4 nuevos departamentos."
    ],
    6: [
        "ETAPA B (Dia 6/9 - Doble Demo A/B): Crear `departamentos_construidos/orquestador_doble_demo.py` (Demo 1 SDCA vs Demo 2 Gen-2+).",
        "ETAPA B (Dia 6/9 - Integracion Kanban): Conectar `bus_intralogistica.py` con Kaizen e Incubadora MT5."
    ],
    7: [
        "ETAPA C (Dia 7/9 - Calibracion Takt Time): Ajustar pesos UCB1 y pausas RPM para los 16 especialistas activos.",
        "ETAPA C (Dia 7/9 - Auditoria Interfaces): Verificar compatibilidad completa entre los modulos en `departamentos_construidos/`."
    ],
    8: [
        "ETAPA C (Dia 8/9 - Simulacro Integral Fase II): Ejecutar pruebas de estres verificando 0% alucinaciones y First Pass Yield >= 90%.",
        "ETAPA C (Dia 8/9 - Correccion FMEA): Cerrar hallazgos residuales en `taller_tpm.py`."
    ],
    9: [
        "ETAPA C (Dia 9/9 - Certificacion ISO Final): Emitir auditoria final de cierre de Fase I y programar transicion a Fase II (Dia 10).",
        "ETAPA C (Dia 9/9 - Verificacion Presupuesto): Confirmar >= 275M tokens de bolsa unica intactos para Fase II."
    ]
}

def _alerta_sonora(tipo: str = "fin_turno"):
    if not winsound: return
    try:
        for f in ((650, 850, 1050) if tipo == "fin_turno" else (420, 420, 420)):
            winsound.Beep(f, 240); time.sleep(0.08)
    except Exception:
        pass

def ejecutar_turno_fase1(duracion_turno_min: int = 120, max_ciclos: int = 80):
    sumario = (REPO_DIR / "SUMARIO_ARQUITECTURA_KAIZEN.md").read_text(encoding="utf-8")
    t_inicio_turno = time.perf_counter()
    dur_obj_seg = duracion_turno_min * 60
    est0 = cargar_estado_mrp()
    dia_camp = min(9, max(1, int(est0.get("dia_campana", 1))))
    focos_dia = ROADMAP_MODELO_V.get(dia_camp, ROADMAP_MODELO_V[1])

    print("=" * 98)
    print(f" TURNO OFICIAL FASE I (DIA {dia_camp}/9 - MODELO V) | DURACION: {duracion_turno_min} MIN | PRODUCTO PAUSADO (0 TOKENS MT5)")
    print("=" * 98)

    ciclo, aprobados_cross, cambios_aplicados, andon_bloqueos = 0, 0, 0, 0
    motivo_cierre = "TIEMPO_TURNO_COMPLETADO"

    while (time.perf_counter() - t_inicio_turno) < dur_obj_seg and ciclo < max_ciclos:
        ciclo += 1
        trans_s = time.perf_counter() - t_inicio_turno
        rest_s = max(0, dur_obj_seg - trans_s)
        pct_turno = min(100.0, (trans_s / dur_obj_seg) * 100)

        ok_sup, msg_sup = verificar_salud_suministro(min_carriles_verdes=8)
        print(f"\n[RELOJ TURNO | Dia {dia_camp}/9 | Ciclo #{ciclo} | Avance: {pct_turno:4.1f}% | Trans: {int(trans_s//60)}m{int(trans_s%60):02d}s | Rest: {int(rest_s//60)}m{int(rest_s%60):02d}s]")
        print(f"[SUPERVISOR SUPPLY CHAIN] {msg_sup}")
        if not ok_sup:
            motivo_cierre = msg_sup; _alerta_sonora("andon"); break

        t0 = time.perf_counter()
        foco = focos_dia[(ciclo - 1) % len(focos_dia)]
        print(f">>> [MODELO V - OBJETIVO] {foco}")

        feedback_prev, ok_cross, msg_cross, dictamen = "", False, "", ""
        for int_d in range(1, 3):
            ctx_d = f"Objetivo Modelo V: {foco}. PROHIBIDO inventar archivos existentes fuera del inventario real."
            if feedback_prev: ctx_d += f"\nCORRECCION OBLIGATORIA (Inspector rechazo por: {feedback_prev})."
            dictamen = auditar_y_estandarizar_proceso(despachar_con_reintento, f"FASE1_D{dia_camp}_C{ciclo}_I{int_d}", contexto_tecnico=ctx_d, sumario_planta=sumario)
            registrar_consumo("xkiro_397b", 3000)
            ok_cross, msg_cross = auditoria_cruzada_dos_ojos(dictamen, familia_autor="qwen", despachar_fn=despachar_con_reintento, sumario=sumario)
            registrar_consumo("100milionseek", 1800)
            print(f"    [INSPECTOR DOS PARES DE OJOS | Intento {int_d}/2] {msg_cross}")
            if ok_cross: break
            feedback_prev = msg_cross

        if not ok_cross:
            andon_bloqueos += 1
            print("    [PARO ANDON] Dictamen rechazado tras 2 intentos; no pasa a Ing. de Sistemas.")
            continue

        aprobados_cross += 1
        ok_sys, fname, res_sys = disenar_y_construir_software(despachar_con_reintento, dictamen, sumario)
        registrar_consumo("xkiro_coder", 5500)
        if ok_sys and fname != "NONE" and "JIDOKA_OK" in res_sys:
            cambios_aplicados += 1
        dt = round(time.perf_counter() - t0, 1)
        print(f"    [ING. SISTEMAS + JIDOKA] {res_sys} ({dt}s)")

        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with BITACORA_FASE1.open("a", encoding="utf-8") as f:
            f.write(f"### [{ts}] Dia {dia_camp}/9 | Ciclo #{ciclo} ({dt}s)\n- **Objetivo:** {foco}\n- **Inspector:** {msg_cross}\n- **Resultado:** {res_sys}\n\n")

    print("\n>>> [CIERRE DE TURNO - JIDOKA PROFUNDO] Procesando reparaciones pendientes...")
    for _ in range(3):
        m_tpm = procesar_taller_tpm(despachar_con_reintento, sumario)
        print("   ", m_tpm)
        if "Cola limpia" in m_tpm: break

    dur_total_m = round((time.perf_counter() - t_inicio_turno) / 60, 1)
    est_fin = cargar_estado_mrp()
    _alerta_sonora("fin_turno")
    print("\n" + "=" * 98)
    print(f" ALERTA CIERRE DE TURNO FASE I (DIA {dia_camp}/9) | Motivo: {motivo_cierre}")
    print(f" Duracion Real: {dur_total_m} min | Ciclos: {ciclo} | Aprobados Cross: {aprobados_cross} | Mejoras/Modulos JIDOKA_OK: {cambios_aplicados} | Bloqueos Andon: {andon_bloqueos}")
    print(f" Consumo Hoy -> Bolsas 100M: {est_fin['consumo_hoy']['bolsas_100m']:,}/6,100,000 | Renovables: {est_fin['consumo_hoy']['renovables']:,}/18,500,000")
    print(" Proximo Turno (2h): 18:30 - 20:30 h Puebla (tras reinicio global 00:00 UTC de 17M tokens frescos)")
    print("=" * 98)

if __name__ == "__main__":
    ejecutar_turno_fase1(duracion_turno_min=120, max_ciclos=80)
