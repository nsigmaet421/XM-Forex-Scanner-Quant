# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 02
- **Fecha:** 2026-12-28 16:52:27
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `198,163`

---

# DOCUMENTO DE INGENIERÍA DE SOFTWARE, OPERACIONES Y ECONOMÍA DE TOKENS
## PLANTA DE I+D+i INDUSTRIAL (v2.8) — TRACK 3: ARQUITECTURA, HERRAMIENTAS, FLUJO Y PRESUPUESTO
### RONDA 02: CRUCE INTER-TRACKS, ESPECIFICACIONES TÉCNICAS DETERMINISTAS Y PRESUPUESTO EXACTO

**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Estado:** [DECISIÓN DE PLANTA] / [CONFIRMADO]
**Autor:** Arquitecto Jefe de Construcción de Planta, Software Interno y Economía de Tokens (Track 3)
**Motor Base:** Qwen3 Coder Plus

---

# PREÁMBULO: AUDITORÍA Y CRÍTICA A LOS TRACKS 1 Y 2 (RONDA 01)

[DECISIÓN DE PLANTA] Antes de emitir las especificaciones constructivas de la Ronda 02, el Track 3 audita y responde punto por punto a los hallazgos de los Tracks 1 y 2 para garantizar coherencia arquitectónica absoluta.

### Crítica al Track 1 (Auditoría, Normativa e Integración)
1. **Hallazgo sobre Colisión de Magic Numbers (C1/C16):** El Track 1 identifica correctamente 5 magic numbers (`16022026`, `66202600`, `202105`, `202109`, `20262020`). Sin embargo, su propuesta de crear un `Protocol` abstracto en Python (`DUTInterface`) es inviable operativamente porque los bots actuales no usan Programación Orientada a Objetos estructurada; son scripts procedurales. **Decisión Track 3:** No se refactorizará el código del DUT para implementar interfaces abstractas. Se utilizará inyección de variables de entorno y un Wrapper de Subproceso (`planta_core/adapters/dut_wrapper.py`) que intercepte `sys.argv` y parchee constantes en memoria antes de la ejecución.
2. **Hallazgo sobre MSA y Esquema JSON:** El esquema propuesto por el Track 1 para `oraculo_certificado.json` es correcto estructuralmente pero omite el campo `hash_sha256_casos_prueba`. Si los casos de prueba mutan, el certificado MSA queda invalidado. **Decisión Track 3:** Se añade el campo obligatorio `test_suite_hash` al esquema MSA definitivo en este documento.
3. **Hallazgo sobre AST insuficiente:** El Track 1 acierta al indicar que el AST no detecta fugas sutiles. **Decisión Track 3:** La validación dinámica de causalidad (pruebas de purga/embargo) se delega exclusivamente al Oráculo ejecutando `tests/test_etapa5.py::test_no_lookahead_slow_candle` como parte de TRL 4. El AST es solo Gate 0.

### Crítica al Track 2 (Viabilidad Realista y Anti-Burocracia)
1. **Dictamen TOC sobre Burocracia:** El Track 2 declara correctamente que P04, P06 y P08 son desperdicio (Muda) en TRL 1-3. **Decisión Track 3:** Se adopta el Subconjunto Mínimo Viable de Planta (SMVP). Los procesos transversales documentales se apagan programáticamente mediante un flag `planta_mode: "SMVP"` en `config_producto/entorno_ejecucion.json`.
2. **Fusión de DFMEA con T01-T22:** El Track 2 propone eliminar el DFMEA textual y sustituirlo por tests. **Decisión Track 3:** Parcialmente aceptado. El Constructor LLM no gastará tokens redactando tablas DFMEA en Markdown. En su lugar, generará directamente el código de los tests (T01-T22) como mecanismo de mitigación (Poka-Yoke). El DFMEA se reduce a un mapeo JSON determinista entre Defecto (C1-C26) y Test (T01-T22) mantenido por el Archivero.
3. **Circuit Breaker de Burocracia:** La regla del Track 2 `(Tokens documentación / Tokens código) > 0.5 = Abortar` es excelente. **Decisión Track 3:** Se implementa matemáticamente en `planta_core/token_accounting.py` como límite duro.

---

# OBJETIVO 1: ARQUITECTURA COMPLETA DE CONSTRUCCIÓN DE LA PLANTA (FASE F0-F4)

[DECISIÓN DE PLANTA] La construcción de la planta sigue estrictamente el Plan Maestro de Implantación Escalonado (§16.8 de v2.8). Ninguna fase avanza si el gate de salida no se cumple determinísticamente.

## 1.1 Fase F0: Inventario Normativo y Saneamiento de Fontanería (Días 1-3)

**Objetivo:** Resolver los bloqueos físicos de arranque (C5, C6, C21, C24) y establecer la fuente única de verdad.

### Paso 1.1.1: Corrección de Dependencias (C5)
El archivo actual `requirements.txt` (88 bytes) es reemplazado por el siguiente manifiesto exacto, extraído mediante análisis estático de todos los `import` del repositorio:

