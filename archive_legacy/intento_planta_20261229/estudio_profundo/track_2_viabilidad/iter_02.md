# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 02
- **Fecha:** 2026-12-28 16:50:36
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `197,035`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Ronda:** 02 (Cruce, Crítica y Profundización)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 01 (Track 1 y Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## DIAGNÓSTICO PRELIMINAR RONDA 02: EL RIESGO DE PARÁLISIS POR ARQUITECTURA ASPIRACIONAL

La Ronda 01 del Track 2 estableció el Subconjunto Mínimo Viable de Planta (SMVP) y demostró que el 80% de la burocracia de v2.8 es letal en el estado actual (TRL 1-2 con 26 defectos). 

Al auditar las entregas de la Ronda 01 del Track 1 (Auditoría Normativa) y del Track 3 (Ingeniería de Construcción), se detecta un patrón crítico: **ambos tracks proponen arquitecturas masivas (`planta_core/` con 15+ módulos nuevos, matrices MSA, schemas JSON complejos, adaptadores de post-procesamiento) que violan directamente la restricción TOC identificada.** Si intentamos construir la planta perfecta descrita por el Track 1 y orquestada por el Track 3 antes de corregir los 4 defectos bloqueantes del DUT, consumiremos los ~100 millones de tokens del Constructor en infraestructura que no tiene material válido para procesar.

El rigor de ingeniería industrial exige que la infraestructura de calidad (la Planta) se construya *justo a tiempo* (JIT) para resolver cuellos de botella medidos, no *justo por si acaso* (JIC) para cumplir con marcos normativos teóricos. Este informe audita críticamente ambas propuestas, elimina el teatro arquitectónico, define exactamente qué se construye hoy con especificaciones técnicas listas para copiar y pegar, y establece los disparadores matemáticos para encender el resto.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Cruzada Track 1 y Track 3)

Se evalúa componente por componente la viabilidad realista de las propuestas de los otros tracks frente a nuestras capacidades (~100M tokens/motor principal, 1 Operador humano, 26 defectos activos).

### 1.1 Auditoría de Viabilidad sobre Track 1 (Auditoría Normativa e Integración)

| Propuesta Track 1 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa |
| :--- | :--- | :--- |
| **Protocolo ISO 15288 (`DUTInterface`)** | **NO VIABLE HOY (Teatro Arquitectónico)** | Exigir que `bot_gen1_fusion_v61.py` (32KB de código espagueti acoplado a MT5) implemente una clase abstracta `Protocol` requiere refactorizar todo el DUT. Esto viola el principio de Cuarentena. El DUT actual es una caja negra rota; no se le exigen contratos de interfaz de software hasta que pase TRL 3. |
| **Certificado MSA AIAG (`oraculo_certificado.json`)** | **DIFERIR A TRL 4** | Calcular sensibilidad y FPR inyectando 100 casos de prueba cuando el Oráculo aún no existe como runner unificado es desperdicio. La validación del instrumento de medición solo aplica cuando el instrumento está construido. |
| **Patrón Adapter (`dut_wrapper.py` con parser regex de stdout)** | **VIABLE PERO FRÁGIL (Riesgo Alto)** | Parsear `[FUERA_DIAS_PARETO]` desde `stdout` mediante regex para llenar `rechazos.csv` es un parche (Muda de corrección). Es mejor inyectar un decorador o monkey-patch determinista en la función de evaluación del DUT durante el arranque controlado por la planta, o simplemente refactorizar la función de logging interno. |
| **Schema DFSS Pre-registro Tipado** | **VIABLE Y NECESARIO** | Validar la hipótesis contra un JSON Schema antes de gastar tokens en diseño es un Poka-Yoke preventivo excelente. Reduce el costo por hipótesis válida (§B.17). |
| **CAPA Estructurado ISO 9001 §10.2** | **SOBREDISEÑADO PARA TRL 1-2** | Un JSON de 12 campos para documentar por qué falló un import (C5) es burocracia. El CAPA formal se activa únicamente para defectos Clase C0/C1 (integridad/fuga de datos). Para C2-C26, basta un registro de fallo en la Regression Suite. |

