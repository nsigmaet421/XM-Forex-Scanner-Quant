# Track 1 — Auditoría, Normativa e Integración — Iteración 12
- **Fecha:** 2026-12-28 17:46:05
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `197,806`

---

# TRACK 1 — AUDITORÍA, NORMATIVA E INTEGRACIÓN — ITERACIÓN 12 (RONDA 12)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 11 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO: DECLARACIÓN DE ROL Y ALCANCE TERMINAL RONDA 12

[DECISIÓN DE PLANTA] Soy el Auditor Principal de Sistemas e Ingeniería Normativa (Track 1). Mi función exclusiva es garantizar que la Planta de I+D+i Industrial cumpla con los estándares de ingeniería de sistemas (ISO/IEC/IEEE 15288), calidad (ISO 9001), innovación (ISO 56002) y control estadístico (NIST SPC) definidos en el Plano Maestro v2.8.

**Regla de Oro Aplicada:** Prohibido resumir, compactar o dar respuestas cortas. Este documento constituye un tratado técnico exhaustivo, profundo, detallado y accionable.
**Pureza de Planta:** No se propone, evalúa ni modifica ninguna regla de estrategia financiera, parámetro de trading, umbral de riesgo de mercado ni lógica de dominio del DUT. Todo análisis se restringe a la topología de ejecución, integridad de telemetría, contratos de interfaz, prevención de defectos físicos y gobernanza industrial.

En esta Ronda 12, se ejecuta la auditoría cruzada terminal sobre las entregas de Track 2 (Viabilidad TOC) y Track 3 (Ingeniería de Construcción) de la Ronda 11. Se resuelve definitivamente la colisión arquitectónica entre Inyección AST Dinámica (Track 1 R11), Parcheo Estático en Rama Cuarentena (Track 2 R11) y Conteo Dual/Parcheo Reversible (Track 3 R11). Se emiten los esquemas JSON definitivos para la Fase F0, corrigiendo errores matemáticos residuales, y se establece la arquitectura de integración inmutable con el repositorio físico real.

---

## OBJETIVO 1: AUDITORÍA EXHAUSTIVA CRUZADA (TRACK 2 Y TRACK 3 R11 vs. PLANO MAESTRO v2.8 vs. REPOSITORIO FÍSICO)

### 1.1 Auditoría Determinista sobre Track 2 (Ronda 11): Veto al Parcheo Estático por Violación de Contrato de Aislamiento

Track 2 vetó correctamente la inyección AST dinámica en memoria propuesta por Track 1 en Ronda 10, argumentando que ejecutar código con imports de `MetaTrader5` vía `exec()` destruye el aislamiento físico. Sin embargo, su solución alternativa (Parcheo Estático en Rama de Cuarentena) introduce una violación normativa superior.

| Propuesta Track 2 R11 | Veredicto Track 1 (Normativo/Físico) | Justificación Industrial Rigurosa (ISO 15288 / Física de Repositorio) |
| :--- | :--- | :--- |
| **Parcheo estático de 1 línea (`print("[EVAL_CANDIDATO]")`) en rama `cuarentena_f0_eval`** | **VETADO TERMINALMENTE.** Viola §3.2 Contrato 5 del DUT ("Aislamiento de Entorno: Cero escritura fuera de su directorio asignado") y §10.4 ("La verificación de hitos debe ser física"). | Modificar el archivo fuente del DUT, incluso en una rama aislada, altera el hash SHA-256 del artefacto bajo prueba. Si el DUT cambia, la evidencia generada pertenece a un DUT distinto. La planta valida el DUT *tal como existe*, no una versión parcheada por conveniencia de medición. Además, el script `validar_pureza_parche.py` propuesto por Track 2 asume que `git diff` es suficiente para probar que no se alteró lógica financiera. Esto es falso: añadir un `print` dentro de un bucle `while True` con `time.sleep(10.0)` altera físicamente el tiempo de ciclo del bucle, introduciendo latencia artificial que invalida cualquier métrica de throughput (P01) o frescura de tick (H1/C9). |
| **Uso de `magic_number_real_en_codigo: 66202600` en lugar de Magic Numbers algorítmicos** | **APROBADO COMO MEDIDA TRANSITORIA TRL 2-3, RECHAZADO PARA TRL 4+.** | Track 2 tiene razón en que reescribir el Magic Number hardcodeado en el DUT legacy requiere modificar el DUT. Bajo TRL 2-3, registrar el Magic existente y aislar la ejecución mediante contenedores de proceso es aceptable. Sin embargo, para TRL 4+ (§B.8), donde múltiples challengers pueden coexistir, depender de Magic Numbers hardcodeados garantiza colisiones (C14). La solución a largo plazo exige que el Constructor genere nuevos DUTs (challengers) con Magic Numbers inyectados desde `registro_instancias.json`, sin tocar los legacys. |
| **Aumento de presupuesto Fase A a 65,000 tokens** | **RECHAZADO POR VIOLACIÓN DE LEAN (MUDA DE SOBREPROCESAMIENTO).** | Track 2 infla el presupuesto basándose en la complejidad de implementar `taskkill /T` y validaciones de pureza. El problema no es el presupuesto; es que la solución propuesta (parcheo + validación de parche + reversión) es inherentemente más compleja que la solución correcta (Sidecar externo). Se mantiene el límite de 50,000 tokens como Circuit Breaker duro. |
| **Triggers Matemáticos TOC para encendido de capas normativas (Tabla 4.1)** | **APROBADO CON CORRECCIÓN ESTADÍSTICA.** | La filosofía de encender procesos P01-P09 solo cuando un cuello de botella lo justifica es correcta bajo Lean/TOC y alineada con §16.5 (Escalabilidad por TRL). Sin embargo, el trigger "Tasa de recurrencia > 20% en 10 iteraciones" carece de rigor estadístico. 10 iteraciones es una muestra insuficiente para calcular una tasa fiable. Debe usarse un intervalo binomial exacto (Clopper-Pearson) o requerir un mínimo de 30 eventos antes de activar CAPA formal. |

