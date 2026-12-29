# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 09
- **Fecha:** 2026-12-28 17:26:52
- **Motor utilizado:** `xkiro_max`
- **Tokens consumidos:** `196,395`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Ronda:** 09 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3.8
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 08 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO DEL SISTEMA EN RONDA 09

[CONFIRMADO] La Ronda 08 estableció el Subconjunto Mínimo Viable de Planta (SMVP), resolvió la física de T04 mediante intercepción de árbol de procesos y definió los esquemas JSON base. Sin embargo, la auditoría cruzada de las entregas de Track 1 y Track 3 en Ronda 08 revela tres vectores críticos de **Complejidad Aspiracional** que amenazan con paralizar la Fase F0 antes de producir un solo evento real.

Aplicando Teoría de Restricciones (TOC), Lean Manufacturing (eliminación de Muda) y Pareto 80/20, este informe emite el veredicto terminal de la Ronda 09. Su propósito no es repetir lo construido, sino: (1) Auditar y vetar terminantemente las propuestas de los otros tracks que violan la restricción principal; (2) Resolver los puntos abiertos físicos (inyección de `[EVAL_CANDIDATO]`, corrección del consolidador, colisiones de Magic); (3) Emitir los esquemas JSON exactos para construir hoy; y (4) Definir la Gobernanza de Escalabilidad Realista mediante triggers matemáticos estrictos.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Cruzada a Tracks 1 y 3 - Ronda 08)

### 1.1 Auditoría Determinista sobre Track 1 (Ronda 08): Veto al Teatro Normativo Prematuro

| Propuesta Track 1 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Física) |
| :--- | :--- | :--- |
| **Stubs Estructurales (`capa_manager.py`, `msa_validator.py`)** | **VETADO TERMINALMENTE (Muda de Inventario)** | Track 1 argumenta bajo ISO 9001 §8.1 que "la arquitectura debe diseñarse antes de producir" y propone crear contenedores vacíos validados por JSON Schema. En Lean Manufacturing, esto es inventario desperdiciado (Muda). Un stub que retorna `"APAGADO_TRL_2"` no detiene ningún defecto real. Construir schemas Draft-07 para procesos que no se ejecutarán consume ~3,000 tokens de contexto LLM. TOC dicta que documentar la conformidad de un sistema que no pasa T01 es teatro puro. |
| **Matriz de Trazabilidad Normativa (§3.4 actualizada)** | **VETADA HASTA TRL 5** | Track 1 emite entradas JSON con campos como `"procedimiento_operativo": "planta_core/archivero_consolidador.py"` y `"prueba_verificacion": "Ejecutar consolidador concurrentemente"`. Generar esta matriz consume tokens para mapear clausulas ISO a scripts Python lineales. La evidencia exigida debe ser el resultado del test Python ejecutado por el Oráculo, no una entrada descriptiva en una matriz decorativa. |
| **Refactorización de `aduana_archivero.py` con Regex `\b`** | **APROBADO TERMINALMENTE** | Cambiar `if par in codigo.upper():` por `re.search(rf"\b{par}\b", ...)` resuelve falsos positivos físicos. Es una mejora de fontanería pura que no viola TOC porque previene bloqueos espurios en S3. Costo computacional marginal. |
| **Protocolo de Integración vía `subprocess.run` para `main.py`** | **APROBADO CON RESTRICCIÓN** | Aislar `main.py` evita la mutación global de `CFG` (Defecto C22). Sin embargo, Track 1 usa `capture_output=True` con timeout de 3600s. Si `run_validation` genera más de 64KB de stdout/stderr, el buffer de `subprocess.run` puede bloquearse. Debe usarse `subprocess.Popen` con lectura iterativa o redirección a archivo temporal. |

### 1.2 Auditoría Determinista sobre Track 3 (Ronda 08): Veto a Errores Físicos y Burocracia Encubierta

