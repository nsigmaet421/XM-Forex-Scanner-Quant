# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 07
- **Fecha:** 2026-12-28 17:18:42
- **Motor utilizado:** `xkiro_max`
- **Tokens consumidos:** `198,542`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Ronda:** 07 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3.8
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 06 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO DEL SISTEMA EN RONDA 07

[CONFIRMADO] La convergencia arquitectónica lograda en la Ronda 06 (Patrón Sidecar vía `subprocess.Popen`, aislamiento por Magic Number, esquemas JSON estáticos) es un avance físico real. Sin embargo, la lectura cruzada de las entregas de los Tracks 1 y 3 en la Ronda 06 revela que **ambos tracks han recaído en el Teatro de Calidad y la Complejidad Aspiracional** que este Track 2 tiene la misión de erradicar. 

Track 1 ha construido una infraestructura de auditoría (`aduana_archivero.py` refactorizado) para auditar código que aún no arranca. Track 3 ha diseñado un presupuesto financiero de 215,000 tokens para construir módulos (`fsm_engine.py`, Tests T05-T14) que violan la restricción principal del sistema: el DUT actual (`bot_gen1_fusion_v61.py`) tiene parámetros hardcodeados, viola el Contrato §3.2 y presenta defectos Clase C0 (C13).

Aplicando Teoría de Restricciones (TOC), Lean Manufacturing (eliminación de Muda) y Pareto 80/20, este informe emite el veredicto terminal, poda el desperdicio burocrático propuesto por los otros tracks, resuelve las contradicciones físicas pendientes mediante Poka-Yoke, y entrega el Subconjunto Mínimo Viable de Planta (SMVP) listo para construir hoy con cero teatro ISO.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Cruzada a Tracks 1 y 3 - Ronda 06)

### 1.1 Auditoría Determinista sobre Track 3 (Ronda 06): Veto al Presupuesto Inflado y Errores de Física de Software

| Propuesta Track 3 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Física) |
| :--- | :--- | :--- |
| **Presupuesto Fase A: 215,000 tokens (incluye 30k para T05-T14)** | **VETADO TERMINALMENTE (Muda de Sobre-procesamiento)** | Asignar 30,000 tokens a generar tests unitarios (T05-T14) cuando el DUT tiene defectos Clase C0 (C13) y C1 (desalineación) es construir un sistema de control de calidad para una línea de producción sin materia prima válida. TOC dicta concentrar esfuerzo en elevar la restricción. La restricción hoy es T01-T04 y el fix de C13. |
| **Módulo `planta_core/fsm_engine.py` (15,000 tokens)** | **APAGADO HASTA TRL 4** | Construir una Máquina de Estados Finitos completa (S1-S6) para orquestar un bot que no pasa T03 es arquitectura decorativa. El "FSM" en TRL 2 es un script lineal secuencial. |
| **Uso de `proc.wait(timeout=30)` en T03** | **ERROR FÍSICO FATAL (Deadlock de Buffer)** | Track 3 critica acertadamente a Track 2 por usar `subprocess.run`, pero luego propone `proc.wait(timeout=30)` mientras usa `stdout=subprocess.PIPE`. Si el proceso hijo escribe más de 4KB-8KB (tamaño típico del pipe del SO) durante esos 30 segundos, el buffer se llena, el proceso hijo se bloquea en su llamada a `print()`, y `wait()` nunca retorna o expira prematuramente simulando un hang. Es físicamente inviable para procesos infinitos con alta verbosidad. |
| **Fix C13 vía polling `time.sleep(0.1)` hasta 2.0s** | **RECHAZADO POR FRAGILIDAD** | Un bucle `while` con `sleep` acoplado a latencia de red de MT5 introduce variabilidad incontrolable. En una VPS con picos de latencia, 2.0s pueden no ser suficientes, o pueden consumir CPU innecesariamente. Se requiere un enfoque determinista basado en eventos o reintentos exponenciales estrictos. |
| **Costo por Expediente: 23,000 tokens** | **SOBRE-DIMENSIONADO PARA TRL 2** | Consumir 8,500 tokens de Constructor y 3,000 de Red Team para corregir fontanería básica viola Pareto. Hasta TRL 4, el LLM solo interviene para generar el parche de C13; el resto es validación Python determinista (Oráculo). |

### 1.2 Auditoría Determinista sobre Track 1 (Ronda 06): Veto al Complejismo Prematuro y Falsos Negativos

