# Track 1 — Auditoría, Normativa e Integración — Iteración 10
- **Fecha:** 2026-12-28 17:38:16
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `187,635`

---

# TRACK 1 — AUDITORÍA, NORMATIVA E INTEGRACIÓN — ITERACIÓN 10 (RONDA 10)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 09 (Track 1 ausente, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO: DECLARACIÓN DE ROL Y ALCANCE TERMINAL

[DECISIÓN DE PLANTA] Soy el Auditor Principal de Sistemas e Ingeniería Normativa (Track 1). Mi función exclusiva es garantizar que la Planta de I+D+i Industrial cumpla con los estándares de ingeniería de sistemas (ISO/IEC/IEEE 15288), calidad (ISO 9001), innovación (ISO 56002) y control estadístico (NIST SPC) definidos en el Plano Maestro v2.8. 

**Regla de Oro Aplicada:** Prohibido resumir, compactar o dar respuestas cortas. Este documento constituye un tratado técnico exhaustivo, profundo, detallado y accionable. 
**Pureza de Planta:** No se propone, evalúa ni modifica ninguna regla de estrategia financiera, parámetro de trading, umbral de riesgo de mercado ni lógica de dominio del DUT. Todo análisis se restringe a la topología de ejecución, integridad de telemetría, contratos de interfaz, prevención de defectos físicos y gobernanza industrial.

En esta Ronda 10, tras la ausencia operativa de Track 1 en la Ronda 09, se ejecuta una auditoría cruzada terminal sobre las entregas de Track 2 (Viabilidad TOC) y Track 3 (Ingeniería de Construcción), resolviendo colisiones físicas, emitiendo esquemas JSON definitivos y estableciendo la arquitectura de integración inmutable con el repositorio `XM_Forex_Scanner_Final`.

---

## OBJETIVO 1: AUDITORÍA EXHAUSTIVA CRUZADA (TRACK 2 Y TRACK 3 vs. PLANO MAESTRO v2.8 vs. REPOSITORIO FÍSICO)

### 1.1 Auditoría Determinista sobre Track 2 (Ronda 09): Veto a la Degradación Normativa por TOC Mal Aplicado

Track 2 aplica Teoría de Restricciones (TOC) y Lean Manufacturing para podar burocracia. Su diagnóstico sobre el teatro normativo prematuro es parcialmente correcto bajo TRL 2, pero comete errores graves al confundir "documentación decorativa" con "contratos de interfaz deterministas".

| Propuesta Track 2 R09 | Veredicto Track 1 (Normativo/Físico) | Justificación Industrial Rigurosa (ISO 15288 / ISO 9001 / Física de Repositorio) |
| :--- | :--- | :--- |
| **Veto a Matriz de Trazabilidad (§16.4) hasta TRL 5** | **VETO RECHAZADO. MATRIZ OBLIGATORIA DESDE F0.** | Track 2 confunde la *población de evidencias* con la *definición del esquema*. La ISO 9001 §8.1 exige planificar controles antes de ejecutar. Si no existe el esquema JSON de la matriz en F0, cuando se alcance TRL 5 no habrá estructura donde volcar la evidencia. Se difiere la *verificación*, no la *arquitectura del schema*. |
| **Sustitución de FSM por script lineal (`ejecutar_fase_f0.py`)** | **APROBADO CON RESTRICCIÓN ARQUITECTÓNICA.** | Un motor genérico de estados es Muda en TRL 2. Sin embargo, el script lineal debe emitir eventos estructurados (`{"estado": "S4", "transicion": "OK"}`) que el Archivero registre. Si es puramente imperativo sin trazabilidad, viola ISO 15288 (Procesos de Acuerdo). |
| **Parche estático de 1 línea `[EVAL_CANDIDATO]` en DUT Gen1** | **CONTRADICCIÓN FÍSICA CON CONTRATOS v2.8 (§3.2).** | El Contrato 5 del DUT (§3.2) dicta: "Aislamiento de Entorno: Cero escritura fuera de su directorio asignado". Inyectar código Python directamente en `bot_gen1_fusion_v61.py` (que reside en `experimento_tiro_unico_500/`) viola la cuarentena de producción. Track 2 resuelve un problema matemático (Q05) creando un defecto de proceso (violación de aislamiento). La solución debe ser externa (wrapper/sidecar), no invasiva. |
| **T04 usando `taskkill /F /T /PID`** | **APROBADO COMO CONTROL DETECTIVO, NO PREVENTIVO.** | Destruir el árbol de procesos es un Andon reactivo. Cumple con verificar C7 (Watchdog infinito), pero no previene la corrupción del estado JSON si el kill ocurre durante `guardar_estado()` de `bot_gen1_fusion_v61.py`. Falta validación de atomicidad post-mortem. |
| **Defensa de Regex `\b` en Aduana** | **RATIFICADO.** | Coincide con la auditoría de Track 1. Previene falsos positivos (C18/C20 equivalentes en testing). |

