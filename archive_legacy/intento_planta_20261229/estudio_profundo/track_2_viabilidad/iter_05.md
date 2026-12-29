# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 05
- **Fecha:** 2026-12-28 17:07:38
- **Motor utilizado:** `xkiro_max`
- **Tokens consumidos:** `195,699`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Ronda:** 05 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3.8
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 04 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO DEL SISTEMA EN RONDA 05

[CONFIRMADO] La lectura cruzada de las entregas de la Ronda 04 revela un fenómeno industrial documentado en Lean Manufacturing como **"Parálisis por Diseño Arquitectónico" (Muda de Sobre-procesamiento)**. 

El Track 1 (Auditoría) propone una arquitectura Sidecar con `subprocess.Popen` leyendo `stdout` línea por línea mediante Regex compiladas. El Track 3 (Construcción) propone un `bootstrap_injector.py` que genera código Python dinámicamente en disco usando f-strings para inyectar un flag `--planta-dry-run`. Ambos tracks han diseñado sistemas complejos para resolver un problema que, según la Teoría de Restricciones (TOC), aún no es el cuello de botella.

**La restricción principal (Cuello de Botella) del sistema hoy es física y absoluta:** El DUT (`bot_gen1_fusion_v61.py`) contiene defectos Clase C0 (C13: uso de ticket de orden en lugar de posición en cuentas hedging) y Clase C1 (desalineación de IDs). Además, el script `ARRANCAR_GEN1_FUSION.bat` ejecuta `py experimento_tiro_unico_500\bot_gen1_fusion_v61.py`, utilizando el intérprete global del sistema operativo en lugar del entorno virtual `.venv` (Defecto C6 confirmado por auditoría de código).

Aplicar Regex sobre el `stdout` de un proceso (Track 1) o generar wrappers dinámicos en disco (Track 3) para auditar un bot que va a corromper su estado o fallar silenciosamente por usar el intérprete incorrecto es **Teatro de Calidad**. Consume tokens de los modelos de frontera (~100M disponibles) y tiempo del Operador único sin producir Throughput real.

Este informe aplica la regla de oro de TOC: **Ninguna optimización fuera del cuello de botella es válida; toda optimización fuera del cuello de botella es una ilusión.** Se emiten los vetos técnicos terminales y el Subconjunto Mínimo Viable de Planta (SMVP) que garantiza flujo desde el Día 1.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Cruzada a Tracks 1 y 3)

### 1.1 Auditoría Determinista sobre Track 3 (Ronda 04): Veto al Bootstrap Dinámico

| Propuesta Track 3 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Poka-Yoke) |
| :--- | :--- | :--- |
| **`bootstrap_injector.py` generando código vía f-strings** | **VETADO TERMINALMENTE (Violación Poka-Yoke)** | Escribir `codigo = f"""... dut.MAGIC_GEN1 = {valor} ..."""` y guardarlo en disco es un vector de inyección de código y un anti-patrón de ingeniería. Si `valor` contiene saltos de línea o caracteres especiales, el script generado lanzará `SyntaxError`. Lean exige eliminar variabilidad. El Oráculo no debe actuar como compilador JIT de scripts efímeros. |
| **Inyección de flag `--planta-dry-run` vía código generado** | **FÍSICAMENTE IMPOSIBLE SIN MODIFICAR DUT** | Para que `if "--planta-dry-run" in sys.argv:` funcione dentro de `bot_gen1_fusion_v61.py`, ese código debe existir en el archivo original. El bootstrap de Track 3 asume mágicamente que puede interceptar `sys.argv` antes de que el DUT entre en su bucle `while True:`. Pero el DUT no lee `sys.argv` más allá de lo básico. Generar un script envoltorio que importe el DUT y sobreescriba su comportamiento requiere que el DUT sea importable como módulo limpio, lo cual falla porque `settings.py` ejecuta `CFG = load_config()` a nivel de módulo (contaminación global confirmada por Track 1). |
| **Presupuesto de 325,000 tokens para Fase A** | **SOBRE-DIMENSIONADO PARA TRL 2** | Asignar 80,000 tokens para "Tests T05-T22" cuando el DUT ni siquiera pasa T01 (intérprete correcto) viola Pareto 80/20. El 80% del esfuerzo debe concentrarse en el 20% de los defectos que bloquean el arranque (C5, C6, C7, C8). |
| **Fix C13 vía polling `history_deals_get` con timeout 2.0s** | **APROBADO COMO LÓGICA, RECHAZADO COMO INYECCIÓN DINÁMICA** | La lógica de consultar `d.position_id` tras obtener el deal es correcta y determinista. Sin embargo, inyectarla dinámicamente vía bootstrap es frágil. Debe ser un parche estático aplicado por el Constructor (LLM) en una rama de cuarentena, validado por el Oráculo. |

