# Track 1 — Auditoría, Normativa e Integración — Iteración 11
- **Fecha:** 2026-12-28 17:43:22
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `197,006`

---

# TRACK 1 — AUDITORÍA, NORMATIVA E INTEGRACIÓN — ITERACIÓN 11 (RONDA 11)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 10 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO: DECLARACIÓN DE ROL Y ALCANCE TERMINAL

[DECISIÓN DE PLANTA] Soy el Auditor Principal de Sistemas e Ingeniería Normativa (Track 1). Mi función exclusiva es garantizar que la Planta de I+D+i Industrial cumpla con los estándares de ingeniería de sistemas (ISO/IEC/IEEE 15288), calidad (ISO 9001), innovación (ISO 56002) y control estadístico (NIST SPC) definidos en el Plano Maestro v2.8.

**Regla de Oro Aplicada:** Prohibido resumir, compactar o dar respuestas cortas. Este documento constituye un tratado técnico exhaustivo, profundo, detallado y accionable.
**Pureza de Planta:** No se propone, evalúa ni modifica ninguna regla de estrategia financiera, parámetro de trading, umbral de riesgo de mercado ni lógica de dominio del DUT. Todo análisis se restringe a la topología de ejecución, integridad de telemetría, contratos de interfaz, prevención de defectos físicos y gobernanza industrial.

En esta Ronda 11, se ejecuta una auditoría cruzada terminal sobre las entregas de Track 2 (Viabilidad TOC) y Track 3 (Ingeniería de Construcción) de la Ronda 10. Se resuelven las colisiones físicas entre ambos tracks, se emiten los esquemas JSON definitivos para la Fase F0 y se establece la arquitectura de integración inmutable con el repositorio `XM_Forex_Scanner_Final`, corrigiendo errores matemáticos y normativos introducidos por ambos tracks en la iteración anterior.

---

## OBJETIVO 1: AUDITORÍA EXHAUSTIVA CRUZADA (TRACK 2 Y TRACK 3 vs. PLANO MAESTRO v2.8 vs. REPOSITORIO FÍSICO)

### 1.1 Auditoría Determinista sobre Track 2 (Ronda 10): Veto a la Degradación Normativa y Errores de Física de Procesos

Track 2 aplica Teoría de Restricciones (TOC) y Lean Manufacturing para podar burocracia. Su diagnóstico sobre el teatro normativo prematuro es parcialmente correcto bajo TRL 2, pero comete errores graves al confundir "documentación decorativa" con "contratos de interfaz deterministas" y al proponer soluciones físicamente inviables en el entorno Windows/VPS del repositorio.

