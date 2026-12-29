"""
JIDOKA SANDBOX & ANDON GATE (ISO 9001 / LEAN MANUFACTURING)
Bucle cerrado obligatorio para cualquier agente que escriba o parchee codigo:
Escribir en Zona Azul (sandbox/) -> Compilar -> Ejecutar Smoke Test -> Diagnosticar Traceback -> Corregir -> Repetir hasta 0 errores.
"""
import ast, json, shutil, subprocess, sys, time
from datetime import datetime
from pathlib import Path

COMBO_DIR = Path(r"C:\Users\net42\combo_router")
SANDBOX_DIR = COMBO_DIR / "sandbox_jidoka"
SANDBOX_DIR.mkdir(parents=True, exist_ok=True)
ALERTAS_GERENCIA = COMBO_DIR / "cosecha_kaizen" / "ALERTAS_ANDON_GERENCIA.md"
COLA_PROFUNDA = COMBO_DIR / "cola_jidoka_profunda.json"
PY_EXE = r"C:\Users\net42\.venv_freellmpool\Scripts\python.exe"

def _extraer_codigo(texto: str) -> str:
    if "```python" in texto:
        return texto.split("```python", 1)[1].split("```", 1)[0].strip()
    if "```" in texto:
        return texto.split("```", 1)[1].split("```", 1)[0].strip()
    return texto.strip()

def _probar_en_sandbox(ruta_archivo: Path, smoke_code: str = "") -> tuple[bool, str]:
    try:
        src = ruta_archivo.read_text(encoding="utf-8")
        if len(src.strip()) < 20:
            return False, "Archivo vacio o truncado (<20 caracteres)."
        ast.parse(src)
    except SyntaxError as se:
        return False, f"SyntaxError linea {se.lineno}, col {se.offset}: {se.msg} | Texto: {se.text}"
    except Exception as ex:
        return False, f"AST/Lectura error: {ex}"

    # Ejecutar prueba real en subproceso aislado (importacion + smoke test)
    harness = (
        f"import sys, importlib.util\n"
        f"sys.path.insert(0, r'{COMBO_DIR}')\n"
        f"spec = importlib.util.spec_from_file_location('mod_test', r'{ruta_archivo}')\n"
        f"mod = importlib.util.module_from_spec(spec)\n"
        f"spec.loader.exec_module(mod)\n"
        f"{smoke_code}\n"
        f"print('JIDOKA_SMOKE_OK')\n"
    )
    test_runner = SANDBOX_DIR / f"_runner_{ruta_archivo.stem}.py"
    test_runner.write_text(harness, encoding="utf-8")
    try:
        proc = subprocess.run([PY_EXE, str(test_runner)], capture_output=True, text=True, timeout=15)
        if proc.returncode == 0 and "JIDOKA_SMOKE_OK" in proc.stdout:
            return True, proc.stdout.strip()
        err = (proc.stderr or proc.stdout or "Fallo silencioso").strip()
        return False, err[-900:]
    except subprocess.TimeoutExpired:
        return False, "TimeoutExpired (>15s): posible bucle infinito al importar/ejecutar."
    except Exception as ex:
        return False, f"SubprocessError: {ex}"

def _reportar_andon_gerencia(tarea_id: str, destino: str, intentos: int, ultimo_error: str):
    ALERTAS_GERENCIA.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    bloque = (
        f"\n## [ANDON ROJO - ESCALACION A GERENCIA] {ts}\n"
        f"- **Tarea / Modulo:** `{tarea_id}` -> Destino: `{destino}`\n"
        f"- **Estado:** Produccion intacta (bloqueado en Sandbox tras {intentos} ciclos de reparacion)\n"
        f"- **Ultimo Traceback Diagnosticado:**\n```text\n{ultimo_error[:1000]}\n```\n---\n"
    )
    with ALERTAS_GERENCIA.open("a", encoding="utf-8") as f:
        f.write(bloque)

def construir_y_verificar_jidoka(
    tarea_id: str,
    codigo_inicial: str,
    destino_final: Path,
    despachar_fn,
    contexto_ing: str,
    smoke_code: str = "",
    max_rapido: int = 3,
    max_profundo: int = 9,
    es_carril_profundo: bool = False
) -> tuple[bool, str]:
    """
    Ejecuta el ciclo cerrado: Escribir en Sandbox -> Correr -> Ver error -> Corregir -> Re-ejecutar.
    Nivel 1 (max_rapido=3): en linea. Nivel 2 (max_profundo=9): fuera de linea antes de Andon a Gerencia.
    """
    limite = max_profundo if es_carril_profundo else max_rapido
    cand_file = SANDBOX_DIR / f"{tarea_id}_{destino_final.name}"
    codigo_actual = _extraer_codigo(codigo_inicial)
    errores_previos = []

    for intento in range(1, limite + 1):
        cand_file.write_text(codigo_actual, encoding="utf-8")
        ok, diag = _probar_en_sandbox(cand_file, smoke_code=smoke_code)
        if ok:
            # Promocion segura con respaldo atomico .bak_jidoka
            destino_final.parent.mkdir(parents=True, exist_ok=True)
            if destino_final.exists():
                shutil.copy2(destino_final, destino_final.with_suffix(destino_final.suffix + ".bak_jidoka"))
            shutil.copy2(cand_file, destino_final)
            return True, f"JIDOKA_OK ({tarea_id} verificado en intento {intento}/{limite})"

        errores_previos.append(diag)
        # Deteccion de estancamiento: si repite exactamente el mismo error 3 veces seguidas
        if len(errores_previos) >= 3 and len(set(errores_previos[-3:])) == 1:
            diag += "\n[ALERTA DE ESTANCAMIENTO: El error se repitio 3 veces identico. Cambia el enfoque estructural.]"

        prompt_fix = (
            f"PARO DE LINEA JIDOKA (Intento {intento}/{limite}) en `{tarea_id}`.\n"
            f"Al ejecutar el codigo en el banco de pruebas real ocurrio este ERROR:\n{diag}\n\n"
            f"CODIGO ACTUAL CON FALLO:\n```python\n{codigo_actual}\n```\n"
            "Corrige la causa raiz del error (sintaxis, comas, imports o logica) y devuelve UNICAMENTE el bloque ```python ... ``` completo y funcional."
        )
        _, resp = despachar_fn(("codigo", "analisis"), prompt_fix, contexto_ing)
        nuevo = _extraer_codigo(resp)
        if nuevo:
            codigo_actual = nuevo

    if not es_carril_profundo:
        # Desviar a carril profundo fuera de linea para no frenar la produccion
        cola = json.loads(COLA_PROFUNDA.read_text(encoding="utf-8")) if COLA_PROFUNDA.exists() else []
        cola.append({
            "tarea_id": tarea_id, "codigo": codigo_actual, "destino": str(destino_final),
            "smoke_code": smoke_code, "ultimo_error": errores_previos[-1][:600]
        })
        COLA_PROFUNDA.write_text(json.dumps(cola[-25:], indent=2, ensure_ascii=False), encoding="utf-8")
        return False, f"JIDOKA_DESVIADO_A_CARRIL_PROFUNDO ({tarea_id} tras {limite} intentos; produccion intacta)"

    _reportar_andon_gerencia(tarea_id, str(destino_final), limite, errores_previos[-1])
    return False, f"ANDON_ROJO_GERENCIA ({tarea_id} escalado tras {limite} intentos en carril profundo)"

if __name__ == "__main__":
    print("JIDOKA SANDBOX CARGADO OK ->", SANDBOX_DIR)