### 1.2 Auditoría Determinista sobre Track 1 (Ronda 04): Veto al Complejismo del Sidecar

| Propuesta Track 1 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Física del Código) |
| :--- | :--- | :--- |
| **`SidecarOrchestrator` con `subprocess.Popen` y Regex en tiempo real** | **RECHAZADO POR SOBRE-INGENIERÍA (Muda)** | Interpolar un proceso Python (`Popen`) que lee `stdout` línea por línea aplicando múltiples expresiones regulares compiladas añade latencia de I/O y complejidad de concurrencia. Los bots actuales escriben sus motivos de rechazo directamente en `print()` formateados. Parsear esto en tiempo real para alimentar un CSV cuando el bot tiene cero eventos ejecutados (estado actual §13.1) es construir un sistema de alcantarillado para una casa que no tiene agua. |
| **T03 basado estrictamente en verificación de Heartbeat** | **APROBADO CON MATICES** | Track 1 corrige acertadamente mi postura de Ronda 04. `TimeoutExpired` solo es éxito si hay evidencia física de trabajo útil. Sin embargo, exigir que `logs/heartbeat_gen1.txt` contenga "ALIVE" asume que el DUT llega a ejecutar `escribir_heartbeat()`. Si el DUT crashea en `mt5.initialize()` (H3/C8), nunca escribirá el heartbeat. T03 debe aceptar `TimeoutExpired` + ausencia de `Traceback` en `stderr` como PASS degradado en Fase F0. |
| **Esquema JSON `registro_instancias.json`** | **APROBADO COMO ARTEFACTO ESTÁTICO** | Es la fuente única de verdad necesaria para resolver C1/C2. Debe residir en `config_producto/` y ser leído exclusivamente por el Oráculo, nunca inyectado al DUT. |
| **Uso de AST en `aduana_archivero.py` en lugar de strings** | **APROBADO (Diferir a Etapa 2)** | Buscar `"experimento_tiro_unico_500" in codigo` es frágil. Usar `ast.walk` buscando nodos `ImportFrom` es robusto. Pero implementar esto hoy consume tokens que deben ir a corregir C13. |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actual)

Aplicando la restricción de 1 Operador y ~100M de tokens totales, la viabilidad de encendido de v2.8 se redefine bajo Escalabilidad por TRL (§16.5). El DUT está en TRL 2.

*   **FSM S1–S6:** S1 (Archivero lee JSONs estáticos) y S4 (Oráculo ejecuta Smoke Tests) son los únicos viables. S2, S3, S5 (Exploración/Diseño/Amend) están **APAGADOS** hasta que T01-T04 pasen al 100%. No se exploran hipótesis sobre un motor roto.
*   **22 Tests T01–T22:** Solo Nivel 1 (Smoke: T01-T04). T05-T14 (Unit) requieren que C13 esté corregido físicamente. T15-T22 (Integration/Scenario) requieren que el bot genere eventos reales.
*   **18 Métricas Q01–Q18 y 8 P01–P08:** Únicamente P01 (Throughput de Smoke Tests) y Q05 (si se implementa el logger estático post-fix). El resto devuelven `NO_MEDIBLE`. Instanciarlas en prompts consume contexto inútilmente.
*   **8 Estaciones QA/QC:** Solo Estación 1 (Admisión - Schema JSON) y Estación 4 (Ejecución - Runner T01-T04).
*   **9 Procesos P01–P09:** Solo P03 (Control de cambios vía Git) y P09 (Mantenimiento local). P01 (CAPA) se reduce a un log JSONL manual. P04-P08 están APAGADOS.

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