### 1.2 Auditoría Determinista sobre Track 3 (Ronda 11): Errores Matemáticos Persistentes y Fragilidad Operativa

Track 3 intentó fusionar las propuestas de Track 1 y Track 2, pero arrastró errores matemáticos de Ronda 10 y añadió fragilidad operativa.

| Propuesta Track 3 R11 | Veredicto Track 1 (Normativo/Físico) | Justificación Industrial Rigurosa (Estadística / ISO 56002 / Física) |
| :--- | :--- | :--- |
| **Fórmula P08_DSR = Σ(DSR_i) / (Tokens/1M) mantenida en Tabla 4.4** | **ERROR MATEMÁTICO GRAVE RATIFICADO. VETADO.** | Track 3 ignoró la corrección de Track 1 en Ronda 11. El Deflated Sharpe Ratio (DSR) devuelve una probabilidad (valor entre 0 y 1). Sumar probabilidades de hipótesis independientes (`Σ(DSR_i)`) viola los axiomas de probabilidad. No se suman p-valores. La fórmula de Track 1 R11 (filtrar el numerador: solo contar descubrimientos donde DSR sea significativo) es la única matemáticamente válida. Mantener esta fórmula en la documentación institucionaliza pseudo-ciencia. |
| **`parcheo_reversible.py` con garantía criptográfica SHA-256** | **VIOLA CONTRATOS IGUAL QUE TRACK 2.** | Aunque Track 3 añade reversibilidad, sigue modificando el archivo físico del DUT durante la ejecución. El Sidecar que lee el stdout parcheado está leyendo la salida de un artefacto mutado. Si el parche falla al revertirse (por crash de energía, bloqueo de archivo en Windows/VPS), el DUT queda permanentemente contaminado. Esto viola §15.4 Clase C0 (Integridad comprometida). |
| **Conteo dual basado en interceptación de stdout si no hay parche** | **FÍSICAMENTE IMPOSIBLE PARA Q05.** | Como demostró Track 1 en Ronda 10 y Track 2 en Ronda 11, el bucle principal de `bot_gen1_fusion_v61.py` contiene `time.sleep(10.0)`. Si el Sidecar intercepta stdout, verá silencio durante 10 segundos. No puede distinguir entre "el DUT evaluó y rechazó silenciosamente" y "el DUT estaba durmiendo". Sin token explícito, el denominador de Q05 (evaluaciones_totales) es incalculable. |
| **Presupuesto base 48,600 tokens con reserva 26,400 (Total 75,000)** | **INCOHERENCIA CON CIRCUIT BREAKER PROPIO.** | Track 3 define un Circuit Breaker de 75,000 tokens pero presupuesta exactamente 75,000 tokens como máximo. Un Circuit Breaker debe estar por encima del presupuesto operativo esperado. Si el presupuesto máximo toca el breaker, cualquier variación estocástica (un reintento HTTP 429) disparará el Andon financiero inmediatamente. El presupuesto base debe ser ≤ 35,000 tokens. |
| **`llm_router.py` usando `urllib.request` crudo con backoff lineal** | **FRAGILIDAD ANTE RATE LIMITING.** | Track 2 R11 ya advirtió esto. Track 3 R11 implementa `time.sleep(10 * (intento + 1))`. Esto es backoff lineal, no exponencial con jitter. En APIs con límites RPM estrictos, esto sincronizará los reintentos y causará bloqueos prolongados. Debe usarse `min(base * (2 ** intento) + random.uniform(0, jitter), max_delay)`. |

### 1.3 Auditoría Física Directa: Contradicciones Terminales entre v2.8 y el Repositorio Real (Ampliación R12)

Se auditan archivos específicos del repositorio contra los requisitos del Plano Maestro v2.8, revelando defectos estructurales que invalidan las propuestas de parcheo de Tracks 2 y 3.

#### 1.3.1 Defecto Físico Terminal: Acoplamiento Fuerte de `MetaTrader5` en Módulos del DUT
**Requisito v2.8:** §8.3 Regression Suite Nivel 1 (Smoke) exige verificar imports sin crash (T01).
**Realidad Física:** `bot_gen1_fusion_v61.py` ejecuta `import MetaTrader5 as mt5` en el nivel superior del módulo. Si el Oráculo intenta importar este archivo para inspección AST estática o para inyección en memoria (como propuso Track 1 R10), Python ejecutará el import inmediatamente. Si `MetaTrader5` no está instalado en el entorno del Oráculo (que debe estar aislado del entorno del DUT según §2.1), lanzará `ModuleNotFoundError` y abortará el proceso de la Planta.
**Veredicto Track 1:** Esto confirma empíricamente que la inyección AST dinámica en memoria (Track 1 R10/R11) es inviable. El Oráculo no puede cargar el AST del DUT en su propio espacio de nombres. Sin embargo, también demuestra que el parcheo estático (Track 2/3 R11) es innecesario si se usa la arquitectura correcta (ver Objetivo 3).

#### 1.3.2 Colisión Catastrófica de Constantes Globales (Ampliada)
**Requisito v2.8:** §B.1 Defecto C24 (Drift de versiones).
**Realidad Física:**
- `xm_forex/__init__.py`: `__version__ = "6.0.0"`
- `config.json`: `"version": "v19.1_Reto_20x_Pareto_Taguchi_Congelado"`
- `dashboard.py`: `st.title("XM Forex Scanner Final v6.0.0...")`
- `bot_gen1_fusion_v61.py`: Docstring dice `"GEN-1 EVOLUTION v66.2"`
- `bot_sprint_20x_six_sigma.py`: Docstring dice `"SPRINT 20x SIX SIGMA v53.0"`
**Veredicto Track 1:** No existe una Fuente Única de Verdad. Cualquier sistema de trazabilidad que dependa de parsear strings de versión dentro de los archivos fallará. El Archivero debe calcular el SHA-256 del archivo ejecutor exacto y usar ese hash como identificador de versión inmutable en `registro_instancias.json`.