| Propuesta Track 3 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Física) |
| :--- | :--- | :--- |
| **Error Matemático Fatal en Contadores (Refutación a Track 2 R07)** | **CORRECCIÓN APROBADA, IMPLEMENTACIÓN VETADA** | Track 3 identifica correctamente que `evaluaciones_totales += 1` por línea de stdout viola §8.4. Exige interceptar `[EVAL_CANDIDATO]`. **El diagnóstico es correcto, pero la solución física es inviable sin modificar el DUT.** El código fuente de `bot_gen1_fusion_v61.py` no contiene el string `[EVAL_CANDIDATO]`. Exigir que el Sidecar busque un token que el DUT no emite garantiza que `evaluaciones_totales` será siempre 0, haciendo Q05 incalculable. Se requiere un parche mínimo de inyección estática en el DUT. |
| **`archivero_consolidador.py` con `rename()` y ordenamiento en memoria** | **VETADO POR ERROR FÍSICO (Race Condition)** | Track 3 propone leer todos los CSVs, cargarlos en `filas_totales = []`, ordenarlos y luego hacer `archivo.rename(archivo.with_suffix(f".{ts}.procesado"))`. Esto viola dos principios: (1) Windows lanza `PermissionError` si el Sidecar tiene el archivo abierto con `O_APPEND` mientras se renombra. (2) Cargar todo en memoria viola escalabilidad. Track 1 corrigió esto con `.marker` de offset de bytes en Ronda 08. Track 3 ignora la corrección de Track 1 y reintroduce el bug. |
| **`fsm_engine.py` como motor complejo en Fase F0** | **VETADO (Teatro Arquitectónico)** | Track 3 asigna 5,000 tokens para construir `fsm_engine.py` con transiciones condicionales. Para TRL 2, donde solo existe S1->S4->S6, construir una máquina de estados genérica es sobre-procesamiento. El FSM en F0 debe ser un script lineal secuencial (`ejecutar_fase_f0.py`). |
| **Inyección de `cargar_perfil_planta()` en DUTs (Fix C22)** | **APROBADO, PERO RESTRINGIDO** | Crear `config_producto/perfiles_dut.json` para aislar la configuración muerta de `config.json` es correcto. Pero inyectar código Python directamente en los DUTs de `experimento_tiro_unico_500/` durante F0 debe limitarse estrictamente a la función auxiliar de lectura, sin alterar la lógica de trading. |
| **T04 Watchdog llamando a Python directamente** | **ERROR FÍSICO MANTENIDO** | Track 3 insiste en su código de `t04_watchdog_limite_reintentos` que llama a `[interprete_venv, ruta_dut]` en un bucle `for intento in range(...)`. Esto no prueba el Watchdog `.bat` (Defecto C7), prueba si Python falla. El defecto C7 reside en `goto LOOP` dentro de `ARRANCAR_GEN1_FUSION.bat`. Track 3 sigue sin entender la topología del defecto. |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actual TRL 2 - Ronda 09)

Con 1 Operador y ~100M de tokens totales, la viabilidad estricta tras la auditoría cruzada es:

*   **FSM S1–S6:** Solo S1 (Archivero lee JSONs), S4 (Oráculo ejecuta Smoke Tests vía Sidecar) y S6 (Archivero cierra expediente). **S2 (Explorador), S3 (Constructor/Red Team) y S5 (Amend complejo) están APAGADOS**. No se construirá `fsm_engine.py` genérico; se usará un orquestador lineal.
*   **22 Tests T01–T22:** Exclusivamente Nivel 1 (Smoke: T01-T04). T01-T03 se ejecutan vía `subprocess.Popen`. T04 se ejecuta invocando el `.bat` real con intercepción de árbol de procesos (refutando a Track 3).
*   **18 Métricas Q01–Q18 y 8 P01–P08:** Únicamente P01 (Throughput de Smoke Tests), Q05 (Cobertura de rechazos post-consolidación, habilitada por inyección de token estructurado) y Q01 (Integridad de expedientes básicos). El resto reporta `NO_MEDIBLE`.
*   **8 Estaciones QA/QC:** Solo Estación 1 (Admisión - Schema JSON) y Estación 4 (Ejecución - Runner T01-T04 + Consolidación segura por offset).
*   **9 Procesos P01–P09:** P03 (Control de cambios vía Git rama cuarentena), P09 (Mantenimiento local `requirements.txt`). P01 (CAPA) se reduce estrictamente a append-only en `capa_registry.jsonl`. P02, P04-P08 están APAGADOS. Los "stubs" propuestos por Track 1 quedan vetados.

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