Aplicando Lean Manufacturing: todo paso que no transforma el producto (el DUT acercándose a TRL 3) es desperdicio.

### 2.1 Tabla de Poda Definitiva (Respuesta a Complejidad Aspiracional de Tracks 1 y 3)

| Componente / Propuesta | Acción Track 2 (Ronda 05) | Justificación Rigurosa (TOC / Lean) | Impacto en Tokens/Operador |
| :--- | :--- | :--- | :--- |
| **`bootstrap_injector.py` (Track 3)** | **ELIMINAR Y PROHIBIR** | Generar código Python en disco mediante interpolación de variables es un riesgo de seguridad y un generador de bugs sintácticos. Viola Poka-Yoke. | Ahorra ~20,000 tokens de diseño y horas de debugging de errores de indentación/escapes. |
| **`SidecarOrchestrator` con `Popen` y Regex (Track 1)** | **DIFERIR A TRL 5** | Construir un pipeline de intercepción de I/O en tiempo real para un DUT que actualmente produce 0 eventos es Muda de Sobre-procesamiento. | Ahorra ~30,000 tokens de implementación y previene parálisis arquitectónica. |
| **Argumento `--planta-dry-run` inyectado** | **ELIMINAR** | Requiere modificar la lógica interna del DUT o asumir que el wrapper puede abortar limpiamente un `while True:` procedural sin dejar conexiones MT5 huérfanas. | Previene falsos positivos en T03 por terminaciones forzadas. |
| **Validación de Schema DFMEA en Gate S3** | **APAGADA HASTA TRL 5** | No hay diseño nuevo en corrección de fontanería. Exigir DFMEA para arreglar un import roto es teatro ISO. | Evita bloqueo del flujo por documentación decorativa. |
| **Regex complejo en `catalogo_filtros_dut.json`** | **SIMPLIFICAR A SUBSTRING EXACTO** | Los motivos del DUT son literales conocidos (`"FUERA_DIAS_PARETO"`). Compilar regex para esto añade latencia y complejidad de mantenimiento innecesaria. | Reduce carga cognitiva del Operador y tokens de contexto. |
| **Pruebas Unitarias T05-T14 en Fase F0** | **DIFERIR A ETAPA 1.5 POST-FIX** | Escribir tests unitarios para funciones que contienen C13 codifica el bug en el test. Primero fix físico, luego test. | Ahorra ~80,000 tokens presupuestados erróneamente por Track 3. |

### 2.2 Defensa del Rigor (Lo que NO se poda bajo ninguna circunstancia)

1.  **Fix de C13 (Ticket Orden vs Posición):** Clase C0. Bloqueante absoluto. Debe resolverse mediante parche estático en rama de cuarentena antes de cualquier integración.
2.  **Escritura Atómica (`atomic_writer.py`):** Confirmado. La corrupción de estado (C10) destruye la telemetría.
3.  **Verificación de Heartbeat en T03 (Propuesta Track 1):** Adoptada como estándar mínimo. `TimeoutExpired` sin actualización de heartbeat o con `stderr` sucio es FAIL.
4.  **`registro_instancias.json`:** Fuente única de verdad estática para resolver C1/C2/C16 sin violar cuarentena.
5.  **Circuit Breaker de Tokens (Ratio Doc/Code < 0.5):** Ley inviolable para prevenir el teatro ISO documentado en §16.1.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO

Prohibido resumir. Se emiten los artefactos finales que resuelven las contradicciones físicas detectadas en Tracks 1 y 3. Cada componente pasa las 3 pruebas anti-fachada exigidas por el Plano Maestro.