| Propuesta Track 1 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Poka-Yoke) |
| :--- | :--- | :--- |
| **Refactorización de `aduana_archivero.py` para leer Lista Roja** | **APROBADO COMO CÓDIGO, RECHAZADO COMO PRIORIDAD** | El código emitido por Track 1 es físicamente correcto y elimina hardcoding. Sin embargo, ejecutar esta refactorización antes de que el DUT pase T01-T04 es invertir tokens en la Estación 3 (Preparación) cuando la Estación 1 (Admisión) está colapsada. TOC exige atacar el cuello de botella primero. |
| **T03 exigiendo Heartbeat modificado tras `wait(timeout=30)`** | **RECHAZADO POR FRAGILIDAD FÍSICA** | Igual que Track 3, Track 1 asume que `communicate()` o `wait()` gestionan correctamente pipes infinitos. Además, exigir que `ruta_heartbeat.stat().st_mtime > ts_previo` acopla el test de planta a la latencia del bróker MT5. Si `mt5.initialize()` tarda 35s en una VPS fría, el test falla por causas ambientales, no por defectos del DUT. |
| **Esquema JSON `$schema: draft-07` en todos los archivos** | **APROBADO (Adoptado como estándar)** | Estandariza validación. Debe ser exigido por el Oráculo antes de cualquier ejecución. |
| **CAPA Simplificado vía `capa_registry.jsonl`** | **APROBADO TERMINALMENTE** | Esta es la única implementación de P01 viable para TRL 2. Un archivo append-only evita el teatro de sistemas de tickets complejos. |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actual TRL 2)

Aplicando la restricción de 1 Operador y ~100M de tokens totales, la viabilidad real de v2.8 hoy es:

*   **FSM S1–S6:** Solo S1 (Archivero lee JSONs estáticos) y S4 (Oráculo ejecuta Smoke Tests vía Sidecar). **S2, S3, S5, S6 están APAGADOS.** No hay exploración, diseño, enmienda ni cierre formal hasta que el DUT base pase T01-T04.
*   **22 Tests T01–T22:** Solo Nivel 1 (Smoke: T01-T04). T05-T14 requieren fix previo de C13 y C23. T15-T22 requieren eventos reales en SDCA.
*   **18 Métricas Q01–Q18 y 8 P01–P08:** Únicamente P01 (Throughput de Smoke Tests) y Q05 (Cobertura de rechazos post-Sidecar). Instanciar Q07-Q18 en prompts consume contexto inútilmente.
*   **8 Estaciones QA/QC:** Solo Estación 1 (Admisión - Schema JSON) y Estación 4 (Ejecución - Runner T01-T04).
*   **9 Procesos P01–P09:** Solo P03 (Control de cambios vía Git) y P09 (Mantenimiento local). P01 (CAPA) se reduce a `capa_registry.jsonl`. P02, P04-P08 están APAGADOS.

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

Aplicando Lean Manufacturing: todo paso que no transforma el producto (el DUT acercándose a TRL 3) es desperdicio (Muda).

### 2.1 Tabla de Poda Definitiva (Respuesta a Complejidad Aspiracional de Tracks 1 y 3)

