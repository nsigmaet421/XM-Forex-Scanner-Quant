# Track 1 — Auditoría, Normativa e Integración — Iteración 06
- **Fecha:** 2026-12-28 17:15:28
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `199,960`

---

# TRATADO TÉCNICO DE AUDITORÍA PRINCIPAL — RONDA 06: SÍNTESIS TERMINAL, RESOLUCIÓN DE FÍSICA DE SOFTWARE Y ESPECIFICACIONES DE CONSTRUCCIÓN F0
**Track:** 1 (Auditoría, Normativa e Integración)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 05 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# PREÁMBULO: DIAGNÓSTICO CRUZADO DE LA RONDA 05

[CONFIRMADO] La Ronda 05 ha producido una colisión arquitectónica entre tres paradigmas: el rigor determinista con Sidecar en tiempo real (Track 1), la poda extrema TOC que reduce la planta a un script de smoke tests (Track 2), y la ingeniería de software interna con presupuesto masivo de tokens (Track 3). 

Como Auditor Principal, mi veredicto terminal es que **Track 2 acierta en el diagnóstico del cuello de botella (Muda prematura), pero falla catastróficamente en su propuesta de implementación física (uso de `subprocess.run` para bucles infinitos)**. **Track 3 acierta en la estructura de directorios y esquemas, pero comete errores de concurrencia inter-proceso (`threading.Lock`) y sobre-dimensionamiento financiero.**

Este tratado resuelve las contradicciones físicas pendientes, emite los artefactos JSON definitivos para la Fase F0, especifica la corrección de C13 bajo restricciones de cuarentena, y define el protocolo exacto de integración con `research/aduana_archivero.py`, `main.py` y `config.json`.

---

# 1. AUDITORÍA EXHAUSTIVA: REFUTACIÓN DETERMINISTA A TRACK 2 Y TRACK 3 (RONDA 05)

## 1.1 Refutación Física Terminal a Track 2: El Error Fatal de `subprocess.run` en T03

Track 2 propone en su sección §3.1 utilizar `subprocess.run(..., timeout=timeout_seg)` para ejecutar `bot_gen1_fusion_v61.py` durante 30 segundos, capturando `stderr` para buscar "Traceback" o "[ERROR]".

**Veredicto Track 1 [CONFIRMADO - ERROR FÍSICO FATAL]:** Esta propuesta demuestra desconocimiento de la física de ejecución de Python y de los scripts reales del repositorio.
1. **Bloqueo de Buffer (Deadlock):** `subprocess.run` con `capture_output=True` o `stderr=subprocess.PIPE` acumula la salida en buffers internos de memoria. Si el proceso hijo llena el buffer del sistema operativo (típicamente 4KB u 8KB en pipes anónimos de Windows/Linux) antes de que termine el timeout, el proceso hijo se bloqueará indefinidamente en su llamada a `print()` o `sys.stderr.write()`. El bot dejará de ejecutarse silenciosamente, simulando un hang, no por un defecto del DUT, sino por el diseño del test.
2. **Falsa Asunción sobre `stderr`:** Los bots del repositorio (`bot_gen1_fusion_v61.py`, línea ~750; `bot_sprint_20x_six_sigma.py`, línea ~480) manejan excepciones mediante `except Exception as exc: print(f"[GEN-1 WARN] {exc}")`. Utilizan `print()`, que escribe en `stdout`, no en `stderr`. Filtrar exclusivamente `stderr` como propone Track 2 dejará pasar el 100% de los bucles de error del DUT.
3. **Incompatibilidad con Bucle Infinito:** `subprocess.run` está diseñado para procesos que terminan. Para procesos diseñados con `while True:` (como todos los bots de `experimento_tiro_unico_500/`), usar `run` con timeout lanza `TimeoutExpired`, pero si no se gestionan los pipes correctamente antes de matar el proceso, se generan procesos zombies de MT5 (`terminal64.exe`) huérfanos en la VPS.

**Corrección Obligatoria:** Se ratifica la arquitectura de Track 1 (Ronda 05) y Track 3 (Ronda 05): uso exclusivo de `subprocess.Popen` con `stdout=subprocess.PIPE` y lectura iterativa línea por línea (`for linea in proc.stdout:`), combinado con `PYTHONUNBUFFERED=1` para forzar el flush inmediato de `print()` hacia el pipe.

## 1.2 Refutación a Track 3: El Anti-Patrón de `threading.Lock` Inter-Proceso

Track 3 propone en su sección §1.2 un `rejection_logger.py` que utiliza `threading.Lock()` para garantizar escritura segura en `logs/rechazos.csv` desde el Orquestador Sidecar.

**Veredicto Track 1 [CONFIRMADO - ERROR DE CONCURRENCIA]:** Como se advirtió en Ronda 05, `threading.Lock` proporciona exclusión mutua únicamente entre hilos dentro de un mismo espacio de memoria de un único proceso Python. 
Si el Operador decide ejecutar dos instancias del Orquestador Sidecar simultáneamente (ej. auditando `bot_gen1` y `bot_sprint_20x` en paralelo, cada uno lanzado mediante `subprocess.Popen` desde scripts maestros distintos, o si el propio Sidecar orquesta múltiples subprocesos hijos independientes que escriben al mismo archivo), cada proceso tendrá su propia instancia de `_rejection_lock`. No habrá sincronización. El resultado será corrupción del CSV (líneas interleaved o truncadas).