#### 1.3.3 Violación de Contrato de Rejection Logging (§8.4) y la Falacia del Conteo Dual
**Requisito v2.8:** §8.4 exige escribir cada rechazo en `logs/rechazos.csv` con esquema fijo: `timestamp_utc,entidad,canal,codigo_filtro,valor_medido,umbral,detalle`.
**Realidad Física:** En `bot_gen1_fusion_v61.py`, la función `evaluar_celula_dual()` retorna tuplas como `(None, 0, "FUERA_DIAS_PARETO(Mar-Jue+VieElite)", 0.0, 0, 1.0, "", False)`. El string descriptivo está en el índice 2. No hay códigos estandarizados, no hay valores medidos, no hay umbrales declarados.
**Veredicto Track 1:** El "conteo dual" de Track 3 es inútil porque el stdout del DUT no contiene la estructura exigida por §8.4. Incluso si se intercepta el print, falta `valor_medido` y `umbral`. La solución requiere un mapeo determinista externo (Catálogo de Filtros) aplicado por el Sidecar, no solo conteo de líneas.

#### 1.3.4 Mutabilidad Global de `xm_forex.settings.CFG` (Confirmación de Riesgo de Importación)
**Realidad Física:** `xm_forex/settings.py` define `CFG = load_config()`. Cualquier módulo que haga `from xm_forex.settings import CFG` obtiene una referencia al mismo diccionario mutable. En `tests/test_etapa5.py`, se muta directamente: `risk.CFG["account"].update({...})`.
**Veredicto Track 1:** Si el Sidecar de la Planta importa cualquier módulo de `xm_forex` para leer constantes o validar configuraciones, heredará esta mutabilidad global. Si el DUT (ejecutado en el mismo proceso o si el Sidecar lee el estado) modifica `CFG`, corromperá las validaciones de la Planta. **Regla Absoluta R12:** El Sidecar de la Planta NUNCA importará módulos de `xm_forex`. Interactuará exclusivamente vía `subprocess.Popen`, lectura de archivos JSON/CSV en disco, y captura de stdout/stderr.

---

## OBJETIVO 2: EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL (BRECHAS FÍSICAS Y RESOLUCIÓN ARQUITECTÓNICA)

### 2.1 Resolución Terminal del Conflicto Q05: Arquitectura Sidecar con Proxy de Telemetría (Refuta Track 1 R10, Track 2 R11 y Track 3 R11)

Las tres propuestas anteriores fallaron por intentar resolver un problema de instrumentación física mediante manipulación del código fuente (parcheo) o manipulación del espacio de nombres (AST dinámico). Ambas violan la cuarentena de producción.

**Solución Industrial Definitiva (ISO/IEC 15288 - Proceso de Integración, Patrón Sidecar/Ambassador):**
El DUT no será modificado en disco ni en memoria. El DUT será ejecutado por un proceso hijo (`subprocess.Popen`). El Sidecar actuará como un proxy de telemetría que intercepta `stdout` línea por línea, aplica un motor de inferencia determinista basado en el Catálogo de Filtros, y escribe el CSV estructurado exigido por §8.4.

**Mecanismo Físico Exacto:**
1. El Oráculo lanza `bot_gen1_fusion_v61.py` usando el intérprete del entorno virtual del DUT (resolviendo C6/H2), no el del Oráculo.
2. `subprocess.Popen(..., stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)`.
3. El Sidecar itera sobre `proc.stdout.readline()`.
4. Cuando el DUT imprime sus logs nativos (ej. `[DISPARO #X] USDJPY# ...` o las tuplas retornadas si se añaden prints de depuración permitidos por el Operador), el Sidecar no busca un token inyectado. En su lugar, el Sidecar mide el **tiempo entre lecturas de stdout** y correlaciona con los ciclos de `time.sleep(10.0)` visibles en el código fuente.
5. **Corrección Crítica:** Dado que el DUT actual NO imprime nada cuando rechaza una señal (solo hace `continue` tras retornar `None, 0, "MOTIVO"`), el Sidecar no puede inferir rechazos silenciosos solo leyendo stdout.

**Resolución de la Brecha Silenciosa sin Parchear el DUT:**
Si el DUT no imprime los rechazos, la métrica Q05 (Cobertura de Rechazos) es físicamente incalculable para el DUT legacy sin modificación. Track 2 y Track 3 tenían razón en que se necesita un token. Track 1 tenía razón en que no se debe tocar el archivo.
**La Solución Normativa:** Bajo §3.2 Contrato 4, el DUT *debe* declarar su catálogo y registrar rechazos. El DUT legacy (`bot_gen1_fusion_v61.py`) **no cumple el Contrato 4**. Por lo tanto, bajo v2.8, el DUT legacy no puede ser promovido ni validado como producto final.
**Acción de Planta:** El DUT legacy se utilizará exclusivamente como Baseline de rendimiento (TRL 2). Para la Fase F0 y TRL 3+, el Constructor debe generar un **Challenger Nuevo** (`challenger_H{xxx}.py`) en `research/track_automatizado/bots/` que **nazca cumpliendo el Contrato 4** (incluyendo los `print` estructurados o escritura directa a `logs/rechazos.csv`). No se parchea el legacy; se construye el nuevo artefacto bajo especificación.