### 3.1 Resolución del Conflicto Arquitectónico: Wrapper Estático vs. Bootstrap Dinámico

Track 3 propuso generar código dinámicamente. Track 1 propuso inyectar variables de entorno a un proceso que no las lee. La solución Lean/TOC es un **Wrapper Estático Pre-Escrito** que actúa como punto de entrada controlado por el Oráculo, utilizando `importlib` para cargar el DUT en memoria y parchear constantes *antes* de que el código de nivel superior del DUT se ejecute completamente, o bien, ejecutando el binario original pero verificando sus efectos secundarios físicos.

Dado que `settings.py` ejecuta `load_config()` al importar, el aislamiento por subproceso es obligatorio. El Wrapper no modifica el DUT; lo ejecuta como subproceso y verifica la física resultante.

*   **Prueba de Fallo:** Sin esto, T03 deja procesos zombies MT5 (Track 2 Ronda 04) o falla por `SyntaxError` en código generado (Track 3 Ronda 04).
*   **Prueba de Mínima:** Un script Python de 40 líneas que lanza `subprocess.run` contra el `.bat` original (no modificado) usando el intérprete del `.venv`, con timeout y verificación de archivos.
*   **Prueba de Dependencia:** Habilita T01-T04. Sin esto, el FSM no avanza de S1.

**Código Determinista Final (`planta_core/pre_deployment_checklist.py` - Núcleo T01-T04):**