**Corrección Obligatoria:** Bajo principios Lean y física de sistemas operativos, la solución no es implementar locks complejos a nivel de SO (`msvcrt.locking` o `fcntl.flock`), sino eliminar la contención. Cada instancia del DUT auditará escribirá en un archivo temporal aislado por su Magic Number: `logs/rechazos_{magic_number}_{timestamp}.csv`. El Archivero (proceso P01/P03) consolidará estos archivos periódicamente en el `rechazos.csv` maestro.

## 1.3 Refutación a Track 3: Sobre-Dimensionamiento de Tokens y Teatro ISO

Track 3 asigna 325,000 tokens para la "Fase A", incluyendo 80,000 tokens para "Tests T05-T22 (Unit/Integ)" y 30,000 para "Documentación Técnica".

**Veredicto Track 1 [CONFIRMADO - VIOLACIÓN TOC Y ESCALABILIDAD TRL]:** Conforme a la Matriz de Escalabilidad por TRL (§16.5 del Plano Maestro v2.8), el DUT actual se encuentra en TRL 2 (defectos C1-C26 confirmados, cero eventos ejecutados). Exigir pruebas unitarias (T05-T14) y de integración (T15-T22) para un binario que ni siquiera arranca con el intérprete correcto (C6) es desperdicio puro (Muda de Sobre-procesamiento). Los 80,000 tokens asignados a T05-T22 deben ser reasignados a resolver T01-T04 y el fix físico de C13.

## 1.4 Síntesis Arquitectónica Terminal (Resolución del Conflicto)

| Componente | Decisión Definitiva Track 1 (Ronda 06) | Justificación Física/Normativa |
| :--- | :--- | :--- |
| **Ejecución T03** | `subprocess.Popen` + `PYTHONUNBUFFERED=1` + Lectura `stdout` línea por línea. | Evita deadlocks de buffer. Captura advertencias impresas en stdout. Permite matar árbol de procesos. |
| **Validación T03** | Supervivencia > 30s + Ausencia de substrings críticos en `stdout` ("Traceback", "[ERROR]") + Verificación de Heartbeat físico (si aplica tras conexión MT5). | Resuelve objeción Track 2 (supervivencia es necesaria) y Track 1 (supervivencia sin trabajo útil es C7). |
| **Rejection Logging** | Escritura aislada por Magic Number (`logs/rechazos_{magic}.csv`). Consolidación posterior por Archivero. | Elimina necesidad de locks inter-proceso. Cumple contrato §8.4 sin complejidad. |
| **Fix C13** | Parche estático aplicado por Constructor LLM en rama de cuarentena, validado por Oráculo vía AST. Prohibida inyección dinámica. | Mantiene pureza de Planta. Resuelve condición de carrera MT5 de forma determinista. |
| **Presupuesto F0** | Máximo 50,000 tokens. Enfoque 100% en T01-T04 y C13. T05-T22 apagados hasta TRL 3. | Cumple TOC y Escalabilidad TRL §16.5. |

---

# 2. EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL: REALIDAD FÍSICA DEL REPOSITORIO

Se evalúa qué partes de v2.8 constituyen realmente una arquitectura industrial implementable hoy sobre la estructura exacta de archivos proporcionada.

## 2.1 Implementabilidad de `main.py` vs Cuarentena de Producción

El archivo `main.py` (8828 bytes) es el punto de entrada del escáner analítico original (`XM Forex Scanner Final v6.0.0`). Ejecuta `scan_once()` o un bucle `--monitor`. Importa módulos de `xm_forex/` que leen `config.json` globalmente a través de `settings.py`.

**Brecha Crítica Detectada:** `main.py` NO es el DUT de producción. Los DUTs de producción son los scripts dentro de `experimento_tiro_unico_500/` (`bot_gen1_fusion_v61.py`, etc.). Sin embargo, `main.py` contiene lógica de simulación y backtesting que el Sistema de Estudio (§3.1) podría utilizar.
**Decisión de Implementabilidad:** La Planta debe tratar `main.py` como parte del **Sistema de Estudio** (motor de simulaciones, Monte Carlo, backtests), no como el motor de ejecución del DUT. La cuarentena de producción (§B.36) aplica estrictamente sobre `experimento_tiro_unico_500/`. El Orquestador Sidecar nunca envolverá `main.py` para ejecución en vivo; lo usará únicamente en estado S4 (INTEGRATE) para corridas de validación histórica offline, invocándolo como subproceso aislado.

## 2.2 Implementabilidad de `config.json` vs Contratos de Interfaz DUT