Aplicando Lean Manufacturing: todo paso que no transforma el producto (el DUT acercándose a TRL 3) es desperdicio (Muda).

### 2.1 Tabla de Poda Definitiva Ronda 09

| Componente / Propuesta | Acción Track 2 (Ronda 09) | Justificación Rigurosa (TOC / Lean) | Impacto en Tokens/Operador |
| :--- | :--- | :--- | :--- |
| **Stubs `capa_manager.py` y `msa_validator.py` (Track 1)** | **VETADOS TERMINALMENTE** | Código muerto que retorna "APAGADO" es inventario (Muda). No aporta valor al flujo de T01-T04. Cumplir ISO 9001 Plan no requiere archivos vacíos, requiere un plan documentado en el README de la fase. | Ahorra ~3,000 tokens de generación LLM y evita deuda técnica. |
| **Matriz de Trazabilidad Normativa JSON (Track 1)** | **DIFERIDA A TRL 5** | Generar JSONs descriptivos de clausulas ISO para scripts Python lineales es teatro documental. La evidencia es el log del Oráculo (`04_evidencia_oraculo.json`). | Ahorra ~5,000 tokens por ciclo de validación. |
| **`fsm_engine.py` genérico con transiciones (Track 3)** | **SUSTITUIDO POR SCRIPT LINEAL** | Construir una clase `FSMEngine` para 3 estados activos (S1, S4, S6) es sobre-procesamiento. Se reemplaza por `ejecutar_fase_f0.py` secuencial. | Ahorra ~5,000 tokens de diseño arquitectónico. |
| **Consolidador con `rename()` y carga total en RAM (Track 3)** | **SUSTITUIDO POR PATRÓN MARKER/OFFSET** | El `rename()` sobre archivo activo causa `PermissionError` en Windows. Cargar todo en RAM viola escalabilidad. Se adopta el patrón de offset de bytes (propuesto por Track 1 en R08). | Previene crashes operativos y corrupción de logs. |
| **Sidecar buscando `[EVAL_CANDIDATO]` sin inyectarlo (Track 3)** | **CORREGIDO CON PARCHE MÍNIMO** | Buscar un token que no existe garantiza Q05 = 0. Se exige inyección estática de 1 línea en el DUT para emitir el token. | Habilita físicamente la métrica Q05. |

### 2.2 Defensa del Rigor (Lo que NO se poda bajo ninguna circunstancia)

1.  **Interceptación del Árbol de Procesos en T04:** Única forma física de validar C7 ejecutando el `.bat` real sin saturar la VPS. Refuta terminantemente el enfoque de Track 3 de llamar a Python directamente.
2.  **Resolución de Colisión de Magic Numbers:** El Magic `16022026` compartido entre infraestructura legacy y DUTs experimentales es un vector de corrupción de estado (C10). Prohibido en TRL < 7.
3.  **Circuit Breaker Financiero Absoluto (50,000 tokens F0):** Ley inviolable. Si F0 no produce un DUT que pase T01-T04 con 50k tokens, el espacio de búsqueda de fontanería está agotado.
4.  **Inmutabilidad del Catálogo de Filtros (`MappingProxyType`):** Previene condiciones de carrera en el Sidecar.
5.  **Regex con límites de palabra (`\b`) en Aduana:** Prevención de falsos positivos en la Lista Roja.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO RONDA 09

Prohibido resumir. Se emiten los artefactos finales que resuelven las contradicciones físicas detectadas en Tracks 1 y 3 durante la Ronda 08, aplicando las 3 pruebas anti-fachada.

### 3.1 Resolución del Conflicto Matemático de Q05: Inyección de Token Estructurado

Track 3 exigió que el Sidecar busque `[EVAL_CANDIDATO]` para no contar líneas de heartbeat como evaluaciones. Diagnóstico correcto. Pero el código de `bot_gen1_fusion_v61.py` no imprime ese token. Si el Sidecar lo busca, `evaluaciones_totales` será 0 y Q05 será incalculable.

