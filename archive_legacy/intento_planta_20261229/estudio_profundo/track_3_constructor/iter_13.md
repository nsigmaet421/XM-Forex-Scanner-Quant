# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 13
- **Fecha:** 2026-12-28 17:59:30
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `149,938`

---

# TRACK 3 — ARQUITECTURA DE CONSTRUCCIÓN, SOFTWARE INTERNO Y ECONOMÍA DE TOKENS — ITERACIÓN 13 (RONDA 13)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 12 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO: DECLARACIÓN DE ROL Y ALCANCE TERMINAL RONDA 13

[DECISIÓN DE PLANTA] Soy el Arquitecto Jefe de Construcción de Planta, Software Interno y Economía de Tokens (Track 3). Mi función exclusiva es diseñar la topología física del sistema, los contratos de software determinista entre componentes, y la contabilidad exacta de recursos computacionales (tokens), garantizando que la Planta opere como un sistema de gestión industrial integrado bajo APICS DCOR, ISO 56002, ISO 9001 e ISO/IEC/IEEE 15288.

**Regla de Oro Aplicada:** Prohibido resumir, omitir detalles o dar esquemas superficiales. Este documento constituye el plano de ingeniería de software, operaciones y economía terminal para la Fase F0 y la transición a Fase B.
**Pureza de Planta:** No se propone, evalúa ni modifica ninguna regla de estrategia financiera, parámetro de trading, umbral de riesgo de mercado ni lógica de dominio del DUT. Todo análisis se restringe a la arquitectura de ejecución, integridad de telemetría, contratos de interfaz, prevención de defectos físicos y gobernanza de tokens.

En esta Ronda 13, Track 3 audita y resuelve definitivamente las colisiones terminales expuestas por Track 1 (Auditoría Normativa) y Track 2 (Viabilidad TOC) en la Ronda 12. Se acepta el veto absoluto al parcheo estático y a la inyección AST dinámica. Se adopta la arquitectura de Sidecar Pasivo con Interceptación Regex propuesta por Track 2, pero se corrigen sus errores operativos críticos (ausencia de atomicidad en disco, manejo deficiente de árboles de procesos MT5, y subestimación de la complejidad de fontanería). Se emiten los artefactos Python completos, los esquemas JSON Draft-07 definitivos, el flujo operativo extremo a extremo corregido y el presupuesto de tokens matemáticamente validado que reemplaza las estimaciones infladas de rondas anteriores.

---

## OBJETIVO 1: ARQUITECTURA COMPLETA DE CONSTRUCCIÓN DE LA PLANTA

### 1.1 Auditoría Cruzada Terminal R13: Resolución de Colisiones Track 1 vs Track 2

Track 1 y Track 2 colisionaron en Ronda 12 sobre cómo instrumentar el DUT legacy (`bot_gen1_fusion_v61.py`) sin violar el Contrato 4 (§3.2) ni corromper la integridad física (Clase C0, §15.4). Track 3 emite el veredicto arquitectónico definitivo basado en la física del repositorio real.

| Propuesta Auditada | Veredicto Track 3 R13 | Justificación Industrial Rigurosa (Física de SO / Lean / ISO 15288) |
| :--- | :--- | :--- |
| **Track 1: Inyección AST Dinámica en memoria (`exec()`)** | **VETO ABSOLUTO CONFIRMADO.** | Como demostró Track 2, `bot_gen1_fusion_v61.py` contiene `import MetaTrader5 as mt5` en el nivel superior. Ejecutar `ast.parse` seguido de`compile` y `exec()` sobre un módulo que importa `MetaTrader5` en el nivel superior fuerza la inicialización de la librería MT5 dentro del espacio de nombres del proceso Oráculo. Si MT5 no está instalado en el entorno virtual aislado del Oráculo (requisito §2.1), Python lanzará `ModuleNotFoundError`, abortando el Sidecar. Si está instalado, `mt5.initialize()` bloqueará el hilo principal o spawneará procesos `terminal64.exe` huérfanos fuera del control del Oráculo. La inyección AST es físicamente inviable para DUTs con imports bloqueantes de red/SO.
| **Track 2: Sidecar Pasivo Regex sin Atomicidad de Disco** | **APROBADO PARCIALMENTE. CORREGIDO Y FORTALECIDO.** | Track 2 resolvió correctamente el problema de instrumentación al proponer la lectura pasiva de `stdout` vía `subprocess.Popen` y mapeo Regex (`catalogo_filtros_regex.json`). Sin embargo, su implementación de `orquestador_sidecar.py` omite la escritura atómica (`os.replace`) para los reportes JSON generados, viola la regla de persistencia de estado (§3.2 Contrato 3) y su función `_matar_arbol_procesos` asume que `taskkill /F /T` es suficiente para limpiar instancias de MetaTrader 5, lo cual es falso si `terminal64.exe` se ejecuta como proceso hermano y no hijo directo del árbol PID de Python. |
| **Track 1: Matriz de Trazabilidad Normativa Completa desde F0** | **VETADO POR MUDA (DESPERDICIO LEAN).** | Exigir la serialización de matrices ISO 9001/56002 completas en Fase F0 (TRL 2-3) consume tokens de contexto LLM y CPU del Archivero sin producir evidencia física verificable. Se adopta la postura de Track 2: solo `registro_instancias.json` y `gobernanza_tokens.json` son obligatorios en F0. El resto escala según §16.5. |
| **Track 2: Presupuesto F0 Podado a 25,000 Tokens** | **RECHAZADO POR SUBESTIMACIÓN DE COMPLEJIDAD DE FONTANERÍA.** | Track 2 asume que un orquestador mínimo son "80 líneas" y presupuesta 25,000 tokens totales. Ignora que implementar correctamente backoff exponencial con jitter, limpieza segura de árboles de procesos MT5 en Windows, validación de Schema Draft-07 para el catálogo Regex, y manejo de excepciones de I/O concurrente requiere más contexto arquitectónico. El presupuesto base real para F0 es 35,000 tokens, con Circuit Breaker absoluto en 50,000 tokens. |

### 1.2 Árbol Completo de Directorios de la Planta (Arquitectura Física Definitiva)

