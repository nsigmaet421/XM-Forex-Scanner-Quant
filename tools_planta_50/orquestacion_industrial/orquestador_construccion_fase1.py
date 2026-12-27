"""
ORQUESTADOR DE CONSTRUCCION INTENSIVA - FASE I (DIAS 1 AL 9 | 30% DE CAMPANA)
Equipo exclusivo:
  1. Supervisor Supply Chain & MRP Tokens (Line-Stop preventivo + presupuesto 6.1M/dia bolsas 100M)
  2. Director Ing. Industrial & ISO (xkiro_397b / xkiro_max)
  3. Cuerpo Tecnico de Programacion (xkiro_coder / unorouter_coder)
  4. Inspector Anti-Alucinaciones + Dos Pares de Ojos (DeepSeek/MiniMax + Bivia IQC)
  5. Controlador Jidoka Sandbox (ejecucion real + auto-reparacion 3x/9x)
Departamentos de trading (B1-B12 y MT5) pausados (0 tokens en producto).
"""
import json, sys, time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, r"C:\Users\net42\combo_router")
from planta_completa_50 import REPO_DIR, OUT_DIR, despachar_con_reintento
from supervisor_supply_chain import verificar_salud_suministro, registrar_consumo
from ingenieria_industrial_iso import auditar_y_estandarizar_proceso
from ing_sistemas import disenar_y_construir_software
from inspector_antialucinaciones import auditoria_cruzada_dos_ojos

BITACORA_FASE1 = OUT_DIR / "BITACORA_CONSTRUCCION_FASE1.md"

FOCO_CONSTRUCCION = [
    "Estandarizar contratos de comunicacion JSON entre Aduanas Bivia, Gerencia, Kaizen y MT5 con trazabilidad ISO 9001.",
    "Blindar manejo de memoria, checkpoints atomicos y recuperacion ante fallos de red o caida de proveedores (ISO 22301).",
    "Optimizar velocidad de filtrado previo y coherencia empirica en bivia_gate.py e inspector_antialucinaciones.py.",
    "Disenar protocolo de orquestacion A/B para Cuenta Demo 1 (Gen-1 v66.2 SDCA intocable) vs Cuenta Demo 2 (Gen-2+ Kaizen)."
]

def ejecutar_ciclos_construccion_fase1(ciclos: int = 3):
    sumario = (REPO_DIR / "SUMARIO_ARQUITECTURA_KAIZEN.md").read_text(encoding="utf-8")
    print("=" * 95)
    print(f" FASE I (DIA 1/9): CONSTRUCCION INTENSIVA DE PLANTA ({ciclos} CICLOS) | PRODUCTO PAUSADO (0 TOKENS MT5)")
    print("=" * 95)

    for c in range(1, ciclos + 1):
        ok_sup, msg_sup = verificar_salud_suministro(min_carriles_verdes=8)
        print(f"\n[SUPERVISOR SUPPLY CHAIN] {msg_sup}")
        if not ok_sup:
            print("[PARO DE LINEA PREVENTIVO ACTIVADO] Deteniendo ciclo limpiamente para proteger presupuesto y estabilidad.")
            break

        t0 = time.perf_counter()
        foco = FOCO_CONSTRUCCION[(c - 1) % len(FOCO_CONSTRUCCION)]
        print(f">>> [CICLO CONSTRUCCION #{c}/{ciclos}] Objetivo: {foco}")

        # 1. Diseno de Ingenieria Industrial & Logistica (Familia Qwen 397B)
        dictamen = auditar_y_estandarizar_proceso(
            despachar_con_reintento,
            f"FASE1_CONSTRUCCION_C{c}",
            contexto_tecnico=f"Foco prioritario de construccion: {foco}",
            sumario_planta=sumario
        )
        registrar_consumo("xkiro_397b", 3500)

        # 2. Auditoria Cruzada Dos Pares de Ojos (DeepSeek/MiniMax + Bivia IQC auditan al autor Qwen)
        ok_cross, msg_cross = auditoria_cruzada_dos_ojos(dictamen, familia_autor="qwen", despachar_fn=despachar_con_reintento, sumario=sumario)
        registrar_consumo("100milionseek", 2000)
        print(f"    [INSPECTOR DOS PARES DE OJOS] {msg_cross}")
        if not ok_cross:
            print("    [PARO ANDON] Dictamen rechazado por Inspector Anti-Alucinaciones; no pasa a Tecnicos.")
            continue

        # 3. Ejecucion Tecnica + Verificacion Real en Jidoka Sandbox
        _, _, res_kaizen = disenar_y_construir_software(despachar_con_reintento, dictamen, sumario)
        registrar_consumo("xkiro_coder", 4500)
        dt = round(time.perf_counter() - t0, 1)
        print(f"    [ING. SISTEMAS + JIDOKA] {res_kaizen} ({dt}s)")

        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with BITACORA_FASE1.open("a", encoding="utf-8") as f:
            f.write(f"### [{ts}] Ciclo Fase I #{c} ({dt}s)\n- **Supply:** {msg_sup}\n- **Foco:** {foco}\n- **Inspector:** {msg_cross}\n- **Resultado:** {res_kaizen}\n\n")

if __name__ == "__main__":
    ejecutar_ciclos_construccion_fase1(ciclos=3)