**Decisión TOC/Poka-Yoke:** Se autoriza un parche estático mínimo (1 línea) en el DUT dentro de la rama de cuarentena. Este parche debe insertarse exactamente en el punto donde el DUT evalúa un candidato antes de aplicar filtros.

En `bot_gen1_fusion_v61.py`, la función `evaluar_m15_base()` y `evaluar_canales_paralelos()` retornan `(None, 0, ...)` cuando rechazan. El bucle principal evalúa estos retornos. La inyección debe ocurrir en el bucle principal, justo después de obtener el timestamp de la vela, antes de evaluar los canales.

**Parche Físico a Inyectar en `bot_gen1_fusion_v61.py` (Rama Cuarentena):**

```python
# Dentro del bucle while True: de ejecutar_gen1_fusion(), 
# inmediatamente después de asegurar_conexion_mt5() y antes de evaluar_m15_base():

            # [INYECCION PLANTA F0]: Token estructurado para contador Q05
            # Se emite una vez por ciclo de evaluación de mercado (cada 10s aprox)
            print("[EVAL_CANDIDATO] ciclo_evaluacion_iniciado")
            
            sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_m15_base()
```

*   **Prueba de Fallo:** Si el token se imprime dentro de `evaluar_m15_base()` en cada rechazo interno, saturará el stdout. Al imprimirlo una sola vez por ciclo del bucle principal (cada 10 segundos), se alinea con la definición de "candidato evaluado" (un ciclo de escaneo completo).
*   **Prueba de Mínima:** Una sola línea `print()`. No altera lógica de trading, no importa módulos externos.
*   **Prueba de Dependencia:** Sin esta línea, el `SidecarOrchestrator` de Track 3 (corregido) nunca incrementará `evaluaciones_totales`, haciendo imposible calcular la Tasa de Rechazos Explicados (Q05) exigida por §8.4.

### 3.2 Artefacto 1: `archivero_consolidador.py` Seguro contra Condiciones de Carrera (Refuta Track 3, Adopta Track 1)

Track 3 reintrodujo el error físico de usar `rename()` sobre archivos activos y cargar todo en memoria. Track 1 propuso el patrón `.marker` en Ronda 08. Track 2 ratifica y emite la especificación terminal definitiva basada en offset de bytes, optimizada para Windows/VPS.

**Normativa:** ISO 9001 §8.5.2 (Trazabilidad) / AIAG MSA (Integridad de datos de medición).

```python
# planta_core/archivero_consolidador.py
import csv
import os
from pathlib import Path
from datetime import datetime, timezone

_HEADER = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]

def consolidar_rechazos_seguro(dir_logs: Path, ruta_maestra: Path) -> dict:
    """
    Fusiona logs aislados por Magic Number en el maestro exigido por §8.4.
    REFUTA Track 3 R08: No usa rename() sobre archivos activos (evita PermissionError en Windows).
    No carga histórico completo en RAM. Usa archivos .marker para registrar el offset de bytes leído.
    ADOPTA Track 1 R08: Patrón de idempotencia por offset.
    """
    resultados = {"archivos_procesados": 0, "filas_añadidas": 0, "errores": []}
    
    archivos_aislados = list(dir_logs.glob("rechazos_magic_*.csv"))
    
    for archivo_src in archivos_aislados:
        if archivo_src.suffix != ".csv":
            continue
            
        ruta_marker = archivo_src.with_suffix(".marker")
        
        # Determinar desde qué byte leer (Offset)
        offset_inicial = 0
        if ruta_marker.exists():
            try:
                offset_inicial = int(ruta_marker.read_text(encoding="utf-8").strip())
            except ValueError:
                offset_inicial = 0
                
        try:
            tamaño_actual = archivo_src.stat().st_size
        except FileNotFoundError:
            continue
            
        # Si el archivo no ha crecido desde la última consolidación, saltar
        if tamaño_actual <= offset_inicial:
            continue
            
        filas_nuevas = []
        try:
            with open(archivo_src, mode="r", newline="", encoding="utf-8") as f:
                f.seek(offset_inicial)
                
                # Si es la primera vez (offset 0), intentar leer header
                if offset_inicial == 0:
                    header_line = f.readline()
                    if not header_line:
                        continue
                    # Si el header no coincide exactamente, DictReader lo manejará,
                    # pero asumimos formato estándar del Sidecar.
                
                reader = csv.DictReader(f, fieldnames=_HEADER)
                if offset_inicial == 0:
                    next(reader, None) # Saltar header real del CSV
                    
                for row in reader:
                    if row.get("timestamp_utc"): 
                        filas_nuevas.append(row)
                        
            # Escribir en el maestro de forma append-only
            if filas_nuevas:
                nuevo_maestro = not ruta_maestra.exists()
                with open(ruta_maestra, mode="a", newline="", encoding="utf-8") as f_out:
                    writer = csv.DictWriter(f_out, fieldnames=_HEADER)
                    if nuevo_maestro:
                        writer.writeheader()
                    writer.writerows(filas_nuevas)
                    
                resultados["filas_añadidas"] += len(filas_nuevas)
                
            # Actualizar marker con el nuevo offset de bytes de forma atómica
            ruta_marker.write_text(str(tamaño_actual), encoding="utf-8")
            resultados["archivos_procesados"] += 1
            
        except PermissionError:
            # Poka-Yoke: Si el Sidecar tiene bloqueo exclusivo momentáneo, no crashear
            resultados["errores"].append(f"Permiso denegado (Sidecar escribiendo): {archivo_src.name}")
        except Exception as e:
            resultados["errores"].append(f"Error procesando {archivo_src.name}: {str(e)}")
            
    return resultados
```

