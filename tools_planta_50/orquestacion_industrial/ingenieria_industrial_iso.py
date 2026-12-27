"""
DEPARTAMENTO RECTOR DE INGENIERIA INDUSTRIAL, LOGISTICA Y ESTANDARES ISO (END-TO-END)
"""
import json
from datetime import datetime
from pathlib import Path
from jidoka_sandbox import construir_y_verificar_jidoka

COMBO_DIR = Path(r"C:\Users\net42\combo_router")
PLAN_MAESTRO = COMBO_DIR / "cosecha_kaizen" / "PLAN_MAESTRO_ING_INDUSTRIAL.md"
CHANGELOG_KAIZEN = COMBO_DIR / "cosecha_kaizen" / "CHANGELOG_KAIZEN_ACTIVO.md"

ARCHIVOS_PERMITIDOS_KAIZEN = {
    "fabrica_evolutiva_kaizen.py": "assert callable(getattr(mod, 'ejecutar_piloto', None))",
    "orquestador_incubadora_gen2.py": "assert callable(getattr(mod, 'correr', None))",
    "taller_tpm.py": "assert callable(getattr(mod, 'procesar_taller_tpm', None))",
    "bivia_gate.py": "assert callable(getattr(mod, 'auditar_y_despachar_iqc', None))",
}

def inventariar_planta_actual() -> str:
    scripts = sorted(f.name for f in COMBO_DIR.glob("*.py"))
    subcarpetas = [d.name for d in COMBO_DIR.iterdir() if d.is_dir() and not d.name.startswith("__")]
    estados = sorted(f.name for f in COMBO_DIR.glob("*.json"))
    return (
        f"INVENTARIO FISICO DE PLANTA ({datetime.now().strftime('%Y-%m-%d %H:%M')}):\n"
        f"- Scripts activos en raiz ({len(scripts)}): {', '.join(scripts)}\n"
        f"- Areas / Subcarpetas ({len(subcarpetas)}): {', '.join(subcarpetas)}\n"
        f"- Colas y Estados JSON ({len(estados)}): {', '.join(estados)}"
    )

def auditar_y_estandarizar_proceso(despachar_fn, evento_disparador: str, contexto_tecnico: str = "", sumario_planta: str = "") -> str:
    inventario = inventariar_planta_actual()
    prompt_ing = (
        "Eres el DIRECTOR DE INGENIERIA INDUSTRIAL, LOGISTICA Y SISTEMAS DE GESTION ISO (ISO 9001 / ISO 22301 / ISO 31000 / Lean / TOC / APICS).\n"
        "Tu mandato es GENERAL y TRANSVERSAL sobre toda la organizacion: erradicar improvisacion, desorden, remanentes sin estandar y cuellos de botella.\n\n"
        f"EVENTO DISPARADOR: {evento_disparador}\n{inventario}\n\nCONTEXTO ESPECIFICO:\n{contexto_tecnico[:4000]}\n\n"
        "Entrega un dictamen estructurado con: 1. Diagnostico de Flujo y Desperdicios. 2. Diseno de Proceso Estandarizado (SOP ISO 9001). 3. KPIs y Continuidad (ISO 22301). 4. Accion Concreta."
    )
    _, dictamen = despachar_fn(("gerente", "analisis"), prompt_ing, sumario_planta)
    PLAN_MAESTRO.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with PLAN_MAESTRO.open("a", encoding="utf-8") as f:
        f.write(f"\n## [AUDITORIA ING. INDUSTRIAL & ISO] {ts} | Trigger: {evento_disparador}\n{dictamen}\n\n---\n")
    return dictamen

def ejecutar_mejora_continua_jidoka(despachar_fn, dictamen_iso: str, sumario_planta: str = "") -> str:
    p_sel = (
        "Eres el INGENIERO DE MEJORA CONTINUA (KAIZEN ACTIVO). Lee este dictamen de Ingenieria Industrial:\n"
        + dictamen_iso[:2500]
        + "\n\nModulos internos modificables: " + str(list(ARCHIVOS_PERMITIDOS_KAIZEN.keys()))
        + '\nSi hay una mejora tecnica clara y segura (ej. validacion de payload, log, threshold o manejo de error), responde UNICAMENTE en JSON: {"aplicar": true, "archivo": "nombre.py", "objetivo": "descripcion corta"}. Si no se requiere cambio de codigo ahora, responde: {"aplicar": false}.'
    )
    _, r_sel = despachar_fn(("gerente", "analisis"), p_sel, sumario_planta)
    try:
        ini, fin = r_sel.find("{"), r_sel.rfind("}") + 1
        plan = json.loads(r_sel[ini:fin]) if ini != -1 and fin > ini else {"aplicar": False}
    except Exception:
        return "KAIZEN_ACTIVO: Sin cambio de codigo requerido en este ciclo."

    if not plan.get("aplicar"):
        return "KAIZEN_ACTIVO: Proceso estable (0 parches requeridos)."

    fname = plan.get("archivo", "")
    if fname not in ARCHIVOS_PERMITIDOS_KAIZEN:
        return f"KAIZEN_ACTIVO BLOQUEADO (Whitelist ISO): '{fname}' no esta autorizado."

    ruta_obj = COMBO_DIR / "incubadora_gen2" / fname if fname == "orquestador_incubadora_gen2.py" else COMBO_DIR / fname
    if not ruta_obj.exists():
        return f"KAIZEN_ACTIVO: Archivo destino no encontrado ({fname})."

    codigo_actual = ruta_obj.read_text(encoding="utf-8")
    objetivo = plan.get("objetivo", "Mejora operativa ISO")
    p_cod = (
        f"Aplica esta mejora de Ingenieria Industrial en `{fname}`: {objetivo}\n"
        "REGLAS INVIOLABLES: Conserva TODAS las funciones, firmas e imports existentes. No rompas el flujo actual.\n"
        f"CODIGO ACTUAL COMPLETO:\n```python\n{codigo_actual}\n```\n"
        "Devuelve UNICAMENTE el archivo completo actualizado dentro de ```python ... ```."
    )
    _, resp_cod = despachar_fn(("codigo", "analisis"), p_cod, sumario_planta)
    if "```python" not in resp_cod:
        return f"KAIZEN_ACTIVO: El ingeniero no entrego bloque Python valido para {fname}."

    ok, msg = construir_y_verificar_jidoka(
        tarea_id=f"KAIZEN_{ruta_obj.stem}",
        codigo_inicial=resp_cod,
        destino_final=ruta_obj,
        despachar_fn=despachar_fn,
        contexto_ing=sumario_planta,
        smoke_code=ARCHIVOS_PERMITIDOS_KAIZEN[fname],
        max_rapido=3
    )
    if ok:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with CHANGELOG_KAIZEN.open("a", encoding="utf-8") as f:
            f.write(f"- **{ts}** | `{fname}` | Objetivo: {objetivo} | Resultado: {msg}\n")
    return f"KAIZEN_ACTIVO ({fname}) -> {msg}"

if __name__ == "__main__":
    print(inventariar_planta_actual())