### 1.2 Auditoría de Viabilidad sobre Track 3 (Ingeniería y Tokens)

| Propuesta Track 3 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa |
| :--- | :--- | :--- |
| **Crear directorio `planta_core/` con 15+ archivos** | **VIOLACIÓN DE FLUJO CONTINUO (Lean)** | Construir `fsm_engine.py`, `spc_controller.py`, `msa_validator.py` simultáneamente paralizará al Constructor. Según TOC, el cuello de botella es que el DUT no arranca. Solo se debe construir lo que desbloquea el arranque. |
| **`pre_deployment_checklist.py` usando `pytest --timeout=30`** | **ERROR TÉCNICO CRÍTICO** | El pseudocódigo del Track 3 ejecuta `pytest` pasándole como argumento la ruta al código del challenger (`str(ruta_codigo)`). `pytest` no ejecuta scripts arbitrarios así; busca funciones `test_*`. Además, el bug declarado en §B.37 ("captura TimeoutExpired y devuelve True") no se resuelve cambiando a pytest, sino corrigiendo el bloque `except` específico. |
| **`requirements.txt` propuesto** | **INCOMPLETO** | Faltan dependencias críticas usadas en el código fuente: `streamlit` (dashboard.py), `joblib` (ml_filter.py, ml_exit.py), `python-dotenv` (settings.py). Si el Constructor despliega esto, T01 fallará por `ModuleNotFoundError`. |
| **Orquestador FSM completo S1-S6** | **PREMATURO** | Implementar los 6 estados cuando el sistema no puede transitar del estado S0 (apagado) al S1 (arranque limpio) es construir un techo sin cimientos. |
| **Presupuesto de Contexto Máximo 15k tokens** | **TOTALMENTE VIABLE Y URGENTE** | Medida anti-saturación excelente. Debe codificarse como un límite duro en el router de llamadas a LLMs. |

### 1.3 Análisis de Capacidades Reales vs. Plan Maestro v2.8 (Componentes Restantes)

*   **FSM S1-S6 (§7.1):** En la Ronda 02, la viabilidad se restringe exclusivamente a **S1 (Plan) -> S4 (Integrate - Smoke Test)**. Los estados S2 (Research) y S3 (Design) quedan suspendidos hasta que S4 devuelva `Exit Code 0` para el DUT base.
*   **22 Tests T01-T22 (§B.26):** Viabilidad confirmada solo para **T01, T02, T03, T04, T19**. Los tests unitarios (T05-T14) requieren inyección de dependencias que el DUT actual no soporta. Los de integración (T15-T18) requieren la corrección previa de C1 y C2.
*   **18 Métricas Q01-Q18 y 8 Métricas P01-P08 (§15.2):** Viabilidad nula para cálculo estadístico avanzado. Únicamente **Q05 (Cobertura de rechazos)** y **P01 (Throughput experimental = iteraciones/hora)** son calculables y relevantes hoy. El resto genera división por cero o ruido.
*   **8 Estaciones QA/QC (§15.3):** Solo la **Estación 1 (Admisión - validación de schema)** y la **Estación 4 (Ejecución - Oráculo básico)** se encienden. Las demás son Muda de sobre-procesamiento.
*   **9 Procesos P01-P09 (§16.3):** Solo **P03 (Control de Cambios simplificado a Git commit atómico)** y **P09 (Mantenimiento verificado como espacio en disco y ping a MT5)** son viables. P01, P02, P04-P08 se apagan.

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO (Respuesta a Tracks 1 y 3)

Aplicando la Teoría de Restricciones, toda propuesta de los Tracks 1 y 3 que no ataque directamente el Cuello de Botella Absoluto (el DUT no arranca/no registra) se clasifica como "complejidad aspiracional" y se poda o difiere.