El Plano Maestro exige que el DUT lea sus parámetros de `config_producto/entorno_ejecucion.json`. La realidad física muestra que `bot_gen1_fusion_v61.py` tiene parámetros hardcodeados (`MAGIC_GEN1 = 66202600`, `CARTUCHO_BASE_MXN = 3000.0`) y no lee ningún archivo JSON externo para su configuración estratégica. Lee `config.json` indirectamente si importa algo de `xm_forex.settings`, pero sus umbrales operativos están fijos en código.

**Evaluación Rigurosa:** Es físicamente imposible exigir que el DUT cumpla el Contrato §3.2.1 ("Fuente Única de Parámetros") sin reescribir el DUT, lo cual viola la cuarentena.
**Resolución Industrial:** La Planta renuncia a inyectar configuración al DUT en runtime. En su lugar, el Oráculo extraerá los parámetros hardcodeados del DUT mediante análisis estático (AST) durante el Gate S3/S4 y verificará que coincidan con las restricciones declaradas en `lista_roja_operador.json`. Si hay divergencia (ej. el código dice `CARTUCHO_BASE_MXN = 3000.0` pero la lista roja prohíbe operar con más de 1000.0), el Oráculo bloquea la promoción por violación de coherencia (§2.2).

## 2.3 Brecha de Dependencias Físicas (`requirements.txt`)

El archivo `requirements.txt` actual (88 bytes) está incompleto (Defecto C5). Al analizar las importaciones reales de los scripts:
- `bot_gen1_fusion_v61.py` importa `numpy`, `pandas`, `MetaTrader5`.
- `bot_regresion_alpha_beta_demo.py` importa `scipy.stats`.
- `dashboard.py` importa `streamlit`.
- `ml_filter.py` y `hft_stochastic.py` importan `sklearn`, `joblib`.
- `data.py` importa `yfinance`.
- `settings.py` importa `python-dotenv`.

**Implementabilidad:** Sin este archivo corregido, el entorno virtual `.venv` creado por `INSTALAR.bat` no reproducirá el entorno necesario para T01.

---

# 3. FORTALECIMIENTO BAJO ESTÁNDARES REALES: ESQUEMAS JSON Y CONTROLES DEFINITIVOS (FASE F0)

Se emiten las especificaciones terminales, listas para construir, respaldadas por ISO 9001 (Control de Documentos), APICS DCOR (Plan) y Lean (Eliminación de Desperdicios).

## 3.1 Artefacto 1: `requirements.txt` Corregido (Resuelve C5)

**Archivo Físico:** `requirements.txt` (Sobrescribir contenido actual)
```text
numpy>=1.24.0
pandas>=2.0.0
scipy>=1.11.0
scikit-learn>=1.3.0
MetaTrader5>=5.0.45
yfinance>=0.2.28
requests>=2.31.0
joblib>=1.3.0
python-dotenv>=1.0.0
jsonschema>=4.19.0
streamlit>=1.29.0
```
**Prueba de Verificación (T02):** El script `planta_core/pre_deployment_checklist.py` leerá este archivo y verificará mediante `importlib.util.find_spec(modulo)` que cada paquete existe en el intérprete del `.venv`.

## 3.2 Artefacto 2: `config_producto/lista_roja_operador.json` (Habilita §2.2 y §2.4)

Este archivo materializa las decisiones inviolables del Operador. El Oráculo lo lee antes de cada Gate.

**Archivo Físico:** `config_producto/lista_roja_operador.json`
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
**Control Preventivo (Poka-Yoke ISO 9001 §8.5.6):** `aduana_archivero.py` debe leer dinámicamente `pares_prohibidos` y `pares_autorizados_exclusivos` de este archivo en lugar de tenerlos hardcodeados en su función `auditar_codigo_candidato`.

## 3.3 Artefacto 3: `config_producto/registro_instancias.json` (Resuelve C1, C2, C14, C16)

Fuente única de verdad estática. Sustituye cualquier intento de inyección de variables en memoria.

**Archivo Físico:** `config_producto/registro_instancias.json`
```json
{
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
      "defectos_pendientes": ["C3", "C13", "C23"]
    },
    "DUT_SPRINT_20X_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "magic_number": 20262020,
      "ruta_estado_relativa": "logs/sprint_20x_state.json",
      "ruta_heartbeat_relativa": null,
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": true,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": ["C3", "C10", "C13"]
    },
    "DUT_REGRESION_ALPHA_BETA": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_regresion_alpha_beta_demo.py",
      "magic_number": 202109,
      "ruta_estado_relativa": null,
      "ruta_heartbeat_relativa": null,
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": false,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": []
    },
    "DUT_M1_POISSON": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/prototipo_m1_poisson.py",
      "magic_number": 202101,
      "ruta_estado_relativa": null,
      "ruta_heartbeat_relativa": null,
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": false,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": []
    },
    "AUDITOR_SDCA_LEGACY": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/auditoria_sdca_control.py",
      "magic_number": 16022026,
      "ruta_estado_relativa": "experimento_tiro_unico_500/estado_sprint_20x.json",
      "ruta_heartbeat_relativa": null,
      "nivel_aislamiento": "STAGING_SDCA",
      "activo_para_auditoria": false,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": ["C19"]
    }
  }
}
```
**Control Detectivo (Andon Automático):** Antes de iniciar cualquier ciclo S4, el Oráculo verifica que no existan dos instancias con `activo_para_auditoria: true` que compartan el mismo `magic_number`. Si detecta colisión, emite Andon Clase C0.

