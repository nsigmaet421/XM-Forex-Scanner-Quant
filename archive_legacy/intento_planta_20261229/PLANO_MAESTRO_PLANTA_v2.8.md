# v2.8 — Plano Maestro de la Planta de I+D+i Industrial (Sistema de Gestión Integrado)

Naturaleza: este documento especifica la Planta de I+D+i como un sistema de gestión industrial integrado, conforme a normas internacionales verificables. Define procesos transversales, matriz de trazabilidad normativa y plan de implantación escalonado. La planta es agnóstica al dominio; el DUT se inyecta como artefacto externo.

Regla de autoría: cada afirmación se etiqueta como [CONFIRMADO], [HIPÓTESIS], [DECISIÓN DE PLANTA], [DECISIÓN DEL OPERADOR] o [PENDIENTE]. Ninguna afirmación de conformidad normativa será aceptada sin matriz de trazabilidad y evidencia verificable.

Versión: 2.8
Fecha: 2026-12-29
Estado: Arquitectura de gestión definida. Auditoría de brechas completada. Implantación pendiente de Fase F0.

## ÍNDICE

1.  Naturaleza Dual del Sistema
2.  El Entorno de Ejecución y las Restricciones del Operador
3.  El Sistema de Estudio y el Artefacto Bajo Prueba (DUT)
4.  La Planta (el aparato)
5.  El Marco Normativo Integrado
6.  Los Roles y las Ciencias Duras
7.  La Máquina de Estados y los Gates
8.  La Evidencia y la Auditoría
9.  La Economía de Tokens
10. Gobernanza del Operador, Kill-Switch y Transferencia a Producción
11. La Hoja de Ruta Evolutiva
12. Los Anexos Ejecutables
13. El Estado Actual y el Próximo Paso
14. Declaración de Rol y Pureza de Planta para la IA
15. Sistema de Calidad Experimental
16. Sistema de Gestión Industrial Integrado

---

## 1. NATURALEZA DUAL DEL SISTEMA

### 1.1 Qué es este proyecto

[DECISIÓN DE PLANTA]

Un proyecto de investigación y desarrollo industrial con un solo objetivo: validar y escalar un prototipo único maestro (DUT) mediante producción en masa de conocimiento experimental, bajo restricciones externas declaradas por el Operador.

-   Método: Ingeniería industrial (APICS DCOR, ISO 56001/56002, ISO 9001, ISO/IEC/IEEE 15288, Stage-Gate, DFSS/DMADV, Lean, Six Sigma, TOC).
-   Ventaja estructural: capacidad de iteración experimental en serie sin impacto en el entorno operativo real hasta completar validación SDCA.
-   Separación estricta: la planta produce evidencia de calidad; el Operador define la estrategia y los criterios de aceptación.

### 1.2 La tesis de la planta (CONFIRMADO)

[CONFIRMADO] — La ventaja estructural de la planta industrial:

-   Un sistema ad-hoc no puede distinguir entre fallo de implementación, sesgo de datos y deriva estadística. Está condenado a la autoevaluación subjetiva.
-   Una planta de I+D+i con oráculo determinista, regression suite TRL 3–6 y rejection logging completo tiene capacidad de falsación objetiva. Eso permite una dinámica de mejora continua imposible para sistemas no instrumentados.

### 1.3 La paradoja de la selección múltiple y su solución

[DECISIÓN DE PLANTA] — Toda iteración experimental sobre muestra finita introduce riesgo de sobreajuste por selección múltiple. Si se evalúan N hipótesis sin corrección estadística, la tasa de falsos positivos converge a 1. Solución: Pre-registro + Corrección DSR/PBO + Golden Set Virgen + Stopping Time Estadístico.

### 1.4 Las Cuatro Trampas Superadas

[CONFIRMADO] — Evidencia experimental:

-   Manufactura en masa sin gobernanza: múltiples agentes en paralelo sin documentos rectores producen cero producto superior. Lo secuencial no se paraleliza sin contratos de interfaz.
-   Sesgo de corpus: sin marcos normativos explícitos, los LLMs derivan a dominios no especificados o papers académicos desconectados de la realidad operativa.
-   Auto-evaluación sin Oráculo: ningún LLM puede auditar su propio código de forma determinista.
-   Congelamiento sin pruebas: "Frozen ≠ Untested". Silencio operativo por saltar TRL 3–6 es síntoma de defecto de proceso, no de estabilidad.

### 1.5 Hallazgos de auditoría en DUT_ACTUAL (ENSAMBLADO v2.8)

#### §B.1 — Defectos C1–C26 COMPLETOS (Patrones Genéricos de Fallo)

[CONFIRMADO]

Los 26 patrones de defecto verificados por lectura de código del DUT:

| # | Patrón de Defecto | Clase de Impacto |
| :--- | :--- | :--- |
| C1 | Desalineación de ID de instancia entre ejecutor y auditor | Auditor nunca ve al DUT. Reporta "0 eventos" por construcción. |
| C2 | Ruta de estado desalineada entre ejecutor y auditor | Auditor no conoce contadores ni hitos operativos. |
| C3 | Ausencia total de Rejection Logging | Cero eventos indiagnosticable. |
| C4 | Script de cierre periódico no existe | Protocolo de auditoría semanal no ejecutable. |
| C5 | Archivo de dependencias incompleto | Redeploy limpio no reproduce entorno. |
| C6 | Script de arranque usa intérprete global, no entorno virtual | Intérprete distinto al que tiene dependencias instaladas. |
| C7 | Watchdog reinicia infinitamente sin límite | Bucle de reinicios que simula actividad falsa. |
| C8 | Salida código 0 ante condición transitoria de error | Proceso muere silenciosamente sin alerta. |
| C9 | Heartbeat escrito antes de verificar conexión activa | Heartbeat "ALIVE" aunque entorno caído. |
| C10 | Contadores contaminados tras reinicio por índice fijo | Acumulación espuria de métricas históricas. Reset de hitos. |
| C11 | Normalización de magnitud redondea al alza hasta mínimo | Escalado desproporcionado en instancias pequeñas. |
| C12 | Código de retorno no verificado en operaciones externas | Sistema cree que operación se completó cuando fue rechazada. |
| C13 | Identificador de orden usado como identificador de posición | En entornos hedging, modificación falla sin aviso. |
| C14 | Clave anti-duplicado permite múltiples instancias sobre misma entidad | Exposición duplicada no contemplada por límites. |
| C15 | Instancias en estado neutro no cuentan como activas | Se permite nueva entrada encima de instancia existente. |
| C16 | Riesgo agregado de escalonamiento excede límite aprobado | Peor caso neto supera tolerancia de portafolio. |
| C17 | Hito contable, no físico | Sistema no tiene API de verificación externa. Re-inyección devuelve fondos sin comprobante. |
| C18 | Nomenclatura exagera complejidad matemática | Módulos existen pero no se usan. Métricas mal nombradas. |
| C19 | Métricas falsas en auditor: disponibilidad constante, calidad con objetivo inconsistente | Tablero industrial no mide lo que declara. |
| C20 | Módulo crítico nunca se importa → NameError silenciado | Código muerto que finge funcionar. |
| C21 | Operaciones corren antes de inicializar base de datos | Primer arranque falla silenciosamente. |
| C22 | Bug de merge de perfiles: configuración raíz sobrescribe mercado | Entidad específica nunca se procesa. Config muerta. |
| C23 | Lógica ignora config: parámetros hardcodeados difieren de declaración | Parámetros "congelados" no son los que ejecuta el código. |
| C24 | Drift de versiones: README, main, config, dashboard con IDs distintos | No hay única fuente de verdad. |
| C25 | Cero tests del componente de producción. Cache commiteado | Componente que interactúa con entorno real sin pruebas. |
| C26 | Sin evidencia commiteada: logs excluidos, reportes ausentes, estado con cero eventos desde fecha X | Benchmarks documentados son de simulación, no de corrida real. |

#### §B.2 — H1–H6 COMPLETAS (Hipótesis de Integración)

[HIPÓTESIS] — Requieren diagnóstico de §B.28.

| # | Hipótesis | Plausibilidad | Cómo se confirma |
| :--- | :--- | :--- | :--- |
| H1 | Desfase horario en validación de frescura: reloj servidor vs UTC → diferencia > umbral → devuelve None siempre | Código mezcla zonas horarias | int(time.time()) - int(event.time) por entidad |
| H2 | ModuleNotFoundError: dependencia crítica en intérprete del script de arranque | C5+C6 | python -c "import dependencia_critica" |
| H3 | Permiso de ejecución = False al arrancar → salida limpia → script en pause | C8 | api.info().execution_allowed |
| H4 | Consulta histórica con datetimes tz-aware lanza excepción cada ciclo | API trabaja en hora servidor | Buscar [WARN] repetidas en logs |
| H5 | Umbral de admisión más estricto que distribución física del entorno | Calibrado para entorno A vs B | Medir ratio señal/ruido real |
| H6 | Nombres de entidad inexistentes en catálogo | Fallback insuficiente | api.entities_get() |

#### §B.3 — Tabla de tests que DUT_ACTUAL habría fallado

| Test | Estado | Nota |
| :--- | :--- | :--- |
| Integration: auditor ve al DUT (mismo ID) | ❌ FALLA — CONFIRMADO (C1) | ID_A vs ID_B |
| Integration: auditor lee state correcto | ❌ FALLA — CONFIRMADO (C2) | ruta_A vs ruta_B |
| Scenario: existe rejection log | ❌ FALLA — CONFIRMADO (C3) | Cero logging |
| Integration: existe script de cierre | ❌ FALLA — CONFIRMADO (C4) | 404 |
| Smoke: import dependencia en intérprete .bat | ⚠️ PENDIENTE (H2) | Requiere VM |
| Unit: validación frescura con offset servidor | ⚠️ PENDIENTE (H1) | Requiere VM |

4 confirmados + 2 pendientes. Ninguno requiere semanas: minutos u horas.

#### §B.4 — Regla operativa resultante

[CONFIRMADO]

SDCA ("congelado") significa mantener parámetros fijos durante 4 semanas después de haber aprobado TRL 3–6. Nunca significa desplegar sin pruebas automatizadas.

---

## 2. EL ENTORNO DE EJECUCIÓN Y LAS RESTRICCIONES DEL OPERADOR

### 2.1 Separación entre Entorno Físico y Planta `[DECISIÓN DE PLANTA]`

La planta no contiene parámetros hardcodeados de ningún mercado, bróker, activo ni tamaño de capital. Todo entorno operativo (simulación, sandbox, Demo/Staging o Producción) se inyecta mediante el archivo externo `config_producto/entorno_ejecucion.json`, que especifica:

-   Unidades de cuenta, restricciones de redondeo/truncamiento (`floor`), costos de fricción (spread, comisiones, latencia) y horarios operativos válidos.
-   Nivel de aislamiento (`SANDBOX`, `STAGING_SDCA`, `PRODUCCION`).

### 2.2 Restricciones Inviolables del Operador (`Lista Roja Externa`) `[DECISIÓN DEL OPERADOR]`

Las restricciones estratégicas que el Operador impone sobre el producto se declaran exclusivamente en `config_producto/lista_roja_operador.json`.

-   **Función de la Planta:** Leer `lista_roja_operador.json` antes de cada gate y bloquear automáticamente (`Andon`) cualquier candidato cuyo código o configuración contradiga las restricciones vigentes declaradas por el Operador.
-   **Regla de Coherencia:** Una restricción declarada en `lista_roja_operador.json` que no coincida con los parámetros activos del `DUT` invalida el expediente hasta que ambos se alineen.

### 2.3 Las Tres Columnas de Validación Industrial

[DECISIÓN DE PLANTA] — restricciones inviolables de la planta:

-   Separación Estricta Planta/Dominio: la planta valida calidad de ingeniería; nunca opina sobre estrategia.
-   Física Exacta del Entorno: toda validación respeta las restricciones declaradas en `entorno_ejecucion.json` (truncamiento, fricción, horarios).
-   Ingeniería Industrial vs. Ciencia del Dominio: gestión como proceso de ingeniería de sistemas, no como optimización de negocio.

[CONFIRMADO] Aclaración: la Columna 1 autoriza validación rigurosa, no intervención estratégica. El riesgo relevante es el agregado del portafolio de pruebas, no el parámetro individual de la orden.

### 2.4 La Lista Roja (Inyección Externa)

[DECISIÓN DEL OPERADOR] — prohibiciones absolutas declaradas en `lista_roja_operador.json`:

-   Prohibido modificar umbrales de riesgo sin aprobación explícita.
-   Prohibido diversificar fuera del conjunto de entidades vigente.
-   Prohibido eliminar mecanismos de escalonamiento atómico.
-   Prohibido simular horizontes infinitos sin retiro parcial y parada terminal.
-   Prohibido modificar directorio de experimento sin pasar el gate.

[CONFIRMADO] Corrección: una regla que el código viola sistemáticamente no es regla: es decoración. La planta bloquea candidatos incoherentes con la lista roja vigente.

#### §B.5 — 4 componentes de la "i" de innovación

[DECISIÓN DE PLANTA]

Componente 1 — Innovación de Producto: DUT es producto nuevo: propósito nuevo, proceso nuevo (iteraciones Kaizen + I+D industrial), método nuevo (ingeniería industrial aplicada a prototipos únicos).

Componente 2 — Innovación de Proceso: el I+D es proceso replicable: PDP, marcos normativos (APICS DCOR, ISO 56002, Stage-Gate), 6 herramientas del modo ingeniería (DFMEA, DoE Taguchi, Cpk/Cpm, pre-registro, tamaño de muestra, SPC I-MR), 8 artefactos por iteración.

Componente 3 — Innovación de Modelo de Negocio: proceso formal de transferencia del prototipo a operación real. Ver §B.20 (Transferencia SDCA → Real).

Componente 4 — Protección de Know-How: decisión sobre propiedad intelectual. Pendiente de v2.9.

---

## 3. EL SISTEMA DE ESTUDIO Y EL ARTEFACTO BAJO PRUEBA (DUT)

### 3.1 Los dos componentes del producto

[DECISIÓN DE PLANTA] — El producto tiene dos piezas acopladas:

El Sistema de Estudio: motor de simulaciones, Monte Carlo, backtests, DoE, calibración de herramientas. Produce el conocimiento que el DUT usa.

El DUT (Device Under Test): motor de ejecución. Recibe la configuración del estudio, ejecuta en entorno aislado, produce telemetría que recalibra el estudio.

Ciclo cerrado: el estudio valida y mejora al DUT; la telemetría del DUT recalibra al estudio.

### 3.2 Contrato del Artefacto Bajo Prueba (`DUT — Device Under Test`) `[DECISIÓN DE PLANTA]`

Para que un prototipo sea admitido en la línea de validación de la planta, debe cumplir 5 contratos de interfaz:

1.  **Fuente Única de Parámetros:** Leer el 100% de sus umbrales desde un archivo de configuración versionado (cero parámetros hardcodeados en lógica).
2.  **Causalidad Estricta:** Prohibición verificable por `AST` de acceso a datos futuros (look-ahead bias). La validación requiere pruebas dinámicas de causalidad temporal, no solo análisis estático.
3.  **Persistencia Atómica de Estado:** Capacidad de reiniciar sin corromper contadores ni duplicar operaciones.
4.  **Instrumentación Completa de Rechazos:** Declarar su catálogo de filtros en `catalogo_filtros_dut.json` y registrar cada evaluación descartada en `logs/rechazos.csv`.
5.  **Aislamiento de Entorno:** Cero escritura fuera de su directorio asignado.

### 3.3 La estrategia (decisión del Operador, no de la planta)

[DECISIÓN DEL OPERADOR] — Los valores concretos de la estrategia (qué métrica mínima, qué Cpk mínimo, qué n mínimo, qué filtros, qué parámetros) los decide el Operador. La planta los mide y reporta. La planta no diseña la estrategia.

### 3.4 El objetivo de la estrategia

[DECISIÓN DEL OPERADOR] — Definido en `logs/objetivos_operador.json`. La planta valida cumplimiento contra baseline; no define metas.

#### §D.1 — Matriz de Trazabilidad: Defecto → Test → Corrección

[DECISIÓN DE PLANTA] — Puente directo entre el DUT y la planta:

| Defecto | Test que lo cubre | Corrección propuesta | Etapa |
| :--- | :--- | :--- | :--- |
| C1 | T15 | Alinear ID de instancia entre ejecutor y auditor | Etapa 1.5 |
| C2 | T16 | Alinear ruta de estado entre ejecutor y auditor | Etapa 1.5 |
| C3 | T19/T20/T21 | Implementar rejection_logging.py (§B.27) | Etapa 1.5 |
| C4 | T17 | Crear script de cierre o borrar referencia | Etapa 1.5 |
| C5 | T02 | Añadir dependencia crítica a requirements.txt | Etapa 1 |
| C6 | T01 | Cambiar script a entorno virtual | Etapa 1 |
| C7 | T03/T04 | Añadir límite de reintentos y alerta al watchdog | Etapa 1.5 |
| C8 | T03/T04 | Watchdog distingue "final limpio" de "transitorio" | Etapa 1.5 |
| C9 | T22 | Mover heartbeat después de verificar conexión | Etapa 1.5 |
| C10 | T08 | Persistir contadores con timestamp; no reprocesar histórico | Etapa 1.5 |
| C11 | T06/T07 | Normalización floor estricto; no elevar a mínimo | Etapa 1.5 |
| C12 | T10 | Verificar código de retorno en toda operación externa | Etapa 1.5 |
| C13 | T11 | Usar API de posiciones para identificador correcto | Etapa 1.5 |
| C14 | T12 | Clave anti-duplicado por entidad, no entidad_canal | Etapa 1.5 |
| C15 | T13 | Instancia en estado neutro cuenta para cupo de exposición | Etapa 1.5 |
| C16 | T14 | Cap de riesgo agregado ≤ límite aprobado | Etapa 1.5 |
| C17 | T09 | Hito físico: verificación externa comprobada (§B.32) | Etapa 2 |
| C18 | — | Renombrar métricas engañosas a nombres reales | Etapa 2 |
| C19 | — | Corregir métricas de auditor: disponibilidad real, calidad consistente | Etapa 2 |
| C20 | — | Importar módulo crítico o eliminar bloque muerto | Etapa 2 |
| C21 | — | Inicializar DB antes de operaciones | Etapa 2 |
| C22 | T18 | Corregir merge de perfiles; eliminar config muerta | Etapa 2 |
| C23 | T18 | Lógica lee parámetros del config | Etapa 2 |
| C24 | — | Fuente única de versión (version.json) | Etapa 2 |
| C25 | — | Tests para normalización, contadores, escalonamiento | Etapa 1.5 |
| C26 | — | Commitear bitácora, reportes, evidencia de ejecución | Etapa 2 |

---

## 4. LA PLANTA (EL APARATO)

### 4.1 Qué es la planta

[DECISIÓN DE PLANTA] — Un departamento de I+D+i industrial que recibe la estrategia como input, la mide, la valida, la rechaza o la promueve. La planta no diseña la estrategia.

### 4.2 Lo que la planta decide

[DECISIÓN DE PLANTA]:

-   Cómo se estructura un gate
-   Qué métricas de ingeniería se usan para validar
-   Cómo se detecta un fallo de proceso
-   Cómo se conserva la evidencia
-   Cómo se promueve o rechaza
-   Cómo se generan versiones disruptivas
-   Cómo se mide la productividad del laboratorio

### 4.3 Lo que la planta NO decide

[DECISIÓN DEL OPERADOR]:

-   Qué estrategia opera el DUT
-   Qué valores específicos de negocio son aceptables
-   Qué parámetros de dominio se congelan
-   Qué filtros de admisión se aplican
-   Qué entidades se procesan
-   Qué eventos son "buenos"

### 4.4 La planta como sistema de gestión

[DECISIÓN DE PLANTA] — Cuatro estándares internacionales armonizados:

-   APICS DCOR: flujo operativo Plan → Research → Design → Integrate → Amend
-   ISO 56002: Sistema de Gestión de la Innovación (8 secciones PDCA)
-   ISO 16290: TRL 1–9, la planta no permite saltos
-   DFSS / DMADV: pre-registro, DFMEA, DoE Taguchi, Cpk
-   Industria 4.0/5.0/6.0: Gemelo Digital, Humano al centro, Jidoka

---

## 5. EL MARCO NORMATIVO INTEGRADO

### 5.1 Arquitectura de Marcos Normativos

[DECISIÓN DE PLANTA] — Asignación de responsabilidades por marco:

| Responsabilidad | Marco de Referencia | Función en la Planta | Requisitos Clave Aplicables |
| :--- | :--- | :--- | :--- |
| Arquitectura de procesos I+D | APICS DCOR | Organizar cadena de desarrollo e investigación | Plan, Research, Design, Integrate, Amend |
| Gestión de innovación | ISO 56001:2024 / ISO 56002:2019 | Gobernar actividades y capacidades de innovación | Contexto, Liderazgo, Planificación, Soporte, Operaciones, Evaluación, Mejora |
| Sistema de calidad | ISO 9001:2015 | Establecer procesos, responsabilidades, controles y mejora | §4-§10 completos, escalados por TRL |
| Ingeniería de sistemas | ISO/IEC/IEEE 15288:2023 | Gestionar ciclo de vida e integración técnica | Procesos de acuerdo, técnicos, organizacionales |
| Diseño de calidad | DFSS / DMADV | Diseñar procesos y componentes con requisitos verificables | Pre-registro, DFMEA, DoE Taguchi, Cpk |
| Mejora de procesos | Six Sigma / DMAIC | Reducir defectos y variabilidad de procesos existentes | Define, Measure, Analyze, Improve, Control |
| Control estadístico | NIST/SEMATECH SPC | Monitorizar estabilidad y detectar causas especiales | Gráficos de control, capacidad, reglas de reacción |
| Flujo y productividad | Lean / TOC | Gestionar desperdicios, capacidad y cuellos de botella | Valor, flujo, pull, perfección; restricciones |
| Validación experimental | Diseño de experimentos e inferencia estadística | Producir evidencia científica defendible | Pre-registro, aleatorización, corrección multiplicidad |

Integración explícita: DCOR es la cadena de valor. ISO 9001 es el sistema de gestión que la gobierna. ISO 56001 gobierna la exploración. Six Sigma/SPC son herramientas de control dentro del sistema. Lean/TOC optimizan el flujo. 15288 asegura integridad del ciclo de vida.

Zonas de aplicación para resolver tensión exploración/consistencia:
- Exploración (TRL 1-4): ISO 56002 + DCOR Research/Design. Tolerancia al fracaso documentada.
- Validación/Promoción (TRL 5-9): ISO 9001 + DCOR Integrate/Amend. Consistencia y prevención.
- Handoff documentado en logs/transicion_exploracion_validacion.json.

### 5.2 APICS DCOR

[CONFIRMADO] — Flujo operativo en 5 bloques: Plan, Research, Design, Integrate, Amend. Integra D3.3 (Acquire Knowledge: KAxxx) y D3.5 (Build & Test Prototype: Hxxx, TIxxx).

### 5.3 ISO 56002

[CONFIRMADO] — Sistema de Gestión de la Innovación. 8 secciones: Contexto, Liderazgo, Planificación, Soporte, Operaciones, Evaluación, Mejora.

### 5.4 ISO 16290 (TRL)

#### §B.8 — TRL 1–9 detallado

[CONFIRMADO] — La planta escala el prototipo nivel por nivel:

| TRL | Fase | Evidencia exigida |
| :--- | :--- | :--- |
| 1–2 | Formulación | Hipótesis, pre-registro, mecanismo científico |
| 3–4 | Laboratorio | Smoke test + unit tests (§B.26 niveles 1–2) |
| 5–6 | Challenger integrado | Integration test + dry run 24h (§B.26 niveles 3–4) |
| 7–8 | SDCA Demo/Staging | 4 semanas con telemetría real y rejection log activo |
| 9 | Producción | Operación en entorno real con kill-switch verificado |

La planta no permite saltos de TRL. DUT_ACTUAL saltó de TRL 2 a TRL 7–8 sin pasar TRL 3–6. Ese es el defecto de proceso.

### 5.5 DFSS / DMADV

#### §B.9 — DFSS/DMADV detallado

[CONFIRMADO] — Exige:

-   Pre-registro previo de cada cambio (hipótesis escrita antes de correr la prueba)
-   DFMEA (Design Failure Mode and Effects Analysis) con RPN ≤ 100 por modo de falla
-   DoE Taguchi de 3 niveles (bajo/nominal/alto) buscando mesetas con variación < 5%
-   Cpk ≥ 1.33 sobre métricas de ejecución

### 5.6 Industria 4.0/5.0/6.0

#### §B.10 — Industria 4.0/5.0/6.0 detallado

[CONFIRMADO]:

-   Industria 4.0: Gemelo Digital (simulación + telemetría real de SDCA).
-   Industria 5.0: el humano (Operador) permanece en el centro como estratega y juez final.
-   Industria 6.0: auto-falsación y paros automáticos (Jidoka / Andon) ante anomalías o deriva.

