# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 01
- **Fecha:** 2026-12-28 16:46:19
- **Motor utilizado:** `xkiro_max`
- **Tokens consumidos:** `171,204`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Documento Base:** PLANO MAESTRO DE LA PLANTA DE I+D+i INDUSTRIAL (v2.8) + Repositorio `XM_Forex_Scanner_Final`
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## DIAGNÓSTICO PRELIMINAR: EL CUELLO DE BOTELLA ABSOLUTO (TOC)

Antes de evaluar componente por componente, la Teoría de Restricciones (TOC) exige identificar el cuello de botella del sistema completo. El repositorio `XM_Forex_Scanner_Final` presenta **26 defectos confirmados (C1–C26)**, cero eventos ejecutados en el periodo de observación y un reloj SDCA que no ha iniciado. 

El Plano Maestro v2.8 propone resolver este colapso operativo mediante la implementación simultánea de 6 roles, 9 procesos transversales ISO (P01–P09), 22 tests, 26 métricas (Q01–Q18, P01–P08), 8 estaciones QA/QC y matrices de trazabilidad normativa completas. 

**Veredicto TOC:** La restricción actual no es la falta de gobernanza ISO 9001 ni la ausencia de SPC multivariado. La restricción es que **el código base no arranca, no persiste estado correctamente y no registra por qué rechaza señales**. Inyectar 100 millones de tokens en documentar procesos transversales (P04 Auditorías, P06 Revisión por Dirección, P08 Competencia) sobre un DUT que viola los contratos C1-C4 es el ejemplo exacto de "complejidad aspiracional" y "teatro de calidad" advertido en las instrucciones. Todo token gastado en burocracia antes de alcanzar TRL 3 es desperdicio puro (Muda) según Lean.

A continuación, se desarrolla el análisis riguroso exigido por los 4 objetivos obligatorios.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Componente por Componente)

Se evalúa cada bloque de v2.8 frente a la realidad computacional (~100M tokens/motor principal, cuotas diarias renovables, 1 Operador humano) y el estado real del repositorio.

### 1.1 Los 6 Roles (§6.1) vs. Economía de Tokens

| Rol | Función v2.8 | Viabilidad Realista | Justificación Industrial |
| :--- | :--- | :--- | :--- |
| **Explorador** (LLM Económico) | Investigar teorías, pre-registrar hipótesis (S2) | **VIABLE CON RESTRICCIÓN** | Viable solo si usa modelo de cuota ilimitada/RPM limitado. Generar hipótesis teóricas (KA) cuando el DUT tiene bugs de fontanería (C5, C6) es desperdicio. Debe pausarse hasta que TRL 3 esté verde. |
| **Constructor** (LLM Principal) | Escribir código, DFMEA/DoE, corregir (S3, S5) | **CUELLO DE BOTELLA CRÍTICO** | Consume la cuota de ~100M tokens. Usarlo para redactar DFMEAs textuales o justificaciones normativas agotará el presupuesto antes de corregir los 26 defectos. Su uso debe restringirse estrictamente a generar código Python y correcciones de bugs (C1-C26). |
| **Red Team** (LLM Adversario) | Auditar a ciegas, buscar leakage/hardcoding (S3) | **NO VIABLE EN FASE ACTUAL** | Auditar código que ni siquiera pasa un Smoke Test (T01-T04) es ineficiente. El Red Team requiere código funcional para buscar overfitting o look-ahead bias. Hoy, el AST básico (Oráculo) es suficiente. |
| **Oráculo** (Python determinista) | Sandbox, AST, Regression Suite (S4) | **TOTALMENTE VIABLE Y URGENTE** | Costo de tokens = 0. Es el componente más crítico hoy. `research/aduana_archivero.py` ya existe pero requiere expansión para cubrir T01-T22. |
| **Archivero** (Python determinista) | FSM, esquemas, SHA-256, n_trials (S1, S4, S6) | **VIABLE, PERO SOBRE-DISEÑADO** | Registrar hashes SHA-256 y JSON schemas complejos para expedientes de código roto genera fricción. Debe limitarse a actualizar `registro_hipotesis.json` y `indice_resultados.json`. |
| **Operador** (Humano) | Definir objetivos, aprobar inversiones | **SATURADO** | 1 humano no puede revisar actas de P06, matrices de P04 y dashboards de Q01-Q18 mientras depura MT5. Requiere interfaz mínima: reporte binario (Pasa/Falla) con evidencia adjunta. |

