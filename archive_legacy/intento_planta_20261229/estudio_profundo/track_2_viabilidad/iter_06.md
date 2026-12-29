# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 06
- **Fecha:** 2026-12-28 17:16:29
- **Motor utilizado:** `xkiro_max`
- **Tokens consumidos:** `195,665`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Ronda:** 06 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3.8
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 05 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO DEL SISTEMA EN RONDA 06

[CONFIRMADO] La lectura cruzada de las entregas de la Ronda 05 revela que los Tracks 1 y 3 han convergido arquitectónicamente hacia el Patrón Sidecar (`subprocess.Popen`), lo cual es un avance físico real respecto a las ilusiones de `importlib` o `bootstrap_injector.py` de rondas anteriores. Sin embargo, esta convergencia ha introducido nuevos vectores de **Teatro de Calidad** y **Complejidad Aspiracional** que amenazan con consumir el presupuesto de ~100M de tokens en burocracia de Fase A antes de corregir un solo defecto del DUT.

**La restricción principal (Cuello de Botella) hoy no es arquitectónica; es física y financiera:**
1. El DUT actual (`bot_gen1_fusion_v61.py`) tiene parámetros hardcodeados y viola el Contrato §3.2.
2. Track 3 propone gastar 325,000 tokens en "Fase A" para construir una infraestructura (Sidecar, FSM completo, Schemas) que auditará un DUT que aún no pasa T01. Esto viola Pareto 80/20.
3. Track 1 propone exigir verificación de Heartbeat en T03 asumiendo latencias de VPS frías, lo cual generará falsos negativos y paralizará al Operador único.

Este informe aplica Lean Manufacturing y Teoría de Restricciones (TOC) para podar definitivamente el desperdicio (Muda) de las propuestas de Tracks 1 y 3, emitir los esquemas JSON terminales, resolver la contradicción física de T03 mediante Poka-Yoke de Sistema Operativo, y definir el Subconjunto Mínimo Viable de Planta (SMVP) que produce Throughput real desde el Día 1.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Cruzada a Tracks 1 y 3 - Ronda 05)

### 1.1 Auditoría Determinista sobre Track 3 (Ronda 05): Veto al Presupuesto Inflado y Contradicciones Físicas

| Propuesta Track 3 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Física) |
| :--- | :--- | :--- |
| **Presupuesto Fase A: 325,000 tokens (80k para Tests T05-T22)** | **VETADO TERMINALMENTE (Muda de Sobre-procesamiento)** | Asignar 80,000 tokens a generar tests unitarios (T05-T22) cuando el DUT tiene defectos Clase C0 (C13) y C1 (desalineación) es construir un sistema de control de calidad para una línea de producción que no tiene materia prima válida. TOC dicta que el esfuerzo debe concentrarse en elevar la restricción. La restricción hoy es T01-T04 y el fix de C13. |
| **`SidecarOrchestrator` importando `rejection_logger` con `threading.Lock`** | **ERROR FÍSICO FATAL (Contradicción Interna)** | Track 3 critica acertadamente a Track 2 por usar `threading.Lock` inter-proceso, pero luego en su propio código (§3.2) importa `registrar_rechazo` de `rejection_logger.py` (que usa `threading.Lock` según su §1.2) dentro del bucle `for linea in proc.stdout:` del Sidecar. Si el Sidecar corre en un proceso y el DUT en otro, el lock del Sidecar solo protege su propia memoria, no coordina con nada. Es teatro de concurrencia. |
| **Fix C13 vía `obtener_position_ticket_desde_deal` con polling `time.sleep(0.1)`** | **APROBADO COMO LÓGICA, RECHAZADO COMO INYECCIÓN** | La lógica de consultar `history_deals_get(deal_ticket, deal_ticket)` y extraer `position_id` es físicamente correcta para MT5. Sin embargo, Track 3 sugiere "inyectarlo vía parche o aplicado en Gen 2". En Fase F0, el Constructor (LLM) debe escribir este bloque como un módulo aislado que el Operador fusiona manualmente en rama de cuarentena. No hay inyección mágica. |
| **Costo por Expediente: 25,000 - 45,000 tokens** | **SOBRE-DIMENSIONADO PARA TRL 2** | Consumir 10,000 tokens de Red Team (S3) para auditar un script que ni siquiera arranca correctamente (T03) es desperdicio puro. Hasta TRL 4, el Red Team se apaga. Solo Oráculo (Python determinista) valida. |

