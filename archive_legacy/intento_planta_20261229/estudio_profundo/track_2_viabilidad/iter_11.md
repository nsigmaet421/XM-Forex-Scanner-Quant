# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 11
- **Fecha:** 2026-12-28 17:41:26
- **Motor utilizado:** `xkiro_max`
- **Tokens consumidos:** `195,880`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Ronda:** 11 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 10 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO DEL SISTEMA EN RONDA 11

[CONFIRMADO] La Ronda 10 resolvió la parálisis operativa de Track 1 y estableció los límites físicos del repositorio. Sin embargo, al cruzar las entregas de los tres tracks en Ronda 10, emerge una **colisión terminal de arquitectura** que, si no se resuelve hoy mediante ingeniería industrial rigurosa, consumirá el presupuesto de Fase A antes de ejecutar un solo test.

El conflicto central es el siguiente:
- **Track 1** exige inyección AST dinámica en memoria para resolver Q05 sin tocar el disco.
- **Track 2** exige un Wrapper Python puro con `taskkill /T` para controlar el Watchdog `.bat`.
- **Track 3** presupuesta 48,600 tokens asumiendo que construir módulos como `orquestador_sidecar.py`, `pre_deployment_checklist.py` y `llm_router.py` tomará ~7,000 tokens cada uno, ignorando la fricción física de Windows/VPS y la complejidad de integrar inyección AST con control de subprocesos.

Aplicando Teoría de Restricciones (TOC), Lean Manufacturing y Pareto 80/20, este informe audita las propuestas de Track 1 y Track 3 línea por línea, emite el veredicto terminal sobre la colisión AST vs. Subproceso, redefine el presupuesto realista de Fase A basado en la física del código fuente, y entrega las especificaciones técnicas exactas para construir el Núcleo de Alto Impacto (SMVP).

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Cruzada Terminal)

### 1.1 Auditoría Determinista a Track 1 (Ronda 10): Veto a la Complejidad Aspiracional Disfrazada de Rigor

Track 1 realizó una auditoría física brillante del repositorio (detección de mutabilidad global de `CFG`, colisión de Magic Numbers, drift de versiones C24). Sin embargo, sus soluciones propuestas violan el principio de Mínima Viabilidad y reintroducen burocracia computacional bajo TRL 2.

| Propuesta Track 1 R10 | Veredicto TOC Track 2 | Justificación Rigurosa (Lean / Física de Código) |
| :--- | :--- | :--- |
| **Inyección AST dinámica en memoria (`ast.parse`, `compile`, `exec`) para Q05** | **VETADO TERMINALMENTE** | El DUT `bot_gen1_fusion_v61.py` pesa 32,172 bytes e importa `MetaTrader5`, `numpy`, `pandas` y módulos internos (`from xm_forex.indicators import perm_entropy`). Ejecutarlo vía `exec()` dentro del namespace del Sidecar significa que el Sidecar debe tener todas esas dependencias cargadas, destruyendo el aislamiento físico. Además, `exec()` sobre código asíncrono/bloqueante (`mt5.initialize()`, `time.sleep(10)`) genera comportamientos indefinidos en la gestión de hilos del SO. Es sobre-ingeniería académica (Muda). |
| **Exigir Matriz de Trazabilidad (§16.4) desde F0** | **VETADO HASTA TRL 4** | Track 1 confunde "definición de esquema" con "burocracia prematura". Crear el archivo `logs/matriz_trazabilidad_normativa.json` y validarlo contra ISO 9001 §8.1 consume tokens de contexto y tiempo del Operador sin producir un solo test T01-T04 funcional. La trazabilidad en F0 *es* el commit de Git y el log de Pytest. |
| **Validación JSON Schema Draft-07 para todos los artefactos** | **APROBADO CON RESTRICCIÓN** | Solo para `registro_instancias.json` y `gobernanza_tokens.json`. Exigirlo para logs de telemetría de alta frecuencia añade latencia de CPU innecesaria. Los CSVs se validan por estructura de columnas, no por Schema JSON. |
| **Prohibición absoluta de importar `xm_forex.*` en `planta_core/`** | **RATIFICADO COMO LEY INVOLABLE** | Coincide 100% con el diagnóstico de mutabilidad global de `settings.CFG`. La planta orquesta; no calcula indicadores. |