| Propuesta Track 2 R10 | Veredicto Track 1 (Normativo/Físico) | Justificación Industrial Rigurosa (ISO 15288 / ISO 9001 / Física de Repositorio) |
| :--- | :--- | :--- |
| **Veto a Matriz de Trazabilidad (§16.4) hasta TRL 5. Sustitución por tests Python** | **VETO RECHAZADO PARCIALMENTE.** | Track 2 confunde la *población de evidencias* con la *definición del esquema*. La ISO 9001 §8.1 exige planificar controles antes de ejecutar. Los tests Python (`pytest`) son evidencia dinámica, pero no constituyen una matriz de trazabilidad normativa. Un test puede pasar sin cubrir un requisito ISO si no está mapeado. Se aprueba diferir la *verificación poblada*, pero se exige la *arquitectura del schema JSON* vacía desde F0. Sin el contenedor, no hay dónde volcar la evidencia cuando TRL 5 lo exija. |
| **Parche físico estático de 1 línea `[EVAL_CANDIDATO]` en DUT Gen1 (bot_gen1_fusion_v61.py)** | **CONTRADICCIÓN FÍSICA CON CONTRATOS v2.8 (§3.2).** | El Contrato 5 del DUT (§3.2) dicta: "Aislamiento de Entorno: Cero escritura fuera de su directorio asignado". Inyectar código Python directamente en `bot_gen1_fusion_v61.py` viola la cuarentena de producción. Track 2 resuelve un problema matemático (Q05=0) creando un defecto de proceso (violación de aislamiento y modificación de artefacto bajo prueba). La solución debe ser externa (wrapper/sidecar mediante inyección AST en memoria), no invasiva en disco. |
| **T04 usando `taskkill /F /T /PID` sobre `subprocess.Popen`** | **APROBADO COMO CONTROL DETECTIVO, NO PREVENTIVO. REQUIERE AJUSTE FÍSICO.** | Destruir el árbol de procesos es un Andon reactivo. Cumple con verificar C7 (Watchdog infinito). Sin embargo, Track 2 asume que `subprocess.Popen` sobre un script Python heredará el PID del `.bat`. Si el Oráculo ejecuta el script Python directamente (bypaseando `ARRANCAR_GEN1_FUSION.bat`), `taskkill /T` matará el script pero no limpiará instancias huérfanas de MT5 si el crash ocurrió durante `mt5.initialize()`. Falta validación de atomicidad post-mortem sobre `logs/gen1_fusion_state.json`. |
| **Aumento de presupuesto a 75,000 tokens para Fase A** | **RECHAZADO POR VIOLACIÓN DE GOBERNANZA FINANCIERA.** | Track 2 infla el presupuesto basándose en la asunción de que los LLMs fallarán. Esto penaliza la eficiencia y viola el principio de Lean (eliminar desperdicio). El límite de 50,000 tokens de Track 3 es correcto como Circuit Breaker duro. Si se requieren más tokens, el proceso debe abortarse y rediseñarse (CAPA), no simplemente ampliar el presupuesto por pesimismo. |
| **Generación algorítmica de Magic Numbers (`90000000 + hash % 999999`)** | **APROBADO CON RESTRICCIÓN DE DETERMINISMO.** | Resuelve C10 (Contadores contaminados). Sin embargo, usar `hash()` en Python es no determinista entre sesiones debido a `PYTHONHASHSEED` (aleatorizado por defecto desde Python 3.3). Debe usarse `hashlib.sha256(id_expediente.encode()).hexdigest()` convertido a entero módulo 999999 para garantizar reproducibilidad técnica (Q03). |

### 1.2 Auditoría Determinista sobre Track 3 (Ronda 10): Colisiones Críticas, Errores Matemáticos y Violaciones de Integración

Track 3 provee la fontanería operativa y la contabilidad de tokens, pero introduce vectores de fallo matemáticos y arquitectónicos que colisionan frontalmente con la física del repositorio y con las decisiones de Track 2.

| Propuesta Track 3 R10 | Veredicto Track 1 (Normativo/Físico) | Justificación Industrial Rigurosa (Colisiones de Código / ISO 56002 / Estadística) |
| :--- | :--- | :--- |
| **Prohibición absoluta de modificar DUTs legacy. Conteo dual basado en logs existentes** | **COLISIÓN DIRECTA CON TRACK 2 Y ERROR MATEMÁTICO.** | Track 3 prohíbe inyectar `[EVAL_CANDIDATO]`. Sin embargo, los logs existentes (`stdout`) no distinguen entre "evalué y rechacé" y "estaba durmiendo 10 segundos" (`time.sleep(10.0)` en `bot_gen1_fusion_v61.py`). Sin token de evaluación, el denominador de Q05 es ruido estocástico. Track 3 condena la métrica Q05 a ser incalculable por dogmatismo de pureza mal entendida. La pureza se mantiene vía inyección AST en memoria (Sidecar), no prohibiendo la medición. |
| **Fórmula P08_DSR implementada en `token_accounting.py`** | **ERROR MATEMÁTICO GRAVE. USO INCORRECTO DEL DSR.** | Track 3 define `P08_DSR = Σ(DSR_i) / (Tokens/1M)`. El Deflated Sharpe Ratio (DSR) de Bailey & López de Prado devuelve una **probabilidad** (valor entre 0 y 1) de que el Sharpe Ratio observado sea mayor que el máximo esperado por azar tras `n_trials`. Sumar probabilidades (`Σ(DSR_i)`) carece de sentido estadístico. No se suman p-valores ni probabilidades de falsación. Además, calcular DSR requiere conocer la varianza del estimador de Sharpe, skewness y kurtosis de los retornos, datos que el router de tokens no posee en tiempo real. Esta implementación es pseudo-ciencia que institucionaliza el error. |
| **Presupuesto Fase A = 48,600 tokens (Tabla 4.1)** | **VIOLACIÓN DEL CIRCUIT BREAKER PROPIO.** | Track 3 establece un límite de 50,000 tokens pero presupuesta 48,600, dejando un margen de error del 2.8%. Cualquier reintento por HTTP 429 o fallo de Pytest romperá el Circuit Breaker financiero. El presupuesto debe acotarse a 35,000 tokens con reserva de 15,000 para contingencias, tal como exige la gestión de riesgos (P07). |
| **`llm_router.py` consumiendo cuota en `gobernanza_tokens.json` con `os.replace()`** | **AUSENCIA DE VALIDACIÓN SCHEMA Y MANEJO DE ERRORES ATÓMICOS.** | Track 3 muestra código que lee, modifica y escribe JSON con `os.replace()`. Es atómico a nivel de sistema operativo (correcto), pero no valida el esquema de entrada/salida. Si el archivo se corrompe a nivel de disco o un LLM inyecta una estructura inesperada, `json.loads` fallará y el router crasheará sin abrir CAPA. Falta `jsonschema.validate()`. |
| **FSM S1-S6 completo en Fase B (Tabla 3.2)** | **PREMATURO BAJO ESCALABILIDAD TRL (§16.5).** | v2.8 §16.5 define que en TRL 3-4 solo operan P01, P02, P03, P07, P08. Ejecutar el ciclo S2 (Explorador) y S3 (Red Team) completos antes de que T01-T04 sean estables viola la escalabilidad por TRL. Track 3 enciende motores LLM costosos sobre un chasis que aún no pasa pruebas Smoke. |