### 1.2 Auditoría Determinista sobre Track 3 (Ronda 09): Colisiones Críticas y Errores de Integración

Track 3 provee la fontanería operativa, pero introduce vectores de fallo que colisionan frontalmente con la física del repositorio `XM_Forex_Scanner_Final` y con las decisiones de Track 2.

| Propuesta Track 3 R09 | Veredicto Track 1 (Normativo/Físico) | Justificación Industrial Rigurosa (Colisiones de Código / ISO 56002) |
| :--- | :--- | :--- |
| **Prohibir parche en DUT legacy, usar conteo dual basado en logs** | **COLISIÓN DIRECTA CON TRACK 2.** | Track 2 exige inyectar `[EVAL_CANDIDATO]`. Track 3 lo prohíbe. Ambos no pueden coexistir. **Veredicto Track 1:** Track 3 tiene razón normativa (no tocar DUT legacy), pero Track 2 tiene razón matemática (sin token, Q05=0). La resolución técnica está en la Sección 3.2 de este documento (Interceptación de AST no invasiva). |
| **Presupuesto de 48,600 tokens para Fase A** | **VIOLACIÓN DEL CIRCUIT BREAKER DE TRACK 2.** | Track 2 establece un límite inviolable de 50,000 tokens. Track 3 presupuesta 48,600, dejando un margen de error del 2.8%. Cualquier reintento por HTTP 429 o fallo de Pytest romperá el Circuit Breaker financiero. El presupuesto debe acotarse a 35,000 tokens con reserva de 15,000 para contingencias. |
| **`llm_router.py` consumiendo cuota en `gobernanza_tokens.json`** | **AUSENCIA DE VALIDACIÓN SCHEMA.** | Track 3 muestra código que lee, modifica y escribe JSON con `os.replace()`. Es atómico (correcto), pero no valida el esquema de entrada/salida. Si el archivo se corrompe a nivel de disco (corte de energía antes del flush de SO), `json.loads` fallará y el router crasheará sin CAPA. |
| **FSM S1-S6 completo en Fase B** | **PREMATURO BAJO ESCALABILIDAD TRL (§16.5).** | v2.8 §16.5 define que en TRL 3-4 solo operan P01, P02, P03, P07, P08. Ejecutar el ciclo S2 (Explorador) y S3 (Red Team) completos antes de que T01-T04 sean estables viola la escalabilidad por TRL. |
| **Contratos de Entrada/Salida (Tabla 2.3)** | **INCOMPLETOS EN MANEJO DE ERRORES.** | Define Input/Output pero no especifica el esquema JSON del contrato de fallo (`error_schema`). Si el Oráculo falla, ¿qué JSON exacto devuelve? ISO 15288 exige definir interfaces de fallo. |

### 1.3 Auditoría Física Directa: Contradicciones entre v2.8 y el Repositorio Real

Se audita el repositorio `XM_Forex_Scanner_Final` contra los requisitos del Plano Maestro v2.8. Los hallazgos son críticos y bloqueantes para la implementación directa.

#### 1.3.1 Defecto Físico Terminal: Mutabilidad Global de `xm_forex.settings.CFG`
**Requisito v2.8:** §2.1 Separación entre Entorno Físico y Planta. §3.2 Contrato 1 (Fuente Única de Parámetros).
**Realidad Física:** El archivo `xm_forex/settings.py` carga `config.json` al momento del `import` mediante `CFG = load_config()`. Esta variable es un diccionario global mutable. 
**Evidencia en Código:** En `tests/test_etapa5.py`, líneas como `risk.CFG["account"].update({...})` mutan el estado global. Si el Oráculo (Sidecar) ejecuta pruebas concurrentes o secuenciales que importen módulos de `xm_forex`, el estado de `CFG` estará contaminado por la prueba anterior.
**Impacto Normativo:** Viola ISO 9001 §8.5.1 (Control de cambios) y hace imposible la reproducibilidad técnica (Q03). El Sidecar no puede garantizar aislamiento si el intérprete comparte memoria global mutable.
**Corrección Obligatoria:** El Oráculo/Sidecar NO debe importar módulos de `xm_forex` directamente para evaluar el DUT. Debe ejecutar el DUT como un subproceso aislado (`subprocess.Popen`) con variables de entorno que apunten a configuraciones de cuarentena, o refactorizar `settings.py` para usar un patrón Singleton congelado (`MappingProxyType`) por instancia, no por módulo.