```text
# requirements.txt [PLANTA v2.8 - F0]
numpy>=1.24.3
pandas>=2.0.3
scipy>=1.11.1
scikit-learn>=1.3.0
MetaTrader5>=5.0.45
streamlit>=1.28.0
yfinance>=0.2.28
python-dotenv>=1.0.0
requests>=2.31.0
joblib>=1.3.2
jsonschema>=4.19.0
pytest>=7.4.0
pytest-timeout>=2.1.0
```

### Paso 1.1.2: Unificación de Arranque (C6, C7, C8)
Se elimina `ARRANCAR_GEN1_FUSION.bat` y `INICIAR.bat`. Se crea un único script Python determinista `planta_core/cli_planta.py` que gestiona el ciclo de vida.

**Código Estructural `planta_core/cli_planta.py`:**
```python
import sys
import subprocess
import time
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENV_PYTHON = ROOT / ".venv" / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
CONFIG_ENTORNO = ROOT / "config_producto" / "entorno_ejecucion.json"
MAX_REINTENTOS = 5 # Resuelve C7

def cargar_entorno():
    if not CONFIG_ENTORNO.exists():
        print("[FATAL] Falta config_producto/entorno_ejecucion.json")
        sys.exit(1)
    return json.loads(CONFIG_ENTORNO.read_text(encoding="utf-8"))

def ejecutar_dut(dut_script: str, args: list):
    entorno = cargar_entorno()
    max_reintentos = MAX_REINTENTOS
    intentos = 0
    
    while intentos < max_reintentos:
        cmd = [str(VENV_PYTHON), str(ROOT / dut_script)] + args
        
        # Inyectar variables de entorno para alineación C1/C2
        env_vars = {
            "PLANTA_MAGIC_ID": entorno.get("magic_id", "0"),
            "PLANTA_STATE_PATH": str(ROOT / "logs" / entorno.get("state_file", "estado.json")),
            "PLANTA_MODE": entorno.get("nivel_aislamiento", "SANDBOX")
        }
        
        proc = subprocess.run(cmd, env={**dict(sys.environ), **env_vars}, capture_output=True, text=True)
        
        if proc.returncode == 0:
            print("[PLANTA] DUT finalizado limpiamente.")
            break
        elif proc.returncode == 99: # Código transitorio definido por planta
            intentos += 1
            print(f"[PLANTA] Error transitorio. Reintento {intentos}/{max_reintentos}...")
            time.sleep(10)
        else:
            print(f"[PLANTA] Error fatal (C8 corregido). Exit code: {proc.returncode}")
            print(proc.stderr)
            sys.exit(proc.returncode)
            
    if intentos >= max_reintentos:
        print("[ANDON] Límite de reintentos alcanzado. Deteniendo línea.")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python cli_planta.py <ruta_dut> [args...]")
        sys.exit(1)
    ejecutar_dut(sys.argv[1], sys.argv[2:])
```

### Paso 1.1.3: Resolución de Drift de Versiones (C24)
Se crea `version.json` en la raíz. Todo módulo debe leer de aquí.
```json
{
  "planta_version": "2.8.0",
  "dut_version": "v66.2-REFORMATTED",
  "build_timestamp_utc": "2026-12-29T00:00:00Z",
  "git_commit_hash": "PENDIENTE_INYECCION"
}
```

**Gate de Salida F0:** `python .venv/Scripts/python -c "import MetaTrader5, sklearn, jsonschema"` retorna exit code 0. `cli_planta.py` ejecuta un dummy sin bucle infinito.

## 1.2 Fase F1: Procesos Críticos (Oráculo, Rejection Logger, Baseline) (Días 4-10)

### Paso 1.2.1: Implementación de Rejection Logging (C3)
Se crea `planta_core/rejection_logger.py`. Este módulo será inyectado vía monkey-patching o importación forzada en el wrapper del DUT.

**Código Completo `planta_core/rejection_logger.py`:**
```python
import csv
import os
from datetime import datetime, timezone
from pathlib import Path
import threading

RECHAZOS_PATH = Path(__file__).resolve().parent.parent / "logs" / "rechazos.csv"
LOCK = threading.Lock()
CAMPOS = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]

def inicializar_csv():
    RECHAZOS_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not RECHAZOS_PATH.exists():
        with open(RECHAZOS_PATH, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CAMPOS)

def registrar_rechazo(entidad: str, canal: str, codigo_filtro: str, valor_medido: float, umbral: float, detalle: str):
    """Contrato §8.4. Llamada obligatoria por cada candidato descartado."""
    with LOCK:
        inicializar_csv()
        fila = [
            datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
            entidad, canal, codigo_filtro, 
            round(valor_medido, 6), round(umbral, 6), detalle
        ]
        with open(RECHAZOS_PATH, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(fila)

def obtener_tasa_explicacion(evaluaciones_totales: int, aceptados: int, errores_procesamiento: int) -> float:
    """Validación para Gate T21."""
    if not RECHAZOS_PATH.exists():
        return 0.0
    with open(RECHAZOS_PATH, mode="r", encoding="utf-8") as f:
        rechazos_con_log = sum(1 for _ in csv.reader(f)) - 1 # Menos header
    denominador = evaluaciones_totales - aceptados - errores_procesamiento
    if denominador <= 0:
        return 1.0 if evaluaciones_totales == aceptados else 0.0
    return rechazos_con_log / denominador
```