### 1.3 Auditoría Física Directa: Contradicciones Terminales entre v2.8 y el Repositorio Real

Se audita el repositorio `XM_Forex_Scanner_Final` contra los requisitos del Plano Maestro v2.8. Los hallazgos de la Ronda 10 se ratifican y se añaden defectos físicos adicionales descubiertos en la revisión profunda de Ronda 11.

#### 1.3.1 Defecto Físico Terminal: Mutabilidad Global de `xm_forex.settings.CFG` (Ratificado)
**Requisito v2.8:** §2.1 Separación entre Entorno Físico y Planta. §3.2 Contrato 1.
**Realidad Física:** `xm_forex/settings.py` carga `config.json` al momento del `import` mediante `CFG = load_config()`. Esta variable es un diccionario global mutable. En `tests/test_etapa5.py`, líneas como `risk.CFG["account"].update({...})` mutan el estado global.
**Veredicto Track 1:** Ratificado. El Sidecar NO debe importar módulos de `xm_forex` directamente para evaluar el DUT. Debe ejecutar el DUT como un subproceso aislado (`subprocess.Popen`) con variables de entorno que apunten a configuraciones de cuarentena. Importar `xm_forex` contamina el espacio de nombres del Oráculo.

#### 1.3.2 Colisión Catastrófica de Magic Numbers (Ampliada)
**Requisito v2.8:** §B.1 Defecto C1, C14.
**Realidad Física:** Además de las colisiones documentadas en Ronda 10, se detecta que `auditoria_sdca_control.py` define `MAGIC_20X = 16022026`, mientras que `bot_sprint_20x_six_sigma.py` define `MAGIC_20X = 20262020`. Dos archivos en el mismo directorio experimental usan la misma constante con valores distintos.
**Veredicto Track 1:** Esto demuestra empíricamente que los Magic Numbers no pueden ser gestionados por los desarrolladores del DUT. Deben ser inyectados por la Planta. La fórmula de Track 2 es correcta en intención pero errónea en implementación (`hash()` vs `hashlib`).

#### 1.3.3 Violación de Contrato de Rejection Logging (§8.4) y Error de Track 3
**Requisito v2.8:** §8.4 exige escribir cada rechazo en `logs/rechazos.csv` con esquema fijo.
**Realidad Física:** Ninguno de los archivos en `experimento_tiro_unico_500/` implementa este contrato. `bot_gen1_fusion_v61.py` retorna tuplas donde el índice 1 es `0` (señal nula) y el índice 2 es un string (ej. `"FUERA_DIAS_PARETO"`).
**Veredicto Track 1:** Track 3 propuso leer logs existentes; Track 2 propuso inyectar `print`. Ambos fallan en estandarizar. La solución de Track 1 (Inyección AST + Wrapper de Captura de Stdout) es la única que cumple el contrato sin violar la cuarentena.