### 1.2 Auditoría Determinista sobre Track 1 (Ronda 05): Veto al Complejismo del Sidecar y Falsos Negativos en T03

| Propuesta Track 1 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Poka-Yoke) |
| :--- | :--- | :--- |
| **T03 exigiendo Heartbeat modificado en 30s estrictos** | **RECHAZADO POR FRAGILIDAD FÍSICA** | Track 1 exige que `ruta_heartbeat.stat().st_mtime > ts_previo` y contenga "ALIVE". En `bot_gen1_fusion_v61.py`, `escribir_heartbeat('ALIVE_SCANNING')` está *dentro* del `while True:`, después de `asegurar_conexion_mt5()`. En una VPS fría, `mt5.initialize()` puede tardar 15-40 segundos. Un timeout de 30s matará el proceso antes de que escriba el heartbeat, generando un Falso Negativo sistemático. Lean exige eliminar variabilidad ambiental de los tests de fontanería. |
| **Pre-compilación de substrings en diccionario** | **APROBADO (Adoptado como estándar)** | Usar `self.filtros_compilados = {substring: meta}` es O(1) de acceso y O(N*M) de búsqueda de string, lo cual es óptimo y elimina la sobrecarga de compilar máquinas de estados Regex innecesarias. |
| **Escritura aislada por instancia (`rechazos_{dut_id}.csv`)** | **APROBADO TERMINALMENTE** | Esta es la única solución física real a la concurrencia inter-proceso sin depender de locks de SO complejos. Cada subproceso escribe en su archivo. El Archivero consolida. |
| **Esquema JSON `$schema: draft-07`** | **APROBADO** | Estandariza validación. Debe ser exigido por el Oráculo antes de cualquier ejecución. |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actual TRL 2)

Aplicando la restricción de 1 Operador y ~100M de tokens totales:

*   **FSM S1–S6:** S1 (Archivero lee JSONs estáticos) y S4 (Oráculo ejecuta Smoke Tests vía Sidecar simplificado) son los únicos viables. **S2, S3, S5 están APAGADOS.** No se exploran hipótesis (S2), no se diseña código nuevo (S3), no se enmienda (S5) hasta que el DUT base pase T01-T04.
*   **22 Tests T01–T22:** Solo Nivel 1 (Smoke: T01-T04). T05-T14 requieren fix de C13. T15-T22 requieren eventos reales.
*   **18 Métricas Q01–Q18 y 8 P01–P08:** Únicamente P01 (Throughput de Smoke Tests) y Q05 (Cobertura de rechazos post-Sidecar). El resto devuelven `NO_MEDIBLE`. Instanciarlas en prompts consume contexto inútilmente.
*   **8 Estaciones QA/QC:** Solo Estación 1 (Admisión - Schema JSON) y Estación 4 (Ejecución - Runner T01-T04).
*   **9 Procesos P01–P09:** Solo P03 (Control de cambios vía Git) y P09 (Mantenimiento local). P01 (CAPA) se reduce a un log JSONL manual. P04-P08 están APAGADOS.

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

Aplicando Lean Manufacturing: todo paso que no transforma el producto (el DUT acercándose a TRL 3) es desperdicio (Muda).

### 2.1 Tabla de Poda Definitiva (Respuesta a Complejidad Aspiracional de Tracks 1 y 3)