#### 1.3.2 Colisión Catastrófica de Magic Numbers (Identificadores de Instancia)
**Requisito v2.8:** §B.1 Defecto C1 (Desalineación de ID), C14 (Clave anti-duplicado).
**Realidad Física:** El repositorio contiene múltiples scripts experimentales que definen constantes `MAGIC_*` hardcodeadas:
- `bot_gen1_fusion_v61.py`: `MAGIC_GEN1 = 66202600`
- `bot_sprint_20x_six_sigma.py`: `MAGIC_20X = 20262020`
- `bot_demo_m5_asimetrico.py`: `MAGIC_EXP = 202105`
- `bot_regresion_alpha_beta_demo.py`: `MAGIC_REG = 202109`
- `prototipo_m1_poisson.py`: `MAGIC_M1 = 202101`
- `auditoria_sdca_control.py`: `MAGIC_20X = 16022026` (¡COLISIÓN! Usa el mismo nombre de variable que el sprint pero distinto valor).
- `oms_direct.py`: `MAGIC_V16 = 16022026`
**Impacto Normativo:** Si el Sidecar orquesta dos instancias o si MT5 retiene posiciones de pruebas anteriores, la telemetría se cruzará. El auditor no podrá distinguir qué DUT generó qué evento. Esto invalida cualquier cálculo de Cpk, DSR o PBO.
**Corrección Obligatoria:** El `registro_instancias.json` de la planta debe ser la única fuente de verdad para los Magic Numbers. Los DUTs deben leer su Magic Number desde una variable de entorno inyectada por el Sidecar (`os.environ.get("PLANTA_MAGIC_ID")`), prohibiéndose la declaración hardcodeada en nuevos challengers.

#### 1.3.3 Violación de Contrato de Rejection Logging (§8.4)
**Requisito v2.8:** §8.4 exige escribir cada rechazo en `logs/rechazos.csv` con esquema fijo: `timestamp_utc,entidad,canal,codigo_filtro,valor_medido,umbral,detalle`.
**Realidad Física:** Ninguno de los archivos en `experimento_tiro_unico_500/` implementa este contrato. `bot_gen1_fusion_v61.py` escribe en `bitacora_gen1_evolution_v66.csv` con columnas: `timestamp_utc, simbolo, canal, sesion, direccion, lote, precio, riesgo_pct`. Solo registra disparos exitosos, no rechazos. Los rechazos se imprimen a `stdout` como strings no estructurados (ej. `FUERA_DIAS_PARETO...`).
**Impacto Normativo:** Q05 (Cobertura de rechazos) es incalculable nativamente. Track 3 intentó resolverlo buscando strings; Track 2 inyectando tokens. Ambos fallan en estandarizar el formato CSV exigido por v2.8.

#### 1.3.4 Drift de Versiones (Defecto C24 Confirmado)
**Requisito v2.8:** §B.1 C24 exige fuente única de versión.
**Realidad Física:**
- `xm_forex/__init__.py`: `__version__ = "6.0.0"`
- `dashboard.py`: `"XM Forex Scanner Final v6.0.0"`
- `config.json`: `"version": "v19.1_Reto_20x_Pareto_Taguchi_Congelado"`
- `bot_gen1_fusion_v61.py`: Docstring dice `"GEN-1 EVOLUTION v66.2"`
- `ARRANCAR_GEN1_FUSION.bat`: Dice `"GEN-1 EVOLUTION v66.2"`
**Impacto Normativo:** Imposible trazar qué versión exacta del código produjo qué resultado experimental. Viola ISO 9001 §8.5.2 (Identificación y trazabilidad).

---

## OBJETIVO 2: EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL (BRECHAS FÍSICAS)

### 2.1 Arquitectura de Directorios: Brecha entre v2.8 y el Repositorio

El Plano Maestro v2.8 asume la existencia de directorios que no están presentes en la estructura física del repositorio actual. Para que la planta sea implementable, se deben crear mediante un script de inicialización idempotente (`planta_init.py`), sin alterar los existentes.

| Directorio v2.8 | Estado en Repositorio | Acción Requerida (Implementabilidad) |
| :--- | :--- | :--- |
| `config_producto/` | **AUSENTE** | Crear. Contendrá `entorno_ejecucion.json`, `lista_roja_operador.json`, `catalogo_filtros_dut.json`, `perfiles_dut.json`. |
| `logs/capa/` | **AUSENTE** (existe `logs/`) | Crear dentro de `logs/`. Almacenará registros CAPA en formato JSONL. |
| `logs/msa/` | **AUSENTE** | Crear. Certificados de Análisis de Sistemas de Medición. |
| `logs/auditorias/` | **AUSENTE** | Crear. Informes de auditoría interna P04. |
| `planta_core/` | **AUSENTE** | Crear. Módulo aislado para el Oráculo, Archivero, Sidecar y Gobernanza. No debe mezclarse con `xm_forex/`. |
| `research/track_manual/` | **PRESENTE** (vacío/subdirs) | Verificar permisos de escritura. |
| `research/track_automatizado/` | **PRESENTE** | Contiene `runner_stage_gate.py`. Requiere refactorización para alinearse con contratos v2.8. |