| Componente / Propuesta | Acción Track 2 (Ronda 07) | Justificación Rigurosa (TOC / Lean) | Impacto en Tokens/Operador |
| :--- | :--- | :--- | :--- |
| **Presupuesto 215k tokens Fase A (Track 3)** | **REDUCIR A 45,000 TOKENS** | 30k tokens para tests T05-T14 y 15k para `fsm_engine.py` es teatro. Solo se financia T01-T04, Fix C13 y Sidecar mínimo. | Ahorra ~170,000 tokens. Protege cuota para TRL 5+. |
| **`fsm_engine.py` completo (Track 3)** | **APAGADO. SUSTITUIDO POR SCRIPT LINEAL** | Un FSM para 1 estado activo (S4) es sobreingeniería. Un script `ejecutar_fase_f0.py` es suficiente. | Evita 15,000 tokens de generación y debugging de estados muertos. |
| **Red Team (S3) en Fase F0/F1** | **APAGADO HASTA TRL 5** | Auditar código roto con un LLM adversario es quemar tokens (cuota diaria limitada Proveedor D) sin valor. El Oráculo (Python) es suficiente para TRL 2-4. | Ahorra 10,000+ tokens por ciclo. Evita saturar RPM. |
| **Exigencia de Heartbeat en T03 < 30s (Tracks 1 y 3)** | **SUSTITUIDO POR SUPERVIVENCIA DE PID + AUSENCIA DE TRACEBACK** | Depender de un archivo escrito por el DUT tras un `while True` acopla el test de planta a la latencia del bróker. Se reemplaza por tolerancia de 60s verificando que el PID sigue vivo y `stdout` no contiene secuencias de muerte inmediata. | Elimina falsos negativos. Ahorra horas de debugging del Operador. |
| **Uso de `wait(timeout)` o `communicate()` con PIPE** | **PROHIBIDO. USO EXCLUSIVO DE LECTURA ITERATIVA** | Ambos métodos causan deadlock de buffer en procesos infinitos verbosos. Se debe usar `for linea in proc.stdout:` con `PYTHONUNBUFFERED=1`. | Previene hangs silenciosos que paralizan la VPS. |
| **Validación de Schema DFMEA en Gate S3** | **APAGADA HASTA TRL 5** | No hay diseño nuevo en corrección de fontanería. Exigir DFMEA para arreglar un import roto es teatro ISO. | Evita bloqueo del flujo por documentación decorativa. |
| **Inyección dinámica de Fix C13** | **PROHIBIDO. PARCHE ESTÁTICO EN RAMA** | Inyectar lógica financiera compleja (posición vs orden) en runtime es un vector de fallo catastrófico. | Garantiza integridad financiera (Poka-Yoke). |

### 2.2 Defensa del Rigor (Lo que NO se poda bajo ninguna circunstancia)

1.  **Fix de C13 (Ticket Orden vs Posición):** Clase C0. Bloqueante absoluto. Debe resolverse mediante parche estático en rama de cuarentena antes de cualquier integración.
2.  **Escritura Atómica (`atomic_writer.py`):** Confirmado. La corrupción de estado (C10) destruye la telemetría.
3.  **Lectura iterativa de `stdout` (`for linea in proc.stdout:`):** Única forma física de evitar deadlocks de buffer en procesos infinitos.
4.  **`registro_instancias.json` con Schema Draft-07:** Fuente única de verdad estática para resolver C1/C2/C16 sin violar cuarentena.
5.  **Circuit Breaker de Tokens (Ratio Doc/Code < 0.40):** Ley inviolable para prevenir el teatro ISO documentado en §16.1.
6.  **Aislamiento de archivos de rechazo por Magic Number:** Única forma física de garantizar concurrencia segura sin IPC complejo.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO RONDA 07

Prohibido resumir. Se emiten los artefactos finales que resuelven las contradicciones físicas detectadas en Tracks 1 y 3. Cada componente pasa las 3 pruebas anti-fachada exigidas por el Plano Maestro.

### 3.1 Resolución del Conflicto T03: Poka-Yoke de Latencia de VPS y Deadlock de Buffer (Refuta Tracks 1 y 3)

Track 1 exige heartbeat en 30s usando `communicate()` (deadlock garantizado). Track 3 extiende a 30s usando `wait(timeout)` con `stdout=subprocess.PIPE` (deadlock garantizado si el bot imprime >4KB). 
**Decisión TOC/Poka-Yoke:** T03 no debe medir si el bot "trabaja útilmente" (eso es T21/T22). T03 mide exclusivamente **Supervivencia sin Crash Catastrófico**. Para evitar el deadlock de buffer, es obligatorio leer `stdout` línea por línea en un bucle concurrente al timeout.