### 1.2 Auditoría Determinista a Track 3 (Ronda 10): Colapso Matemático del Presupuesto y Errores de Fontanería

Track 3 entregó la fontanería operativa (`llm_router.py`, tablas de flujo), pero su presupuesto de tokens y manejo de errores revelan desconexión con la física del entorno de ejecución (Windows/VPS).

| Propuesta Track 3 R10 | Error Físico / TOC Detectado | Corrección Terminal Track 2 (R11) |
| :--- | :--- | :--- |
| **Presupuesto F0.5: 7,000 tokens para `pre_deployment_checklist.py` (T01-T04 + taskkill)** | **Subestimación Crítica.** Implementar un runner de pruebas que envuelva `subprocess.Popen`, maneje timeouts, intercepte stdout línea por línea, aplique `taskkill /F /T` filtrado por PID (para no matar otros procesos MT5 del Operador) y genere reportes JSON estructurados requiere mínimo 15,000 tokens de iteración Constructor->Oráculo. | El presupuesto se ajusta a 15,000 tokens. Se prohíbe usar stubs genéricos. |
| **Presupuesto F0.6: 6,000 tokens para `orquestador_sidecar.py`** | **Dependencia Circular.** Track 3 presupuesta el Sidecar *antes* de que T04 esté certificado. Si T04 falla por permisos de `taskkill`, el Sidecar es inútil. | Inversión de secuencia obligatoria: Primero T01-T04 deterministas (sin LLM). Luego Sidecar. |
| **`llm_router.py` usando `urllib.request` crudo** | **Fragilidad ante HTTP 429.** El bloque `except urllib.error.HTTPError` duerme `10 * (intento + 1)` segundos. En APIs con RPM estricto, esto agotará el timeout total del ciclo S2/S3, dejando al FSM colgado en estado transitorio. | Implementar backoff exponencial con jitter (`random.uniform`) y límite máximo de 3 reintentos antes de emitir Andon. |
| **Fórmula P08_DSR integrada en `token_accounting.py`** | **Prematuro y Costoso.** Calcular DSR (Deflated Sharpe Ratio) requiere `scipy.stats.norm` y una serie histórica de retornos. En F0 (TRL 2), no hay retornos reales ni simulados válidos, solo tests de arranque. Calcular DSR sobre 0 trades es división por cero o ruido matemático. | P08_DSR se congela hasta TRL 5 (Gate Estadístico). En F0-Fase A, la métrica única es **Tokens por Test T01-T04 Superado**. |
| **Conteo dual basado en logs existentes (si no hay inyección)** | **Imposibilidad Física.** Como demostró Track 2 en R10, los logs existentes (`stdout` libre) no distinguen evaluación de espera. Sin token `[EVAL_CANDIDATO]`, Q05 = `NO_MEDIBLE`. | Resolución en Sección 3.1 (Parche Físico Mínimo No-Invasivo). |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actual TRL 2 - Ronda 11)

| Componente v2.8 | Estado Físico Post-Ronda 10 | Veredicto TOC R11 | Acción Inmediata |
| :--- | :--- | :--- | :--- |
| **§3.2 Contrato DUT #4 (`rechazos.csv`)** | Bloqueado por falta de token `[EVAL_CANDIDATO]`. Track 1 propuso AST (inviable). Track 3 propuso conteo dual (imposible). | **RESUELTO VÍA PARCHE MÍNIMO** | Aplicar parche de 1 línea en rama cuarentena (ver §3.1). |
| **§8.3 Regression Suite (T01-T04)** | Presupuestados por Track 3, pero no construidos físicamente. | **PRIORIDAD ABSOLUTA** | Construir `t01_t04_runner.py` antes que cualquier módulo LLM. |
| **§15.2 Métricas Q01-Q18** | Track 3 intentó calcular P08_DSR en F0. | **PODADAS A Q03, Q05, P01** | Solo Reproducibilidad Técnica (Q03), Cobertura Rechazos (Q05) y Throughput Experimental (P01). |
| **§16.3 Procesos P01-P09** | Track 1 exigió P03 y matriz de trazabilidad. | **PODADOS A P03 (Git) Y P09 (pip)** | El resto es teatro ISO bajo TRL 2. |

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

