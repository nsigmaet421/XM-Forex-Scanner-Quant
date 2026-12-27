"""
DEPARTAMENTO DE INGENIERIA DE SISTEMAS Y CONSTRUCCION DE SOFTWARE (ISO/IEC 12207)
Rol: Traducir requerimientos operativos de Ingenieria Industrial y otros departamentos en arquitectura de software limpia,
segura, sin race conditions ni deuda tecnica, entregando codigo listo para aduana Anti-Alucinaciones y Jidoka Sandbox.
"""
from pathlib import Path
from jidoka_sandbox import construir_y_verificar_jidoka

COMBO_DIR = Path(r"C:\Users\net42\combo_router")

ARCHIVOS_AUTORIZADOS_SISTEMAS = {
    "fabrica_evolutiva_kaizen.py": "assert callable(getattr(mod, 'ejecutar_piloto', None))",
    "orquestador_incubadora_gen2.py": "assert callable(getattr(mod, 'correr', None))",
    "taller_tpm.py": "assert callable(getattr(mod, 'procesar_taller_tpm', None))",
    "bivia_gate.py": "assert callable(getattr(mod, 'auditar_y_despachar_iqc', None))",
    "inspector_antialucinaciones.py": "assert callable(getattr(mod, 'auditar_antialucinacion', None))",
    "supervisor_supply_chain.py": "assert callable(getattr(mod, 'verificar_salud_suministro', None))",
}

def disenar_y_construir_software(despachar_fn, especificacion_industrial: str, sumario_planta: str = "") -> tuple[bool, str, str]:
    """
    1. Selecciona el modulo objetivo segun la especificacion de Ingenieria Industrial.
    2. Disena e implementa la solucion en Python limpio (familia Qwen Coder).
    3. Valida fisicamente en Jidoka Sandbox (compilacion + ejecucion + smoke test).
    Retorna: (exito, nombre_archivo, mensaje_resultado)
    """
    import json
    p_plan = (
        "Eres el ARQUITECTO DE INGENIERIA DE SISTEMAS. Analiza esta especificacion de Ingenieria Industrial:\n"
        + especificacion_industrial[:2500]
        + "\n\nModulos del sistema bajo tu jurisdiccion: " + str(list(ARCHIVOS_AUTORIZADOS_SISTEMAS.keys()))
        + '\nSi corresponde implementar una mejora de software concreta y segura, responde SOLO en JSON: {"construir": true, "archivo": "nombre.py", "arquitectura": "descripcion tecnica de la solucion"}. Si no requiere cambio de codigo, responde: {"construir": false}.'
    )
    _, r_plan = despachar_fn(("codigo", "gerente"), p_plan, sumario_planta)
    try:
        ini, fin = r_plan.find("{"), r_plan.rfind("}") + 1
        orden = json.loads(r_plan[ini:fin]) if ini != -1 and fin > ini else {"construir": False}
    except Exception:
        return True, "NONE", "ING_SISTEMAS: Sin orden de construccion de codigo en este ciclo."

    if not orden.get("construir"):
        return True, "NONE", "ING_SISTEMAS: Arquitectura estable (sin cambios de codigo requeridos)."

    fname = orden.get("archivo", "")
    if fname not in ARCHIVOS_AUTORIZADOS_SISTEMAS:
        return False, fname, f"ING_SISTEMAS BLOQUEADO (Jurisdiccion): '{fname}' fuera de alcance autorizado."

    ruta_obj = COMBO_DIR / "incubadora_gen2" / fname if fname == "orquestador_incubadora_gen2.py" else COMBO_DIR / fname
    if not ruta_obj.exists():
        return False, fname, f"ING_SISTEMAS: Archivo no encontrado ({fname})."

    codigo_actual = ruta_obj.read_text(encoding="utf-8")
    arq = orden.get("arquitectura", "Mejora estructural de sistemas")
    p_build = (
        f"Eres el INGENIERO DE SISTEMAS SENIOR. Implementa esta mejora en `{fname}`: {arq}\n"
        "ESTANDARES DE INGENIERIA DE SOFTWARE:\n"
        "- Conserva TODAS las funciones, firmas e imports existentes.\n"
        "- Manejo explicito de excepciones, timeouts y escrituras atomicas.\n"
        "- Codigo Python limpio, determinista y sin dependencias inventadas.\n"
        f"CODIGO ACTUAL:\n```python\n{codigo_actual}\n```\n"
        "Devuelve UNICAMENTE el codigo completo actualizado dentro de ```python ... ```."
    )
    _, resp_cod = despachar_fn(("codigo",), p_build, sumario_planta)
    if "```python" not in resp_cod:
        return False, fname, f"ING_SISTEMAS: No se genero bloque Python valido para {fname}."

    ok_j, msg_j = construir_y_verificar_jidoka(
        tarea_id=f"SIS_{ruta_obj.stem}",
        codigo_inicial=resp_cod,
        destino_final=ruta_obj,
        despachar_fn=despachar_fn,
        contexto_ing=sumario_planta,
        smoke_code=ARCHIVOS_AUTORIZADOS_SISTEMAS[fname],
        max_rapido=3
    )
    return ok_j, fname, f"ING_SISTEMAS ({fname}) -> {msg_j}"