*   **Prueba de Fallo:** Si MT5 tarda 40s en conectar, los métodos de Track 1 y 3 matan el proceso o se cuelgan, paralizando la planta. Si el bot imprime 100 líneas de advertencias en 5s, `wait(timeout=30)` bloquea el hilo padre indefinidamente.
*   **Prueba de Mínima:** Lanzar proceso, leer `stdout` iterativamente (vaciando el buffer del SO), esperar 60s (margen físico real para VPS frías), verificar que el PID sigue vivo y que `stdout` no contiene secuencias de muerte inmediata (`SyntaxError`, `ModuleNotFoundError`, `Traceback`).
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
    REFUTA Track 1: No usa communicate() (causa deadlock en infinitos).
    REFUTA Track 3: No usa wait(timeout) con PIPE sin leer (causa deadlock de buffer).
    Utiliza lectura iterativa obligatoria para vaciar el pipe del SO.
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
        
        # LECTURA ITERATIVA OBLIGATORIA: Vacía el buffer del SO para evitar deadlock
        while (time.time() - inicio) < timeout_seg:
            if proc.poll() is not None:
                # El proceso murió antes del timeout
                break
            
            # readline() bloquea hasta \n. PYTHONUNBUFFERED garantiza que llegue.
            linea = proc.stdout.readline()
            if linea:
                buffer_salida.append(linea.strip())
                # Detección de Patrones de Muerte Inmediata (C5, C6, C8)
                if "Traceback (most recent call last)" in linea or \
                   "ModuleNotFoundError" in linea or \
                   "SyntaxError" in linea or \
                   "[BLOQUEO POKA-YOKE]" in linea:
                    crash_detectado = True
                    break
        
        # Evaluación Final
        if crash_detectado:
            resultado["pasado"] = False
            resultado["exit_code"] = proc.returncode
            resultado["error_tipo"] = "C8_CRASH_CATASTROFICO"
            resultado["detalle"] = f"Crash detectado en {time.time()-inicio:.1f}s. Output: {' | '.join(buffer_salida[-3:])}"
            
        elif proc.poll() is None:
            # El proceso sobrevivió los 60 segundos sin crashes y vaciando buffer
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
import sys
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

Reemplaza al `SidecarOrchestrator` sobreingenierizado de Track 1 y al inconsistente de Track 3. Usa parseo exacto por substring y delega la escritura al logger aislado. Implementa la lectura iterativa obligatoria para evitar deadlocks.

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
        for substr, meta in catalogo_data.get("mapeo_substring_exacto", {}).items():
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
            # LECTURA ITERATIVA: Única forma de evitar deadlock de buffer en while True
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

### 3.4 Artefacto 4: Fix Determinista de C13 (Resolución Terminal)

Track 3 propuso un bucle `while` con `time.sleep(0.1)` hasta 2.0s. Esto introduce latencia artificial y consumo de CPU. La API de MT5 `history_deals_get(ticket_from, ticket_to)` es síncrona y consulta la base de datos local del terminal. Si el deal no está ahí inmediatamente después de `order_send`, es porque el terminal no lo ha procesado. Un reintento exponencial corto es superior a un polling lineal largo.

*   **Prueba de Fallo:** Usar `res.order` como `position` en `mt5.order_send` para modificar SL/TP falla silenciosamente en cuentas hedging (Defecto C13 confirmado).
*   **Prueba de Mínima:** Extraer `position_id` del deal generado por la orden.
*   **Prueba de Dependencia:** Sin esto, el DUT no puede gestionar posiciones abiertas (piramidación, trailing stop).

**Código Determinista (Para inyección manual por Operador en rama de cuarentena en `bot_gen1_fusion_v61.py` dentro de `enviar_orden_blindada`):**

```python
import time
import MetaTrader5 as mt5

def obtener_position_ticket_desde_deal(deal_ticket: int, simbolo: str, magic: int) -> int:
    """
    Resuelve C13: Obtiene el position_id real desde el deal_ticket.
    Refuta Track 3: No usa polling lineal de 2.0s. Usa reintentos exponenciales estrictos.
    """
    if deal_ticket <= 0:
        return None
        
    # Intento 1: Inmediato
    deal_info = mt5.history_deal_get(deal_ticket)
    if deal_info is not None and deal_info.entry == mt5.DEAL_ENTRY_IN:
        return deal_info.position_id
        
    # Intento 2: Espera corta (latencia de terminal)
    time.sleep(0.2)
    deal_info = mt5.history_deal_get(deal_ticket)
    if deal_info is not None and deal_info.entry == mt5.DEAL_ENTRY_IN:
        return deal_info.position_id
        
    # Fallback determinista: Buscar la posición abierta más reciente con ese magic
    posiciones = mt5.positions_get(symbol=simbolo)
    if posiciones:
        candidatas = [p for p in posiciones if getattr(p, 'magic', 0) == magic]
        if candidatas:
            # La posición con el ticket más alto es la más reciente
            return max(candidatas, key=lambda p: p.ticket).ticket
            
    return None

# --- INTEGRACIÓN EN enviar_orden_blindada ---
# Sustituir la lógica de ajuste de SL/TP posterior a order_send por:
"""
        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
            pr_real = float(getattr(res, "price", 0.0) or pr_sol)
            deal_ticket = getattr(res, "deal", 0)
            
            position_ticket = obtener_position_ticket_desde_deal(deal_ticket, req["symbol"], MAGIC_GEN1)
            
            if position_ticket is None:
                print(f"[POKA-YOKE C13 CRÍTICO] No se pudo resolver position_ticket para deal {deal_ticket}. Abortando ajuste SL/TP.")
                return res

            if pr_real > 0 and abs(pr_real - pr_sol) > 0:
                sl_aj = round(pr_real - sl_dist if es_c else pr_real + sl_dist, digits)
                tp_aj = round(pr_real + sl_dist * 8.5 if es_c else pr_real - sl_dist * 8.5, digits)
                
                mod_res = mt5.order_send({
                    "action": mt5.TRADE_ACTION_SLTP, 
                    "symbol": req["symbol"], 
                    "position": position_ticket, # USO CORRECTO (NO res.order)
                    "sl": sl_aj, 
                    "tp": tp_aj
                })
                if not mod_res or mod_res.retcode != mt5.TRADE_RETCODE_DONE:
                    print(f"[POKA-YOKE C13] Fallo al ajustar SL/TP en posición {position_ticket}")
            return res
"""
```

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA (Criterios de Encendido Automático)