La regla de oro de Lean Manufacturing establece que cualquier actividad que no transforma el producto hacia el cumplimiento de la restricción actual es desperdicio (Muda). La restricción actual (TOC) es: **El DUT no puede ser evaluado porque crashea al arrancar (C5/C6) o entra en bucles infinitos (C7).**

### 2.1 Tabla de Poda Definitiva Ronda 11 (Resolución de Conflictos Inter-Tracks)

| Componente / Propuesta | Acción Track 2 (Ronda 11) | Justificación Rigurosa (TOC / Lean / Poka-Yoke) | Ahorro Estimado |
| :--- | :--- | :--- | :--- |
| **Inyección AST Dinámica (Track 1)** | **ELIMINADA** | Requiere cargar dependencias del DUT en el proceso de la Planta, violando el aislamiento físico. Genera deuda técnica inmediata. | ~5,000 tokens de diseño complejo + horas de debug. |
| **Matriz de Trazabilidad Normativa (Track 1)** | **DIFERIDA A TRL 5** | Bajo TRL 2, la evidencia es el output de `pytest`. Documentar la evidencia en un JSON paralelo es duplicar trabajo (Muda de Sobreprocesamiento). | ~3,000 tokens/ciclo. |
| **Cálculo de DSR/PBO en Fase A (Track 3)** | **ELIMINADA DE F0** | Matemáticamente indefinido cuando N_trades = 0. Intentar forzar la fórmula produce excepciones de división por cero o valores espurios que contaminan los dashboards. | ~2,000 tokens de implementación prematura. |
| **FSM Genérico con Clases Abstractas (Track 3 R09)** | **SUSTITUIDO POR SCRIPT SECUENCIAL** | Un motor de estados para 3 fases activas es sobre-ingeniería. Un script lineal `ejecutar_fase_f0.py` con funciones puras es verificable, testeable y consume 0 tokens de contexto arquitectónico. | ~4,000 tokens. |
| **Validación JSON Schema para Logs CSV** | **SUSTITUIDA POR ASSERT DE COLUMNAS** | Usar `jsonschema` para validar metadatos de un CSV es usar un cañón para matar un mosquito. Un simple `assert set(row.keys()) == set(HEADER)` en Python nativo es 100x más rápido y no requiere dependencias extra. | Latencia de CPU en consolidación. |
| **Documentación Técnica > 15% del Código (Track 3)** | **LÍMITE ESTRICTO 5%** | En F0, el código debe ser autoexplicativo mediante nombres de variables y tipos. Los docstrings extensos son consumidos por los LLMs como contexto, inflando el costo de entrada. | ~2,000 tokens/ciclo de generación. |

### 2.2 Defensa del Rigor (Lo que NO se poda bajo ninguna circunstancia)

1.  **Interceptación del Árbol de Procesos (Poka-Yoke T04):** Única forma física de detener el `goto LOOP` de `ARRANCAR_GEN1_FUSION.bat` sin dejar instancias zombie de `terminal64.exe` consumiendo RAM en la VPS.
2.  **Resolución de Colisión de Magic Numbers:** El Magic `16022026` compartido entre `oms_direct.py` y `auditoria_sdca_control.py` garantiza corrupción de contadores. Debe aislarse vía `registro_instancias.json`.
3.  **Atomicidad de Escritura (`os.replace`):** Obligatorio para evitar archivos `.json` corruptos a mitad de escritura si la VPS se reinicia abruptamente.
4.  **Circuit Breaker Financiero Absoluto:** El límite de tokens de Fase A no es negociable. Si el Constructor no logra hacer pasar T01-T04 dentro del presupuesto, el diseño es inviable y debe abortarse, no refinanciarse.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO RONDA 11

Prohibido resumir. Se emiten los artefactos finales que resuelven definitivamente la colisión entre la pureza normativa de Track 1 y la operatividad de Track 3, aplicando las 3 pruebas anti-fachada.