---

## 6. LOS ROLES Y LAS CIENCIAS DURAS

### 6.1 Los roles de la planta

[DECISIÓN DE PLANTA] — 3 roles LLM + 2 componentes Python + 1 Operador:

| Rol | Tipo | Función | Ciencias duras (MVP → techo) |
| :--- | :--- | :--- | :--- |
| Explorador | LLM | S2: RESEARCH — investigar teorías (KA), pre-registrar hipótesis (H) | Estadística → series temporales, EVT, procesos puntuales, Markov |
| Constructor | LLM | S3: DESIGN, S5: AMEND — escribir código, DFMEA/DoE, corregir | Programación, álgebra lineal → optimización convexa, control óptimo |
| Red Team | LLM | S3: DESIGN — auditar a ciegas, buscar leakage/overfitting/hardcoding | Six Sigma → T² Hotelling, DoE Taguchi, CUSUM, Shiryaev-Roberts |
| Oráculo | Python determinista | S4: INTEGRATE — sandbox, AST, Regression Suite | Ciencias de la computación, análisis estático, sandboxing |
| Archivero | Python determinista | S1, S4, S6 — FSM, esquemas, SHA-256, n_trials, tokens | Ingeniería de sistemas, criptografía, JSON Schema |
| Operador | Humano | Definir objetivos, aprobar inversiones, decidir promoción | Ingeniería industrial, gestión de innovación |

#### §B.11 — Ciencias duras MVP → techo por rol

[DECISIÓN DE PLANTA]

| Rol | Ciencias duras (MVP → techo maduro) |
| :--- | :--- |
| Explorador | Estadística descriptiva y probabilidad → series temporales, EVT (GPD), procesos puntuales, Markov, teoría de la información |
| Constructor | Programación Python, álgebra lineal, cálculo → optimización convexa, Bellman (SSP), control óptimo (HJB), cálculo estocástico |
| Red Team | Six Sigma básico, SPC I-MR → T² Hotelling, DoE Taguchi, CUSUM, Shiryaev-Roberts, cópulas, EVT multivariada |
| Oráculo | Ciencias de la computación, análisis estático AST, sandboxing, captura determinista |
| Archivero | Ingeniería de sistemas, criptografía (SHA-256), JSON Schema, trazabilidad |
| Operador | Ingeniería industrial (APICS DCOR, ISO 56002, Stage-Gate, TOC, Lean), visión de negocio |

### 6.2 El pool élite de proveedores

[CONFIRMADO] — Proveedores de modelos con cuotas asignadas:

| Prioridad | Proveedor | Modelo | Cuota | Rol |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Proveedor A | Modelo Principal | Alta | Constructor Principal |
| 2 | Proveedor B | Modelo Alterno | Alta | Constructor Alterno |
| 3 | Proveedor C | Modelo Económico | Ilimitada (RPM limitado) | Explorador |
| 4 | Proveedor D | Modelo Adversario | Media + cuota diaria | Red Team |

### 6.3 Aislamiento de proceso, herencia de estado

#### §B.13 — Aislamiento de proceso + herencia completa

[DECISIÓN DE PLANTA]

Lo que se HEREDA (estado compartido entre iteraciones):

-   Código del prototipo vigente (solo lectura)
-   BITACORA_KAIZEN.md
-   Lista de hipótesis falsadas (registro_hipotesis.json)
-   Conocimiento incorporado (KAxxx) y herramientas mejoradas (TIxxx)
-   Lecciones aprendidas de generaciones cerradas
-   Baseline inmutable + Golden Set sellado (§B.25)
-   Registro de rechazos acumulados (logs/rechazos.csv)
-   Objetivos del Operador (logs/objetivos_operador.json)

Lo que se AÍSLA (proceso interno del ciclo):

-   Razonamiento interno del Explorador y Constructor
-   Identidad del modelo autor frente al Red Team
-   Juicio del Red Team antes de S5: AMEND
-   Output del Red Team antes de que el Constructor termine

### 6.4 Bibliografía por rol y fase

#### §B.12 — Bibliografía completa por rol y fase

[DECISIÓN DE PLANTA]

Explorador:

| Fase | Bibliografía obligatoria |
| :--- | :--- |
| 1 (MVP) | Estadística descriptiva; Econometría básica; Probabilidad |
| 2 | Series temporales; Inferencia estadística |
| 3 | Teoría de valores extremos; Procesos puntuales; Modelos ocultos; Teoría de la información |
| 4 | Matrices aleatorias; Complejidad; Redes; Teoría de juegos |

Constructor:

| Fase | Bibliografía obligatoria |
| :--- | :--- |
| 1 (MVP) | Programación; Álgebra lineal; Cálculo |
| 2 | Optimización convexa; Métodos numéricos |
| 3 | Programación dinámica; Control óptimo; Computación matricial |
| 4 | Cálculo estocástico; Optimización robusta; Análisis funcional |

Red Team:

| Fase | Bibliografía obligatoria |
| :--- | :--- |
| 1 (MVP) | Six Sigma; Control estadístico de calidad |
| 2 | Diseño y análisis de experimentos; SPC avanzado |
| 3 | Análisis secuencial; Detección de cambios abruptos; Teoría de decisiones |
| 4 | EVT multivariada; Cópulas; Teoría de la información avanzada |

Validación estadística obligatoria para el Red Team (Fase 1, no diferible):

-   Bailey & López de Prado, The Deflated Sharpe Ratio — corrección por número de pruebas
-   Bailey et al., The Probability of Backtest Overfitting (PBO/CSCV)
-   López de Prado, Advances in Financial Machine Learning, cap. 7 (purged K-fold) y cap. 11–12 (backtesting, trials counting)

Razón: con N experimentos de selección sobre los mismos datos, reportar PBO = 0.0% es señal de alarma, no certificado. El Red Team debe poder falsar cualquier benchmark que no declare su n_trials. Esta razón es estadísticamente pura y agnóstica al dominio.

---

## 7. LA MÁQUINA DE ESTADOS Y LOS GATES

### 7.1 FSM de 6 estados APICS DCOR

#### §B.14 — Contratos inmutables del FSM

[DECISIÓN DE PLANTA]:

| Estado | Input inmutable | Agente activo | Output generado | Gate de transición |
| :--- | :--- | :--- | :--- | :--- |
| S1: PLAN | orden_trabajo.json | Archivero | expediente_ciclo.json | Esquema válido + presupuesto |
| S2: RESEARCH | expediente_ciclo.json | Explorador | 01_investigacion_preregistro.json | Criterio numérico falsable + mecanismo_cientifico |
| S3: DESIGN | 01_investigacion_preregistro.json | Constructor + Red Team | 02_diseno_codigo.py + 03_auditoria_redteam.json | Red Team APROBADO + AST limpio |
| S4: INTEGRATE | 02_diseno_codigo.py + 01_investigacion_preregistro.json | Oráculo | 04_evidencia_oraculo.json + 04b_regression_report.json | Exit code 0 + TRL 3–6 en verde |
| S5: AMEND | 04_evidencia_oraculo.json + 02_diseno_codigo.py | Constructor (máx. 2 ciclos) | 05_resolucion_amend.json + código actualizado | Exit code 0 + criterio cumplido + suite en verde |
| S6: CERRADO | todos | Archivero | BITACORA_KAIZEN.md + indice_resultados.json + Baseline + Monitor | — |

Dos consultas obligatorias al cierre [DECISIÓN DE PLANTA]:

1.  ¿Supera al baseline sin regresión? → baseline_comparison.py
2.  ¿La generación está agotada? → monitor_agotamiento.py

### 7.2 Los tipos de gate

#### §B.20 — 3 tipos de gate (estadístico vs operativo vs rendimiento)

[DECISIÓN DE PLANTA] — Los gates separan validaciones distintas:

Gate Estadístico (Simulación):

-   Valida: propiedades estadísticas del DUT (métrica principal, DSR, PBO, CVaR, probabilidades de hito, mediana)
-   Muestra: n ≥ 200 eventos (dato histórico)
-   Ejecución: horas (simulación offline)
-   Cuándo: antes de SDCA

Gate Operativo (SDCA):

-   Valida: integridad operativa (fricción, rechazo log, heartbeat, crashes)
-   Muestra: n ≥ 5 eventos (dato live)
-   Ejecución: 4 semanas
-   Cuándo: después de simulación, antes de Producción

Gate de Rendimiento (Producción):

-   Valida: rendimiento real (métrica_real, Cpk_fricción, Cpk_deslizamiento)
-   Muestra: n ≥ N1, N2, N3, N4 acumulados por etapa
-   Ejecución: meses
-   Cuándo: después de SDCA

[DECISIÓN DEL OPERADOR] Los valores específicos de cada gate los fija el Operador en logs/objetivos_operador.json.

### 7.3 Promoción de versiones

[DECISIÓN DE PLANTA] — El flujo de promoción:

v(N+1) escrito
    ↓ [GATE 1] Smoke (TRL 3, 5 min)
    ↓ [GATE 2] Unit (TRL 4, 1–2 h)
    ↓ [GATE 3] Integration (TRL 5, medio día)
    ↓ [GATE 4] Dry Run 24h (TRL 6)
    ↓ [GATE 5] Baseline comparison (direction-aware)
    ↓ [DECISIÓN] Operador
    ↓ SDCA (4 semanas verificadas)
    ↓ [GATE 6] Real vs modelo
    ↓ [DECISIÓN] Operador
    ↓ Producción (escalamiento por etapas)

Cada paso es un gate. Si falla, no se avanza.

### 7.4 Regla "Frozen ≠ Untested"

#### §B.21 — Regla "Frozen ≠ Untested"

[CONFIRMADO]

SDCA ("congelado") significa mantener parámetros fijos durante 4 semanas después de haber aprobado TRL 3–6. Nunca significa desplegar sin pruebas automatizadas.

DUT_ACTUAL violó esa regla. Versiones futuras no pueden violarla. El congelamiento protege contra el tuning oportunista; no exime de la validación.

### 7.5 Regla de inicio del reloj SDCA

#### §B.22 — Regla de inicio del reloj SDCA

[DECISIÓN DE PLANTA]

El reloj de las 4 semanas no arranca con el despliegue. Arranca cuando se cumplen las tres condiciones:

1.  TRL 3–6 en verde (suite completa, reporte archivado)
2.  Primer evento ejecutado y verificado en el historial con el ID correcto
3.  rechazos.csv activo con tasa_rechazos_explicados == 100%

Estado actual [CONFIRMADO]: ninguna de las tres se cumple. Por tanto:

-   sdca_reloj_iniciado = false
-   Las semanas transcurridas desde el despliegue no cuentan como evidencia
-   El período cuenta como incidente de integración, no como validación

### 7.6 Andon de silencio

#### §B.23 — Andon de silencio

[DECISIÓN DE PLANTA]

Si pasan 5 días hábiles con evaluaciones_totales > 0 y eventos_ejecutados == 0, se dispara alerta obligatoria.

El silencio no es un estado neutral: es un síntoma.

#### §B.15 — Monitor de Agotamiento con 4 indicadores

[DECISIÓN DE PLANTA] — monitor_agotamiento.py

Los 4 indicadores:

1.  ΔMétrica < ε durante 5 iteraciones seguidas (curva de mejora aplanada)
2.  Tasa de éxito < 20% en las últimas 10 hipótesis (saturación del espacio)
3.  Meseta de parámetros (±10% sin mejora en 5 iteraciones)
4.  Cpk < 1.33 estancado durante 5 iteraciones

Salvaguarda: el monitor informa; únicamente el Operador decide cerrar la generación.

Regla de cierre: solo se recomienda abrir Gen 2 cuando convergen los 4 indicadores simultáneamente durante 5 iteraciones.

#### §B.16 — Doble vía complementaria

[DECISIÓN DE PLANTA]

-   research/track_manual/ (Operador + 1 IA): ciclo completo liderado por el Operador
-   research/track_automatizado/ (Panel Élite): ciclo completo autónomo
-   Alimentación mutua (research/shared/indice_resultados.json): publicación estandarizada, adopción cruzada (ADPxxx) y divergencia (DIVxxx)
-   Cuarentena total sobre directorio de experimento vigente

---

## 8. LA EVIDENCIA Y LA AUDITORÍA

### 8.1 Los tres candados deterministas

#### §B.24 — 3 candados deterministas

[DECISIÓN DE PLANTA] — Todo candidato debe superar tres candados antes de la decisión del Operador:

| Candado | Qué garantiza | Si falta |
| :--- | :--- | :--- |
| Baseline Inmutable | Que "mejor" tenga referencia | "Mejora" es opinión, no evidencia |
| Regression Suite | Que "mejor" no rompa nada | El bug pasa desapercibido |
| Promotion Gate | Que la decisión tenga criterio numérico | Se promueve por inercia, no por evidencia |

Las tres condiciones deben cumplirse:

1.  No regresión: ningún test falla
2.  Mejora: las métricas son ≥ baseline en todos los ejes (direction-aware)
3.  Decisión: el Operador revisa el reporte y decide

### 8.2 Baseline Inmutable y Golden Set

#### §B.25 — Baseline Inmutable + Golden Set

[DECISIÓN DE PLANTA] — logs/baseline_inmutable.json:

{
  "baseline_id": "DUT_ACTUAL",
  "fecha_sellado_utc": "2026-12-29T00:00:00Z",
  "golden_set": {
    "periodo": "<DEFINIDO_POR_OPERADOR>",
    "hash_sha256": "PENDIENTE_DE_GENERAR",
    "entidades_objetivo": "<DEFINIDO_POR_OPERADOR>",
    "resoluciones_temporales": ["<DEFINIDO_POR_OPERADOR>"],
    "fuente": "Entorno de simulación / proveedor de datos",
    "nunca_usado_en_seleccion_kaizen": true
  },
  "n_trials_declarado": null,
  "metricas_referencia": {
    "metrica_1": null,
    "metrica_2": null,
    "metrica_3": null,
    "probabilidad_hito_parcial": null,
    "probabilidad_hito_terminal": null,
    "mediana_ciclos": null,
    "cpk": null
  },
  "direccion_optimizacion": {
    "metrica_1": "max",
    "metrica_2": "max",
    "metrica_3": "max",
    "probabilidad_hito_parcial": "max",
    "probabilidad_hito_terminal": "max",
    "mediana_ciclos": "min",
    "cpk": "max"
  },
  "tolerancia_regresion": {
    "metrica_1": null,
    "metrica_2": null,
    "metrica_3": null,
    "probabilidad_hito_parcial": null,
    "probabilidad_hito_terminal": null,
    "mediana_ciclos": null,
    "cpk": null
  },
  "estado_validacion": "NO_VALIDADO"
}

Corrección metodológica obligatoria:

Problema 1: el baseline congela métricas sobreajustadas si provienen de N experimentos de selección sobre los mismos datos. Congelar esos números como "referencia inmutable" institucionaliza el sobreajuste.

Regla: el baseline debe recalcularse sobre el Golden Set con corrección por número de pruebas (DSR y PBO declarando n_trials real). El campo estado_validacion permanece en NO_VALIDADO hasta que exista ese reporte.

Problema 2: PBO = 0.0% es señal de alarma con N pruebas alto. El Red Team debe falsar cualquier benchmark que no declare su n_trials.

Problema 3: el Golden Set debe ser virgen. Si ya fue usado en iteraciones Kaizen, no es un Golden Set: es el conjunto de entrenamiento. Debe reservarse un período walk-forward que ninguna iteración haya visto.

Política de consumo del Golden Set: Cada consulta para decisión de promoción se registra en logs/golden_set_access.json. Límite máximo de consultas por generación: N (definido por Operador). Exceder límite requiere aprobación explícita.

Regla de comparación (direction-aware):

Para cada eje m:
  si direccion[m] == "max":  pasa si  candidato[m] >= baseline[m] - tolerancia[m]
  si direccion[m] == "min":  pasa si  candidato[m] <= baseline[m] + tolerancia[m]

El candidato pasa el gate solo si TODOS los ejes pasan.

### 8.3 Regression Suite TRL 3–6

#### §B.26 — Regression Suite TRL 3–6 con 22 tests

[DECISIÓN DE PLANTA] — pre_deployment_checklist.py

4 niveles obligatorios:

| Nivel | TRL | Qué verifica | Duración | Defectos que bloquea |
| :--- | :--- | :--- | :--- | :--- |
| 1. Smoke | 3 | Dependencias, imports, arranque 30s | 5 min | C5/C6/C7/C8, H2 |
| 2. Unit | 4 | Funciones críticas | 1–2 h | H1, C10–C16 |
| 3. Integration | 5 | Coherencia DUT↔Entorno↔Auditor↔logs | medio día | C1, C2, C4, C22, C23 |
| 4. Scenario & Dry Run | 6 | Force Buy/Sell/No-Signal + 24h | 1 día | C3, C9, H5 |

Inventario mínimo: 22 tests (T01–T22)

| ID | Nivel | Test | Defecto que cubre |
| :--- | :--- | :--- | :--- |
| T01 | Smoke | Import de dependencia crítica en intérprete del script | C5, C6, H2 |
| T02 | Smoke | Dependencias en requirements.txt | C5 |
| T03 | Smoke | Arranque 30s sin crash | C7, C8 |
| T04 | Smoke | Watchdog distingue final limpio de condición transitoria | C8 |
| T05 | Unit | Validación de frescura con offset servidor | H1 |
| T06 | Unit | Normalización nunca redondea al alza | C11 |
| T07 | Unit | Escalonamiento no se abre si magnitud < mínimo real | C11 |
| T08 | Unit | Persistencia sin contaminar contadores con histórico | C10 |
| T09 | Unit | Hito persiste reinicio; si se pierde, DUT se detiene | C10, C17 |
| T10 | Unit | Toda operación externa verifica código de retorno | C12 |
| T11 | Unit | Identificador usado es de posición, no de orden | C13 |
| T12 | Unit | Anti-duplicado por entidad, no por entidad_canal | C14 |
| T13 | Unit | Instancia en estado neutro cuenta para cupo de exposición | C15 |
| T14 | Unit | Riesgo agregado (base + escalonado) ≤ límite aprobado | C16 |
| T15 | Integration | ID DUT == ID auditor | C1 |
| T16 | Integration | Ruta estado DUT == ruta que lee auditor | C2 |
| T17 | Integration | Script de cierre existe y es ejecutable | C4 |
| T18 | Integration | Parámetros config == parámetros código | C22, C23 |
| T19 | Scenario | Force Buy / Force Sell ejecutan y registran | C3 |
| T20 | Scenario | No-Signal produce filas en rechazos.csv con filtro y umbral | C3 |
| T21 | Scenario | Dry run 24h: tasa_rechazos_explicados == 100% | C3, §B.17 |
| T22 | Scenario | Heartbeat no reporta ALIVE si entorno desconectado | C9 |

Regla de promoción: si un test falla, la versión no se promueve. No hay excepción.

### 8.4 Rejection Logging (Contrato Agnóstico de Telemetría) `[DECISIÓN DE PLANTA]`

Todo `DUT` debe escribir cada rechazo en `logs/rechazos.csv` con el esquema fijo:
`timestamp_utc,entidad,canal,codigo_filtro,valor_medido,umbral,detalle`

-   **Regla de Completitud:** El contador `evaluaciones_totales` se incrementa una vez por cada candidato evaluado antes de aplicar cualquier filtro, y se persiste en disco.
-   **Distinción de categorías:** `evaluaciones_totales` = aceptados + rechazos_con_log + errores_procesamiento. Cobertura de explicación = rechazos_con_log / (evaluaciones_totales - aceptados - errores_procesamiento) == 100%.
-   **Criterio de Gate:** Si un `DUT` rechaza evaluaciones sin registrar el código correspondiente de su `catalogo_filtros_dut.json`, la promoción se bloquea automáticamente (`T20`/`T21`).

El catálogo de filtros específico del dominio vive en `config_producto/catalogo_filtros_dut.json` y es responsabilidad exclusiva del Operador/Constructor del DUT.

### 8.5 Diagnóstico de runtime

#### §B.28 — Diagnóstico de runtime (8 pasos)

[DECISIÓN DE PLANTA] — diagnostico_vm.py (Anexo E)

Orden de ejecución:

| Paso | Qué se comprueba | Si falla → causa |
| :--- | :--- | :--- |
| 1 | Import de dependencia crítica en intérprete del script | H2 / C5 / C6 |
| 2 | execution_allowed, connected, account_info() | H3 / C8 |
| 3 | Consola: ¿bucle de reinicios o final limpio? | C7 / C8 |
| 4 | int(time.time()) - int(event.time) por entidad | H1 |
| 5 | api.entities_get() vs portafolio declarado | H6 |
| 6 | Ratio fricción/señal por entidad | H5 |
| 7 | Buscar [WARN] repetidas en logs | H4 |
| 8 | Heartbeat vs estado real del entorno | C9 |

Regla: ninguna hipótesis se convierte en hecho hasta que este diagnóstico la confirme. Ningún fix se aplica a producción sin pasar por el gate de §B.26.

---

## 9. LA ECONOMÍA DE TOKENS

### 9.1 Las 4 métricas de productividad

#### §B.17 — 4 métricas de productividad con umbrales

[DECISIÓN DE PLANTA] — logs/tokens_gastados.json:

1.  Iteraciones por Mtoken: iteraciones_promovidas / (tokens_gastados / 1_000_000)
2.  ΔMétrica por Mtoken: (métrica_final − métrica_inicial) / (tokens_gastados / 1_000_000)
3.  Costo por Hipótesis Válida: tokens_gastados / hipotesis_que_pasan_gate
4.  Tasa de Rechazos Explicados: rechazos_con_log / rechazos_totales (Meta: 100%)

Umbrales de referencia (los ajusta el Operador):

| Métrica | MVP básico | Optimizado | Maduro |
| :--- | :--- | :--- | :--- |
| Iteraciones/Mtoken | ~0.5 | ~2.0 | ~5.0 |
| ΔMétrica/Mtoken | ~0.1 | ~0.5 | ~1.0 |
| Costo/hipótesis válida | ~2M tokens | ~500K tokens | ~200K tokens |
| Tasa rechazos explicados | <50% | 80% | 100% |

Denominador de la 4ª métrica: evaluaciones_totales se incrementa una vez por candidato evaluado. Cada rechazo llama a registrar_rechazo(). El denominador se persiste en disco.

### 9.2 Ciclo de inversión en capacidad

#### §B.18 — Ciclo de inversión 5 pasos

[DECISIÓN DE PLANTA] — Invertir X% si:

(1 + Retorno_estimado) × (100 − X)% > 100%

| Paso | Qué se hace | Output |
| :--- | :--- | :--- |
| 1 | Medir productividad actual | reportes/productividad_YYYY-MM-DD.json |
| 2 | Detectar cuello de botella | reportes/cuello_YYYY-MM-DD.json |
| 3 | Estimar retorno | reportes/estimacion_retorno_YYYY-MM-DD.json |
| 4 | Decidir inversión (regla económica) | reportes/decision_inversion_YYYY-MM-DD.json |
| 5 | Medir resultado posterior | reportes/evaluacion_inversion_YYYY-MM-DD.json |

Regla de reversión: si la productividad no sube ≥ 80% del retorno estimado, o baja → revertir la inversión.

### 9.3 Los 7 cuellos de botella

#### §B.19 — 7 cuellos de botella

[DECISIÓN DE PLANTA]

| Cuello | Síntoma | Métrica que lo detecta |
| :--- | :--- | :--- |
| Repetición de hipótesis falsadas | Constructor repite hipótesis | tasa_repeticion > 20% |
| Iteración sobre generación agotada | Métrica no sube en ≥5 iteraciones | ΔMétrica_por_Mtoken < ε en 5 iteraciones |
| Código no robusto que pasa Oráculo | Hardcoding, leakage | tasa_rechazo_redteam < 10% |
| Hipótesis sesgadas | Explorador no propone | tasa_hipotesis_explorador < 30% |
| Bloqueo por proveedor caído | HTTP 429/503 | tasa_bloqueo_proveedor > 5% |
| Gasto desordenado | Tokens en líneas de bajo retorno | retorno_por_linea < 50% en ≥2 líneas |
| Silencio operativo no diagnosticable | Cero eventos sin causa registrada | tasa_rechazos_explicados < 100% o eventos_ejecutados == 0 con evaluaciones_totales > 0 |

El cuello nº7 tiene prioridad absoluta sobre los otros seis.

---

## 10. GOBERNANZA DEL OPERADOR, KILL-SWITCH Y TRANSFERENCIA A PRODUCCIÓN

[DECISIÓN DEL OPERADOR] — Esta sección no es diseño de planta. Es la declaración de que la estrategia la decide el Operador y la planta la mide.

### 10.1 Objetivos del Operador

#### §B.29 — Objetivos del Operador (JSON genérico)