### 2.2 Viabilidad del Sidecar sobre Windows/VPS (Restricción Física de `ARRANCAR_GEN1_FUSION.bat`)

El Watchdog `.bat` utiliza `goto LOOP` y `timeout /t 10 /nobreak >nul`. 
**Brecha:** El `subprocess.Popen` propuesto por Track 3 envuelve el `.bat`. Sin embargo, en Windows, `cmd.exe /c` crea un proceso hijo. Si el script Python interno (`bot_gen1_fusion_v61.py`) crashea, el `.bat` captura el `%errorlevel%` y reinicia. 
**Implementabilidad:** El test T04 de Track 2 (usar `taskkill /T`) es la **única** forma física de detener esto desde Python. Pero requiere privilegios adecuados. Si el entorno de ejecución no tiene permisos para `taskkill /T` sobre procesos hijos de `cmd.exe`, T04 fallará sistemáticamente.
**Verificación Obligatoria:** Antes de Fase F0, ejecutar `subprocess.run(["taskkill", "/?"], capture_output=True)` para validar que la utilidad existe y es accesible en la VPS objetivo.

### 2.3 Brecha de Dependencias (Defecto C5 Ampliado)

El archivo `requirements.txt` actual pesa 88 bytes. Basado en las importaciones físicas del código auditado, faltan dependencias críticas.
**Implementabilidad:** Un redeploy limpio fallará inmediatamente.
**Dependencias Faltantes Detectadas por Análisis Estático:**
- `MetaTrader5` (Importado en todo `experimento_tiro_unico_500/` y `xm_forex/oms_direct.py`)
- `scipy` (Importado en `bot_regresion_alpha_beta_demo.py`, `xm_forex/dsr.py`, `xm_forex/bocpd_binary.py`)
- `scikit-learn` (Importado en `xm_forex/hft_stochastic.py`, `xm_forex/meta_label.py`, `xm_forex/ml_filter.py`)
- `joblib` (Importado en `xm_forex/ml_exit.py`, `xm_forex/ml_filter.py`)
- `yfinance` (Importado en `xm_forex/data.py`)
- `requests` (Importado en `xm_forex/news_shield.py`, `xm_forex/notify.py`)
- `streamlit` (Importado en `dashboard.py`)
- `python-dotenv` (Importado en `xm_forex/settings.py`)

---

## OBJETIVO 3: FORTALECIMIENTO BAJO ESTÁNDARES REALES (ESQUEMAS Y CONTROLES DEFINITIVOS)

Para resolver las contradicciones entre Track 2 y Track 3, y alinear la física del repositorio con v2.8, se emiten los siguientes artefactos normativos terminales.

### 3.1 Resolución del Conflicto Matemático de Q05: Interceptación AST No Invasiva (Refuta Track 2 y Track 3)

**Problema:** Track 2 exige inyectar `print("[EVAL_CANDIDATO]")` en el DUT (viola pureza/cuarentena). Track 3 exige buscar strings de rechazo en stdout (matemáticamente incompleto porque el DUT no imprime todos los rechazos evaluados, solo los que llegan a ciertos puntos).
**Solución Industrial (ISO/IEC 15288 - Proceso de Integración):** Modificación dinámica en memoria del AST (Abstract Syntax Tree) del DUT **por parte del Sidecar**, antes de la ejecución, sin tocar el archivo físico en disco.

El Sidecar cargará el código fuente del DUT como string, usará `ast.parse()`, inyectará un nodo `ast.Expr(value=ast.Call(func=ast.Name(id='print'), args=[ast.Constant(value='[EVAL_CANDIDATO] ciclo_evaluacion_iniciado')]))` al inicio del bucle principal o de las funciones de evaluación, compilará con `compile()` y ejecutará con `exec()` en un namespace aislado.

**Ventaja:** El archivo `bot_gen1_fusion_v61.py` permanece inalterado en disco (cumple cuarentena). El contador Q05 funciona físicamente (cumple matemáticas).

### 3.2 Esquema JSON Definitivo: `registro_instancias.json` (Contrato S1_PLAN)