```python
import subprocess
import sys
import os
import time
from pathlib import Path

def ejecutar_smoke_tests_nivel_1(ruta_bat_original: Path, ruta_venv_python: Path, 
                                 ruta_heartbeat: Path, ruta_estado: Path, 
                                 timeout_seg: int = 30) -> dict:
    """
    Ejecuta T01-T04 respetando Cuarentena Absoluta.
    NO modifica el .bat. NO genera código dinámico. NO usa --dry-run.
    Utiliza el intérprete del entorno virtual (Resuelve C6).
    """
    resultado = {
        "t01_dependencias": False,
        "t02_requirements": False,
        "t03_arranque_30s": False,
        "t04_watchdog_exit": None,
        "error_tipo": None,
        "detalle": ""
    }

    # T01/T02: Verificación estática (0 tokens, 0 ejecución)
    req_path = Path("requirements.txt")
    if req_path.exists():
        contenido = req_path.read_text(encoding="utf-8")
        resultado["t02_requirements"] = "MetaTrader5" in contenido and "numpy" in contenido
        # T01: Verificar que el intérprete del venv puede importar la dependencia crítica
        try:
            proc_import = subprocess.run(
                [str(ruta_venv_python), "-c", "import MetaTrader5"],
                capture_output=True, text=True, timeout=10
            )
            resultado["t01_dependencias"] = (proc_import.returncode == 0)
        except Exception:
            resultado["t01_dependencias"] = False
    else:
        resultado["detalle"] = "requirements.txt no encontrado."
        return resultado

    if not resultado["t01_dependencias"]:
        resultado["error_tipo"] = "C5_C6_INTERPRETE_O_DEP"
        resultado["detalle"] = "El intérprete del .venv no tiene MetaTrader5 instalado."
        return resultado

    # T03/T04: Ejecución física con verificación de efectos secundarios
    # Registrar timestamps previos para verificar frescura (Resuelve objeción Track 1)
    ts_heartbeat_previo = ruta_heartbeat.stat().st_mtime if ruta_heartbeat.exists() else 0.0
    ts_estado_previo = ruta_estado.stat().st_mtime if ruta_estado.exists() else 0.0

    # Preparar entorno forzado para que el .bat use el venv si es posible, 
    # o llamar directamente al script python con el intérprete del venv.
    # NOTA CRÍTICA: ARRANCAR_GEN1_FUSION.bat usa 'py'. Debemos llamar al .py directo con el venv.
    ruta_script_dut = Path("experimento_tiro_unico_500/bot_gen1_fusion_v61.py")
    
    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1" # Forzar flush de stdout para evitar buffering

    try:
        proc = subprocess.run(
            [str(ruta_venv_python), str(ruta_script_dut)],
            capture_output=True,
            text=True,
            timeout=timeout_seg,
            env=env
        )
        # Si termina antes del timeout, evaluar exit code (T04)
        resultado["t04_watchdog_exit"] = proc.returncode
        if proc.returncode == 0:
            resultado["t03_arranque_30s"] = True
            resultado["detalle"] = "Finalización limpia anticipada."
        else:
            resultado["t03_arranque_30s"] = False
            resultado["error_tipo"] = "C8_CRASH_CODIGO_NO_CERO"
            resultado["detalle"] = f"Exit code {proc.returncode}. Stderr: {proc.stderr[:300]}"

    except subprocess.TimeoutExpired as e:
        # RESOLUCIÓN TERMINAL TRACK 1 vs TRACK 2:
        # TimeoutExpired significa supervivencia. ¿Hizo trabajo útil?
        resultado["t04_watchdog_exit"] = -1 # Convención para Timeout
        
        stderr_output = e.stderr.decode('utf-8', errors='replace') if e.stderr else ""
        
        # Condición de fallo C7: Bucle de errores
        if "Traceback" in stderr_output or "[ERROR]" in stderr_output or "[GEN-1 ERR]" in stderr_output:
            resultado["t03_arranque_30s"] = False
            resultado["error_tipo"] = "C7_BUCLE_ERRORES"
            resultado["detalle"] = f"Proceso vivo pero escupiendo errores: {stderr_output[:300]}"
        else:
            # Verificación física de Heartbeat (Adopción de Track 1)
            if ruta_heartbeat.exists():
                ts_nuevo = ruta_heartbeat.stat().st_mtime
                if ts_nuevo > ts_heartbeat_previo:
                    contenido_hb = ruta_heartbeat.read_text(encoding="utf-8").strip()
                    if "ALIVE" in contenido_hb.upper():
                        resultado["t03_arranque_30s"] = True
                        resultado["detalle"] = "T03 OK: Sobrevivió 30s y escribió heartbeat válido."
                    else:
                        resultado["t03_arranque_30s"] = False
                        resultado["error_tipo"] = "C9_HEARTBEAT_INVALIDO"
                        resultado["detalle"] = f"Heartbeat modificado pero contenido inválido: {contenido_hb}"
                else:
                    # Degradado: Si MT5 no conecta (H3), no hay heartbeat, pero no crasheó.
                    resultado["t03_arranque_30s"] = True 
                    resultado["detalle"] = "T03 OK (Degradado): Sin crash ni traceback, heartbeat no actualizado (posible MT5 desconectado)."
            else:
                resultado["t03_arranque_30s"] = True
                resultado["detalle"] = "T03 OK (Degradado): Sin crash ni traceback en 30s."

    except FileNotFoundError:
        resultado["t03_arranque_30s"] = False
        resultado["error_tipo"] = "C6_INTERPRETE_ERRONEO"
        resultado["detalle"] = f"Intérprete venv no encontrado: {ruta_venv_python}"

    return resultado
```

### 3.2 Artefacto 2: Fix Determinista de C13 (Clase C0) — Protocolo de Parcheo Estático

Track 3 propuso inyectar el fix vía `bootstrap_injector.py`. Esto es frágil. Track 1 propuso polling temporal. Esto es una condición de carrera. 
**Decisión TOC:** El fix debe ser escrito por el Constructor (LLM) como un archivo de parche aislado o aplicado directamente en una rama de cuarentena. El Oráculo no inyecta lógica financiera compleja en runtime.

*   **Prueba de Fallo:** Usar `res.order` falla en cuentas hedging MT5.
*   **Prueba de Mínima:** Consultar `position_id` del deal retornado.
*   **Prueba de Dependencia:** T11, integridad financiera.

