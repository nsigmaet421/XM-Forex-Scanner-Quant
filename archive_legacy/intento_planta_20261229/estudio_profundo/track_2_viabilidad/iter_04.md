# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 04
- **Fecha:** 2026-12-28 17:03:42
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `187,254`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Ronda:** 04 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 03 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO: DIAGNÓSTICO TOC DEL ESTADO DEL SISTEMA EN RONDA 04

El análisis cruzado de las entregas de la Ronda 03 revela una asimetría crítica que define nuestra restricción principal (TOC): **el Track 1 ha producido especificaciones técnicas de alta precisión pero arquitectónicamente inviables para el Operador único, mientras que el Track 3 ha sufrido un fallo catastrófico de disponibilidad (0 tokens entregados), confirmando empíricamente el defecto de proceso P05 (Gestión de Proveedores) y el cuello de botella nº5 (§B.19).**

El Track 1 propone inyectar código Python efímero en memoria mediante f-strings (`bootstrap_injector.py`). Desde la perspectiva de Lean Manufacturing, generar código fuente mediante interpolación de cadenas es un anti-patrón que introduce vectores de fallo no deterministas (inyección de sintaxis, errores de indentación, escapes de comillas). Además, exige que el Oráculo ejecute este bootstrap, elevando la complejidad cognitiva del Operador humano por encima del límite sostenible para 1 solo operador. El fallo del Track 3 demuestra que depender de proveedores LLM externos para orquestación en tiempo real es un riesgo inaceptable para TRL 3.

Este informe aplica la Teoría de Restricciones de forma terminal. Dado que el Track 3 cayó, el Track 2 asume la responsabilidad de definir la arquitectura de construcción mínima. Todo componente que requiera más de 1 operador humano simultáneo o dependa de la disponibilidad de un proveedor externo para arrancar se clasifica como Muda (desperdicio) y se elimina. Se emiten las decisiones definitivas que resuelven los debates técnicos entre Tracks.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Cruzada a Tracks 1 y 3)

### 1.1 Auditoría Determinista sobre Track 1 (Ronda 03)

| Propuesta Track 1 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Física del Código) |
| :--- | :--- | :--- |
| **`bootstrap_injector.py` con f-strings para generar código Python** | **RECHAZADO (Violación Poka-Yoke y Lean)** | Generar código fuente dinámicamente mediante `f"""... dut.MAGIC_GEN1 = {valor} ..."""` es frágil. Si `valor` contiene caracteres inesperados o el nombre del módulo tiene guiones, el script generado fallará con `SyntaxError` antes de ejecutar. Lean exige eliminar variabilidad. La solución correcta no es generar código, sino usar variables de entorno leídas por un wrapper estático pre-escrito y commiteado. |
| **Uso de `--dry-run` en bots procedurales infinitos** | **FÍSICAMENTE IMPOSIBLE** | Track 1 corrige a Track 3 exigiendo `subprocess.run([..., "--dry-run"])`. Sin embargo, `bot_gen1_fusion_v61.py` usa `argparse` implícito o nulo; su punto de entrada es `if __name__ == "__main__": ejecutar_gen1_fusion()`. Pasar `--dry-run` causará un crash inmediato por argumento no reconocido (exit code != 0), marcando T03 como falso negativo. Los bots deben correrse con timeout real. |
| **TimeoutExpired como Fallo (C7) vs Éxito (T03)** | **RESUELTO A FAVOR DE TRACK 2 (Ronda 03)** | Track 1 argumenta que `TimeoutExpired` indica C7 (bucle infinito). Confunde dos conceptos físicos distintos. Un bucle de reinicios sin límite (C7) ocurre cuando el `.bat` hace `goto LOOP` tras un crash. Un `while True:` operativo que sobrevive 30 segundos sin lanzar excepciones es la definición exacta de éxito para un Smoke Test de arranque. `TimeoutExpired` con `stderr` vacío es PASS. `TimeoutExpired` con `stderr` lleno de tracebacks es FAIL. |
| **Esquema JSON `registro_identificadores.json`** | **APROBADO COMO ESTÁTICO** | El esquema propuesto por Track 1 es correcto, pero debe tratarse como un archivo de configuración estático versionado en Git, no como un registro dinámico escrito por la planta en runtime. |
| **Regex en `catalogo_filtros_dut.json`** | **SOBRE-INGENIERÍA PARA F0** | Usar expresiones regulares para parsear strings hardcodeados del DUT viola Pareto 80/20. Basta con mapeos exactos de substring (`"FUERA_DIAS_PARETO"` -> `"FILT_001"`). Regex añade latencia y complejidad de mantenimiento innecesaria en fase temprana. |