| Componente / Propuesta | Acción Track 2 (Ronda 06) | Justificación Rigurosa (TOC / Lean) | Impacto en Tokens/Operador |
| :--- | :--- | :--- | :--- |
| **Presupuesto 325k tokens Fase A (Track 3)** | **REDUCIR A 45,000 TOKENS** | 80k tokens para tests T05-T22 es teatro. 30k para documentación es Muda. Solo se financia T01-T04, Fix C13 y Sidecar mínimo. | Ahorra ~280,000 tokens. Protege cuota para TRL 5+. |
| **Red Team (S3) en Fase F0/F1** | **APAGADO HASTA TRL 5** | Auditar código roto con un LLM adversario es quemar tokens (cuota diaria limitada Proveedor D) sin valor. El Oráculo (Python) es suficiente para TRL 2-4. | Ahorra 10,000+ tokens por ciclo. Evita saturar RPM del Proveedor D. |
| **Exigencia de Heartbeat en T03 < 30s (Track 1)** | **SUSTITUIDO POR VERIFICACIÓN DE SOCKET MT5** | Depender de un archivo escrito por el DUT tras un `while True` acopla el test de planta a la latencia del bróker. Se reemplaza por verificación de puerto o tolerancia de 60s sin errores críticos. | Elimina falsos negativos. Ahorra horas de debugging del Operador. |
| **`threading.Lock` en `rejection_logger` (Track 3)** | **ELIMINADO. SUSTITUIDO POR ARCHIVOS AISLADOS** | Lock intra-proceso no protege escritura inter-proceso. Usar `rechazos_{magic}.csv` resuelve la física de concurrencia sin código complejo. | Reduce complejidad ciclomática. Cero riesgo de deadlock. |
| **Validación de Schema DFMEA en Gate S3** | **APAGADA HASTA TRL 5** | No hay diseño nuevo en corrección de fontanería. Exigir DFMEA para arreglar un import roto es teatro ISO. | Evita bloqueo del flujo por documentación decorativa. |
| **Inyección dinámica de Fix C13** | **PROHIBIDO. PARCHE ESTÁTICO EN RAMA** | Inyectar lógica financiera compleja (posición vs orden) en runtime es un vector de fallo catastrófico. | Garantiza integridad financiera (Poka-Yoke). |

### 2.2 Defensa del Rigor (Lo que NO se poda bajo ninguna circunstancia)

1.  **Fix de C13 (Ticket Orden vs Posición):** Clase C0. Bloqueante absoluto. Debe resolverse mediante parche estático en rama de cuarentena antes de cualquier integración.
2.  **Escritura Atómica (`atomic_writer.py`):** Confirmado. La corrupción de estado (C10) destruye la telemetría.
3.  **`registro_instancias.json` con Schema Draft-07:** Fuente única de verdad estática para resolver C1/C2/C16 sin violar cuarentena.
4.  **Circuit Breaker de Tokens (Ratio Doc/Code < 0.5):** Ley inviolable para prevenir el teatro ISO documentado en §16.1.
5.  **Aislamiento de archivos de rechazo por Magic Number:** Única forma física de garantizar concurrencia segura sin IPC complejo.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO RONDA 06

Prohibido resumir. Se emiten los artefactos finales que resuelven las contradicciones físicas detectadas en Tracks 1 y 3. Cada componente pasa las 3 pruebas anti-fachada exigidas por el Plano Maestro.

### 3.1 Resolución del Conflicto T03: Poka-Yoke de Latencia de VPS (Refuta Track 1 y Track 3)

Track 1 exige heartbeat en 30s (falso negativo en VPS fría). Track 3 extiende a 45s y lee `stderr` (frágil porque los bots imprimen warnings en `stdout`). 
**Decisión TOC/Poka-Yoke:** T03 no debe medir si el bot "trabaja útilmente" (eso es T21/T22). T03 mide exclusivamente **Supervivencia sin Crash Catastrófico**. 

*   **Prueba de Fallo:** Si MT5 tarda 40s en conectar, el método de Track 1 mata el proceso y reporta FAIL, paralizando la planta.
*   **Prueba de Mínima:** Lanzar proceso, esperar 60s (margen físico real para VPS frías), verificar que el PID sigue vivo y que `stdout` no contiene secuencias de muerte inmediata (`SyntaxError`, `ModuleNotFoundError`, `Traceback (most recent call last)`).
*   **Prueba de Dependencia:** Habilita T01-T04. Sin esto, el FSM no avanza de S1.

**Código Determinista Final (`planta_core/pre_deployment_checklist.py` - Núcleo T03 Definitivo):**