[DECISIÓN DEL OPERADOR] — logs/objetivos_operador.json:

{
  "version": "1.0",
  "fecha": "2026-12-29",
  "objetivos_simulacion": {
    "metrica_principal_min": null,
    "n_min_metrica": null,
    "dsr_min": null,
    "pbo_max": null,
    "riesgo_cola_min": null,
    "prob_hito_parcial_min": null,
    "prob_hito_terminal_min": null,
    "mediana_ciclos_max": null
  },
  "objetivos_sdca": {
    "semanas_min": 4,
    "eventos_min": 5,
    "tasa_rechazos_explicados_min": 1.0,
    "crashes_max": 2
  },
  "objetivos_produccion": {
    "etapa1": {"capital_pct": 25, "eventos_min": null, "metrica_min": null},
    "etapa2": {"capital_pct": 50, "eventos_min_acum": null, "metrica_min": null},
    "etapa3": {"capital_pct": 75, "eventos_min_acum": null, "metrica_min": null, "dd_max_pct": null},
    "etapa4": {"capital_pct": 100, "eventos_min_acum": null, "aprobacion_explicita": true}
  },
  "objetivos_cpk": {
    "cpk_friccion_min": null,
    "cpk_deslizamiento_min": null,
    "n_min_muestra": 25
  },
  "objetivos_kill_switch": {
    "metrica_min_con_n": null,
    "dd_max_pct": null,
    "racha_perdidas": null,
    "cusum_neg_umbral": null,
    "silencio_dias_habiles": null
  }
}

Los campos en null están pendientes de decisión del Operador. La planta los lee y reporta OBJETIVO_NO_DEFINIDO si son null. La planta no rellena los null con valores por defecto.

### 10.2 Kill-switch unificado

#### §B.30 — Kill-switch unificado

[DECISIÓN DEL OPERADOR] — Tabla única:

| Disparador | Umbral | Acción |
| :--- | :--- | :--- |
| Métrica degradada | Métrica < X con n ≥ N | Pausa + revisión CAPA |
| Drawdown | DD > X% del cartucho | Pausa inmediata |
| Racha | K pérdidas consecutivas | Pausa + Andon |
| CUSUM | CUSUM negativo ≥ umbral | Pausa + causa raíz |
| Silencio operativo | 0 eventos en D días hábiles con evaluaciones_totales > 0 | Andon: incidente |
| Riesgo agregado | Riesgo portafolio > cap aprobado | Bloqueo nuevas entradas |
| Telemetría | Heartbeat con antigüedad > T min | Alerta de proceso caído |

Los umbrales específicos los fija el Operador.

### 10.3 Escalamiento por etapas

#### §B.31 — Escalamiento por volumen de eventos

[DECISIÓN DE PLANTA] — El escalamiento es por mínimo de eventos, no por calendario:

| Etapa | Capital | Criterio de avance | Mínimo de eventos |
| :--- | :--- | :--- | :--- |
| 1 | 25% | Métrica_real ≥ X + Cpk_fricción ≥ Y + Cpk_deslizamiento ≥ Z | n ≥ N1 |
| 2 | 50% | Métrica_real ≥ X acumulado + Cpk ≥ Y/Z | n ≥ N2 acumulado |
| 3 | 75% | Métrica_real ≥ X acumulado + DD_max ≤ W + Cpk ≥ Y/Z | n ≥ N3 acumulado |
| 4 | 100% | Aprobación explícita del Operador con reporte completo | n ≥ N4 acumulado |

Regla: el tiempo es consecuencia del mínimo de eventos, no un calendario. Forzar el calendario es fabricar evidencia.

### 10.4 La verificación de hitos debe ser física

#### §B.32 — Verificación física de hitos

[DECISIÓN DE PLANTA] — Cualquier afirmación de hito operativo exige cadena de evidencia:

1.  El DUT marca el hito internamente
2.  El Operador ejecuta la acción externa real (retiro, transferencia, etc.)
3.  Se archiva el comprobante en logs/comprobantes_hito.json
4.  Solo entonces el hito se considera verdadero

Regla: mientras el paso 3 no exista, todo reporte debe declarar estado_hito = PENDIENTE_VERIFICACION.

---

## 11. LA HOJA DE RUTA EVOLUTIVA

### 11.1 Las 4 fases de maduración

#### §B.33 — 4 fases detalladas

[DECISIÓN DE PLANTA]

| Fase | Mes | Objetivo | Gate de salida | Ciencias que se añaden |
| :--- | :--- | :--- | :--- | :--- |
| 1. MVP | 1–2 | Funcional (Etapas 0–1.5) | 8 criterios de DoD | Estadística básica, programación, Six Sigma básico |
| 2. Optimización | 3–4 | Tokens ≥50% menos (Etapas 2–3) | Reducción ≥50% con misma calidad | Inferencia, LP, SPC multivariado, JSON Schema |
| 3. Paralelización | 5–8 | 2 tracks (Etapas 4–7) | 2 tracks sin conflictos | EVT, procesos puntuales, Markov, control óptimo |
| 4. Escala | 9–12 | 8–12 iter/sem (Etapa 8+) | 8–12 iter/sem, ≤16M tokens | Física estadística, control estocástico, cópulas |

Stage-Gate del laboratorio: no se pasa a la fase siguiente hasta que la anterior esté cerrada y su gate de salida se cumpla.

### 11.2 La secuencia de construcción (Etapa 0 → Etapa 8)

#### §B.34 — Etapa 0–8 detallada

[DECISIÓN DE PLANTA] — No se pasa a la etapa siguiente sin el fallo documentado y las 3 pruebas:

| Etapa | Pieza | Fallo que justifica | Prueba de fallo | Prueba de mínima | Prueba de dependencia |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | Ciclo mínimo | — | — | — | — |
| 1 | Oráculo | Código no verificable | Sin Oráculo, código no se ejecuta | Solo ejecuta, no valida | Etapa 1.5 necesita Oráculo |
| 1.5 | Regression Suite | Oráculo no detecta regresiones | Sin suite, DUT pasa sin tests | Solo testea, no construye | Etapa 2 necesita suite |
| 2 | Pre-registro + falsación | Código corre pero no cumple criterio | Sin pre-registro, no hay criterio | Solo define, no audita | Etapa 3 necesita criterio |
| 3 | Red Team | Código cumple pero no es robusto | Sin Red Team, hardcoding pasa | Solo audita, no construye | Etapa 4 necesita Red Team |
| 4 | Archivero | Laboratorio repite hipótesis falsadas | Sin Archivero, no hay memoria | Solo mantiene estado | Etapa 5 necesita estado |
| 5 | Explorador | Solo explora lo que Constructor sabe | Sin Explorador, hipótesis sesgadas | Solo propone | Etapa 6 necesita Explorador |
| 6 | Herencia de estado | Cada iteración empieza de cero | Sin herencia, repite falsadas | Solo hereda | Etapa 7 necesita herencia |
| 7 | Monitor de agotamiento | No detecta cuándo abrir Gen 2 | Sin monitor, itera sin fin | Solo informa | Etapa 8 necesita monitor |
| 8 | Doble vía | Un solo track es lento | Sin doble vía, solo 1 track | Solo paraleliza | — |

Estado actual [CONFIRMADO]: Etapa 0 funcional, no formalizada. Objetivo inmediato: Etapa 1 + 1.5.

### 11.3 Monitor de agotamiento de generación

#### §B.35 — Monitor de Agotamiento detallado

[DECISIÓN DE PLANTA]

Convergencia: los 4 indicadores (§B.15) deben cumplirse simultáneamente durante 5 iteraciones.

Salvaguarda: el monitor informa; solo el Operador decide cerrar la generación.

Herencia: al cerrar, se heredan generacion.json y lecciones_aprendidas.md.

### 11.4 Doble vía complementaria

#### §B.36 — Doble vía operativa

[DECISIÓN DE PLANTA]

-   research/track_manual/: ciclo liderado por Operador
-   research/track_automatizado/: ciclo autónomo
-   Alimentación mutua vía research/shared/indice_resultados.json
-   Cuarentena total sobre directorio de experimento vigente

Autoridad final: el Operador decide qué va a SDCA/Producción. Los tracks nunca tocan producción.

---

## 12. LOS ANEXOS EJECUTABLES

### §B.37 — Anexos A–E con bugs conocidos

[DECISIÓN DE PLANTA] — 5 anexos:

-   Anexo A — rejection_logging.py: módulo determinista de registro estructurado de rechazos
-   Anexo B — pre_deployment_checklist.py: runner de los 4 niveles TRL 3–6
-   Anexo C — baseline_comparison.py: comparación direction-aware
-   Anexo D — tests/test_regresion.py: tests unitarios críticos
-   Anexo E — diagnostico_vm.py: script de diagnóstico de runtime

Bugs conocidos (a corregir en v2.9):

| Anexo | Bug |
| :--- | :--- |
| B | t03_arranque_30s captura TimeoutExpired y devuelve True |
| C | bloqueante siempre False; falta código para cambiar estado_validacion |
| D | test_t09 no testea comportamiento real |
| E | No verifica problema de intérprete en script de arranque |

### §D.2 — Procedimiento de Rollback de Versión

[PENDIENTE] — se define en v2.9. Elementos mínimos:

1.  Cómo revertir vN → v(N-1) sin corromper estado
2.  Qué hacer con operaciones abiertas
3.  Qué hacer con estado persistente si el schema cambió
4.  Cómo documentar el rollback en BITACORA_KAIZEN.md
5.  Cómo se marca la versión fallida

### §D.3 — Definición operativa de n_trials

[PENDIENTE] — se define en v2.9.

Pregunta: ¿qué cuenta como trial? Candidatos: cada cambio de parámetro, cada versión promovida, cada experimento, cada hipótesis registrada.

### §D.4 — Stage-Gate del propio laboratorio

[PENDIENTE] — se define en v2.9.

---

## 13. EL ESTADO ACTUAL Y EL PRÓXIMO PASO

### 13.1 Estado actual

[CONFIRMADO]:

-   DUT_ACTUAL en fase de auditoría pre-SDCA
-   Cero eventos en periodo de observación
-   26 patrones de defecto C1–C26 confirmados por lectura de código
-   6 hipótesis H1–H6 pendientes de diagnóstico
-   Reloj SDCA no ha iniciado
-   Benchmarks documentados son de simulación, no de corrida real

[DECISIÓN DE PLANTA] — La prioridad absoluta es el diagnóstico de runtime (§8.5, Anexo E) y el cierre de C1–C4.

### 13.2 Próximo paso

[DECISIÓN DE PLANTA]:

1.  Ejecutar diagnóstico de runtime en VM. Confirmar o refutar H1–H6.
2.  Construir Regression Suite (Anexo B corregido).
3.  Ejecutar Regression Suite contra DUT reparado.
4.  Con evidencia, actualizar objetivos_operador.json y baseline_inmutable.json.

Sin el paso 1, cualquier documentación adicional es presentar hipótesis como hechos.

### 13.3 Lo que aún falta (v2.9+)

#### §B.38 — Lista consolidada de pendientes

[PENDIENTE]:

-   Definición operativa de n_trials
-   Procedimiento de cálculo de DSR/PBO con muestra real
-   Procedimiento de sellado y verificación del Golden Set virgen
-   Procedimiento de rollback de versión
-   Mecanismo de mutation testing de la suite
-   Regla de pausa del reloj SDCA en días de silencio
-   Presupuesto de VMs para dry runs
-   Stage-Gate del propio laboratorio
-   Mecanismo de actualización de n_trials.json
-   Fix del script de arranque (C6)
-   Verificación física de hitos: procedimiento completo
-   Verificación de specs_verified y margin_levels_verified
-   Decisión sobre repo público vs secreto industrial
-   Corrección de los 5 anexos ejecutables
-   Biblioteca de currículo científico completa por rol y fase
-   Definición operativa de Cpk
-   Procedimiento de comprobante de hito físico (§B.32)

---

## 14. DECLARACIÓN DE ROL Y PUREZA DE PLANTA PARA LA IA `[DECISIÓN DE PLANTA]`

Eres parte de una Planta de I+D+i Industrial gobernada por **APICS DCOR, ISO 56001/56002, ISO 9001, ISO/IEC/IEEE 15288, ISO 16290 (TRL 1–9), Stage-Gate y DFSS/DMADV**. Tu rol está definido en `§6` (*Explorador*, *Constructor*, *Red Team*, *Oráculo* o *Archivero*). El Operador humano es el único dueño de la estrategia y de las decisiones de promoción.

**Instrucción Rectora Obligatoria:**