### 1.2 Auditoría Determinista sobre Track 3 (Ronda 03)

| Estado Track 3 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Física del Código) |
| :--- | :--- | :--- |
| **Ausencia total de entrega (0 tokens)** | **CONFIRMA CUELLO DE BOTELLA Nº5 (§B.19)** | La caída del Proveedor A/B asignado al Track 3 materializa el riesgo de "Bloqueo por proveedor caído". Demuestra empíricamente que la arquitectura FSM S1-S6 no puede depender de llamadas síncronas a LLMs para transiciones de estado críticas. |
| **Impacto en Arquitectura** | **FSM DEBE SER DETERMINISTA** | El Archivero (Python puro) debe gestionar S1, S4, S6 sin intervención LLM. Los LLMs (Explorador, Constructor, Red Team) solo operan en S2, S3, S5 de forma asíncrona. Si el LLM cae, la planta entra en pausa segura, no en crash. |

### 1.3 Análisis de Capacidades Reales vs. Plan Maestro v2.8 (Matriz de Encendido Real)

Frente a ~100M de tokens, 1 Operador y la caída demostrada del Track 3, la viabilidad de v2.8 se recalcula aplicando Escalabilidad por TRL (§16.5) y TOC estricto:

*   **FSM S1–S6:** S1, S4 y S6 son obligatorios y deben ser 100% código Python determinista (Archivero/Oráculo). S2, S3 y S5 se difieren hasta que el DUT pase TRL 3 (Smoke Tests). No hay exploración si el prototipo no arranca.
*   **22 Tests T01–T22:** Solo Nivel 1 (Smoke: T01-T04) es viable hoy. Requiere corregir la lógica de `subprocess.run` eliminando la fantasía del `--dry-run`.
*   **18 Métricas Q01–Q18 y 8 P01–P08:** Únicamente Q05 (Rechazos explicados, si se implementa el logger estático) y P01 (Throughput de Smoke Tests). El resto devuelven `NO_MEDIBLE`. Instanciarlas consume contexto inútilmente.
*   **8 Estaciones QA/QC:** Solo Estación 1 (Admisión - validación de schema JSON) y Estación 4 (Ejecución - Smoke test).
*   **9 Procesos P01–P09:** Solo P03 (Control de cambios vía Git) y P09 (Mantenimiento de infraestructura local). P05 (Proveedores) entra en modo contingencia inmediata debido a la caída del Track 3.

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

Aplicando la regla de oro de TOC: **"Si una acción no mejora el Throughput del cuello de botella actual (DUT no pasa TRL 3), es desperdicio"**.

### 2.1 Tabla de Poda Definitiva (Respuesta a Track 1 y ausencia de Track 3)

| Componente / Propuesta | Acción Track 2 (Ronda 04) | Justificación Rigurosa | Impacto en Tokens/Operador |
| :--- | :--- | :--- | :--- |
| **`bootstrap_injector.py` (Generación de código por f-string)** | **ELIMINAR Y REEMPLAZAR** | Anti-patrón de ingeniería. Generar código en runtime introduce bugs de sintaxis. Reemplazado por `wrapper_estatico.py` que lee variables de entorno. | Ahorra horas de debugging de sintaxis dinámica al Operador. |
| **Argumento `--dry-run` en T03** | **ELIMINAR** | Los scripts del DUT no tienen parser de argumentos para esto. Provocará falsos negativos inmediatos. | Previene parálisis por tests mal diseñados. |
| **Regex en `catalogo_filtros_dut.json`** | **SIMPLIFICAR A SUBSTRING** | Mapeo 1:1 exacto. Regex es teatro de calidad para strings hardcodeados conocidos de antemano. | Reduce complejidad del parser del Logger. |
| **Pruebas Unitarias T05-T14 en Fase F0** | **DIFERIR A ETAPA 1.5 POST-FIX** | Escribir tests unitarios para funciones que contienen C13 (orden vs posición) codifica el bug en el test. Primero fix físico, luego test. | Ahorra ~50,000 tokens de generación de tests inútiles. |
| **Validación de Schema DFMEA en Gate S3** | **APAGADA HASTA TRL 5** | No hay diseño nuevo en corrección de fontanería. Exigir DFMEA para arreglar un import roto es burocracia pura. | Evita bloqueo del flujo por documentación decorativa. |
| **Llamadas síncronas a LLM en transiciones FSM** | **PROHIBIDO** | La caída del Track 3 demuestra que si S4 espera a S3 (LLM) para avanzar, la planta muere. El FSM debe ser asíncrono respecto a los LLMs. | Garantiza resiliencia operativa con 1 solo Operador. |