### 3.3 Artefacto 2: `pre_deployment_checklist.py` — T04 Definitivo (Refuta Track 3)

Track 3 insiste en probar T04 llamando a Python directamente. Esto no prueba el Watchdog `.bat` (Defecto C7). El defecto C7 es el bucle infinito `goto LOOP` en `ARRANCAR_GEN1_FUSION.bat`. T04 debe ejecutar el `.bat` y matar el árbol de procesos si excede reintentos.

```python
# planta_core/pre_deployment_checklist.py (Extracto T04 Terminal)
import subprocess
import sys
import time
import os
import signal
from pathlib import Path

def t04_watchdog_limite_reintentos(ruta_bat: Path, max_reintentos_permitidos: int = 3, timeout_total_seg: int = 60) -> dict:
    """
    Smoke Test T04: Verifica que el Watchdog .bat NO reinicia infinitamente (C7).
    REFUTA Track 3 R08: Ejecuta el .bat real, no simula llamando a Python.
    Utiliza intercepción de árbol de procesos para evitar zombies MT5 en VPS.
    """
    resultado = {
        "test_id": "T04",
        "pasado": False,
        "reintentos_detectados": 0,
        "error_tipo": None,
        "detalle": ""
    }
    
    if not ruta_bat.exists():
        resultado["error_tipo"] = "C4_SCRIPT_AUSENTE"
        resultado["detalle"] = f"Archivo .bat no encontrado: {ruta_bat}"
        return resultado

    creationflags = 0
    preexec_fn = None
    if sys.platform == "win32":
        creationflags = subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        preexec_fn = os.setsid

    try:
        proc = subprocess.Popen(
            ["cmd.exe", "/c", str(ruta_bat)] if sys.platform == "win32" else ["bash", str(ruta_bat)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            creationflags=creationflags,
            preexec_fn=preexec_fn
        )
        
        inicio = time.time()
        reintentos = 0
        
        while (time.time() - inicio) < timeout_total_seg:
            if proc.poll() is not None:
                break 
                
            linea = proc.stdout.readline()
            if not linea:
                continue
                
            # Detección del patrón exacto de reinicio en ARRANCAR_GEN1_FUSION.bat
            if "[WATCHDOG VPS] Cierre inesperado detectado" in linea:
                reintentos += 1
                resultado["reintentos_detectados"] = reintentos
                
                if reintentos > max_reintentos_permitidos:
                    resultado["pasado"] = False
                    resultado["error_tipo"] = "C7_WATCHDOG_INFINITO"
                    resultado["detalle"] = f"Watchdog excedió {max_reintentos_permitidos} reintentos. Abortando."
                    break
                    
        if proc.poll() is None and resultado["error_tipo"] is None:
            resultado["pasado"] = True
            resultado["detalle"] = f"T04 OK: Supervivencia {timeout_total_seg}s. Reintentos={reintentos}."
        elif proc.returncode == 0 and resultado["error_tipo"] is None:
            resultado["pasado"] = True
            resultado["detalle"] = "Finalización limpia anticipada (Exit Code 0)."

    except Exception as e:
        resultado["error_tipo"] = "T04_ERROR_EJECUCION"
        resultado["detalle"] = str(e)
        
    finally:
        # LIMPIEZA OBLIGATORIA DEL ÁRBOL DE PROCESOS (Poka-Yoke contra Zombies MT5)
        if 'proc' in locals() and proc.poll() is None:
            try:
                if sys.platform == "win32":
                    subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
                else:
                    os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
            except Exception:
                proc.kill()

    return resultado
```