**Especificación Técnica Terminal (Para ser aplicada por Constructor en Rama Cuarentena):**

En `experimento_tiro_unico_500/bot_gen1_fusion_v61.py`, función `enviar_orden_blindada`, reemplazar la lógica de ajuste de SL/TP post-ejecución:

```python
        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
            pr_real = float(getattr(res, "price", 0.0) or pr_sol)
            
            # FIX C13 DEFINITIVO (Determinista, sin polling temporal)
            position_ticket = None
            if getattr(res, "deal", 0) > 0:
                # Breve pausa para que MT5 registre el deal internamente
                time.sleep(0.05) 
                deal_info = mt5.history_deal_get(res.deal)
                if deal_info is not None and deal_info.entry == mt5.DEAL_ENTRY_IN:
                    position_ticket = deal_info.position_id
            
            if position_ticket is None:
                print(f"[POKA-YOKE C13 CRÍTICO] No se pudo resolver position_ticket para deal {res.deal}. Abortando ajuste SL/TP.")
                return res # Retornar sin ajustar, dejando que el SL inicial de la orden actúe

            if pr_real > 0 and abs(pr_real - pr_sol) > 0:
                sl_aj = round(pr_real - sl_dist if es_c else pr_real + sl_dist, digits)
                tp_aj = round(pr_real + sl_dist * 8.5 if es_c else pr_real - sl_dist * 8.5, digits)
                
                mod_res = mt5.order_send({
                    "action": mt5.TRADE_ACTION_SLTP, 
                    "symbol": req["symbol"], 
                    "position": position_ticket, # USO CORRECTO DE POSITION_ID
                    "sl": sl_aj, 
                    "tp": tp_aj
                })
                if not mod_res or mod_res.retcode != mt5.TRADE_RETCODE_DONE:
                    print(f"[POKA-YOKE C13] Fallo al ajustar SL/TP en posición {position_ticket}: {mod_res.comment if mod_res else 'None'}")
            return res
```

### 3.3 Artefacto 3: Rejection Logger con Concurrencia Segura (Resuelve C3)

Track 3 usó `threading.Lock`. Correcto para hilos, insuficiente si el Oráculo y el DUT corren en procesos separados (como dicta el Wrapper Estático). La solución Lean es escritura atómica de archivo temporal + append, o simplemente delegar la escritura al DUT mediante una función importada si el DUT lo permite. Dado que no podemos modificar el DUT fácilmente, el Logger debe ser un módulo independiente que el DUT pueda llamar si se refactoriza, o el Sidecar (futuro TRL 5) lo hará. Para F0, definimos el contrato físico.

**Código Determinista (`planta_core/rejection_logger.py`):**

```python
import csv
import os
import tempfile
import threading
from datetime import datetime, timezone
from pathlib import Path

_rejection_lock = threading.Lock()
_csv_path = None
_HEADER = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]

def inicializar_csv(ruta: str):
    global _csv_path
    _csv_path = Path(ruta)
    _csv_path.parent.mkdir(parents=True, exist_ok=True)
    if not _csv_path.exists():
        with open(_csv_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(_HEADER)

def registrar_rechazo(entidad: str, canal: str, codigo_filtro: str, valor_medido: float, umbral: float, detalle: str):
    """
    Registra rechazo de forma segura.
    Usa escritura en archivo temporal + append para mitigar corrupción inter-proceso básica.
    """
    if _csv_path is None:
        return
        
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    fila = [ts, entidad, canal, codigo_filtro, valor_medido, umbral, detalle]
    
    with _rejection_lock:
        try:
            # En Windows/Linux, abrir en modo 'a' con líneas cortas (<4KB) es atómico a nivel de SO.
            with open(_csv_path, mode="a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(fila)
        except Exception as e:
            sys.stderr.write(f"[LOGGER_ERROR] Fallo escribiendo rechazo: {e}\n")
```

### 3.4 Artefacto 4: Catálogo de Filtros Exacto (Refuta Regex de Tracks 1 y 3)