Para evitar que la planta colapse bajo su propio peso burocrático (como advierte el prompt del usuario y como demuestran las propuestas infladas de Track 3), se establecen criterios objetivos y automáticos basados en TOC. Ninguna capa adicional de ISO/SPC/MSA se enciende hasta que el cuello de botella medido lo justifique económicamente.

### 4.1 Tabla de Gobernanza de Escalabilidad por TRL (Reglas de Encendido)

| Capa Burocrática / Normativa | Estado en TRL 2 (Hoy) | Criterio Objetivo de Encendido (Trigger TOC) | Justificación Económica |
| :--- | :--- | :--- | :--- |
| **Red Team (LLM Adversario)** | **APAGADO** | T01-T04 pasan al 100% en 3 iteraciones consecutivas. | Gastar cuota diaria limitada (Proveedor D) en auditar código que crashea en T03 es desperdicio financiero. |
| **DFMEA / DoE Taguchi** | **APAGADO** | DUT supera TRL 4 (Unit Tests) y entra a Diseño de nueva estrategia (Gen 2). | No se hace análisis de modos de fallo para corregir un `import` roto o un ID mal asignado. |
| **SPC (Gráficos I-MR, EWMA)** | **APAGADO** | DUT genera ≥ 20 eventos reales en SDCA (Gate Operativo). | SPC requiere estabilidad estadística. Con 0 eventos, calcular Cpk es matemática decorativa. |
| **MSA (Análisis de Sistemas de Medición)** | **APAGADO** | El Oráculo detecta discrepancia entre métricas calculadas y realidad física > 5%. | No se calibra un instrumento que aún no se ha encendido. |
| **Procesos P04-P08 (Auditorías, Proveedores, etc.)** | **APAGADO** | Transición a TRL 7 (Staging/Producción). | Documentar auditorías internas para un laboratorio de 1 persona y 1 bot es teatro ISO puro. |
| **`fsm_engine.py` (Track 3)** | **APAGADO** | Se requieren transiciones de estado condicionales complejas (múltiples DUTs en paralelo). | Un script lineal es 100x más barato de mantener que un motor de estados para 1 tarea. |
| **Refactor `aduana_archivero.py` (Track 1)** | **DIFERIDO A FASE F1** | T01-T04 completados. | No sirve de nada auditar código si el código no arranca. |
| **Sidecar Completo (Parseo de Rechazos)** | **ENCENDIDO** | Inmediato. | Es el único mecanismo para diagnosticar por qué el DUT tiene 0 eventos (Andon de Silencio §B.23). |
| **CAPA (P01 Simplificado)** | **DEGRADADO** | Inmediato, pero solo como append a `capa_registry.jsonl`. | Registro forense mínimo. Sin flujos de aprobación de 7 pasos. |

### 4.2 Circuit Breaker Financiero de Tokens (Anti-Parálisis)

Se implementa en `planta_core/token_accounting.py`. Si el ratio de tokens gastados en documentación/arquitectura vs. tokens gastados en corrección de código físico supera el límite, el sistema se detiene. Refuta el presupuesto de 215,000 tokens de Track 3.