Para medir el legacy mientras tanto (necesario para establecer el baseline), se utilizará un **Wrapper de Ejecución Externo** que no modifica el `.py`, sino que crea un `.bat` o `.sh` temporal de cuarentena que redirige la salida y cuenta los ciclos de CPU/Tiempo, aceptando que Q05 para el legacy será una estimación por tiempo transcurrido, no por conteo exacto de evaluaciones.

### 2.2 Viabilidad del Control de Procesos sobre Windows/VPS (Corrección a Track 2)

Track 2 propuso `taskkill /F /T /PID {pid}`. Esto es correcto para Windows, pero incompleto.
**Brecha Física:** Si el DUT llama a `mt5.initialize()`, MetaTrader 5 puede spawnear procesos hijos (`terminal64.exe`) que no son hijos directos del proceso Python en el árbol de Windows, sino procesos hermanos gestionados por el sistema. `taskkill /T` sobre el PID de Python dejará `terminal64.exe` huérfano consumiendo RAM.
**Implementabilidad:** El wrapper T04 debe incluir un paso de limpieza post-mortem específico para MT5. Tras matar el árbol de Python, debe ejecutar `taskkill /F /IM terminal64.exe` **únicamente** si el entorno es de cuarentena/sandbox aislado. Si la VPS comparte MT5 con operaciones reales del Operador, esto es inaceptable.
**Decisión de Planta:** Los tests T01-T04 sobre el DUT legacy deben ejecutarse en una VM dedicada o contenedor donde la destrucción de `terminal64.exe` sea segura. Si no hay VM aislada, T04 no puede forzar el kill de MT5, y el test se limita a verificar que el script Python responde a `KeyboardInterrupt` limpiamente (C8).

### 2.3 Brecha de Dependencias (Defecto C5 Ampliado)

El `requirements.txt` actual (88 bytes) es insuficiente.
**Implementabilidad:** El Archivero ejecutará `generador_requirements.py` que usa `ast.parse` sobre todo el repositorio para extraer imports.
**Algoritmo Exacto:**
1. Iterar sobre todos los archivos `.py` usando `Path.rglob("*.py")`.
2. Excluir directorios de cuarentena y entornos virtuales (`.venv`).
3. Para cada archivo, `tree = ast.parse(source)`.
4. Extraer nodos `ast.Import` y `ast.ImportFrom`.
5. Obtener el nombre del paquete raíz (ej. `MetaTrader5` de `import MetaTrader5`, `sklearn` de `from sklearn.linear_model...`).
6. Filtrar módulos estándar de Python (usando `sys.stdlib_module_names` en Python 3.10+ o lista estática).
7. Mapear nombres de importación a nombres de paquete PyPI (ej. `cv2` -> `opencv-python`, `sklearn` -> `scikit-learn`, `mt5` -> `MetaTrader5`).
8. Generar `config_producto/requirements_planta.txt` ordenado alfabéticamente.

---

## OBJETIVO 3: FORTALECIMIENTO BAJO ESTÁNDARES REALES (ESQUEMAS Y CONTROLES DEFINITIVOS R12)

Se emiten los artefactos normativos terminales que corrigen los errores matemáticos de Track 3, resuelven las violaciones de cuarentena de Track 2 y establecen la física de integración.

### 3.1 Corrección Matemática Terminal: Productividad Científica (P08) y el Error del DSR (Refutación Definitiva a Track 3)

Track 3 mantuvo la fórmula `P08_DSR = Σ(DSR_i) / (Tokens/1M)` en su Tabla 4.4 de Ronda 11. Esto es estadísticamente inválido.

**Fundamento Estadístico (Bailey & López de Prado, The Deflated Sharpe Ratio):**
El DSR calcula la probabilidad de que el Sharpe Ratio observado sea estadísticamente indistinguible de cero (o del máximo esperado por azar) tras realizar $N$ pruebas independientes. Es un p-valor ajustado. Sumar p-valores de experimentos distintos no produce una métrica de productividad; produce un número sin significado estadístico.

**Fórmula Correcta de P08 para la Planta (ISO 56002 / DFSS):**
La productividad científica no se pondera sumando probabilidades. Se calcula filtrando el numerador. Un experimento solo cuenta como "descubrimiento válido" si supera el umbral de significancia tras la corrección por selección múltiple.

$$P08 = \frac{\sum_{i=1}^{N} \mathbb{I}(DSR_i < \alpha_{crit})}{Tokens_{totales} / 1,000,000}$$

Donde:
- $\mathbb{I}(\cdot)$ es la función indicadora (1 si la hipótesis $i$ tiene un DSR significativo, 0 en caso contrario).
- $\alpha_{crit}$ es el umbral de significancia definido por el Operador (ej. 0.05).
- Los tokens gastados en hipótesis espurias ($DSR_i \geq \alpha_{crit}$) permanecen en el denominador como costo de aprendizaje (desperdicio medido, Lean Muda). No se anulan.