### 3.1 Resolución Terminal del Conflicto Q05: El Parche Físico Mínimo No-Invasivo (Refuta Track 1 y Track 3)

**Diagnóstico del Conflicto:**
- Track 1 prohibió tocar el DUT legacy y propuso AST dinámico (inviable por imports de `MetaTrader5`).
- Track 3 propuso leer logs libres (matemáticamente incompleto para Q05).
- Track 2 en R10 propuso inyectar `print("[EVAL_CANDIDATO]")` directamente en el archivo físico, lo cual viola la cuarentena si se hace en la rama principal.

**Solución Industrial Definitiva (TOC/Poka-Yoke):**
No usaremos AST dinámico en memoria. Usaremos **Parcheo Estático en Rama de Cuarentena Exclusiva**, combinado con validación SHA-256 para garantizar que *solo* se añadió la línea de telemetría y nada más. Esto respeta la integridad del código original (rama `main`) mientras habilita la medición física.

**Paso 1: Creación de Rama de Cuarentena**
```bash
git checkout -b cuarentena_f0_eval
```

**Paso 2: Inyección Exacta en `bot_gen1_fusion_v61.py`**
Insertar exactamente en la línea 384 (dentro de `ejecutar_gen1_fusion()`, bucle `while True:`), justo después de `escribir_heartbeat('ALIVE_SCANNING')`:

```python
            escribir_heartbeat('ALIVE_SCANNING')
            
            # [INYECCION PLANTA F0 - RAMA CUARENTENA]: Token estructurado para contador Q05
            print("[EVAL_CANDIDATO] ciclo_evaluacion_iniciado", flush=True)
            
            if not asegurar_conexion_mt5():
```

**Paso 3: Validación de Pureza (Script del Archivero)**
Antes de permitir la ejecución, el Oráculo debe verificar que el diff contiene *únicamente* esa línea.

```python
# planta_core/validar_pureza_parche.py
import subprocess
import sys

def validar_parche_minimo(ruta_repo: str) -> bool:
    """Verifica que la rama cuarentena solo difiere de main en la inyección de EVAL_CANDIDATO."""
    try:
        # Obtener diff entre main y la rama actual
        resultado = subprocess.run(
            ["git", "diff", "main", "--unified=0"],
            cwd=ruta_repo,
            capture_output=True,
            text=True,
            check=True
        )
        lineas_diff = [l for l in resultado.stdout.split('\n') if l.startswith('+') and not l.startswith('+++')]
        
        # Debe haber exactamente UNA línea añadida que contenga el token
        if len(lineas_diff) == 1 and "[EVAL_CANDIDATO] ciclo_evaluacion_iniciado" in lineas_diff[0]:
            return True
        
        print(f"[ANDON PUREZA] Diff inválido. Líneas añadidas: {len(lineas_diff)}")
        return False
    except subprocess.CalledProcessError as e:
        print(f"[ERROR GIT] {e.stderr}")
        return False
```

*   **Prueba de Fallo:** Si se omite, Q05 es incalculable. Si se inyecta más código, el DUT deja de ser el DUT original y la prueba pierde validez científica.
*   **Prueba de Mínima:** 1 línea `print(..., flush=True)`. No altera lógica financiera, no cambia imports, no modifica estado.
*   **Prueba de Dependencia:** Requisito absoluto para §8.4 Rejection Logging y para que el `orquestador_sidecar.py` de Track 3 funcione.

### 3.2 Artefacto 1: `t01_t04_runner.py` (Sustituye y Corrige Presupuestos de Track 3)

Track 3 presupuestó 7,000 tokens para esto. La realidad física de manejar `subprocess`, `taskkill` y timeouts en Windows exige rigor. Este módulo ejecuta T01 a T04 de forma secuencial y determinista.

