# T3 - Arquitecto de Competencias y Economia - Iter 01
- Fase: DIVERGENCIA
- UTC: 2026-12-29T02:54:37Z
- Proveedor: dahl_ds
- Tokens in: 18,384
- Tokens out: 12,242
- Gate: APROBADO
- Ratio artefacto: 0.694
- Filas tabla: 122
- Status: OK

---

# ARQUITECTO DE COMPETENCIAS Y ECONOMÍA DE LA PLANTA — RONDA 01

**Rol:** Arquitecto de Competencias y Economía de la Planta  
**Objeto de trabajo:** Capital humano/agente — qué debe saber cada rol, cómo se verifica, y con qué presupuesto de tokens.  
**Alcance:** Fases 1 (MVP), 2 (Optimización), 3 (Madurez). No toco herramientas, scripts, ni interfaces.  
**Etiquetado:** [CONFIRMADO] = verificado en v2.8; [DECISIÓN DE PLANTA] = diseño propio de este track; [HIPÓTESIS] = proyección no instrumentada; [PENDIENTE] = requiere validación del Operador.

---

## OBJETIVO 1 — PERFIL DE COMPETENCIA POR ROL

### 1.1 Principios de diseño

[DECISIÓN DE PLANTA] — La competencia se define como **capacidad demostrable de producir artefactos verificables**, no como conocimiento declarativo. Cada nivel de Bloom se traduce a un verbo observable y a un artefacto concreto que el Oráculo/Archivero puede validar.

Niveles Bloom (revisado, Anderson & Krathwohl 2001):
1. **Recordar** — listar, nombrar, identificar
2. **Comprender** — explicar, resumir, interpretar
3. **Aplicar** — ejecutar, implementar, calcular
4. **Analizar** — comparar, descomponer, diagnosticar
5. **Evaluar** — juzgar, criticar, justificar
6. **Crear** — diseñar, construir, proponer

### 1.2 Matriz de competencias por rol y fase

| Rol | Fase 1 (MVP) — Nivel Bloom | Fase 2 (Optimización) — Nivel Bloom | Fase 3 (Madurez) — Nivel Bloom |
| :--- | :--- | :--- | :--- |
| **Explorador** | **Aplicar** — calcular estadísticos descriptivos, ejecutar prueba de hipótesis pre-registrada, interpretar intervalo de confianza, enumerar tipos de sesgo | **Analizar** — diagnosticar no-estacionariedad, comparar métodos de corrección de multiplicidad, descomponer series temporales | **Crear** — diseñar programa de investigación, formular hipótesis con valor teórico, integrar EVT/procesos puntuales en diseño experimental |
| **Constructor** | **Aplicar** — implementar módulo Python con tests, usar git, manejar errores, escribir documentación | **Analizar** — refactorizar código, evaluar complejidad algorítmica, diagnosticar fugas de memoria/estado | **Crear** — diseñar arquitectura de sistema, implementar optimización convexa/control óptimo, integrar componentes heterogéneos |
| **Red Team** | **Aplicar** — ejecutar auditoría de código con checklist C1–C26, calcular métricas SPC básicas, detectar hardcoding/leakage | **Analizar** — diseñar experimentos adversariales, aplicar DoE (factorial, Taguchi), diagnosticar sesgos sutiles de selección | **Crear** — desarrollar nuevos métodos de detección de overfitting, integrar CUSUM/Shiryaev-Roberts, diseñar pruebas de estrés multivariadas |
| **Oráculo** | **Aplicar** — implementar sandbox, análisis AST, hashing SHA-256, verificación de schemas | **Analizar** — mejorar detección de fugas de información, implementar pruebas dinámicas de causalidad | **Crear** — diseñar nuevos mecanismos de verificación determinista, integrar mutation testing en Regression Suite |
| **Archivero** | **Aplicar** — gestionar JSON Schema, FSM, registro de rechazos, control de versiones | **Analizar** — optimizar trazabilidad, detectar inconsistencias entre metadatos, auditar integridad de expedientes | **Crear** — diseñar sistema de gestión de conocimiento, implementar Benchmark Suite Inmutable, automatizar comparación entre generaciones |
| **Operador** | **Comprender** — interpretar cuadro de mando, distinguir señal de ruido, leer objetivos_operador.json | **Evaluar** — evaluar retorno de inversión en capacidad, decidir promoción de fase, aprobar handoff TRL | **Crear** — diseñar estrategia de escalamiento, definir política de replicación, gobernar kill-switch |