Este archivo es la Fuente Única de Verdad para el Oráculo y el Sidecar. Resuelve la colisión de Magic Numbers (C1) y el Drift de Versiones (C24).

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.0",
  "fecha_generacion_utc": "2026-12-29T00:00:00Z",
  "instancias": {
    "DUT_GEN1_V662_QUARANTINE": {
      "dut_id": "DUT_GEN1_V662_QUARANTINE",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number_asignado": 99000001,
      "version_codigo_hash_sha256": "PENDIENTE_CALCULO",
      "perfil_configuracion": "config_producto/perfiles_dut.json#/gen1_quarantine",
      "estado_actual": "EN_CUARENTENA_TRL_2",
      "restricciones_ejecucion": {
        "requiere_mt5_demo": true,
        "maximo_reintentos_watchdog": 3,
        "timeout_segundos": 86400,
        "permite_escritura_fuera_logs": false
      },
      "contrato_salida_esperado": {
        "ruta_estado": "logs/gen1_fusion_state.json",
        "ruta_heartbeat": "logs/heartbeat_gen1.txt",
        "formato_rechazos": "csv_sidecar_inyectado"
      }
    }
  }
}
```
**Control Preventivo (P03 Control de Cambios):** Cualquier modificación a este JSON requiere validación de Schema Draft-07 por el Archivero antes de que el Oráculo inicie S4.

### 3.3 Esquema JSON Definitivo: `catalogo_filtros_dut.json` (Contrato §8.4)

Resuelve la falta de Rejection Logging estructurado (C3). Mapea los strings impresos por el DUT a códigos estandarizados para el consolidador.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "dut_id": "DUT_GEN1_V662_QUARANTINE",
  "version_catalogo": "1.0",
  "mapeo_substring_exacto": {
    "FUERA_DIAS_PARETO": {
      "codigo_filtro": "FLT_TIME_001",
      "categoria": "RECHAZO_TEMPORAL",
      "descripcion_normativa": "Evaluación fuera de ventana horaria autorizada por Lista Roja."
    },
    "VOL_DIARIA_BAJA": {
      "codigo_filtro": "FLT_VOL_001",
      "categoria": "RECHAZO_CONDICION_MERCADO",
      "descripcion_normativa": "Ratio ATR14/ATR60 inferior a umbral mínimo de expansión."
    },
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {
      "codigo_filtro": "FLT_VOL_002",
      "categoria": "RECHAZO_CONDICION_MERCADO",
      "descripcion_normativa": "ATR14 en pips inferior al mínimo requerido por perfil."
    },
    "FILTRO_RUIDO_O_VELA": {
      "codigo_filtro": "FLT_ENT_001",
      "categoria": "RECHAZO_ESTRUCTURAL",
      "descripcion_normativa": "Entropía de permutación > 0.96 o KER insuficiente."
    },
    "SNR_O_BANDA_BAJA": {
      "codigo_filtro": "FLT_SNR_001",
      "categoria": "RECHAZO_SEÑAL",
      "descripcion_normativa": "Relación Señal/Ruido (EMA20 vs EMA50) inferior a umbral dinámico."
    },
    "SIN_CRUCE": {
      "codigo_filtro": "FLT_SIG_001",
      "categoria": "RECHAZO_SEÑAL",
      "descripcion_normativa": "Tendencia fractal indefinida o neutral."
    },
    "MOMENTUM_DEBIL_RSI": {
      "codigo_filtro": "FLT_MOM_001",
      "categoria": "RECHAZO_CONFIRMACION",
      "descripcion_normativa": "RSI14 no confirma dirección de tendencia (Compra < 55, Venta > 45)."
    },
    "POKA_YOKE_POS_ABIERTA": {
      "codigo_filtro": "BLK_RISK_001",
      "categoria": "BLOQUEO_SEGURIDAD",
      "descripcion_normativa": "Anti-duplicado: ya existe posición viva con este Magic Number."
    },
    "JIDOKA_STOP": {
      "codigo_filtro": "BLK_ANDON_001",
      "categoria": "BLOQUEO_SEGURIDAD",
      "descripcion_normativa": "Parada de línea por slippage extremo o anomalía detectada."
    }
  }
}
```
**Nota de Implementación:** Este catálogo se construyó analizando estáticamente los `return None, 0, "STRING_MOTIVO"` en `evaluar_celula_dual()` y `evaluar_canales_m5_m30()` de `bot_sprint_20x_six_sigma.py` y `bot_gen1_fusion_v61.py`.

### 3.4 Esquema JSON Definitivo: `orden_trabajo.json` (Trigger de S1_PLAN)

```json
{
  "orden_id": "ORD-20261229-001",
  "fecha_emision_utc": "2026-12-29T12:00:00Z",
  "operador_id": "OPERADOR_PRINCIPAL",
  "dut_id_objetivo": "DUT_GEN1_V662_QUARANTINE",
  "fase_ejecucion": "F0_INVENTARIO_NIVEL_1",
  "nivel_trl_objetivo": 3,
  "pruebas_exigidas": ["T01", "T02", "T03", "T04"],
  "presupuesto_maximo_tokens_llm": 0,
  "instrucciones_especiales": "Ejecutar exclusivamente pruebas Smoke. No invocar LLMs. Validar integridad de requirements.txt y atomicidad de watchdog."
}
```

### 3.5 Controles Preventivos y Detectivos Obligatorios (Matriz de Riesgo Operacional P07)