#### 1.3.4 Drift de Versiones (Defecto C24 Confirmado)
**Requisito v2.8:** §B.1 C24 exige fuente única de versión.
**Realidad Física:** `xm_forex/__init__.py` dice "6.0.0", `config.json` dice "v19.1...", `bot_gen1_fusion_v61.py` dice "v66.2".
**Veredicto Track 1:** El `registro_instancias.json` propuesto debe incluir un campo `version_codigo_hash_sha256` calculado sobre el archivo exacto a ejecutar, ignorando los strings internos del código.

---

## OBJETIVO 2: EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL (BRECHAS FÍSICAS)

### 2.1 Arquitectura de Directorios y Creación Idempotente

El Plano Maestro v2.8 asume directorios inexistentes. Track 3 omitió el mecanismo de creación. Track 2 asumió que el Operador lo haría manualmente. La planta requiere un inicializador determinista.

**Implementabilidad:** Se debe crear `planta_core/init_workspace.py`. Este script no genera lógica, solo estructura. Debe ser idempotente (ejecutable N veces sin efectos secundarios).

| Directorio v2.8 | Estado en Repositorio | Acción Requerida (Script `init_workspace.py`) |
| :--- | :--- | :--- |
| `config_producto/` | AUSENTE | `Path.mkdir(parents=True, exist_ok=True)` |
| `logs/capa/` | AUSENTE | `Path.mkdir(parents=True, exist_ok=True)` |
| `logs/msa/` | AUSENTE | `Path.mkdir(parents=True, exist_ok=True)` |
| `logs/evidencias/` | AUSENTE | `Path.mkdir(parents=True, exist_ok=True)` |
| `planta_core/` | AUSENTE | `Path.mkdir(parents=True, exist_ok=True)` |

### 2.2 Viabilidad del Sidecar sobre Windows/VPS y el Problema del Watchdog

Track 2 identificó correctamente que `ARRANCAR_GEN1_FUSION.bat` usa `goto LOOP` y `timeout /t 10 /nobreak >nul`. Track 3 intentó envolverlo con `subprocess.Popen`.
**Brecha Física:** Si el Oráculo ejecuta el `.bat`, pierde el control del PID interno del script Python. Si ejecuta el `.py` directamente, ignora el watchdog del `.bat` y debe reimplementarlo.
**Implementabilidad:** El Oráculo **nunca** ejecutará el `.bat`. El Oráculo ejecutará el script Python objetivo (`bot_gen1_fusion_v61.py`) envuelto en `t04_watchdog_wrapper.py` (propuesto por Track 2, corregido por Track 1). El wrapper actuará como el watchdog, pero con límites finitos (C7) y captura de telemetría.

### 2.3 Brecha de Dependencias (Defecto C5 Ampliado)

El archivo `requirements.txt` actual pesa 88 bytes. Basado en las importaciones físicas del código auditado, faltan dependencias críticas.
**Implementabilidad:** Un redeploy limpio fallará inmediatamente. Track 3 incluyó "Sobrescribir requirements.txt" en su tabla de flujo, pero no especificó el contenido ni el método de extracción.
**Corrección Track 1:** El Archivero debe ejecutar un análisis estático previo usando `ast.parse` sobre todos los archivos `.py` del repositorio para extraer nodos `ast.Import` y `ast.ImportFrom`, deducir los nombres de paquetes de nivel superior y generar un `requirements.txt` canónico en `config_producto/requirements_planta.txt`. No se confiará en herramientas externas como `pipreqs` que pueden fallar en entornos restrictivos.

---

## OBJETIVO 3: FORTALECIMIENTO BAJO ESTÁNDARES REALES (ESQUEMAS Y CONTROLES DEFINITIVOS)

Para resolver las contradicciones entre Track 2 y Track 3, corregir los errores matemáticos de Track 3 y alinear la física del repositorio con v2.8, se emiten los siguientes artefactos normativos terminales.

### 3.1 Resolución del Conflicto Matemático de Q05: Interceptación AST No Invasiva (Refuta Track 2 y Track 3)