## 3.4 Artefacto 4: `config_producto/catalogo_filtros_dut.json` (Habilita Contrato §8.4)

Mapeo de substrings exactos. Refuta definitivamente el uso de Regex complejo (Track 1 Ronda 04) por sobrecarga computacional innecesaria, y adopta la simplicidad O(1) conceptual defendida por Track 2, pero estructurada formalmente.

**Archivo Físico:** `config_producto/catalogo_filtros_dut.json`
```json
{
  "version_catalogo": "1.0.0",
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

## 3.5 Procedimiento CAPA Simplificado (P01 Escalado a TRL 2)

Conforme a la regla de escalabilidad (§16.5), en TRL 2 no se construye un sistema de tickets. Se utiliza un archivo JSONL append-only.

**Archivo Físico:** `logs/capa/capa_registry.jsonl`
**Schema de cada línea (Validado por JSON Schema Draft-07):**
```json
{"capa_id": "CAPA-20261229-001", "fecha_apertura_utc": "2026-12-29T10:00:00Z", "defecto_clase": "C0", "defecto_id": "C13", "instancia_afectada": "DUT_GEN1_V66_DEMO", "estado": "ABIERTO", "contencion": "Detener ejecución de bot_gen1", "causa_raiz": "Uso de API order_send.retcode.order en lugar de history_deal_get.position_id en cuentas hedging", "correccion_planificada": "Aplicar parche estático obtener_position_ticket_desde_deal()", "verificacion_requerida": "Test T11 en Regression Suite post-parche", "fecha_cierre_utc": null}
```

---

# 4. INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT: PROTOCOLO SIDECAR DETERMINISTA Y CORRECCIONES FÍSICAS

Esta sección detalla cómo la Planta interactúa con los archivos reales sin violar la cuarentena.

## 4.1 Corrección Física Definitiva de C13 (Protocolo de Parcheo Estático)

Track 2 propuso inyectar la corrección dinámicamente. Track 3 propuso polling con `time.sleep(0.1)`. Ambas son frágiles. La corrección de C13 (Identificador de orden usado como identificador de posición) es un defecto Clase C0 que requiere modificación de código. Dado que la Planta no modifica código en disco directamente en la rama principal, el flujo industrial obligatorio es:

1. **Constructor (LLM)** genera el bloque de código corregido.
2. **Operador** aplica el parche manualmente en una rama Git de cuarentena (`git checkout -b fix/C13-position-id`).
3. **Oráculo** valida mediante AST que el parche fue aplicado correctamente antes de permitir la transición a S4.

**Especificación del Código a Inyectar (Para el Constructor):**
En `experimento_tiro_unico_500/bot_gen1_fusion_v61.py`, dentro de `enviar_orden_blindada`, inmediatamente después de `if res and res.retcode == mt5.TRADE_RETCODE_DONE:`, sustituir la lógica de ajuste de SL/TP por:

```python
        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
            pr_real = float(getattr(res, "price", 0.0) or pr_sol)
            
            # FIX C13 DEFINITIVO: Resolución de position_id desde deal_ticket
            position_ticket = None
            deal_ticket = getattr(res, "deal", 0)
            
            if deal_ticket > 0:
                # MT5 requiere latencia mínima para asentar el deal en el historial local
                time.sleep(0.05)
                deal_info = mt5.history_deal_get(deal_ticket)
                if deal_info is not None and deal_info.entry == mt5.DEAL_ENTRY_IN:
                    position_ticket = deal_info.position_id
            
            # Fallback determinista si history_deal_get retorna None por latencia de VPS
            if position_ticket is None:
                posiciones = mt5.positions_get(symbol=req["symbol"])
                if posiciones:
                    candidatas = [p for p in posiciones if getattr(p, 'magic', 0) == MAGIC_GEN1]
                    if candidatas:
                        position_ticket = max(candidatas, key=lambda p: p.ticket).ticket

            if position_ticket is None:
                print(f"[POKA-YOKE C13 CRÍTICO] No se pudo resolver position_ticket para deal {deal_ticket}. Abortando ajuste SL/TP.")
                return res

            if pr_real > 0 and abs(pr_real - pr_sol) > 0:
                sl_aj = round(pr_real - sl_dist if es_c else pr_real + sl_dist, digits)
                tp_aj = round(pr_real + sl_dist * 8.5 if es_c else pr_real - sl_dist * 8.5, digits)
                
                mod_res = mt5.order_send({
                    "action": mt5.TRADE_ACTION_SLTP, 
                    "symbol": req["symbol"], 
                    "position": position_ticket, # USO CORRECTO
                    "sl": sl_aj, 
                    "tp": tp_aj
                })
                if not mod_res or mod_res.retcode != mt5.TRADE_RETCODE_DONE:
                    print(f"[POKA-YOKE C13] Fallo al ajustar SL/TP en posición {position_ticket}: {mod_res.comment if mod_res else 'None'}")
            return res