### 1.2 Máquina de Estados FSM S1–S6 (§7.1)

La secuencia Plan → Research → Design → Integrate → Amend → Cerrado asume un flujo continuo. 
**Fallo de Viabilidad:** El repositorio muestra múltiples versiones aisladas (`bot_gen1_fusion_v61.py`, `bot_sprint_20x_six_sigma.py`, `bot_demo_m5_asimetrico.py`) operando fuera del FSM, con magic numbers distintos (66202600, 20262020, 202105) y estados JSON independientes. El FSM de v2.8 no gobierna la realidad del repo. Intentar forzar estos scripts experimentales al gate S3/S4 consumirá miles de tokens en refactorización inútil. 
**Decisión TOC:** El FSM solo aplicará al módulo central `xm_forex/main.py` y sus dependencias directas. Los scripts en `experimento_tiro_unico_500/` quedan en cuarentena técnica hasta que el núcleo pase TRL 4.

### 1.3 Los 22 Tests T01–T22 (§B.26)

La suite está bien diseñada teóricamente, pero su viabilidad de ejecución inmediata es nula sin infraestructura.
*   **Smoke (T01-T04):** Bloqueados por C5/C6. `requirements.txt` tiene 88 bytes (incompleto). `INSTALAR.bat` usa `py` o `python` global. No hay entorno virtual estandarizado en el arranque.
*   **Unit (T05-T14):** Requieren aislar funciones puras. El código actual mezcla lógica de negocio con llamadas a `mt5.initialize()` directamente en funciones de evaluación (ej. `evaluar_celula_dual` en `bot_sprint_20x_six_sigma.py`). Esto imposibilita el testeo unitario sin mocks pesados.
*   **Integration (T15-T18):** Bloqueados por C1/C2. El auditor (`auditoria_sdca_control.py`) busca `magic=16022026` y lee `estado_sprint_20x.json`, pero el bot Gen1 escribe en `gen1_fusion_state.json` con `magic=66202600`.
*   **Scenario (T19-T22):** Imposibles sin rejection logging (C3).
**Conclusión:** Ejecutar los 22 tests hoy generará 22 fallos, consumiendo tokens del Constructor para analizar reportes de error masivos. Deben secuenciarse (ver Objetivo 3).

### 1.4 Métricas Q01–Q18 y P01–P08 (§15.2)

Evaluar 26 métricas de calidad científica y productividad industrial sobre una planta que produce 0 eventos reales es matemáticamente degenerado.
*   **Denominadores en cero:** Q03 (Reproducibilidad), Q05 (Cobertura de rechazos), P01 (Throughput), P02 (First Pass Yield) tendrán denominador cero. Según §15.2, deben reportarse como `NO_MEDIBLE`.
*   **Gasto de Tokens:** Calcular, formatear y almacenar 26 valores `NO_MEDIBLE` en estructuras JSON complejas (§15.11) consume ciclos de CPU y tokens de contexto del Archivero/Constructor sin aportar información.
*   **Veredicto Lean:** Las métricas Q13-Q18 (Calidad Científica) y P04-P08 (Costes) son desperdicio en TRL 1-2. Solo Q01 (Integridad expediente) y Q05 (Rechazos explicados) tienen valor preventivo inmediato.

### 1.5 Las 8 Estaciones QA/QC (§15.3)