**Problema:** Track 2 exige inyectar `print("[EVAL_CANDIDATO]")` físicamente en el archivo del DUT (viola pureza/cuarentena). Track 3 prohíbe la inyección y confía en logs incompletos (hace Q05 incalculable).
**Solución Industrial (ISO/IEC 15288 - Proceso de Integración):** Modificación dinámica en memoria del AST (Abstract Syntax Tree) del DUT **por parte del Sidecar**, antes de la ejecución, sin tocar el archivo físico en disco.

El Sidecar cargará el código fuente del DUT como string, usará `ast.parse()`, inyectará un nodo `ast.Expr(value=ast.Call(func=ast.Name(id='print'), args=[ast.Constant(value='[EVAL_CANDIDATO] ciclo_evaluacion_iniciado')]))` al inicio del bucle principal o de las funciones de evaluación, compilará con `compile()` y ejecutará con `exec()` en un namespace aislado.

**Ventaja:** El archivo `bot_gen1_fusion_v61.py` permanece inalterado en disco (cumple cuarentena). El contador Q05 funciona físicamente (cumple matemáticas).

### 3.2 Corrección Matemática Terminal: Productividad Científica (P08) y el Error del DSR

Track 3 cometió un error grave al intentar sumar probabilidades DSR. La métrica P08 (Productividad científica: Descubrimientos replicados / millón de tokens) definida en §15.2.D no se pondera sumando DSRs.

**Fundamento Estadístico (Bailey & López de Prado, The Deflated Sharpe Ratio):**
El DSR responde a la pregunta: "¿Cuál es la probabilidad de que el Sharpe Ratio observado sea falso, dado que se realizaron N pruebas?". Es un ajuste de significancia estadística, no un multiplicador de valor lineal.

**Fórmula Correcta de P08 para la Planta:**
La productividad no se ajusta multiplicando tokens por DSR. Se ajusta filtrando hipótesis. Una hipótesis cuyo DSR indica que es estadísticamente indistinguible del ruido (ej. p-value del DSR > 0.05) **no cuenta como descubrimiento válido** en el numerador de P08, independientemente de cuántos tokens se gastaron en ella.

$$P08 = \frac{N_{descubrimientos\_replicados\_con\_DSR\_significativo}}{Tokens_{totales} / 1,000,000}$$

Donde $N_{descubrimientos}$ solo incrementa si la hipótesis pasa el Gate Estadístico (Simulación) y el cálculo de DSR/PBO sobre el Golden Set Virgen confirma que la selección múltiple no explica el resultado. Los tokens gastados en hipótesis espurias se mantienen en el denominador como costo de aprendizaje (desperdicio medido), no se anulan artificialmente.

### 3.3 Esquema JSON Definitivo: `registro_instancias.json` (Contrato S1_PLAN)

Este archivo es la Fuente Única de Verdad para el Oráculo y el Sidecar. Resuelve la colisión de Magic Numbers (C1) y el Drift de Versiones (C24). Corrige el error de `hash()` de Track 2.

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
      "algoritmo_magic": "90000000 + (int(hashlib.sha256(dut_id.encode()).hexdigest(), 16) % 999999)",
      "version_codigo_hash_sha256": "PENDIENTE_CALCULO_ARCHIVERO",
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
        "formato_rechazos": "csv_sidecar_inyectado_ast"
      }
    }
  }
}
```
**Control Preventivo (P03 Control de Cambios):** Cualquier modificación a este JSON requiere validación de Schema Draft-07 por el Archivero antes de que el Oráculo inicie S4.

### 3.4 Esquema JSON Definitivo: `catalogo_filtros_dut.json` (Contrato §8.4)

Resuelve la falta de Rejection Logging estructurado (C3). Mapea los strings impresos por el DUT (capturados por el Sidecar) a códigos estandarizados para el consolidador. Extraído mediante análisis estático de los `return None, 0, "STRING_MOTIVO"` en `evaluar_celula_dual()` y `evaluar_canales_m5_m30()`.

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

### 3.5 Esquema JSON Definitivo: `gobernanza_tokens.json` (Corrección de Presupuesto Track 3)

Track 3 presupuestó 48,600 tokens para Fase A, dejando un margen del 2.8% respecto al límite de 50,000. Esto viola la gestión de riesgos (P07). El presupuesto base se reduce a 35,000, con una reserva de contingencia explícita de 15,000.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.0",
  "fase_a_construccion": {
    "presupuesto_base_tokens": 35000,
    "reserva_contingencia_tokens": 15000,
    "limite_absoluto_circuit_breaker": 50000,
    "nota": "Si se consume la reserva, se abre CAPA obligatoria por ineficiencia de construcción."
  },
  "fase_b_operacion_continua": {
    "limite_por_ciclo_expediente_tokens": 21500,
    "limite_diario_proveedores_renovables": 700000
  },
  "cuotas_proveedor": {
    "100milionseek": {"rol": "CONSTRUCTOR", "bolsa_total": 100000000, "usado": 0},
    "dahl_ds": {"rol": "CONSTRUCTOR_ALTERNO", "bolsa_total": 100000000, "usado": 0},
    "crowllm_ds": {"rol": "EXPLORADOR", "limite_diario": 350000, "usado_hoy": 0},
    "xkiro_max": {"rol": "RED_TEAM", "limite_diario": 350000, "usado_hoy": 0}
  },
  "circuit_breakers": {
    "activar_andon_si_supera_limite_absoluto": true,
    "pausa_fsm_si_http_429_consecutivos": 3
  }
}
```