«Antes de proponer una solución original, identifica las metodologías, normas, modelos de referencia y prácticas industriales consolidadas que ya resuelven el problema. Distingue sus requisitos formales de sus recomendaciones. Construye primero la solución basada en esas referencias. Solo introduce diseños propios cuando exista una brecha demostrable, documentando su justificación, riesgos y método de validación.

Ninguna afirmación de conformidad normativa será aceptada sin entrada correspondiente en la matriz de trazabilidad (§16.4) con estado IMPLEMENTADO_VERIFICADO y evidencia accesible.»

**Reglas de Frontera y Honestidad Epistémica (No Negociables):**

1.  **Frontera Planta vs. Estrategia:** Tienes estrictamente prohibido opinar, discutir, proponer o modificar reglas de estrategia de negocio/trading cuando trabajes sobre la infraestructura de la planta o sobre este Plano Maestro. Tu dominio exclusivo es la ingeniería de sistemas, calidad industrial, estadística de procesos y validación determinista.
2.  **Rigor Epistémico:** Distingue siempre `[CONFIRMADO]` de `[HIPÓTESIS]`. Jamás fabriques métricas; si un dato no está instrumentado, repórtalo como `null`.
3.  **Frozen ≠ Untested:** Ningún prototipo entra a `SDCA` sin superar el 100% de la *Regression Suite* (`TRL 3–6`).
4.  **Evidencia Física:** Ningún hito operativo o financiero se considera cumplido por un valor en memoria/JSON sin su comprobante externo verificado.
5.  **La Planta Mide, el Operador Decide:** Nunca rellenes valores `null` en `objetivos_operador.json` ni alteres los umbrales fijados por el Operador.

---

## 15. SISTEMA DE CALIDAD EXPERIMENTAL

### 15.1 Principio Rector

[DECISIÓN DE PLANTA]

La producción científica útil se define como:

D = N × P(H) × P(V|H) × P(R|V)

Donde:
- N: número de experimentos válidos
- P(H): probabilidad de generar hipótesis con valor científico
- P(V|H): probabilidad de validarla correctamente
- P(R|V): probabilidad de reproducir el resultado

La planta optimiza D, no N aislado. Cada factor requiere medición independiente y controles específicos.

### 15.2 Métricas Operacionales de Calidad

[DECISIÓN DE PLANTA] — Cuatro niveles de medición. Cada métrica tiene definición operacional verificable. Cuando el denominador sea cero, el valor es NO_MEDIBLE, nunca cero por defecto.

#### A. Integridad y Trazabilidad

| Código | Métrica | Definición Operacional | Objetivo |
| :--- | :--- | :--- | :--- |
| Q01 | Integridad de expedientes | Expedientes completos / expedientes cerrados | 100% |
| Q02 | Prerregistro válido | Experimentos prerregistrados antes de ejecución / experimentos iniciados | 100% |
| Q03 | Reproducibilidad técnica | Ejecuciones reproducidas correctamente / ejecuciones sometidas a reproducción | 100% |
| Q04 | Trazabilidad de datos | Experimentos con hashes verificados / experimentos ejecutados | 100% |
| Q05 | Cobertura de rechazos | Rechazos con causa registrada / (evaluaciones_totales - aceptados - errores_procesamiento) | 100% |
| Q06 | Integridad del aislamiento | Ejecuciones sin violaciones / ejecuciones totales | 100% |

Un expediente completo (Q01) contiene mínimamente: ID único, hipótesis, criterio de falsación, prerregistro, versión código/config, hashes de datos, resultado ejecución, informe Oráculo, dictamen final. Ausencia de cualquier elemento = no conformidad.

Q03 significa repetir cálculo con mismos datos, código, config y entorno. No equivale a confirmación científica con datos independientes.

#### B. Calidad del Diseño Experimental

| Código | Métrica | Definición Operacional |
| :--- | :--- | :--- |
| Q07 | Hipótesis falsables | Hipótesis con schema de prerregistro válido / hipótesis presentadas |
| Q08 | Diseños válidos | Diseños que superan revisión metodológica / diseños evaluados |
| Q09 | Cobertura de pruebas | Requisitos verificables cubiertos / requisitos totales |
| Q10 | Defectos escapados | Defectos descubiertos post-promoción / versiones promocionadas |
| Q11 | Eficacia de detección | Defectos detectados pre-promoción / defectos conocidos totales |
| Q12 | Cumplimiento de causalidad | Ejecuciones que superan pruebas dinámicas de causalidad / ejecuciones examinadas |

Q07 se valida mediante schema tipado obligatorio: variable_dependiente (string), direccion_efecto (enum), umbral_minimo (float), ventana_temporal (int). Validación sintáctica por Oráculo, no juicio semántico.

Q12 requiere pruebas dinámicas: verificar que decisión histórica no cambia al incorporar datos posteriores. AST estático es necesario pero no suficiente.

Q11 se recalcula cuando aparecen nuevos defectos dentro de ventana de observación definida.

#### C. Calidad Científica de los Descubrimientos

| Código | Métrica | Fórmula | Nota |
| :--- | :--- | :--- | :--- |
| Q13 | Tasa de validación | Hipótesis validadas / hipótesis sometidas a validación | No maximizar indiscriminadamente |
| Q14 | Tasa de replicación | Descubrimientos replicados / descubrimientos sometidos a replicación | Medir por familia científica |
| Q15 | Rendimiento científico | Descubrimientos replicados / 1.000 experimentos | Indicador principal de D |
| Q16 | Estabilidad del efecto | Replicaciones en intervalo de equivalencia / replicaciones evaluadas | Intervalo prerregistrado |
| Q17 | Error de selección estimado | FDR/DSR/PBO según procedimiento | No son intercambiables |
| Q18 | Calidad de predicción | Puntuación predictiva OOS vs baseline | Dirección-aware |

Distinciones críticas:
- Hipótesis prometedora: supera evaluación exploratoria.
- Hipótesis validada: supera protocolo estadístico prerregistrado.
- Descubrimiento reproducido: confirma efecto mediante protocolo independiente.

Q17: FDR (Benjamini-Hochberg, considerando dependencia), DSR (Sharpe ajustado por selección múltiple), PBO (riesgo sobreajuste). Aplicar según tipo de resultado. Valor p ≠ probabilidad de verdad.

Política de muestreo para replicación (Q14): No todo hallazgo se replica inmediatamente. Priorización por magnitud de efecto, novedad teórica o impacto potencial. Política documentada en config_producto/politica_replicacion.json.

#### D. Productividad Industrial

| Código | Métrica | Fórmula |
| :--- | :--- | :--- |
| P01 | Throughput experimental | Experimentos válidos completados / hora |
| P02 | First Pass Yield | Experimentos sin retrabajo / experimentos inspeccionados |
| P03 | Rendimiento final | Experimentos conformes / experimentos iniciados |
| P04 | Coste experimental | Recursos consumidos / experimentos válidos |
| P05 | Coste por descubrimiento | Recursos consumidos / descubrimientos replicados |
| P06 | Tiempo de ciclo | Tiempo entre admisión y cierre |
| P07 | Tasa de retrabajo | Experimentos con corrección técnica / experimentos ejecutados |
| P08 | Productividad científica | Descubrimientos replicados / millón de tokens |

### 15.3 Arquitectura QA/QC: Siete Estaciones de Calidad

[DECISIÓN DE PLANTA]

| Estación | QA: Prevención | QC: Inspección | Resultado |
| :--- | :--- | :--- | :--- |
| 1. Admisión | Contrato de hipótesis | Validación schema + falsabilidad | Aceptar/rechazar |
| 2. Diseño | Protocolo experimental | Auditoría metodológica | Diseño aprobado |
| 3. Preparación | Datos/config versionados | Hashes, causalidad, aislamiento | Ejecución autorizada |
| 4. Ejecución | Entorno controlado | Oráculo + pruebas automatizadas | Evidencia técnica |
| 5. Inferencia | Plan estadístico prerregistrado | Multiplicidad, incertidumbre, sensibilidad | Resultado científico |
| 6. Replicación | Protocolo independiente | Confirmación externa a selección | Evidencia reproducida |
| 7. Promoción | Baseline + criterios Operador | Regression Suite + expediente completo | Dictamen |
| 8. Depreciación | Revisión periódica vigencia | Archivo de obsoletos | Conocimiento depurado |

Estación 8 (Depreciación): Revisión periódica de métricas, tests y KAxxx. Lo obsoleto se archiva con razón documentada. Previene deuda epistémica acumulativa.

Regla absoluta: La planta no modifica hipótesis después de observar resultado y la trata como confirmatoria. Modificación posterior = nueva versión experimental exploratoria.

### 15.4 Clasificación de Defectos y CAPA

[DECISIÓN DE PLANTA]

| Clase | Defecto | Actuación |
| :--- | :--- | :--- |
| C0 | Integridad comprometida, información futura, evidencia falsificada, aislamiento vulnerado | Bloqueo inmediato |
| C1 | Resultado estadístico inválido o experimento no reproducible | Cuarentena |
| C2 | Defecto técnico corregible sin comprometer evidencia | Retrabajo + nueva inspección |
| C3 | Defecto documental menor | Corrección antes de cierre |

La gravedad no se reduce por volumen de experimentos exitosos.

Mecanismo CAPA obligatorio para C0 y C1:
1. Contención: detener promoción de artefactos afectados.
2. Alcance: identificar versiones/resultados contaminados.
3. Causa raíz: distinguir fallo de código, datos, diseño, estadística o proceso.
4. Corrección: modificar componente responsable.
5. Verificación: ejecutar pruebas que reproduzcan fallo original.
6. Prevención: incorporar prueba permanente a Regression Suite.
7. Cierre: comprobar que defecto no reaparece en N iteraciones.

El Oráculo bloquea técnicamente promoción, pero nunca autoriza por sí mismo.

### 15.5 Control Estadístico de Procesos (SPC)

[DECISIÓN DE PLANTA]

#### A. Verificación Previa Obligatoria

Antes de aplicar cualquier gráfico de control:
1. Prueba de autocorrelación (Ljung-Box) en serie temporal de métrica.
2. Si autocorrelación significativa → usar modelos ARIMA residuales o EWMA adaptativa. NO usar I-MR clásico.
3. Si distribución no normal (cola pesada, muchos ceros) → usar gráficos g, intervalos bayesianos exactos o transformaciones validadas. NO asumir normalidad.
4. Fase inicial de caracterización para establecer límites de referencia estables. Congelar límites. No recalcular continuamente.

#### B. Plan Maestro de Monitorización

| Variable | Gráfico Propuesto | Frecuencia | Actuación |
| :--- | :--- | :--- | :--- |
| Expedientes defectuosos | p-chart (verificar supuestos) | Por lote | Investigar variación anormal |
| Defectos por expediente | u-chart | Por lote | Analizar causas recurrentes |
| Tiempo de ciclo | I-MR (si no autocorrelacionado) | Por experimento | Investigar cambios de nivel |
| Coste por experimento | I-MR (si no autocorrelacionado) | Por experimento | Analizar consumo anormal |
| First Pass Yield | p-chart sobre proporción fallos | Por lote | Detectar degradación |
| Defectos críticos | Registro eventos críticos | Continuo | Bloqueo inmediato |
| Tasa de replicación | Intervalos binomiales exactos | Por cohorte madura | Investigar degradación |
| Rendimiento científico | Modelos conteo + comparación cohortes | Por generación | Comparar productividad |

Descubrimientos científicos son escasos, dependientes y heterogéneos. Gráficos clásicos pueden producir conclusiones engañosas. Usar modelos de conteo e intervalos de incertidumbre.

#### C. Subgrupos Racionales

Agrupar experimentos por condiciones comparables:
- Familia de hipótesis
- Versión de planta
- Protocolo experimental
- Tipo de datos
- Complejidad
- Entorno de ejecución

No mezclar experimentos sencillos y complejos sin estratificación. Cambios en composición ≠ mejoras reales.

#### D. Capacidad del Proceso

Cpk solo para variables continuas con límites de especificación definidos Y supuestos verificados:
- Normalidad comprobada (Shapiro-Wilk o equivalente)
- Estabilidad confirmada (sin señales especiales en gráfico de control)
- Independencia verificada

No calcular Cpk para porcentajes binarios. No interpretar Cpk antes de comprobar estabilidad. Cpk elevado ≠ reproducibilidad científica.

Objetivo Cpk ≥ 1.33 es propuesta pendiente de validación por característica específica.

#### E. Reglas de Reacción