### 1.3 Verbos observables y evidencia por rol (Fase 1)

| Rol | Verbo observable | Artefacto verificable | Instrumento de verificación |
| :--- | :--- | :--- | :--- |
| Explorador | **Pre-registra** | Hipótesis con schema válido (variable_dependiente, direccion_efecto, umbral_minimo, ventana_temporal) | Oráculo valida schema; Archivero registra timestamp |
| Explorador | **Calcula** | Intervalo de confianza al 95% para métrica dada | Oráculo compara con resultado de referencia |
| Constructor | **Implementa** | Módulo Python con tests unitarios, cobertura ≥ 90% | Oráculo ejecuta pytest + coverage |
| Constructor | **Documenta** | Docstring con precondiciones, postcondiciones, ejemplos | Revisión estática (AST) + Red Team |
| Red Team | **Audita** | Informe de auditoría con hallazgos clasificados C0–C3 | Archivero verifica contra checklist C1–C26 |
| Red Team | **Detecta** | Lista de defectos inyectados identificados | Comparación con ground truth |
| Oráculo | **Verifica** | Hash SHA-256 de artefacto + timestamp UTC | Archivero contrasta con registro |
| Archivero | **Registra** | Expediente completo con 8 campos obligatorios | Oráculo valida integridad |

### 1.4 Competencias transversales (todos los roles)

[DECISIÓN DE PLANTA] — Tres competencias obligatorias en todas las fases, evaluadas con umbral único:

| Competencia | Definición operacional | Umbral mínimo |
| :--- | :--- | :--- |
| **Honestidad epistémica** | Proporción de afirmaciones etiquetadas correctamente ([CONFIRMADO] vs [HIPÓTESIS]) en informes | ≥ 95% en auditoría por muestreo |
| **Trazabilidad** | Proporción de artefactos con hash + timestamp + procedencia | 100% |
| **Gestión de rechazos** | Proporción de rechazos con causa registrada | 100% (cuello nº7) |

---

## OBJETIVO 2 — CURRÍCULO PROGRESIVO

### 2.1 Principios pedagógicos

[DECISIÓN DE PLANTA] — Orden basado en dependencia conceptual y carga cognitiva:

1. **Estadística descriptiva → Inferencia → Diseño experimental → SPC → Métodos avanzados.** No se puede diseñar un experimento sin entender varianza; no se puede controlar un proceso sin entender señales.
2. **Programación estructurada → Pruebas → Refactorización → Optimización.** No se puede optimizar código que no se entiende.
3. **Cada tema incluye bibliografía adversarial** para evitar dogmatismo metodológico.

### 2.2 Currículo del Explorador

