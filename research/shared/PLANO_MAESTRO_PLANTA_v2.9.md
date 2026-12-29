# v2.9 — Plano Maestro de la Planta de I+D+i Industrial (Sistema de Gestión Integrado + Competencias + Contratos Físicos)

Naturaleza: este documento especifica la Planta de I+D+i como un sistema de gestión industrial integrado, conforme a normas internacionales verificables, con arquitectura de competencias progresiva, contratos físicos de ejecución y taxonomía de estados de medición. La planta es agnóstica al dominio; el DUT se inyecta como artefacto externo.

Regla de autoría: cada afirmación se etiqueta como [CONFIRMADO], [HIPÓTESIS], [DECISIÓN DE PLANTA], [DECISIÓN DEL OPERADOR] o [PENDIENTE]. Ninguna afirmación de conformidad normativa será aceptada sin matriz de trazabilidad y evidencia verificable.

Versión: 2.9
Fecha: 2026-12-29
Estado: Arquitectura de gestión + competencias + contratos físicos definida. Integración de hallazgos del Estudio v3 (8 rondas, 3 tracks). Implantación física pendiente de Fase F0.

## ÍNDICE

1.  Naturaleza Dual del Sistema
2.  El Entorno de Ejecución y las Restricciones del Operador
3.  El Sistema de Estudio y el Artefacto Bajo Prueba (DUT)
4.  La Planta (el aparato)
5.  El Marco Normativo Integrado (ÚNICA FUENTE)
6.  Los Roles, las Ciencias Duras y el Pool de Proveedores
7.  La Máquina de Estados y los Gates
8.  La Evidencia y la Auditoría
9.  La Economía de Tokens
10. Gobernanza del Operador, Kill-Switch y Transferencia a Producción
11. La Hoja de Ruta Evolutiva
12. Los Anexos Ejecutables
13. El Estado Actual y el Próximo Paso (DOS TRACKS PARALELOS)
14. Declaración de Rol y Pureza de Planta para la IA
15. Sistema de Calidad Experimental
16. Sistema de Gestión Industrial Integrado
17. Taxonomía de Estados de Medición (NUEVO v2.9)
18. Contrato Sidecar de Ejecución (NUEVO v2.9)
19. Tabla Maestra Unificada de Implantación (NUEVO v2.9)
20. Registro de Decisiones Cerradas (NUEVO v2.9)
21. Arquitectura de Competencias y Currículo Progresivo (NUEVO v2.9)
22. Hallazgos de Auditoría del Estudio v3 (NUEVO v2.9)
23. Sistema de Códigos con Prefijos Distintivos (NUEVO v2.9)
24. Escalabilidad por TRL con Triggers TOC Medibles (NUEVO v2.9)
25. Consolidación Final y Pendientes v3.0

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

### 1.5 Hallazgos de auditoría en DUT_ACTUAL (ENSAMBLADO v2.9)

#### §B.1 — Defectos DUT-C01–DUT-C26 COMPLETOS (Patrones Genéricos de Fallo)

[CONFIRMADO] — Prefijo DUT- adoptado en §23 para evitar colisión con SEV-0..SEV-3 (§15.4).

Los 26 patrones de defecto verificados por lectura de código del DUT:

| # | Patrón de Defecto | Clase de Impacto |
| :--- | :--- | :--- |
| DUT-C01 | Desalineación de ID de instancia entre ejecutor y auditor | Auditor nunca ve al DUT. Reporta "0 eventos" por construcción. |
| DUT-C02 | Ruta de estado desalineada entre ejecutor y auditor | Auditor no conoce contadores ni hitos operativos. |
| DUT-C03 | Ausencia total de Rejection Logging | Cero eventos indiagnosticable. |
| DUT-C04 | Script de cierre periódico no existe | Protocolo de auditoría semanal no ejecutable. |
| DUT-C05 | Archivo de dependencias incompleto (88 bytes) | Redeploy limpio no reproduce entorno. |
| DUT-C06 | Script de arranque usa intérprete global, no entorno virtual | Intérprete distinto al que tiene dependencias instaladas. |
| DUT-C07 | Watchdog reinicia infinitamente sin límite | Bucle de reinicios que simula actividad falsa. |
| DUT-C08 | Salida código 0 ante condición transitoria de error | Proceso muere silenciosamente sin alerta. |
| DUT-C09 | Heartbeat escrito antes de verificar conexión activa | Heartbeat "ALIVE" aunque entorno caído. |
| DUT-C10 | Contadores contaminados tras reinicio por índice fijo | Acumulación espuria de métricas históricas. Reset de hitos. |
| DUT-C11 | Normalización de magnitud redondea al alza hasta mínimo | Escalado desproporcionado en instancias pequeñas. |
| DUT-C12 | Código de retorno no verificado en operaciones externas | Sistema cree que operación se completó cuando fue rechazada. |
| DUT-C13 | Identificador de orden usado como identificador de posición | En entornos hedging, modificación falla sin aviso. |
| DUT-C14 | Clave anti-duplicado permite múltiples instancias sobre misma entidad | Exposición duplicada no contemplada por límites. |
| DUT-C15 | Instancias en estado neutro no cuentan como activas | Se permite nueva entrada encima de instancia existente. |
| DUT-C16 | Riesgo agregado de escalonamiento excede límite aprobado | Peor caso neto supera tolerancia de portafolio. |
| DUT-C17 | Hito contable, no físico | Sistema no tiene API de verificación externa. Re-inyección devuelve fondos sin comprobante. |
| DUT-C18 | Nomenclatura exagera complejidad matemática | Módulos existen pero no se usan. Métricas mal nombradas. |
| DUT-C19 | Métricas falsas en auditor: disponibilidad constante, calidad con objetivo inconsistente | Tablero industrial no mide lo que declara. |
| DUT-C20 | Módulo crítico nunca se importa → NameError silenciado | Código muerto que finge funcionar. |
| DUT-C21 | Operaciones corren antes de inicializar base de datos | Primer arranque falla silenciosamente. |
| DUT-C22 | Bug de merge de perfiles: configuración raíz sobrescribe mercado | Entidad específica nunca se procesa. Config muerta. |
| DUT-C23 | Lógica ignora config: parámetros hardcodeados difieren de declaración | Parámetros "congelados" no son los que ejecuta el código. |
| DUT-C24 | Drift de versiones: README, main, config, dashboard con IDs distintos | No hay única fuente de verdad. |
| DUT-C25 | Cero tests del componente de producción. Cache commiteado | Componente que interactúa con entorno real sin pruebas. |
| DUT-C26 | Sin evidencia commiteada: logs excluidos, reportes ausentes, estado con cero eventos desde fecha X | Benchmarks documentados son de simulación, no de corrida real. |

#### §B.2 — H1–H6 COMPLETAS (Hipótesis de Integración)

[HIPÓTESIS] — Requieren diagnóstico de §B.28.

| # | Hipótesis | Plausibilidad | Cómo se confirma |
| :--- | :--- | :--- | :--- |
| H1 | Desfase horario en validación de frescura: reloj servidor vs UTC → diferencia > umbral → devuelve None siempre | Código mezcla zonas horarias | int(time.time()) - int(event.time) por entidad |
| H2 | ModuleNotFoundError: dependencia crítica en intérprete del script de arranque | DUT-C05+DUT-C06 | python -c "import dependencia_critica" |
| H3 | Permiso de ejecución = False al arrancar → salida limpia → script en pause | DUT-C08 | api.info().execution_allowed |
| H4 | Consulta histórica con datetimes tz-aware lanza excepción cada ciclo | API trabaja en hora servidor | Buscar [WARN] repetidas en logs |
| H5 | Umbral de admisión más estricto que distribución física del entorno | Calibrado para entorno A vs B | Medir ratio señal/ruido real |
| H6 | Nombres de entidad inexistentes en catálogo | Fallback insuficiente | api.entities_get() |

#### §B.3 — Tabla de tests que DUT_ACTUAL habría fallado

| Test | Estado | Nota |
| :--- | :--- | :--- |
| Integration: auditor ve al DUT (mismo ID) | ❌ FALLA — CONFIRMADO (DUT-C01) | ID_A vs ID_B |
| Integration: auditor lee state correcto | ❌ FALLA — CONFIRMADO (DUT-C02) | ruta_A vs ruta_B |
| Scenario: existe rejection log | ❌ FALLA — CONFIRMADO (DUT-C03) | Cero logging |
| Integration: existe script de cierre | ❌ FALLA — CONFIRMADO (DUT-C04) | 404 |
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

Componente 4 — Protección de Know-How: decisión sobre propiedad intelectual. Pendiente de v3.0.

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

[CONFIRMADO v2.9] El Contrato 4 es requisito bloqueante para TRL 3+. Los DUTs legacy que no lo cumplan nativamente quedan clasificados como Baseline TRL 2 con KPI-Q05 = `NO_APLICABLE_JUSTIFICADO` (§17). Solo los Challengers Nuevos que nazcan cumpliendo el Contrato 4 son promovibles a SDCA.

### 3.3 La estrategia (decisión del Operador, no de la planta)

[DECISIÓN DEL OPERADOR] — Los valores concretos de la estrategia (qué métrica mínima, qué Cpk mínimo, qué n mínimo, qué filtros, qué parámetros) los decide el Operador. La planta los mide y reporta. La planta no diseña la estrategia.

### 3.4 El objetivo de la estrategia

[DECISIÓN DEL OPERADOR] — Definido en `logs/objetivos_operador.json`. La planta valida cumplimiento contra baseline; no define metas.

#### §D.1 — Matriz de Trazabilidad: Defecto → Test → Corrección

[DECISIÓN DE PLANTA] — Puente directo entre el DUT y la planta:

| Defecto | Test que lo cubre | Corrección propuesta | Etapa |
| :--- | :--- | :--- | :--- |
| DUT-C01 | T15 | Alinear ID de instancia entre ejecutor y auditor | Etapa 1.5 |
| DUT-C02 | T16 | Alinear ruta de estado entre ejecutor y auditor | Etapa 1.5 |
| DUT-C03 | T19/T20/T21 | Implementar rejection_logging.py (§B.27) | Etapa 1.5 |
| DUT-C04 | T17 | Crear script de cierre o borrar referencia | Etapa 1.5 |
| DUT-C05 | T02 | Añadir dependencia crítica a requirements.txt | Etapa 1 |
| DUT-C06 | T01 | Cambiar script a entorno virtual | Etapa 1 |
| DUT-C07 | T03/T04 | Añadir límite de reintentos y alerta al watchdog | Etapa 1.5 |
| DUT-C08 | T03/T04 | Watchdog distingue "final limpio" de "transitorio" | Etapa 1.5 |
| DUT-C09 | T22 | Mover heartbeat después de verificar conexión | Etapa 1.5 |
| DUT-C10 | T08 | Persistir contadores con timestamp; no reprocesar histórico | Etapa 1.5 |
| DUT-C11 | T06/T07 | Normalización floor estricto; no elevar a mínimo | Etapa 1.5 |
| DUT-C12 | T10 | Verificar código de retorno en toda operación externa | Etapa 1.5 |
| DUT-C13 | T11 | Usar API de posiciones para identificador correcto | Etapa 1.5 |
| DUT-C14 | T12 | Clave anti-duplicado por entidad, no entidad_canal | Etapa 1.5 |
| DUT-C15 | T13 | Instancia en estado neutro cuenta para cupo de exposición | Etapa 1.5 |
| DUT-C16 | T14 | Cap de riesgo agregado ≤ límite aprobado | Etapa 1.5 |
| DUT-C17 | T09 | Hito físico: verificación externa comprobada (§B.32) | Etapa 2 |
| DUT-C18 | — | Renombrar métricas engañosas a nombres reales | Etapa 2 |
| DUT-C19 | — | Corregir métricas de auditor: disponibilidad real, calidad consistente | Etapa 2 |
| DUT-C20 | — | Importar módulo crítico o eliminar bloque muerto | Etapa 2 |
| DUT-C21 | — | Inicializar DB antes de operaciones | Etapa 2 |
| DUT-C22 | T18 | Corregir merge de perfiles; eliminar config muerta | Etapa 2 |
| DUT-C23 | T18 | Lógica lee parámetros del config | Etapa 2 |
| DUT-C24 | — | Fuente única de versión (version.json) | Etapa 2 |
| DUT-C25 | — | Tests para normalización, contadores, escalonamiento | Etapa 1.5 |
| DUT-C26 | — | Commitear bitácora, reportes, evidencia de ejecución | Etapa 2 |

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