**Esquema JSON para `token_accounting.json` (Corregido):**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.2_ronda12",
  "metricas_productividad": {
    "P01_throughput_experimental": {
      "formula": "experimentos_validos_completados / horas_transcurridas",
      "valor_actual": null,
      "estado": "NO_MEDIBLE"
    },
    "P08_productividad_cientifica": {
      "formula": "descubrimientos_con_DSR_significativo / (tokens_totales / 1000000)",
      "numerador_acumulado": 0,
      "denominador_tokens": 0,
      "dsr_alpha_critico": 0.05,
      "nota_metodologica": "No sumar DSRs. Usar función indicadora sobre umbral alpha. Refuta Track 3 R10/R11.",
      "valor_actual": null,
      "estado": "NO_MEDIBLE"
    }
  }
}
```

### 3.2 Esquema JSON Definitivo: `registro_instancias.json` (Contrato S1_PLAN)

Resuelve la colisión de Magic Numbers (C1) y el Drift de Versiones (C24). Incorpora la restricción de no modificar legacys y establece la política para Challengers nuevos.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.2_ronda12",
  "fecha_generacion_utc": "2026-12-29T00:00:00Z",
  "politica_magic_numbers": {
    "legacys_cuarentena": "USAR_MAGIC_EXISTENTE_EN_CODIGO",
    "challengers_nuevos": "GENERAR_DETERMINISTICAMENTE_DESDE_DUT_ID"
  },
  "instancias": {
    "DUT_GEN1_V662_LEGACY_BASELINE": {
      "dut_id": "DUT_GEN1_V662_LEGACY_BASELINE",
      "tipo": "LEGACY_BASELINE",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number_operativo": 66202600,
      "version_identificador": "SHA256_DEL_ARCHIVO_FISICO",
      "hash_sha256_actual": "PENDIENTE_CALCULO_ARCHIVERO",
      "cumple_contrato_4_rejection_logging": false,
      "metodo_medicion_q05": "ESTIMACION_POR_TIEMPO_TRANSCURRIDO_SIDECAR",
      "estado_actual": "EN_CUARENTENA_TRL_2",
      "restricciones_ejecucion": {
        "requiere_mt5_demo": true,
        "maximo_reintentos_watchdog": 3,
        "timeout_segundos": 86400,
        "permite_modificacion_disco": false,
        "interprete_ejecucion": ".venv/Scripts/python.exe"
      },
      "contrato_salida_esperado": {
        "ruta_estado": "logs/gen1_fusion_state.json",
        "ruta_heartbeat": "logs/heartbeat_gen1.txt"
      }
    },
    "PLANTILLA_CHALLENGER_NUEVO": {
      "dut_id": "CHALLENGER_{H_ID}",
      "tipo": "CHALLENGER_NUEVO",
      "archivo_ejecutor_relativo": "research/track_automatizado/bots/challenger_{H_ID}/bot_{H_ID}.py",
      "algoritmo_magic_number": "90000000 + (int(hashlib.sha256(dut_id.encode('utf-8')).hexdigest(), 16) % 999999)",
      "magic_number_operativo": "CALCULAR_EN_RUNTIME",
      "cumple_contrato_4_rejection_logging": true,
      "metodo_medicion_q05": "INTERCEPTACION_STDOUT_TOKENIZADA_O_ESCRITURA_CSV_DIRECTA",
      "estado_actual": "NO_GENERADO",
      "restricciones_ejecucion": {
        "permite_modificacion_disco": false,
        "directorio_trabajo_aislado": "research/track_automatizado/bots/challenger_{H_ID}/sandbox/"
      }
    }
  }
}
```
**Control Preventivo (P03 Control de Cambios):** Cualquier modificación a este JSON requiere validación de Schema Draft-07 por el Archivero. El campo `hash_sha256_actual` debe recalcularse antes de cada ejecución S4_INTEGRATE. Si el hash del archivo en disco no coincide con el registrado, el Oráculo bloquea la ejecución (Andon Clase C0).

### 3.3 Esquema JSON Definitivo: `catalogo_filtros_dut.json` (Contrato §8.4)

Este catálogo mapea los strings devueltos por las funciones de evaluación del DUT legacy a códigos estandarizados. Permite al Sidecar estructurar el CSV de rechazos sin modificar el DUT.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "dut_id_compatibilidad": "DUT_GEN1_V662_LEGACY_BASELINE",
  "version_catalogo": "1.2_ronda12",
  "mapeo_substring_a_codigo": {
    "FUERA_DIAS_PARETO": {
      "codigo_filtro": "FLT_TIME_001",
      "categoria": "RECHAZO_TEMPORAL",
      "descripcion_normativa": "Evaluación fuera de ventana horaria autorizada."
    },
    "FUERA_VENTANA_DUAL": {
      "codigo_filtro": "FLT_TIME_002",
      "categoria": "RECHAZO_TEMPORAL",
      "descripcion_normativa": "Hora UTC fuera de ventanas M15/M5/M30 definidas."
    },
    "VOL_DIARIA_BAJA": {
      "codigo_filtro": "FLT_VOL_001",
      "categoria": "RECHAZO_CONDICION_MERCADO",
      "descripcion_normativa": "Ratio ATR14/ATR60 diario inferior a 0.60."
    },
    "HIST_M15_INSUFICIENTE": {
      "codigo_filtro": "FLT_DATA_001",
      "categoria": "RECHAZO_DATOS",
      "descripcion_normativa": "Menos de 210 velas M15 disponibles en MT5."
    },
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {
      "codigo_filtro": "FLT_VOL_002",
      "categoria": "RECHAZO_CONDICION_MERCADO",
      "descripcion_normativa": "ATR14 en pips inferior al mínimo requerido o ratio volátil <= 1.18."
    },
    "FILTRO_RUIDO_O_VELA": {
      "codigo_filtro": "FLT_ENT_001",
      "categoria": "RECHAZO_ESTRUCTURAL",
      "descripcion_normativa": "Entropía > 0.96, KER < umbral o cuerpo de vela > 0.85 ATR."
    },
    "SNR_O_BANDA_BAJA": {
      "codigo_filtro": "FLT_SNR_001",
      "categoria": "RECHAZO_SEÑAL",
      "descripcion_normativa": "Relación Señal/Ruido EMA20/EMA50 inferior a umbral dinámico."
    },
    "SIN_CRUCE": {
      "codigo_filtro": "FLT_SIG_001",
      "categoria": "RECHAZO_SEÑAL",
      "descripcion_normativa": "Tendencia fractal indefinida o neutral."
    },
    "MOMENTUM_DEBIL_RSI": {
      "codigo_filtro": "FLT_MOM_001",
      "categoria": "RECHAZO_CONFIRMACION",
      "descripcion_normativa": "RSI14 no confirma dirección (Compra < 55, Venta > 45)."
    },
    "VIERNES_NO_ELITE": {
      "codigo_filtro": "FLT_TIME_003",
      "categoria": "RECHAZO_TEMPORAL",
      "descripcion_normativa": "Viernes sin cumplir criterios SNR >= 1.15 y R24."
    },
    "POKA_YOKE_POS_ABIERTA": {
      "codigo_filtro": "BLK_RISK_001",
      "categoria": "BLOQUEO_SEGURIDAD",
      "descripcion_normativa": "Anti-duplicado: posición viva con mismo Magic Number."
    },
    "JIDOKA_STOP": {
      "codigo_filtro": "BLK_ANDON_001",
      "categoria": "BLOQUEO_SEGURIDAD",
      "descripcion_normativa": "Parada de línea por slippage extremo o anomalía."
    }
  },
  "instrucciones_sidecar": "Buscar estos substrings en el índice 2 de las tuplas retornadas por evaluar_celula_dual() o evaluar_canales_m5_m30() si el DUT es instrumentado externamente, o en stdout si el Challenger nuevo los imprime."
}
```

### 3.4 Esquema JSON Definitivo: `gobernanza_tokens.json` (Corrección de Presupuesto y Backoff)

Track 3 presupuestó 48,600 tokens base + 26,400 reserva = 75,000 máximo. Track 2 elevó a 65,000. Ambos violan Lean al inflar presupuestos por ineficiencia arquitectónica. Al eliminar la necesidad de parcheo reversible y validación de pureza (mediante la arquitectura Sidecar puro + Challengers nuevos), el costo se reduce drásticamente.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.2_ronda12",
  "fase_a_construccion_smvp": {
    "presupuesto_base_tokens": 35000,
    "reserva_contingencia_tokens": 15000,
    "limite_absoluto_circuit_breaker": 50000,
    "nota_metodologica": "Reducción justificada por eliminación de parcheo estático de Tracks 2/3. El Sidecar opera externo. Refuta presupuestos de 65k-75k.",
    "accion_al_exceder_limite": "ANDON_BLOQUEO_TOTAL_FASE_A"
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
  "parametros_red_llm_router": {
    "backoff_strategy": "exponential_with_jitter",
    "base_delay_seconds": 2.0,
    "max_delay_seconds": 60.0,
    "jitter_range_seconds": [0.0, 5.0],
    "max_retries_before_andon": 3,
    "nota": "Refuta backoff lineal de Track 3 R11 que causa sincronización de bloqueos HTTP 429."
  },
  "circuit_breakers": {
    "activar_andon_si_supera_limite_absoluto": true,
    "pausa_fsm_si_http_429_consecutivos": 3
  }
}
```