| Fase | Tema | Bibliografía (autor, título, capítulo) | Ejercicio práctico | Criterio de aprobación numérico |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Estadística descriptiva y visualización | Tukey, *Exploratory Data Analysis*, caps. 1–3 | Dado dataset sintético con 5 variables, producir resumen numérico + gráficos | 100% de estadísticos correctos (media, mediana, desviación, cuartiles) comparados con referencia |
| 1 | Probabilidad y distribuciones | Wasserman, *All of Statistics*, caps. 1–3 | Simular 10,000 muestras de distribución conocida y verificar propiedades | Error < 5% entre momentos empíricos y teóricos |
| 1 | Inferencia frecuentista | Wasserman, caps. 4–6 | Calcular IC al 95% para media de muestra con n=30 | IC contiene el valor verdadero en ≥ 90 de 100 réplicas |
| 1 | **Adversarial:** p-values | Wasserstein & Lazar, *The ASA Statement on p-Values* (2016) | Redactar informe explicando 3 malinterpretaciones comunes de p | Rúbrica: identifica correctamente las 3 |
| 2 | Corrección de multiplicidad | Benjamini & Hochberg (1995); Bailey & López de Prado, *The Deflated Sharpe Ratio* (2014) | Dado 100 pruebas simuladas con ruido puro, aplicar BH y DSR | Tasa de falsos positivos ≤ 5% tras corrección |
| 2 | Series temporales | Box & Jenkins, *Time Series Analysis*, caps. 1–4 | Diagnosticar estacionariedad de serie dada (ADF test) | Decisión correcta en ≥ 8 de 10 series |
| 2 | **Adversarial:** DSR | Harvey & Liu, *Backtest Overfitting* (2015) | Explicar por qué DSR = 0.0% no es certificado | Rúbrica: menciona dependencia de n_trials y distribución |
| 3 | EVT | Coles, *An Introduction to Statistical Modeling of Extreme Values*, caps. 1–4 | Ajustar GPD a cola de distribución simulada | Estimación de cuantil al 99.9% con error < 10% |
| 3 | Procesos puntuales | Daley & Vere-Jones, *An Introduction to the Theory of Point Processes*, caps. 1–3 | Simular proceso de Poisson no homogéneo y estimar intensidad | Error < 10% en estimación de intensidad |
| 3 | **Adversarial:** EVT | Embrechts et al., *Modelling Extremal Events*, cap. 6 (limitaciones) | Identificar caso donde GPD falla (cola ligera) | Rúbrica: diagnóstico correcto |

### 2.3 Currículo del Constructor

| Fase | Tema | Bibliografía | Ejercicio práctico | Criterio de aprobación |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Python avanzado | Slatkin, *Effective Python*, caps. 1–5 | Implementar clase con manejo de excepciones, context managers, properties | 100% tests pasan, cobertura ≥ 90% |
| 1 | Pruebas | Percival, *Test-Driven Development with Python*, caps. 1–6 | Escribir tests antes de implementar función de cálculo de métrica | 100% tests pasan, 0 defectos C1–C26 |
| 1 | Control de versiones | Chacon & Straub, *Pro Git*, caps. 1–3 | Crear rama, merge, resolver conflicto | Historial verificado por Archivero |
| 1 | **Adversarial:** TDD | Coplien, *Why Most Unit Testing is Waste* (2014) | Debatir cuándo TDD no aplica | Rúbrica: identifica 2 limitaciones válidas |
| 2 | Álgebra lineal numérica | Trefethen & Bau, *Numerical Linear Algebra*, caps. 1–4 | Implementar descomposición QR y resolver sistema lineal | Error residual < 1e-8 en 10 sistemas |
| 2 | Optimización convexa | Boyd & Vandenberghe, *Convex Optimization*, caps. 1–4 | Resolver problema de mínimos cuadrados con restricciones | Solución óptima dentro de 1% del valor teórico |
| 2 | **Adversarial:** optimización | Bertsekas, *Nonlinear Programming*, cap. 1 (limitaciones de convexidad) | Identificar problema no convexo y explicar dificultad | Rúbrica: diagnóstico correcto |
| 3 | Programación dinámica | Bertsekas, *Dynamic Programming and Optimal Control*, caps. 1–2 | Implementar algoritmo de valor iteración para SSP | Política óptima coincide con referencia en 10/10 casos |
| 3 | Control óptimo | Kirk, *Optimal Control Theory*, caps. 1–3 | Resolver LQR para sistema lineal | Costo dentro de 1% del óptimo teórico |
| 3 | **Adversarial:** maldición dimensionalidad | Bellman, *Adaptive Control Processes*, cap. 5 | Demostrar con ejemplo la explosión combinatoria | Rúbrica: ejemplo correcto y cuantificado |