Implementar 8 estaciones de inspección para un flujo que actualmente no mueve material (código no validado) viola el principio de Flujo Continuo de Lean. Las estaciones 5 (Inferencia), 6 (Replicación) y 8 (Depreciación) requieren historial estadístico que no existe. Mantenerlas activas en la configuración obliga al LLM a simular o justificar su omisión, gastando tokens en "teatro".

### 1.6 Los 9 Procesos Transversales P01–P09 (§16.3)

Este es el mayor riesgo de parálisis.
*   **P01 (CAPA), P03 (Control Cambios):** Necesarios, pero deben ser mecánicos (scripts Python), no documentales.
*   **P04 (Auditorías Internas), P06 (Revisión por Dirección):** Teatro ISO puro en esta etapa. Auditar internamente un proceso que no existe consume tiempo del Operador.
*   **P08 (Competencia Agentes):** Documentar la bibliografía de ciencias duras (§B.12) para los LLMs en formato de matriz de competencia es irrelevante; los LLMs no "aprenden" entre sesiones de esa forma. Es consumo inútil de contexto.
*   **P09 (Mantenimiento Infraestructura):** Útil, pero debe limitarse a verificar espacio en disco y conectividad MT5, no a planes preventivos documentados.

### 1.7 Matriz de Trazabilidad Normativa (§16.4)

Generar y mantener un JSON con mapeos a cláusulas ISO 9001, ISO 56001, APICS DCOR, etc., para cada requisito, exigiendo estado `IMPLEMENTADO_VERIFICADO`, forzará al Constructor a generar texto justificativo masivo para cumplir con la instrucción rectora de §14. Esto drenará el presupuesto de 100M tokens en prosa legal-normativa en lugar de ingeniería de software.

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

Aplicando el principio Pareto (80/20) y la identificación de Muda (Desperdicio) de Lean, se dictaminan las siguientes acciones inmediatas sobre v2.8.

### 2.1 Tabla de Eliminación, Fusión y Diferimiento

| Componente v2.8 | Acción Track 2 | Justificación Rigurosa (Lean / TOC / Poka-Yoke) | Impacto en Tokens |
| :--- | :--- | :--- | :--- |
| **P04 Auditorías Internas** | **ELIMINAR** (hasta TRL 6) | No se audita un prototipo roto. Muda de sobre-procesamiento. | Ahorro masivo de tokens de Red Team/Operador. |
| **P06 Revisión por Dirección** | **ELIMINAR** (hasta TRL 6) | El Operador revisa el Gate Estadístico. Una "revisión trimestral documental" es burocracia corporativa inaplicable a 1 humano + LLMs. | Libera tiempo del Operador (restricción humana). |
| **P08 Competencia y Formación** | **ELIMINAR** | Los agentes son LLMs deterministas por prompt. La "matriz de competencia" (§B.11) es contexto decorativo que infla el prompt system innecesariamente. | Reduce tamaño del prompt system en ~2000 tokens/ciclo. |
| **Matriz Trazabilidad §16.4** | **DIFERIR** (hasta Fase 3) | Exigir conformidad normativa verificable antes de tener código funcional es invertir la pirámide de Maslow industrial. | Evita generación de megabytes de JSON decorativo. |
| **Métricas Q07-Q18** | **DIFERIR** (hasta TRL 5) | Calidad científica de descubrimientos (Q13-Q18) no aplica cuando no se pueden ejecutar pruebas básicas. | Reduce carga computacional del Archivero. |
| **Métricas P04-P08** | **DIFERIR** (hasta TRL 5) | Optimizar coste por descubrimiento antes de tener el primer descubrimiento es prematuro. | Enfoca atención en P01 (Throughput de fixes). |
| **Estaciones QA 5, 6, 8** | **DIFERIR** | Inferencia estadística avanzada y replicación independiente requieren base estable. | Simplifica el pipeline de ejecución. |
| **DFMEA / DoE Taguchi (§5.5)** | **FUSIONAR** con T01-T22 | Hacer un DFMEA formal de 10 columnas para un bug de importación (C5) es teatro. El test automatizado *es* el control preventivo (Poka-Yoke). | Ahorra miles de tokens del Constructor en redacción. |
| **SPC Completo (§15.5)** | **REDUCIR** a Andon Binario | Gráficos EWMA/CUSUM/I-MR requieren subgrupos racionales y estabilidad previa. Con 0 eventos, SPC es ruido. Basta un Poka-Yoke: `if events == 0 and time > 5 days: ALARM`. | Elimina cálculos estadísticos espurios. |
| **Anexos A-E Bugs (§B.37)** | **CORREGIR INMEDIATO** | Un anexo de prueba con bugs conocidos (ej. Anexo B capturando TimeoutExpired como True) invalida la Regression Suite. No es burocracia, es defecto de herramienta. | Crítico para viabilidad. |