### Paso 1.2.2: Corrección de Anexo B (Regression Suite) y Anexo C (Baseline)
Se corrigen los bugs declarados en §B.37.

**Fragmento corregido para `planta_core/pre_deployment_checklist.py` (Bug Anexo B: TimeoutExpired):**
```python
import subprocess
import pytest

def t03_arranque_30s(ruta_dut: str) -> dict:
    try:
        proc = subprocess.run(
            ["python", "-m", "pytest", ruta_dut, "--timeout=30"],
            capture_output=True, text=True, timeout=35
        )
        if proc.returncode != 0:
            return {"test": "T03", "pasado": False, "error": f"Exit code {proc.returncode}: {proc.stderr[:200]}"}
        return {"test": "T03", "pasado": True, "error": None}
    except subprocess.TimeoutExpired:
        # CORRECCIÓN BUG ANEXO B: Devolver False explícitamente
        return {"test": "T03", "pasado": False, "error": "C7: Watchdog timeout excedido (>30s)"}
```

**Fragmento corregido para `planta_core/baseline_comparison.py` (Bug Anexo C: bloqueante siempre False):**
```python
import json
from pathlib import Path

BASELINE_PATH = Path(__file__).resolve().parent.parent / "logs" / "baseline_inmutable.json"

def comparar_direction_aware(candidato_metrics: dict) -> dict:
    baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    ref = baseline["metricas_referencia"]
    dir_opt = baseline["direccion_optimizacion"]
    tol = baseline["tolerancia_regresion"]
    
    fallos = []
    for eje, direccion in dir_opt.items():
        val_cand = candidato_metrics.get(eje)
        val_base = ref.get(eje)
        val_tol = tol.get(eje, 0.0)
        
        if val_cand is None or val_base is None:
            continue
            
        if direccion == "max" and val_cand < (val_base - val_tol):
            fallos.append(f"Regresión en {eje}: {val_cand} < {val_base} - {val_tol}")
        elif direccion == "min" and val_cand > (val_base + val_tol):
            fallos.append(f"Regresión en {eje}: {val_cand} > {val_base} + {val_tol}")
            
    aprobado = len(fallos) == 0
    
    # CORRECCIÓN BUG ANEXO C: Actualizar estado_validacion físicamente
    if aprobado:
        baseline["estado_validacion"] = "VALIDADO_CONTRA_CANDIDATO"
        BASELINE_PATH.write_text(json.dumps(baseline, indent=2), encoding="utf-8")
        
    return {"aprobado": aprobado, "fallos": fallos, "bloqueante": not aprobado}
```

**Gate de Salida F1:** `rejection_logger.py` escribe CSV válido. `t03_arranque_30s` devuelve `False` ante timeout. `comparar_direction_aware` modifica `estado_validacion` en disco.

## 1.3 Árbol Completo de Directorios Post-Fase F1

```text
XM_Forex_Scanner_Final/
├── .venv/                                   # Entorno virtual estricto (C6)
├── version.json                             # Fuente única de verdad (C24)
├── requirements.txt                         # Corregido (C5)
├── config_producto/                         # Inyección externa agnóstica
│   ├── entorno_ejecucion.json               # Contrato §2.1, Magic IDs (C1)
│   ├── lista_roja_operador.json             # Contrato §2.2
│   └── catalogo_filtros_dut.json            # Contrato §8.4
├── logs/
│   ├── rechazos.csv                         # Generado por rejection_logger (C3)
│   ├── baseline_inmutable.json              # Anexo C corregido
│   ├── objetivos_operador.json              # Contrato §10.1
│   ├── tokens_gastados.json                 # Track 3 Obj 4
│   ├── capa/                                # Proceso P01 (JSONs)
│   ├── msa/                                 # Proceso P02 (JSONs)
│   └── evidencias/index.json                # Hashes SHA-256 (§16.10)
├── planta_core/                             # Motor Industrial (NUEVO)
│   ├── __init__.py
│   ├── cli_planta.py                        # Sustituto de .bat (C7, C8)
│   ├── fsm_engine.py                        # Máquina de estados S1-S6
│   ├── rejection_logger.py                  # Anexo A corregido (C3)
│   ├── pre_deployment_checklist.py          # Anexo B corregido (22 tests)
│   ├── baseline_comparison.py               # Anexo C corregido
│   ├── diagnostico_vm.py                    # Anexo E corregido (8 pasos)
│   ├── monitor_agotamiento.py               # §B.15
│   ├── token_accounting.py                  # Control de presupuesto
│   ├── schemas/                             # JSON Schemas Draft 2020-12
│   │   ├── schema_preregistro.json
│   │   ├── schema_evidencia_oraculo.json
│   │   └── schema_expediente_ciclo.json
│   └── adapters/
│       └── dut_wrapper.py                   # Interceptor de MT5 y stdout
├── experimento_tiro_unico_500/              # CUARENTENA ESTRICTA
│   └── ... (Archivos legados intactos)
├── research/
│   ├── aduana_archivero.py                  # Refactorizado (lee lista_roja_operador.json)
│   ├── track_automatizado/
│   │   └── runner_stage_gate.py             # Modificado para usar SMVP
│   └── shared/
│       ├── registro_hipotesis.json
│       └── indice_resultados.json
├── tests/
│   ├── test_etapa5.py                       # Legacy sintético
│   └── test_regresion.py                    # Anexo D corregido (T01-T22)
└── xm_forex/                                # Dominio (Solo lectura para Planta)
    └── ...
```