```json
{
  "reglas_circuit_breaker": {
    "ratio_max_doc_vs_code": 0.40,
    "limite_tokens_fase_f0": 45000,
    "limite_tokens_sin_avance_trl": 50000,
    "accion_al_superar": "ANDON_FINANCIERO: Detener llamadas a LLM. Forzar intervención manual del Operador para aplicar fixes físicos."
  }
}
```

**Código Determinista (`planta_core/token_accounting.py`):**

```python
import json
from pathlib import Path

RUTA_TOKENS = Path("logs/tokens_gastados.json")
RUTA_BREAKER = Path("config_producto/circuit_breaker.json")

def verificar_presupuesto(tokens_solicitados: int, fase: str) -> bool:
    if not RUTA_TOKENS.exists():
        return True
    
    datos = json.loads(RUTA_TOKENS.read_text(encoding="utf-8"))
    gastados = datos.get(fase, {}).get("total_gastado", 0)
    
    breaker = json.loads(RUTA_BREAKER.read_text(encoding="utf-8")) if RUTA_BREAKER.exists() else {}
    limite = breaker.get("reglas_circuit_breaker", {}).get(f"limite_tokens_{fase.lower()}", float("inf"))
    
    if (gastados + tokens_solicitados) > limite:
        print(f"[ANDON FINANCIERO] Presupuesto de {fase} agotado. Solicitados: {tokens_solicitados}, Gastados: {gastados}, Limite: {limite}")
        return False
    return True

def registrar_consumo(tokens: int, fase: str, rol: str):
    datos = {}
    if RUTA_TOKENS.exists():
        datos = json.loads(RUTA_TOKENS.read_text(encoding="utf-8"))
    
    if fase not in datos:
        datos[fase] = {"total_gastado": 0, "por_rol": {}}
    
    datos[fase]["total_gastado"] += tokens
    datos[fase]["por_rol"][rol] = datos[fase]["por_rol"].get(rol, 0) + tokens
    
    RUTA_TOKENS.parent.mkdir(parents=True, exist_ok=True)
    RUTA_TOKENS.write_text(json.dumps(datos, indent=2), encoding="utf-8")

def verificar_ratio_doc_codigo() -> bool:
    """Regla TOC: Ratio Documentación/Código < 0.40"""
    if not RUTA_TOKENS.exists() or not RUTA_BREAKER.exists():
        return True
    
    datos = json.loads(RUTA_TOKENS.read_text(encoding="utf-8"))
    breaker = json.loads(RUTA_BREAKER.read_text(encoding="utf-8"))
    
    doc_tokens = datos.get("DOCUMENTACION", {}).get("total_gastado", 0)
    code_tokens = datos.get("CONSTRUCCION", {}).get("total_gastado", 1) # Evitar división por cero
    
    ratio_actual = doc_tokens / code_tokens
    ratio_max = breaker.get("reglas_circuit_breaker", {}).get("ratio_max_doc_vs_code", 0.40)
    
    if ratio_actual > ratio_max:
        print(f"[ANDON TEATRO ISO] Ratio Doc/Code ({ratio_actual:.2f}) supera límite ({ratio_max}). Deteniendo generación documental.")
        return False
    return True
```

### 4.3 Esquemas JSON Definitivos (Fuente Única de Verdad)

Estos esquemas sustituyen cualquier intento de inyección dinámica. Son leídos exclusivamente por el Oráculo y el Archivero. Ratifican los emitidos en Ronda 06 pero añaden el campo `funcion_principal` requerido por el Oráculo para validación AST.

**Archivo: `config_producto/registro_instancias.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_registro": "1.0.0",
  "fecha_actualizacion_utc": "2026-12-29T00:00:00Z",
  "instancias": {
    "DUT_GEN1_V66_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "funcion_principal": "ejecutar_gen1_fusion",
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
      "funcion_principal": "ejecutar_sprint_20x",
      "magic_number": 20262020,
      "ruta_estado_relativa": "logs/sprint_20x_state.json",
      "ruta_heartbeat_relativa": null,
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": true,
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
  "version_lista_roja": "1.0.0",
  "fecha_actualizacion_utc": "2026-12-29T00:00:00Z",
  "restricciones_inviolables": {
    "pares_prohibidos": ["EURUSD", "GBPUSD", "AUDUSD", "USDCAD", "BTCUSD", "US30", "NAS100"],
    "pares_autorizados_exclusivos": ["GOLD#", "USDJPY#", "SILVER#", "EURJPY#", "GBPJPY#", "CHFJPY#", "CADJPY#"],
    "capital_maximo_cartucho_mxn": 3000.0,
    "riesgo_maximo_por_tiro_pct": 0.85,
    "mecanismos_escalonamiento_atomico_requeridos": true,
    "simulacion_horizonte_infinito_permitida": false,
    "directorio_experimento_modificable_sin_gate": false
  },
  "umbrales_kill_switch_fisicos": {
    "drawdown_maximo_absoluto_pct": 50.0,
    "silencio_operativo_dias_habiles": 5
  }
}
```