### 2.2 Lo que NO se toca (Rigor de Falsación)

No se elimina nada que comprometa la capacidad de falsar el sistema:
1.  **Pre-registro de hipótesis (§B.25):** Se mantiene, pero simplificado a un schema JSON mínimo (ID, Hipótesis, Criterio de Falsación Booleano). Sin narrativa extensa.
2.  **Baseline Inmutable y Golden Set:** Se mantienen estrictamente. Congelar el baseline sobre datos corruptos es fatal.
3.  **Contrato de Rejection Logging (§8.4):** No es negociable. Sin él, el silencio operativo (Cuello nº7) es indiagnosticable.
4.  **Separación Planta/Dominio (§2.3):** Regla de oro para evitar que los LLMs alucinen estrategias de trading en lugar de hacer ingeniería de software.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20)

El "Subconjunto Mínimo Viable de Planta" (SMVP) es la única configuración que debe encenderse el Día 1. Todo lo demás está apagado.

### 3.1 Las 3 Pruebas Anti-Fachada aplicadas al SMVP

Para cada componente propuesto para el SMVP, debe superar estas tres pruebas (basadas en §B.34):

1.  **Prueba de Fallo:** ¿Qué defecto exacto (C1-C26) o hipótesis (H1-H6) queda sin cobertura si omitimos este componente? Si la respuesta es "ninguno crítico", se omite.
2.  **Prueba de Mínima:** ¿Cuál es la versión más barata en tokens y tiempo de este componente que aún provee falsación objetiva? (Ej. Oráculo = script Python local, no LLM evaluando logs).
3.  **Prueba de Dependencia:** ¿Qué otro componente del SMVP se rompe si este falta?

### 3.2 Definición del Subconjunto Mínimo Viable de Planta (SMVP)

| Componente SMVP | Prueba de Fallo (Justificación) | Prueba de Mínima (Implementación) | Prueba de Dependencia |
| :--- | :--- | :--- | :--- |
| **1. Fix de Fontanería Básica** | Cubre C5 (deps), C6 (venv), C21 (DB init). Sin esto, T01 falla siempre. | Script bash/bat único que crea `.venv`, instala `requirements.txt` corregido y ejecuta `db.init_db()`. | Todo lo demás depende de que el intérprete arranque. |
| **2. Oráculo Determinista (AST Runner)** | Cubre C12 (retornos no verificados), C20 (imports muertos). | `aduana_archivero.py` expandido. Cero LLMs. Solo `ast.parse` y ejecución en subprocess con timeout. | Requisito para que el Constructor sepa qué falló exactamente. |
| **3. Regression Suite Nivel 1 (Smoke)** | Cubre C7 (watchdog infinito), C8 (exit code 0 falso). | Solo T01, T02, T03, T04. Un script `pytest` o runner custom que tarde < 5 min. | Pre-requisito para cualquier intento de integración. |
| **4. Rejection Logger Estructural** | Cubre C3 (ausencia total). Sin esto, el cuello de botella #7 (silencio) es invisible. | Módulo `rejection_logging.py` (Anexo A corregido) inyectado en `main.py` y bots. Schema fijo CSV. | Requisito para T20, T21 y para calcular Q05. |
| **5. Alineación de Identificadores** | Cubre C1 (ID desalineado), C2 (ruta estado). | Refactorizar rutas de estado a un único `config_producto/entorno_ejecucion.json` leído por ejecutor y auditor. | Sin esto, el auditor reporta 0 eventos por construcción. |
| **6. Archivero Simplificado** | Cubre C24 (drift de versiones). | Script que lee `git rev-parse HEAD` y lo inyecta en `version.json` antes de cada corrida. | Base para la trazabilidad mínima. |