### 2.4 Currículo del Red Team

| Fase | Tema | Bibliografía | Ejercicio práctico | Criterio de aprobación |
| :--- | :--- | :--- | :--- | :--- |
| 1 | SPC básico | Wheeler & Chambers, *Understanding Statistical Process Control*, caps. 1–5 | Construir gráfico I-MR para serie dada y detectar señales | Sensibilidad ≥ 80%, FPR ≤ 5% en 100 simulaciones |
| 1 | Auditoría de código | Documento v2.8 §B.1 (C1–C26) | Auditar código con 10 defectos inyectados | Detecta ≥ 8, FPR ≤ 1 |
| 1 | **Adversarial:** SPC | Woodall, *The Power of Charts* (2017) | Explicar cuándo I-MR es inapropiado (autocorrelación) | Rúbrica: identifica correctamente |
| 2 | DoE | Montgomery, *Design and Analysis of Experiments*, caps. 1–5 | Diseñar factorial 2^k con 3 factores y analizar efectos | Efectos estimados con error < 5% |
| 2 | Detección de cambios | Hawkins & Olwell, *Cumulative Sum Charts*, caps. 1–3 | Implementar CUSUM y detectar cambio de media inyectado | Detección en ≤ 20 observaciones con FPR ≤ 5% |
| 2 | **Adversarial:** DoE | Box, Hunter & Hunter, *Statistics for Experimenters*, cap. 15 (experimentos secuenciales) | Explicar riesgo de análisis secuencial sin corrección | Rúbrica: menciona inflación de error tipo I |
| 3 | EVT multivariada | Coles, caps. 7–8 | Ajustar cópula a datos simulados con dependencia de cola | Estimación de tau de Kendall con error < 10% |
| 3 | Detección secuencial | Shiryaev, *Optimal Stopping Rules*, caps. 1–2 | Implementar test de Shiryaev-Roberts | Probabilidad de detección ≥ 0.9 con FPR ≤ 0.05 |
| 3 | **Adversarial:** cópulas | Mikosch, *Copulas: Tales of Facts* (2006) | Identificar caso donde cópula es inadecuada | Rúbrica: diagnóstico correcto |

### 2.5 Currículo del Oráculo y Archivero

[DECISIÓN DE PLANTA] — Al ser componentes deterministas, su "currículo" es el de su diseño y validación. Se evalúa por comportamiento, no por conocimiento.

| Fase | Tema | Bibliografía | Ejercicio práctico | Criterio de aprobación |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Análisis estático | Nielson et al., *Principles of Program Analysis*, caps. 1–2 | Implementar detector de variables no utilizadas | Detecta 100% de casos inyectados |
| 1 | Criptografía aplicada | Ferguson et al., *Cryptography Engineering*, caps. 1–3 | Implementar cadena de hash encadenado | 100% de alteraciones detectadas |
| 1 | JSON Schema | Pezoa et al., *Foundations of JSON Schema* (2016) | Validar 1000 documentos contra schema | 0 falsos rechazos, 100% de inválidos detectados |
| 2 | Mutation testing | Jia & Harman, *An Analysis and Survey of Mutation Testing* (2011) | Aplicar mutation testing a módulo dado | ≥ 90% de mutantes detectados |
| 2 | Pruebas dinámicas de causalidad | Pearl, *Causality*, caps. 1–2 | Implementar test de no-causalidad (decisión no cambia con datos futuros) | 100% de violaciones inyectadas detectadas |
| 3 | Benchmark Suite Inmutable | Documento v2.8 §15.7 | Implementar protocolo de comparación A/B | Reproduce resultados de referencia con 100% concordancia |