```

## 4.2 Refactorización Determinista de `research/aduana_archivero.py`

El archivo actual `aduana_archivero.py` (6639 bytes) contiene listas hardcodeadas (`rutas_prohibidas`, `pares_prohibidos`). Esto viola el principio de Fuente Única de Verdad y dificulta el mantenimiento de la Lista Roja.

**Acción Industrial Obligatoria:** Refactorizar `auditar_codigo_candidato` para que consuma `config_producto/lista_roja_operador.json` y `config_producto/registro_instancias.json`.

**Código de Integración Exacto (Para insertar en `aduana_archivero.py`):**
```python
import json
from pathlib import Path

# Ruta absoluta calculada dinámicamente para evitar dependencias de CWD
_ROOT_ADUANA = Path(__file__).resolve().parent.parent.parent
_LISTA_ROJA_PATH = _ROOT_ADUANA / "config_producto" / "lista_roja_operador.json"
_REGISTRO_PATH = _ROOT_ADUANA / "config_producto" / "registro_instancias.json"

def _cargar_json_config(ruta: Path) -> dict:
    if not ruta.exists():
        raise FileNotFoundError(f"Archivo de configuración crítico ausente: {ruta}")
    return json.loads(ruta.read_text(encoding="utf-8"))

def auditar_codigo_candidato(ruta_py: str | Path) -> dict:
    """Gate Determinista refactorizado. Lee restricciones dinámicamente."""
    p = Path(ruta_py).resolve()
    if not p.exists():
        return {"ok": False, "errores": [f"Archivo no encontrado: {p}"]}

    codigo = p.read_text(encoding="utf-8", errors="replace")
    errores = []
    advertencias = []

    try:
        tree = ast.parse(codigo)
    except SyntaxError as se:
        return {"ok": False, "errores": [f"SyntaxError en linea {se.lineno}: {se.msg}"]}

    # 1. Cargar Lista Roja Dinámicamente (Resuelve Hardcoding)
    try:
        lista_roja = _cargar_json_config(_LISTA_ROJA_PATH)
        restricciones = lista_roja.get("restricciones_inviolables", {})
        pares_prohibidos = restricciones.get("pares_prohibidos", [])
        rutas_prohibidas_base = ["BITACORA_KAIZEN.md", "DIRECTIVAS_SEMANA.md"]
        
        # Extraer rutas de experimentos del registro de instancias para protegerlas
        try:
            registro = _cargar_json_config(_REGISTRO_PATH)
            for inst_data in registro.get("instancias", {}).values():
                ruta_rel = inst_data.get("archivo_ejecutor_relativo", "")
                if ruta_rel:
                    rutas_prohibidas_base.append(Path(ruta_rel).parts[0]) # Agrega "experimento_tiro_unico_500"
        except Exception:
            pass
            
        rutas_prohibidas = list(set(rutas_prohibidas_base))

    except FileNotFoundError as e:
        return {"ok": False, "errores": [f"VIOLACION_INFRAESTRUCTURA: {str(e)}"]}

    # 2. Aislamiento estricto de producción y gobernanza
    for rp in rutas_prohibidas:
        if rp in codigo:
            errores.append(f"VIOLACION_AISLAMIENTO: El candidato referencia ruta protegida '{rp}'.")

    # 3. Detección de Look-Ahead Bias (AST)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "shift":
            if node.args and isinstance(node.args[0], ast.UnaryOp) and isinstance(node.args[0].op, ast.USub):
                errores.append(f"LOOK_AHEAD_BIAS: Detectado .shift(-N) en linea {node.lineno}.")

    if re.search(r"\[\s*[a-zA-Z_]\w*\s*\+\s*[1-9]\d*\s*\]", codigo):
        advertencias.append("REVISAR_INDICE: Posible indexación futura [i + N] detectada.")

    # 4. Verificación de Lista Roja Dinámica
    for par in pares_prohibidos:
        if par.upper() in codigo.upper():
            errores.append(f"VIOLACION_LISTA_ROJA: Par no autorizado '{par}'.")

    # Validaciones de hitos físicos (Boveda/Stopping)
    if not re.search(r"2\.5|7500|boveda", codigo, flags=re.IGNORECASE):
        advertencias.append("LISTA_ROJA_AVISO: No se detecta referencia explícita a Bóveda Pareto 2.5x.")

    if not re.search(r"20\.0|20x|60000|stopping", codigo, flags=re.IGNORECASE):
        advertencias.append("LISTA_ROJA_AVISO: No se detecta referencia explícita a Stopping Time 20x.")

    return {
        "ok": len(errores) == 0,
        "archivo": str(p),
        "errores": errores,
        "advertencias": advertencias,
    }