**Componentes EXCLUIDOS del SMVP:** Explorador LLM, Red Team LLM, DoE Taguchi, SPC avanzado, MSA, Matrices ISO, Estaciones QA 2-8, Métricas Q/P avanzadas.

### 3.3 Mapeo de Defectos C1-C26 al SMVP (Plan de Ataque Secuencial)

Aplicando TOC, atacamos primero los defectos que bloquean el flujo (Restricciones), no los que son cosméticos.

*   **Bloque 1 (Arranque - El Cuello de Botella Absoluto):** C5, C6, C21, H2. 
    *   *Acción:* Corregir `requirements.txt` (actualmente 88 bytes, claramente incompleto para un repo con `scipy`, `sklearn`, `mt5`, `pandas`). Modificar `ARRANCAR_GEN1_FUSION.bat` para usar `.venv\Scripts\python.exe` en lugar de `py`. Añadir `db.init_db()` explícito antes de operaciones en `main.py`.
*   **Bloque 2 (Visibilidad - Romper el Silencio):** C3, C9, C4.
    *   *Acción:* Implementar `rejection_logging.py`. Mover `escribir_heartbeat()` *después* de `asegurar_conexion_mt5()` en `bot_gen1_fusion_v61.py` (línea donde actualmente escribe 'ALIVE_SCANNING' antes de verificar conexión). Crear script de cierre o eliminar referencia.
*   **Bloque 3 (Coherencia Estado - Evitar Corrupción):** C1, C2, C10, C7, C8.
    *   *Acción:* Unificar ruta de estado. Añadir límite de reintentos al watchdog en `ARRANCAR_GEN1_FUSION.bat` (actualmente tiene `goto LOOP` infinito sin contador, violando C7). Verificar `errorlevel` real.
*   **Bloque 4 (Lógica de Dominio/Riesgo - Post-SMVP):** C11 a C16, C22, C23.
    *   *Acción:* Estos requieren Unit Tests (TRL 4). No se tocan hasta que el Bloque 1-3 esté verde.

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA

Prohibido encender capas de ISO/SPC/MSA por calendario o por aspiración. Se establece un sistema de **Gobernanza por Disparadores Automáticos (Event-Driven Escalation)**.

### 4.1 Principio Rector de Escalabilidad

La planta opera por defecto en **Modo SMVP (TRL 1-3)**. Los procesos P01-P09 y métricas avanzadas están apagados (consumo de tokens = 0). Solo se encienden cuando un script determinista del Oráculo detecta que una restricción específica ha sido alcanzada y superada consistentemente.

### 4.2 Matriz de Disparadores Automáticos (Triggers)