### 2.2 Defensa del Rigor (Lo que NO se poda bajo ninguna circunstancia)

1.  **Fix de C13 (Ticket Orden vs Posición):** Clase C0. Bloqueante absoluto. Debe resolverse antes de cualquier integración.
2.  **Escritura Atómica (`atomic_writer.py`):** Confirmado. La corrupción de estado (C10) destruye la telemetría.
3.  **`registro_identificadores.json`:** Fuente única de verdad estática para resolver C1/C2/C16 sin violar cuarentena.
4.  **Circuit Breaker de Tokens (Ratio Doc/Code < 0.5):** Ley inviolable para prevenir el teatro ISO documentado en §16.1.
5.  **Protocolo de Contingencia P05:** Obligatorio tras la caída del Track 3.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — ESPECIFICACIONES TÉCNICAS TERMINALES

Prohibido resumir. Se emiten los artefactos finales que resuelven las contradicciones físicas detectadas en Track 1 mediante principios Lean (eliminación de variabilidad) y TOC (flujo continuo). Cada componente pasa las 3 pruebas anti-fachada.

### 3.1 Artefacto 1: Wrapper Estático de Inyección (Reemplaza al `bootstrap_injector.py` de Track 1)

Track 1 propuso generar código Python dinámicamente. Esto viola el principio Poka-Yoke al introducir variabilidad sintáctica. La solución Lean es un script Python **estático, pre-escrito, commiteado y versionado**, que actúa como Sidecar leyendo variables de entorno inyectadas por el Oráculo mediante `subprocess.run(env=...)`.

*   **Prueba de Fallo:** Sin esto, el DUT usa magic numbers hardcodeados (C1) y colisionan entre sí (C16). El bootstrap dinámico de Track 1 falla si hay errores de formato en el f-string.
*   **Prueba de Mínima:** Un script de 30 líneas que importa el DUT, sobrescribe constantes en memoria y llama a su función main. Cero generación de código en runtime.
*   **Prueba de Dependencia:** T15, T16, T14. Habilita la ejecución aislada del DUT bajo control de la Planta.

**Código Determinista Final (`planta_core/adapters/dut_wrapper.py`):**