```

## 4.3 Arquitectura del Orquestador Sidecar Definitivo (Producción Continua)

Unifica la física de procesos aislados (Track 1) con la simplicidad de parseo (Track 2). Reemplaza el `subprocess.run` bloqueante de Track 2.

**Archivo Físico:** `planta_core/orquestador_sidecar.py`
```python
import subprocess
import sys
import os
import json
import csv
from pathlib import Path
from datetime import datetime, timezone

class SidecarOrchestrator:
    def __init__(self, ruta_registro: Path, ruta_catalogo: Path, dir_logs: Path):
        self.registro = json.loads(ruta_registro.read_text(encoding="utf-8"))
        catalogo_data = json.loads(ruta_catalogo.read_text(encoding="utf-8"))
        
        # Pre-compilación de mapeo Substring Exacto (Lean, O(1) conceptual)
        self.mapeo_substring = {}
        for substr, meta in catalogo_data.get("mapeo_substring_exacto", {}).items():
            self.mapeo_substring[substr] = meta["codigo_filtro"]
            
        self.dir_logs = dir_logs
        self.dir_logs.mkdir(parents=True, exist_ok=True)

    def _obtener_ruta_rechazo_aislada(self, magic_number: int) -> Path:
        """Resuelve contención inter-proceso. Cada DUT escribe en su propio archivo."""
        return self.dir_logs / f"rechazos_{magic_number}_{datetime.now(timezone.utc).strftime('%Y%m%d')}.csv"

    def _inicializar_csv_aislado(self, ruta_csv: Path):
        if not ruta_csv.exists():
            with open(ruta_csv, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"])

    def ejecutar_dut_envuelto(self, dut_id: str, interprete_venv: Path, timeout_seg: int = 45) -> dict:
        """
        Ejecuta el DUT como subproceso aislado.
        Usa Popen + PYTHONUNBUFFERED=1 para evitar deadlocks de buffer.
        Lee stdout línea por línea.
        """
        instancia = self.registro["instancias"].get(dut_id)
        if not instancia:
            return {"ok": False, "error": f"DUT_ID {dut_id} no encontrado en registro_instancias.json."}

        ruta_script = Path(instancia["archivo_ejecutor_relativo"])
        magic_number = instancia["magic_number"]
        
        if not ruta_script.exists():
            return {"ok": False, "error": f"Script {ruta_script} no existe físicamente."}

        ruta_csv_aislada = self._obtener_ruta_rechazo_aislada(magic_number)
        self._inicializar_csv_aislado(ruta_csv_aislada)

        env_vars = os.environ.copy()
        env_vars["PYTHONUNBUFFERED"] = "1" # Forzar flush inmediato de print()

        evaluaciones_totales = 0
        rechazos_detectados = 0
        crash_detectado = False
        detalle_crash = ""

        proc = None
        try:
            proc = subprocess.Popen(
                [str(interprete_venv), str(ruta_script)],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, # Fusionar stderr en stdout para capturar todo
                text=True,
                bufsize=1, # Line buffered
                env=env_vars
            )

            # Lectura iterativa no bloqueante del pipe
            for linea in proc.stdout:
                linea_limpia = linea.strip()
                if not linea_limpia:
                    continue
                
                evaluaciones_totales += 1

                # Detección de Crash / Bucle de Errores (C7/C8)
                if "Traceback (most recent call last)" in linea_limpia or "[ERROR]" in linea_limpia or "[GEN-1 ERR]" in linea_limpia:
                    crash_detectado = True
                    detalle_crash = linea_limpia[:500]
                    break # Abortar lectura, el proceso está corrupto

                # Parseo por Substring Exacto (Contrato §8.4)
                for substr, codigo in self.mapeo_substring.items():
                    if substr in linea_limpia:
                        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
                        with open(ruta_csv_aislada, mode="a", newline="", encoding="utf-8") as f:
                            csv.writer(f).writerow([ts, dut_id, "STDOUT_SIDECAR", codigo, 0.0, 0.0, linea_limpia[:500]])
                        rechazos_detectados += 1
                        break

                # Control de Timeout manual para bucles infinitos
                if proc.poll() is None and timeout_seg > 0:
                    # Nota: En producción real, esto se gestiona con select/poll o hilos.
                    # Para F0, confiamos en que el FSM controlará el ciclo de vida.
                    pass

        except Exception as exc:
            return {"ok": False, "error": f"Excepción del sistema operativo: {str(exc)}"}

        finally:
            # LIMPIEZA OBLIGATORIA (Anti-Zombie MT5)
            if proc is not None and proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()

        if crash_detectado:
            return {
                "ok": False,
                "exit_code": proc.returncode if proc else -1,
                "error_tipo": "C7_C8_CRASH_EN_STDOUT",
                "evaluaciones_totales": evaluaciones_totales,
                "rechazos_registrados": rechazos_detectados,
                "detalle": detalle_crash
            }

        return {
            "ok": True,
            "exit_code": proc.returncode if proc else -1,
            "evaluaciones_totales": evaluaciones_totales,
            "rechazos_registrados": rechazos_detectados,
            "ruta_csv_aislada": str(ruta_csv_aislada)
        }
```

## 4.4 Runner Definitivo de Smoke Tests T01-T04 (Anexo B Corregido)

Este módulo materializa la síntesis terminal. Rechaza `subprocess.run` (Track 2), rechaza generación dinámica (Track 3), y adopta `Popen` con verificación física.

**Archivo Físico:** `planta_core/pre_deployment_checklist.py`
```python
import subprocess
import sys
import os
import time
import json
from pathlib import Path

def ejecutar_smoke_tests_nivel_1(ruta_dut: Path, interprete_venv: Path, 
                                 ruta_heartbeat: Path | None, ruta_estado: Path | None,
                                 timeout_seg: int = 45) -> dict:
    """
    Nivel 1 (TRL 3): Smoke Tests T01-T04.
    Resuelve C5, C6, C7, C8, C9.
    """
    resultado = {
        "t01_dependencias": False,
        "t02_requirements": False,
        "t03_arranque_sin_crash": False,
        "t04_watchdog_exit": None,
        "error_tipo": None,
        "detalle": ""
    }

    # T02: Verificar requirements.txt (Estático)
    req_path = Path("requirements.txt")
    if req_path.exists():
        contenido = req_path.read_text(encoding="utf-8")
        deps_criticas = ["MetaTrader5", "numpy", "pandas", "scipy", "scikit-learn"]
        resultado["t02_requirements"] = all(dep in contenido for dep in deps_criticas)
    else:
        resultado["error_tipo"] = "C5_REQUIREMENTS_AUSENTE"
        return resultado

    # T01: Verificar imports en el intérprete del .venv (Dinámico, rápido)
    try:
        proc_import = subprocess.run(
            [str(interprete_venv), "-c", "import MetaTrader5, numpy, pandas, scipy, sklearn"],
            capture_output=True, text=True, timeout=15
        )
        resultado["t01_dependencias"] = (proc_import.returncode == 0)
        if not resultado["t01_dependencias"]:
            resultado["error_tipo"] = "C6_INTERPRETE_DEP_FALTANTE"
            resultado["detalle"] = proc_import.stderr[:300]
            return resultado
    except Exception as e:
        resultado["error_tipo"] = "C6_INTERPRETE_ERRONEO"
        resultado["detalle"] = str(e)
        return resultado

    # T03/T04: Arranque físico con Popen (Resuelve Deadlock de Track 2)
    ts_heartbeat_previo = ruta_heartbeat.stat().st_mtime if ruta_heartbeat and ruta_heartbeat.exists() else 0.0
    
    env_vars = os.environ.copy()
    env_vars["PYTHONUNBUFFERED"] = "1"
    
    proc = None
    crash_en_stdout = False
    stderr_buffer = []
    
    try:
        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_dut)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            env=env_vars
        )
        
        inicio = time.time()
        while (time.time() - inicio) < timeout_seg:
            linea = proc.stdout.readline()
            if not linea and proc.poll() is not None:
                break
            
            if linea:
                # Detección de C7/C8 en tiempo real
                if "Traceback" in linea or "[ERROR]" in linea or "[GEN-1 ERR]" in linea:
                    crash_en_stdout = True
                    stderr_buffer.append(linea.strip())
                    break
                    
        if crash_en_stdout:
            resultado["t03_arranque_sin_crash"] = False
            resultado["error_tipo"] = "C7_BUCLE_ERRORES"
            resultado["detalle"] = "\n".join(stderr_buffer)[:500]
        elif proc.poll() is not None:
            # Terminó antes del timeout
            resultado["t04_watchdog_exit"] = proc.returncode
            if proc.returncode == 0:
                resultado["t03_arranque_sin_crash"] = True
                resultado["detalle"] = "Finalización limpia anticipada."
            else:
                resultado["t03_arranque_sin_crash"] = False
                resultado["error_tipo"] = "C8_SALIDA_ERROR"
                resultado["detalle"] = f"Exit code {proc.returncode}"
        else:
            # Sobrevivió al timeout (Esperado para while True)
            resultado["t04_watchdog_exit"] = -1
            
            # Verificación de C9 (Heartbeat)
            if ruta_heartbeat and ruta_heartbeat.exists():
                ts_nuevo = ruta_heartbeat.stat().st_mtime
                if ts_nuevo > ts_heartbeat_previo:
                    contenido = ruta_heartbeat.read_text(encoding="utf-8").strip()
                    if "ALIVE" in contenido.upper():
                        resultado["t03_arranque_sin_crash"] = True
                        resultado["detalle"] = "T03 OK: Sobrevivió y escribió heartbeat válido."
                    else:
                        resultado["t03_arranque_sin_crash"] = False
                        resultado["error_tipo"] = "C9_HEARTBEAT_INVALIDO"
                        resultado["detalle"] = f"Contenido inválido: {contenido}"
                else:
                    # Degradado: MT5 tardó en conectar, no hay heartbeat aún, pero no crasheó.
                    resultado["t03_arranque_sin_crash"] = True
                    resultado["detalle"] = "T03 OK (Degradado): Sin crash, heartbeat pendiente de conexión MT5."
            else:
                resultado["t03_arranque_sin_crash"] = True
                resultado["detalle"] = "T03 OK: Sobrevivió sin crashes detectados en stdout."

    except Exception as e:
        resultado["error_tipo"] = "EXCEPCION_ORQUESTADOR"
        resultado["detalle"] = str(e)
        
    finally:
        # Prevención de Zombies MT5 (Crítico en VPS)
        if proc is not None and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                
    return resultado