| Capa a Encender | Condición de Activación (Medida por Oráculo/Archivero) | Acción Automática | Justificación TOC |
| :--- | :--- | :--- | :--- |
| **Regression Suite Nivel 2 (Unit Tests T05-T14)** | Bloques 1, 2 y 3 del SMVP pasan al 100% durante 5 corridas consecutivas sin crash. | Archivero habilita ejecución de `tests/test_etapa5.py` ampliado en el pipeline. | No se testea lógica de negocio si la fontanería gotea. |
| **Rol Red Team (LLM Adversario)** | TRL 4 alcanzado (Unit tests verdes) Y tasa de rechazo por hardcoding detectada por AST > 0. | Se invoca al Proveedor D (cuota media) exclusivamente para auditar el diff del último commit. | Auditar código que falla tests unitarios es desperdicio de tokens caros. |
| **Métricas Q05, P01, P02** | Rejection Logger activo Y `evaluaciones_totales > 0` Y `eventos_ejecutados > 0` durante 48h continuas. | Archivero empieza a calcular ratios y escribir en `logs/productividad.json`. | Las métricas de throughput y calidad requieren flujo real. |
| **Proceso P01 (CAPA Formal)** | Se detecta un defecto Clase C0 o C1 (fuga de datos, corrupción de estado) en entorno de simulación. | Oráculo pausa el pipeline y genera ticket estructurado para el Constructor. | CAPA reactivo basado en anomalía real, no preventivo documental. |
| **SPC Básico (I-MR sobre PnL)** | `n_trades >= 30` acumulados en simulación con varianza no nula. | Oráculo calcula límites de control y alerta si punto fuera de 3-sigma. | SPC con n<30 o varianza 0 genera falsas alarmas o líneas planas inútiles. |
| **Proceso P03 (Control de Cambios Formal)** | Transición de TRL 4 a TRL 5 (Integration). | Archivero congela `baseline_inmutable.json` y exige tag de git para cada avance. | Antes de TRL 5, los cambios son iteraciones rápidas de desarrollo, no cambios de proceso controlado. |
| **Roles Explorador + DoE Taguchi** | Monitor de Agotamiento (§B.15) indica meseta (ΔMétrica < ε por 5 iteraciones) en TRL 5+. | Se habilita cuota del Proveedor C para proponer hipótesis disruptivas. | Explorar nuevas teorías cuando el sistema actual ni siquiera funciona es fuga de recursos. |
| **Capa ISO Completa (P04, P06, P08, P09, Matrices)** | Inicio de fase SDCA (4 semanas) en cuenta Demo/Staging (TRL 7). | Se despliegan los templates documentales y revisiones periódicas. | La certificación/gobernanza pesada solo protege valor ya demostrado, no hipótesis. |

### 4.3 Control de Presupuesto (Anti-Saturación de Tokens)

Para proteger los ~100M tokens por motor principal:

1.  **Presupuesto de Contexto Máximo por Ciclo:** El prompt enviado al Constructor y Red Team no debe exceder los 15,000 tokens de contexto histórico. El resto debe ser el diff de código y el output del Oráculo. La inclusión del Plano Maestro v2.8 completo en el prompt system está **prohibida**; solo se inyectan las reglas del SMVP activo.
2.  **Circuit Breaker de Burocracia:** Si el ratio `(Tokens gastados en documentación/justificación) / (Tokens gastados en código/tests)` supera 0.5 en cualquier ciclo, el Archivero aborta el ciclo y emite alerta de "Deriva Burocrática".
3.  **Uso Exclusivo de Modelos Económicos para Routing:** El Explorador (Proveedor C) hace el triaje inicial. Solo si la hipótesis pasa el filtro sintáctico del Archivero se escala al Constructor (Proveedor A/B).

---

## RESOLUCIÓN TÉCNICA ESPECÍFICA SOBRE EL REPOSITORIO (EVIDENCIA DE RIGOR)

Para demostrar que este análisis no es superficial, se exponen las correcciones deterministas exactas derivadas del cruce v2.8 vs Código Fuente:

1.  **Defecto C7 (Watchdog Infinito):**
    *   *Archivo:* `ARRANCAR_GEN1_FUSION.bat`
    *   *Hallazgo:* El script tiene `:LOOP` y `goto LOOP` tras un error, sin contador. Si `bot_gen1_fusion_v61.py` falla por C5 o C6, entrará en bucle infinito consumiendo CPU y generando logs basura.
    *   *Fix SMVP:* Añadir `set /a intentos+=1` y `if %intentos% geq 5 goto FIN_ERROR`.