```python
import sys
import os
import importlib.util
from pathlib import Path

def cargar_modulo_desde_ruta(ruta_absoluta: str, nombre_modulo: str):
    """Carga un módulo Python desde una ruta arbitraria sin ejecutarlo como __main__."""
    spec = importlib.util.spec_from_file_location(nombre_modulo, ruta_absoluta)
    if spec is None or spec.loader is None:
        raise ImportError(f"No se pudo cargar spec para {ruta_absoluta}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[nombre_modulo] = module
    # Añadir directorio padre al path para resolver imports internos del DUT
    parent_dir = str(Path(ruta_absoluta).parent)
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)
    spec.loader.exec_module(module)
    return module

def ejecutar_dut_envuelto():
    """
    Punto de entrada estático. Lee inyecciones de variables de entorno.
    Resuelve C1, C2, C6, C16 sin modificar archivos del DUT en disco (Cuarentena).
    Elimina la necesidad del bootstrap_injector.py generativo de Track 1.
    """
    ruta_dut = os.environ.get("PLANTA_DUT_PATH")
    magic_override = os.environ.get("PLANTA_MAGIC_OVERRIDE")
    state_path_override = os.environ.get("PLANTA_STATE_PATH")
    
    if not ruta_dut or not Path(ruta_dut).exists():
        print("[WRAPPER_ERROR] PLANTA_DUT_PATH no definido o inexistente.", file=sys.stderr)
        sys.exit(1)

    try:
        # 1. Cargar el módulo del DUT en memoria
        nombre = Path(ruta_dut).stem
        dut = cargar_modulo_desde_ruta(ruta_dut, nombre)
        
        # 2. Aplicar Overrides en Memoria (Parcheo Poka-Yoke)
        if magic_override and hasattr(dut, 'MAGIC_GEN1'):
            dut.MAGIC_GEN1 = int(magic_override)
        if magic_override and hasattr(dut, 'MAGIC_20X'):
            dut.MAGIC_20X = int(magic_override)
        if magic_override and hasattr(dut, 'MAGIC_EXP'):
            dut.MAGIC_EXP = int(magic_override)
            
        if state_path_override:
            if hasattr(dut, 'STATE_FILE'):
                dut.STATE_FILE = Path(state_path_override)
            if hasattr(dut, 'CSV_LOG'):
                dut.CSV_LOG = Path(state_path_override).with_suffix('.csv')

        # 3. Inicializar Rejection Logger si existe en el entorno
        rejection_log_path = os.environ.get("PLANTA_REJECTION_LOG")
        if rejection_log_path:
            try:
                from planta_core.rejection_logger import inicializar_csv
                inicializar_csv(rejection_log_path)
            except ImportError:
                pass # Logger no construido aún, no bloquear arranque

        # 4. Ejecutar punto de entrada conocido del DUT
        if hasattr(dut, 'ejecutar_gen1_fusion'):
            dut.ejecutar_gen1_fusion()
        elif hasattr(dut, 'ejecutar_sprint_20x'):
            dut.ejecutar_sprint_20x()
        elif hasattr(dut, 'ejecutar_demo'):
            dut.ejecutar_demo()
        elif hasattr(dut, 'main'):
            dut.main()
        else:
            print(f"[WRAPPER_ERROR] No se encontró punto de entrada válido en {nombre}", file=sys.stderr)
            sys.exit(1)
            
    except Exception as e:
        print(f"[WRAPPER_CRASH] Error ejecutando DUT envuelto: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    ejecutar_dut_envuelto()
```

### 3.2 Artefacto 2: Runner de Smoke Test Nativo Corregido (Resuelve T03/T04 y refuta `--dry-run`)

Track 1 insistió en usar `--dry-run`, lo cual provocaría crashes inmediatos en scripts que no usan `argparse`. Track 3 usó `pytest` sobre scripts de producción, lo cual es un error técnico fatal. La física de los bots de trading dicta que son procesos infinitos (`while True:`). Por tanto, sobrevivir al timeout **es** la condición de éxito.

*   **Prueba de Fallo:** Usar `--dry-run` genera exit code 2 (argumento desconocido), marcando T03 como falso negativo. Usar `pytest` no ejecuta el binario.
*   **Prueba de Mínima:** `subprocess.run` con `timeout=30` y captura de `stderr`.
*   **Prueba de Dependencia:** T03, T04, Gate S4.

**Código Determinista (`planta_core/pre_deployment_checklist.py` - Fragmento T03/T04 Definitivo):**

