"""
DEPARTAMENTO DE INGENIERIA DE SISTEMAS Y CONSTRUCCION DE SOFTWARE (ISO/IEC 12207 + MODELO V)
"""
import json, urllib.request
from pathlib import Path
from jidoka_sandbox import construir_y_verificar_jidoka

COMBO_DIR = Path(r"C:\Users\net42\combo_router")
NUEVOS_DIR = COMBO_DIR / "departamentos_construidos"
NUEVOS_DIR.mkdir(parents=True, exist_ok=True)

ARCHIVOS_EXISTENTES = {
    "fabrica_evolutiva_kaizen.py": "assert callable(getattr(mod, 'ejecutar_piloto', None))",
    "orquestador_incubadora_gen2.py": "assert callable(getattr(mod, 'correr', None))",
    "taller_tpm.py": "assert callable(getattr(mod, 'procesar_taller_tpm', None))",
    "bivia_gate.py": "assert callable(getattr(mod, 'auditar_y_despachar_iqc', None))",
    "inspector_antialucinaciones.py": "assert callable(getattr(mod, 'auditar_antialucinacion', None))",
    "supervisor_supply_chain.py": "assert callable(getattr(mod, 'verificar_salud_suministro', None))",
    "ing_sistemas.py": "assert callable(getattr(mod, 'disenar_y_construir_software', None))",
}

def _llamar_sistemas_8k(mision: str, ctx: str) -> str:
    url = "http://" + "127.0.0.1" + ":8318/v1/chat/completions"
    body = {
        "model": "codigo",
        "messages": [
            {"role": "system", "content": f"Eres el INGENIERO DE SISTEMAS SENIOR. Contexto:\n{ctx[:2600]}\nEntrega codigo Python completo y limpio."},
            {"role": "user", "content": mision}
        ],
        "max_tokens": 8192,
        "temperature": 0.1
    }
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), headers={"Content-Type": "application/json", "Authorization": "Bearer combo-local"})
    try:
        with urllib.request.urlopen(req, timeout=95) as r:
            return json.loads(r.read().decode("utf-8"))["choices"][0]["message"].get("content", "")
    except Exception as e:
        return f"[ERROR: {e}]"

def disenar_y_construir_software(despachar_fn, especificacion_industrial: str, sumario_planta: str = "") -> tuple[bool, str, str]:
    nuevos = [f"departamentos_construidos/{f.name}" for f in NUEVOS_DIR.glob("*.py") if f.name != "__init__.py"]
    p_plan = (
        "Eres el ARQUITECTO DE INGENIERIA DE SISTEMAS (Modelo V). Analiza esta especificacion:\n" + especificacion_industrial[:2500]
        + f"\nModulos existentes: {list(ARCHIVOS_EXISTENTES.keys())}\nModulos nuevos creados: {nuevos}\n"
        + 'Responde SOLO en JSON: {"accion": "editar|crear|ninguna", "archivo": "nombre.py o departamentos_construidos/nombre.py", "arquitectura": "descripcion tecnica"}.'
    )
    _, r_plan = despachar_fn(("codigo", "gerente"), p_plan, sumario_planta)
    try:
        ini, fin = r_plan.find("{"), r_plan.rfind("}") + 1
        orden = json.loads(r_plan[ini:fin]) if ini != -1 and fin > ini else {"accion": "ninguna"}
    except Exception:
        return True, "NONE", "ING_SISTEMAS: Sin orden en este ciclo."

    accion = orden.get("accion", "ninguna")
    if accion == "ninguna":
        return True, "NONE", "ING_SISTEMAS: Arquitectura estable."

    fname = orden.get("archivo", "").replace("\\", "/")
    arq = orden.get("arquitectura", "Mejora estructural Modelo V")
    if accion == "crear" or fname.startswith("departamentos_construidos/"):
        base_name = Path(fname).name
        if not base_name.endswith(".py"): base_name += ".py"
        ruta_obj = NUEVOS_DIR / base_name
        smoke = "assert len(dir(mod)) > 4, 'Modulo nuevo vacio'"
        p_build = f"Crea el nuevo modulo Python `{base_name}` segun: {arq}\nCodigo autocontenido, funciones con docstrings, manejo de errores y `if __name__ == '__main__':` de autoverificacion.\nEntrega SOLO ```python ... ```."
    else:
        base_name = Path(fname).name
        if base_name not in ARCHIVOS_EXISTENTES:
            return False, base_name, f"ING_SISTEMAS BLOQUEADO: '{base_name}' fuera de jurisdiccion."
        ruta_obj = COMBO_DIR / "incubadora_gen2" / base_name if base_name == "orquestador_incubadora_gen2.py" else COMBO_DIR / base_name
        smoke = ARCHIVOS_EXISTENTES[base_name]
        cod_prev = ruta_obj.read_text(encoding="utf-8")
        p_build = f"Actualiza `{base_name}` implementando: {arq}\nConserva TODAS las funciones e imports existentes.\nCODIGO ACTUAL:\n```python\n{cod_prev}\n```\nEntrega SOLO ```python ... ```."

    resp_cod = _llamar_sistemas_8k(p_build, sumario_planta)
    if "```" not in resp_cod and not any(resp_cod.lstrip().startswith(k) for k in ('"""', "import ", "from ", "def ")):
        return False, base_name, f"ING_SISTEMAS: Sin bloque Python valido para {base_name}."

    ok_j, msg_j = construir_y_verificar_jidoka(f"SIS_{ruta_obj.stem}", resp_cod, ruta_obj, despachar_fn, sumario_planta, smoke_code=smoke, max_rapido=3)
    return ok_j, base_name, f"ING_SISTEMAS [{accion.upper()}] ({base_name}) -> {msg_j}"