### 2.1 Tabla de Poda, Fusión y Corrección de Propuestas Ronda 01

| Componente Propuesto (Track 1 o 3) | Acción Track 2 (Ronda 02) | Justificación Rigurosa (Lean / TOC / Poka-Yoke) | Impacto en Tokens |
| :--- | :--- | :--- | :--- |
| **`planta_core/spc_controller.py`** (Track 3) | **ELIMINAR HASTA TRL 5** | Calcular límites I-MR o EWMA sobre 0 eventos reales produce líneas planas. Es teatro estadístico. El Andon binario (`if events == 0 and time > 5 days: ALARM`) es suficiente y cuesta 0 tokens de contexto. | Ahorra miles de tokens de implementación y mantenimiento. |
| **`planta_core/msa_validator.py`** (Track 3) | **DIFERIR A TRL 4** | No se valida la precisión de un instrumento (MSA) que aún no se ha construido ni calibrado. Primero el Oráculo debe detectar los 26 defectos de forma consistente. | Evita ciclos de CPU y tokens prematuros. |
| **`DUTInterface` Protocol** (Track 1) | **FUSIONAR CON ADAPTER EXTERNO** | Refactorizar el DUT para heredar de una clase abstracta viola la cuarentena. Se reemplaza por un Wrapper de ejecución externo que intercepta inputs/outputs sin tocar el código fuente del DUT. | Protege el presupuesto del Constructor de refactorizaciones masivas. |
| **Parser Regex de `stdout`** (Track 1) | **CORREGIR A INTERCEPTOR DETERMINISTA** | Regex sobre logs de consola es frágil (rompe si cambia un print). Poka-Yoke exige interceptar la llamada a la función de decisión o inyectar un módulo de logging estructurado vía `sys.modules` patching antes del arranque. | Reduce falsos negativos en el Rejection Logger. |
| **Matriz de Trazabilidad Normativa JSON** (Track 1/v2.8) | **ELIMINAR EN FASE ACTUAL** | Generar mapeos de cláusulas ISO para bugs de fontanería es el epítome del "teatro de calidad". La trazabilidad actual es: Defecto (C1) -> Test (T15) -> Fix (Commit). Nada más. | Ahorro masivo de tokens del Archivero y Constructor. |
| **12 Campos CAPA JSON** (Track 1) | **REDUCIR A 4 CAMPOS** | Contención, Causa Raíz, Corrección, Verificación. El resto (alcance, método Ishikawa, responsable) es burocracia corporativa incompatible con 1 Operador + LLMs. | Reduce tamaño de escritura de logs. |
| **Runner `pytest` genérico** (Track 3) | **REEMPLAZAR POR RUNNER CUSTOM AST/SUBPROCESS** | `pytest` no sirve para ejecutar bots de MT5 aislados como pruebas de humo. Se requiere un script Python puro que haga `subprocess.run` con timeout estricto y valide el exit code. | Corrige el bug técnico del Anexo B reportado en v2.8. |
| **`requirements.txt` Track 3** | **EXPANDIR OBLIGATORIAMENTE** | Falta `streamlit`, `joblib`, `python-dotenv`. Sin ellos, T01 falla siempre. | Condición necesaria para viabilidad de T01. |

### 2.2 Lo que NO se toca (Defensa del Rigor de Falsación)

1.  **Separación Planta/Dominio (§2.3):** Respaldamos la cuarentena estricta de `experimento_tiro_unico_500/` dictada por Track 3.
2.  **Validación de Schema Pre-registro:** Adoptamos el schema JSON propuesto por Track 1 como Poka-Yoke de admisión obligatorio.
3.  **Baseline Inmutable y Golden Set:** Mantenemos la prohibición absoluta de recalcular baselines sobre datos corruptos.
4.  **Economía de Tokens:** El límite de 15k tokens de contexto propuesto por Track 3 se eleva a regla inviolable.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — ESPECIFICACIONES TÉCNICAS LISTAS PARA CONSTRUIR