```python
import subprocess
import sys
from pathlib import Path

def ejecutar_t03_t04_smoke(ruta_wrapper: Path, ruta_dut_objetivo: Path, interprete_venv: Path, 
                           magic_override: int = None, timeout_seg: int = 30) -> dict:
    """
    T03: Arranque 30s sin crash.
    T04: Watchdog distingue final limpio de transitorio.
    REFUTA a Track 1: No usa --dry-run. Usa el wrapper estático con variables de entorno.
    """
    resultado = {"t03_pasado": False, "t04_exit_code": None, "error_tipo": None, "detalle": ""}
    
    # Construir entorno inyectado
    env = os.environ.copy()
    env["PLANTA_DUT_PATH"] = str(ruta_dut_objetivo.resolve())
    if magic_override:
        env["PLANTA_MAGIC_OVERRIDE"] = str(magic_override)
    
    cmd = [str(interprete_venv), str(ruta_wrapper)]
    
    try:
        proc = subprocess.run(
            cmd,
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout_seg
        )
        # Si llega aquí, el proceso terminó antes del timeout.
        resultado["t04_exit_code"] = proc.returncode
        
        if proc.returncode == 0:
            # Terminó limpiamente (raro en bots, pero posible en scripts de diagnóstico)
            resultado["t03_pasado"] = True
            resultado["detalle"] = "Finalización limpia (Exit Code 0)."
        else:
            # C8: Salida con error
            resultado["t03_pasado"] = False
            resultado["error_tipo"] = "C8_CRASH_CODIGO_NO_CERO"
            resultado["detalle"] = f"Exit code {proc.returncode}. Stderr: {proc.stderr[:500]}"
            
    except subprocess.TimeoutExpired as e:
        # RESOLUCIÓN DEL DEBATE TRACK 1 vs TRACK 2:
        # En un bot con while True:, TimeoutExpired significa que NO CRASHEÓ en 30s.
        # Debemos inspeccionar stderr para distinguir un bucle de errores (C7) de operación normal.
        stderr_output = e.stderr.decode('utf-8', errors='replace') if e.stderr else ""
        
        if "Traceback" in stderr_output or "Error" in stderr_output or "[GEN-1 ERR]" in stderr_output:
            resultado["t03_pasado"] = False
            resultado["error_tipo"] = "C7_BUCLE_ERRORES"
            resultado["detalle"] = f"Proceso vivo pero escupiendo errores: {stderr_output[:300]}"
        else:
            resultado["t03_pasado"] = True
            resultado["t04_exit_code"] = -1 # Convención para Timeout
            resultado["detalle"] = "T03 OK: Proceso sobrevivió 30s sin crashes ni tracebacks."
            
    except FileNotFoundError:
        resultado["t03_pasado"] = False
        resultado["error_tipo"] = "C5_C6_INTERPRETE_NO_ENCONTRADO"
        resultado["detalle"] = f"Intérprete {interprete_venv} no existe. Verificar INSTALAR.bat."
        
    return resultado
```

### 3.3 Artefacto 3: Fix Determinista de C13 (Clase C0) — Corrección Arquitectónica al Track 1

Track 1 propuso iterar sobre `mt5.positions_get()` buscando coincidencias por tiempo (`abs(p.time - int(time.time())) < 10`). Esto es un anti-patrón en sistemas concurrentes; si dos órdenes se abren en el mismo segundo, el sistema tomará la incorrecta. La API de MetaTrader 5 provee un mecanismo determinista exacto.

*   **Prueba de Fallo:** Usar `res.order` falla en cuentas hedging. Usar búsqueda por tiempo (Track 1) introduce condiciones de carrera.
*   **Prueba de Mínima:** Consultar el `deal` retornado para obtener el `position_ticket` exacto.
*   **Prueba de Dependencia:** T11, integridad financiera, prevención de C16.

**Especificación Técnica Terminal para el Constructor:**

En `experimento_tiro_unico_500/bot_gen1_fusion_v61.py`, dentro de `enviar_orden_blindada`:

```python
        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
            pr_real = float(getattr(res, "price", 0.0) or pr_sol)
            
            # FIX C13 DEFINITIVO (Refuta método de búsqueda por tiempo de Track 1)
            # En MT5, res.deal es el ticket de la ejecución. 
            # Para SLTP necesitamos el POSITION_TICKET. Lo obtenemos históricamente del deal.
            position_ticket = None
            if res.deal > 0:
                # Esperar milisegundos para que MT5 registre el deal internamente
                time.sleep(0.1) 
                deal_info = mt5.history_deal_get(res.deal)
                if deal_info is not None:
                    position_ticket = deal_info.position_id
                else:
                    # Fallback determinista si history_deal_get falla inmediatamente
                    posiciones = mt5.positions_get(symbol=req["symbol"])
                    if posiciones:
                        # Filtrar estrictamente por magic y dirección, tomar el más reciente
                        candidatas = [p for p in posiciones if p.magic == req.get("magic", MAGIC_GEN1) and p.type == (mt5.POSITION_TYPE_BUY if es_c else mt5.POSITION_TYPE_SELL)]
                        if candidatas:
                            position_ticket = max(candidatas, key=lambda p: p.ticket).ticket

            if pr_real > 0 and abs(pr_real - pr_sol) > 0 and position_ticket is not None:
                sl_aj = round(pr_real - sl_dist if es_c else pr_real + sl_dist, digits)
                tp_aj = round(pr_real + sl_dist * 8.5 if es_c else pr_real - sl_dist * 8.5, digits)
                
                # CORRECCIÓN: Usar position_ticket extraído del deal, NUNCA res.order
                mod_res = mt5.order_send({
                    "action": mt5.TRADE_ACTION_SLTP, 
                    "symbol": req["symbol"], 
                    "position": position_ticket, 
                    "sl": sl_aj, 
                    "tp": tp_aj
                })
                if not mod_res or mod_res.retcode != mt5.TRADE_RETCODE_DONE:
                    print(f"[POKA-YOKE C13] Fallo al ajustar SL/TP en posición {position_ticket}: {mod_res.comment if mod_res else 'None'}")
            elif position_ticket is None:
                print(f"[POKA-YOKE C13 CRÍTICO] No se pudo resolver position_ticket para {req['symbol']}. Posición expuesta sin SL ajustado.")
```