### 3.6 Esquema JSON Definitivo: `orden_trabajo.json` (Trigger de S1_PLAN)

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
  "instrucciones_especiales": "Ejecutar exclusivamente pruebas Smoke. No invocar LLMs. Validar integridad de requirements.txt y atomicidad de watchdog. Usar inyección AST para telemetría Q05."
}
```

### 3.7 Controles Preventivos y Detectivos Obligatorios (Matriz de Riesgo Operacional P07)

Basado en DFMEA de proceso para la Fase F0, corrigiendo las omisiones de Track 3:

| Modo de Fallo Potencial | Efecto | Control Preventivo (Antes) | Control Detectivo (Durante/Después) |
| :--- | :--- | :--- | :--- |
| Corrupción de `gen1_fusion_state.json` por kill abrupto (T04) | Pérdida de contadores (C10), imposibilidad de reanudar. | Exigir que el DUT use `os.replace()` con archivo `.tmp` (Ya implementado en `bot_gen1_fusion_v61.py` línea `guardar_estado()`). | Post-mortem: Validar que el JSON parsea correctamente tras el kill. Si falla, registrar incidente CAPA Clase C2. |
| Fuga de memoria por `subprocess.Popen` iterativo en Sidecar | Crash del servidor VPS por agotamiento de RAM. | Usar `bufsize=1` y lectura línea por línea. Limitar buffer histórico en memoria del Sidecar a 100 líneas. | Monitorizar RSS del proceso Sidecar. Si supera 200MB, reinicio preventivo del Sidecar (no del DUT). |
| Colisión de Magic Number con instancia real en MT5 | Mezcla de datos financieros reales con experimentales. | El `registro_instancias.json` asigna Magic Numbers mediante SHA-256 determinista en rango reservado (99XXXXXX). | Query a `mt5.history_deals_get()` filtrando estrictamente por el Magic asignado antes de calcular métricas. |
| Ausencia de dependencias en `requirements.txt` (C5) | `ModuleNotFoundError` en T01, bloqueo de fase. | Análisis estático previo con `ast` para extraer imports y comparar con `requirements.txt` (implementado en `init_workspace.py`). | Test T02 ejecuta `python -c "import X"` para cada dependencia listada. |
| Error matemático en cálculo de P08 (Suma de DSRs) | Institucionalización de métricas falsas (C19). | Prohibición estricta de sumar probabilidades DSR. Uso de filtro binario (Significativo / No Significativo) para el numerador de P08. | Auditoría de Red Team sobre fórmulas en `token_accounting.py` antes de despliegue. |

### 3.8 Pruebas de Verificación para Fase F0 (Checklist de Aceptación)

Para que la Fase F0 se declare cerrada (Gate de salida §16.8), deben superarse estas pruebas físicas, no teóricas:

1.  **Prueba de Idempotencia del Consolidador:** Ejecutar `archivero_consolidador.py` tres veces consecutivas sobre el mismo archivo `.csv` con offset `.marker`. Verificar que `logs/rechazos.csv` maestro no duplica filas.
2.  **Prueba de Inyección AST:** Ejecutar el Sidecar sobre `bot_gen1_fusion_v61.py`. Verificar en el stdout capturado que aparece `[EVAL_CANDIDATO]` exactamente una vez por ciclo de 10 segundos, sin que el archivo original en disco haya sido modificado (Validar SHA-256 pre y post ejecución).
3.  **Prueba de Resiliencia T04:** Provocar un fallo simulado en el DUT (ej. ruta MT5 incorrecta). Verificar que `t04_watchdog_wrapper.py` intenta reiniciar. Verificar que tras 3 intentos, emite `taskkill /T` y retorna `{"pasado": False, "error_tipo": "C7_WATCHDOG_INFINITO"}`.
4.  **Prueba de Pureza de Cuarentena:** Verificar que ningún archivo dentro de `planta_core/` importa `xm_forex.strategy`, `xm_forex.decide` ni `xm_forex.backtest`. La planta orquesta; no calcula indicadores.
5.  **Prueba de Determinismo de Magic Number:** Ejecutar el generador de Magic Numbers dos veces con el mismo `dut_id`. Verificar que el resultado es idéntico (refutando el uso de `hash()` nativo de Python).

---

## OBJETIVO 4: INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT (ACOPLAMIENTO FÍSICO)

Esta sección define cómo la Planta (específicamente el módulo `planta_core/`) interactúa con los archivos reales del repositorio sin violar la cuarentena de producción ni contaminar la planta con lógica de dominio.

### 4.1 Topología de Integración: El Patrón Sidecar-Wrapper

La Planta NO modificará `main.py` ni `config.json` para sus operaciones de auditoría. Se establece una topología de capas concéntricas:

1.  **Núcleo (Intacto):** `xm_forex/` y `main.py`. Representan el Sistema de Estudio y el DUT base.
2.  **Capa Experimental (Cuarentena):** `experimento_tiro_unico_500/`. Contiene los DUTs candidatos.
3.  **Capa de Orquestación (Planta):** `planta_core/`. Contiene el Sidecar, el Oráculo y el Archivero.
4.  **Capa de Configuración (Inyección):** `config_producto/`. Contiene los JSONs que parametrizan la ejecución.

### 4.2 Flujo de Integración Detallado y Contratos de Interfaz

```text
[orden_trabajo.json] -> [Archivero (S1)] -> Genera expediente_ciclo.json
       |
       v