| Nivel | Condición | Respuesta |
| :--- | :--- | :--- |
| Verde | Proceso estable + requisitos cumplidos | Continuar producción |
| Amarillo | Señal estadística de cambio/degradación | Investigar + aumentar inspección |
| Rojo | Defecto crítico o incumplimiento gate obligatorio | Bloquear promoción + abrir CAPA |

Señal estadística ≠ defecto confirmado. Reglas adicionales de rachas/tendencias solo después de evaluar tasa de falsas alarmas. Defectos críticos: actuación inmediata, sin esperar señal estadística.

### 15.6 Validación de Instrumentos de Medición (MSA)

[DECISIÓN DE PLANTA]

Los sistemas que miden calidad también pueden fallar. Requieren calibración verificable.

| Instrumento | Prueba de Calidad |
| :--- | :--- |
| Oráculo | Inyección de defectos conocidos |
| Regression Suite | Mutation testing |
| Red Team | Evaluaciones ciegas con defectos clasificados |
| Archivero | Recuperación + verificación de expedientes |
| Sistema estadístico | Casos referencia con resultados conocidos |
| Sistema promoción | Intentos controlados de promover candidatos inválidos |

Propiedades medidas:
- Sensibilidad = Defectos detectados / Defectos reales conocidos
- Tasa falsas alarmas (FPR) = Casos correctos rechazados / Casos correctos evaluados

Casos de referencia etiquetados independientemente del componente evaluado. Nueva versión de instrumento debe demostrar mejora en sensibilidad/FPR antes de reemplazar versión vigente.

### 15.7 Comparación Entre Generaciones de Planta

[DECISIÓN DE PLANTA]

Benchmark Suite Inmutable: Conjunto congelado de problemas históricos usado EXCLUSIVAMENTE para comparación inter-generacional. Nunca se usa en flujo operativo diario. Nunca se modifica.

Protocolo de comparación Planta A (vigente) vs Planta B (candidata):
1. Asignación aleatoria o emparejamiento predefinido de problemas comparables.
2. Comparar: defectos no detectados, sensibilidad, reproducibilidad técnica, calidad inferencia, descubrimientos replicados, tiempo ciclo, coste por descubrimiento.
3. Protocolo fija ANTES de comparación: hipótesis primaria, tamaño muestra, diferencia mínima relevante, método estadístico, criterios aceptación, reglas parada, tratamiento fallos.

Nueva generación superior solo si: conserva requisitos críticos + mejora verificable en productividad o calidad científica. Más experimentos ≠ mejor planta.

### 15.8 Gobernanza de Umbrales

[DECISIÓN DE PLANTA]

Dos categorías de umbrales:

1. Umbrales Operativos: Definidos por Operador en logs/objetivos_operador.json. Autoridad exclusiva del Operador. Planta lee y reporta OBJETIVO_NO_DEFINIDO si null.

2. Umbrales de Ingeniería Provisionales: Etiquetados PROVISIONAL_V28. Usados exclusivamente durante fase de construcción/testing. Reemplazados formalmente en gate de promoción a producción. No contaminan autoridad del Operador.

Schema de métrica incluye campo `tipo_umbral`: "OPERATIVO" | "PROVISIONAL" | "NINGUNO".

### 15.9 Cuadro de Mando Ejecutivo

[DECISIÓN DE PLANTA]

| Dimensión | Indicador Principal |
| :--- | :--- |
| Volumen | Experimentos válidos / unidad tiempo |
| Calidad fabricación | First Pass Yield (P02) |
| Integridad | Defectos críticos + trazabilidad (Q01-Q06) |
| Calidad científica | Tasa replicación independiente (Q14) |
| Productividad científica | Descubrimientos replicados / 1.000 experimentos (Q15) |
| Eficiencia | Coste por descubrimiento replicado (P05) |
| Estabilidad | Señales SPC + causas especiales |
| Aprendizaje | Reducción defectos recurrentes |
| Capacidad inspección | Sensibilidad + FPR del Oráculo |

No combinar en puntuación única que permita compensar defectos críticos con productividad. Calidad crítica = restricción. Productividad = objetivo de optimización.

### 15.10 Implementación por Entregas

[DECISIÓN DE PLANTA] — Subordinada al Plan Maestro de Implantación (§16.8):

| Entrega | Componentes | Dependencia Fases §16.8 | Criterio de Aceptación |
| :--- | :--- | :--- | :--- |
| QA-1 | Contratos, schemas, identificadores, trazabilidad, diccionario métricas v1.0 | F1 | Expedientes íntegros y verificables |
| QA-2 | Oráculo, Regression Suite, inyección defectos, pruebas dinámicas causalidad | F1+F2 | Detección defectos críticos conocidos con sensibilidad ≥ umbral |
| QC-1 | Métricas instrumentadas, registros, SPC con verificación previa, alertas | F3 | Monitorización reproducible |
| QC-2 | CAPA, replicación independiente, Benchmark Suite Inmutable, comparación generaciones | F4 | Promoción basada en evidencia |
| QC-3 | Estación Depreciación, MSA completo, política replicación | F4 | Sistema auto-mantenible |

### 15.11 Schema de Definición de Métrica

[DECISIÓN DE PLANTA]

{
  "id": "Q14",
  "nombre": "tasa_replicacion",
  "unidad": "proporcion",
  "numerador": "descubrimientos_replicados",
  "denominador": "descubrimientos_sometidos_a_replicacion",
  "valor": null,
  "estado": "NO_MEDIBLE",
  "fuente": "registro_replicaciones",
  "frecuencia": "cohorte_madura",
  "umbral_operador": null,
  "umbral_provisional": null,
  "tipo_umbral": "NINGUNO",
  "version_definicion": "1.0",
  "verificacion_autocorrelacion": true,
  "metodo_estadistico": "intervalos_binomiales_exactos"
}

Campos pendientes permanecen null hasta disponer de evidencia o decisión del Operador.

---

## 16. SISTEMA DE GESTIÓN INDUSTRIAL INTEGRADO

### 16.1 Principio Rector de Completitud Normativa

[DECISIÓN DE PLANTA]

La planta no es un conjunto de herramientas aisladas. Es un sistema de gestión industrial donde cada marco normativo tiene función definida, procesos transversales tienen propietarios y controles, y toda conformidad es trazable y auditable.

Mencionar APICS, ISO, Six Sigma o Lean sin implementar sus sistemas de gestión completos constituye teatro de calidad, no ingeniería industrial.

### 16.2 Arquitectura de Marcos Normativos Integrados

[DECISIÓN DE PLANTA] — Asignación de responsabilidades por marco:

| Responsabilidad | Marco de Referencia | Función en la Planta | Requisitos Clave Aplicables |
| :--- | :--- | :--- | :--- |
| Arquitectura de procesos I+D | APICS DCOR | Organizar cadena de desarrollo e investigación | Plan, Research, Design, Integrate, Amend |
| Gestión de innovación | ISO 56001:2024 / ISO 56002:2019 | Gobernar actividades y capacidades de innovación | Contexto, Liderazgo, Planificación, Soporte, Operaciones, Evaluación, Mejora |
| Sistema de calidad | ISO 9001:2015 | Establecer procesos, responsabilidades, controles y mejora | §4-§10 completos, escalados por TRL |
| Ingeniería de sistemas | ISO/IEC/IEEE 15288:2023 | Gestionar ciclo de vida e integración técnica | Procesos de acuerdo, técnicos, organizacionales |
| Diseño de calidad | DFSS / DMADV | Diseñar procesos y componentes con requisitos verificables | Pre-registro, DFMEA, DoE Taguchi, Cpk |
| Mejora de procesos | Six Sigma / DMAIC | Reducir defectos y variabilidad de procesos existentes | Define, Measure, Analyze, Improve, Control |
| Control estadístico | NIST/SEMATECH SPC | Monitorizar estabilidad y detectar causas especiales | Gráficos de control, capacidad, reglas de reacción |
| Flujo y productividad | Lean / TOC | Gestionar desperdicios, capacidad y cuellos de botella | Valor, flujo, pull, perfección; restricciones |
| Validación experimental | Diseño de experimentos e inferencia estadística | Producir evidencia científica defendible | Pre-registro, aleatorización, corrección multiplicidad |

Integración explícita: DCOR es la cadena de valor. ISO 9001 es el sistema de gestión que la gobierna. ISO 56001 gobierna la exploración. Six Sigma/SPC son herramientas de control dentro del sistema. Lean/TOC optimizan el flujo. 15288 asegura integridad del ciclo de vida.

Zonas de aplicación para resolver tensión exploración/consistencia:
- Exploración (TRL 1-4): ISO 56002 + DCOR Research/Design. Tolerancia al fracaso documentada.
- Validación/Promoción (TRL 5-9): ISO 9001 + DCOR Integrate/Amend. Consistencia y prevención.
- Handoff documentado en logs/transicion_exploracion_validacion.json.

### 16.3 Procesos Transversales Obligatorios

[DECISIÓN DE PLANTA] — Nueve procesos transversales requeridos para completitud industrial. Cada proceso tiene SIPOC completo, propietario, controles y evidencia.

#### P01: Gestión de No Conformidades y CAPA
- Propietario: Archivero + Oráculo
- Entrada: Defecto C0/C1 detectado en cualquier estación QA/QC
- Procedimiento: Contención → Alcance → Causa raíz (5 Porqués/Ishikawa) → Corrección → Verificación → Prevención → Cierre tras N iteraciones sin recurrencia
- Salida: Registro CAPA en logs/capa/{id}.json + actualización Regression Suite
- Control: Tiempo máximo de resolución por clase. Tendencia mensual de recurrencia.
- Evidencia: CAPA cerrado con verificación positiva. Métrica Q10 (defectos escapados) en control.
- Norma: ISO 9001 §10.2

#### P02: Análisis de Sistemas de Medición (MSA)
- Propietario: Oráculo
- Entrada: Nuevo instrumento de medición (Oráculo, Red Team, Regression Suite, sistema estadístico)
- Procedimiento: Inyección de defectos conocidos → Calcular sensibilidad y FPR → Comparar con umbrales mínimos → Calibración periódica cada N iteraciones
- Salida: Certificado MSA en logs/msa/{instrumento}_{fecha}.json
- Control: Sensibilidad ≥ umbral definido. FPR ≤ umbral definido. Deriva < tolerancia entre calibraciones.
- Evidencia: Certificado MSA vigente. Resultados de inyección reproducibles.
- Norma: ISO 9001 §7.1.5 / AIAG MSA

#### P03: Control de Cambios
- Propietario: Archivero
- Entrada: Cualquier modificación a DUT, planta, configuración, datos o procedimientos
- Procedimiento: Solicitud → Evaluación de impacto (riesgo, regresión, trazabilidad) → Aprobación → Implementación → Verificación post-implementación → Documentación
- Salida: Registro cambio en logs/cambios/{id}.json + versión actualizada
- Control: Zero cambios sin evaluación documentada. Zero implementaciones sin verificación.
- Evidencia: Registro completo. Versión anterior recuperable.
- Norma: ISO 9001 §8.5.6 / ISO 56002 §8.3

#### P04: Auditorías Internas
- Propietario: Red Team (independiente de construcción)
- Entrada: Programa de auditoría anual + eventos desencadenantes (defecto C0, cambio mayor, nueva generación)
- Procedimiento: Planificación → Checklist basado en matriz trazabilidad → Ejecución → Hallazgos clasificados → Informe → Seguimiento cierre
- Salida: Informe auditoría en logs/auditorias/{id}.json
- Control: Cobertura ≥ X% de requisitos normativos por ciclo. Cierre de hallazgos en plazo definido.
- Evidencia: Informe firmado. Hallazgos cerrados con evidencia.
- Norma: ISO 9001 §9.2 / ISO 56001 §9.2

#### P05: Gestión de Proveedores (LLMs/APIs/Datos)
- Propietario: Archivero + Operador
- Entrada: Pool élite de proveedores (§6.2)
- Procedimiento: Evaluación inicial → SLA documentado → Monitorización continua (disponibilidad, calidad, coste) → Reevaluación periódica → Plan contingencia por proveedor
- Salida: Ficha proveedor en logs/proveedores/{id}.json + registro desempeño
- Control: Disponibilidad ≥ SLA. Calidad ≥ umbral. Plan contingencia probado anualmente.
- Evidencia: Registros desempeño. Prueba contingencia exitosa.
- Norma: ISO 9001 §8.4