## 5. EL MARCO NORMATIVO INTEGRADO (ÚNICA FUENTE)

[CORRECCIÓN v2.9] Esta sección es la ÚNICA fuente de la tabla de marcos normativos. §16.2 referencia aquí, no duplica.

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

## 6. LOS ROLES, LAS CIENCIAS DURAS Y EL POOL DE PROVEEDORES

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

[CONFIRMADO v2.9] Las competencias verificables por rol y fase se desarrollan en §21 (Arquitectura de Competencias).

### 6.2 El pool élite de proveedores

[CONFIRMADO v2.9] — Arquitectura de 4 perfiles de proveedor. Los nombres reales, cuotas y configuraciones viven en `config_planta/pool_proveedores.json`:

| Prioridad | Perfil | Proveedor Real | Modelo Subyacente | Cuota | Rol en la Planta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Renovable continua | CrowLLM | deepseek-v4-flash-0731:free | 5 RPM, $0 | Constructor Principal / Explorador |
| 2 | Renovable diaria | xKiro (Max) | qwen3.8-max:free | ~1M/día + 30M reserva | Constructor Alterno |
| 3 | Renovable diaria | xKiro (Coder) | qwen3-coder-plus:free | ~1M/día + 30M reserva | Red Team / Explorador |
| 4 | Bolsa única no renovable | 100milionseek | deepseek-v4.1-flash-free (198K ctx) | 95.1M total, 5 RPM | Constructor de emergencia |
| 5 | Bolsa única no renovable | Dahl | DeepSeek-V4-Flash-0731 (400K ctx) | 100.0M total, 5 RPM, keepalive <7 días | Red Team de emergencia |

[DECISIÓN DE PLANTA] — Regla de protección de bolsas fijas: tope duro de 10M tokens acumulados entre 100milionseek y dahl_ds por ejecución. Prioridad económica: exprimir renovables primero. Las bolsas fijas solo entran como fallback cuando el primario está en cooldown.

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
-   Decisiones cerradas (§20)
-   Memoria acumulativa de cada track (§18)

Lo que se AÍSLA (proceso interno del ciclo):

-   Razonamiento interno del Explorador y Constructor
-   Identidad del modelo autor frente al Red Team
-   Juicio del Red Team antes de S5: AMEND
-   Output del Red Team antes de que el Constructor termine

### 6.4 Bibliografía por rol y fase

#### §B.12 — Bibliografía completa por rol y fase (RESTAURADA v2.9 con títulos y capítulos exactos)

[DECISIÓN DE PLANTA]

**Explorador:**

| Fase | Bibliografía obligatoria (autor, título, capítulos) |
| :--- | :--- |
| 1 (MVP) | Montgomery, D.C. *Design and Analysis of Experiments*, 9ª ed., caps. 1-4 (introducción, comparación de medias, ANOVA, regresión lineal). Box, G.E.P., Hunter, W.G. & Hunter, J.S. *Statistics for Experimenters*, 2ª ed., caps. 1-3 (diseño experimental, comparación de dos muestras, análisis de varianza). |
| 2 | Hamilton, J.D. *Time Series Analysis*, caps. 1-7, 13-14, 21 (ARIMA, GARCH,空间 de estados). Tsay, R.S. *Analysis of Financial Time Series*, 3ª ed., caps. 2-4, 7 (volatilidad, modelos GARCH, series no lineales). |
| 3 | Daley, D.J. & Vere-Jones, D. *An Introduction to the Theory of Point Processes*, Vol. I y II (procesos de Hawkes, Cox). Embrechts, P., Klüppelberg, C. & Mikosch, T. *Modelling Extremal Events for Insurance and Finance*, caps. 3-7 (EVT, GPD, POT). |
| 4 | Bacry, E., Mastromatteo, I. & Muzy, J.-F. "Hawkes processes in finance", *Market Microstructure and Liquidity*, 2015. Papers recientes de microestructura (2020-2026). |

**Constructor:**

| Fase | Bibliografía obligatoria |
| :--- | :--- |
| 1 (MVP) | Lutz, M. *Learning Python*, 5ª ed., caps. 1-15, 21-23, 31-33. Van Rossum & Warsaw, *PEP 8 Style Guide*. Python Packaging Authority, *Packaging Projects*. |
| 2 | Boyd, S. & Vandenberghe, L. *Convex Optimization*, caps. 1-5, 9-11. Numerical Recipes in Python (scipy, numpy docs oficiales). |
| 3 | Bertsekas, D.P. *Dynamic Programming and Optimal Control*, Vol. I, caps. 1-4. Øksendal, B. *Stochastic Differential Equations*, 6ª ed., caps. 1-5. |
| 4 | Rockafellar, R.T. & Wets, R.J.B. *Variational Analysis*. Papers de control óptimo estocástico aplicado a portafolios. |

**Red Team:**

| Fase | Bibliografía obligatoria |
| :--- | :--- |
| 1 (MVP) | Montgomery, D.C. *Statistical Quality Control*, 7ª ed., caps. 1-8 (SPC básico, gráficos de control, capacidad). Pyzdek, T. & Paul, P.A. *The Six Sigma Handbook*, 4ª ed., caps. 1-5, 10-12. |
| 2 | Wu, C.F. & Hamada, M.S. *Experiments: Planning, Analysis, and Optimization*, 2ª ed., caps. 1-6, 10-12 (DoE, Taguchi, superficies de respuesta). NIST/SEMATECH *e-Handbook of Statistical Methods*, secciones 4-6 (SPC, capacidad, muestreo). |
| 3 | Bailey, D.H. & López de Prado, M. "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting, and Non-Normality", *Journal of Portfolio Management*, 2014. Bailey, Borwein, López de Prado & Zhu, "The Probability of Backtest Overfitting", *Journal of Computational Finance*, 2017. López de Prado, M. *Advances in Financial Machine Learning*, caps. 7 (purged K-fold), 11-12 (backtesting, trials counting). |
| 4 | Harvey, C.R., Liu, Y. & Zhu, H. "...and the Cross-Section of Expected Returns", *Review of Financial Studies*, 2016. Papers de detección de cambios abruptos (CUSUM, Shiryaev-Roberts, Page-Hinkley). |

**Validación estadística obligatoria para el Red Team (Fase 1, no diferible):**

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

#### §B.21 — Regla "Frozen ≠ Untested" (ÚNICA FUENTE, referenciada desde §1.2 y §13)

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
| 1. Smoke | 3 | Dependencias, imports, arranque 30s | 5 min | DUT-C05/C06/C07/C08, H2 |
| 2. Unit | 4 | Funciones críticas | 1–2 h | H1, DUT-C10–C16 |
| 3. Integration | 5 | Coherencia DUT↔Entorno↔Auditor↔logs | medio día | DUT-C01, C02, C04, C22, C23 |
| 4. Scenario & Dry Run | 6 | Force Buy/Sell/No-Signal + 24h | 1 día | DUT-C03, C09, H5 |

Inventario mínimo: 22 tests (T01–T22)

| ID | Nivel | Test | Defecto que cubre |
| :--- | :--- | :--- | :--- |
| T01 | Smoke | Import de dependencia crítica en intérprete del script | DUT-C05, C06, H2 |
| T02 | Smoke | Dependencias en requirements.txt | DUT-C05 |
| T03 | Smoke | Arranque 30s sin crash | DUT-C07, C08 |
| T04 | Smoke | Watchdog distingue final limpio de condición transitoria | DUT-C08 |
| T05 | Unit | Validación de frescura con offset servidor | H1 |
| T06 | Unit | Normalización nunca redondea al alza | DUT-C11 |
| T07 | Unit | Escalonamiento no se abre si magnitud < mínimo real | DUT-C11 |
| T08 | Unit | Persistencia sin contaminar contadores con histórico | DUT-C10 |
| T09 | Unit | Hito persiste reinicio; si se pierde, DUT se detiene | DUT-C10, C17 |
| T10 | Unit | Toda operación externa verifica código de retorno | DUT-C12 |
| T11 | Unit | Identificador usado es de posición, no de orden | DUT-C13 |
| T12 | Unit | Anti-duplicado por entidad, no por entidad_canal | DUT-C14 |
| T13 | Unit | Instancia en estado neutro cuenta para cupo de exposición | DUT-C15 |
| T14 | Unit | Riesgo agregado (base + escalonado) ≤ límite aprobado | DUT-C16 |
| T15 | Integration | ID DUT == ID auditor | DUT-C01 |
| T16 | Integration | Ruta estado DUT == ruta que lee auditor | DUT-C02 |
| T17 | Integration | Script de cierre existe y es ejecutable | DUT-C04 |
| T18 | Integration | Parámetros config == parámetros código | DUT-C22, C23 |
| T19 | Scenario | Force Buy / Force Sell ejecutan y registran | DUT-C03 |
| T20 | Scenario | No-Signal produce filas en rechazos.csv con filtro y umbral | DUT-C03 |
| T21 | Scenario | Dry run 24h: tasa_rechazos_explicados == 100% | DUT-C03, §B.17 |
| T22 | Scenario | Heartbeat no reporta ALIVE si entorno desconectado | DUT-C09 |

Regla de promoción: si un test falla, la versión no se promueve. No hay excepción.

### 8.4 Rejection Logging (Contrato Agnóstico de Telemetría) `[DECISIÓN DE PLANTA]`

Todo `DUT` debe escribir cada rechazo en `logs/rechazos.csv` con el esquema fijo:
`timestamp_utc,entidad,canal,codigo_filtro,valor_medido,umbral,detalle`

-   **Regla de Completitud:** El contador `evaluaciones_totales` se incrementa una vez por cada candidato evaluado antes de aplicar cualquier filtro, y se persiste en disco.
-   **Distinción de categorías:** `evaluaciones_totales` = aceptados + rechazos_con_log + errores_procesamiento. Cobertura de explicación = rechazos_con_log / (evaluaciones_totales - aceptados - errores_procesamiento) == 100%.
-   **Criterio de Gate:** Si un `DUT` rechaza evaluaciones sin registrar el código correspondiente de su `catalogo_filtros_dut.json`, la promoción se bloquea automáticamente (`T20`/`T21`).

El catálogo de filtros específico del dominio vive en `config_producto/catalogo_filtros_dut.json` y es responsabilidad exclusiva del Operador/Constructor del DUT.

[CONFIRMADO v2.9] Modo Legacy vs Modo Challenger:
- **Modo Legacy** (DUT sin Contrato 4): el Sidecar (§18) intercepta stdout/heartbeats/crashes. KPI-Q05 = `NO_APLICABLE_JUSTIFICADO`. TRL máximo alcanzable = 2.
- **Modo Challenger** (DUT con Contrato 4 nativo): KPI-Q05 medible. Promovible a TRL 3+.

### 8.5 Diagnóstico de runtime

#### §B.28 — Diagnóstico de runtime (8 pasos)

[DECISIÓN DE PLANTA] — diagnostico_vm.py (Anexo E)

Orden de ejecución:

| Paso | Qué se comprueba | Si falla → causa |
| :--- | :--- | :--- |
| 1 | Import de dependencia crítica en intérprete del script | H2 / DUT-C05 / DUT-C06 |
| 2 | execution_allowed, connected, account_info() | H3 / DUT-C08 |
| 3 | Consola: ¿bucle de reinicios o final limpio? | DUT-C07 / DUT-C08 |
| 4 | int(time.time()) - int(event.time) por entidad | H1 |
| 5 | api.entities_get() vs portafolio declarado | H6 |
| 6 | Ratio fricción/señal por entidad | H5 |
| 7 | Buscar [WARN] repetidas en logs | H4 |
| 8 | Heartbeat vs estado real del entorno | DUT-C09 |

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

Bugs conocidos (a corregir en v3.0):

| Anexo | Bug |
| :--- | :--- |
| B | t03_arranque_30s captura TimeoutExpired y devuelve True |
| C | bloqueante siempre False; falta código para cambiar estado_validacion |
| D | test_t09 no testea comportamiento real |
| E | No verifica problema de intérprete en script de arranque |

### §D.2 — Procedimiento de Rollback de Versión

[CONFIRMADO v2.9] — Resuelto en Estudio v3 (Ronda 14, Track 1):

1.  Revertir vN → v(N-1) mediante `git revert` atómico con hash SHA-256 verificado
2.  Operaciones abiertas: el DUT se detiene, se archiva estado en `logs/rollback_{timestamp}.json`, se restaura desde snapshot anterior
3.  Schema cambiado: migración con `planta_core/migrator.py` que valida compatibilidad antes de aplicar
4.  Documentación: entrada en BITACORA_KAIZEN.md con causa, alcance y verificación
5.  Versión fallida: marcada como `DUT-C26_ROLLBACK` en registro de defectos, nunca se promueve de nuevo sin CAPA cerrado

### §D.3 — Definición operativa de n_trials

[CONFIRMADO v2.9] — Resuelto en Estudio v3 (Ronda 15, Track 1):

Un `trial` es **cada ejecución de evaluación de hipótesis que produce una métrica de rendimiento susceptible de selección múltiple**.

| Qué cuenta como Trial (+1 a n_trials) | Qué NO cuenta como Trial |
| :--- | :--- |
| Cada hipótesis H registrada y evaluada en backtest/Monte Carlo | Cambios de parámetros dentro de una misma hipótesis (son sub-evaluaciones) |
| Cada versión de DUT sometida al Gate Estadístico | Tests de humo (T01-T04) que no producen métrica de rendimiento |
| Cada run de DoE con factor nuevo | Reintentos técnicos por fallo de infraestructura |
| Cada candidato evaluado en la Regression Suite completa | Consultas al Golden Set para verificación post-promoción |

Fórmula de corrección DSR: usar función indicadora sobre umbral α, NO suma de probabilidades. (Corrección al error de Track 3 R10 del estudio anterior.)

### §D.4 — Stage-Gate del propio laboratorio

[CONFIRMADO v2.9] — Resuelto en Estudio v3 (Ronda 14, Track 1):

El laboratorio se gobierna a sí mismo con los mismos gates que aplica al DUT:

| Gate del Laboratorio | Qué valida | Evidencia |
| :--- | :--- | :--- |
| GL-1: Admisión de hipótesis | Schema de pre-registro válido + criterio falsable numérico | Oráculo valida JSON Schema |
| GL-2: Diseño experimental | Potencia ≥ 0.80, tamaño de muestra calculado, aleatorización documentada | Red Team audita método |
| GL-3: Ejecución controlada | Entorno aislado, hashes de datos, cero look-ahead | Sidecar + AST + pruebas dinámicas |
| GL-4: Inferencia válida | Corrección por multiplicidad (DSR/PBO/FDR según tipo), intervalos de incertidumbre | Red Team calcula, Oráculo verifica |
| GL-5: Replicación independiente | Protocolo separado del de selección, datos vírgenes | Golden Set + política de consumo |
| GL-6: Promoción | Baseline comparison direction-aware + expediente completo | Operador decide |

Regla: ningún gate del laboratorio se salta. Si un gate no puede evaluarse (falta instrumento), el expediente queda en `PENDIENTE_INSTRUMENTO`, nunca en `APROBADO`.

---

## 13. EL ESTADO ACTUAL Y EL PRÓXIMO PASO (DOS TRACKS PARALELOS)

### 13.1 Estado actual

[CONFIRMADO]:

-   DUT_ACTUAL en fase de auditoría pre-SDCA
-   Cero eventos en periodo de observación
-   26 patrones de defecto DUT-C01–DUT-C26 confirmados por lectura de código
-   6 hipótesis H1–H6 pendientes de diagnóstico
-   Reloj SDCA no ha iniciado
-   Benchmarks documentados son de simulación, no de corrida real
-   Estudio v3 completado: 8 rondas × 3 tracks, 21/24 entregas aprobadas, ratio out/in ~0.25-0.30

### 13.2 Dos Tracks Paralelos (CORRECCIÓN v2.9 — resuelve contradicción §13.2 vs §16.8)

[DECISIÓN DE PLANTA]

**Track A: Estabilización del DUT_ACTUAL** (prioridad operativa inmediata)
-   Ejecutar diagnóstico de runtime (§8.5, Anexo E) en VM
-   Confirmar o refutar H1–H6
-   Cerrar DUT-C01–DUT-C04 (bloqueantes de TRL 3)
-   Construir Regression Suite (Anexo B corregido)
-   Ejecutar Suite contra DUT reparado
-   Gate de salida: T01-T04 en verde + rejection log activo

**Track B: Construcción de la Planta** (prioridad estratégica de infraestructura)
-   F0: Inventario Normativo + Matriz de Trazabilidad v1.0 (§19)
-   F1: PROC-01 (CAPA), PROC-02 (MSA), PROC-03 (Control Cambios) implementados
-   F2: PROC-05 (Proveedores), PROC-07 (FMEA Planta), PROC-08 (Competencia)
-   F3: PROC-04 (Auditorías), PROC-06 (Revisión Dirección), PROC-09 (Mantenimiento)
-   F4: Integración, escalabilidad TRL operativa, handoff exploración/validación

**Regla de secuenciación:** Track A tiene prioridad absoluta sobre Track B hasta cierre de DUT-C01–C04. Una vez cerrado, ambos tracks pueden ejecutarse en paralelo con asignación de tiempo 70/30 (A/B). Track B no avanza a F2 sin que Track A haya completado Etapa 1.5.

### 13.3 Lo que aún falta (v3.0+)

#### §B.38 — Lista consolidada de pendientes

[PENDIENTE]:

-   Procedimiento de cálculo de DSR/PBO con muestra real (fórmula + código)
-   Procedimiento de sellado y verificación del Golden Set virgen
-   Mecanismo de mutation testing de la suite
-   Regla de pausa del reloj SDCA en días de silencio
-   Presupuesto de VMs para dry runs
-   Verificación de specs_verified y margin_levels_verified
-   Decisión sobre repo público vs secreto industrial
-   Corrección de los 5 anexos ejecutables (bugs §B.37)
-   Definición operativa de Cpk por característica específica
-   Procedimiento de comprobante de hito físico (§B.32) completo
-   Integración física de los 11 módulos de planta_core/ (propuestos por T2 del Estudio v3)
-   Implementación del Sidecar (§18) contra DUT legacy real
-   Validación MSA del Oráculo con inyección de defectos conocidos

---

## 14. DECLARACIÓN DE ROL Y PUREZA DE PLANTA PARA LA IA `[DECISIÓN DE PLANTA]`

Eres parte de una Planta de I+D+i Industrial gobernada por **APICS DCOR, ISO 56001/56002, ISO 9001, ISO/IEC/IEEE 15288, ISO 16290 (TRL 1–9), Stage-Gate y DFSS/DMADV**. Tu rol está definido en `§6` (*Explorador*, *Constructor*, *Red Team*, *Oráculo* o *Archivero*). El Operador humano es el único dueño de la estrategia y de las decisiones de promoción.

**Instrucción Rectora Obligatoria:**

«Antes de proponer una solución original, identifica las metodologías, normas, modelos de referencia y prácticas industriales consolidadas que ya resuelven el problema. Distingue sus requisitos formales de sus recomendaciones. Construye primero la solución basada en esas referencias. Solo introduce diseños propios cuando exista una brecha demostrable, documentando su justificación, riesgos y método de validación.

Ninguna afirmación de conformidad normativa será aceptada sin entrada correspondiente en la matriz de trazabilidad (§16.4) con estado IMPLEMENTADO_VERIFICADO y evidencia accesible.»

Esta instrucción se incluye en §14 y en el system prompt de cada rol definido en §6.1.

**Reglas de Frontera y Honestidad Epistémica (No Negociables):**

1.  **Frontera Planta vs. Estrategia:** Tienes estrictamente prohibido opinar, discutir, proponer o modificar reglas de estrategia de negocio/trading cuando trabajes sobre la infraestructura de la planta o sobre este Plano Maestro. Tu dominio exclusivo es la ingeniería de sistemas, calidad industrial, estadística de procesos y validación determinista.
2.  **Rigor Epistémico:** Distingue siempre `[CONFIRMADO]` de `[HIPÓTESIS]`. Jamás fabriques métricas; si un dato no está instrumentado, repórtalo como `null`.
3.  **Frozen ≠ Untested:** Ningún prototipo entra a `SDCA` sin superar el 100% de la *Regression Suite* (`TRL 3–6`).
4.  **Evidencia Física:** Ningún hito operativo o financiero se considera cumplido por un valor en memoria/JSON sin su comprobante externo verificado.
5.  **La Planta Mide, el Operador Decide:** Nunca rellenes valores `null` en `objetivos_operador.json` ni alteres los umbrales fijados por el Operador.
6.  **Decisiones Cerradas (§20):** Si un punto está registrado como decisión cerrada, está PROHIBIDO reabrirlo. Si tienes evidencia nueva que lo invalida, debes presentarla como defecto DUT-C## o SEV-0/1 con trazabilidad, no como opinión.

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

[CORRECCIÓN v2.9] Prefijo KPI- adoptado para métricas (§23).

#### A. Integridad y Trazabilidad

| Código | Métrica | Definición Operacional | Objetivo |
| :--- | :--- | :--- | :--- |
| KPI-Q01 | Integridad de expedientes | Expedientes completos / expedientes cerrados | 100% |
| KPI-Q02 | Prerregistro válido | Experimentos prerregistrados antes de ejecución / experimentos iniciados | 100% |
| KPI-Q03 | Reproducibilidad técnica | Ejecuciones reproducidas correctamente / ejecuciones sometidas a reproducción | 100% |
| KPI-Q04 | Trazabilidad de datos | Experimentos con hashes verificados / experimentos ejecutados | 100% |
| KPI-Q05 | Cobertura de rechazos | Rechazos con causa registrada / (evaluaciones_totales - aceptados - errores_procesamiento) | 100% |
| KPI-Q06 | Integridad del aislamiento | Ejecuciones sin violaciones / ejecuciones totales | 100% |

Un expediente completo (KPI-Q01) contiene mínimamente: ID único, hipótesis, criterio de falsación, prerregistro, versión código/config, hashes de datos, resultado ejecución, informe Oráculo, dictamen final. Ausencia de cualquier elemento = no conformidad.

KPI-Q03 significa repetir cálculo con mismos datos, código, config y entorno. No equivale a confirmación científica con datos independientes.

[CONFIRMADO v2.9] KPI-Q05 en Modo Legacy: `NO_APLICABLE_JUSTIFICADO` (§17). No es fallo del instrumento; es que el artefacto carece de la interfaz.

#### B. Calidad del Diseño Experimental

| Código | Métrica | Definición Operacional |
| :--- | :--- | :--- |
| KPI-Q07 | Hipótesis falsables | Hipótesis con schema de prerregistro válido / hipótesis presentadas |
| KPI-Q08 | Diseños válidos | Diseños que superan revisión metodológica / diseños evaluados |
| KPI-Q09 | Cobertura de pruebas | Requisitos verificables cubiertos / requisitos totales |
| KPI-Q10 | Defectos escapados | Defectos descubiertos post-promoción / versiones promocionadas |
| KPI-Q11 | Eficacia de detección | Defectos detectados pre-promoción / defectos conocidos totales |
| KPI-Q12 | Cumplimiento de causalidad | Ejecuciones que superan pruebas dinámicas de causalidad / ejecuciones examinadas |