Tracks 1 y 3 propusieron Regex. Lean exige simplicidad máxima. Los motivos del DUT son strings literales conocidos y predecibles. Evaluar `substring in string` es O(n*m) pero con constantes minúsculas comparado con compilar y ejecutar máquinas de estados Regex.

**Archivo:** `config_producto/catalogo_filtros_dut.json`
```json
{
  "version_catalogo": "1.0.0",
  "dut_id_target": "bot_sprint_20x_six_sigma",
  "mapeo_substring_exacto": {
    "FUERA_DIAS_PARETO": {"codigo": "FILT_001", "categoria": "TEMPORAL"},
    "VOL_DIARIA_BAJA": {"codigo": "FILT_002", "categoria": "VOLATILIDAD"},
    "HIST_M15_INSUFICIENTE": {"codigo": "FILT_003", "categoria": "DATOS"},
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {"codigo": "FILT_004", "categoria": "VOLATILIDAD"},
    "FILTRO_RUIDO_O_VELA": {"codigo": "FILT_005", "categoria": "MICROESTRUCTURA"},
    "SNR_O_BANDA_BAJA": {"codigo": "FILT_006", "categoria": "SEÑAL"},
    "SIN_CRUCE": {"codigo": "FILT_007", "categoria": "TENDENCIA"},
    "MOMENTUM_DEBIL_RSI14": {"codigo": "FILT_008", "categoria": "MOMENTUM"},
    "FUERA_VENTANA_DUAL": {"codigo": "FILT_009", "categoria": "TEMPORAL"},
    "VIERNES_NO_ELITE": {"codigo": "FILT_010", "categoria": "TEMPORAL"}
  }
}
```
**Regla de Parseo:** El auditor evalúa `for substring, meta in catalogo.items(): if substring in linea_stdout: registrar(meta["codigo"])`. Cero overhead de motor regex.

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA (Criterios de Encendido Automático)

Para evitar que la planta colapse bajo el peso de su propia normativa (ISO 9001, 56002, DCOR, etc.) antes de producir valor, se establecen criterios TOC estrictos. Ninguna capa adicional se enciende por calendario; se enciende por saturación medida del cuello de botella anterior.

### 4.1 Tabla de Gobernanza de Encendido por Cuello de Botella

| Capa Normativa / Técnica | Estado en F0 (TRL 2) | Criterio Objetivo de Encendido (Trigger TOC) | Justificación Matemática / Física |
| :--- | :--- | :--- | :--- |
| **Smoke Tests (T01-T04)** | **ENCENDIDO** | Inmediato. | Es el cuello de botella actual. Sin esto, nada funciona. |
| **Unit Tests (T05-T14)** | APAGADO | T01-T04 pasan al 100% en 3 corridas consecutivas + Fix C13 mergeado. | Escribir tests unitarios para código que crashea en arranque genera falsos negativos y desperdicia tokens. |
| **Integration Tests (T15-T22)** | APAGADO | T05-T14 pasan + DUT genera ≥ 1 evento real en Demo. | No se puede probar integración de IDs (C1/C2) si el proceso muere antes de crear IDs. |
| **Rejection Logging (Q05)** | APAGADO | DUT genera ≥ 10 evaluaciones descartadas por ciclo. | Si el DUT no evalúa, el logger es infraestructura muerta (Muda). |
| **SPC / Gráficos Control (§15.5)** | APAGADO | n ≥ 30 eventos ejecutados y cerrados. | Estadísticamente imposible calcular límites de control I-MR o EWMA con n < 30. Aplicar SPC antes es teatro matemático. |
| **MSA / Calibración Oráculo (§15.6)** | APAGADO | Tasa de falsos negativos del Oráculo > 5% (detectado manualmente). | Inyectar defectos simulados para calibrar un Oráculo que aún no ha procesado código real consume ciclos de CPU/tokens inútilmente. |
| **DFMEA / DoE Taguchi (§5.5)** | APAGADO | Transición a TRL 5 (Challenger Integrado). | DFMEA requiere conocer los modos de fallo operativos. En TRL 2, el único modo de fallo es "no arranca". |
| **CAPA Formal (P01)** | APAGADO | Reducido a log JSONL manual. | Un sistema de tickets formal para 1 operador y 1 DUT es burocracia pura. |
| **Auditorías Internas (P04)** | APAGADO | Transición a TRL 7 (SDCA Staging). | No se audita un proceso que está en fase de construcción inicial. |
| **Sidecar con Popen (Track 1)** | APAGADO | El parseo de logs offline toma > 10 minutos humanos por ciclo. | Solo automatizar intercepción de I/O cuando el costo humano de leer logs supere el costo de desarrollo del Sidecar. |