---

# OBJETIVO 2: PROGRAMAS, SCRIPTS Y APLICACIONES POR ESPECIALISTA

[DECISIÓN DE PLANTA] Las herramientas se definen bajo el régimen SMVP dictado por el Track 2. Cero generación de texto decorativo. Todo output es código, JSON o CSV.

## 2.1 Explorador (LLM - Proveedor C: Cuota Ilimitada/RPM Limitado)

*   **Activación:** Apagado durante F0-F1. Encendido en S2 (RESEARCH) solo cuando TRL 3 esté verde.
*   **Prompt System Estricto (Anti-Alucinación y Anti-Burocracia):**
    ```text
    ERES EL EXPLORADOR DE LA PLANTA I+D+i (v2.8).
    REGLA 1: Prohibido generar texto explicativo fuera del bloque JSON.
    REGLA 2: Prohibido proponer estrategias de trading. Solo propones mecanismos estadísticos (Series temporales, EVT, Markov).
    REGLA 3: Tu output DEBE validar contra el JSON Schema 'schema_preregistro.json'.
    REGLA 4: Circuit Breaker: Si tu output contiene más de 200 tokens fuera del bloque JSON, el sistema te penalizará.
    DEVUELVE ÚNICAMENTE:
    ```json
    {
      "variable_dependiente": "profit_factor",
      "direccion_efecto": "incremento",
      "umbral_minimo": 1.5,
      "ventana_temporal_bars": 500,
      "mecanismo_cientifico": "Aplicación de proceso de Hawkes auto-excitado para filtrar clusters de volatilidad...",
      "criterio_falsacion": "Si PF OOS < 1.5 tras N=1000 simulaciones MC, hipótesis falsa."
    }
    ```
    ```
*   **Contrato de Entrada:** Lee `research/shared/indice_resultados.json` para no repetir hipótesis falsadas.
*   **Contrato de Salida:** JSON puro validado por `aduana_archivero.py`.

## 2.2 Constructor (LLM - Proveedores A/B: Bolsa 100M Tokens)

*   **Activación:** S3 (DESIGN) y S5 (AMEND).
*   **Restricción TOC (Track 2):** Prohibido generar DFMEAs en Markdown. Debe generar directamente código Python para `tests/test_regresion.py`.
*   **Interfaz:** Recibe el diff exacto del error del Oráculo.
*   **Prompt System Estructural:**
    ```text
    ERES EL CONSTRUCTOR. TU ÚNICO OBJETIVO ES ESCRIBIR CÓDIGO PYTHON QUE PASE LA REGRESSION SUITE.
    NO GENERES DOCUMENTACIÓN. NO JUSTIFIQUES NORMAS ISO.
    INPUT: Reporte de fallo del Oráculo (JSON).
    OUTPUT: Bloque ```python con la función corregida o el test unitario nuevo.
    LÍMITE: Máximo 4000 tokens por respuesta. Si excedes, el Archivero truncará.
    ```
*   **Herramienta de Apoyo:** `planta_core/schemas/schema_evidencia_oraculo.json` define exactamente qué campos de error recibirá.

## 2.3 Red Team (LLM - Proveedor D: Cuota Media)

*   **Activación:** Apagado hasta TRL 4. En TRL 4+, solo audita el diff del último commit.
*   **Función Determinista:** Buscar violaciones de Lista Roja y Look-Ahead Bias dinámico.
*   **Contrato de Salida Obligatorio:**
    ```json
    {
      "veredicto": "APROBADO" | "RECHAZADO",
      "defectos_encontrados": ["C13: Uso de res.order en lugar de position.ticket"],
      "riesgo_estadistico": "DSR no calculable, n_trials no declarado"
    }
    ```
    *Nota:* Si el output no contiene `"veredicto": "..."`, el FSM revierte automáticamente a S3.

## 2.4 Oráculo (Python Determinista - Cero Tokens)

Es el componente más crítico. Ejecuta `planta_core/pre_deployment_checklist.py` y `planta_core/adapters/dut_wrapper.py`.

**Código Completo `planta_core/adapters/dut_wrapper.py` (Resuelve C1, C2, C6, C16):**
```python
import subprocess
import sys
import json
import os
from pathlib import Path
from planta_core.rejection_logger import inicializar_csv