### 2.6 Justificación del orden pedagógico

[DECISIÓN DE PLANTA] — Regla general: **lo que es prerequisito lógico va primero; lo que es herramienta de control va después de la herramienta de producción.**

1. **Explorador:** Estadística descriptiva → Inferencia → Multiplicidad → Series temporales → EVT. Sin comprensión de varianza no se puede corregir multiplicidad; sin multiplicidad no se puede confiar en series.
2. **Constructor:** Python → Tests → Git → Álgebra lineal → Optimización → Control. Sin tests no se puede refactorizar; sin álgebra lineal no se puede optimizar.
3. **Red Team:** SPC → Auditoría → DoE → CUSUM → EVT multivariada. Sin SPC no se puede auditar estabilidad; sin DoE no se puede diseñar experimento adversarial.
4. **Adversarial siempre después del método principal:** primero se enseña el método, luego sus limitaciones. Evita escepticismo prematuro sin base.

---

## OBJETIVO 3 — GATES DE MADUREZ

### 3.1 Principios de diseño

[DECISIÓN DE PLANTA] — Un gate de madurez es un **examen estandarizado con umbrales numéricos**, no una autoevaluación. Cada gate tiene:
- **Ejercicios prácticos** con ground truth conocido.
- **Umbrales de aprobación** por rol.
- **Validación del propio instrumento** (sensibilidad, FPR, consistencia).

### 3.2 Gate F1 → F2 (MVP a Optimización)

| Rol | Ejercicio | Ground truth | Umbral de aprobación |
| :--- | :--- | :--- | :--- |
| Explorador | Pre-registrar 10 hipótesis sobre dataset sintético con 20 variables (1 señal, 19 ruido), ejecutar pruebas, corregir multiplicidad, reportar | Señal conocida | ≥ 8 de 10 decisiones correctas (rechazar/aceptar) |
| Constructor | Implementar módulo de cálculo de métricas con manejo de errores, tests, documentación | Especificación formal | 100% tests pasan, cobertura ≥ 90%, 0 defectos C0–C1 |
| Red Team | Auditar código con 15 defectos inyectados (C1–C26) | Lista de defectos | Detecta ≥ 12, FPR ≤ 2 |
| Oráculo | Verificar 100 expedientes (10 corruptos) | Hashes conocidos | 100% detección, 0 falsos rechazos |
| Archivero | Registrar 1000 operaciones simuladas sin pérdida | Registro de referencia | 100% de eventos registrados, 0 duplicados |

**Tiempo máximo:** 4 horas por rol. **Material:** permitido consultar documentación, no soluciones.

### 3.3 Gate F2 → F3 (Optimización a Madurez)

| Rol | Ejercicio | Ground truth | Umbral de aprobación |
| :--- | :--- | :--- | :--- |
| Explorador | Diseñar programa de investigación completo para problema dado (hipótesis, diseño, análisis, replicación) | Rúbrica de 20 criterios | ≥ 80% de criterios cumplidos |
| Constructor | Implementar optimización convexa para asignación de recursos con 10 problemas de prueba | Solución óptima teórica | Error < 1% en 10/10 problemas |
| Red Team | Diseñar experimento adversarial para detectar leakage en sistema dado | Leakage inyectado | Probabilidad de detección ≥ 0.9 en 20 réplicas |
| Oráculo | Implementar comparación entre generaciones con Benchmark Suite Inmutable | Resultados de referencia | 100% concordancia |
| Archivero | Implementar sistema de gestión de conocimiento con depreciación automática | Conjunto de prueba | 100% de obsoletos archivados, 0 vigentes eliminados |

### 3.4 Validación de instrumentos de evaluación

[DECISIÓN DE PLANTA] — Todo examen debe calibrarse antes de usarse oficialmente:

| Propiedad | Definición | Umbral mínimo |
| :--- | :--- | :--- |
| **Sensibilidad** | Proporción de candidatos competentes que aprueban | ≥ 0.90 |
| **FPR (falsas alarmas)** | Proporción de candidatos no competentes que aprueban | ≤ 0.10 |
| **Consistencia interna** | Split-half reliability (correlación entre dos mitades del examen) | ≥ 0.80 |
| **Reproducibilidad** | Mismo candidato evaluado 2 veces con 2 semanas de diferencia obtiene mismo resultado | ≥ 0.90 concordancia |

**Procedimiento de calibración:**
1. Seleccionar grupo de referencia: 10 candidatos competentes (validados por trayectoria) y 10 no competentes (novatos).
2. Aplicar examen a ambos grupos.
3. Calcular sensibilidad y FPR.
4. Si no se alcanzan umbrales, ajustar dificultad (no los criterios de competencia).
5. Recalibrar tras cada cambio mayor en el currículo.

**Frecuencia de recalibración:** cada 6 meses o tras cambio de proveedor de modelos.

---

## OBJETIVO 4 — ECONOMÍA DE TOKENS

### 4.1 Modelo de presupuesto

[DECISIÓN DE PLANTA] — Dos tipos de fondos:

| Tipo | Definición | Reposición | Uso |
| :--- | :--- | :--- | :--- |
| **Cuota renovable** | Asignación mensual por rol | Se repone al inicio de cada mes | Operación normal (explorar, construir, auditar) |
| **Bolsa única** | Fondo de inversión para experimentos especiales | No se repone | Formación, recalibración, nuevas metodologías, CAPA extraordinario |

### 4.2 Presupuesto por fase y rol (M tokens)

[DECISIÓN DE PLANTA] — Proyección base, ajustable por Operador. [HIPÓTESIS] hasta validación con datos reales.

| Fase | Duración | Explorador | Constructor | Red Team | Oráculo/Archivero | Operador | **Total** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1 (MVP)** | 2 meses | 4M (20%) | 8M (40%) | 6M (30%) | 1M (5%) | 1M (5%) | **20M** |
| **2 (Optimización)** | 2 meses | 3M (20%) | 6M (40%) | 4.5M (30%) | 0.75M (5%) | 0.75M (5%) | **15M** |
| **3 (Madurez)** | 4 meses | 8M (20%) | 16M (40%) | 12M (30%) | 2M (5%) | 2M (5%) | **40M** |

**Justificación de la distribución:**
- Constructor 40%: produce el artefacto central (código DUT).
- Red Team 30%: control de calidad; sin auditoría no hay promoción.
- Explorador 20%: genera hipótesis; es input del Constructor.
- Oráculo/Archivero 5%: deterministas, solo gastan en inferencia para validación.
- Operador 5%: revisión de informes y decisiones.

**Bolsa única:** 5M tokens por fase, liberada solo con aprobación explícita del Operador.

### 4.3 Proyección de rendimiento (por Mtoken)

[DECISIÓN DE PLANTA] — Basada en umbrales de referencia de v2.8 §B.17. [HIPÓTESIS] hasta instrumentación.

| Fase | Iteraciones promovidas / Mtoken | ΔMétrica / Mtoken | Costo / hipótesis válida | Tasa rechazos explicados |
| :--- | :--- | :--- | :--- | :--- |
| 1 (MVP) | 0.5 | 0.1 | 2M | < 50% |
| 2 (Optimización) | 2.0 | 0.5 | 500K | 80% |
| 3 (Madurez) | 5.0 | 1.0 | 200K | 100% |

**Escenarios (Fase 1):**

| Escenario | Iteraciones/Mtoken | Costo/hipótesis válida | Probabilidad estimada |
| :--- | :--- | :--- | :--- |
| Pesimista | 0.2 | 5M | 30% |
| Base | 0.5 | 2M | 50% |
| Optimista | 1.0 | 1M | 20% |