Basado en DFMEA de proceso para la Fase F0:

| Modo de Fallo Potencial | Efecto | Control Preventivo (Antes) | Control Detectivo (Durante/Después) |
| :--- | :--- | :--- | :--- |
| Corrupción de `gen1_fusion_state.json` por kill abrupto (T04) | Pérdida de contadores (C10), imposibilidad de reanudar. | Exigir que el DUT use `os.replace()` con archivo `.tmp` (Ya implementado en `bot_gen1_fusion_v61.py` línea `guardar_estado()`). | Post-mortem: Validar que el JSON parsea correctamente tras el kill. Si falla, registrar incidente CAPA. |
| Fuga de memoria por `subprocess.Popen` iterativo en Sidecar | Crash del servidor VPS por agotamiento de RAM. | Usar `bufsize=1` y lectura línea por línea. Limitar buffer histórico en memoria del Sidecar a 100 líneas. | Monitorizar RSS del proceso Sidecar. Si supera 200MB, reinicio preventivo del Sidecar (no del DUT). |
| Colisión de Magic Number con instancia real en MT5 | Mezcla de datos financieros reales con experimentales. | El `registro_instancias.json` asigna Magic Numbers en rango reservado (ej. 99XXXXXX) exclusivo para cuarentena. | Query a `mt5.history_deals_get()` filtrando estrictamente por el Magic asignado antes de calcular métricas. |
| Ausencia de dependencias en `requirements.txt` (C5) | `ModuleNotFoundError` en T01, bloqueo de fase. | Análisis estático previo con `pipreqs` o `ast` para extraer imports y comparar con `requirements.txt`. | Test T02 ejecuta `python -c "import X"` para cada dependencia listada. |

### 3.6 Pruebas de Verificación para Fase F0 (Checklist de Aceptación)

Para que la Fase F0 se declare cerrada (Gate de salida §16.8), deben superarse estas pruebas físicas, no teóricas:

1.  **Prueba de Idempotencia del Consolidador:** Ejecutar `archivero_consolidador.py` tres veces consecutivas sobre el mismo archivo `.csv` con offset `.marker`. Verificar que `logs/rechazos.csv` maestro no duplica filas.
2.  **Prueba de Inyección AST:** Ejecutar el Sidecar sobre `bot_gen1_fusion_v61.py`. Verificar en el stdout capturado que aparece `[EVAL_CANDIDATO]` exactamente una vez por ciclo de 10 segundos, sin que el archivo original en disco haya sido modificado (Validar SHA-256 pre y post ejecución).
3.  **Prueba de Resiliencia T04:** Provocar un fallo simulado en el DUT (ej. ruta MT5 incorrecta). Verificar que `ARRANCAR_GEN1_FUSION.bat` intenta reiniciar. Verificar que tras 3 intentos, el `pre_deployment_checklist.py` emite `taskkill /T` y retorna `{"pasado": False, "error_tipo": "C7_WATCHDOG_INFINITO"}`.
4.  **Prueba de Pureza de Cuarentena:** Verificar que ningún archivo dentro de `planta_core/` importa `xm_forex.strategy`, `xm_forex.decide` ni `xm_forex.backtest`. La planta orquesta; no calcula indicadores.

---

## OBJETIVO 4: INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT (ACOPLAMIENTO FÍSICO)

Esta sección define cómo la Planta (específicamente el módulo `planta_core/`) interactúa con los archivos reales del repositorio sin violar la cuarentena de producción ni contaminar la planta con lógica de dominio.

### 4.1 Topología de Integración: El Patrón Sidecar-Wrapper

La Planta NO modificará `main.py` ni `config.json` para sus operaciones de auditoría. Se establece una topología de capas concéntricas:

1.  **Núcleo (Intacto):** `xm_forex/` y `main.py`. Representan el Sistema de Estudio y el DUT base.
2.  **Capa Experimental (Cuarentena):** `experimento_tiro_unico_500/`. Contiene los DUTs candidatos.
3.  **Capa de Orquestación (Planta):** `planta_core/`. Contiene el Sidecar, el Oráculo y el Archivero.
4.  **Capa de Configuración (Inyección):** `config_producto/`. Contiene los JSONs que parametrizan la ejecución.

**Flujo de Integración Detallado:**