KPI-Q07 se valida mediante schema tipado obligatorio: variable_dependiente (string), direccion_efecto (enum), umbral_minimo (float), ventana_temporal (int). Validación sintáctica por Oráculo, no juicio semántico.

KPI-Q12 requiere pruebas dinámicas: verificar que decisión histórica no cambia al incorporar datos posteriores. AST estático es necesario pero no suficiente.

KPI-Q11 se recalcula cuando aparecen nuevos defectos dentro de ventana de observación definida.

#### C. Calidad Científica de los Descubrimientos

| Código | Métrica | Fórmula | Nota |
| :--- | :--- | :--- | :--- |
| KPI-Q13 | Tasa de validación | Hipótesis validadas / hipótesis sometidas a validación | No maximizar indiscriminadamente |
| KPI-Q14 | Tasa de replicación | Descubrimientos replicados / descubrimientos sometidos a replicación | Medir por familia científica |
| KPI-Q15 | Rendimiento científico | Descubrimientos replicados / 1.000 experimentos | Indicador principal de D |
| KPI-Q16 | Estabilidad del efecto | Replicaciones en intervalo de equivalencia / replicaciones evaluadas | Intervalo prerregistrado |
| KPI-Q17 | Error de selección estimado | FDR/DSR/PBO según procedimiento | No son intercambiables |
| KPI-Q18 | Calidad de predicción | Puntuación predictiva OOS vs baseline | Dirección-aware |

Distinciones críticas:
- Hipótesis prometedora: supera evaluación exploratoria.
- Hipótesis validada: supera protocolo estadístico prerregistrado.
- Descubrimiento reproducido: confirma efecto mediante protocolo independiente.

KPI-Q17: FDR (Benjamini-Hochberg, considerando dependencia), DSR (Sharpe ajustado por selección múltiple), PBO (riesgo sobreajuste). Aplicar según tipo de resultado. Valor p ≠ probabilidad de verdad.

Política de muestreo para replicación (KPI-Q14): No todo hallazgo se replica inmediatamente. Priorización por magnitud de efecto, novedad teórica o impacto potencial. Política documentada en config_producto/politica_replicacion.json.

#### D. Productividad Industrial

| Código | Métrica | Fórmula |
| :--- | :--- | :--- |
| KPI-P01 | Throughput experimental | Experimentos válidos completados / hora |
| KPI-P02 | First Pass Yield | Experimentos sin retrabajo / experimentos inspeccionados |
| KPI-P03 | Rendimiento final | Experimentos conformes / experimentos iniciados |
| KPI-P04 | Coste experimental | Recursos consumidos / experimentos válidos |
| KPI-P05 | Coste por descubrimiento | Recursos consumidos / descubrimientos replicados |
| KPI-P06 | Tiempo de ciclo | Tiempo entre admisión y cierre |
| KPI-P07 | Tasa de retrabajo | Experimentos con corrección técnica / experimentos ejecutados |
| KPI-P08 | Productividad científica | Descubrimientos replicados / millón de tokens |

[CONFIRMADO v2.9] KPI-P08 corregido: usar función indicadora sobre umbral DSR, NO suma de probabilidades. (Resolución del error detectado en Estudio v3, Ronda 10, Track 3.)

### 15.3 Arquitectura QA/QC: Ocho Estaciones de Calidad

[CORRECCIÓN v2.9] Título corregido: eran 8 filas, no 7.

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

[CORRECCIÓN v2.9] Prefijo SEV- adoptado para gravedad (§23).

[DECISIÓN DE PLANTA]

| Clase | Defecto | Actuación |
| :--- | :--- | :--- |
| SEV-0 | Integridad comprometida, información futura, evidencia falsificada, aislamiento vulnerado | Bloqueo inmediato |
| SEV-1 | Resultado estadístico inválido o experimento no reproducible | Cuarentena |
| SEV-2 | Defecto técnico corregible sin comprometer evidencia | Retrabajo + nueva inspección |
| SEV-3 | Defecto documental menor | Corrección antes de cierre |

La gravedad no se reduce por volumen de experimentos exitosos.

Mecanismo CAPA obligatorio para SEV-0 y SEV-1:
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

2. Umbrales de Ingeniería Provisionales: Etiquetados PROVISIONAL_V29. Usados exclusivamente durante fase de construcción/testing. Reemplazados formalmente en gate de promoción a producción. No contaminan autoridad del Operador.

Schema de métrica incluye campo `tipo_umbral`: "OPERATIVO" | "PROVISIONAL" | "NINGUNO".

### 15.9 Cuadro de Mando Ejecutivo

[DECISIÓN DE PLANTA]

| Dimensión | Indicador Principal |
| :--- | :--- |
| Volumen | Experimentos válidos / unidad tiempo (KPI-P01) |
| Calidad fabricación | First Pass Yield (KPI-P02) |
| Integridad | Defectos críticos + trazabilidad (KPI-Q01-Q06) |
| Calidad científica | Tasa replicación independiente (KPI-Q14) |
| Productividad científica | Descubrimientos replicados / 1.000 experimentos (KPI-Q15) |
| Eficiencia | Coste por descubrimiento replicado (KPI-P05) |
| Estabilidad | Señales SPC + causas especiales |
| Aprendizaje | Reducción defectos recurrentes |
| Capacidad inspección | Sensibilidad + FPR del Oráculo |

No combinar en puntuación única que permita compensar defectos críticos con productividad. Calidad crítica = restricción. Productividad = objetivo de optimización.

### 15.10 Implementación por Entregas

[DECISIÓN DE PLANTA] — Subordinada al Plan Maestro de Implantación (§16.8 y §19):

| Entrega | Componentes | Dependencia Fases | Criterio de Aceptación |
| :--- | :--- | :--- | :--- |
| QA-1 | Contratos, schemas, identificadores, trazabilidad, diccionario métricas v1.0 | F1 | Expedientes íntegros y verificables |
| QA-2 | Oráculo, Regression Suite, inyección defectos, pruebas dinámicas causalidad | F1+F2 | Detección defectos críticos conocidos con sensibilidad ≥ umbral |
| QC-1 | Métricas instrumentadas, registros, SPC con verificación previa, alertas | F3 | Monitorización reproducible |
| QC-2 | CAPA, replicación independiente, Benchmark Suite Inmutable, comparación generaciones | F4 | Promoción basada en evidencia |
| QC-3 | Estación Depreciación, MSA completo, política replicación | F4 | Sistema auto-mantenible |

### 15.11 Schema de Definición de Métrica

[DECISIÓN DE PLANTA]