```python
import subprocess
import sys
import time
from pathlib import Path

def t03_arranque_supervivencia(ruta_dut: Path, interprete_venv: Path, timeout_seg: int = 60) -> dict:
    """
    Smoke Test T03 Definitivo: Supervivencia sin Crash Catastrófico.
    REFUTA Track 1: No exige heartbeat (evita falsos negativos por latencia MT5).
    REFUTA Track 3: No lee stderr exclusivamente (los bots imprimen errores en stdout).
    Utiliza Poka-Yoke de tiempo extendido (60s) para VPS frías.
    """
    resultado = {
        "test_id": "T03",
        "pasado": False,
        "exit_code": None,
        "error_tipo": None,
        "detalle": ""
    }
    
    env_vars = {"PYTHONUNBUFFERED": "1"} # Forzar flush inmediato
    
    try:
        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_dut)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, # Fusionar stderr en stdout para captura unificada
            text=True,
            bufsize=1,
            env=env_vars
        )
        
        inicio = time.time()
        crash_detectado = False
        buffer_salida = []
        
        # Leer líneas mientras el proceso esté vivo y no supere el timeout
        while (time.time() - inicio) < timeout_seg:
            if proc.poll() is not None:
                # El proceso murió antes del timeout
                break
            
            # Lectura no bloqueante simulada mediante timeout corto en readline
            # Nota: readline() bloquea hasta \n. PYTHONUNBUFFERED garantiza que llegue.
            linea = proc.stdout.readline()
            if linea:
                buffer_salida.append(linea.strip())
                # Detección de Patrones de Muerte Inmediata (C5, C6, C8)
                if "Traceback (most recent call last)" in linea or \
                   "ModuleNotFoundError" in linea or \
                   "SyntaxError" in linea or \
                   "[BLOQUEO POKA-YOKE]" in linea: # Captura bloqueos intencionales del DUT
                    crash_detectado = True
                    break
        
        # Evaluación Final
        if crash_detectado:
            resultado["pasado"] = False
            resultado["exit_code"] = proc.returncode
            resultado["error_tipo"] = "C8_CRASH_CATASTROFICO"
            resultado["detalle"] = f"Crash detectado en {time.time()-inicio:.1f}s. Output: {' | '.join(buffer_salida[-3:])}"
            
        elif proc.poll() is None:
            # El proceso sobrevivió los 60 segundos sin crashes
            resultado["pasado"] = True
            resultado["exit_code"] = -1 # Convención: Vivo
            resultado["detalle"] = f"T03 OK: Supervivencia confirmada por {timeout_seg}s sin Tracebacks."
            
        else:
            # Terminó limpiamente antes del timeout (ej. cuenta REAL bloqueada por MODO_PERMITIDO)
            resultado["exit_code"] = proc.returncode
            if proc.returncode == 0:
                resultado["pasado"] = True
                resultado["detalle"] = "Finalización limpia anticipada (Exit Code 0)."
            else:
                # Terminó con error pero sin Traceback explícito (ej. sys.exit(1))
                resultado["pasado"] = False
                resultado["error_tipo"] = "C8_SALIDA_NO_CERO"
                resultado["detalle"] = f"Terminó en {time.time()-inicio:.1f}s con código {proc.returncode}."

    except FileNotFoundError:
        resultado["pasado"] = False
        resultado["error_tipo"] = "C6_INTERPRETE_ERRONEO"
        resultado["detalle"] = f"Intérprete venv no encontrado: {interprete_venv}"
        
    finally:
        # LIMPIEZA OBLIGATORIA (Poka-Yoke contra Zombies MT5)
        if 'proc' in locals() and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                
    return resultado
```

### 3.2 Artefacto 2: Rejection Logger Aislado por Instancia (Resuelve C3 y Objeción Track 1 a Track 3)

Track 3 propuso `threading.Lock` (inválido inter-proceso). Track 1 propuso archivos temporales. La solución Lean definitiva es **Aislamiento por Magic Number**. Cada DUT escribe en su propio CSV. El Archivero los fusiona periódicamente. Cero locks, cero condiciones de carrera.

*   **Prueba de Fallo:** Dos DUTs escribiendo en `rechazos.csv` simultáneamente corrompen las líneas CSV.
*   **Prueba de Mínima:** Un CSV por `magic_number`.
*   **Prueba de Dependencia:** Habilita métrica Q05 (Cobertura de rechazos).