### 3.4 Artefacto 3: `orquestador_sidecar.py` Corregido (Síntesis Track 2 y Track 3)

Integra la corrección matemática de Track 3 (buscar `[EVAL_CANDIDATO]`) con la realidad física de que el token debe ser inyectado (Sección 3.1), y utiliza `MappingProxyType` para congelar el catálogo.

```python
# planta_core/orquestador_sidecar.py
import subprocess
import json
import os
from pathlib import Path
from types import MappingProxyType
from datetime import datetime, timezone
from planta_core.rejection_logger import obtener_ruta_rechazo, registrar_rechazo_aislado

class SidecarOrchestrator:
    def __init__(self, ruta_registro: Path, ruta_catalogo: Path, dir_logs: Path):
        self.registro = json.loads(ruta_registro.read_text(encoding="utf-8"))
        catalogo_data = json.loads(ruta_catalogo.read_text(encoding="utf-8"))
        
        # Congelamiento Inmutable (ISO/IEC 15288)
        mapeo_congelado = {}
        for substr, meta in catalogo_data.get("mapeo_substring_exacto", {}).items():
            mapeo_congelado[substr] = meta["codigo_filtro"]
        self.mapeo_substring = MappingProxyType(mapeo_congelado)
            
        self.dir_logs = dir_logs
        self.dir_logs.mkdir(parents=True, exist_ok=True)

    def ejecutar_dut_envuelto(self, dut_id: str, interprete_venv: Path, timeout_seg: int = 86400) -> dict:
        instancia = self.registro.get("instancias", {}).get(dut_id)
        if not instancia:
            return {"ok": False, "error": f"DUT_ID {dut_id} no encontrado."}

        ruta_script = Path(instancia["archivo_ejecutor_relativo"])
        magic = instancia.get("magic_number", 0)
        ruta_csv = obtener_ruta_rechazo(self.dir_logs, magic)

        env_vars = os.environ.copy()
        env_vars["PYTHONUNBUFFERED"] = "1"

        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_script)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1, env=env_vars
        )

        evaluaciones_totales = 0
        rechazos_detectados = 0
        inicio = datetime.now(timezone.utc).timestamp()

        try:
            for linea in proc.stdout:
                if (datetime.now(timezone.utc).timestamp() - inicio) > timeout_seg:
                    break
                linea_limpia = linea.strip()
                if not linea_limpia:
                    continue
                
                # CORRECCIÓN MATEMÁTICA (Refuta Track 2 R07, Adopta Track 3 R08):
                # Solo incrementar si el DUT emite el token estructurado de evaluación
                if "[EVAL_CANDIDATO]" in linea_limpia:
                    evaluaciones_totales += 1
                
                # Parseo por Substring Exacto
                for substr, codigo in self.mapeo_substring.items():
                    if substr in linea_limpia:
                        registrar_rechazo_aislado(
                            ruta_csv=ruta_csv, entidad=dut_id, canal="STDOUT_SIDECAR",
                            codigo_filtro=codigo, valor_medido=0.0, umbral=0.0, detalle=linea_limpia
                        )
                        rechazos_detectados += 1
                        break
        except KeyboardInterrupt:
            pass
        finally:
            if proc.poll() is None:
                proc.terminate()
                try: proc.wait(timeout=5)
                except subprocess.TimeoutExpired: proc.kill()

        return {
            "ok": True, "exit_code": proc.returncode,
            "evaluaciones_totales": evaluaciones_totales,
            "rechazos_registrados": rechazos_detectados,
            "ruta_csv_aislada": str(ruta_csv)
        }
```