```text
[orden_trabajo.json] -> [Archivero (S1)] -> Genera expediente_ciclo.json
       |
       v
[Orquestador Sidecar (S4)]
       |-- Lee registro_instancias.json (Obtiene ruta DUT y Magic Number)
       |-- Lee catalogo_filtros_dut.json (Congela mapeo con MappingProxyType)
       |-- Lee código fuente del DUT (ej. bot_gen1_fusion_v61.py) como texto
       |-- Aplica Inyección AST (Inserta nodos print('[EVAL_CANDIDATO]'))
       |-- Compila AST a objeto código ejecutable
       |-- Lanza subprocess.Popen(interprete .venv, stdin/stdout PIPE)
       |
       |-- Bucle de Lectura Stdout (No bloqueante):
       |     |-- Si linea contiene "[EVAL_CANDIDATO]": incrementa evaluaciones_totales
       |     |-- Si linea matchea substring en catalogo: llama rejection_logger.py
       |     |-- Si linea contiene "[WATCHDOG VPS]": alerta monitor_agotamiento
       |
       |-- rejection_logger.py escribe en logs/rechazos_magic_{MAGIC}.csv
       |
       v
[Archivero Consolidador (S6)]
       |-- Lee logs/rechazos_magic_*.csv usando patrón .marker (offset bytes)
       |-- Fusiona en logs/rechazos.csv maestro
       |-- Calcula Q05 = rechazos_log / (evaluaciones_totales - aceptados)
       |-- Actualiza BITACORA_KAIZEN.md con hash SHA-256 de la evidencia
```

### 4.2 Acoplamiento Específico por Archivo del Repositorio

| Archivo Repositorio | Rol en la Planta | Regla de Interacción Física |
| :--- | :--- | :--- |
| `main.py` | DUT Legacy / Escáner Base | **NO SE EJECUTA EN F0.** Reservado para TRL 7+. Si se ejecuta, debe ser vía `subprocess.run` aislado, nunca importado como módulo para evitar mutación de `CFG`. |
| `config.json` | Configuración Raíz | **SOLO LECTURA.** La Planta no lo edita. Si un challenger necesita config distinta, se le pasa un archivo temporal vía variable de entorno `DUT_CONFIG_PATH`, y el DUT debe programarse para leerlo (inyección mínima permitida en challengers nuevos, no en legacy). |
| `experimento_tiro_unico_500/*.py` | Artefactos Bajo Prueba (DUTs) | **OBJETIVOS DEL ORÁCULO.** Se ejecutan exclusivamente a través del Sidecar. Sus rutas de estado (ej. `estado_demo_m5.json`) deben ser interceptadas o copiadas a `logs/` post-ejecución para auditoría. |
| `logs/` | Repositorio de Evidencia | **LECTURA/ESCRITURA APEND-ONLY.** El Sidecar escribe CSVs aislados. El Consolidador fusiona. Prohibido borrar archivos históricos. Prohibido sobrescribir. |
| `tests/test_etapa5.py` | Regression Suite Base | **EJECUTADO POR EL ORÁCULO (T05-T14).** El Oráculo invocará `pytest tests/test_etapa5.py --json-report` para obtener resultados estructurados. Nota crítica: Este archivo muta `risk.CFG`. Debe ejecutarse en un proceso hijo completamente aislado para no contaminar el Sidecar. |
| `research/aduana_archivero.py` | Gate de Admisión (S3) | **REFACORIZADO Y ADOPTADO.** Se integra en `planta_core/`. Se corrige el falso positivo de Lista Roja aplicando Regex `\b` aprobado por Tracks 1, 2 y 3. Se conecta al `registro_hipotesis.json` existente. |
| `requirements.txt` | Contrato de Infraestructura (T02) | **SOBRESCRITO DURANTE F0.** El Constructor generará un `requirements.txt` definitivo basado en el análisis AST de imports del repositorio, asegurando que `MetaTrader5`, `scipy`, etc., estén presentes. |
| `ARRANCAR_GEN1_FUSION.bat` | Sujeto de Prueba T04 | **EJECUTADO Y MONITOREADO.** El Oráculo lo invoca para probar la resiliencia del Watchdog. No se usa para operación continua de la planta. |

### 4.3 Protocolo de Protección contra la Mutación de `xm_forex.settings.CFG`

Este es el riesgo de integración más alto identificado en la Ronda 10. Si la Planta o el Sidecar importan cualquier módulo de `xm_forex` que a su vez importe `settings.py`, se cargará `config.json` en memoria global.

**Directiva Inviolable [DECISIÓN DE PLANTA]:**
Todo código dentro de `planta_core/` (Oráculo, Sidecar, Archivero, Consolidador) tiene **estrictamente prohibido** utilizar sentencias `import xm_forex.*` o `from xm_forex import *`. 

Si el Oráculo necesita analizar estáticamente un archivo de `xm_forex` (por ejemplo, para contar imports en T02), debe hacerlo leyendo el archivo como texto plano y usando `ast.parse(texto)`, nunca importándolo en el runtime del Oráculo.