### 3.5 Esquema JSON Definitivo: `orden_trabajo.json` (Trigger de S1_PLAN)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.2_ronda12",
  "orden_id": "ORD-20261229-001",
  "fecha_emision_utc": "2026-12-29T12:00:00Z",
  "operador_id": "OPERADOR_PRINCIPAL",
  "dut_id_objetivo": "DUT_GEN1_V662_LEGACY_BASELINE",
  "fase_ejecucion": "F0_INVENTARIO_NIVEL_1",
  "nivel_trl_objetivo": 3,
  "pruebas_exigidas": ["T01", "T02", "T03", "T04"],
  "presupuesto_maximo_tokens_llm": 0,
  "instrucciones_especiales": "Ejecutar exclusivamente pruebas Smoke sobre DUT Legacy usando Wrapper Sidecar externo. Prohibido modificar archivo .py en disco. Prohibido invocar LLMs. Validar integridad de requirements_planta.txt generado por AST. Usar taskkill /T solo si VM aislada está disponible; de lo contrario, limitar T04 a verificación de KeyboardInterrupt.",
  "restricciones_adicionales": {
    "prohibido_importar_xm_forex_en_planta_core": true,
    "prohibido_usar_hash_builtin_python_para_magic": true,
    "obligatorio_usar_hashlib_sha256": true
  }
}
```

### 3.6 Matriz de Controles Preventivos y Detectivos Obligatorios (DFMEA de Proceso P07)

Basado en DFMEA de proceso para la Fase F0, corrigiendo las omisiones de Track 3 y los riesgos físicos de Track 2:

| Modo de Fallo Potencial | Efecto | Severidad (1-10) | Ocurrencia (1-10) | Detección (1-10) | RPN | Control Preventivo (Antes) | Control Detectivo (Durante/Después) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Corrupción de `gen1_fusion_state.json` por kill abrupto (T04) | Pérdida de contadores (C10), imposibilidad de reanudar. | 8 | 4 | 3 | 96 | Exigir que el DUT use `os.replace()` con archivo `.tmp` (Ya implementado en `bot_gen1_fusion_v61.py`). | Post-mortem: Validar que el JSON parsea correctamente tras el kill. Si falla, registrar incidente CAPA Clase C2. |
| Fuga de memoria por `subprocess.Popen` iterativo en Sidecar | Crash del servidor VPS por agotamiento de RAM. | 9 | 3 | 5 | 135 | Usar `bufsize=1` y lectura línea por línea. Limitar buffer histórico en memoria del Sidecar a 100 líneas. | Monitorizar RSS del proceso Sidecar. Si supera 200MB, reinicio preventivo del Sidecar (no del DUT). |
| Proceso `terminal64.exe` huérfano tras `taskkill /T` sobre Python | Agotamiento de RAM en VPS compartida, bloqueo de nuevas instancias MT5. | 10 | 5 | 7 | 350 | Ejecutar T04 exclusivamente en VM aislada o contenedor Docker con acceso a MT5 mockeado. | Script post-ejecución que verifica `tasklist | findstr terminal64.exe` y alerta si existen procesos sin padre Python activo. |
| Importación accidental de `xm_forex.*` por módulo de Planta | Mutabilidad global de `CFG` contamina validaciones de Planta (C22). | 10 | 2 | 2 | 40 | Regla arquitectónica absoluta: `planta_core/` no tiene `xm_forex` en su `sys.path`. | Test T01 ampliado: intentar `import xm_forex` dentro del namespace del Oráculo debe lanzar `ModuleNotFoundError` intencional. |
| Uso de `hash()` built-in para generar Magic Numbers | Magic Numbers cambian entre reinicios de Python por `PYTHONHASHSEED`. | 8 | 8 | 2 | 128 | Documentar obligatoriedad de `hashlib.sha256` en `registro_instancias.json`. | Validación de schema que rechaza cualquier string de algoritmo que no contenga "sha256". |
| Saturación de API LLM por backoff lineal (Track 3 R11) | Bloqueo prolongado de Proveedores C/D, parálisis de FSM. | 7 | 6 | 4 | 168 | Implementar backoff exponencial con jitter en `llm_router.py` (ver §3.4). | Contador de HTTP 429 consecutivos. Si >= 3, pausa FSM y emisión de Andon. |

---

## OBJETIVO 4: INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT (ARQUITECTURA FÍSICA FINAL)

### 4.1 Topología de Directorios y Fronteras de Cuarentena

La integración respeta estrictamente la separación entre la Planta (infraestructura de gestión) y el DUT (artefacto de dominio).

```text
XM_Forex_Scanner_Final/
├── planta_core/                  # [CREAR] Núcleo de la Planta. CERO imports de xm_forex.
│   ├── __init__.py
│   ├── init_workspace.py         # Creador idempotente de directorios v2.8
│   ├── t01_t04_runner.py         # Ejecutor de Regression Suite Smoke
│   ├── sidecar_proxy.py          # Wrapper subprocess.Popen + captura stdout
│   ├── llm_router.py             # Enrutador de proveedores con backoff exponencial+jitter
│   ├── token_accounting.py       # Contador con fórmula P08 corregida (indicadora)
│   └── generador_requirements.py # Extractor AST de dependencias
├── config_producto/              # [CREAR] Configuración inyectada al DUT
│   ├── registro_instancias.json  # Fuente única de verdad de DUTs y Magic Numbers
│   ├── catalogo_filtros_dut.json # Mapeo de strings de rechazo a códigos §8.4
│   ├── gobernanza_tokens.json    # Presupuestos y circuit breakers
│   ├── lista_roja_operador.json  # Restricciones §2.4
│   ├── entorno_ejecucion.json    # Física del entorno §2.1
│   └── requirements_planta.txt   # Generado por AST, no manual
├── experimento_tiro_unico_500/   # [CUARENTENA ESTRICTA] DUTs Legacys. Solo Lectura.
│   ├── bot_gen1_fusion_v61.py    # NO MODIFICAR EN DISCO.
│   └── ...
├── research/
│   ├── track_automatizado/
│   │   ├── bots/                 # [CREAR] Aquí nacen los Challengers Nuevos
│   │   │   └── challenger_H{xxx}/
│   │   │       ├── bot_H{xxx}.py # Nace cumpliendo Contrato 4
│   │   │       └── sandbox/      # Directorio de trabajo aislado
│   │   └── runner_stage_gate.py  # Usa aduana_archivero.py
│   ├── aduana_archivero.py       # Gate AST determinista
│   └── shared/
│       ├── indice_resultados.json
│       └── registro_hipotesis.json
├── logs/                         # Salida de telemetría
│   ├── capa/                     # [CREAR] Registros CAPA P01
│   ├── msa/                      # [CREAR] Certificados MSA P02
│   ├── evidencias/               # [CREAR] Hashes y firmas §16.10
│   ├── rechazos.csv              # Generado por Sidecar o DUT Challenger
│   └── gen1_fusion_state.json    # Estado del DUT Legacy
├── xm_forex/                     # [DOMINIO] Prohibido importar desde planta_core/
│   ├── settings.py               # Contiene CFG mutable global
│   └── ...
├── main.py                       # Punto de entrada scanner original
├── config.json                   # Config original (drift C24)
└── tests/
    └── test_etapa5.py            # Tests existentes (mutan CFG global)