**Código Determinista (`planta_core/rejection_logger.py`):**

```python
import csv
import os
from datetime import datetime, timezone
from pathlib import Path

_HEADER = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]

def obtener_ruta_rechazo(dir_logs: Path, magic_number: int) -> Path:
    """Genera ruta aislada por instancia. Cero locks necesarios."""
    dir_logs.mkdir(parents=True, exist_ok=True)
    return dir_logs / f"rechazos_magic_{magic_number}.csv"

def registrar_rechazo_aislado(ruta_csv: Path, entidad: str, canal: str, codigo_filtro: str, valor_medido: float, umbral: float, detalle: str):
    """
    Escritura append-only en archivo exclusivo de la instancia.
    Físicamente seguro para múltiples procesos del SO.
    """
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    fila = [ts, entidad, canal, codigo_filtro, valor_medido, umbral, detalle[:500]]
    
    nuevo = not ruta_csv.exists()
    try:
        with open(ruta_csv, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if nuevo:
                writer.writerow(_HEADER)
            writer.writerow(fila)
    except Exception as e:
        # Fallback a stderr si el disco falla. Nunca romper el DUT.
        sys.stderr.write(f"[PLANTA_LOGGER_ERROR] Fallo escribiendo rechazo: {e}\n")
```

### 3.3 Artefacto 3: Orquestador Sidecar Definitivo (Síntesis Track 1 + Track 2)

Reemplaza al `SidecarOrchestrator` sobreingenierizado de Track 1 y al inconsistente de Track 3. Usa parseo exacto por substring y delega la escritura al logger aislado.

**Código Determinista (`planta_core/orquestador_sidecar.py`):**

```python
import subprocess
import json
import os
from pathlib import Path
from planta_core.rejection_logger import obtener_ruta_rechazo, registrar_rechazo_aislado

class SidecarOrchestrator:
    def __init__(self, ruta_registro: Path, ruta_catalogo: Path, dir_logs: Path):
        self.registro = json.loads(ruta_registro.read_text(encoding="utf-8"))
        catalogo_data = json.loads(ruta_catalogo.read_text(encoding="utf-8"))
        
        # Pre-compilación de substrings (O(1) acceso, refuta Regex)
        self.mapeo_substring = {}
        for substr, meta in catalogo_data.get("mapeo_substring", {}).items():
            self.mapeo_substring[substr] = meta["codigo"]
            
        self.dir_logs = dir_logs

    def ejecutar_dut_envuelto(self, dut_id: str, interprete_venv: Path) -> dict:
        instancia = self.registro.get("instancias", {}).get(dut_id)
        if not instancia:
            return {"ok": False, "error": f"DUT_ID {dut_id} no encontrado."}

        ruta_script = Path(instancia["archivo_ejecutor_relativo"])
        magic = instancia.get("magic_number", 0)
        
        if not ruta_script.exists():
            return {"ok": False, "error": f"Script {ruta_script} no existe."}

        # Ruta aislada para esta instancia específica
        ruta_csv = obtener_ruta_rechazo(self.dir_logs, magic)

        env_vars = os.environ.copy()
        env_vars["PYTHONUNBUFFERED"] = "1"

        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_script)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            env=env_vars
        )

        evaluaciones_totales = 0
        rechazos_detectados = 0

        try:
            for linea in proc.stdout:
                linea_limpia = linea.strip()
                if not linea_limpia:
                    continue
                
                evaluaciones_totales += 1
                
                # Parseo por Substring Exacto (Lean)
                for substr, codigo in self.mapeo_substring.items():
                    if substr in linea_limpia:
                        registrar_rechazo_aislado(
                            ruta_csv=ruta_csv,
                            entidad=dut_id,
                            canal="STDOUT_SIDECAR",
                            codigo_filtro=codigo,
                            valor_medido=0.0,
                            umbral=0.0,
                            detalle=linea_limpia
                        )
                        rechazos_detectados += 1
                        break # Primer match gana

        except KeyboardInterrupt:
            pass
        finally:
            if proc.poll() is None:
                proc.terminate()
                try: proc.wait(timeout=5)
                except subprocess.TimeoutExpired: proc.kill()

        return {
            "ok": True,
            "exit_code": proc.returncode,
            "evaluaciones_totales": evaluaciones_totales,
            "rechazos_registrados": rechazos_detectados,
            "ruta_csv_aislada": str(ruta_csv)
        }
```

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA (Criterios de Encendido Automático)