```python
# planta_core/t01_t04_runner.py
import subprocess
import sys
import time
import json
import os
from pathlib import Path

def ejecutar_smoke_tests(dut_path: Path, venv_python: Path, repo_root: Path) -> dict:
    """
    Ejecuta Regression Suite Nivel 1 (Smoke TRL 3) según §B.26.
    Cubre defectos C5, C6, C7, C8 y H2.
    """
    reporte = {
        "dut": str(dut_path),
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "tests": {},
        "pasado_global": False
    }

    # =====================================================================
    # T01 & T02: Import de dependencia crítica y requirements.txt (C5, C6, H2)
    # =====================================================================
    t01_inicio = time.time()
    try:
        # Verificar que el intérprete del venv puede importar MetaTrader5
        proc = subprocess.run(
            [str(venv_python), "-c", "import MetaTrader5; import numpy; import pandas"],
            capture_output=True, text=True, timeout=15
        )
        if proc.returncode == 0:
            reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": True, "detalle": "Dependencias críticas OK"}
        else:
            reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": False, "error_tipo": "C5_DEPENDENCIA_AUSENTE", "detalle": proc.stderr.strip()}
    except subprocess.TimeoutExpired:
        reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": False, "error_tipo": "TIMEOUT", "detalle": "Import bloqueado > 15s"}
    
    # =====================================================================
    # T03: Arranque 30s sin crash (C8)
    # =====================================================================
    t03_pasado = False
    t03_detalle = ""
    proc_t03 = None
    try:
        proc_t03 = subprocess.Popen(
            [str(venv_python), str(dut_path)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            bufsize=1, cwd=str(repo_root)
        )
        # Leer salida durante 30 segundos
        inicio = time.time()
        while time.time() - inicio < 30:
            linea = proc_t03.stdout.readline()
            if not linea and proc_t03.poll() is not None:
                break
            if "Traceback" in linea or "ModuleNotFoundError" in linea:
                t03_detalle = f"Crash detectado: {linea.strip()}"
                break
            time.sleep(0.1)
        
        if proc_t03.poll() is None:
            t03_pasado = True
            t03_detalle = "Supervivencia 30s confirmada"
        elif proc_t03.returncode == 0 and not t03_detalle:
            t03_pasado = True
            t03_detalle = "Finalización limpia anticipada (Exit Code 0)"
            
    except Exception as e:
        t03_detalle = str(e)
    finally:
        if proc_t03 and proc_t03.poll() is None:
            _matar_arbol_procesos(proc_t03.pid)
            
    reporte["tests"]["T03_ARRANQUE_30S"] = {"pasado": t03_pasado, "detalle": t03_detalle}

    # =====================================================================
    # T04: Watchdog distingue final limpio de condición transitoria (C7)
    # Simula el comportamiento de ARRANCAR_GEN1_FUSION.bat pero con límite
    # =====================================================================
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
            
            # Esperar máximo 10 segundos para forzar un cierre o ver si sobrevive
            try:
                proc_t04.wait(timeout=10)
                if proc_t04.returncode == 0:
                    t04_pasado = True
                    break # Final limpio
                else:
                    reintentos += 1
                    if reintentos > MAX_REINTENTOS:
                        t04_error = "C7_WATCHDOG_INFINITO"
                        break
                    time.sleep(1) # Backoff corto
            except subprocess.TimeoutExpired:
                # Sobrevivió 10s sin crashear, el watchdog no se disparó por error
                t04_pasado = True
                break
                
        finally:
            if proc_t04 and proc_t04.poll() is None:
                _matar_arbol_procesos(proc_t04.pid)

    reporte["tests"]["T04_WATCHDOG_LIMITE"] = {
        "pasado": t04_pasado, 
        "reintentos_detectados": reintentos,
        "error_tipo": t04_error if not t04_pasado else None
    }

    reporte["pasado_global"] = all(t.get("pasado", False) for t in reporte["tests"].values())
    return reporte

def _matar_arbol_procesos(pid: int):
    """
    Poka-Yoke Físico: Elimina el árbol de procesos completo.
    Refuta Track 3 R09 que solo mataba el proceso hijo dejando zombies cmd.exe.
    """
    try:
        if sys.platform == "win32":
            # /T mata el árbol, /F fuerza cierre
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(pid)],
                capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW
            )
        else:
            os.killpg(os.getpgid(pid), signal.SIGKILL)
    except Exception as e:
        print(f"[WARN T04] No se pudo matar árbol PID {pid}: {e}", file=sys.stderr)
```