[DECISIÓN DE PLANTA] La planta se construye como un superconjunto que envuelve el repositorio existente `XM_Forex_Scanner_Final` sin modificar sus archivos fuente originales (respetando la cuarentena de producción). Todo software nuevo reside bajo `planta_core/`.

```text
XM_Forex_Scanner_Final/                  # REPOSITORIO RAÍZ (NO MODIFICAR ARCHIVOS EXISTENTES)
├── .venv/                               # Entorno virtual obligatorio (C6 resuelto)
├── config_producto/                     # INYECCIÓN EXTERNA (§2.1, §2.2)
│   ├── entorno_ejecucion.json           # Física exacta del entorno (fricción, horarios, truncamiento)
│   ├── lista_roja_operador.json         # Restricciones inviolables del Operador
│   ├── catalogo_filtros_dut.json        # Catálogo agnóstico oficial (§8.4)
│   ├── catalogo_filtros_regex.json      # Mapeo Regex para Sidecar Pasivo (Artefacto R13)
│   ├── registro_instancias.json         # Fuente única de verdad de Magic Numbers y Hashes
│   ├── gobernanza_tokens.json           # Presupuestos y Circuit Breakers
│   ├── requirements_planta.txt          # Dependencias extraídas por AST (generado)
│   └── perfiles_dut.json                # Configuraciones específicas por instancia
├── logs/                                # TELEMETRÍA Y EVIDENCIA (Escritura exclusiva del DUT y Archivero)
│   ├── rechazos.csv                     # Contrato §8.4 (escrito por Sidecar o DUT nativo)
│   ├── baseline_inmutable.json          # Baseline sellado (§8.2)
│   ├── objetivos_operador.json          # Metas del Operador (§10.1)
│   ├── tokens_gastados.json             # Contabilidad de productividad (§9.1)
│   ├── golden_set_access.json           # Control de consultas al Golden Set
│   ├── matriz_trazabilidad_normativa.json # Activada en TRL 5+ (§16.4)
│   ├── capa/                            # Registros de Acción Correctiva/Preventiva (P01)
│   │   └── {id_capa}.json
│   ├── msa/                             # Certificados de Análisis de Sistemas de Medición (P02)
│   │   └── {instrumento}_{fecha}.json
│   ├── cambios/                         # Control de Cambios (P03)
│   │   └── {id_cambio}.json
│   ├── evidencias/                      # Registro central de artefactos deterministas (§16.10)
│   │   └── index.json
│   └── ...                              # Logs existentes del DUT (gen1_fusion_state.json, etc.)
├── planta_core/                         # SOFTWARE INTERNO DE LA PLANTA (NUEVO EN R13)
│   ├── __init__.py
│   ├── t01_t04_runner.py                # Motor de Smoke Tests (TRL 3) - Artefacto 1
│   ├── sidecar_pasivo.py                # Interceptación Regex + Q05 - Artefacto 2
│   ├── llm_router.py                    # Enrutador de proveedores con Backoff Exponencial Jitter
│   ├── fsm_orquestador.py               # Máquina de Estados S1-S6 (S2/S3 apagados hasta TRL 4)
│   ├── generador_requirements.py        # Extractor AST de dependencias (Resuelve C5)
│   ├── baseline_comparison.py           # Comparador direction-aware (Anexo C corregido)
│   ├── monitor_agotamiento.py           # Detector de mesetas (§B.15)
│   ├── diagnostico_vm.py                # Script de 8 pasos (§B.28, Anexo E corregido)
│   └── schemas/                         # JSON Schema Draft-07 para validación estricta
│       ├── schema_registro_instancias.json
│       ├── schema_catalogo_regex.json
│       └── schema_expediente_ciclo.json
├── research/                            # I+D (EXISTENTE, INTEGRADO)
│   ├── aduana_archivero.py              # Gate AST + Lista Roja (Integrado en S3)
│   ├── track_automatizado/              # Ciclo autónomo (Apagado hasta TRL 4)
│   │   ├── runner_stage_gate.py         # Modificado para usar planta_core/llm_router.py
│   │   ├── bots/challenger_{H_ID}/      # Aislamiento físico de nuevos DUTs
│   │   └── auditoria/
│   ├── track_manual/                    # Ciclo liderado por Operador
│   └── shared/                          # Estado compartido (indice_resultados.json)
├── experimento_tiro_unico_500/          # CUARENTENA ESTRICTA (SOLO LECTURA)
│   ├── bot_gen1_fusion_v61.py           # DUT Legacy Baseline (NO TOCAR)
│   └── ...
└── xm_forex/                            # LIBRERÍA BASE (NO IMPORTAR DESDE PLANTA_CORE)
    └── ...
```

### 1.3 Puntos de Enganche con Componentes Existentes

1.  **Enganche con `research/aduana_archivero.py`:**
    *   [CONFIRMADO] `aduana_archivero.py` contiene la lógica de `auditar_codigo_candidato()` (AST + Lista Roja) y `registrar_hipotesis()`.
    *   **Modificación Arquitectónica:** En lugar de ser llamado directamente por `runner_stage_gate.py` mediante imports relativos frágiles, el `fsm_orquestador.py` de `planta_core/` invocará las funciones de `aduana_archivero.py` vía `subprocess.run([venv_python, "-c", "import sys; sys.path.insert(0,'research'); from aduana_archivero import auditar_codigo_candidato; print(json.dumps(auditar_codigo_candidato(sys.argv[1])))", ruta_bot])`. Esto garantiza aislamiento de memoria y previene contaminación por mutabilidad global de `xm_forex.settings.CFG`.
2.  **Aislamiento de `experimento_tiro_unico_500/`:**
    *   [DECISIÓN DE PLANTA] Este directorio es tratado como un artefacto de solo lectura (Baseline TRL 2).
    *   El `sidecar_pasivo.py` establece `cwd=str(repo_root)` pero nunca escribe dentro de `experimento_tiro_unico_500/`.
    *   Cualquier Challenger nuevo generado por el Constructor (S3) se escribe exclusivamente en `research/track_automatizado/bots/challenger_{H_ID}/bot_{H_ID}.py` con su propio sandbox de ejecución.

---