Para evitar que la planta colapse bajo su propio peso burocrático (como advierte el prompt del usuario), se establecen criterios objetivos y automáticos basados en TOC. Ninguna capa adicional de ISO/SPC/MSA se enciende hasta que el cuello de botella medido lo justifique económicamente.

### 4.1 Tabla de Gobernanza de Escalabilidad por TRL (Reglas de Encendido)

| Capa Burocrática / Normativa | Estado en TRL 2 (Hoy) | Criterio Objetivo de Encendido (Trigger TOC) | Justificación Económica |
| :--- | :--- | :--- | :--- |
| **Red Team (LLM Adversario)** | **APAGADO** | T01-T04 pasan al 100% en 3 iteraciones consecutivas. | Gastar cuota diaria limitada (Proveedor D) en auditar código que crashea en T03 es desperdicio financiero. |
| **DFMEA / DoE Taguchi** | **APAGADO** | DUT supera TRL 4 (Unit Tests) y entra a Diseño de nueva estrategia (Gen 2). | No se hace análisis de modos de fallo para corregir un `import` roto. |
| **SPC (Gráficos I-MR, EWMA)** | **APAGADO** | DUT genera ≥ 20 eventos reales en SDCA (Gate Operativo). | SPC requiere estabilidad estadística. Con 0 eventos, calcular Cpk es matemática decorativa. |
| **MSA (Análisis de Sistemas de Medición)** | **APAGADO** | El Oráculo detecta discrepancia entre métricas calculadas y realidad física > 5%. | No se calibra un instrumento que aún no se ha encendido. |
| **Procesos P04-P08 (Auditorías, Proveedores, etc.)** | **APAGADO** | Transición a TRL 7 (Staging/Producción). | Documentar auditorías internas para un laboratorio de 1 persona y 1 bot es teatro ISO puro. |
| **Sidecar Completo (Parseo de Rechazos)** | **ENCENDIDO** | Inmediato. | Es el único mecanismo para diagnosticar por qué el DUT tiene 0 eventos (Andon de Silencio §B.23). |
| **CAPA (P01 Simplificado)** | **DEGRADADO** | Inmediato, pero solo como append a `capa_registry.jsonl`. | Registro forense mínimo. Sin flujos de aprobación de 7 pasos. |

### 4.2 Circuit Breaker Financiero de Tokens (Anti-Parálisis)

Se implementa en `planta_core/token_accounting.py`. Si el ratio de tokens gastados en documentación/arquitectura vs. tokens gastados en corrección de código físico supera el límite, el sistema se detiene.

```json
{
  "reglas_circuit_breaker": {
    "ratio_max_doc_vs_code": 0.30,
    "limite_tokens_fase_f0": 50000,
    "limite_tokens_sin_avance_trl": 100000,
    "accion_al_superar": "ANDON_FINANCIERO: Detener llamadas a LLM. Forzar intervención manual del Operador para aplicar fixes físicos."
  }
}
```

### 4.3 Esquemas JSON Definitivos (Fuente Única de Verdad)

Estos esquemas sustituyen cualquier intento de inyección dinámica. Son leídos exclusivamente por el Oráculo y el Archivero.

**Archivo: `config_producto/registro_instancias.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_registro": "1.0.0",
  "fecha_actualizacion_utc": "2026-12-29T00:00:00Z",
  "instancias": {
    "DUT_GEN1_V66_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number": 66202600,
      "ruta_estado_relativa": "logs/gen1_fusion_state.json",
      "ruta_heartbeat_relativa": "logs/heartbeat_gen1.txt",
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": true,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": ["C3", "C13", "C23"],
      "interprete_requerido": ".venv/Scripts/python.exe"
    },
    "DUT_SPRINT_20X_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "magic_number": 20262020,
      "ruta_estado_relativa": "logs/sprint_20x_state.json",
      "ruta_heartbeat_relativa": null,
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": false,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": ["C3", "C10", "C13"],
      "interprete_requerido": ".venv/Scripts/python.exe"
    }
  }
}
```