ROOT = Path(__file__).resolve().parent.parent
ENTORNO_CFG = ROOT / "config_producto" / "entorno_ejecucion.json"

def ejecutar_sandbox(dut_path: str, nivel: str) -> dict:
    """Ejecuta el DUT aislado, inyectando configuración de planta."""
    cfg = json.loads(ENTORNO_CFG.read_text(encoding="utf-8"))
    
    # Resolver C6: Forzar intérprete del entorno virtual
    venv_python = ROOT / ".venv" / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    
    # Resolver C1/C2: Inyectar variables de entorno para que el DUT lea rutas correctas
    env = os.environ.copy()
    env["PLANTA_MAGIC_ID"] = str(cfg.get("magic_id", 999999))
    env["PLANTA_STATE_FILE"] = str(ROOT / "logs" / cfg.get("state_file", "estado.json"))
    env["PLANTA_NIVEL_AISLAMIENTO"] = nivel
    
    # Resolver C3: Forzar inicialización de CSV de rechazos antes de que el DUT arranque
    inicializar_csv()
    
    try:
        proc = subprocess.run(
            [str(venv_python), dut_path, "--dry-run" if nivel == "SANDBOX" else "--live"],
            env=env,
            capture_output=True,
            text=True,
            timeout=3600 # 1 hora máximo para dry run
        )
        return {
            "exit_code": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "success": proc.returncode == 0
        }
    except subprocess.TimeoutExpired:
        return {"exit_code": -1, "stdout": "", "stderr": "Timeout Sandbox", "success": False}
```

## 2.5 Archivero (Python Determinista - Cero Tokens)

Refactorización de `research/aduana_archivero.py` para externalizar la lógica de dominio (Track 1 hallazgo).

**Modificación exacta en `auditar_codigo_candidato`:**
```python
# ANTES (Hardcoded en aduana_archivero.py):
# pares_prohibidos = ["EURUSD", "GBPUSD", "AUDUSD", "USDCAD", "BTCUSD", "US30", "NAS100"]

# DESPUÉS (Leído de Lista Roja Operador):
LISTA_ROJA_PATH = Path(__file__).resolve().parent.parent / "config_producto" / "lista_roja_operador.json"
def cargar_lista_roja():
    if not LISTA_ROJA_PATH.exists():
        return []
    cfg = json.loads(LISTA_ROJA_PATH.read_text(encoding="utf-8"))
    return cfg.get("pares_prohibidos", [])

def auditar_codigo_candidato(ruta_py: str | Path) -> dict:
    # ...
    pares_prohibidos = cargar_lista_roja()
    for par in pares_prohibidos:
        if par.upper() in codigo.upper():
            errores.append(f"VIOLACION_LISTA_ROJA: Par no autorizado '{par}'.")
    # ...