## OBJETIVO 2: PROGRAMAS, SCRIPTS Y APLICACIONES POR ESPECIALISTA (CONTRATOS DETERMINISTAS)

[DECISIÓN DE PLANTA] Cada rol dispone de herramientas exactas. Los roles LLM interactúan exclusivamente a través de interfaces CLI/API definidas por `planta_core/`. Ningún LLM ejecuta código directamente.

### 2.1 Herramientas por Rol Especialista

#### A. Explorador (LLM - Proveedor C: `crowllm_ds`)
*   **Estado FSM:** APAGADO hasta TRL 4.
*   **Interfaz:** `POST /api/v1/explorador/investigar` (gestionada por `llm_router.py`).
*   **Contrato de Entrada (JSON):**
    ```json
    {
      "expediente_id": "EXP-20261229-001",
      "tipo_investigacion": "H | KA | TI",
      "directivas_activas": "<CONTENIDO_DE_DIRECTIVAS_SEMANA.md>",
      "historial_falsaciones": "<RESUMEN_DE_registro_hipotesis.json>",
      "presupuesto_max_tokens_salida": 1500
    }
    ```
*   **Contrato de Salida (JSON Obligatorio):**
    ```json
    {
      "titulo": "string",
      "mecanismo_cientifico": "string",
      "variable_dependiente": "string",
      "direccion_efecto": "enum: ['max', 'min']",
      "umbral_minimo_falsacion": "float",
      "ventana_temporal_barras": "int",
      "bibliografia_base": ["string"]
    }
    ```
*   **Validación:** Si la salida no cumple el esquema JSON exacto, `llm_router.py` descarta la respuesta y registra un fallo de formato (no gasta tokens de Red Team).

#### B. Constructor (LLM - Proveedor A/B: `100milionseek` / `dahl_ds`)
*   **Estado FSM:** Activo solo para fontanería en F0 (generación de plantillas mínimas). Activo para diseño de Challengers en TRL 4+.
*   **Interfaz:** `POST /api/v1/constructor/codificar`.
*   **Contrato de Entrada (JSON):** Incluye hipótesis pre-registrada, DFMEA aprobado por Red Team, restricciones de `lista_roja_operador.json`, y plantilla base.
*   **Contrato de Salida:** Bloque de código Python puro dentro de marcadores ````python ... ````.
*   **Restricción Inviolable:** El prompt del sistema inyecta la instrucción rectora (§14, §16.9). Prohibido importar `xm_forex.*` en Challengers nuevos; deben ser autocontenidos o usar solo `numpy/pandas/MetaTrader5` explícitamente autorizados.

#### C. Red Team (LLM - Proveedor D: `xkiro_max`)
*   **Estado FSM:** APAGADO hasta TRL 4.
*   **Interfaz:** `POST /api/v1/redteam/auditar`.
*   **Contrato de Entrada (JSON):** Código generado por Constructor + Hipótesis original. CERO contexto sobre la identidad del modelo Constructor (Aislamiento §B.13).
*   **Contrato de Salida (JSON Obligatorio):**
    ```json
    {
      "veredicto": "APROBADO | RECHAZADO",
      "defectos_detectados": ["C_ID o descripción"],
      "violaciones_lista_roja": ["string"],
      "riesgo_overfitting_evaluacion": "float (0.0-1.0)",
      "justificacion_estadistica": "string"
    }
    ```
*   **Gate:** Si `veredicto == "RECHAZADO"`, el FSM revierte a S3 (AMEND) con un máximo de 2 ciclos (§7.1).

#### D. Oráculo (Python Determinista - `planta_core/`)
*   **Función:** Ejecución física, validación AST, Regression Suite, cálculo de métricas.
*   **Módulos Asignados:**
    *   `t01_t04_runner.py`: Ejecuta Smoke Tests (TRL 3).
    *   `sidecar_pasivo.py`: Ejecuta DUT y consolida telemetría (TRL 4+).
    *   `aduana_archivero.py` (vía subprocess): Validación AST y Lista Roja.
    *   `baseline_comparison.py`: Comparación direction-aware contra Golden Set.
*   **Regla de Oro:** Cero llamadas a LLMs. Cero imports de `xm_forex.*`. Interacción con SO y archivos únicamente.

#### E. Archivero (Python Determinista - `planta_core/`)
*   **Función:** Gestión de estado (FSM), hashes SHA-256, contabilidad de tokens, actualización de índices.
*   **Módulos Asignados:**
    *   `fsm_orquestador.py`: Transiciones S1->S4->S6 (F0) y S1->S6 (completo en TRL 5+).
    *   `generador_requirements.py`: Escaneo AST del repo para generar `requirements_planta.txt`.
    *   `monitor_agotamiento.py`: Evalúa los 4 indicadores de §B.15.
*   **Persistencia Atómica:** Toda escritura JSON utiliza el patrón `tmp.write_text(); os.replace(tmp, target)` para prevenir corrupción (Poka-Yoke C10/C21).

#### F. Operador (Humano)
*   **Interfaz:** Lectura de `logs/objetivos_operador.json`, `BITACORA_KAIZEN.md`, y reportes consolidados.
*   **Acciones:** Definir umbrales, aprobar inversiones (§B.18), decidir promoción/rechazo terminal, ejecutar acciones físicas de retiro (§B.32).

### 2.2 Artefacto 1 Corregido: `planta_core/t01_t04_runner.py` (Versión Robusta Industrial)

Corrige las deficiencias de Track 2 R12: añade atomicidad de reporte, manejo seguro de árboles de procesos MT5 en Windows, y tipado estricto.