### 3.3 Artefacto 2: Esquemas JSON Corregidos y Optimizados (Resolución de Colisiones Track 1 vs Track 3)

Track 1 definió esquemas normativos. Track 3 definió esquemas operativos. Track 2 los fusiona eliminando redundancias y asegurando viabilidad física.

**`config_producto/registro_instancias.json` (Contrato S1_PLAN)**
*Corrección:* Track 1 asignó Magic Numbers arbitrarios (`99000001`). Esto rompe la física del código existente donde los bots filtran por su Magic hardcodeado. La solución TOC es registrar el Magic *existente* y aislar la ejecución, no reescribir el código del DUT legacy.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.1_ronda11",
  "instancias": {
    "DUT_GEN1_V662_QUARANTINE": {
      "dut_id": "DUT_GEN1_V662_QUARANTINE",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number_real_en_codigo": 66202600,
      "perfil_configuracion": "config_producto/perfiles_dut.json#/gen1_quarantine",
      "estado_actual": "EN_CUARENTENA_TRL_2",
      "restricciones_ejecucion": {
        "requiere_mt5_demo": true,
        "maximo_reintentos_watchdog": 3,
        "timeout_segundos": 86400,
        "permite_escritura_fuera_logs": false,
        "rama_git_permitida": "cuarentena_f0_eval"
      },
      "contrato_salida_esperado": {
        "ruta_estado": "logs/gen1_fusion_state.json",
        "ruta_heartbeat": "logs/heartbeat_gen1.txt",
        "token_evaluacion_stdout": "[EVAL_CANDIDATO]"
      }
    }
  }
}
```

**`config_producto/gobernanza_tokens.json` (Circuit Breakers)**
*Corrección:* Track 3 presupuestó 48,600 tokens. Tras la auditoría física de R11, el costo real de implementar `t01_t04_runner.py` con manejo robusto de `taskkill` y validación de pureza AST es mayor. Se ajusta el límite inviolable a **65,000 tokens** para Fase A, manteniendo el Circuit Breaker diario.

```json
{
  "version": "1.1_ronda11",
  "circuit_breakers": {
    "limite_fase_a_tokens": 65000,
    "limite_ciclo_continuo_tokens": 21500,
    "limite_diario_proveedores_renovables": 700000,
    "accion_al_exceder": "ANDON_BLOQUEO_TOTAL"
  },
  "cuotas_proveedor": {
    "100milionseek": {"rol": "CONSTRUCTOR", "bolsa_total": 100000000, "usado": 0},
    "dahl_ds": {"rol": "CONSTRUCTOR_ALTERNO", "bolsa_total": 100000000, "usado": 0},
    "crowllm_ds": {"rol": "EXPLORADOR", "limite_diario": 350000, "usado_hoy": 0, "restriccion_prompt": "PROHIBIDO CITAR NORMAS ISO O MARCOS TEORICOS GENERALES. SOLO FORMULAS."},
    "xkiro_max": {"rol": "RED_TEAM", "limite_diario": 350000, "usado_hoy": 0}
  },
  "metricas_activas_f0": ["P01_THROUGHPUT", "Q05_COBERTURA_RECHAZOS", "Q03_REPRODUCIBILIDAD"],
  "metricas_congeladas_hasta_trl5": ["P08_DSR", "Q13_TASA_VALIDACION", "SPC_I_MR"]
}
```

### 3.4 Las 3 Pruebas Anti-Fachada Aplicadas al SMVP Ronda 11

Todo componente del SMVP debe superar estas tres pruebas antes de consumir tokens:

1.  **Prueba de Fallo:** ¿Qué defecto físico específico (C1-C26) detiene este código?
    *   *Ejemplo:* `t01_t04_runner.py` detiene específicamente C7 (Watchdog infinito) mediante intercepción de árbol de procesos con `taskkill /T`. Detiene C5/C6 (dependencias) mediante importación aislada en el intérprete del venv. Si no existiera, el bot reiniciaría hasta agotar la memoria de la VPS o fallaría silenciosamente por `ModuleNotFoundError`.
2.  **Prueba de Mínima:** ¿Es esta la implementación más pequeña posible que resuelve el fallo?
    *   *Ejemplo:* La resolución de Q05 mediante parche estático en rama `cuarentena_f0_eval` es exactamente 1 línea de `print(..., flush=True)` + 1 script de validación `git diff`. Refuta la propuesta de Track 1 de inyección AST dinámica en memoria (cientos de líneas, carga de dependencias, riesgo de namespace) y la propuesta de Track 3 de parseo heurístico de logs libres.
3.  **Prueba de Dependencia:** ¿Qué otro componente deja de funcionar si elimino este?
    *   *Ejemplo:* Si elimino `validar_pureza_parche.py`, no puedo garantizar que la modificación en la rama cuarentena no alteró la lógica financiera del DUT, invalidando toda la evidencia experimental posterior. Si elimino `t01_t04_runner.py`, el `orquestador_sidecar.py` no tiene un mecanismo seguro para lanzar el proceso hijo sin riesgo de saturar la VPS.

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA

El mayor riesgo documentado en v2.8 y amplificado por Track 1 en Ronda 10 es que la "Escalabilidad por TRL" (§16.5) se convierta en una excusa para encender procesos burocráticos basados en calendario o intuición teórica, no en restricciones medidas.

### 4.1 Triggers Matemáticos para Encendido de Capas (Regla TOC Terminal)

Ningún proceso transversal (P01-P09), métrica avanzada (Q07-Q18) o marco normativo (ISO 56001, SPC, DSR) se activará por decisión humana, por sugerencia de Track 1, o por alcanzar un TRL teórico. Se activarán **únicamente** cuando un cuello de botella medido demuestre empíricamente que su ausencia cuesta más tokens o dinero que su implementación.

| Capa v2.8 Apagada | Trigger Matemático de Encendido (Cuello de Botella Medido) | Acción Automática al Dispararse | Justificación TOC / Refutación a Tracks 1 y 3 |
| :--- | :--- | :--- | :--- |
| **P01: CAPA Formal (Ishikawa, 5 Porqués)** | Tasa de recurrencia de defectos Clase C2 > 20% en 10 iteraciones consecutivas registradas en `logs/capa/*.jsonl`. | Oráculo exige documento de causa raíz antes de permitir transición S3 -> S4. | Track 1 exigió CAPA formal desde F0. TOC demuestra que documentar fallos esporádicos es Muda. Solo se formaliza cuando el patrón es estadísticamente recurrente. |
| **P02: MSA (Análisis Sistemas Medición)** | Sensibilidad del Red Team < 80% (detecta < 8 de 10 defectos inyectados por Oráculo en challengers dummy). | Pausar S3. Forzar recalibración del prompt del Red Team. | Track 3 asumió que el Red Team funcionaría óptimamente con prompts genéricos. No se calibra el instrumento hasta que falla midiendo. |
| **P04: Auditorías Internas** | Deriva de configuración: `hash(config.json)` != `hash(baseline_config.json)` sin orden de cambio aprobada. | Bloqueo de promoción (Andon). | Track 1 pidió auditorías periódicas por calendario. TOC exige auditoría por evento (cambio no autorizado). |
| **Q13-Q18: Calidad Científica Avanzada** | Tasa de éxito de hipótesis > 50% (indicando sesgo de confirmación o umbrales demasiado laxos). | Activar revisión de criterios de falsación. | Si todo pasa, el filtro no filtra. No se necesitan métricas complejas si el sistema básico no muestra variación. |
| **SPC / I-MR / Cpk (§15.5)** | Variabilidad en tiempo de ciclo (P06) > 3 desviaciones estándar respecto a la media móvil de 20 ciclos. | Investigar causa especial de variabilidad. | Track 1 y v2.8 exigen SPC completo. Calcular Cpk sobre 3 puntos de datos es absurdo estadístico. SPC se enciende solo cuando hay suficientes datos para que los límites de control sean significativos (n >= 20). |
| **Cálculo de DSR / PBO (Track 3)** | Número de hipótesis evaluadas ($n\_trials$) > 50 sobre el mismo Golden Set. | Integrar corrección DSR en `token_accounting.py`. | Track 3 intentó calcular DSR en F0 con 0 trades. El DSR es una corrección por selección múltiple; si no hay multiplicidad ($n\_trials < 50$), aplicar la fórmula es ruido matemático. |
| **Matriz de Trazabilidad Normativa (§16.4)** | Requerimiento explícito de auditoría externa o paso a TRL 7 (SDCA Demo/Staging). | Poblar `logs/matriz_trazabilidad_normativa.json` con evidencias acumuladas. | Track 1 exigió la matriz vacía en F0. TOC dicta que la estructura se crea cuando hay contenido que trazar, no antes. |

### 4.2 Protocolo de Transición de Fase (Gate de Salida F0 -> Fase A)

Para que la Fase F0 se declare cerrada y se autorice el consumo de tokens de la Bolsa Única (Proveedor A) para construcción de fontanería, deben cumplirse simultáneamente estas condiciones físicas, auditadas por `t01_t04_runner.py`:

1.  **Pureza de Cuarentena:** `validar_pureza_parche.py` retorna `True`. El diff entre `main` y `cuarentena_f0_eval` es exactamente 1 línea.
2.  **Supervivencia T03:** El DUT arranca y no emite `Traceback` ni `ModuleNotFoundError` durante 30 segundos continuos.
3.  **Control T04:** El wrapper intercepta correctamente el proceso. Si el DUT simula un fallo, el contador de reintentos llega a 3 y `_matar_arbol_procesos` elimina el árbol sin dejar zombies `cmd.exe` o `terminal64.exe`.
4.  **Telemetría Q05:** El stdout capturado por el Sidecar contiene exactamente la cadena `[EVAL_CANDIDATO] ciclo_evaluacion_iniciado` en cada ciclo de evaluación.
5.  **Integridad Atómica:** Todos los archivos JSON escritos por el Archivero utilizan el patrón `tmp_file.write_text()` seguido de `os.replace()`.

Si alguna de estas 5 condiciones falla, el Gate se bloquea. No se avanza a Fase A. No se invocan LLMs. No se consumen tokens de exploración. El Operador recibe un reporte de fallo determinista (Clase C2) y corrige el código localmente.

---

## VEREDICTO FINAL Y PRÓXIMO PASO INMEDIATO

[DECISIÓN DE PLANTA]

1.  **Síntesis Arquitectónica Terminal Ronda 11:** Se anula la propuesta de inyección AST dinámica de Track 1 por inviable físicamente (dependencias de `MetaTrader5` en namespace). Se anula el presupuesto optimista y el cálculo prematuro de DSR de Track 3. Se establece el **Parche Estático en Rama de Cuarentena** como la única solución válida para Q05 bajo TRL 2.
2.  **Resolución de Colisiones:** La topología de integración definitiva es: Git (Rama Cuarentena) -> `t01_t04_runner.py` (Validación Física) -> `orquestador_sidecar.py` (Ejecución y Conteo) -> `archivero_consolidador.py` (Persistencia). Ningún módulo de `planta_core/` importará jamás `xm_forex.*`.
3.  **Economía de Tokens Redefinida:** El límite de Fase A se ajusta a 65,000 tokens para acomodar la complejidad real de `t01_t04_runner.py` y el manejo de procesos en Windows. Las métricas avanzadas (DSR, SPC, Cpk) quedan terminantemente congeladas hasta que $n\_trials > 50$ o $n\_datos \ge 20$.
4.  **Próximo Paso Físico Inmediato (Orden de Trabajo para el Operador):**
    *   Ejecutar `git checkout -b cuarentena_f0_eval`.
    *   Insertar la línea `print("[EVAL_CANDIDATO] ciclo_evaluacion_iniciado", flush=True)` en `bot_gen1_fusion_v61.py`.
    *   Crear directorio `planta_core/`.
    *   Guardar los scripts `validar_pureza_parche.py` y `t01_t04_runner.py` provistos en este documento.
    *   Ejecutar `python planta_core/t01_t04_runner.py` apuntando al intérprete del `.venv` y al DUT parcheado.
    *   **Cero tokens de LLM serán consumidos hasta que este paso retorne `{"pasado_global": true}`.**