```

## 2.6 Operador (Humano)

*   **Interfaz Mínima:** No lee JSONs masivos. Ejecuta `python planta_core/cli_planta.py --dashboard` que lanza un Streamlit mínimo leyendo `logs/tokens_gastados.json` y `logs/rechazos.csv`.
*   **Kill-Switch Físico:** Comando `python planta_core/fsm_engine.py --kill-switch`. Envía señal SIGTERM a todos los subprocesos hijos y cierra posiciones MT5 si `nivel_aislamiento == "PRODUCCION"`.

---

# OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

[DECISIÓN DE PLANTA] Se traza el flujo exacto integrando el SMVP (Track 2) y la arquitectura técnica (Track 1).

## 3.1 Flujo de Construcción (Fase A: F0 → F4)

Este flujo es secuencial y determinista.

| Paso | Fase | Acción Exacta | Script/Módulo | Gate de Corte (Andon) | Manejo de Error / CAPA |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | F0 | Crear `.venv` y poblar `requirements.txt` corregido. | `INSTALAR.bat` refactorizado | `pip check` retorna 0. | Rollback manual. |
| 2 | F0 | Crear `config_producto/entorno_ejecucion.json` con Magic ID unificado. | Manual (Operador) | JSON Schema valida. | Abortar arranque. |
| 3 | F0 | Verificar imports críticos en intérprete `.venv`. | `cli_planta.py --check-deps` | Exit code 0. | Registrar CAPA Clase C2. |
| 4 | F1 | Implementar `rejection_logger.py` y forzar llamada en `main.py`. | Constructor LLM + Oráculo | `test_rejection_logging.py` pasa. | Retrabajo S5. |
| 5 | F1 | Corregir `pre_deployment_checklist.py` (Bug Timeout). | Constructor LLM | T03 devuelve False en timeout. | Retrabajo S5. |
| 6 | F1 | Corregir `baseline_comparison.py` (Bug bloqueante). | Constructor LLM | `estado_validacion` cambia en disco. | Retrabajo S5. |
| 7 | F2 | Externalizar Lista Roja en `aduana_archivero.py`. | Constructor LLM | Auditoría AST pasa sin hardcoding. | Retrabajo S5. |
| 8 | F2 | Crear `dut_wrapper.py` para inyección de entorno. | Oráculo | Sandbox ejecuta dummy sin crash. | Retrabajo S5. |
| 9 | F3 | Ejecutar Regression Suite Nivel 1 (T01-T04) sobre DUT real. | `cli_planta.py --test smoke` | 4/4 Tests pasan. | Andon: Bloqueo de promoción. |
| 10 | F4 | Ejecutar Suite Nivel 2-4 (T05-T22). | `cli_planta.py --test full` | 22/22 Tests pasan. | Andon: Bloqueo de SDCA. |

## 3.2 Flujo de Operación Continua (Fase B: Ciclo DCOR sobre DUT)

Una vez construida la planta, el ciclo continuo sobre un DUT opera así:

1.  **S1: PLAN (Archivero)**
    *   Lee `orden_trabajo.json`.
    *   Valida presupuesto de tokens disponible en `token_accounting.py`.
    *   Genera `expediente_ciclo.json` con ID único.
2.  **S2: RESEARCH (Explorador LLM)**
    *   *Condición:* Solo si `planta_mode != "SMVP_BASICO"`.
    *   Lee `indice_resultados.json` para evitar repeticiones (Cuello #1).
    *   Genera hipótesis JSON.
    *   Archivero valida contra `schema_preregistro.json`. Si falla, Andon y retorno a S2.
3.  **S3: DESIGN (Constructor LLM + Red Team LLM)**
    *   Constructor recibe pre-registro. Genera código Python en `research/track_automatizado/bots/challenger_{hid}/bot_{hid}.py`.
    *   *Regla Anti-Burocracia:* Constructor NO genera DFMEA textual. Genera tests.
    *   Red Team recibe código. Evalúa look-ahead bias y Lista Roja.
    *   Output: `03_auditoria_redteam.json`. Si `veredicto == "RECHAZADO"`, Andon y retorno a S3 (Máx 2 ciclos, luego S5 AMEND o descarte).
4.  **S4: INTEGRATE (Oráculo Python)**
    *   Ejecuta `dut_wrapper.py` sobre el challenger.
    *   Ejecuta `pre_deployment_checklist.py` (T01-T22).
    *   Calcula métricas usando `baseline_comparison.py`.
    *   Output: `04_evidencia_oraculo.json`.
    *   *Gate TRL 3-6:* Si algún test falla, Andon. Transición a S5.
5.  **S5: AMEND (Constructor LLM)**
    *   Recibe `04_evidencia_oraculo.json` con los errores exactos.
    *   Corrige código. Máximo 2 iteraciones. Si no converge, expediente cerrado como FALLIDO.
6.  **S6: CERRADO (Archivero)**
    *   Calcula hashes SHA-256 de todos los artefactos.
    *   Actualiza `BITACORA_KAIZEN.md` y `registro_hipotesis.json` (incrementa `n_trials` honestamente).
    *   Evalúa Monitor de Agotamiento (§B.15). Si convergen 4 indicadores por 5 iteraciones, alerta al Operador para abrir Gen 2.

## 3.3 Manejo de Errores, Reintentos, CAPA y MSA

*   **CAPA (P01):** Si el Oráculo detecta un defecto Clase C0 (ej. fuga de datos confirmada), `fsm_engine.py` detiene el pipeline, llama a `logs/capa/generar_capa(defecto_id)` y exige que el Constructor añada un test permanente a `test_regresion.py` antes de reanudar.
*   **MSA (P02):** Cada 50 iteraciones, el Oráculo inyecta deliberadamente un bug conocido (ej. `.shift(-1)`) en un archivo temporal y verifica que `aduana_archivero.auditar_codigo_candidato` lo detecta. Si Sensibilidad < 0.95, la planta entra en Andon de calibración.
*   **Reintentos:** `cli_planta.py` limita a 5 reintentos por ejecución. `fsm_engine.py` limita a 2 ciclos de Amend (S5) por expediente.

---

# OBJETIVO 4: INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS

[DECISIÓN DE PLANTA] Basado en las 4 métricas de productividad (§B.17) y el principio de inversión de capacidad (§B.18). Se asume una bolsa principal de 100,000,000 de tokens para modelos caros (Proveedor A/B) y cuota renovable diaria para modelo económico (Proveedor C).

## 4.1 Fase A: Construcción y Certificación de la Planta (Presupuesto Único)

Esta fase consume tokens exclusivamente en la creación de la infraestructura. No hay iteración experimental aún.

### Tabla 4.1.1: Asignación por Etapa y Módulo

| Etapa | Módulo Objetivo | Acción LLM | Rol | Proveedor | Tokens Estimados (Input+Output) | Justificación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| F0 | `requirements.txt`, `cli_planta.py` | Refactorización de arranque | Constructor | A (Principal) | 15,000 | Lectura de repo + generación de 2 archivos. |
| F0 | `config_producto/*.json` | Definición de esquemas | Constructor | A | 8,000 | Generación de estructuras JSON base. |
| F1 | `rejection_logger.py` | Escritura de módulo | Constructor | A | 12,000 | Lógica de hilos y CSV. |
| F1 | `pre_deployment_checklist.py` | Corrección Bug Anexo B | Constructor | A | 25,000 | Requiere contexto de 22 tests. |
| F1 | `baseline_comparison.py` | Corrección Bug Anexo C | Constructor | A | 10,000 | Lógica direction-aware. |
| F2 | `aduana_archivero.py` | Externalización Lista Roja | Constructor | B (Alterno) | 15,000 | Refactorización segura. |
| F2 | `dut_wrapper.py` | Lógica de inyección | Constructor | A | 20,000 | Subprocess y manejo de entornos. |
| F3 | `test_regresion.py` (T01-T04) | Generación de Smoke Tests | Constructor | A | 30,000 | Análisis de dependencias críticas. |
| F4 | `test_regresion.py` (T05-T22) | Generación Unit/Int/Scenario | Constructor | A | 150,000 | Alto volumen de código de pruebas. |
| F4 | Revisión de Arquitectura | Auditoría de integración | Red Team | D (Adversario) | 40,000 | Validación cruzada de módulos. |
| **TOTAL FASE A** | | | | | **325,000 tokens** | **0.325% de la bolsa de 100M.** |

### Tabla 4.1.2: Distribución por Proveedor (Fase A)

| Proveedor | Modelo | Tokens Consumidos | % del Presupuesto Total Fase A | Tipo de Cuota |
| :--- | :--- | :--- | :--- | :--- |
| Proveedor A | Principal | 270,000 | 83.0% | Bolsa 100M |
| Proveedor B | Alterno | 15,000 | 4.6% | Bolsa 100M |
| Proveedor D | Adversario | 40,000 | 12.3% | Cuota Diaria Media |
| Proveedor C | Económico | 0 | 0.0% | Apagado en Fase A |

## 4.2 Fase B: Operación Continua en Producción (Presupuesto por Expediente)

Una vez la planta opera, el costo se mide por ciclo completo (S1→S6) sobre un DUT.

### Tabla 4.2.1: Costo por Estado del FSM (Por Expediente Experimental)

| Estado | Rol Activo | Proveedor | Input Context (Tokens) | Output Generado (Tokens) | Total por Ciclo | Notas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1: PLAN | Archivero | N/A (Python) | 0 | 0 | 0 | Determinista |
| S2: RESEARCH | Explorador | C (Económico) | 3,000 (Constitución resumida + Indice) | 500 (JSON Hipótesis) | 3,500 | Cuota renovable. No gasta bolsa 100M. |
| S3: DESIGN (Code) | Constructor | A o B | 8,000 (Pre-registro + Diff previo) | 4,000 (Código Python) | 12,000 | Restringido por Anti-Burocracia. |
| S3: DESIGN (Audit) | Red Team | D (Adversario) | 10,000 (Código + Pre-registro) | 1,000 (JSON Veredicto) | 11,000 | Cuota diaria. |
| S4: INTEGRATE | Oráculo | N/A (Python) | 0 | 0 | 0 | Determinista |
| S5: AMEND | Constructor | A o B | 12,000 (Error Oráculo + Código) | 3,000 (Parche) | 15,000 | Máximo 2 veces = 30,000. |
| S6: CERRADO | Archivero | N/A (Python) | 0 | 0 | 0 | Determinista |
| **TOTAL CICLO** | | | | | **~41,500 tokens** | **Sin contar reintentos S5** |

### Tabla 4.2.2: Desglose por Línea de Investigación

| Línea | Descripción | Costo Promedio por Expediente | Proveedor Principal |
| :--- | :--- | :--- | :--- |
| KA (Conocimiento) | Investigación teórica pura | 3,500 tokens | C (Económico) |
| TI (Herramienta) | Mejora de módulos de planta | 25,000 tokens | A (Principal) |
| H (Hipótesis DUT) | Modificación de estrategia DUT | 41,500 tokens | A + D |

### 4.2.3 Compuertas de Corte Temprano (Andon de Tokens)

Para proteger la bolsa de 100M tokens, `planta_core/token_accounting.py` implementa cortes deterministas:

| Trigger (Disparador) | Condición Matemática | Acción Automática | Ahorro Estimado |
| :--- | :--- | :--- | :--- |
| Andon de Burocracia | `(Tokens Output Textual) / (Tokens Output Código) > 0.5` | Abortar S3, revertir a S2 | ~5,000 tokens/ciclo |
| Andon de Repetición | `Similitud(hipótesis_actual, historial) > 0.85` | Bloquear S2, no invocar LLM | ~3,500 tokens/ciclo |
| Andon de Agotamiento | `Monitor §B.15 indica meseta por 5 iteraciones` | Pausar invocación de Proveedor A/B | Evita gasto infinito en Gen muerta |
| Andon de Fallo Crítico | `Oráculo reporta T01 o T02 fallando 3 veces seguidas` | Detener línea. No enviar a S5 (Amend) | ~30,000 tokens/ciclo |

## 4.3 Proyección de Rendimiento por Millón de Tokens (Métrica §B.17)

Basado en los umbrales definidos en §B.17 y los costos calculados arriba:

| Métrica | Fórmula Aplicada | Valor Proyectado (Fase MVP) | Valor Proyectado (Fase Madura) |
| :--- | :--- | :--- | :--- |
| Iteraciones / Mtoken | `1,000,000 / 41,500` | ~24 iteraciones completas | ~50 iteraciones (optimizando prompts) |
| Costo / Hipótesis Válida | `Tokens totales / Hipótesis que pasan Gate S4` | ~200,000 tokens (asumiendo 20% tasa de éxito) | ~80,000 tokens (asumiendo 50% tasa de éxito) |
| ΔMétrica / Mtoken | `(PF_final - PF_inicial) / (Tokens / 1M)` | Depende enteramente del DUT | Depende enteramente del DUT |
| Tasa Rechazos Explicados | `Rechazos CSV / Evaluaciones Totales` | 100% (Forzado por T20/T21) | 100% |

### Tabla 4.3.1: Presupuesto Global Consolidado (100,000,000 Tokens)

| Concepto | Asignación de Tokens | % del Total | Duración Estimada |
| :--- | :--- | :--- | :--- |
| Reserva Fase A (Construcción) | 325,000 | 0.325% | 10 días |
| Reserva MSA y Calibración Oráculo | 100,000 | 0.100% | Mensual |
| Operación Línea H (DUT) - Proveedor A/B | 70,000,000 | 70.000% | ~1,686 ciclos experimentales |
| Operación Línea TI (Herramientas) - Prov A/B | 19,575,000 | 19.575% | ~783 mejoras de planta |
| Buffer de Contingencia (Rollbacks, CAPA) | 10,000,000 | 10.000% | Según incidentes |
| **TOTAL** | **100,000,000** | **100%** | **Ciclo de vida Gen 1** |

*Nota sobre Proveedor C (Explorador) y D (Red Team):* No consumen de la bolsa de 100M. Operan bajo sus propias cuotas renovables diarias/mensuales. Si Proveedor C alcanza límite RPM, el FSM pausa S2 y continúa con S3 usando hipótesis del backlog. Si Proveedor D cae, S3 usa validación AST del Oráculo como fallback degradado (nunca se omite el gate).

---

# ANEXOS TÉCNICOS EJECUTABLES (CORRECCIONES OBLIGATORIAS v2.9)

## Anexo F: Esquema JSON Definitivo para `entorno_ejecucion.json` (Resolución C1, C2, C6, C16)

Este archivo es la única fuente de verdad inyectada al DUT.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "nivel_aislamiento": "SANDBOX",
  "magic_id": 99999999,
  "state_file": "estado_unificado.json",
  "unidades_cuenta": "MXN",
  "restricciones_redondeo": "floor",
  "costos_friccion": {
    "spread_pips": 0.8,
    "comision_por_lote": 0.0,
    "latencia_ms_estimada": 50
  },
  "horarios_operativos_utc": {
    "inicio": "06:00",
    "fin": "20:00"
  },
  "limites_riesgo": {
    "max_risk_per_trade_pct": 1.5,
    "max_open_positions": 3,
    "riesgo_agregado_max_pct": 5.0
  }
}
```

## Anexo G: Procedimiento de Rollback de Versión (§D.2 - Pendiente en v2.8)

[DECISIÓN DE PLANTA] Implementado en `planta_core/fsm_engine.py`.

1.  **Cómo revertir:** El Archivero mantiene un stack de versiones en `logs/version_stack.json`. Al invocar `--rollback`, el Oráculo restaura el hash SHA-256 anterior desde `logs/evidencias/index.json` y sobrescribe el archivo `.py` del DUT.
2.  **Operaciones abiertas:** Si `nivel_aislamiento == "PRODUCCION"`, el rollback exige ejecución previa de `cerrar_posiciones_mercado()` vía `dut_wrapper.py`. En SANDBOX, simplemente se descarta el estado.
3.  **Estado persistente:** Si el schema de `estado_unificado.json` cambió entre versiones, el rollback ejecuta `migrar_estado_vN_a_vNminus1()` definido en el módulo de transición. Si no existe migrador, el estado se resetea y se emite Andon Clase C1.
4.  **Documentación:** Se appende una entrada automática a `BITACORA_KAIZEN.md` con timestamp, versión revertida y motivo.
5.  **Marcado:** La versión fallida se etiqueta como `"DEPRECADA_CAPA_{id}"` en `indice_resultados.json` para que el Explorador no vuelva a proponerla.

---
**FIN DEL DOCUMENTO DE INGENIERÍA TRACK 3 - RONDA 02**
**ESTADO:** Listo para ejecución de Fase F0 por parte del Constructor.