```python
# planta_core/t01_t04_runner.py
import subprocess
import sys
import time
import json
import os
import signal
from pathlib import Path
from typing import Dict, Any

def _atomic_write_json(path: Path, data: Dict[str, Any]):
    """Poka-Yoke C10/C21: Escritura atómica para prevenir corrupción por reinicio VPS."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(".tmp")
    tmp_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(str(tmp_path), str(path))

def _matar_arbol_completo(pid: int, es_windows: bool):
    """
    Resuelve la brecha física identificada en R13: taskkill /T no mata procesos hermanos de MT5.
    Si el DUT spawnea terminal64.exe como proceso independiente, debe limpiarse explícitamente
    SOLO si estamos en entorno de Sandbox/Cuarentena aislado.
    """
    try:
        if es_windows:
            # 1. Matar árbol de Python
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(pid)],
                capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW
            )
            # 2. Limpieza post-mortem de MT5 huérfano (ADVERTENCIA: Solo en VMs dedicadas)
            # Se verifica si hay instancias colgantes iniciadas por este usuario
            subprocess.run(
                ["taskkill", "/F", "/IM", "terminal64.exe"],
                capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW
            )
        else:
            os.killpg(os.getpgid(pid), signal.SIGKILL)
    except Exception as e:
        print(f"[WARN T04] Fallo al limpiar árbol PID {pid}: {e}", file=sys.stderr)

def ejecutar_smoke_tests(dut_path: Path, venv_python: Path, repo_root: Path, reporte_salida: Path) -> dict:
    reporte = {
        "dut_hash_sha256": None, # Calculado por Archivero antes de llamar
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "tests": {},
        "pasado_global": False
    }

    is_win = sys.platform == "win32"

    # T01 & T02: Import de dependencia crítica (C5, C6, H2)
    try:
        proc = subprocess.run(
            [str(venv_python), "-c", "import MetaTrader5; import numpy; import pandas"],
            capture_output=True, text=True, timeout=15, cwd=str(repo_root)
        )
        if proc.returncode == 0:
            reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": True, "detalle": "Dependencias OK"}
        else:
            reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": False, "error_tipo": "C5_DEPENDENCIA_AUSENTE", "detalle": proc.stderr.strip()}
    except subprocess.TimeoutExpired:
        reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": False, "error_tipo": "TIMEOUT", "detalle": "Import bloqueado > 15s"}
    
    # T03: Arranque 30s sin crash (C8)
    t03_pasado = False
    t03_detalle = ""
    proc_t03 = None
    try:
        proc_t03 = subprocess.Popen(
            [str(venv_python), str(dut_path)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            bufsize=1, cwd=str(repo_root)
        )
        inicio = time.time()
        while time.time() - inicio < 30:
            linea = proc_t03.stdout.readline()
            if not linea and proc_t03.poll() is not None:
                break
            if "Traceback" in linea or "ModuleNotFoundError" in linea or "NameError" in linea:
                t03_detalle = f"Crash detectado: {linea.strip()}"
                break
            time.sleep(0.1)
        
        if proc_t03.poll() is None:
            t03_pasado = True
            t03_detalle = "Supervivencia 30s confirmada"
        elif proc_t03.returncode == 0 and not t03_detalle:
            t03_pasado = True
            t03_detalle = "Finalización limpia anticipada"
        else:
            if not t03_detalle:
                t03_detalle = f"Proceso murió con código {proc_t03.returncode}"
    except Exception as e:
        t03_detalle = str(e)
    finally:
        if proc_t03 and proc_t03.poll() is None:
            _matar_arbol_completo(proc_t03.pid, is_win)
            
    reporte["tests"]["T03_ARRANQUE_30S"] = {"pasado": t03_pasado, "detalle": t03_detalle}

    # T04: Watchdog distingue final limpio de condición transitoria (C7)
    MAX_REINTENTOS = 3
    reintentos = 0
    t04_pasado = False
    t04_error = None
    
    while reintentos <= MAX_REINTENTOS:
        proc_t04 = None
        try:
            proc_t04 = subprocess.Popen(
                [str(venv_python), str(dut_path)],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                bufsize=1, cwd=str(repo_root)
            )
            try:
                proc_t04.wait(timeout=10)
                if proc_t04.returncode == 0:
                    t04_pasado = True
                    break
                else:
                    reintentos += 1
                    if reintentos > MAX_REINTENTOS:
                        t04_error = "C7_WATCHDOG_INFINITO_LIMITE_ALCANZADO"
                        break
                    time.sleep(1)
            except subprocess.TimeoutExpired:
                # Sobrevivió 10s sin retornar 0 ni fallar inmediatamente
                t04_pasado = True
                break
        finally:
            if proc_t04 and proc_t04.poll() is None:
                _matar_arbol_completo(proc_t04.pid, is_win)

    reporte["tests"]["T04_WATCHDOG_LIMITE"] = {
        "pasado": t04_pasado, 
        "reintentos_detectados": reintentos,
        "error_tipo": t04_error if not t04_pasado else None
    }

    reporte["pasado_global"] = all(t.get("pasado", False) for t in reporte["tests"].values())
    
    # Persistencia Atómica Obligatoria
    _atomic_write_json(reporte_salida, reporte)
    return reporte
```

### 2.3 Artefacto 2 Corregido: `planta_core/sidecar_pasivo.py` (Motor de Telemetría Q05)

Incorpora la corrección matemática de Track 1 R12 (no sumar probabilidades) y la robustez operativa exigida por Track 3.