Prohibido resumir. A continuación se entregan los esquemas JSON exactos, tablas de asignación y fragmentos de código determinista que el Constructor (Proveedor A/B) debe implementar inmediatamente, aplicando las 3 pruebas anti-fachada.

### 3.1 Aplicación de las 3 Pruebas Anti-Fachada al Núcleo Ronda 02

Para cada artefacto definido abajo, se justifica su existencia:

1.  **Prueba de Fallo:** ¿Qué defecto exacto (C1-C26) queda sin cobertura si omitimos este componente?
2.  **Prueba de Mínima:** ¿Cuál es la versión más barata en tokens y tiempo que aún provee falsación objetiva?
3.  **Prueba de Dependencia:** ¿Qué otro componente se rompe si este falta?

### 3.2 Artefacto 1: `config_producto/entorno_ejecucion.json` (Resuelve C1, C2, C22, C24)

*   **Prueba de Fallo:** Sin esto, el auditor busca `magic=16022026` y el bot usa `66202600` (C1). El auditor busca `estado_sprint_20x.json` y el bot escribe en `gen1_fusion_state.json` (C2).
*   **Prueba de Mínima:** Un único archivo JSON plano leído por ambos procesos. Cero lógica compleja.
*   **Prueba de Dependencia:** T15 y T16 (Integration) no pueden ejecutarse sin esta fuente única de verdad.

**Esquema JSON Exacto (`planta_core/schemas/schema_entorno_ejecucion.json`):**

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Contrato de Entorno de Ejecución DUT",
  "type": "object",
  "properties": {
    "dut_id": {"type": "string", "description": "Identificador único inmutable de la instancia bajo prueba"},
    "magic_number": {"type": "integer", "description": "Número mágico MT5 exclusivo para este DUT"},
    "state_file_path": {"type": "string", "description": "Ruta absoluta o relativa al archivo de estado JSON"},
    "rejection_log_path": {"type": "string", "default": "logs/rechazos.csv"},
    "heartbeat_path": {"type": "string", "default": "logs/heartbeat_dut.txt"},
    "nivel_aislamiento": {"type": "string", "enum": ["SANDBOX", "STAGING_SDCA", "PRODUCCION"]},
    "version_planta": {"type": "string", "description": "Inyectado por Archivero para resolver C24"}
  },
  "required": ["dut_id", "magic_number", "state_file_path", "nivel_aislamiento"],
  "additionalProperties": false
}
```

**Tabla de Asignación de Responsabilidades:**

| Campo | Lee (Consumidor) | Escribe (Productor) | Regla de Validación (Oráculo) |
| :--- | :--- | :--- | :--- |
| `dut_id` | Auditor, Archivero | Operador / Planta | No nulo, formato string |
| `magic_number` | Bot DUT, Auditor | Operador | Entero positivo, único globalmente |
| `state_file_path` | Bot DUT, Auditor | Planta | Ruta debe existir o ser creable |
| `rejection_log_path` | Bot DUT, Archivero | Planta | Debe terminar en `.csv` |
| `nivel_aislamiento` | FSM Engine, Bot | Operador | Enum estricto |

### 3.3 Artefacto 2: `planta_core/rejection_logger.py` (Resuelve C3, Habilita Q05)

*   **Prueba de Fallo:** Sin esto, el silencio operativo (Cuello nº7) es indiagnosticable (C3).
*   **Prueba de Mínima:** Función pura de Python usando `csv.writer`. Cero dependencias externas. Manejo estricto de denominador cero.
*   **Prueba de Dependencia:** T20 y T21 (Scenario tests) requieren que este módulo exista y funcione.

**Especificación Técnica y Código Determinista (Listo para construir):**

```python
import csv
import os
from datetime import datetime, timezone
from pathlib import Path

# Cabecera estricta según Contrato §8.4
HEADER = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]