[Orquestador Sidecar (S4)]
       |-- Lee registro_instancias.json (Obtiene ruta DUT y Magic Number SHA-256)
       |-- Lee catalogo_filtros_dut.json (Congela mapeo con MappingProxyType)
       |-- Lee código fuente del DUT (ej. bot_gen1_fusion_v61.py) como STRING
       |-- Aplica ast.parse() + Inyección de nodo print("[EVAL_CANDIDATO]")
       |-- Compila con compile()
       |-- Ejecuta con subprocess.Popen(env={"PLANTA_MAGIC_ID": "99000001"})
       |
       v
[Captura de Stdout en Tiempo Real]
       |-- Regex matching contra catalogo_filtros_dut.json
       |-- Escritura append-only en logs/rechazos_magic_99000001.csv
       |-- Conteo de [EVAL_CANDIDATO] para denominador Q05
       |
       v
[Archivero Consolidador (S6)]
       |-- Lee logs/rechazos_magic_*.csv usando offset .marker
       |-- Fusiona en logs/rechazos.csv maestro exigido por §8.4
       |-- Calcula Q05 = rechazos_con_log / (evaluaciones_totales - aceptados - errores)
```

### 4.3 Acoplamiento con Archivos Específicos del Repositorio

| Archivo Repositorio | Rol en la Planta | Mecanismo de Acoplamiento | Restricción de Pureza |
| :--- | :--- | :--- | :--- |
| `main.py` | Punto de entrada del Sistema de Estudio (Backtest/Simulación). | No se ejecuta durante pruebas de cuarentena de DUTs vivos. Solo usado por el Oráculo para tests de regresión de fontanería (`tests/test_etapa5.py`). | Prohibido importar en `planta_core/`. |
| `config.json` | Configuración raíz del sistema. | Ignorado por la Planta para ejecución de DUTs. La Planta inyecta `config_producto/perfiles_dut.json` vía variables de entorno o argumentos CLI si el DUT lo soporta. Si el DUT hardcodea la lectura de `config.json` (como hace `settings.py`), el Sidecar debe copiar un `config.json` de cuarentena temporal al directorio raíz antes de ejecutar, y restaurar el original después. | Prohibido modificar el `config.json` original en disco permanentemente. |
| `experimento_tiro_unico_500/` | Directorio de cuarentena de DUTs. | El Sidecar lee los archivos `.py` de aquí como texto plano para inyección AST. | Prohibido escribir logs de la planta dentro de este directorio. Todos los outputs van a `logs/`. |
| `logs/` | Almacén de telemetría. | El Archivero escribe `rechazos.csv`, `baseline_inmutable.json`, etc. aquí. | El Oráculo verifica que los DUTs no escriban fuera de este directorio (Contrato 5). |
| `tests/test_etapa5.py` | Suite de pruebas de fontanería. | El Oráculo ejecuta `pytest tests/test_etapa5.py` como parte de T01/T02. | No se añaden tests de estrategia de trading a este archivo. |
| `research/aduana_archivero.py` | Módulo de validación AST y Lista Roja existente. | El Oráculo lo invoca como librería para validar challengers generados en S3. | Se refuerzan las expresiones regulares con `\b` (word boundaries) para evitar falsos positivos (confirmado por Track 2). |

### 4.4 Protocolo de Aislamiento de Memoria y Prevención de Contaminación

Dado que `xm_forex.settings.CFG` es un objeto global mutable, si el Oráculo (escrito en Python) importara cualquier módulo de `xm_forex` para inspeccionarlo, el estado de `CFG` quedaría fijado en memoria para el resto del ciclo de vida del proceso del Oráculo.

**Regla Inviolable:** El módulo `planta_core/` **nunca** contendrá declaraciones `import xm_forex.*`. Toda interacción con el código del DUT se realizará mediante:
1.  Análisis estático puro (lectura de archivos como texto, parsing con `ast`).
2.  Ejecución en subprocesos aislados (`subprocess.Popen`), donde el intérprete hijo carga `xm_forex` en su propio espacio de memoria, que es destruido al finalizar el proceso.

---

## VEREDICTO FINAL Y PRÓXIMO PASO INMEDIATO

[DECISIÓN DE PLANTA]

1.  **Síntesis Terminal Ronda 11:** Track 2 demostró viabilidad física pero cayó en el error de modificar artefactos bajo prueba y usar funciones no deterministas (`hash()`). Track 3 demostró capacidad de fontanería pero cometió errores matemáticos graves (suma de probabilidades DSR) y dogmatismo de pureza que impedía la medición (bloqueo de inyección AST). Track 1 fusiona ambos aprendizajes: Inyección AST en memoria (pureza + medición), generación determinista de Magic Numbers (SHA-256), corrección de la fórmula P08 (filtro binario, no suma) y presupuestos con reservas de contingencia reales.
2.  **Veto Definitivo al Teatro Matemático:** Queda terminantemente prohibido sumar valores de DSR o PBO como si fueran métricas lineales de productividad. El DSR es una compuerta estadística binaria (Significativo / No Significativo) que filtra el numerador de P08, no un multiplicador del denominador.
3.  **Resolución de Telemetría Q05:** Se aprueba la inyección AST dinámica en memoria por parte del Sidecar. Refuta la inyección física en disco de Track 2 y el conteo ciego de Track 3.
4.  **Economía de Tokens Ajustada:** El límite de Fase A se fija estrictamente en 50,000 tokens totales, divididos en 35,000 de presupuesto base y 15,000 de reserva de contingencia gestionada por `gobernanza_tokens.json`.
5.  **Próximo Paso Físico Inmediato (Hoy):**
    *   **Paso 1:** El Operador crea la estructura de directorios `planta_core/` y `config_producto/` ejecutando `planta_core/init_workspace.py`.
    *   **Paso 2:** El Archivero genera `registro_instancias.json` utilizando la fórmula `hashlib.sha256` para los Magic Numbers.
    *   **Paso 3:** El Constructor genera `planta_core/t04_watchdog_wrapper.py` y `planta_core/sidecar_ast_injector.py` consumiendo los primeros tokens de la bolsa base (35,000).
    *   **Paso 4:** El Oráculo ejecuta T01 y T02 contra `bot_gen1_fusion_v61.py` mediante el Sidecar. Si falla, abre registro en `logs/capa/{id}.json` y aborta. No avanza a S2.