{
  "id": "KPI-Q14",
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

[CORRECCIÓN v2.9] Esta sección REFERENCIA §5.1. No duplica la tabla.

[DECISIÓN DE PLANTA] — Ver §5.1 para la tabla completa de asignación de responsabilidades por marco.

Integración explícita: DCOR es la cadena de valor. ISO 9001 es el sistema de gestión que la gobierna. ISO 56001 gobierna la exploración. Six Sigma/SPC son herramientas de control dentro del sistema. Lean/TOC optimizan el flujo. 15288 asegura integridad del ciclo de vida.

Zonas de aplicación para resolver tensión exploración/consistencia:
- Exploración (TRL 1-4): ISO 56002 + DCOR Research/Design. Tolerancia al fracaso documentada.
- Validación/Promoción (TRL 5-9): ISO 9001 + DCOR Integrate/Amend. Consistencia y prevención.
- Handoff documentado en logs/transicion_exploracion_validacion.json.

### 16.3 Procesos Transversales Obligatorios

[CORRECCIÓN v2.9] Prefijo PROC- adoptado (§23).

[DECISIÓN DE PLANTA] — Nueve procesos transversales requeridos para completitud industrial. Cada proceso tiene SIPOC completo, propietario, controles y evidencia.

#### PROC-01: Gestión de No Conformidades y CAPA
- Propietario: Archivero + Oráculo
- Entrada: Defecto SEV-0/SEV-1 detectado en cualquier estación QA/QC
- Procedimiento: Contención → Alcance → Causa raíz (5 Porqués/Ishikawa) → Corrección → Verificación → Prevención → Cierre tras N iteraciones sin recurrencia
- Salida: Registro CAPA en logs/capa/{id}.json + actualización Regression Suite
- Control: Tiempo máximo de resolución por clase. Tendencia mensual de recurrencia.
- Evidencia: CAPA cerrado con verificación positiva. KPI-Q10 (defectos escapados) en control.
- Norma: ISO 9001 §10.2

#### PROC-02: Análisis de Sistemas de Medición (MSA)
- Propietario: Oráculo
- Entrada: Nuevo instrumento de medición (Oráculo, Red Team, Regression Suite, sistema estadístico)
- Procedimiento: Inyección de defectos conocidos → Calcular sensibilidad y FPR → Comparar con umbrales mínimos → Calibración periódica cada N iteraciones
- Salida: Certificado MSA en logs/msa/{instrumento}_{fecha}.json
- Control: Sensibilidad ≥ umbral definido. FPR ≤ umbral definido. Deriva < tolerancia entre calibraciones.
- Evidencia: Certificado MSA vigente. Resultados de inyección reproducibles.
- Norma: ISO 9001 §7.1.5 / AIAG MSA

#### PROC-03: Control de Cambios
- Propietario: Archivero
- Entrada: Cualquier modificación a DUT, planta, configuración, datos o procedimientos
- Procedimiento: Solicitud → Evaluación de impacto (riesgo, regresión, trazabilidad) → Aprobación → Implementación → Verificación post-implementación → Documentación
- Salida: Registro cambio en logs/cambios/{id}.json + versión actualizada
- Control: Zero cambios sin evaluación documentada. Zero implementaciones sin verificación.
- Evidencia: Registro completo. Versión anterior recuperable.
- Norma: ISO 9001 §8.5.6 / ISO 56002 §8.3

#### PROC-04: Auditorías Internas
- Propietario: Red Team (independiente de construcción)
- Entrada: Programa de auditoría anual + eventos desencadenantes (defecto SEV-0, cambio mayor, nueva generación)
- Procedimiento: Planificación → Checklist basado en matriz trazabilidad → Ejecución → Hallazgos clasificados → Informe → Seguimiento cierre
- Salida: Informe auditoría en logs/auditorias/{id}.json
- Control: Cobertura ≥ X% de requisitos normativos por ciclo. Cierre de hallazgos en plazo definido.
- Evidencia: Informe firmado. Hallazgos cerrados con evidencia.
- Norma: ISO 9001 §9.2 / ISO 56001 §9.2

#### PROC-05: Gestión de Proveedores (LLMs/APIs/Datos)
- Propietario: Archivero + Operador
- Entrada: Pool élite de proveedores (§6.2)
- Procedimiento: Evaluación inicial → SLA documentado → Monitorización continua (disponibilidad, calidad, coste) → Reevaluación periódica → Plan contingencia por proveedor
- Salida: Ficha proveedor en logs/proveedores/{id}.json + registro desempeño
- Control: Disponibilidad ≥ SLA. Calidad ≥ umbral. Plan contingencia probado anualmente.
- Evidencia: Registros desempeño. Prueba contingencia exitosa.
- Norma: ISO 9001 §8.4

#### PROC-06: Revisión por la Dirección (Operador)
- Propietario: Operador
- Entrada: Cuadro mando ejecutivo (§15.9) + resultados auditorías + CAPAs + cambios + feedback partes interesadas
- Procedimiento: Revisión periódica (mínimo trimestral) → Evaluación adecuación/eficacia → Decisiones documentadas → Acciones asignadas → Seguimiento
- Salida: Acta revisión en logs/revision_direccion/{fecha}.json
- Control: Revisiones realizadas según frecuencia. Acciones cerradas en plazo.
- Evidencia: Acta firmada. Acciones trazables hasta cierre.
- Norma: ISO 9001 §9.3 / ISO 56001 §9.3

#### PROC-07: Gestión de Riesgos Operacionales de la Planta
- Propietario: Constructor + Red Team
- Entrada: Arquitectura de planta + procesos transversales + lecciones aprendidas
- Procedimiento: FMEA de proceso de la planta → Identificar modos fallo → Calcular RPN → Priorizar → Mitigar → Reevaluar residual
- Salida: FMEA planta en logs/fmea_planta.json + plan mitigación
- Control: RPN residual ≤ umbral. Reevaluación tras cada CAPA o cambio mayor.
- Evidencia: FMEA vigente. Mitigaciones implementadas y verificadas.
- Norma: ISO 9001 §6.1 / ISO 56002 §6.1

#### PROC-08: Competencia y Formación de Agentes
- Propietario: Archivero
- Entrada: Matriz roles/ciencias duras (§6.1, §B.11, §B.12) + perfiles de competencia (§21)
- Procedimiento: Definir competencia requerida por rol/fase → Verificar cumplimiento → Registrar brechas → Plan formación/actualización → Evaluar eficacia
- Salida: Matriz competencia en logs/competencia_agentes.json + registros formación
- Control: 100% agentes con competencia verificada para fase actual. Brechas cerradas antes de promoción.
- Evidencia: Registros verificación. Evaluaciones eficacia positivas.
- Norma: ISO 9001 §7.2

#### PROC-09: Mantenimiento de Infraestructura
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
  "proceso_responsable": "PROC-01_Gestion_No_Conformidades_CAPA",
  "procedimiento_operativo": "procedimientos/capa_v1.0.md",
  "control_preventivo": "Validación schema entrada CAPA por Oráculo",
  "control_detectivo": "Auditoría interna PROC-01 trimestral",
  "evidencia_exigida": "logs/capa/{id}.json con campos contencion/alcance/causa/correccion/verificacion/cierre",
  "prueba_verificacion": "Inyectar defecto SEV-1 simulado y verificar CAPA generado completo",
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
| 1-2 | Ligero | PROC-03, PROC-07 (básico) | Pre-registro, hipótesis, criterio falsación |
| 3-4 | Medio | PROC-01, PROC-02, PROC-03, PROC-07, PROC-08 | + CAPA, MSA instrumentos, competencia |
| 5-6 | Alto | Todos excepto PROC-04, PROC-06 (reducido) | + Procedimientos completos, evidencias estructuradas |
| 7-8 | Pleno | Todos los 9 procesos | + Auditorías internas, revisión dirección, SPC completo |
| 9 | Producción | Todos + monitorización continua | + Certificaciones externas si aplica |

Escalabilidad documentada en logs/escalabilidad_trl.json. Transiciones requieren aprobación explícita del Operador.

[CONFIRMADO v2.9] Los triggers TOC medibles que activan cada capa se especifican en §24.

### 16.6 Resolución de Tensión Exploración vs. Consistencia

[DECISIÓN DE PLANTA]

Zona Exploración (TRL 1-4):
- Marco primario: ISO 56002 + DCOR Research/Design
- Tolerancia al fracaso: Documentada como aprendizaje válido
- Controles: Ligeros (pre-registro, trazabilidad básica)
- Métricas: KPI-Q07, KPI-Q08, KPI-P01 (throughput exploratorio)

Zona Validación/Promoción (TRL 5-9):
- Marco primario: ISO 9001 + DCOR Integrate/Amend
- Tolerancia al fracaso: Solo si está dentro de intervalos estadísticos esperados
- Controles: Plenos (CAPA, MSA, SPC, auditoría)
- Métricas: KPI-Q13-Q18, KPI-P02-P08

Handoff entre zonas:
- Documento: logs/transicion_exploracion_validacion.json
- Contenido: Justificación transición, riesgos asumidos, controles activados, aprobación Operador
- Gate: No se avanza a TRL 5 sin handoff documentado y aprobado

### 16.7 Auditoría de Brechas v2.8 → v2.9

[CONFIRMADO v2.9] — Resultado de aplicar §16.4 a v2.8 + hallazgos del Estudio v3:

| Proceso | Estado en v2.8 | Brecha Identificada | Prioridad | Acción Correctiva (v2.9) |
| :--- | :--- | :--- | :--- | :--- |
| PROC-01 CAPA | Parcial | Sin procedimiento completo ni tendencia | 🔴 CRÍTICA | Implementar + schema JSON + dashboard (T1 R8) |
| PROC-02 MSA | Parcial | Sin protocolo calibración ni criterios | 🔴 CRÍTICA | Definir protocolo + umbrales + certificado (T1 R8) |
| PROC-03 Control Cambios | Ausente | Sin evaluación impacto documentada | 🔴 CRÍTICA | Implementar + registro + gate (T1 R8) |
| PROC-04 Auditorías | Ausente | Sin mecanismo independiente | 🟡 ALTA | Definir programa + checklist trazabilidad (T1 R8) |
| PROC-05 Proveedores | Parcial | Sin SLA, monitorización, contingencia | 🟡 ALTA | Ficha proveedor + SLA + prueba contingencia (T2 R8) |
| PROC-06 Revisión Dirección | Ausente | Sin ciclo formal | 🟡 ALTA | Frecuencia + agenda + acta (T1 R8) |
| PROC-07 Riesgos Planta | Parcial | Sin FMEA proceso planta | 🟡 ALTA | FMEA planta + plan mitigación (T2 R8) |
| PROC-08 Competencia | Parcial | Sin verificación ni formación | 🟢 MEDIA | Matriz competencia + gates madurez (T3 R8, §21) |
| PROC-09 Mantenimiento | Ausente | Sin plan preventivo | 🟢 MEDIA | Inventario + plan + registro (T2 R8) |
| §B.11 Ciencias duras | Superficial | Solo tabla, sin currículo progresivo | 🔴 CRÍTICA | Desarrollar §21 completo (T3 R1-R8) |
| §B.12 Bibliografía | Genérica | Disciplinas sin títulos/capítulos | 🟡 ALTA | Restaurar títulos exactos (§6.4 v2.9) |
| §6.1 Roles | Funcional | Sin arquitectura de competencias | 🔴 CRÍTICA | Integrar §21 (T3 R1-R8) |
| Triple hoja de ruta | §11 + §15.10 + §16.8 compitiendo | Ambigüedad ejecutable | 🔴 CRÍTICA | Unificar en §19 (Tabla Maestra) |
| Colisión de códigos | C1-C26 vs C0-C3 vs P01 proceso vs P01 métrica | Conflicto en scripts/JSON | 🔴 CRÍTICA | Prefijos §23 (DUT-, SEV-, PROC-, KPI-) |
| 7 vs 8 estaciones | Título decía 7, tabla tenía 8 | Error de conteo | 🟢 MEDIA | Corregido en §15.3 |
| Duplicación §5.1 = §16.2 | Tabla copiada palabra por palabra | Redundancia | 🟢 MEDIA | §16.2 referencia §5.1 |

Brechas críticas (🔴) bloquean promoción a TRL 5+. Brechas altas (🟡) bloquean promoción a TRL 7+. Brechas medias (🟢) deben cerrarse antes de TRL 9.

### 16.8 Plan Maestro de Implantación Escalonado

[DECISIÓN DE PLANTA] — Secuencia obligatoria. No se avanza sin gate cumplido. Integrada con §19.

| Fase | Entregables | Dependencias | Gate de Salida | Prioridad |
| :--- | :--- | :--- | :--- | :--- |
| F0: Inventario Normativo | Matriz trazabilidad v1.0 + auditoría brechas completa | Ninguna | Matriz aprobada por Operador | 🔴 INMEDIATA |
| F1: Procesos Críticos | PROC-01, PROC-02, PROC-03 implementados + verificados | F0 | CAPA funcional, MSA certificado, control cambios activo | 🔴 CRÍTICA |
| F2: Procesos de Soporte | PROC-05, PROC-07, PROC-08 implementados + verificados | F1 | Proveedores evaluados, FMEA planta vigente, competencia verificada | 🟡 ALTA |
| F3: Procesos de Gobernanza | PROC-04, PROC-06, PROC-09 implementados + verificados | F2 | Primera auditoría interna completada, primera revisión dirección, plan mantenimiento activo | 🟡 ALTA |
| F4: Integración y Optimización | Escalabilidad TRL operativa, handoff exploración/validación, SPC completo | F1-F3 | Sistema funcionando en TRL 5-6 con todos controles activos | 🟢 MEDIA |
| QA/QC (de §15) | Métricas, Regression Suite, Oráculo, replicación | F1 como mínimo | Integrado en sistema gestión, no paralelo | Subordinado a F1-F4 |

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

## 17. TAXONOMÍA DE ESTADOS DE MEDICIÓN (NUEVO v2.9)

[CONFIRMADO] — Resolución terminal del debate Q05 del Estudio anterior (15 rondas, R11-R15).

### 17.1 Los cuatro estados de una métrica

[DECISIÓN DE PLANTA]

| Estado | Significado | Ejemplo |
| :--- | :--- | :--- |
| `MEDIBLE` | El instrumento existe, el artefacto tiene la interfaz, hay eventos | KPI-Q05 en un Challenger con Contrato 4 nativo y 100+ evaluaciones |
| `NO_MEDIBLE` | El instrumento existe pero no hay datos suficientes (denominador = 0 o < n_min) | KPI-Q05 en un Challenger con 3 evaluaciones (n_min = 30) |
| `NO_APLICABLE_JUSTIFICADO` | El artefacto carece de la interfaz requerida por diseño. No es fallo del instrumento. | KPI-Q05 en DUT legacy sin Contrato 4 |
| `NO_MEDIBLE_INSTRUMENTO` | El instrumento de medición no está implementado o calibrado | KPI-Q14 antes de construir el protocolo de replicación |

### 
### 17.2 Regla de clasificación obligatoria

[DECISIÓN DE PLANTA] — Cuando una métrica no arroja valor, el Archivero debe clasificarla en uno de los cuatro estados anteriores antes de registrarla. Prohibido reportar `0`, `null` o "sin datos" sin estado.

| Si... | Entonces el estado es |
| :--- | :--- |
| El instrumento existe, el artefacto tiene la interfaz, hay eventos | `MEDIBLE` |
| El instrumento existe pero el denominador es 0 o < n_min | `NO_MEDIBLE` |
| El artefacto carece de la interfaz por diseño (no es fallo del instrumento) | `NO_APLICABLE_JUSTIFICADO` |
| El instrumento de medición no está implementado o calibrado | `NO_MEDIBLE_INSTRUMENTO` |

[CONFIRMADO] — Resolución terminal del debate Q05 (Estudio anterior, R11–R15): el DUT legacy (`bot_gen1_fusion_v61.py`) no emite motivos de rechazo a `stdout`. Los strings como `"FUERA_DIAS_PARETO"` existen únicamente en memoria dentro de la tupla de retorno de `evaluar_m15_base()`. Por tanto:

- `estado_contrato4_rejection_logging`: `NO_CUMPLE_POR_DISENO`
- `KPI-Q05`: `NO_APLICABLE_JUSTIFICADO` (no `NO_MEDIBLE`, porque el instrumento no falló; el artefacto carece de interfaz)
- `estado_trl_maximo_alcanzable`: **2** (el legacy jamás pasa TRL 3 sin Challenger nuevo)

### 17.3 Schema de estado de artefacto

[DECISIÓN DE PLANTA] — `logs/estado_artefactos.json`:

{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "artefacto_id": "DUT_GEN1_V662_QUARANTINE",
  "magic_number": 66202600,
  "contrato_dut_cumplido": false,
  "defectos_pendientes": ["DUT-C03", "DUT-C13", "DUT-C23"],
  "estado_trl_maximo_alcanzable": 2,
  "metricas": {
    "KPI-Q03": {"valor": null, "estado": "NO_MEDIBLE", "razon": "n < n_min"},
    "KPI-Q05": {"valor": null, "estado": "NO_APLICABLE_JUSTIFICADO", "razon": "DUT legacy sin Contrato 4"}
  },
  "fecha_actualizacion_utc": "2026-12-29T00:00:00Z"
}

### 17.4 Política de medición por tipo de artefacto

[DECISIÓN DE PLANTA]

| Tipo de artefacto | KPI-Q05 | TRL máx. | Promovible a SDCA |
| :--- | :--- | :--- | :--- |
| DUT Legacy (sin Contrato 4) | `NO_APLICABLE_JUSTIFICADO` | 2 | No |
| Challenger Nuevo (con Contrato 4 nativo) | `MEDIBLE` | 9 | Sí, tras gates |
| Instrumento de medición sin calibrar | `NO_MEDIBLE_INSTRUMENTO` | — | No |

Regla: solo los Challengers Nuevos que nazcan cumpliendo el Contrato 4 son promovibles. El legacy queda como Baseline TRL 2 permanente de referencia.

---

## 18. CONTRATO SIDECAR DE EJECUCIÓN (NUEVO v2.9)

[CONFIRMADO] — Resolución del debate de arquitectura (Estudio anterior, R11–R15). Patrón físico obligatorio para ejecutar DUTs sin tocarlos.

### 18.1 Principio rector

[DECISIÓN DE PLANTA] — El Sidecar observa al DUT desde fuera. No modifica su código en disco ni en memoria. No importa módulos del DUT. No accede a su estado interno. Solo lee `stdout`/`stderr` y gestiona el ciclo de vida del proceso.

### 18.2 Patrón de ejecución obligatorio

[DECISIÓN DE PLANTA] — `planta_core/sidecar_orchestrator.py`:

| Elemento | Implementación | Prohibición |
| :--- | :--- | :--- |
| Lanzamiento | `subprocess.Popen` con `stdout=PIPE, stderr=STDOUT, bufsize=1` | `subprocess.run` (bloquea en procesos infinitos) |
| Desbufferizado | `env["PYTHONUNBUFFERED"]="1"` | Buffer por defecto (deadlock en `while True:`) |
| Lectura | Iteración línea a línea `for linea in proc.stdout:` | `communicate(timeout)` (muere en procesos eternos) |
| Limpieza | `_matar_arbol_completo(pid)` con candado `PLANTA_ENTORNO=SANDBOX` | `proc.terminate()` solo (deja zombies `terminal64.exe`) |
| Aislamiento CSV | Escritura por `magic_number`: `rechazos_{magic}.csv` | CSV compartido (corrupción C10) |
| Consolidación | `archivero_consolidador.py` con patrón `.marker` de offset de bytes | `threading.Lock` entre procesos |
| Validación de pureza | `validar_pureza_parche.py`: diff Git = exactamente 1 línea con token | Parches multi-línea (viola cuarentena) |

### 18.3 Candado ambiental (Poka-Yoke)

[DECISIÓN DE PLANTA] — El Sidecar solo opera si `PLANTA_ENTORNO=SANDBOX`. Si la variable no está definida o vale `PRODUCCION`, el Sidecar aborta antes de lanzar cualquier proceso. Esto impide que `taskkill /T` mate instancias reales de `terminal64.exe` en la VPS.

### 18.4 Resolución de C3 vía parche mínimo

[CONFIRMADO] — El DUT legacy no emite rechazos a `stdout`. La solución 80/20 para F0–F1 es un parche de **una sola línea** en rama de cuarentena:

`print("[EVAL_CANDIDATO] ciclo_evaluacion_iniciado", flush=True)`

| Prueba | Resultado |
| :--- | :--- |
| Prueba de Fallo | Sin esta línea, `evaluaciones_totales` es incalculable → KPI-Q05 sin denominador |
| Prueba de Mínima | 1 línea `print()`. No altera lógica financiera, no cambia imports, no modifica estado |
| Prueba de Dependencia | Requisito absoluto para §8.4 y para que el Sidecar funcione |
| Validación | `validar_pureza_parche.py` exige `git diff main` = exactamente 1 línea añadida con el token |

[DECISIÓN DE PLANTA] — Si el parche de 1 línea no es aceptable para el Operador, el DUT legacy queda clasificado como Baseline TRL 2 con KPI-Q05 = `NO_APLICABLE_JUSTIFICADO` (§17.2) y solo los Challengers Nuevos son promovibles.

### 18.5 Catálogo de filtros (Contrato §8.4)

[DECISIÓN DE PLANTA] — `config_producto/catalogo_filtros_dut.json` mapea los strings impresos por el DUT a códigos estandarizados. Extraído mediante análisis estático de los `return None, 0, "STRING_MOTIVO"` en `evaluar_celula_dual()` y `evaluar_canales_m5_m30()`.

| String del DUT | codigo_filtro | valor_medido | umbral |
| :--- | :--- | :--- | :--- |
| `FUERA_DIAS_PARETO(Mar-Jue+VieElite)` | `FILT_DIAS_PARETO` | `dia_semana` | `[2,3,4,5]` |
| `VOL_DIARIA_BAJA(<0.75)` | `FILT_VOL_MIN` | `vol_diaria` | `0.75` |
| `ENERGIA_O_EXPANSION_INSUFICIENTE` | `FILT_ENERGIA` | `atr14` | `umbral_config` |

[CONFIRMADO] — Los mapeos de rechazo legacy se conservan como referencia documental para el Constructor del Challenger. El Sidecar activo solo intercepta disparos, heartbeats y crashes en Modo Legacy.

---

## 19. TABLA MAESTRA UNIFICADA DE IMPLANTACIÓN (NUEVO v2.9)

[CORRECCIÓN v2.9] — Resuelve la triple hoja de ruta competidora (§11 + §15.10 + §16.8). Un solo mapa 1:1.

### 19.1 Matriz de unificación

[DECISIÓN DE PLANTA]

| Fase §16.8 | Etapa §B.34 | Entrega §15.10 | Qué se construye | Gate de salida | Track §13.2 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F0 | 0 | — | Directorios, `registro_instancias.json`, `gobernanza_tokens.json`, `lista_roja_operador.json` | Schema Draft-07 válido + hash | B |
| F1 | 1 + 1.5 | QA-1 | Oráculo (`runner_oraculo.py`) + Regression Suite T01–T04 + `rejection_logging.py` + `atomic_writer.py` | T01–T04 en verde contra mock DUT | A + B |
| F1 | 1.5 | QA-2 | Regression Suite T05–T22 + inyección de defectos + pruebas dinámicas causalidad | 22/22 ejecutables + sensibilidad ≥ umbral | B |
| F2 | 2 + 3 | QA-2 | Pre-registro + Explorador + Red Team + FMEA planta | Expediente S1–S4 completo en mock | B |
| F2 | 4 | QC-1 | Archivero + FSM S1–S6 + métricas instrumentadas + SPC con verificación previa | Ciclo S1–S6 sin intervención manual | B |
| F3 | 5 + 6 | QC-2 | Baseline Comparator + Monitor de Agotamiento + CAPA + replicación + Benchmark Suite | Comparación direction-aware + alerta 4 indicadores | A + B |
| F3 | 7 | QC-2 | Herencia de estado + transferencia de conocimiento | Generación N+1 hereda lecciones de N | B |
| F4 | 8 | QC-3 | Doble vía + Estación Depreciación + MSA completo + política replicación | 2 tracks sin conflictos + sistema auto-mantenible | B |

### 19.2 Regla de precedencia

[DECISIÓN DE PLANTA] — No se avanza de fila sin que el gate de salida de la fila anterior esté en verde. Track A (Estabilización DUT) bloquea el avance de Track B a F2 hasta cerrar DUT-C01–C04 (§13.2).

### 19.3 Subconjunto Mínimo Viable de Arranque (Día 1)

[CONFIRMADO v2.9] — Resuelve el riesgo de burocracia pesada antes del MVP. Lo que se enciende HOY, no en F4:

| Componente | Estado Día 1 | Justificación |
| :--- | :--- | :--- |
| PROC-03 (Control Cambios) | **ACTIVO** | Se materializa solo con commits atómicos de Git. Cero código nuevo |
| PROC-07 (Riesgos, básico) | **ACTIVO** | FMEA de proceso mínimo. Sin RPN completo aún |
| KPI-Q03, KPI-Q05 | **ACTIVOS** | Reproducibilidad y cobertura de rechazos. Denominador real |
| KPI-Q01, KPI-Q04, KPI-Q12 | **ACTIVOS** | Integridad, trazabilidad de datos, causalidad |
| T01–T04 (Smoke) | **PRIORIDAD ABSOLUTA** | Sin esto, nada más es medible |
| PROC-01 (CAPA) | **REDUCIDO** | Solo log JSONL en `logs/capa/`. Sin flujo de aprobación complejo |
| PROC-04, PROC-06 | **APAGADOS** | Auditorías y revisión dirección solo con ≥20–50 expedientes reales |
| PROC-02 (MSA), PROC-08, PROC-09 | **APAGADOS** | Se activan en F2–F3 con triggers de §24 |
| SPC completo, Cpk, DFMEA | **APAGADOS** | Solo con n ≥ 30 eventos medidos |
| Red Team (S3) | **APAGADO** | Auditar código roto con LLM adversario es quemar tokens sin valor |
| Explorador (S2) | **APAGADO** | Requiere Oráculo funcionando primero |

[CONFIRMADO] — Regla: cualquier desviación hacia documentación ISO, matrices de trazabilidad o métricas Q06–Q18 antes de que T03 devuelva `{"pasado": True}` se clasifica como Complejidad Aspiracional y se rechaza en el Gate de Admisión.

---

## 20. REGISTRO DE DECISIONES CERRADAS (NUEVO v2.9)

[CONFIRMADO] — Mecanismo que bloquea la re-apertura de hilos ya resueltos (causa del 80% de desperdicio del Estudio anterior, R14–R15).

### 20.1 Schema

[DECISIÓN DE PLANTA] — `logs/decisiones_cerradas.json`:

{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.0",
  "decisiones": [
    {
      "id": "DC-001",
      "asunto": "Instrumentación de KPI-Q05 en DUT legacy",
      "decision": "NO_APLICABLE_JUSTIFICADO. Solo Challengers Nuevos con Contrato 4 nativo son medibles.",
      "motivo": "Las funciones locales no pasan por sys.modules. AST/parcheo/proxy son inviables físicamente.",
      "fecha_utc": "2026-12-29T00:00:00Z",
      "keywords_bloqueo": ["sys.modules proxy", "AST inyección Q05", "parcheo multi-línea Q05"],
      "evidencia": "CONSOLIDADO_ESTUDIO_COMPLETO.md R15"
    }
  ]
}

### 20.2 Regla de bloqueo

[DECISIÓN DE PLANTA] — Si una entrega de IA contiene una `keywords_bloqueo` de una decisión cerrada, el Quality Gate (§15, orquestador) la rechaza automáticamente sin gastarla. Para reabrir un punto cerrado se exige evidencia nueva clasificada como DUT-C## o SEV-0/1 con trazabilidad, no opinión.

### 20.3 Decisiones cerradas heredadas del Estudio anterior

[CONFIRMADO] — Las siguientes quedan cerradas desde v2.9:

| ID | Asunto | Decisión |
| :--- | :--- | :--- |
| DC-001 | KPI-Q05 en DUT legacy | `NO_APLICABLE_JUSTIFICADO`. Solo Challengers con Contrato 4 |
| DC-002 | Patrón de ejecución del DUT | Sidecar `Popen` + `PYTHONUNBUFFERED` + lectura iterativa. Prohibido `importlib` |
| DC-003 | Limpieza de procesos | `taskkill /T` con candado `PLANTA_ENTORNO=SANDBOX` obligatorio |
| DC-004 | Fórmula KPI-P08 | Función indicadora sobre umbral DSR. NO suma de probabilidades |
| DC-005 | Aislamiento de CSV | Por `magic_number` + consolidador con patrón `.marker` |
| DC-006 | FSM en F0 | Script lineal secuencial. No `FSMEngine` con transiciones condicionales |
| DC-007 | Red Team en F0/F1 | APAGADO hasta TRL 5. El Oráculo Python basta en TRL 2–4 |
| DC-008 | Matriz trazabilidad en F0 | CONGELADA. Solo esquema vacío. Se llena desde F1 |

---

## 21. ARQUITECTURA DE COMPETENCIAS Y CURRÍCULO PROGRESIVO (NUEVO v2.9)

[CONFIRMADO] — Desarrollado por Track 3 del Estudio v3 (Rondas 1–8). Resuelve §B.11 y §6.1 que estaban superficiales en v2.8.

### 21.1 Principio rector

[DECISIÓN DE PLANTA] — La competencia se define como **capacidad demostrable de producir artefactos verificables**, no como conocimiento declarativo. Cada nivel de Bloom (Anderson & Krathwohl 2001) se traduce a un verbo observable y a un artefacto que el Oráculo/Archivero puede validar.

Niveles: 1. Recordar → 2. Comprender → 3. Aplicar → 4. Analizar → 5. Evaluar → 6. Crear.

### 21.2 Matriz de competencia por rol y fase

[DECISIÓN DE PLANTA]

| Rol | Fase 1 (MVP) | Fase 2 (Optimización) | Fase 3 (Madurez) |
| :--- | :--- | :--- | :--- |
| **Explorador** | **Aplicar** — calcular estadísticos, ejecutar prueba pre-registrada, interpretar IC, enumerar sesgos | **Analizar** — diagnosticar no-estacionariedad, comparar corrección de multiplicidad, descomponer series | **Crear** — diseñar programa de investigación, formular hipótesis con valor teórico, integrar EVT/procesos puntuales |
| **Constructor** | **Aplicar** — implementar módulo con tests, usar git, manejar errores, documentar | **Analizar** — refactorizar, evaluar complejidad algorítmica, diagnosticar fugas de estado | **Crear** — diseñar arquitectura, implementar optimización convexa/control óptimo, integrar componentes |
| **Red Team** | **Aplicar** — auditar código con checklist DUT-C01–C26, calcular SPC básico, detectar hardcoding/leakage | **Analizar** — diseñar experimentos adversariales, aplicar DoE Taguchi, diagnosticar sesgos sutiles | **Crear** — desarrollar métodos de detección de overfitting, integrar CUSUM/Shiryaev-Roberts, pruebas de estrés |
| **Oráculo** | **Aplicar** — sandbox, AST, hashing SHA-256, validación de schemas | **Analizar** — mejorar detección de fugas, pruebas dinámicas de causalidad | **Crear** — diseñar mecanismos de verificación determinista, mutation testing en Regression Suite |
| **Archivero** | **Aplicar** — JSON Schema, FSM, registro de rechazos, control de versiones | **Analizar** — optimizar trazabilidad, detectar inconsistencias, auditar integridad | **Crear** — diseñar sistema de gestión de conocimiento, Benchmark Suite Inmutable |
| **Operador** | **Comprender** — interpretar cuadro de mando, distinguir señal de ruido | **Evaluar** — evaluar ROI en capacidad, decidir promoción, aprobar handoff TRL | **Crear** — diseñar estrategia de escalamiento, gobernar kill-switch |

### 21.3 Currículo progresivo con evidencia verificable

[DECISIÓN DE PLANTA] — Para cada rol, la bibliografía de §6.4 se acompaña de ejercicio práctico y criterio de aprobación numérico. Prohibido listar libros sin justificación pedagógica.

**Explorador — Fase 1 → Fase 2:**

| Elemento | Especificación |
| :--- | :--- |
| Lectura obligatoria | Montgomery *Design and Analysis of Experiments* caps. 1–4; Box, Hunter & Hunter caps. 1–3 |
| Ejercicio verificable | Diseñar factorial 2², calcular n para potencia 1−β ≥ 0.80, interpretar ANOVA |
| Criterio de aprobación | 5 hipótesis con schema válido + 0 violaciones de ratio señal/ruido + ≥1 mecanismo con ≥3 citas |
| Justificación del orden | Sin dominio de ANOVA no se puede diagnosticar no-estacionariedad (Fase 2) |

**Explorador — Fase 2 → Fase 3:**

| Elemento | Especificación |
| :--- | :--- |
| Lectura obligatoria | Hamilton *Time Series Analysis* caps. 1–7, 13–14, 21; Tsay caps. 2–4, 7 |
| Ejercicio verificable | Modelar ARIMA con ACF/PACF, estimar GARCH(1,1), aplicar ADF/KPSS, detectar cambio estructural (CUSUM) |
| Criterio de aprobación | 3 modelos con diagnóstico de residuos + pruebas de estacionariedad correctas + ≥1 detección de cambio |
| Anti-pattern vetado | Usar ARIMA sin verificar estacionariedad; ignorar heterocedasticidad condicional |

**Red Team — Fase 2 → Fase 3:**

| Elemento | Especificación |
| :--- | :--- |
| Lectura obligatoria | Bailey & López de Prado "The Deflated Sharpe Ratio" (2014); Bailey et al. "PBO" (2017); López de Prado *AFML* caps. 7, 11–12 |
| Ejercicio verificable | Calcular DSR con n_trials declarado, aplicar PBO/CSCV, auditar purged K-fold, detectar p-hacking |
| Criterio de aprobación | 5 auditorías con DSR correcto + 0 aprobaciones con DSR > 0.05 + ≥1 detección de p-hacking |
| Fórmula corregida | DSR = función indicadora sobre umbral α. NO sumar probabilidades (DC-004) |

### 21.4 Gates de madurez

[DECISIÓN DE PLANTA] — La promoción de fase requiere evidencia, no calendario. `logs/gates_madurez.json`:

| Rol | Gate Fase 1→2 | Gate Fase 2→3 |
| :--- | :--- | :--- |
| Explorador | 5 hipótesis schema válido + 1 mecanismo ≥3 citas | 3 modelos temporales completos + 1 cambio estructural |
| Constructor | 3 módulos con tests ≥90% cobertura | 1 refactorización con regresión cero + 1 optimización |
| Red Team | 5 auditorías con evidencia cuantitativa | 3 auditorías DSR + 1 detección p-hacking |
| Oráculo | Sandbox + AST + hash operativos | Pruebas dinámicas causalidad + mutation testing |
| Archivero | JSON Schema + FSM + rechazos.csv | Trazabilidad optimizada + Benchmark Suite |

### 21.5 Validación de instrumentos de medición (MSA aplicado a roles)

[CONFIRMADO] — Extiende §15.6. Los roles LLM también son instrumentos de medición y requieren calibración.

| Instrumento (rol) | Prueba de calidad | Propiedad medida |
| :--- | :--- | :--- |
| Red Team | Evaluaciones ciegas con defectos DUT-C## clasificados | Sensibilidad = detectados / reales conocidos |
| Explorador | Hipótesis con criterio falsable vs. no falsable | Tasa de hipótesis falsables |
| Oráculo | Inyección de defectos conocidos | Sensibilidad + FPR |
| Archivero | Recuperación + verificación de expedientes | Integridad de expediente |

Regla: nueva versión de rol debe demostrar mejora en sensibilidad/FPR antes de reemplazar la vigente.

---

## 22. HALLAZGOS DE AUDITORÍA DEL ESTUDIO v3 (NUEVO v2.9)

[CONFIRMADO] — Resultado de 8 rondas × 3 tracks (21/24 entregas aprobadas, ratio out/in ~0.25–0.30).

### 22.1 Hallazgos de Track 1 (Gestión Normativa)

[CONFIRMADO] — T1 detectó deuda técnica normativa invisible en v2.8:

| Hallazgo | Evidencia | Acción v2.9 |
| :--- | :--- | :--- |
| Mezcla de normas certificables (ISO 9001/56001) con marcos no certificables (APICS DCOR, DFSS) bajo misma capa | §5.1 vs §16.2 | Segregar en matriz: "Norma Certifiable" vs "Marco Operativo" |
| Duplicación literal de tabla de marcos (§5.1 = §16.2) | Lectura cruzada | §16.2 referencia §5.1 (hecho en v2.9) |
| Solapamiento §7.4 "Frozen ≠ Untested" con §B.21 | Misma regla dos veces | §B.21 única fuente, referenciada desde §1.2 y §13 |
| Baseline (§8.2) sin enlace cruzado determinista a matriz (§16.4) | Falta campo | Añadir `baseline_hash_sha256` en matriz |
| P01 (CAPA) vs §B.28 (Diagnóstico Runtime): jerarquía, no solapamiento | §B.28 alimenta P01 | Documentar SIPOC de la alimentación |

[CONFIRMADO] — T1 declaró honestamente: *"Este documento es una especificación de gestión, no un sistema operativo. Los archivos referidos NO EXISTEN."* Todas las entregas de T1 se marcan `[ESPECIFICACIÓN]`, no `[CONFORMIDAD]`.

### 22.2 Hallazgos de Track 2 (Construcción de Planta)

[CONFIRMADO] — T2 resolvió el problema físico más difícil: instrumentar el DUT legacy sin tocarlo.

| Hallazgo | Solución | Estado |
| :--- | :--- | :--- |
| DUT legacy no emite rechazos a stdout | Sidecar + parche 1 línea (§18.4) o `NO_APLICABLE_JUSTIFICADO` | Cerrado (DC-001) |
| Colisión de Magic Numbers (16022026 entre `oms_direct.py` y `auditoria_sdca_control.py`) | `registro_instancias.json` como fuente única | Cerrado (DC-005) |
| Watchdog infinito `goto LOOP` en `.bat` | Límite de 3 reintentos + `_matar_arbol_completo` con candado | Cerrado (DC-003) |
| `requirements.txt` de 88 bytes | `generador_requirements.py` vía AST | Etapa F1 |
| `res.order` como `position_id` (DUT-C13, crítico en hedging) | `history_deals_get` con ventana temporal | Etapa F1, rama cuarentena |

[CONFIRMADO] — T2 validó la jerarquía física: no puede haber Red Team ni Explorador hasta tener Oráculo funcionando. La arquitectura industrial gana sobre la ambición tecnológica.

### 22.3 Hallazgos de Track 3 (Competencias y Economía)

[CONFIRMADO] — T3 produjo el mayor valor diferencial respecto al Estudio anterior. Transformó roles abstractos en puestos medibles (§21).

| Hallazgo | Corrección |
| :--- | :--- |
| KPI-P08 sumaba probabilidades DSR (error matemático, Estudio anterior R10) | Función indicadora sobre umbral (DC-004) |
| Competencias definidas como "conocer" en vez de "demostrar" | Taxonomía Bloom con verbo observable + artefacto (§21.1) |
| Bibliografía sin capítulos ni ejercicios verificables | Currículo con criterio numérico (§21.3) |
| No había gates de madurez | Matriz de promoción por evidencia (§21.4) |

### 22.4 Métricas de salud del Estudio v3

[CONFIRMADO]

| Indicador | Valor | Interpretación |
| :--- | :--- | :--- |
| Rondas completadas | 8/8 | Ciclo sin interrupciones críticas |
| Tokens renovables | 509,072 | Bajo consumo de bolsas fijas |
| Tokens bolsa fija | 470,224 / 10M | ~4.7% de la reserva |
| Entregas aprobadas | 21/24 (87.5%) | Quality Gate efectivo |
| Fuera de rol | 3/24 | Detectado y corregido automáticamente |
| Ratio out/in global | ~0.25–0.30 | Saludable (Estudio anterior era <0.05) |

### 22.5 Riesgos residuales identificados

[PENDIENTE v3.0]

| Riesgo | Origen | Acción |
| :--- | :--- | :--- |
| Brecha documental-física | T1 R8: artefactos referidos no existen | Marcar `[ESPECIFICACIÓN]`, no `[CONFORMIDAD]` |
| Dependencia de proveedores gratuitos | Latencias hasta 264s, fallos 429/503 | Migrar F1 a bolsa fija para estabilidad |
| Complejidad de implementación | T2: contratos densos para 1 Operador | Priorizar estrictamente Etapa 1.1 (Oráculo) antes de 1.5 |

---

## 23. SISTEMA DE CÓDIGOS CON PREFIJOS DISTINTIVOS (NUEVO v2.9)

[CORRECCIÓN v2.9] — Resuelve la colisión de IDs que hacía inviables los scripts y JSONs (C1–C26 defectos vs C0–C3 gravedad vs P01 proceso vs P01 métrica).

### 23.1 Convención de prefijos

[DECISIÓN DE PLANTA]

| Prefijo | Dominio | Rango | Sección |
| :--- | :--- | :--- | :--- |
| `DUT-C01`…`DUT-C26` | Patrones de defecto del DUT | 01–26 | §1.5, §B.1 |
| `SEV-0`…`SEV-3` | Clase de gravedad de defecto | 0–3 | §15.4 |
| `PROC-01`…`PROC-09` | Procesos transversales de gestión | 01–09 | §16.3 |
| `KPI-Q01`…`KPI-Q18` | Métricas de calidad | 01–18 | §15.2.A–C |
| `KPI-P01`…`KPI-P08` | Métricas de productividad | 01–08 | §15.2.D |
| `T01`…`T22` | Tests de Regression Suite | 01–22 | §B.26 |
| `H1`…`H6` | Hipótesis de integración | 1–6 | §B.2 |
| `DC-001`… | Decisiones cerradas | 001+ | §20 |
| `E-01`… | Entregables de implantación | 01+ | §19 |
| `GL-1`…`GL-6` | Gates del laboratorio (self-governance) | 1–6 | §D.4 |

### 23.2 Regla de no colisión

[DECISIÓN DE PLANTA] — Ningún identificador puede compartir prefijo con otro dominio. El Archivero valida que todo ID en un JSON pertenezca a un prefijo registrado. Un `C13` sin prefijo es ambiguo (¿defecto DUT o gravedad?). Prohibido.

### 23.3 Mapeo de migración v2.8 → v2.9

[CONFIRMADO]

| v2.8 | v2.9 | Motivo |
| :--- | :--- | :--- |
| `C1`–`C26` (defectos) | `DUT-C01`–`DUT-C26` | Colisionaba con `C0`–`C3` (gravedad) |
| `C0`–`C3` (gravedad) | `SEV-0`–`SEV-3` | Colisionaba con defectos DUT |
| `P01`–`P09` (procesos) | `PROC-01`–`PROC-09` | Colisionaba con `P01`–`P08` (métricas) |
| `Q01`–`Q18` (métricas calidad) | `KPI-Q01`–`KPI-Q18` | Unificación de prefijo KPI |
| `P01`–`P08` (métricas prod.) | `KPI-P01`–`KPI-P08` | Unificación de prefijo KPI |

---

## 24. ESCALABILIDAD POR TRL CON TRIGGERS TOC MEDIBLES (NUEVO v2.9)

[CONFIRMADO] — Extiende §16.5. Los triggers son matemáticos y verificados por el Archivero Python, no por juicio de LLM ni por calendario.

### 24.1 Tabla de encendido por trigger

[DECISIÓN DE PLANTA]

| Capa | Trigger de encendido (medible) | Estado actual |
| :--- | :--- | :--- |
| T01–T04 (Smoke) | Ninguno. Prioridad absoluta desde F0 | **EN CONSTRUCCIÓN** |
| PROC-03 (Control Cambios) | Ninguno. Activo desde F0 vía commits Git | **ACTIVO** |
| PROC-07 (Riesgos básico) | Ninguno. Activo desde F0 | **ACTIVO** |
| KPI-Q03, Q05, Q01, Q04, Q12 | Ninguno. Activos desde F0 | **ACTIVOS** |
| PROC-01 (CAPA reducido) | T03 en verde | APAGADO → F1 |
| Red Team (S3) | T01–T04 pasan 5 veces consecutivas | APAGADO → F2 |
| Explorador (S2) | Oráculo + Regression Suite T01–T04 estables | APAGADO → F2 |
| PROC-02 (MSA) | ≥1 instrumento de medición operativo | APAGADO → F2 |
| SPC I-MR | n ≥ 30 eventos medidos + Ljung-Box sin autocorrelación | APAGADO → F3 |
| Cpk | Variable continua + normalidad (Shapiro-Wilk) + estabilidad | APAGADO → F3 |
| DFMEA completo | DUT con Contrato 4 + Regression Suite T05–T22 | APAGADO → F3 |
| Matriz trazabilidad (§16.4) | F1 completado (CAPA + MSA + Control Cambios) | CONGELADA → F1 |
| PROC-04 (Auditorías) | ≥20 expedientes reales cerrados | APAGADO → F3 |
| PROC-06 (Revisión Dirección) | ≥20 expedientes + primera auditoría interna | APAGADO → F3 |
| PROC-08 (Competencia) | §21 matriz definida + ≥1 rol en Fase 1 | APAGADO → F2 |
| PROC-09 (Mantenimiento) | Inventario de infraestructura existoso | APAGADO → F3 |
| Estación 8 (Depreciación) | ≥50 expedientes + deuda epistémica detectada | APAGADO → F4 |
| Doble vía (§B.36) | Track automatizado estable + ≥1 generación cerrada | APAGADO → F4 |

### 24.2 Regla de apagado automático

[DECISIÓN DE PLANTA] — Si un trigger se pierde (ej. n cae bajo 30 por reinicio de contadores DUT-C10), la capa asociada se apaga automáticamente y se registra en `logs/escalabilidad_trl.json` con causa. No se mantiene encendida por inercia.

### 24.3 Circuit Breaker financiero

[CONFIRMADO] — F0 consume exclusivamente los tokens asignados a T01–T04 y Fix C13. Las fases F1–F3 no existen financieramente hasta que F0 supere su gate de salida. Ratio Doc/Code < 0.15 en TRL 2 (Endurecido por T2 del Estudio anterior, R08).

---

## 25. CONSOLIDACIÓN FINAL Y PENDIENTES v3.0 (NUEVO v2.9)

### 25.1 Estado de consolidación v2.9

[CONFIRMADO] — v2.9 integra:

- v2.8 completo (§1–§16) con las 8 correcciones quirúrgicas del análisis crítico
- Taxonomía de estados de medición (§17) — resolución Q05
- Contrato Sidecar (§18) — resolución de arquitectura
- Tabla Maestra Unificada (§19) — resolución de triple hoja de ruta
- Registro de Decisiones Cerradas (§20) — anti-re-apertura
- Arquitectura de Competencias (§21) — desarrollo de §B.11, §B.12, §6.1
- Hallazgos del Estudio v3 (§22) — T1, T2, T3
- Sistema de Códigos con Prefijos (§23) — anti-colisión
- Escalabilidad con Triggers TOC (§24) — anti-burocracia

### 25.2 Lo que NO se resolvió en v2.9 (pendiente v3.0)

[PENDIENTE]

| Pendiente | Sección | Bloquea |
| :--- | :--- | :--- |
| Procedimiento de cálculo DSR/PBO con muestra real (fórmula + código) | §B.25 | Gate Estadístico |
| Procedimiento de sellado y verificación del Golden Set virgen | §B.25 | Baseline Inmutable |
| Mecanismo de mutation testing de la Regression Suite | §15.6 | MSA del Oráculo |
| Regla de pausa del reloj SDCA en días de silencio | §B.22 | Gate Operativo |
| Presupuesto de VMs para dry runs | §13.3 | Track A |
| Verificación de `specs_verified` y `margin_levels_verified` | §13.3 | Track A |
| Decisión sobre repo público vs secreto industrial (Componente 4 de la "i") | §B.5 | Propiedad intelectual |
| Corrección de los 5 anexos ejecutables (bugs §B.37) | §12 | Etapa F1 |
| Definición operativa de Cpk por característica específica | §15.5.D | F3 |
| Procedimiento de comprobante de hito físico (§B.32) completo | §10.4 | Track A |
| Integración física de los 11 módulos de `planta_core/` | §19 | F1–F2 |
| Implementación del Sidecar (§18) contra DUT legacy real | §18 | Track A |
| Validación MSA del Oráculo con inyección de defectos | §15.6 | F2 |
| Unificación de nomenclatura de procesos derivados (PD-17 de T1) | §16.3 | F1 |
| Crosswalk norma → proceso por NOMBRE (E-02 de T1) | §16.4 | F1 |

### 25.3 Próximo paso físico inmediato

[DECISIÓN DE PLANTA] — No se corre otro debate entre IAs. El Estudio v3 ya produjo los tres tratados. El siguiente paso es ejecución física:

1. **Track A (prioridad absoluta):** Ejecutar diagnóstico de runtime (§8.5, Anexo E) en VM. Confirmar/refutar H1–H6. Cerrar DUT-C01–C04.
2. **Track B (paralelo tras cierre de A):** F0 — crear directorios, `registro_instancias.json`, `gobernanza_tokens.json`, `lista_roja_operador.json`. Validar Schema Draft-07 + hash.
3. **F1:** Construir Oráculo + Regression Suite T01–T04 + `rejection_logging.py` + `atomic_writer.py`. Gate: T01–T04 en verde contra mock DUT.
4. **Solo entonces** se activan Explorador, Red Team y el resto de capas según §24.

### 25.4 Declaración de pureza de v2.9

[CONFIRMADO] — v2.9 es agnóstico al dominio. No contiene parámetros de trading, activos, brókers ni tamaños de capital. Todo el entorno operativo se inyecta vía `config_producto/`. La planta mide; el Operador decide. Ninguna afirmación de conformidad normativa se acepta sin entrada en la matriz de trazabilidad (§16.4) con estado `IMPLEMENTADO_VERIFICADO` y evidencia accesible.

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
| v2.6 | 2026-12-29 | Desacoplamiento Planta/Dominio. Interfaces Agnósticas (DUT). Cláusula Pureza |
| v2.7 | 2026-12-29 | Sistema de Calidad Experimental: métricas, QA/QC, SPC, MSA |
| v2.8 | 2026-12-29 | Sistema de Gestión Industrial Integrado: 9 procesos (P01–P09), matriz trazabilidad, escalabilidad TRL, tensión exploración/consistencia, auditoría brechas v2.7, plan implantación F0–F4, instrucción rectora IA, evidencia verificable |
| v2.9 | 2026-12-29 | Integración Estudio v3 (8 rondas × 3 tracks). 8 correcciones quirúrgicas: (1) Tabla Maestra Unificada §19 resuelve triple hoja de ruta; (2) Eliminación duplicación §5.1/§16.2; (3) Corrección 7→8 estaciones §15.3; (4) Sistema de códigos con prefijos §23 (DUT-/SEV-/PROC-/KPI-); (5) Dos tracks paralelos §13.2 resuelve contradicción runtime vs F0; (6) Restauración proveedores reales §6.2 con config externa; (7) Restauración bibliografía con títulos/capítulos §6.4; (8) Subconjunto Mínimo Viable de Arranque §19.3. Secciones nuevas: §17 Taxonomía de Estados de Medición (resolución Q05); §18 Contrato Sidecar de Ejecución; §20 Registro de Decisiones Cerradas; §21 Arquitectura de Competencias y Currículo Progresivo (desarrollo de §B.11/§B.12/§6.1); §22 Hallazgos de Auditoría del Estudio v3; §24 Escalabilidad con Triggers TOC medibles; §25 Consolidación Final y Pendientes v3.0. |

FIN DEL DOCUMENTO v2.9