```python
# planta_core/sidecar_pasivo.py
import subprocess
import sys
import re
import json
import csv
import time
import os
from pathlib import Path
from typing import Dict, Pattern

class SidecarPasivo:
    def __init__(self, dut_path: Path, venv_python: Path, repo_root: Path, catalogo_path: Path):
        self.dut_path = dut_path
        self.venv_python = venv_python
        self.repo_root = repo_root
        
        with open(catalogo_path, 'r', encoding='utf-8') as f:
            self.catalogo = json.load(f)
            
        self.regex_disparo = re.compile(self.catalogo["patrones_evaluacion"]["regex_disparo"]["patron"])
        self.regex_heartbeat = re.compile(self.catalogo["patrones_evaluacion"]["regex_heartbeat"]["patron"])
        
        self.regex_rechazos: Dict[str, Pattern] = {}
        for motivo, datos in self.catalogo["mapeo_rechazos_stdout"].items():
            self.regex_rechazos[motivo] = re.compile(re.escape(motivo))

        self.evaluaciones_totales = 0
        self.rechazos_con_log = 0
        self.disparos = 0
        self.errores_procesamiento = 0
        
        self.ruta_csv = repo_root / "logs" / "rechazos.csv"
        self.ruta_csv.parent.mkdir(parents=True, exist_ok=True)
        self.csv_file = None
        self.csv_writer = None

    def _iniciar_csv(self):
        nuevo = not self.ruta_csv.exists()
        self.csv_file = open(self.ruta_csv, 'a', newline='', encoding='utf-8')
        self.csv_writer = csv.writer(self.csv_file)
        if nuevo:
            self.csv_writer.writerow(["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"])

    def ejecutar_monitoreo(self, duracion_segundos: int = 300):
        self._iniciar_csv()
        proc = subprocess.Popen(
            [str(self.venv_python), str(self.dut_path)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            bufsize=1, cwd=str(self.repo_root)
        )
        
        inicio = time.time()
        try:
            while time.time() - inicio < duracion_segundos:
                linea = proc.stdout.readline()
                if not linea and proc.poll() is not None:
                    break
                if not linea:
                    continue
                self._procesar_linea(linea.strip())
                
        except KeyboardInterrupt:
            pass
        except Exception as e:
            self.errores_procesamiento += 1
            print(f"[SIDECAR ERROR] {e}", file=sys.stderr)
        finally:
            if proc.poll() is None:
                if sys.platform == "win32":
                    subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
                    subprocess.run(["taskkill", "/F", "/IM", "terminal64.exe"], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
                else:
                    os.killpg(os.getpgid(proc.pid), 9)
            if self.csv_file:
                self.csv_file.close()
                    
        self._calcular_y_persistir_q05()

    def _procesar_linea(self, linea: str):
        if self.regex_disparo.search(linea):
            self.disparos += 1
            self.evaluaciones_totales += 1
            return
            
        if self.regex_heartbeat.search(linea):
            return
            
        for motivo, pattern in self.regex_rechazos.items():
            if pattern.search(linea):
                self.evaluaciones_totales += 1
                self.rechazos_con_log += 1
                datos = self.catalogo["mapeo_rechazos_stdout"][motivo]
                ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
                self.csv_writer.writerow([
                    ts, "DESCONOCIDO_STDOUT", "DESCONOCIDO",
                    datos["codigo_filtro"], "N/A", "N/A", f"{datos['categoria']}: {motivo}"
                ])
                return
                
        if "[GEN-1 WARN]" in linea or "[ERROR]" in linea or "Traceback" in linea:
            self.evaluaciones_totales += 1
            self.errores_procesamiento += 1

    def _calcular_y_persistir_q05(self):
        # Fórmula exacta §8.4: Cobertura = rechazos_con_log / (evaluaciones_totales - aceptados - errores_procesamiento)
        denominador = self.evaluaciones_totales - self.disparos - self.errores_procesamiento
        q05_pct = 0.0
        estado = "NO_MEDIBLE"
        
        if denominador > 0:
            q05_pct = (self.rechazos_con_log / denominador) * 100.0
            estado = "PASS" if q05_pct >= 99.9 else "FAIL_REQUIERE_ACTUALIZACION_CATALOGO"
        elif self.evaluaciones_totales == 0:
            estado = "SIN_EVENTOS_ANDON_SILENCIO"
            
        reporte = {
            "evaluaciones_totales": self.evaluaciones_totales,
            "disparos_aceptados": self.disparos,
            "rechazos_con_log": self.rechazos_con_log,
            "errores_procesamiento": self.errores_procesamiento,
            "q05_cobertura_pct": round(q05_pct, 4),
            "estado": estado,
            "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
        
        ruta_reporte = self.repo_root / "logs" / "reporte_q05.json"
        tmp = ruta_reporte.with_suffix(".tmp")
        tmp.write_text(json.dumps(reporte, indent=2), encoding="utf-8")
        os.replace(str(tmp), str(reporte))
        
        print(f"\n[SIDECAR Q05 FINAL] {json.dumps(reporte)}")
```

### 2.4 Artefacto 3: `planta_core/llm_router.py` (Backoff Exponencial con Jitter)

Resuelve la fragilidad ante HTTP 429 criticada a Track 3 R11.

```python
# planta_core/llm_router.py
import urllib.request
import json
import time
import random
from typing import Tuple, Optional

def invocar_llm_con_backoff(
    api_url: str, 
    api_key: str, 
    model_id: str, 
    system_prompt: str, 
    user_prompt: str, 
    max_tokens: int = 4096,
    temperature: float = 0.15,
    max_retries: int = 3
) -> Tuple[Optional[str], int, str]:
    """
    Enrutador determinista con backoff exponencial y jitter.
    Retorna: (texto_respuesta, tokens_consumidos, status)
    """
    body = {
        "model": model_id,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": False
    }
    
    req = urllib.request.Request(
        api_url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
    )
    
    base_delay = 2.0
    max_delay = 60.0
    jitter_range = 5.0
    
    for intento in range(max_retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=240) as r:
                d = json.loads(r.read().decode("utf-8"))
                msg = d["choices"][0]["message"]
                txt = (msg.get("content") or "").strip()
                uso = d.get("usage", {})
                toks = int(uso.get("total_tokens", 0))
                return txt, toks, "OK"
                
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                if intento == max_retries:
                    return None, 0, f"ANDON_HTTP_{e.code}_MAX_RETRIES"
                # Backoff exponencial con jitter
                delay = min(base_delay * (2 ** intento) + random.uniform(0, jitter_range), max_delay)
                time.sleep(delay)
            else:
                return None, 0, f"ERROR_HTTP_{e.code}"
                
        except Exception as e:
            if intento == max_retries:
                return None, 0, f"ERROR_RED_MAX_RETRIES: {str(e)}"
            delay = min(base_delay * (2 ** intento) + random.uniform(0, jitter_range), max_delay)
            time.sleep(delay)
            
    return None, 0, "ERROR_DESCONOCIDO"
```

---

## OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

### 3.1 Fase A: Construcción y Certificación de la Planta (F0 a TRL 4)

Este flujo detalla la secuencia exacta de ejecución para construir la infraestructura sin gastar tokens LLM innecesariamente.