**Archivo: `config_producto/catalogo_filtros_dut.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_catalogo": "1.0.0",
  "fecha_actualizacion_utc": "2026-12-29T00:00:00Z",
  "mapeo_substring_exacto": {
    "FUERA_DIAS_PARETO": {"codigo_filtro": "FILT_TEMPORAL_001", "categoria": "TEMPORAL", "descripcion": "Día de semana fuera de ventana autorizada"},
    "FUERA_VENTANA_DUAL": {"codigo_filtro": "FILT_TEMPORAL_002", "categoria": "TEMPORAL", "descripcion": "Hora UTC fuera de Killzone"},
    "VOL_DIARIA_BAJA": {"codigo_filtro": "FILT_VOLATILIDAD_001", "categoria": "VOLATILIDAD", "descripcion": "ATR diario comprimido < 0.60"},
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {"codigo_filtro": "FILT_VOLATILIDAD_002", "categoria": "VOLATILIDAD", "descripcion": "Ratio ATR14/ATR60 <= 1.18"},
    "HIST_M15_INSUFICIENTE": {"codigo_filtro": "FILT_DATOS_001", "categoria": "INTEGRIDAD_DATOS", "descripcion": "Menos de 210 velas M15 disponibles"},
    "FILTRO_RUIDO_O_VELA": {"codigo_filtro": "FILT_MICRO_001", "categoria": "MICROESTRUCTURA", "descripcion": "Entropía > 0.96 o KER < umbral"},
    "SNR_O_BANDA_BAJA": {"codigo_filtro": "FILT_SENAL_001", "categoria": "CALIDAD_SENAL", "descripcion": "Signal-to-Noise Ratio insuficiente"},
    "SIN_CRUCE": {"codigo_filtro": "FILT_SENAL_002", "categoria": "CALIDAD_SENAL", "descripcion": "EMA20 no cruza EMA50"},
    "MOMENTUM_DEBIL_RSI14": {"codigo_filtro": "FILT_SENAL_003", "categoria": "CALIDAD_SENAL", "descripcion": "RSI fuera de zona de confirmación 55/45"},
    "VIERNES_NO_ELITE": {"codigo_filtro": "FILT_TEMPORAL_003", "categoria": "TEMPORAL", "descripcion": "Viernes sin condiciones SNR/R24 élite"},
    "JIDOKA CIRCUIT BREAKER": {"codigo_filtro": "FILT_RECHAZO_MT5_001", "categoria": "RECHAZO_EJECUCION", "descripcion": "3 rechazos consecutivos de orden"},
    "POKA-YOKE POS ABIERTA": {"codigo_filtro": "FILT_RECHAZO_MT5_002", "categoria": "RECHAZO_EJECUCION", "descripcion": "Intento de apertura duplicada"},
    "POKA-YOKE VELA YA OPERADA": {"codigo_filtro": "FILT_RECHAZO_MT5_003", "categoria": "RECHAZO_EJECUCION", "descripcion": "Idempotencia: vela ya procesada"}
  }
}
```

---

## CONCLUSIÓN TERMINAL TRACK 2

La Ronda 07 establece la física inmutable de la Planta. Track 1 y Track 3 deben abandonar inmediatamente la construcción de motores de estados, presupuestos de 200k tokens y auditorías de código avanzado. 

El **Subconjunto Mínimo Viable de Planta (SMVP)** para hoy (TRL 2) consta exactamente de 4 archivos Python (`pre_deployment_checklist.py`, `rejection_logger.py`, `orquestador_sidecar.py`, `token_accounting.py`), 4 archivos JSON de configuración, 1 parche manual de C13 y un presupuesto máximo de 45,000 tokens. Cualquier desviación de este plan será clasificada como Muda de Sobre-procesamiento y bloqueada por el Circuit Breaker Financiero.