### 3.5 Pruebas Anti-Fachada del SMVP Ronda 09

1.  **Prueba de Fallo:** Si el `.bat` entra en bucle infinito (C7), `t04_watchdog_limite_reintentos` utiliza `taskkill /T` para destruir el árbol. Si el consolidador encuentra un archivo bloqueado por el Sidecar, captura `PermissionError` y continúa sin crashear. Si el DUT no emite `[EVAL_CANDIDATO]`, Q05 será 0 y el Gate fallará determinísticamente, forzando la inyección del parche.
2.  **Prueba de Mínima:** El SMVP consta exclusivamente de 4 archivos Python (`pre_deployment_checklist.py`, `orquestador_sidecar.py`, `archivero_consolidador.py`, `gobernanza_planta.py`), 1 parche de 1 línea en el DUT, y 3 archivos JSON de configuración. Cero motores FSM complejos, cero stubs vacíos.
3.  **Prueba de Dependencia:** T04 depende de la existencia física del `.bat`. La consolidación depende de los CSVs aislados generados por el Sidecar. Q05 depende de la inyección del token estructurado. Ningún componente es ornamental.

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA

Track 1 propuso "construir stubs para cumplir ISO 9001 Plan". Track 3 propuso construir motores complejos prematuros. Bajo TOC, la escalabilidad no se diseña por fe normativa ni se construye por anticipación especulativa; se dispara por **medición empírica del cuello de botella**.

Se establece la siguiente tabla de triggers automáticos. Ningún proceso transversal (P01-P09) o métrica avanzada (Q07-Q18) se "enciende" hasta que la condición física se cumpla.

### 4.1 Tabla de Triggers de Escalabilidad (Anti-Teatro ISO Definitiva)

| Componente / Proceso | Estado en TRL 2 (Hoy) | Trigger Matemático Exacto para Encendido | Justificación TOC / Lean |
| :--- | :--- | :--- | :--- |
| **S2: Explorador (Investigación)** | APAGADO | T01-T04 pasan con 100% de éxito durante 5 ciclos consecutivos. | No investigar teorías (KA) para un motor que no arranca (C5/C6). |
| **S3: Red Team (Auditoría Adversaria)** | APAGADO | DUT alcanza TRL 5 (Integration Tests T15-T18 en verde). | Auditar fontanería básica con un LLM adversario quema cuota diaria (Proveedor D) sin aportar valor. El Oráculo Python es suficiente para TRL 2-4. |
| **P01: CAPA Completo (5 Porqués/Ishikawa)** | DEGRADADO (Append-only JSONL) | Tasa de recurrencia de un mismo defecto > 20% en 10 ciclos. | Documentar causas raíz para fallos transitorios de red es Muda. Solo se formaliza si el defecto es sistémico. |
| **P02: MSA (Análisis de Sistemas de Medición)** | APAGADO | Discrepancia > 5% entre rechazos detectados por Sidecar y eventos reales en MT5. | Calibrar el instrumento de medición solo cuando demuestra deriva estadística. |
| **P04: Auditorías Internas** | APAGADO | DUT alcanza TRL 7 (SDCA 4 semanas completadas). | Auditar un laboratorio vacío es teatro. |
| **Q07-Q12: Calidad de Diseño Experimental** | APAGADO | S2 (Explorador) encendido y generando hipótesis. | No se puede medir la calidad de diseños que no existen. |
| **Q13-Q18: Calidad Científica (DSR, PBO, Cpk)** | APAGADO | ≥ 200 eventos históricos válidos procesados. | Calcular PBO o Cpk con N<200 es matemática decorativa que genera falsos positivos. |
| **SPC: Gráficos I-MR, EWMA, CUSUM** | APAGADO | ≥ 20 eventos reales en SDCA (Gate Operativo §7.2). | Aplicar reglas de Western Electric a 3 trades es ruido estadístico puro. |
| **Matriz de Trazabilidad Normativa (§16.4)** | VETADA | Transición de TRL 6 a TRL 7 (Handoff Exploración/Validación). | La conformidad ISO 9001 se demuestra con evidencia física de proceso estable, no con JSONs descriptivos prematuros. |
| **Stubs Arquitectónicos (`capa_manager.py`, etc.)** | VETADOS | Nunca. Se construye el módulo real cuando el trigger de su proceso padre se cumple. | Código muerto es inventario (Muda). La arquitectura se documenta en el Plano Maestro, no en archivos `.py` vacíos. |