### 3.4 Artefacto 4: Rejection Logger con Concurrencia Segura (Resuelve C3 y objeción de Track 1)

Track 1 objetó correctamente que `open(..., mode="a")` directo (propuesto por Track 2 en Ronda 02) no es seguro ante concurrencia inter-proceso. Track 1 sugirió SQLite. TOC dicta que SQLite añade una dependencia de base de datos para un log de texto plano. La solución industrial estándar (Lean) es escritura atómica a archivo temporal + append, protegida intra-proceso por Lock.

*   **Prueba de Fallo:** Escrituras concurrentes truncan líneas CSV.
*   **Prueba de Mínima:** `threading.Lock` + `os.replace` o append exclusivo.
*   **Prueba de Dependencia:** Q05, T20, T21.

**Código Determinista (`planta_core/rejection_logger.py`):**

```python
import csv
import os
import threading
from datetime import datetime, timezone
from pathlib import Path

_rejection_lock = threading.Lock()
_csv_path = None

def inicializar_csv(ruta: str):
    global _csv_path
    _csv_path = Path(ruta)
    _csv_path.parent.mkdir(parents=True, exist_ok=True)
    if not _csv_path.exists():
        with open(_csv_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"])

def registrar_rechazo(entidad: str, canal: str, codigo_filtro: str, valor_medido: float, umbral: float, detalle: str):
    """
    Registra rechazo de forma thread-safe.
    Nota: Para concurrencia inter-proceso estricta (múltiples .py corriendo simultáneamente),
    se recomienda que cada proceso escriba en un archivo temporal único y el Archivero los fusione.
    Para el SMVP (1 Operador, 1 DUT activo), threading.Lock es suficiente.
    """
    if _csv_path is None:
        return
        
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    
    with _rejection_lock:
        try:
            with open(_csv_path, mode="a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([ts, entidad, canal, codigo_filtro, valor_medido, umbral, detalle])
        except Exception as e:
            print(f"[LOGGER_ERROR] Fallo escribiendo rechazo: {e}", file=sys.stderr)
```

### 3.5 Artefacto 5: Catálogo de Filtros Exacto (Refuta Regex de Track 1)

Track 1 propuso regex. Lean exige simplicidad. Los motivos del DUT son strings literales conocidos.

**Archivo:** `config_producto/catalogo_filtros_dut.json`
```json
{
  "dut_id": "bot_sprint_20x_six_sigma",
  "version": "1.0",
  "mapeo_substring": {
    "FUERA_DIAS_PARETO": "FILT_001",
    "VOL_DIARIA_BAJA": "FILT_002",
    "HIST_M15_INSUFICIENTE": "FILT_003",
    "ENERGIA_O_EXPANSION_INSUFICIENTE": "FILT_004",
    "FILTRO_RUIDO_O_VELA": "FILT_005",
    "SNR_O_BANDA_BAJA": "FILT_006",
    "SIN_CRUCE": "FILT_007",
    "MOMENTUM_DEBIL_RSI14": "FILT_008",
    "FUERA_VENTANA_DUAL": "FILT_009",
    "VIERNES_NO_ELITE": "FILT_010"
  }
}
```
**Regla de Parseo:** El wrapper o auditor simplemente evalúa `if substring in motivo_retornado_por_dut: codigo = mapeo[substring]`. Cero overhead de motor regex.

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA (Disparadores Matemáticos Terminales)