**Archivo: `config_producto/lista_roja_operador.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.0.0",
  "restricciones_inviolables": {
    "pares_prohibidos": ["EURUSD", "GBPUSD", "AUDUSD", "USDCAD", "BTCUSD", "US30", "NAS100"],
    "modificar_umbrales_riesgo": false,
    "eliminar_escalonamiento_atomico": false,
    "simular_horizontes_infinitos": false,
    "modificar_directorio_experimento": false
  },
  "requisitos_fisicos": {
    "boveda_pareto_2_5x": 7500.0,
    "stopping_time_20x": 60000.0
  }
}
```

**Archivo: `config_producto/catalogo_filtros_dut.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_catalogo": "1.0.0",
  "mapeo_substring": {
    "FUERA_DIAS_PARETO": {"codigo": "FILT_TEMPORAL_001", "categoria": "TEMPORAL"},
    "FUERA_VENTANA_DUAL": {"codigo": "FILT_TEMPORAL_002", "categoria": "TEMPORAL"},
    "VOL_DIARIA_BAJA": {"codigo": "FILT_VOLATILIDAD_001", "categoria": "VOLATILIDAD"},
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {"codigo": "FILT_VOLATILIDAD_002", "categoria": "VOLATILIDAD"},
    "HIST_M15_INSUFICIENTE": {"codigo": "FILT_DATOS_001", "categoria": "INTEGRIDAD_DATOS"},
    "FILTRO_RUIDO_O_VELA": {"codigo": "FILT_MICRO_001", "categoria": "MICROESTRUCTURA"},
    "SNR_O_BANDA_BAJA": {"codigo": "FILT_SENAL_001", "categoria": "CALIDAD_SENAL"},
    "SIN_CRUCE": {"codigo": "FILT_SENAL_002", "categoria": "CALIDAD_SENAL"},
    "MOMENTUM_DEBIL_RSI14": {"codigo": "FILT_SENAL_003", "categoria": "CALIDAD_SENAL"},
    "VIERNES_NO_ELITE": {"codigo": "FILT_TEMPORAL_003", "categoria": "TEMPORAL"},
    "JIDOKA CIRCUIT BREAKER": {"codigo": "FILT_RECHAZO_MT5_001", "categoria": "RECHAZO_EJECUCION"},
    "BLOQUEO POKA-YOKE": {"codigo": "FILT_SEGURIDAD_001", "categoria": "SEGURIDAD"}
  }
}
```

---

## CONCLUSIÓN TERMINAL DE TRACK 2 (RONDA 06)

[DECISIÓN DE PLANTA] La Ronda 06 cierra la fase de debate arquitectónico. Las propuestas de generación dinámica de código (Track 3 Ronda 04), monkey-patching (Track 2 Ronda 04), regex complejos (Track 1 Ronda 04) y presupuestos inflados (Track 3 Ronda 05) quedan **vetadas terminalmente**.

El Subconjunto Mínimo Viable de Planta (SMVP) queda definido exclusivamente por:
1. **`registro_instancias.json`** (Fuente de verdad estática).
2. **`pre_deployment_checklist.py`** (T03 basado en supervivencia de 60s sin Tracebacks, ignorando latencia de heartbeat).
3. **`orquestador_sidecar.py`** (Ejecución vía `Popen` con `PYTHONUNBUFFERED=1`).
4. **`rejection_logger.py`** (Escritura aislada por `magic_number`, sin locks).
5. **Fix C13** (Aplicado estáticamente por el Constructor en rama de cuarentena, usando `history_deals_get`).

Todo componente de v2.8 no listado aquí (SPC, MSA, DFMEA, Red Team, 18 métricas Q, 8 estaciones QA/QC completas) permanece **APAGADO** hasta que el DUT supere TRL 4. Activarlos antes es violar la Regla de Oro de TOC y caer en el Teatro de Calidad que este Track tiene la misión de destruir.