### 4.4 Fórmula de productividad válida

[DECISIÓN DE PLANTA] — **Prohibido sumar probabilidades DSR.** La productividad se mide con función indicadora sobre umbral:

\[
\text{Productividad}_{\text{rol}} = \frac{\sum_{i=1}^{N} \mathbb{I}(\text{artefacto}_i \text{ supera umbral de calidad})}{\text{tokens}_{\text{gastados}} / 10^6}
\]

Donde:
- \(\mathbb{I}(\cdot)\) = 1 si el artefacto pasa el gate de calidad definido en §3, 0 si no.
- N = número de artefactos evaluados en el período.
- Umbral de calidad = específico por tipo de artefacto (schema válido, tests pasan, defectos detectados, etc.).

**Regla de comparación entre generaciones de planta:**
- Para cada problema de la Benchmark Suite Inmutable, ejecutar ambas plantas.
- Registrar \(\mathbb{I}(\text{problema}_i \text{ supera umbral})\).
- Comparar proporciones con test exacto de Fisher (no sumar DSR individuales).
- Nueva generación superior solo si: proporción ≥ 0.8 y mejora ≥ 0.2 con p < 0.05.

### 4.5 Compuertas de corte

[DECISIÓN DE PLANTA] — Activación automática por Archivero, decisión final del Operador:

| Disparador | Condición | Acción |
| :--- | :--- | :--- |
| **Agotamiento de cuota** | Rol gasta > 80% de cuota mensual sin artefacto válido | Pausa del rol + revisión de causa raíz |
| **Baja productividad** | < 1 artefacto válido / Mtoken durante 2 semanas consecutivas | Abrir CAPA + posible reentrenamiento |
| **Silencio operativo** | 0 eventos con evaluaciones_totales > 0 | Andon inmediato (cuello nº7) |
| **Fuga de presupuesto** | Gasto en líneas de bajo retorno > 50% en ≥ 2 líneas | Redistribución aprobada por Operador |
| **Rechazos inexplicados** | Tasa de rechazos explicados < 100% | Detener producción hasta causa raíz |

**Regla de inversión en capacidad** (de v2.8 §B.18): invertir X% de la cuota si:

\[
(1 + \text{Retorno}_{\text{estimado}}) \times (100 - X)\% > 100\%
\]

Donde \(\text{Retorno}_{\text{estimado}}\) se calcula con la fórmula de productividad de §4.4, no con proyecciones subjetivas.

---

## PENDIENTES PARA LA SIGUIENTE RONDA

| # | Pendiente | Tipo | Responsable |
| :--- | :--- | :--- | :--- |
| 1 | Validar presupuestos de §4.2 con datos reales de consumo de tokens | [PENDIENTE] | Operador |
| 2 | Definir umbrales numéricos de objetivos_operador.json (campos null) | [DECISIÓN DEL OPERADOR] | Operador |
| 3 | Calibrar instrumentos de evaluación del Gate F1→F2 con grupo de referencia | [PENDIENTE] | Arquitecto + Red Team |
| 4 | Instrumentar métrica de productividad por rol (fórmula §4.4) en Archivero | [PENDIENTE] | Constructor + Oráculo |
| 5 | Diseñar rúbrica de 20 criterios para examen del Explorador en Gate F2→F3 | [PENDIENTE] | Arquitecto |
| 6 | Establecer política de bolsa única: criterios de liberación y seguimiento | [DECISIÓN DEL OPERADOR] | Operador |
| 7 | Definir plan de formación para cubrir brechas de competencia detectadas en F0 | [PENDIENTE] | Arquitecto + Archivero |
| 8 | Validar bibliografía adversarial: confirmar que cada referencia está disponible y es aplicable | [PENDIENTE] | Arquitecto |

---

**FIN DE LA RONDA 01 — T3 ARQUITECTO DE COMPETENCIAS Y ECONOMÍA**