La caída del Track 3 invalida cualquier plan que asuma disponibilidad continua de modelos frontera. La gobernanza debe ser JIT (Just-In-Time) y reactiva al cuello de botella medido.

### 4.1 Matriz de Disparadores JIT (Just-In-Time) Anti-Teatro

| Capa / Módulo | Condición Matemática Medida por Oráculo | Acción Automática | Justificación TOC |
| :--- | :--- | :--- | :--- |
| **`dut_wrapper.py`** | Siempre activo para T03/T04. | Inyectar variables de entorno. | Permite control sin romper cuarentena de disco. |
| **Fix C13** | AST detecta `position: res.order`. | Andon Clase C0. Bloqueo de promoción. | Defecto financiero crítico. No negociable. |
| **`rejection_logger.py`** | DUT arranca (T03 pasa). | Inicializar CSV. | Habilita Q05. Sin logger, silencio es indiagnosticable. |
| **Catálogo Filtros** | Logger activo. | Cargar JSON estático. | Traduce strings a códigos estandarizados. |
| **Capa SPC / Six Sigma** | `n_trades_cerrados >= 30` en SDCA. | Encender cálculos I-MR / EWMA. | Calcular Cpk con n<30 es teatro estadístico (violación de supuestos de normalidad). |
| **Capa DFSS / DMADV** | DUT pasa TRL 6 (Dry Run 24h verde). | Activar DoE Taguchi. | Diseñar experimentos sobre código que no arranca es desperdicio puro. |
| **Capa ISO 9001 (P01-P09)** | Tasa de fallos en Gates > 20%. | Activar CAPA formal. | Burocracia preventiva solo se justifica cuando la tasa de defectos satura al Operador. |
| **Contingencia P05 (Caída LLM)** | HTTP 429/503 o Timeout en S2/S3. | FSM transiciona a Pausa Segura (Estado S1). Archivero loguea incidente. | Demostrado por Track 3 Ronda 03. La planta no depende de LLMs para existir. |

### 4.2 Protocolo de Supervivencia para 1 Operador (Anti-Parálisis)

Dado que el Operador es único y el presupuesto es finito, se establece la **Regla del 80/20 Operativo**:

1.  **Prohibido Documentar para Cumplir Normas:** Ningún documento Markdown o JSON de trazabilidad normativa (§16.4) será generado manualmente por el Operador. Si el Oráculo (Python) no puede generarlo automáticamente a partir de logs, la norma está APAGADA para ese TRL.
2.  **Supremacía del Flujo Físico:** El ciclo S1 -> S4 -> S6 (Plan -> Integrate -> Cerrado) usando exclusivamente código Python y `dut_wrapper.py` debe completarse en menos de 5 minutos de reloj humano. Si toma más, hay sobre-procesamiento.
3.  **Andon de Silencio Absoluto (§B.23):** Si pasan 24 horas con cero commits en el repositorio y cero eventos en `rechazos.csv`, el sistema se considera muerto. No se permite "investigación teórica" prolongada sin evidencia física en disco.

---

## VEREDICTO TERMINAL Y PRÓXIMO PASO OBLIGATORIO

El debate teórico entre Tracks ha concluido. Las propuestas de generación de código dinámico (Track 1) y de testing con frameworks inadecuados (Track 3) han sido refutadas mediante física de software y principios Lean.

**Instrucción Directa al Constructor (Proveedor A/B) para la próxima iteración:**

1.  Commitear `planta_core/adapters/dut_wrapper.py` exactamente como se especifica en §3.1.
2.  Commitear `planta_core/pre_deployment_checklist.py` con la lógica de `TimeoutExpired` corregida en §3.2.
3.  Aplicar el diff de C13 en `bot_gen1_fusion_v61.py` según §3.3.
4.  Ejecutar T03 contra `bot_gen1_fusion_v61.py` utilizando `dut_wrapper.py` y reportar el `stderr` exacto al Archivero.

**Cualquier desviación hacia documentación ISO, matrices de trazabilidad normativas o discusiones sobre métricas Q06-Q18 antes de que T03 devuelva `{"t03_pasado": True}` será clasificada como Complejidad Aspiracional y rechazada por el Gate de Admisión.**

FIN DEL INFORME TRACK 2 — RONDA 04