Si un test de la Regression Suite (ej. `test_etapa5.py`) requiere el entorno de `xm_forex`, el Oráculo debe lanzarlo mediante:
```python
subprocess.run(
    [sys.executable, "-m", "pytest", "tests/test_etapa5.py", "--json-report", "--json-report-file=logs/reporte_t05.json"],
    cwd=ROOT_REPO,
    capture_output=True,
    text=True,
    timeout=3600,
    env={**os.environ, "PYTHONPATH": str(ROOT_REPO)}
)
```
Esto garantiza que la mutación de `CFG` ocurra dentro del espacio de memoria del subproceso de pytest, el cual muere al terminar, dejando el entorno del Oráculo intacto y puro.

### 4.4 Gestión de Conflictos de `Magic Number` en Integración Continua

Para evitar que el Sidecar lea deals de ejecuciones manuales del Operador o de otros bots legacy (`oms_direct.py` usa `16022026`):

1.  El `registro_instancias.json` asignará Magic Numbers en un rango específico para la Planta (ej. `99000000` a `99999999`).
2.  Cuando el Constructor genere un nuevo Challenger (S3), el prompt del sistema inyectará obligatoriamente: `"Utiliza el Magic Number {magic_asignado} provisto en el contexto. Prohibido hardcodear valores anteriores."`
3.  El Red Team (S3) tendrá como instrucción explícita en su checklist de auditoría: `"Buscar declaraciones de MAGIC_NUMBER. Si el valor no coincide con el asignado en el expediente, emitir VEREDICTO: RECHAZADO por violación de aislamiento C1."`
4.  El Sidecar, al parsear `history_deals_get()`, filtrará estrictamente por el Magic Number definido en `registro_instancias.json` para esa sesión específica.

### 4.5 Tratamiento de Archivos de Estado Persistente (Prevención de C10)

Los DUTs en `experimento_tiro_unico_500/` persisten estado en JSONs (ej. `gen1_fusion_state.json`, `sprint_20x_state.json`). El defecto C10 advierte sobre contaminación tras reinicio.

**Protocolo de Integración para el Archivero:**
Antes de iniciar S4 (Ejecución vía Sidecar), el Archivero debe:
1.  Identificar la ruta de estado del DUT objetivo (definida en `registro_instancias.json` -> `contrato_salida_esperado.ruta_estado`).
2.  Si existe, calcular su hash SHA-256 y copiarlo a `logs/backups_estado/pre_run_{timestamp}_{dut_id}.json`.
3.  Tras la ejecución (o crash/T04), calcular el hash del archivo de estado resultante.
4.  Si el Sidecar reporta un reinicio por Watchdog, comparar el estado pre y post para verificar que los contadores (`deals_contados`, `cartucho_mxn`) no sufrieron saltos espurios o reseteos a cero. Esta comparación se registra como evidencia de T08.

---

## VEREDICTO FINAL Y PRÓXIMO PASO INMEDIATO (FASE F0)

[DECISIÓN DE PLANTA]

La Ronda 10 de Track 1 cierra las brechas arquitectónicas dejadas por la Ronda 09 y resuelve las colisiones físicas entre los Tracks 2 y 3 frente a la realidad del repositorio `XM_Forex_Scanner_Final`.

1.  **Síntesis Normativa Terminal:** Se ratifica la poda de burocracia documental de Track 2 (no generar matrices descriptivas vacías), pero se impone la obligatoriedad de los **esquemas JSON contractuales** (`registro_instancias.json`, `catalogo_filtros_dut.json`) desde el minuto cero, refutando la idea de que la planificación ISO es "Muda". Se adopta la fontanería de Track 3, pero se sustituye su enfoque invasivo de inyección de código por la **Interceptación AST No Invasiva**, cumpliendo simultáneamente con la matemática de Q05 y la pureza de cuarentena de v2.8.
2.  **Bloqueo Físico Identificado:** La mutabilidad global de `xm_forex.settings.CFG` y la colisión de Magic Numbers son defectos de clase C0 (Integridad comprometida) si no se gestionan mediante aislamiento de subprocesos estricto. Se prohíbe terminantemente la importación directa de módulos del dominio dentro de `planta_core/`.
3.  **Próximo Paso Físico Inmediato (Orden de Ejecución):**
    *   **Paso 1:** El Operador ejecuta el script de inicialización de directorios (`planta_init.py`) para crear `config_producto/`, `logs/capa/`, `planta_core/`.
    *   **Paso 2:** El Constructor genera los 3 esquemas JSON base (`orden_trabajo.json`, `registro_instancias.json`, `catalogo_filtros_dut.json`) poblándolos con los datos extraídos en la Sección 3 de este informe.
    *   **Paso 3:** El Constructor reescribe `requirements.txt` con las 8 dependencias críticas identificadas en la Sección 2.3.
    *   **Paso 4:** El Oráculo ejecuta T02 (validación de imports) y T04 (intercepción de Watchdog con `taskkill /T`).
    *   **Paso 5:** Solo tras superar T02 y T04, se autoriza el consumo de tokens LLM para la Fase B.

Fin del Informe de Auditoría Principal — Track 1, Ronda 10.