2.  **Defecto C5/C6 (Entorno y Dependencias):**
    *   *Archivo:* `requirements.txt` (88 bytes) vs imports en `xm_forex/hft_stochastic.py` (`sklearn`, `scipy`), `xm_forex/backtest.py` (`numpy`, `pandas`), `bot_gen1_fusion_v61.py` (`MetaTrader5`).
    *   *Hallazgo:* 88 bytes no cubren estas librerías. `INSTALAR.bat` crea `.venv` pero `ARRANCAR_GEN1_FUSION.bat` llama a `py` (intérprete global).
    *   *Fix SMVP:* Regenerar `requirements.txt` usando `pip freeze` en entorno limpio. Modificar `ARRANCAR...bat` línea 5 a `call .venv\Scripts\activate.bat` antes de `py ...`.

3.  **Defecto C1/C2 (Desalineación ID/Ruta):**
    *   *Archivo:* `experimento_tiro_unico_500/auditoria_sdca_control.py` vs `bot_gen1_fusion_v61.py`.
    *   *Hallazgo:* El auditor busca `MAGIC_20X = 16022026` y archivo `estado_sprint_20x.json`. El bot Gen1 usa `MAGIC_GEN1 = 66202600` y archivo `gen1_fusion_state.json`. Son universos paralelos.
    *   *Fix SMVP:* Extraer `MAGIC_NUMBER` y `STATE_FILE_PATH` a un archivo `config_producto/entorno_ejecucion.json` único, inyectado vía variable de entorno o argumento CLI a ambos scripts.

4.  **Bug de Anexo B (§B.37):**
    *   *Hallazgo declarado en v2.8:* "t03_arranque_30s captura TimeoutExpired y devuelve True".
    *   *Acción:* En `pre_deployment_checklist.py` (pendiente de crear/completar), el bloque `except subprocess.TimeoutExpired:` debe retornar `False, "C7: Watchdog timeout"`, no `True`.

5.  **Config.json Muerto (C22/C23):**
    *   *Archivo:* `config.json`
    *   *Hallazgo:* Contiene claves raíz `"pairs": ["USD/JPY"]` y dentro de `"profiles" -> "mediano_plazo" -> "pairs": ["USD/JPY", "CAD/JPY"]`. Además, hay otra clave raíz `"mediano_plazo"` duplicada al final del JSON. `settings.py` hace `_deep_merge`, pero la estructura es frágil y propensa a sobrescrituras silenciosas.
    *   *Fix SMVP:* Validar `config.json` contra un JSON Schema estricto en el Archivero antes de cada arranque. Eliminar duplicados de raíces.

---

## CONCLUSIÓN Y PRÓXIMO PASO OBLIGATORIO

El Plano Maestro v2.8 es arquitectónicamente impecable para una planta madura (TRL 7-9), pero es **letal** si se intenta implementar completo en el estado actual del repositorio (TRL 1-2 con 26 defectos críticos). 

Como Ingeniero Principal de Viabilidad, dictamino que la iteración actual (Ronda 01) debe ignorar el 80% del documento v2.8 (todo lo relativo a ISO, SPC, MSA, Red Team, Explorador y métricas científicas) y concentrar el 100% de los tokens disponibles del Constructor en ejecutar el **Subconjunto Mínimo Viable de Planta (SMVP)** definido en el Objetivo 3.

**Orden de ejecución inmediata para el Constructor:**
1. Corregir `requirements.txt` y scripts `.bat` para forzar uso de `.venv` (Cierra C5, C6).
2. Implementar `rejection_logging.py` e inyectarlo en `main.py` y bots activos (Cierra C3).
3. Refactorizar constantes MAGIC y rutas de estado a un config externo compartido (Cierra C1, C2).
4. Añadir límite de reintentos al Watchdog (Cierra C7).
5. Ejecutar T01-T04 (Smoke Tests) mediante el Oráculo.

Hasta que estos 5 pasos no devuelvan `Exit Code 0` y el sistema genere su primer log de rechazo válido, cualquier discusión sobre capacidades de proceso (Cpk), diseño de experimentos (DoE) o auditorías internas (P04) será suspendida por considerarse **teatro de calidad**.

[FIN DEL INFORME TRACK 2 - RONDA 01]