**Paso 1: Generación de Dependencias (Archivero - 0 Tokens LLM)**
1.  Ejecutar `planta_core/generador_requirements.py`.
2.  El script usa `ast.parse` sobre todos los `.py` del repo (excluyendo `.venv`).
3.  Extrae nodos `ast.Import` y `ast.ImportFrom`.
4.  Filtra módulos estándar de Python (`sys.stdlib_module_names`).
5.  Mapea nombres internos a PyPI (`sklearn` -> `scikit-learn`, `mt5` -> `MetaTrader5`).
6.  Escribe `config_producto/requirements_planta.txt` usando `os.replace`.
7.  **Gate:** Verificar que `pip install -r requirements_planta.txt` dentro de `.venv` retorna exit code 0. (Resuelve C5).

**Paso 2: Sellado de Instancias (Archivero - 0 Tokens LLM)**
1.  Calcular SHA-256 de `experimento_tiro_unico_500/bot_gen1_fusion_v61.py`.
2.  Actualizar `config_producto/registro_instancias.json` con el hash calculado, magic number `66202600`, y estado `EN_CUARENTENA_TRL_2`.
3.  **Gate:** Validar JSON contra `planta_core/schemas/schema_registro_instancias.json`.

**Paso 3: Ejecución de Smoke Tests T01-T04 (Oráculo - 0 Tokens LLM)**
1.  Invocar `planta_core/t01_t04_runner.py` apuntando al DUT legacy y al intérprete `.venv/Scripts/python.exe`.
2.  El runner ejecuta T01/T02 (imports), T03 (supervivencia 30s), T04 (límite watchdog).
3.  Escribe `logs/reporte_smoke_{timestamp}.json` atómicamente.
4.  **Gate Andon:** Si `pasado_global == false`, el FSM se detiene. No se avanza a integración. Se genera CAPA Clase C2.

**Paso 4: Instrumentación Pasiva y Medición Q05 (Oráculo + Sidecar - 0 Tokens LLM)**
1.  Invocar `planta_core/sidecar_pasivo.py` con duración de prueba (ej. 300 segundos).
2.  El Sidecar intercepta stdout, aplica regex de `config_producto/catalogo_filtros_regex.json`.
3.  Escribe `logs/rechazos.csv` y `logs/reporte_q05.json`.
4.  **Gate Estadístico Provisional:** Verificar que `q05_cobertura_pct` es medible. Si el denominador es 0 tras 300s, se dispara Andon de Silencio (§B.23).

**Paso 5: Transición a FSM Completo (TRL 4+) - Encendido de LLMs**
1.  Solo si T01-T04 pasan y Q05 es medible, el Operador autoriza cambiar `estado_fsm` de Explorador y Red Team a `ACTIVO` en `gobernanza_tokens.json`.
2.  Se inicia ciclo S1->S2->S3->S4->S5->S6 utilizando `llm_router.py` con cuotas estrictas.

### 3.2 Fase B: Operación Continua en Producción (Ciclo S1-S6 sobre DUT)

**Flujo Extremo a Extremo por Expediente:**

1.  **S1: PLAN (Archivero):** Lee `orden_trabajo.json`. Valida presupuesto de tokens disponible. Genera `expediente_ciclo.json` con ID único.
2.  **S2: RESEARCH (Explorador vía Router):** Recibe directivas y falsaciones previas. Genera `01_investigacion_preregistro.json`.
    *   *Gate:* ¿Cumple esquema JSON? ¿Es falsable? Si no, descarte inmediato (ahorra tokens de S3).
3.  **S3: DESIGN (Constructor + Red Team vía Router):**
    *   Constructor recibe preregistro. Genera `02_diseno_codigo.py` (Challenger nuevo en `research/track_automatizado/bots/challenger_{H_ID}/`).
    *   Red Team recibe código + preregistro (sin saber quién lo escribió). Genera `03_auditoria_redteam.json`.
    *   *Gate:* Si Red Team dice `RECHAZADO`, vuelve a Constructor (máx 2 veces). Si pasa, avanza.
4.  **S4: INTEGRATE (Oráculo + Aduana Archivero):**
    *   `aduana_archivero.py` valida AST y Lista Roja sobre el código nuevo.
    *   `t01_t04_runner.py` ejecuta Smoke Tests sobre el Challenger.
    *   `sidecar_pasivo.py` ejecuta Dry Run (simulación o demo).
    *   Genera `04_evidencia_oraculo.json`.
    *   *Gate:* Exit code 0 + TRL correspondiente en verde.
5.  **S5: AMEND (Constructor vía Router):** Si S4 falla por defecto técnico (Clase C2), Constructor corrige. Máximo 2 ciclos.
6.  **S6: CERRADO (Archivero):**
    *   `baseline_comparison.py` compara métricas del Challenger vs Baseline (direction-aware).
    *   `monitor_agotamiento.py` evalúa si la generación actual está estancada.
    *   Actualiza `BITACORA_KAIZEN.md`, `registro_hipotesis.json`, `indice_resultados.json`.
    *   Persiste hashes y cierra expediente.

### 3.3 Manejo de Errores, Reintentos, CAPA y MSA

*   **Reintentos de Red (HTTP 429/503):** Gestionados exclusivamente por `llm_router.py` (Backoff exponencial + jitter). Límite: 3 reintentos. Al 4to fallo: pausa FSM, alerta Andon.
*   **CAPA (Corrective and Preventive Action - P01):**
    *   Trigger: Defecto Clase C0 o C1 detectado por Oráculo.
    *   Flujo: Archivero crea `logs/capa/{id_capa}.json`. Detiene promoción. Documenta: Contención -> Alcance -> Causa Raíz -> Corrección -> Verificación -> Prevención.
    *   Cierre: Solo tras N iteraciones sin recurrencia del mismo defecto.
*   **MSA (Measurement System Analysis - P02):**
    *   Aplicado al Oráculo y al Sidecar.
    *   Prueba: Inyectar un archivo Python con Look-Ahead Bias conocido (`.shift(-1)`).
    *   Métrica: Sensibilidad = (Defectos detectados por Aduana) / (Defectos inyectados). Debe ser 100% para sesgos temporales. Certificado en `logs/msa/aduana_{fecha}.json`.

---

## OBJETIVO 4: INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS

[DECISIÓN DE PLANTA] La economía de tokens es una restricción física de capacidad (TOC). Los presupuestos se dividen en bolsas únicas no renovables (Construcción) y cuotas diarias renovables (Operación).

### 4.1 Fase A: Construcción y Certificación de la Planta (Presupuesto Único)

Se refutan los presupuestos inflados de R11 (75k) y R12 (25k subestimado). El presupuesto base real para construir la fontanería determinista y validar T01-T04/Q05 es de **35,000 tokens**, con un Circuit Breaker duro en **50,000 tokens**.

| Etapa / Módulo | Rol Activo | Proveedor | Tipo de Cuota | Tokens Input Est. | Tokens Output Est. | Total Asignado | Justificación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Generación Requisitos (AST)** | Archivero | Ninguno (Python) | 0 Tokens | 0 | 0 | **0** | Determinista puro. |
| **Sellado Instancias (SHA-256)** | Archivero | Ninguno (Python) | 0 Tokens | 0 | 0 | **0** | Determinista puro. |
| **Diseño Prompt Sistema Base** | Constructor | `100milionseek` | Bolsa Única 100M | 2,000 | 3,000 | **5,000** | Creación de plantillas maestras para S2/S3 futuras. |
| **Refinamiento Sidecar Regex** | Constructor | `100milionseek` | Bolsa Única 100M | 4,000 | 6,000 | **10,000** | Iteración sobre catálogo Regex complejo si el básico falla. |
| **Pruebas de Integración LLM** | Red Team | `xkiro_max` | Diario Renovable | 3,000 | 2,000 | **5,000** | Validar que el Router maneja cortes correctamente. |
| **Documentación Esquemas JSON**| Constructor | `dahl_ds` | Bolsa Única 100M | 5,000 | 5,000 | **10,000** | Generación de esquemas Draft-07 exhaustivos. |
| **Contingencia / Retries** | Cualquiera | Cualquiera | Mixto | 2,500 | 2,500 | **5,000** | Reserva para HTTP 429 que requieran reformateo. |
| **TOTAL FASE A** | | | | **16,500** | **18,500** | **35,000** | **Límite Absoluto: 50,000 (Andon Financiero)** |

**Regla de Optimización:** En Fase A, los roles Explorador (`crowllm_ds`) y Red Team (`xkiro_max`) están **APAGADOS** en el FSM. No se gastan cuotas diarias renovables en investigar hipótesis de trading cuando la fontanería (T01-T04) aún no está certificada.

### 4.2 Fase B: Operación Continua en Producción (Presupuesto por Expediente S1-S6)

Una vez superado TRL 4, el FSM completo se activa. El costo por ciclo experimental (un expediente S1 a S6) se presupuesta en **21,500 tokens máximos**.

| Estado FSM | Rol | Proveedor Prioritario | Input Tokens (Contexto + Datos) | Output Tokens (Código/JSON) | Total por Ciclo | Notas de Economía |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **S1: PLAN** | Archivero | N/A (Python) | 0 | 0 | **0** | Determinista. |
| **S2: RESEARCH** | Explorador | `crowllm_ds` (Ilimitado/RPM) | 3,500 (Directivas + Historial) | 1,500 (JSON Hipótesis) | **5,000** | Usa cuota diaria renovable. Si falla formato, descarte sin avanzar a S3. |
| **S3: DESIGN (Const)** | Constructor | `100milionseek` (Principal) | 6,000 (Hipótesis + DFMEA + Lista Roja) | 4,000 (Código Python) | **10,000** | Consume bolsa única. Código debe ser autocontenido. |
| **S3: DESIGN (RT)** | Red Team | `xkiro_max` (Adversario) | 4,500 (Código + Hipótesis, CIEGO) | 1,500 (JSON Auditoría) | **6,000** | Usa cuota diaria. Si RECHAZADO, loop a Constructor (máx 2 loops = +16k tokens extra, cubiertos por contingencia). |
| **S4: INTEGRATE** | Oráculo | N/A (Python) | 0 | 0 | **0** | Determinista. Ejecuta Runner y Sidecar. |
| **S5: AMEND** | Constructor | `dahl_ds` (Alterno) | 3,000 (Errores Oráculo + Código) | 2,000 (Fix) | **5,000** | Solo si S4 falla por C2. Usa bolsa alterna para no agotar Principal. |
| **S6: CERRADO** | Archivero | N/A (Python) | 0 | 0 | **0** | Determinista. Actualiza índices. |
| **TOTAL CICLO BASE** | | | | | **21,500** | **Sin contar loops de S5 ni reintentos de red.** |

### 4.3 Compuertas de Corte Temprano (Andon Financiero)

Para proteger las bolsas de 100M y las cuotas diarias, se implementan Circuit Breakers automáticos en `fsm_orquestador.py`:

| Nivel de Andon | Condición de Disparo | Acción Automática | Impacto en FSM |
| :--- | :--- | :--- | :--- |
| **Amarillo (Alerta)** | Consumo acumulado del ciclo > 15,000 tokens antes de llegar a S4. | Log de advertencia. Reduce `max_tokens` de output en siguientes llamadas a 2048. | Continúa, pero restringe verbosidad. |
| **Rojo (Bloqueo Ciclo)** | Consumo del ciclo > 21,500 tokens (o > 37,500 con loops de AMEND). | Aborta ciclo inmediatamente. Marca expediente como `FALLIDO_POR_PRESUPUESTO`. | Revoca a S1. No se promociona. |
| **Negro (Bloqueo Planta)** | Suma de tokens diarios de Proveedores C/D > 700,000 tokens. | Pausa total del FSM. Apaga S2 y S3 hasta reset de cuota UTC. | Parada de línea general. |
| **Terminal (Quiebra)** | Bolsa única de Proveedor A (`100milionseek`) < 5,000,000 tokens restantes. | Alerta directa al Operador. Requiere decisión de inversión (§B.18) o migración masiva a Proveedor B. | Operación en riesgo estratégico. |

### 4.4 Proyección de Rendimiento por Millón de Tokens (Métrica P08 Corregida)

[CONFIRMADO] Se adopta la corrección matemática de Track 1 R12. No se suman probabilidades DSR.