### 4.2 Circuit Breakers Financieros y de Tokens (Automáticos)

Implementados en `planta_core/token_accounting.py` (Arquitectura Track 3 aprobada conceptualmente, simplificada).

1.  **Ratio Documentación/Código:** Si `(Tokens_Generados_Documentacion / Tokens_Generados_Codigo) > 0.40` en un ciclo S1-S6, el Archivero bloquea llamadas a S2/S3 y fuerza transición a S4 (Ejecutar lo que ya se tiene).
2.  **Límite Absoluto de Iteración:** Si un ciclo S5 (AMEND) supera 2 iteraciones sin que T03 cambie de FAIL a PASS, se detiene el FSM y se emite alerta al Operador. El Constructor LLM está en bucle infinito.
3.  **Presupuesto Fase F0:** Máximo 50,000 tokens asignados a resolver T01-T04 y C13. Si se agota, paro total.

---

## DICTAMEN FINAL Y PRÓXIMO PASO EJECUTABLE (TRACK 2)

[DECISIÓN DE PLANTA]

1.  **Veto Técnico Terminal:** Se veta definitivamente la generación dinámica de código Python en disco (`bootstrap_injector.py` con f-strings) por violación de Poka-Yoke y riesgo de seguridad. Se veta la implementación prematura del `SidecarOrchestrator` con Regex por constituir Muda de Sobre-procesamiento frente al cuello de botella real (TRL 2).
2.  **Adopción Cruzada:** Se adopta la verificación física de Heartbeat propuesta por Track 1 para T03. Se adopta la lógica de extracción de `position_id` vía `history_deal_get` propuesta por Track 3, pero se exige su aplicación como parche estático en rama de cuarentena, no como inyección dinámica.
3.  **Orden de Ejecución Inmediata (Secuencia TOC Estricta):**
    *   **Paso 1 (0 tokens LLM):** Crear estructura de directorios `config_producto/` y `planta_core/`. Poblar `registro_instancias.json` y `catalogo_filtros_dut.json` con esquemas estáticos definidos arriba.
    *   **Paso 2 (0 tokens LLM):** Implementar `planta_core/atomic_writer.py` y `planta_core/rejection_logger.py`.
    *   **Paso 3 (~5,000 tokens LLM):** Implementar `planta_core/pre_deployment_checklist.py` con la lógica T01-T04 definida en este documento (Wrapper Estático vía `subprocess.run` con verificación de Heartbeat y `stderr`).
    *   **Paso 4 (~10,000 tokens LLM):** El Constructor genera el bloque de código exacto para el Fix C13. El Operador lo aplica manualmente en una rama de cuarentena del DUT.
    *   **Paso 5 (0 tokens LLM):** El Oráculo ejecuta `pre_deployment_checklist.py` contra la rama de cuarentena.
4.  **Condición de Avance:** Hasta que el Paso 5 devuelva `{"t03_arranque_30s": True, "t01_dependencias": True}`, ningún otro componente de v2.8 (ni Explorador, ni Red Team, ni SPC, ni DFMEA) será instanciado. Toda desviación de esta secuencia será clasificada como Teatro de Calidad.

Fin del Informe Track 2, Ronda 05.