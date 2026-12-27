"""
DEPARTAMENTO RECTOR DE INGENIERIA INDUSTRIAL, LOGISTICA Y ESTANDARES ISO (END-TO-END)
Mandato General: Auditar, estandarizar y optimizar de principio a fin toda la planta,
erradicando remanentes improvisados, cuellos de botella y desorden operativo bajo ISO 9001/22301/31000, Lean, TOC y APICS.
"""
import json
from datetime import datetime
from pathlib import Path

COMBO_DIR = Path(r"C:\Users\net42\combo_router")
PLAN_MAESTRO = COMBO_DIR / "cosecha_kaizen" / "PLAN_MAESTRO_ING_INDUSTRIAL.md"

def inventariar_planta_actual() -> str:
    """Escanea dinamicamente todos los modulos, colas, estados y carpetas de la organizacion."""
    scripts = sorted(f.name for f in COMBO_DIR.glob("*.py"))
    subcarpetas = [d.name for d in COMBO_DIR.iterdir() if d.is_dir() and not d.name.startswith("__")]
    estados = sorted(f.name for f in COMBO_DIR.glob("*.json"))
    return (
        f"INVENTARIO FISICO DE PLANTA ({datetime.now().strftime('%Y-%m-%d %H:%M')}):\n"
        f"- Scripts activos en raiz ({len(scripts)}): {', '.join(scripts)}\n"
        f"- Areas / Subcarpetas ({len(subcarpetas)}): {', '.join(subcarpetas)}\n"
        f"- Colas y Estados JSON ({len(estados)}): {', '.join(estados)}"
    )

def auditar_y_estandarizar_proceso(
    despachar_fn,
    evento_disparador: str,
    contexto_tecnico: str = "",
    sumario_planta: str = ""
) -> str:
    """
    Ejecuta una auditoria o diseno de Ingenieria Industrial & Logistica End-to-End.
    Gobernanza RACI: Ing. Industrial disena estandares e interfaces; Gerencia aprueba; Jidoka ejecuta.
    """
    inventario = inventariar_planta_actual()
    prompt_ing = (
        "Eres el DIRECTOR DE INGENIERIA INDUSTRIAL, LOGISTICA Y SISTEMAS DE GESTION ISO (ISO 9001 / ISO 22301 / ISO 31000 / Lean / TOC / APICS).\n"
        "Tu mandato es GENERAL y TRANSVERSAL sobre toda la organizacion: erradicar improvisacion, desorden, remanentes sin estandar y cuellos de botella, "
        "disenando arquitectura operativa limpia, flujos logisticos de informacion, protocolos de comunicacion inter-departamental, balanceo de carga y armonia multi-bot.\n\n"
        f"EVENTO DISPARADOR: {evento_disparador}\n"
        f"{inventario}\n\n"
        f"CONTEXTO ESPECIFICO:\n{contexto_tecnico[:4000]}\n\n"
        "Entrega un dictamen de Ingenieria Industrial estructurado con:\n"
        "1. **Diagnostico de Flujo y Desperdicios (Muda / Cuellos de Botella / Remanentes Improvisados)**.\n"
        "2. **Diseno de Proceso Estandarizado (SOP ISO 9001 + Interfaces de Comunicacion + Reglas de Armonia)**.\n"
        "3. **Indicadores de Control (KPIs) y Plan de Continuidad/Contencion (ISO 22301 / FMEA)**.\n"
        "4. **Accion Concreta Recomendada para Aprobacion de Gerencia**."
    )
    _, dictamen = despachar_fn(("gerente", "analisis"), prompt_ing, sumario_planta)
    PLAN_MAESTRO.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with PLAN_MAESTRO.open("a", encoding="utf-8") as f:
        f.write(f"\n## [AUDITORIA ING. INDUSTRIAL & ISO] {ts} | Trigger: {evento_disparador}\n{dictamen}\n\n---\n")
    return dictamen

if __name__ == "__main__":
    print(inventariar_planta_actual())