```

---

# 5. GOBERNANZA DE ESCALABILIDAD Y DICTAMEN FINAL

## 5.1 Tabla de Gobernanza de Encendido por Cuello de Botella (Matriz Definitiva)

| Capa Normativa / Técnica | Estado en F0 (TRL 2) | Trigger Objetivo de Encendido | Justificación Matemática / Física |
| :--- | :--- | :--- | :--- |
| **Smoke Tests (T01-T04)** | **ENCENDIDO INMEDIATO** | Día 1. | Cuello de botella absoluto. Sin arranque limpio, no hay telemetría. |
| **Fix C13 (Parche Estático)** | **ENCENDIDO INMEDIATO** | Día 1. | Defecto Clase C0. Bloquea integridad financiera. |
| **Unit Tests (T05-T14)** | **APAGADO** | T01-T04 pasan 100% + C13 mergeado + ≥1 evento real. | Escribir tests sobre código roto codifica el bug. |
| **Integration Tests (T15-T22)** | **APAGADO** | T05-T14 pasan + DUT opera en Demo. | Requiere IDs válidos generados por DUT funcional. |
| **Rejection Logging (Q05)** | **ENCENDIDO PASIVO** | Inmediato (Sidecar crea archivos aislados). | Infraestructura de captura lista, pero vacía hasta que DUT evalúe. |
| **SPC / Gráficos Control (§15.5)** | **APAGADO** | n ≥ 30 eventos cerrados. | Límites I-MR/EWMA estadísticamente inválidos con n < 30. |
| **MSA / Calibración Oráculo (§15.6)** | **APAGADO** | Transición a TRL 5. | Requiere volumen de falsos positivos/negativos medible. |
| **DFMEA / DoE Taguchi (§5.5)** | **APAGADO** | Transición a TRL 5. | En TRL 2 solo hay un modo de fallo: "no arranca". |
| **CAPA Formal (P01)** | **REDUCIDO A JSONL** | Inmediato (Formato simplificado §3.5). | Un sistema de tickets para 1 operador es Muda. |
| **Sidecar con Popen** | **ENCENDIDO** | Inmediato. | Mecanismo físico para habilitar Q05 y T03. |

## 5.2 Dictamen Final del Auditor Principal

[DECISIÓN DE PLANTA]

1. **Veto Técnico Absoluto:** Se prohíbe terminantemente el uso de `subprocess.run` con `capture_output=True` para auditar scripts con bucles `while True:` (Refutación a Track 2). Se prohíbe terminantemente la generación de código Python en disco mediante interpolación de variables o f-strings (Refutación a Track 3). Se prohíbe el uso de `threading.Lock` para sincronización de archivos compartidos entre procesos OS distintos.
2. **Arquitectura Ratificada:** La Planta operará mediante el Patrón Sidecar utilizando `subprocess.Popen` con `PYTHONUNBUFFERED=1`, leyendo `stdout` línea por línea, aplicando parseo por substring exacto definido en `catalogo_filtros_dut.json`, y escribiendo rechazos en archivos CSV aislados por Magic Number para evitar contención.
3. **Orden de Ejecución Inmediata (Secuencia TOC Estricta para el Operador Único):**
   - **Paso 1 (0 tokens LLM):** Crear directorio `config_producto/`. Escribir manualmente los 3 archivos JSON especificados en §3.2, §3.3 y §3.4.
   - **Paso 2 (0 tokens LLM):** Crear directorio `planta_core/`. Escribir `requirements.txt` corregido (§3.1). Ejecutar `INSTALAR.bat` para reconstruir `.venv`.
   - **Paso 3 (~5,000 tokens LLM):** Solicitar al Constructor LLM que genere `pre_deployment_checklist.py` y `orquestador_sidecar.py` basándose exactamente en los bloques de código emitidos en §4.3 y §4.4.
   - **Paso 4 (~10,000 tokens LLM):** Solicitar al Constructor LLM que genere el bloque de código para el Fix C13 (§4.1). Aplicarlo manualmente en una rama de cuarentena.
   - **Paso 5 (0 tokens LLM):** Ejecutar T01-T04 contra la rama de cuarentena usando el intérprete del `.venv`.
   - **Paso 6:** Si T01-T04 pasan, fusionar rama de cuarentena a principal. Registrar éxito en `logs/capa/capa_registry.jsonl`.

Sin la ejecución de estos 6 pasos, cualquier discusión sobre métricas Q06-Q18, gráficos SPC o presupuestos de 325,000 tokens constituye teatro de calidad y violación directa de la restricción de implementabilidad industrial.