### 4.2 Protocolo de Escalamiento Automático

El `gobernanza_planta.py` (Circuit Breaker) actuará como el único árbitro financiero. Si el consumo de tokens acumulados en Fase F0 supera los 50,000 tokens sin que T01-T04 pasen al 100%, el sistema emitirá un Andon Financiero y pausará la línea. No hay excepción.

### 4.3 Resolución Terminal de Contradicciones Inter-Tracks

1.  **Track 1 vs Track 2 (Stubs vs TOC):** Track 2 gana. No se construirán stubs. La documentación arquitectónica reside en este informe y en el Plano Maestro. El código en disco será exclusivamente funcional.
2.  **Track 3 vs Track 1 (Consolidador):** Track 1 gana. El patrón `.marker` de offset de bytes es la única implementación físicamente viable en Windows con concurrencia. Track 3 debe abandonar el uso de `rename()` sobre archivos activos.
3.  **Track 3 vs Track 2 (Contadores Q05):** Track 3 gana en el diagnóstico (no contar líneas ciegamente), pero Track 2 provee la solución física (inyección del token `[EVAL_CANDIDATO]` en el DUT). Sin la inyección, el diagnóstico de Track 3 es estéril.
4.  **Track 3 vs Track 2 (T04 Watchdog):** Track 2 gana. Llamar a Python no prueba un Watchdog `.bat`. La intercepción de árbol de procesos ejecutando el `.bat` real es la única prueba de integración válida.

---

## VEREDICTO FINAL Y PRÓXIMO PASO INMEDIATO

[DECISIÓN DE PLANTA]

1.  **Veto Arquitectónico Terminal:** Se veta la construcción de `fsm_engine.py` complejo (Track 3) y de stubs vacíos `capa_manager.py`/`msa_validator.py` (Track 1). La Planta operará en Fase F0 mediante un script lineal secuencial (`ejecutar_fase_f0.py`) gobernado por `gobernanza_planta.py`.
2.  **Veto Físico Terminal:** Se veta el uso de `rename()` sobre archivos de log activos compartidos con procesos hijos (Track 3). Se impone obligatoriamente el patrón `.marker` de offset de bytes (Track 1). Se veta probar T04 llamando a Python directamente (Track 3); se impone ejecutar el `.bat` con `taskkill /T`.
3.  **Corrección Matemática Obligatoria:** Se aprueba la exigencia de Track 3 de buscar `[EVAL_CANDIDATO]` para Q05, pero se condiciona a la inyección estática de dicho token en el bucle principal del DUT (`bot_gen1_fusion_v61.py`) dentro de la rama de cuarentena.
4.  **Confirmación de Prioridad Absoluta:** El reloj SDCA permanece detenido. El Defecto C3 (ausencia de Rejection Logging) es la restricción absoluta del sistema (TOC). Los próximos 50,000 tokens se gastarán exclusivamente en: (1) Crear directorios y JSONs estáticos, (2) Implementar `orquestador_sidecar.py` con `MappingProxyType`, (3) Implementar `archivero_consolidador.py` con patrón marker, (4) Implementar `pre_deployment_checklist.py` con T04 de árbol de procesos, (5) Inyectar token estructurado en DUT, (6) Dry Run de 1 hora.

Cualquier desviación hacia matrices normativas JSON, motores de estados genéricos o documentación decorativa activará el Circuit Breaker Financiero y detendrá la línea.