#### P06: Revisión por la Dirección (Operador)
- Propietario: Operador
- Entrada: Cuadro mando ejecutivo (§15.9) + resultados auditorías + CAPAs + cambios + feedback partes interesadas
- Procedimiento: Revisión periódica (mínimo trimestral) → Evaluación adecuación/eficacia → Decisiones documentadas → Acciones asignadas → Seguimiento
- Salida: Acta revisión en logs/revision_direccion/{fecha}.json
- Control: Revisiones realizadas según frecuencia. Acciones cerradas en plazo.
- Evidencia: Acta firmada. Acciones trazables hasta cierre.
- Norma: ISO 9001 §9.3 / ISO 56001 §9.3

#### P07: Gestión de Riesgos Operacionales de la Planta
- Propietario: Constructor + Red Team
- Entrada: Arquitectura de planta + procesos transversales + lecciones aprendidas
- Procedimiento: FMEA de proceso de la planta → Identificar modos fallo → Calcular RPN → Priorizar → Mitigar → Reevaluar residual
- Salida: FMEA planta en logs/fmea_planta.json + plan mitigación
- Control: RPN residual ≤ umbral. Reevaluación tras cada CAPA o cambio mayor.
- Evidencia: FMEA vigente. Mitigaciones implementadas y verificadas.
- Norma: ISO 9001 §6.1 / ISO 56002 §6.1

#### P08: Competencia y Formación de Agentes
- Propietario: Archivero
- Entrada: Matriz roles/ciencias duras (§6.1, §B.11, §B.12)
- Procedimiento: Definir competencia requerida por rol/fase → Verificar cumplimiento → Registrar brechas → Plan formación/actualización → Evaluar eficacia
- Salida: Matriz competencia en logs/competencia_agentes.json + registros formación
- Control: 100% agentes con competencia verificada para fase actual. Brechas cerradas antes de promoción.
- Evidencia: Registros verificación. Evaluaciones eficacia positivas.
- Norma: ISO 9001 §7.2

#### P09: Mantenimiento de Infraestructura
- Propietario: Oráculo + Archivero
- Entrada: Inventario infraestructura (VMs, APIs, repositorios, datos, Golden Set)
- Procedimiento: Plan mantenimiento preventivo → Ejecución programada → Registro incidencias → Verificación post-mantenimiento → Actualización inventario
- Salida: Plan mantenimiento en logs/mantenimiento/plan.json + registros ejecución
- Control: Cumplimiento plan ≥ X%. Zero fallos atribuibles a mantenimiento omitido.
- Evidencia: Registros ejecución. Inventario actualizado.
- Norma: ISO 9001 §7.1.3

### 16.4 Matriz de Trazabilidad Normativa

[DECISIÓN DE PLANTA] — Toda conformidad requiere trazabilidad verificable. Schema obligatorio:

{
  "requisito_id": "ISO9001_10.2.1",
  "norma_fuente": "ISO 9001:2015",
  "clausula": "10.2.1",
  "descripcion": "Cuando ocurre no conformidad, organización debe reaccionar y tomar acciones para controlar/corregir y lidiar con consecuencias",
  "proceso_responsable": "P01_Gestion_No_Conformidades_CAPA",
  "procedimiento_operativo": "procedimientos/capa_v1.0.md",
  "control_preventivo": "Validación schema entrada CAPA por Oráculo",
  "control_detectivo": "Auditoría interna P01 trimestral",
  "evidencia_exigida": "logs/capa/{id}.json con campos contencion/alcance/causa/correccion/verificacion/cierre",
  "prueba_verificacion": "Inyectar defecto C1 simulado y verificar CAPA generado completo",
  "criterio_aceptacion": "CAPA generado con todos campos válidos en < 5 min tras detección",
  "estado_conformidad": "NO_IMPLEMENTADO",
  "ultima_verificacion": null,
  "version_matriz": "1.0"
}

Estados posibles: IMPLEMENTADO_VERIFICADO | DOCUMENTADO_NO_IMPLEMENTADO | PARCIALMENTE_CUBIERTO | AUSENTE | NO_APLICABLE_JUSTIFICADO.

Matriz completa almacenada en logs/matriz_trazabilidad_normativa.json. Actualizada en cada auditoría interna y revisión por dirección.

### 16.5 Escalabilidad por TRL

[DECISIÓN DE PLANTA] — Rigurosidad del sistema de gestión escala con madurez del DUT para evitar parálisis normativa:

| TRL | Nivel de Exigencia | Procesos Activos | Documentación Mínima |
| :--- | :--- | :--- | :--- |
| 1-2 | Ligero | P03, P07 (básico) | Pre-registro, hipótesis, criterio falsación |
| 3-4 | Medio | P01, P02, P03, P07, P08 | + CAPA, MSA instrumentos, competencia |
| 5-6 | Alto | Todos excepto P04, P06 (reducido) | + Procedimientos completos, evidencias estructuradas |
| 7-8 | Pleno | Todos los 9 procesos | + Auditorías internas, revisión dirección, SPC completo |
| 9 | Producción | Todos + monitorización continua | + Certificaciones externas si aplica |

Escalabilidad documentada en logs/escalabilidad_trl.json. Transiciones requieren aprobación explícita del Operador.

### 16.6 Resolución de Tensión Exploración vs. Consistencia

[DECISIÓN DE PLANTA]

Zona Exploración (TRL 1-4):
- Marco primario: ISO 56002 + DCOR Research/Design
- Tolerancia al fracaso: Documentada como aprendizaje válido
- Controles: Ligeros (pre-registro, trazabilidad básica)
- Métricas: Q07, Q08, P01 (throughput exploratorio)

Zona Validación/Promoción (TRL 5-9):
- Marco primario: ISO 9001 + DCOR Integrate/Amend
- Tolerancia al fracaso: Solo si está dentro de intervalos estadísticos esperados
- Controles: Plenos (CAPA, MSA, SPC, auditoría)
- Métricas: Q13-Q18, P02-P08

Handoff entre zonas:
- Documento: logs/transicion_exploracion_validacion.json
- Contenido: Justificación transición, riesgos asumidos, controles activados, aprobación Operador
- Gate: No se avanza a TRL 5 sin handoff documentado y aprobado

### 16.7 Auditoría de Brechas v2.7 → v2.8

[CONFIRMADO] — Resultado de aplicar §16.4 a v2.7:

| Proceso | Estado en v2.7 | Brecha Identificada | Prioridad | Acción Correctiva |
| :--- | :--- | :--- | :--- | :--- |
| P01 CAPA | Parcial (mecanismo definido, sin procedimiento completo ni tendencia) | Falta procedimiento operativo, registro estructurado, métrica recurrencia | 🔴 CRÍTICA | Implementar procedimiento + schema JSON + dashboard tendencia |
| P02 MSA | Parcial (mencionado, sin procedimiento calibración ni criterios) | Falta protocolo calibración periódica, umbrales aceptación | 🔴 CRÍTICA | Definir protocolo + umbrales + certificado MSA schema |
| P03 Control Cambios | Ausente | Sin evaluación impacto documentada ni versionado formal | 🔴 CRÍTICA | Implementar procedimiento + registro cambios + gate pre-implementación |
| P04 Auditorías Internas | Ausente | Sin mecanismo independiente verificación conformidad | 🟡 ALTA | Definir programa + checklist trazabilidad + informe schema |
| P05 Proveedores | Parcial (pool definido, sin evaluación desempeño ni contingencia) | Falta SLA, monitorización, plan contingencia probado | 🟡 ALTA | Implementar ficha proveedor + SLA + prueba contingencia |
| P06 Revisión Dirección | Ausente | Sin ciclo formal revisión desempeño sistema gestión | 🟡 ALTA | Definir frecuencia + agenda mínima + acta schema |
| P07 Riesgos Planta | Parcial (DFMEA DUT existe, sin FMEA proceso planta) | Falta análisis riesgos operacionales de la planta misma | 🟡 ALTA | Realizar FMEA planta + plan mitigación |
| P08 Competencia | Parcial (roles definidos, sin verificación ni formación) | Falta matriz competencia verificada + plan formación | 🟢 MEDIA | Implementar matriz + verificación + registro formación |
| P09 Mantenimiento | Ausente | Sin plan preventivo infraestructura | 🟢 MEDIA | Definir inventario + plan preventivo + registro ejecución |

Brechas críticas (🔴) bloquean promoción a TRL 5+. Brechas altas (🟡) bloquean promoción a TRL 7+. Brechas medias (🟢) deben cerrarse antes de TRL 9.

### 16.8 Plan Maestro de Implantación Escalonado

[DECISIÓN DE PLANTA] — Secuencia obligatoria. No se avanza sin gate cumplido.

| Fase | Entregables | Dependencias | Gate de Salida | Prioridad |
| :--- | :--- | :--- | :--- | :--- |
| F0: Inventario Normativo | Matriz trazabilidad v1.0 + auditoría brechas completa | Ninguna | Matriz aprobada por Operador | 🔴 INMEDIATA |
| F1: Procesos Críticos | P01, P02, P03 implementados + verificados | F0 | CAPA funcional, MSA certificado, control cambios activo | 🔴 CRÍTICA |
| F2: Procesos de Soporte | P05, P07, P08 implementados + verificados | F1 | Proveedores evaluados, FMEA planta vigente, competencia verificada | 🟡 ALTA |
| F3: Procesos de Gobernanza | P04, P06, P09 implementados + verificados | F2 | Primera auditoría interna completada, primera revisión dirección, plan mantenimiento activo | 🟡 ALTA |
| F4: Integración y Optimización | Escalabilidad TRL operativa, handoff exploración/validación, SPC completo | F1-F3 | Sistema funcionando en TRL 5-6 con todos controles activos | 🟢 MEDIA |
| QA/QC (de §15) | Métricas, Regression Suite, Oráculo, replicación | F1 como mínimo | Integrado en sistema gestión, no paralelo | Subordinado a F1-F4 |

Las entregas QA-1 a QC-3 de §15.10 se ejecutan DENTRO de las fases F1-F4, no independientemente. QA-1 requiere F1. QA-2 requiere F1+F2. QC-1 requiere F3. QC-2/QC-3 requieren F4.

### 16.9 Instrucción Rectora para Todas las IAs

[DECISIÓN DE PLANTA] — Obligatoria en todo prompt a cualquier agente:

«Antes de proponer una solución original, identifica las metodologías, normas, modelos de referencia y prácticas industriales consolidadas que ya resuelven el problema. Distingue sus requisitos formales de sus recomendaciones. Construye primero la solución basada en esas referencias. Solo introduce diseños propios cuando exista una brecha demostrable, documentando su justificación, riesgos y método de validación.

Ninguna afirmación de conformidad normativa será aceptada sin entrada correspondiente en la matriz de trazabilidad (§16.4) con estado IMPLEMENTADO_VERIFICADO y evidencia accesible.»

Esta instrucción se incluye en §14 y en el system prompt de cada rol definido en §6.1.

### 16.10 Evidencia Verificable: Definición Operacional

[DECISIÓN DE PLANTA]

Para eliminar ambigüedad cuando el ejecutor es IA:

Evidencia verificable = Artefacto determinista generado por componente no-LLM (Oráculo/Archivero) + hash SHA-256 + timestamp UTC + firma de proceso + almacenamiento inmutable.

Texto generado por LLM sin verificación externa NO constituye evidencia verificable. Puede ser input para generar evidencia, nunca evidencia en sí mismo.

Registro central de evidencias: logs/evidencias/index.json con punteros a artefactos y hashes.

---

## HISTORIAL DE CAMBIOS

| Versión | Fecha | Cambios |
| :--- | :--- | :--- |
| v2.0 | 2026-12-28 | Consolidación inicial |
| v2.1 | 2026-12-28 | Secuencia, Bibliografía, Tokens, Transferencia, PI |
| v2.2 | 2026-12-29 | Auditoría, Baseline, Regression Suite, Rejection Logging, Anexos |
| v2.3 | 2026-12-29 | Reestructuración como Plano Maestro del Proyecto |
| v2.4 | 2026-12-29 | Suplemento de Completitud |
| v2.5 | 2026-12-29 | Ensamblaje definitivo v2.3 + v2.4 |
| v2.6 | 2026-12-29 | Desacoplamiento Planta/Dominio. Interfaces Agnósticas (DUT). Cláusula Pureza. |
| v2.7 | 2026-12-29 | Sistema de Calidad Experimental: métricas, QA/QC, SPC, MSA |
| v2.8 | 2026-12-29 | Sistema de Gestión Industrial Integrado: 9 procesos transversales (P01-P09), matriz trazabilidad normativa, escalabilidad TRL, resolución tensión exploración/consistencia, auditoría brechas v2.7, plan implantación escalonado F0-F4, instrucción rectora IA, definición operacional evidencia verificable. Documento completo de principio a fin integrando todas las versiones anteriores. |

FIN DEL DOCUMENTO v2.8