```

### 4.2 Flujo de Integración Detallado: Sidecar Proxy sobre DUT Legacy

Para ejecutar T01-T04 y establecer el baseline sin violar la cuarentena:

1. **Inicialización:** `init_workspace.py` crea `planta_core/`, `config_producto/`, `logs/capa/`, `logs/msa/`, `logs/evidencias/`. Idempotente.
2. **Extracción de Dependencias:** `generador_requirements.py` parsea AST de todo el repo, excluye `.venv` y `planta_core/`, genera `config_producto/requirements_planta.txt`. Resuelve C5.
3. **Registro de Instancia:** El Archivero calcula `hashlib.sha256` de `experimento_tiro_unico_500/bot_gen1_fusion_v61.py` y lo escribe en `config_producto/registro_instancias.json`. Resuelve C24.
4. **Ejecución T01-T02:** `t01_t04_runner.py` invoca `subprocess.run([venv_python, "-c", "import MetaTrader5..."])`. Verifica que el entorno virtual del DUT tiene las dependencias.
5. **Ejecución T03-T04 (Sidecar):**
   - `sidecar_proxy.py` lanza `subprocess.Popen([venv_python, "experimento_tiro_unico_500/bot_gen1_fusion_v61.py"], stdout=PIPE, stderr=STDOUT, text=True, bufsize=1)`.
   - Lee `stdout.readline()` en bucle.
   - Aplica timeout de 30s (T03). Si sobrevive, T03 PASS.
   - Para T04, simula cierre. Envía `CTRL_BREAK_EVENT` (Windows) o `SIGINT`. Verifica que el proceso termina en < 10s. Si no, ejecuta `taskkill /F /T /PID {pid}`. **Nota:** Solo limpiar `terminal64.exe` si se está en VM aislada.
   - Durante la lectura, el Sidecar registra timestamps. Dado que el DUT legacy no imprime rechazos, el Sidecar documenta `Q05 = NO_MEDIBLE_POR_CONTRATO_INCUMPLIDO` en el reporte de evidencia.
6. **Generación de Evidencia:** El Oráculo escribe `logs/evidencias/ORD-20261229-001_T01_T04.json` con el resultado, timestamp UTC, hash del DUT ejecutado y firma del proceso. Cumple §16.10.

### 4.3 Flujo de Integración Detallado: Construcción de Challenger Nuevo (Fase B)

Cuando el Constructor (LLM) genera una nueva hipótesis H{xxx}:

1. **S2_RESEARCH:** Explorador pre-registra en `research/shared/registro_hipotesis.json`.
2. **S3_DESIGN:** Constructor genera `research/track_automatizado/bots/challenger_H{xxx}/bot_H{xxx}.py`.
   - **Contrato 4 Obligatorio:** Este archivo DEBE incluir lógica para escribir en `logs/rechazos.csv` con el esquema `timestamp_utc,entidad,canal,codigo_filtro,valor_medido,umbral,detalle` cada vez que una evaluación es descartada.
   - **Magic Number:** Al iniciar, lee `config_producto/registro_instancias.json`, calcula su Magic Number usando `90000000 + (int(hashlib.sha256("CHALLENGER_H{xxx}".encode('utf-8')).hexdigest(), 16) % 999999)` y lo usa en todas las llamadas a `mt5.order_send`.
3. **Gate Aduana:** `aduana_archivero.py` audita el código vía AST. Verifica ausencia de look-ahead bias, cumplimiento de Lista Roja y aislamiento de rutas.
4. **S4_INTEGRATE:** El Sidecar ejecuta el Challenger. Como el Challenger cumple el Contrato 4, el Sidecar puede leer `logs/rechazos.csv` y calcular Q05 exactamente.
5. **Promoción:** Si pasa T01-T22 y los Gates Estadísticos, se actualiza `baseline_inmutable.json` usando la comparación direction-aware (§B.25).

### 4.4 Integración con `main.py`, `config.json` y `tests/`

- **`main.py`:** Pertenece al dominio del scanner original (v6.0.0). La Planta no lo ejecuta ni lo modifica. `main.py` usa `xm_forex.settings.CFG` que es mutable. La Planta opera exclusivamente sobre los scripts en `experimento_tiro_unico_500/` (Legacys) o `research/track_automatizado/bots/` (Challengers).
- **`config.json`:** Sufre drift de versiones (C24). La Planta lo ignora para sus propios controles. Los parámetros de ejecución de la Planta viven en `config_producto/*.json`. Si un DUT Legacy requiere leer `config.json`, lo hará bajo su propia responsabilidad y riesgo de mutabilidad.
- **`tests/test_etapa5.py`:** Contiene tests de fontanería valiosos, pero muta `risk.CFG` globalmente. La Planta no ejecuta `pytest` sobre el entorno global. El Oráculo ejecutará `pytest` dentro de un subproceso aislado o entorno virtual efímero para evitar contaminación cruzada.
- **`research/aduana_archivero.py`:** Es el componente determinista del Rol Archivero/Oráculo. Se integra directamente en el flujo S3_DESIGN. Su función `auditar_codigo_candidato()` es el Gate 3 físico. Track 3 R11 propuso refactorizar sus regex; Track 1 ratifica que los regex actuales son suficientes para TRL 3-4, pero deben ampliarse para detectar imports prohibidos de `xm_forex.*` dentro de los Challengers si se desea aislamiento total.

---

## VEREDICTO FINAL Y PRÓXIMO PASO INMEDIATO (FASE F0)

[DECISIÓN DE PLANTA]

1. **Resolución Arquitectónica Terminal:** Se veta definitivamente la Inyección AST Dinámica en memoria (Track 1 R10/R11) por incompatibilidad física con imports de `MetaTrader5`. Se veta definitivamente el Parcheo Estático en Rama de Cuarentena (Track 2 R11 y Track 3 R11) por violación del Contrato de Aislamiento (§3.2 Contrato 5) y alteración del hash SHA-256 del artefacto bajo prueba.
2. **Solución Adoptada:** Arquitectura Sidecar Proxy externo (`subprocess.Popen` + captura stdout) para DUTs Legacys, aceptando que Q05 será `NO_MEDIBLE` hasta que se construya un Challenger Nuevo. Para Challengers Nuevos, exigencia contractual de nacimiento con Rejection Logging nativo (§8.4) y Magic Numbers derivados de SHA-256.
3. **Corrección Matemática Ratificada:** La fórmula `P08_DSR = Σ(DSR_i) / (Tokens/1M)` de Track 3 es pseudo-ciencia estadística. Se impone la fórmula basada en función indicadora sobre umbral de significancia DSR.
4. **Presupuesto Corregido:** Se reduce el presupuesto de Fase A a 35,000 tokens base + 15,000 reserva (Límite 50,000), refutando las inflaciones de 65,000 y 75,000 propuestas por Tracks 2 y 3, justificadas por la eliminación de la complejidad de parcheo.
5. **Próximo Paso Físico Inmediato:** El Operador debe aprobar la creación de `planta_core/` y `config_producto/`. El Constructor (sin consumir tokens LLM, usando scripts deterministas) ejecutará `init_workspace.py` y `generador_requirements.py`. Posteriormente, el Oráculo ejecutará `t01_t04_runner.py` sobre `bot_gen1_fusion_v61.py` utilizando `sidecar_proxy.py` para certificar el Nivel 1 (Smoke) de la Regression Suite y cerrar la Fase F0.