def inicializar_rejection_log(ruta_csv: str):
    """Crea el archivo con cabecera si no existe. Poka-Yoke de inicialización."""
    path = Path(ruta_csv)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.stat().st_size == 0:
        with open(path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADER)

def registrar_rechazo(ruta_csv: str, entidad: str, canal: str, codigo_filtro: str, 
                      valor_medido: float, umbral: float, detalle: str) -> bool:
    """
    Registra un rechazo de forma atómica. 
    Retorna True si éxito, False si error de permisos/formato.
    Nunca lanza excepción que detenga el DUT (Fail-safe).
    """
    try:
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
        fila = [ts, str(entidad), str(canal), str(codigo_filtro), 
                float(valor_medido), float(umbral), str(detalle)]
        
        # Escritura append con bloqueo mínimo
        with open(ruta_csv, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(fila)
        return True
    except Exception as e:
        # Log a stderr, nunca interrumpir el flujo principal del DUT
        import sys
        print(f"[PLANTA ERROR] Fallo registrando rechazo: {e}", file=sys.stderr)
        return False

def calcular_q05_cobertura(ruta_csv: str, evaluaciones_totales: int, aceptados: int, errores_procesamiento: int) -> dict:
    """
    Calcula Q05 previniendo división por cero.
    Cobertura = rechazos_con_log / (evaluaciones_totales - aceptados - errores_procesamiento)
    """
    denominador = evaluaciones_totales - aceptados - errores_procesamiento
    
    if denominador <= 0:
        return {"q05_cobertura": None, "estado": "NO_MEDIBLE", "denominador": denominador}
    
    path = Path(ruta_csv)
    if not path.exists():
        return {"q05_cobertura": 0.0, "estado": "FALLIDO", "denominador": denominador}
    
    with open(path, mode="r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None) # Saltar header
        rechazos_con_log = sum(1 for row in reader if len(row) == len(HEADER))
    
    cobertura = rechazos_con_log / denominador
    return {
        "q05_cobertura": round(cobertura, 4),
        "estado": "OK" if cobertura >= 1.0 else "INCOMPLETO",
        "denominador": denominador,
        "numerador": rechazos_con_log
    }
```

### 3.4 Artefacto 3: `planta_core/pre_deployment_checklist.py` Corregido (Resuelve Bugs §B.37, T01-T04)

*   **Prueba de Fallo:** El Anexo B original capturaba `TimeoutExpired` y devolvía `True` (falso positivo crítico). El Track 3 propuso usar `pytest` incorrectamente sobre scripts no-testeables.
*   **Prueba de Mínima:** Script Python nativo usando `subprocess.run` con manejo explícito de excepciones y códigos de retorno.
*   **Prueba de Dependencia:** Sin esto, no hay Gate S4 (Integrate).

**Corrección Técnica Exacta para el Bug del Anexo B (T03):**

El código erróneo conceptual era:
```python
try:
    subprocess.run(["python", "bot.py"], timeout=30)
    return True
except subprocess.TimeoutExpired:
    return True # BUG CRÍTICO: Timeout significa que no terminó limpiamente o colgó
```

**Código Correcto (Implementación Obligatoria):**

```python
import subprocess
import sys
from pathlib import Path

def t03_arranque_30s(ruta_script: Path, interprete_venv: Path) -> dict:
    """
    Smoke Test T03: Arranque 30s sin crash.
    Corrige bug de Anexo B donde TimeoutExpired devolvía True.
    """
    resultado = {
        "test_id": "T03",
        "pasado": False,
        "exit_code": None,
        "error_tipo": None,
        "detalle": ""
    }
    
    try:
        # Usar el intérprete del entorno virtual (Resuelve C6)
        proc = subprocess.run(
            [str(interprete_venv), str(ruta_script), "--dry-run"],
            capture_output=True,
            text=True,
            timeout=30
        )
        resultado["exit_code"] = proc.returncode
        
        if proc.returncode == 0:
            resultado["pasado"] = True
            resultado["detalle"] = "Arranque limpio en < 30s"
        else:
            # C8: Salida código 0 ante condición transitoria de error
            resultado["pasado"] = False
            resultado["detalle"] = f"Crash con código {proc.returncode}. Stderr: {proc.stderr[:200]}"
            
    except subprocess.TimeoutExpired:
        # CORRECCIÓN DEL BUG: Timeout NO es éxito. Indica bucle infinito o hang (C7).
        resultado["pasado"] = False
        resultado["error_tipo"] = "TIMEOUT_EXPIRED"
        resultado["detalle"] = "C7: Watchdog timeout. El proceso no finalizó en 30s."
        
    except FileNotFoundError:
        resultado["pasado"] = False
        resultado["error_tipo"] = "FILE_NOT_FOUND"
        resultado["detalle"] = f"C5/C6: Intérprete o script no encontrado en {ruta_script}"
        
    except Exception as e:
        resultado["pasado"] = False
        resultado["error_tipo"] = "UNKNOWN_EXCEPTION"
        resultado["detalle"] = str(e)
        
    return resultado
```

### 3.5 Artefacto 4: `requirements.txt` Completo y Verificado (Resuelve C5)

*   **Prueba de Fallo:** El archivo actual de 88 bytes omite dependencias críticas, causando `ModuleNotFoundError` inmediato (H2).
*   **Prueba de Mínima:** Listado extraído directamente de los imports del repositorio analizado.

**Contenido Exacto Obligatorio para `requirements.txt`:**

```text
numpy>=1.24.0
pandas>=2.0.0
scipy>=1.11.0
scikit-learn>=1.3.0
MetaTrader5>=5.0.45
streamlit>=1.28.0
yfinance>=0.2.28
python-dotenv>=1.0.0
requests>=2.31.0
joblib>=1.3.0
jsonschema>=4.19.0
pytest>=7.4.0
```
*(Nota: Extraído verificando imports en `hft_stochastic.py`, `dashboard.py`, `settings.py`, `ml_filter.py`, `news_shield.py`, etc.)*

### 3.6 Artefacto 5: `ARRANCAR_GEN1_FUSION.bat` con Límite de Reintentos (Resuelve C7)

*   **Prueba de Fallo:** El bucle `goto LOOP` infinito consume CPU y simula actividad falsa (C7).
*   **Prueba de Mínima:** Añadir contador de 3 reintentos máximos.

**Código Batch Modificado (Reemplazo directo):**

```bat
@echo off
title GEN-1 EVOLUTION v66.2 - SUPERVISOR WATCHDOG (NUBE / VPS)
cd /d "%~dp0"

set MAX_INTENTOS=3
set INTENTOS=0

:LOOP
set /a INTENTOS+=1
if %INTENTOS% gtr %MAX_INTENTOS% (
    echo [%date% %time%] [POKA-YOKE] Limite de %MAX_INTENTOS% reintentos alcanzado. Deteniendo linea.
    goto FIN_ERROR
)

echo [%date% %time%] Iniciando GEN-1 EVOLUTION v66.2... (Intento %INTENTOS%/%MAX_INTENTOS%)
REM FIX C6: Usar entorno virtual explicitamente
call .venv\Scripts\activate.bat
py experimento_tiro_unico_500\bot_gen1_fusion_v61.py

if %errorlevel% equ 0 (
    echo [%date% %time%] Bot finalizado limpiamente.
    goto FIN
)

echo [%date% %time%] [WATCHDOG VPS] Cierre inesperado detectado (codigo %errorlevel%). Reiniciando en 10s...
timeout /t 10 /nobreak >nul
goto LOOP

:FIN_ERROR
echo [%date% %time%] [ANDON] LINEA DETENIDA POR FALLO CRITICO REPETIDO.
pause
exit /b 1

:FIN
pause
exit /b 0
```

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA (Criterios Objetivos y Automáticos)

Rechazamos la construcción paralela de `planta_core/` propuesta por Track 3. La arquitectura se despliega secuencialmente gobernada por **Disparadores Matemáticos Deterministas** medidos por el Oráculo. Prohibido encender capas por calendario o aspiración normativa.

### 4.1 Matriz de Escalabilidad JIT (Just-In-Time) basada en TOC

| Capa / Módulo a Encender | Disparador Matemático Automático (Medido por Oráculo) | Acción de Construcción | Justificación TOC / Lean |
| :--- | :--- | :--- | :--- |
| **Nivel 0: Fontanería** (Requisitos, BAT, Config) | Estado actual del repo (C5, C6, C7 presentes). | Implementar Artefactos 1 a 5 de este informe. | Es el Cuello de Botella Absoluto. Sin esto, throughput = 0. |
| **Nivel 1: Rejection Logger Inyectado** | `requirements.txt` pasa T01 Y `bot.py` arranca sin crash (T03 = True). | Inyectar `rejection_logger.py` en el flujo de decisión del DUT. | Necesario para diagnosticar el Cuello de Botella #7 (Silencio). |
| **Nivel 2: Runner Regression Suite (T01-T04)** | Nivel 1 completado. `n_rechazos_registrados > 0` en primera corrida. | Construir `pre_deployment_checklist.py` unificado. | Permite automatizar la verificación de humo sin intervención humana. |
| **Nivel 3: Adapter / Interceptor de Telemetría** | T01-T04 pasan al 100% durante 5 corridas consecutivas. | Construir wrapper de ejecución que intercepte `stdout` o aplique monkey-patching a funciones de evaluación. | Solo tiene sentido auditar telemetría si el proceso sobrevive al arranque. |
| **Nivel 4: Rol Red Team (LLM Adversario)** | TRL 3 superado (Smoke verde) Y Tasa de fallos por hardcoding detectada por AST > 0. | Invocar Proveedor D exclusivamente sobre el diff del último commit. | Auditar código que no compila o que falla smoke test es desperdicio puro de tokens caros. |
| **Nivel 5: Métricas Q05, P01, P02** | `evaluaciones_totales > 0` Y `eventos_ejecutados > 0` durante 48h continuas. | Archivero calcula ratios y persiste en `logs/productividad.json`. | Denominadores en cero generan métricas degeneradas. Requieren flujo real. |
| **Nivel 6: CAPA Formal Estructurado** | Defecto Clase C0 o C1 detectado en entorno de simulación (ej. fuga de datos confirmada). | Oráculo pausa pipeline y genera ticket de 4 campos. | Reactivo basado en anomalía real, no preventivo documental. |
| **Nivel 7: SPC Básico (I-MR sobre PnL)** | `n_trades >= 30` acumulados en simulación con varianza > 0. | Calcular límites 3-sigma. Alertar si punto fuera de límites. | SPC con n<30 o varianza 0 genera líneas planas inútiles (Muda). |
| **Nivel 8: Arquitectura Completa (`planta_core/` extendido, ISO, MSA)** | Inicio de fase SDCA (4 semanas) en cuenta Demo/Staging (TRL 7 confirmado). | Desplegar templates documentales, matrices de trazabilidad, estudios MSA. | La gobernanza pesada protege valor ya demostrado. Aplicarla a hipótesis rotas es parálisis. |

### 4.2 Circuit Breaker de Burocracia (Anti-Saturación de Tokens)

Para proteger el presupuesto de ~100M tokens por motor principal, se implementa la siguiente regla automática en `token_accounting.py` (propuesto por Track 3, pero reducido a su mínima expresión viable):

**Regla de Ratio de Desperdicio:**
$$R_{burocracia} = \frac{\text{Tokens gastados en documentación, justificaciones normativas y schemas}}{\text{Tokens gastados en código Python, tests y fixes de bugs}}$$

*   Si $R_{burocracia} > 0.3$ en cualquier ciclo S1-S6, el Archivero aborta el ciclo inmediatamente.
*   Emite alerta de **"Deriva Burocrática Detectada"** al Operador.
*   Fuerza al Constructor a cambiar su prompt de salida de modo "Documentación" a modo "Código Puro" en la siguiente iteración.

**Regla de Contexto Máximo:**
El prompt enviado al Constructor y Red Team no debe exceder los **15,000 tokens** de contexto histórico total. Está terminantemente prohibido inyectar el Plano Maestro v2.8 completo (90KB+) en el system prompt. Solo se inyectan las reglas del SMVP activo y el output del Oráculo.

### 4.3 Resolución de Tensión Exploración vs. Consistencia (Respuesta a §16.6)

El Track 1 propone gestionar esta tensión mediante documentos de transición (`transicion_exploracion_validacion.json`). El Track 2 dictamina que esta tensión **no existe hoy** porque estamos en TRL 1-2. 

*   **Zona Exploración (TRL 1-4):** Activa. Tolerancia al fracaso documentada. Control único: Pre-registro tipado (Schema JSON) y AST libre de look-ahead.
*   **Zona Validación/Promoción (TRL 5-9):** Apagada. Cero controles de consistencia pesada hasta que el handoff sea aprobado por el Oráculo tras superar TRL 4. Intentar aplicar controles de TRL 7 a código de TRL 1 es la causa raíz de la parálisis actual.

---

## CONCLUSIÓN Y ORDEN DE EJECUCIÓN OBLIGATORIA RONDA 02

Las propuestas de los Tracks 1 y 3 en la Ronda 01 demuestran competencia técnica, pero caen en la trampa de diseñar la fábrica ideal antes de reparar la máquina que está incendiada. Construir `planta_core/` con 15 módulos, certificados MSA y protocolos ISO 15288 sobre un repositorio donde `requirements.txt` pesa 88 bytes y el watchdog reinicia infinitamente es una violación directa de la Teoría de Restricciones.

Como Ingeniero Principal de Viabilidad, ratifico el dictamen de la Ronda 01 y lo preciso con los artefactos técnicos de esta Ronda 02.

**Orden de ejecución inmediata e ineludible para el Constructor (Proveedor A/B):**

1.  **Copiar y pegar** el contenido del Artefacto 5 (`requirements.txt` expandido) sobrescribiendo el archivo actual de 88 bytes. (Cierra C5, H2).
2.  **Copiar y pegar** el código del Artefacto 6 (`ARRANCAR_GEN1_FUSION.bat` modificado) sobrescribiendo el actual. (Cierra C6, C7).
3.  **Crear** `config_producto/entorno_ejecucion.json` según el esquema del Artefacto 1 y refactorizar `bot_gen1_fusion_v61.py` y `auditoria_sdca_control.py` para que lean `magic_number` y `state_file_path` exclusivamente de este archivo. (Cierra C1, C2, C22).
4.  **Crear** `planta_core/rejection_logger.py` con el código exacto del Artefacto 2. Inyectar la llamada `registrar_rechazo()` en la función `evaluar_celula_dual()` y `evaluar_canales_paralelos()` del DUT. (Cierra C3).
5.  **Crear** `planta_core/pre_deployment_checklist.py` implementando la función `t03_arranque_30s` corregida del Artefacto 4. (Cierra Bug Anexo B).

**Veredicto Final de Viabilidad:** Hasta que estos 5 pasos no devuelvan `Exit Code 0` y el sistema genere su primer log de rechazo válido en `logs/rechazos.csv` con `q05_cobertura = 1.0`, cualquier línea de código dedicada a SPC multivariado, matrices de trazabilidad ISO, dashboards de 26 métricas o protocolos de herencia abstracta será considerada **Muda (Desperdicio)** y bloqueada por el Circuit Breaker de Burocracia.

[FIN DEL INFORME TRACK 2 - RONDA 02]