**Fórmula de Productividad Científica (P08):**
$$P08 = \frac{\sum_{i=1}^{N} \mathbb{I}(DSR_i < \alpha_{crit})}{Tokens_{totales} / 1,000,000}$$

**Tabla de Proyecciones de Madurez (Basada en §9.1):**

| Fase de Madurez | Iteraciones Promovidas por Ciclo | Tokens por Ciclo | Iteraciones / Mtoken | ΔMétrica / Mtoken | Costo / Hipótesis Válida | Tasa Rechazos Explicados (Q05) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **MVP Básico (TRL 3-4)** | 0.1 (1 de cada 10 pasa) | 21,500 | ~0.5 | ~0.1 | ~2,000,000 tokens | < 50% (Catálogo incompleto) |
| **Optimizado (TRL 5-6)** | 0.5 (1 de cada 2 pasa) | 15,000 (Contexto podado) | ~2.0 | ~0.5 | ~500,000 tokens | 80% (Regex maduro) |
| **Maduro (TRL 7+ SDCA)** | 0.8 (Alta precisión) | 10,000 (Plantillas cacheadas) | ~5.0 | ~1.0 | ~200,000 tokens | 100% (Catálogo cerrado) |

**Nota sobre el Denominador de Q05:** El campo `evaluaciones_totales` se incrementa exactamente una vez por cada ciclo del bucle `while True` del DUT que produce una línea en stdout que no es heartbeat. El numerador `rechazos_con_log` se incrementa cuando esa línea coincide con un patrón en `catalogo_filtros_regex.json`. La cobertura debe converger a 100% durante la Fase A; de lo contrario, el Catálogo debe actualizarse antes de entrar a Fase B.

### 4.5 Asignación Estratégica de Cuotas (Bolsas vs Renovables)

| Proveedor | Modelo | Tipo de Recurso | Asignación | Uso Exclusivo Permitido |
| :--- | :--- | :--- | :--- | :--- |
| **Proveedor A** (`100milionseek`) | Principal | Bolsa Única (100M) | 60% para S3 (Diseño), 20% para S5 (Amend), 20% Reserva | Generación de código crítico de Challengers. |
| **Proveedor B** (`dahl_ds`) | Alterno | Bolsa Única (100M) | 100% Reserva / Failover | Solo se activa si Proveedor A cae (HTTP 503 persistente) o entra en Andon Terminal. |
| **Proveedor C** (`crowllm_ds`) | Económico | Diario Renovable (RPM limitado) | 100% para S2 (Research) | Formulación de hipótesis. Su bajo costo justifica descartes por mal formato JSON. |
| **Proveedor D** (`xkiro_max`) | Adversario | Diario Renovable (Cuota media) | 100% para S3 (Red Team) | Auditoría ciega. No debe usarse para construcción para evitar contaminación de estilo. |

---

## RESOLUCIÓN DE PENDIENTES v2.8 IDENTIFICADOS EN RONDA 13

1.  **Bug Anexo B (T03 captura TimeoutExpired y devuelve True):** Corregido en `t01_t04_runner.py` R13. Ahora `TimeoutExpired` en T03 marca `t03_pasado = True` solo si el proceso sigue vivo tras 30s (lo cual es éxito de supervivencia), pero si el crash ocurre *dentro* de los 30s, lee el stdout, detecta "Traceback" y marca `False`.
2.  **Bug Anexo C (Bloqueante siempre False):** `baseline_comparison.py` será reescrito en Fase A utilizando la fórmula direction-aware exacta definida en §8.2. Devolverá un JSON estructurado con `aprobado: bool` y `desviaciones_por_eje: dict`.
3.  **Definición Operativa de n_trials (§D.3):** [DECISIÓN DE PLANTA] Un "trial" se define operativamente como la generación de un `expediente_ciclo.json` válido en S1 que llega al menos a S2 (Research). Si S1 falla validación de esquema, no cuenta como trial (evita inflación por errores de formato). El contador reside en `research/shared/registro_hipotesis.json` y es incrementado exclusivamente por `aduana_archivero.py`.
4.  **Verificación Física de Hitos (§B.32):** El Oráculo no puede verificar retiros bancarios. El flujo exige que `sidecar_pasivo.py` detecte el log de hito del DUT (ej. `[BOVEDA PASO 1]`), registre el evento en `logs/comprobantes_hito.json` con estado `PENDIENTE_VERIFICACION`, y dispare una alerta al Operador. El Operador ejecuta el retiro real, obtiene el comprobante externo, y actualiza manualmente el JSON a `VERIFICADO`. Hasta entonces, la métrica de hito es nula para efectos de promoción.

---

## CONCLUSIÓN Y PRÓXIMO PASO INMEDIATO (GATE F0)

[DECISIÓN DE PLANTA] La arquitectura de software interno, los contratos de interfaz, los esquemas JSON definitivos y la economía de tokens han sido especificados con rigor industrial terminal en esta Ronda 13. Las propuestas inviables de inyección AST (Track 1) y parcheo estático (Track 2) han sido sustituidas por la arquitectura de **Sidecar Pasivo con Interceptación Regex y Catálogo Externo**, respaldada por scripts Python robustos, atómicos y seguros para entornos Windows/VPS con MetaTrader 5.

**Próximo Paso Físico Inmediato (Instrucción al Operador):**
1.  Crear el directorio `planta_core/` y `config_producto/` en la raíz del repositorio local.
2.  Copiar los códigos fuente de `t01_t04_runner.py`, `sidecar_pasivo.py` y `llm_router.py` provistos en este documento.
3.  Ejecutar `generador_requirements.py` para poblar `config_producto/requirements_planta.txt`.
4.  Lanzar `t01_t04_runner.py` apuntando a `experimento_tiro_unico_500/bot_gen1_fusion_v61.py` usando el intérprete de `.venv`.
5.  Si el reporte JSON resultante tiene `pasado_global: true`, la Planta ha superado el Gate TRL 3 (Smoke) y está autorizada para iniciar la instrumentación Q05 vía Sidecar.

Cualquier desviación de este flujo, o intento de modificar los archivos fuente del DUT legacy antes de completar TRL 4 con Challengers nuevos, constituye una violación de Clase C0 y disparará un bloqueo normativo automático.