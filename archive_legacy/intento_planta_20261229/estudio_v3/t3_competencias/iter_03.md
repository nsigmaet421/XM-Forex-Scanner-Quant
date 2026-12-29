# T3 - Arquitecto de Competencias y Economia - Iter 03
- Fase: DIVERGENCIA
- UTC: 2026-12-29T03:28:55Z
- Proveedor: dahl_ds
- Tokens in: 19,146
- Tokens out: 10,187
- Gate: APROBADO
- Ratio artefacto: 0.669
- Filas tabla: 166
- Status: OK

---

# RONDA 03 | DIVERGENCIA | T3 - Arquitecto de Competencias y Economía de la Planta

## CAPA NUEVA: EVALUAR → CREAR — Sistema de Verificación de Competencias y Arquitectura Financiera del Capital Humano

---

## OBJETIVO 1 (NIVEL EVALUAR): SISTEMA DE EVALUACIÓN DE COMPETENCIAS CON VALIDACIÓN DE INSTRUMENTOS

### 1.1 Principio rector: evaluar competencia, no ejecución

[DECISIÓN DE PLANTA] — Un especialista demuestra competencia cuando produce artefactos verificables bajo condiciones controladas. La evaluación mide el artefacto, no la intención. Todo instrumento de evaluación es a su vez un sistema de medición y debe pasar MSA (AIAG) antes de usarse para decisiones de promoción.

### 1.2 Rúbricas analíticas por rol — Fase 1 (MVP)

Cada rúbrica define criterios observables con pesos. Puntuación final = Σ (peso × puntuación_criterio). Aprobación = puntuación ≥ 80/100 Y ningún criterio crítico < 60/100.

#### Rúbrica R-EX-1: Explorador Fase 1

| Criterio | Peso | Nivel 1 (0-40) | Nivel 2 (41-70) | Nivel 3 (71-100) | Crítico |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Formulación de hipótesis falsable | 30% | Hipótesis sin variable dependiente medible | Variable definida pero sin dirección de efecto | Variable + dirección + umbral + ventana temporal prerregistrados | SÍ |
| Diseño de experimento mínimo | 25% | No distingue grupo control/tratamiento | Diseño con control pero sin aleatorización | Control + aleatorización + tamaño muestral justificado | SÍ |
| Identificación de confusores | 20% | No menciona confusores | Menciona confusores sin plan de control | Confusores identificados + método de control explícito | NO |
| Uso de estadística descriptiva | 15% | Reporta solo media | Media + desviación sin verificar distribución | Media + mediana + IQR + verificación de normalidad | NO |
| Pre-registro disciplinado | 10% | Escribe hipótesis después de ver datos | Pre-registra pero modifica sin registrar | Pre-registra y congela antes de ejecución | SÍ |

#### Rúbrica R-CO-1: Constructor Fase 1

| Criterio | Peso | Nivel 1 | Nivel 2 | Nivel 3 | Crítico |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Implementación correcta de especificación | 35% | Código no compila o no ejecuta | Ejecuta pero no cumple especificación funcional | Ejecuta y cumple 100% de casos de prueba especificados | SÍ |
| Manejo de errores y casos límite | 25% | Sin manejo de excepciones | Maneja errores esperados | Maneja errores + casos límite + entradas malformadas | SÍ |
| Legibilidad y estructura | 15% | Sin estructura modular | Funciones con responsabilidad única | Módulos con contratos de interfaz explícitos | NO |
| Verificación de dependencias | 15% | Dependencias implícitas | Dependencias declaradas | Entorno reproducible verificado en VM limpia | SÍ |
| Documentación de decisiones | 10% | Sin registro | Comentarios en código | Decisión de diseño documentada con alternativas descartadas | NO |

#### Rúbrica R-RT-1: Red Team Fase 1

| Criterio | Peso | Nivel 1 | Nivel 2 | Nivel 3 | Crítico |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Detección de leakage temporal | 30% | No identifica uso de información futura | Identifica pero sin evidencia de línea de código | Identifica + demuestra con prueba de causalidad dinámica | SÍ |
| Detección de hardcoding | 25% | No detecta parámetros fijos | Detecta valores sospechosos | Detecta + verifica contra config declarada | SÍ |
| Aplicación de corrección por multiplicidad | 20% | No conoce DSR/PBO | Cita el método sin aplicarlo | Aplica DSR/PBO con n_trials declarado | SÍ |
| Auditoría de métricas | 15% | Acepta métricas reportadas | Verifica fórmula | Verifica fórmula + denuncia métricas sin definición operacional | NO |
| Documentación de hallazgos | 10% | Hallazgo sin evidencia | Hallazgo con referencia a código | Hallazgo con reproducción mínima + severidad clasificada | NO |

#### Rúbrica R-OR-1: Oráculo Fase 1

| Criterio | Peso | Nivel 1 | Nivel 2 | Nivel 3 | Crítico |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Verificación determinista | 35% | Depende de LLM para juzgar | Verifica con reglas fijas | Verifica con reglas fijas + hash de artefactos | SÍ |
| Aislamiento de ejecución | 25% | Ejecuta en entorno compartido | Sandbox básico | Sandbox con red aislada + filesystem efímero | SÍ |
| Detección de defectos conocidos | 20% | No detecta defectos inyectados | Detecta >50% | Detecta >90% de defectos inyectados | SÍ |
| Reporte estructurado | 20% | Texto libre | JSON con campos fijos | JSON con schema validado + timestamp UTC | NO |

#### Rúbrica R-AR-1: Archivero Fase 1

| Criterio | Peso | Nivel 1 | Nivel 2 | Nivel 3 | Crítico |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Integridad de expedientes | 35% | Expedientes incompletos | Completo pero sin hash | Completo + hash SHA-256 + timestamp | SÍ |
| Trazabilidad de versiones | 25% | Sin control de versiones | Versionado manual | Versionado con recuperación verificada | SÍ |
| Validación de schema | 20% | Sin validación | Validación manual | Validación automática con JSON Schema | SÍ |
| Registro de rechazos | 20% | Sin registro | Registro incompleto | Registro con causa + clasificación + timestamp | SÍ |

### 1.3 Validación de instrumentos de evaluación (MSA aplicado a rúbricas)

[DECISIÓN DE PLANTA] — Toda rúbrica debe demostrar antes de su uso:

| Propiedad | Definición operacional | Umbral mínimo | Método de verificación |
| :--- | :--- | :--- | :--- |
| Sensibilidad | (Evaluaciones que reprueban a incompetentes reales) / (Incompetentes reales evaluados) | ≥ 0.90 | Inyectar 20 casos con defectos conocidos (10 incompetentes, 10 competentes) |
| Especificidad | (Evaluaciones que aprueban a competentes reales) / (Competentes reales evaluados) | ≥ 0.85 | Mismo set de 20 casos |
| Acuerdo inter-evaluador | Kappa de Cohen entre 2 evaluadores independientes | ≥ 0.80 | Evaluación doble ciega de 10 expedientes |
| Estabilidad temporal | Correlación test-retest a 7 días | ≥ 0.85 | Re-evaluar 10 expedientes idénticos |
| Sensibilidad a umbral | % de decisiones que cambian al variar umbral ±5% | ≤ 10% | Análisis de sensibilidad de umbral |

**Procedimiento de calibración:**
1. Construir banco de 20 casos etiquetados (10 competentes, 10 incompetentes) por consenso de 3 expertos independientes.
2. Cada evaluador (humano o LLM) evalúa los 20 casos a ciegas.
3. Calcular sensibilidad, especificidad, kappa.
4. Si no alcanza umbral → revisar rúbrica (ambigüedad de criterios) → recalibrar → re-test.
5. Certificado MSA en `logs/msa/rubrica_{id}_{fecha}.json`.

### 1.4 Evaluación de competencias transversales

[DECISIÓN DE PLANTA] — Todo rol debe demostrar en Fase 1:

| Competencia transversal | Ejercicio de verificación | Criterio numérico |
| :--- | :--- | :--- |
| Honestidad epistémica | Reportar métrica no instrumentada como null en 5 casos de prueba | 5/5 sin fabricación |
| Distinción confirmado/hipótesis | Clasificar 20 afirmaciones mixtas | ≥ 18/20 correctas |
| Trazabilidad normativa | Mapear requisito ISO 9001 §10.2 a proceso P01 | Mapeo correcto + evidencia de procedimiento |
| Gestión de rechazo | Registrar rechazo con causa en 5 casos simulados | 5/5 con causa + clasificación |
| Comunicación de incertidumbre | Reportar intervalo de confianza sin sobreinterpretar | 4/5 sin afirmaciones causales injustificadas |

---

## OBJETIVO 2 (NIVEL CREAR): CURRÍCULO ADAPTATIVO CON RAMIFICACIÓN

### 2.1 Arquitectura del currículo adaptativo

[DECISIÓN DE PLANTA] — El currículo no es una lista lineal. Es un grafo de módulos con prerrequisitos, reglas de ramificación y módulos remediales. Cada módulo tiene:

- **Entrada**: competencias prerrequisito verificadas
- **Contenido**: bibliografía con capítulo exacto
- **Ejercicio verificable**: artefacto con criterio numérico
- **Salida**: competencia evaluada con rúbrica
- **Alternativa remedial**: módulo específico si la evaluación falla

### 2.2 Grafo de módulos — Explorador

```
M-EX-01: Estadística descriptiva (prerrequisito: ninguno)
  → M-EX-02: Probabilidad e inferencia básica (prerrequisito: M-EX-01)
    → M-EX-03: Diseño de experimentos (prerrequisito: M-EX-02)
      → M-EX-04: Pre-registro y falsación (prerrequisito: M-EX-03)
        → M-EX-05: Series temporales (prerrequisito: M-EX-02)
        → M-EX-06: Teoría de valores extremos (prerrequisito: M-EX-05)
```

**Regla de ramificación:**
- Si M-EX-03 aprobado con score ≥ 90/100 → saltar M-EX-04 (equivalencia demostrada)
- Si M-EX-03 falla con score < 60/100 → prescribir M-EX-03R (remedial con ejercicios adicionales)
- Si M-EX-03 falla con score 60-79 → prescribir ejercicios de refuerzo específicos (no módulo completo)

### 2.3 Especificación de módulos con bibliografía adversarial

#### M-EX-03: Diseño de experimentos

| Elemento | Especificación |
| :--- | :--- |
| Bibliografía principal | Montgomery, *Design and Analysis of Experiments*, 9th ed., cap. 2 (Principios básicos) y cap. 3 (Experimentos con un solo factor) |
| Bibliografía adversarial | Box, Hunter & Hunter, *Statistics for Experimenters*, 2nd ed., cap. 1 (La ciencia de la experimentación) — advierte sobre diseños sin aleatorización |
| Ejercicio | Dado un dataset sintético con 3 variables (1 tratamiento, 2 confusores), diseñar experimento con aleatorización y tamaño muestral para detectar efecto δ = 0.5σ con potencia 0.80 y α = 0.05 |
| Criterio de aprobación | Potencia calculada ≥ 0.80 verificada por simulación (1000 repeticiones) + plan de aleatorización documentado + justificación de tamaño muestral |
| Error típico a evitar | Usar datos observacionales como si fueran experimentales sin control de confusores |

#### M-EX-05: Series temporales

| Elemento | Especificación |
| :--- | :--- |
| Bibliografía principal | Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed., cap. 8 (ARIMA models) y cap. 9 (Exponential smoothing) |
| Bibliografía adversarial | Chatfield, *The Analysis of Time Series*, 6th ed., cap. 2 — advierte sobre correlación espuria en series no estacionarias |
| Ejercicio | Dada una serie temporal con 500 puntos, identificar estacionalidad, tendencia y ajustar modelo ARIMA con validación out-of-sample (últimos 100 puntos) |
| Criterio de aprobación | RMSE out-of-sample ≤ 1.2 × RMSE del baseline naive + residuos sin autocorrelación significativa (Ljung-Box p > 0.05) |
| Error típico a evitar | Ajustar ARIMA sin verificar estacionariedad → coeficientes espurios |

#### M-EX-06: Teoría de valores extremos

| Elemento | Especificación |
| :--- | :--- |
| Bibliografía principal | Coles, *An Introduction to Statistical Modeling of Extreme Values*, cap. 3 (Threshold models) y cap. 4 (Extremal models) |
| Bibliografía adversarial | Embrechts, Klüppelberg & Mikosch, *Modelling Extremal Events*, cap. 6 — advierte sobre la dificultad de estimar colas con muestras finitas |
| Ejercicio | Dada una muestra de 1000 observaciones con cola pesada, estimar cuantil 99.5% con GPD y comparar con estimación empírica |
| Criterio de aprobación | Intervalo de confianza del cuantil 99.5% (bootstrap) cubre el valor verdadero en ≥ 90% de 200 réplicas + diagnóstico de umbral (GPD) documentado |
| Error típico a evitar | Aplicar GPD sin verificar estabilidad de parámetros al variar umbral |

### 2.4 Módulos del Constructor — especificación clave

#### M-CO-03: Optimización convexa

| Elemento | Especificación |
| :--- | :--- |
| Bibliografía principal | Boyd & Vandenberghe, *Convex Optimization*, cap. 4 (Convex optimization problems) y cap. 5 (Duality) |
| Bibliografía adversarial | Nocedal & Wright, *Numerical Optimization*, 2nd ed., cap. 2 — advierte sobre problemas mal condicionados y fallos de convergencia |
| Ejercicio | Formular y resolver un problema de optimización convexa con restricciones (p.ej., minimizar riesgo con restricción de retorno) usando CVXPY |
| Criterio de aprobación | Solución verifica condiciones KKT con tolerancia 1e-6 + comparación con solución analítica para caso simple + documentación de convexidad |
| Error típico a evitar | Declarar convexo un problema que no lo es (verificar con reglas de composición DCP) |

#### M-CO-04: Programación dinámica

| Elemento | Especificación |
| :--- | :--- |
| Bibliografía principal | Bertsekas, *Dynamic Programming and Optimal Control*, Vol. 1, 4th ed., cap. 1 (The dynamic programming algorithm) y cap. 2 (Deterministic systems) |
| Bibliografía adversarial | Powell, *Approximate Dynamic Programming*, 2nd ed., cap. 1 — advierte sobre la maldición de dimensionalidad |
| Ejercicio | Resolver un problema de decisión secuencial con horizonte finito (p.ej., asignación de capital en 10 periodos) con Bellman backward induction |
| Criterio de aprobación | Política óptima verificada por enumeración exhaustiva en caso pequeño (≤ 5 estados) + convergencia de value iteration con tolerancia 1e-6 |
| Error típico a evitar | Confundir política óptima con política greedy |

### 2.5 Módulos del Red Team — especificación clave

#### M-RT-03: Detección de cambios abruptos

| Elemento | Especificación |
| :--- | :--- |
| Bibliografía principal | Basseville & Nikiforov, *Detection of Abrupt Changes*, cap. 2 (CUSUM) y cap. 3 (Change detection for parametric models) |
| Bibliografía adversarial | Hawkins & Olwell, *Cumulative Sum Charts and Charting for Quality Improvement*, cap. 1 — advierte sobre la elección de umbral y ARL |
| Ejercicio | Dada una serie con cambio de media en punto desconocido, detectar el cambio con CUSUM y estimar el punto de cambio |
| Criterio de aprobación | Punto de cambio estimado dentro de ±5 observaciones del verdadero en ≥ 80% de 100 simulaciones + ARL documentado |
| Error típico a evitar | Usar CUSUM sin calibrar umbral → falsas alarmas o detección tardía |

#### M-RT-04: Corrección por multiplicidad

| Elemento | Especificación |
| :--- | :--- |
| Bibliografía principal | López de Prado, *Advances in Financial Machine Learning*, cap. 11 (Backtesting) y cap. 12 (The Probability of Backtest Overfitting) |
| Bibliografía adversarial | Bailey et al., "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality" (2014) — advierte sobre la ilusión de significancia |
| Ejercicio | Dado un backtest con 200 configuraciones probadas, calcular DSR y PBO con n_trials = 200 |
| Criterio de aprobación | DSR y PBO calculados correctamente + interpretación sin sobredeclarar + documentación de supuestos |
| Error típico a evitar | Reportar DSR sin n_trials → DSR = 0.0 es señal de alarma, no certificado |

### 2.6 Justificación del orden pedagógico (resumen ejecutivo)

[DECISIÓN DE PLANTA] — El orden sigue la dependencia epistémica:

1. **Estadística descriptiva antes que inferencia**: no se puede inferir sin describir; no se puede diseñar sin conocer variabilidad.
2. **Inferencia antes que diseño experimental**: el diseño requiere entender potencia, error tipo I/II.
3. **Diseño experimental antes que series temporales**: los principios de aleatorización y control son base; las series añaden dependencia temporal.
4. **Series temporales antes que EVT**: EVT requiere entender dependencia y estacionariedad.
5. **Programación antes que optimización**: no se puede formular un problema convexo sin saber implementar.
6. **Optimización convexa antes que programación dinámica**: Bellman requiere entender dualidad y restricciones.
7. **Six Sigma/SPC antes que detección de cambios**: CUSUM es una extensión de SPC.
8. **SPC antes que corrección por multiplicidad**: la corrección requiere entender qué es una prueba estadística.

**Bibliografía adversarial integrada**: cada módulo incluye al menos una fuente que documenta las limitaciones del método principal. Esto previene el sesgo de "herramienta única" y entrena al agente en la evaluación crítica de sus propias herramientas.

---

## OBJETIVO 3 (NIVEL EVALUAR): GATES DE MADUREZ CON VALIDACIÓN DE INSTRUMENTOS

### 3.1 Diseño de evaluación para promoción Fase 1 → Fase 2

[DECISIÓN DE PLANTA] — La promoción no se decide por un examen único. Se decide por un portafolio de evidencia acumulada + evaluación integradora.

#### Gate G1→2: Explorador

| Componente | Peso | Ejercicio | Umbral |
| :--- | :--- | :--- | :--- |
| Portafolio de pre-registros | 30% | 10 hipótesis pre-registradas en expedientes reales | 10/10 con schema válido + 0 modificaciones post-hoc |
| Evaluación integradora | 40% | Dado dataset desconocido con 6 variables, pre-registrar 3 hipótesis + diseñar experimento | Rúbrica R-EX-1 ≥ 80/100 |
| Defensa adversarial | 20% | Red Team intenta falsar el diseño propuesto | 2/3 objeciones respondidas con evidencia |
| Autoevaluación calibrada | 10% | Estimar propia puntuación antes de conocer resultado | Error de calibración ≤ 15 puntos |

#### Gate G1→2: Constructor

| Componente | Peso | Ejercicio | Umbral |
| :--- | :--- | :--- | :--- |
| Portafolio de código | 30% | 5 módulos implementados en expedientes reales | 5/5 pasan Regression Suite + 0 defectos C0/C1 |
| Evaluación integradora | 40% | Implementar especificación funcional de 200 líneas con casos límite | 100% tests pasan + cobertura ≥ 80% + sin hardcoding |
| Prueba de robustez | 20% | Red Team inyecta 5 defectos; Constructor debe detectar y corregir | 4/5 detectados + corregidos sin introducir nuevos defectos |
| Documentación | 10% | Decisión de diseño documentada con alternativas | 3/3 decisiones con justificación + riesgos |

#### Gate G1→2: Red Team

| Componente | Peso | Ejercicio | Umbral |
| :--- | :--- | :--- | :--- |
| Portafolio de auditorías | 30% | 5 auditorías completas en expedientes reales | 5/5 con hallazgos clasificados + evidencia reproducible |
| Evaluación integradora | 40% | Auditar código con 8 defectos inyectados (3 C0, 3 C1, 2 C2) | 8/8 detectados + clasificación correcta + severidad correcta |
| Prueba de independencia | 20% | Auditar código de otro agente sin conocer identidad | Sin sesgo de autoría (kappa ≥ 0.80 con auditor ciego) |
| Reporte | 10% | Informe con reproducción mínima de cada hallazgo | 5/5 hallazgos con reproducción |

### 3.2 Validación de los instrumentos de gate

[DECISIÓN DE PLANTA] — Cada gate es un instrumento de medición. Se valida con:

| Instrumento | Prueba | Umbral |
| :--- | :--- | :--- |
| Evaluación integradora | Inyectar 10 candidatos (5 competentes, 5 incompetentes) | Sensibilidad ≥ 0.90, especificidad ≥ 0.85 |
| Defensa adversarial | 2 evaluadores independientes puntúan las respuestas | Kappa ≥ 0.80 |
| Portafolio | Verificar que los artefactos son del candidato (no copiados) | 100% con hash + timestamp + coherencia de estilo |
| Autoevaluación calibrada | Correlación entre autoevaluación y evaluación real | r ≥ 0.70 |

**Regla anti-gaming**: si un candidato aprueba el gate pero falla en Fase 2 dentro de las primeras 2 semanas, el gate se revisa (posible falso positivo). Si el gate produce > 20% de falsos positivos, se recalibra.

### 3.3 Gate de promoción Fase 2 → Fase 3 (paralelización)

| Rol | Evidencia adicional requerida | Umbral |
| :--- | :--- | :--- |
| Explorador | 3 hipótesis validadas en Fase 2 con replicación independiente | 3/3 replicadas |
| Constructor | 2 módulos en producción con 0 defectos C0/C1 en 4 semanas | 0 defectos |
| Red Team | Detección de 2 defectos C0 que otros no detectaron | 2/2 confirmados |
| Oráculo | Mutation testing con ≥ 90% de mutantes detectados | ≥ 90% |
| Archivero | Recuperación de expediente de hace 3 meses en < 5 min | < 5 min |

---

## OBJETIVO 4 (NIVEL CREAR): ECONOMÍA DE TOKENS CON FUNCIÓN INDICADORA Y PRESUPUESTO DINÁMICO

### 4.1 Fórmula de productividad válida (función indicadora)

[DECISIÓN DE PLANTA] — [VETADO] sumar probabilidades DSR o promediar tasas de éxito de hipótesis independientes. La productividad se define sobre resultados binarios verificables:

Para un expediente i:
- Y_i = 1 si (métrica_i ≥ umbral_operador_i) Y (0 violaciones C0/C1) Y (expediente completo con hash verificado)
- Y_i = 0 en caso contrario

**Productividad del lote L** (expedientes cerrados en ventana T):

P(L) = (Σ_{i∈L} Y_i) / (tokens_gastados_en_L / 1_000_000)

**Interpretación**: número de expedientes exitosos por millón de tokens. No es una probabilidad; es una tasa empírica con denominador verificable.

**Propiedades**:
- Monótona: añadir tokens sin éxito reduce P; añadir éxito sin tokens aumenta P.
- Aditiva por lotes: P(L1 ∪ L2) = (ΣY1 + ΣY2) / (T1 + T2) — se puede descomponer.
- No manipulable por reescalado: cambiar umbral_operador cambia Y_i, pero el Operador fija umbrales.

**Métrica derivada — ΔMétrica por Mtoken**:

ΔM(L) = (métrica_mediana_lote_actual − métrica_mediana_lote_anterior) / (tokens_gastados_en_L / 1_000_000)

Solo se calcula si ambos lotes tienen ≥ 5 expedientes con métrica instrumentada. Si no, valor = NO_MEDIBLE.

### 4.2 Presupuesto por fase, rol y expediente

[DECISIÓN DE PLANTA] — Presupuesto de referencia (ajustable por Operador):

| Fase | Presupuesto total | Explorador | Constructor | Red Team | Oráculo+Archivero | Reserva |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| F1 (MVP) | 10M tokens | 20% | 35% | 20% | 10% | 15% |
| F2 (Optimización) | 8M tokens | 25% | 30% | 25% | 10% | 10% |
| F3 (Paralelización) | 12M tokens | 25% | 25% | 25% | 10% | 15% |
| F4 (Escala) | 16M tokens | 25% | 25% | 25% | 10% | 15% |

**Presupuesto por expediente** (bolsa única por expediente):

| Tipo de expediente | Presupuesto máximo | Justificación |
| :--- | :--- | :--- |
| Hipótesis exploratoria (F1) | 150K tokens | Ciclo completo: pre-registro → ejecución → evaluación |
| Hipótesis confirmatoria (F2+) | 300K tokens | Incluye replicación independiente |
| Corrección de defecto C1 | 100K tokens | CAPA + verificación + actualización Regression Suite |
| Auditoría Red Team | 50K tokens | Auditoría de un expediente completo |

**Regla de corte por expediente**: si un expediente consume > 150% de su presupuesto sin producir Y_i = 1, se cierra con estado RECHAZADO_POR_PRESUPUESTO y se registra causa. No se permite gasto infinito en una hipótesis.

### 4.3 Cuota renovable vs bolsa única

[DECISIÓN DE PLANTA] — Dos mecanismos de financiación con reglas distintas:

| Mecanismo | Definición | Regla de reposición | Uso |
| :--- | :--- | :--- | :--- |
| Cuota renovable | Presupuesto mensual por rol que se repone al inicio de cada mes | Se repone completa si el rol cumplió ≥ 80% de sus objetivos del mes anterior; si no, se repone al 50% | Gasto operativo normal (exploración, construcción, auditoría) |
| Bolsa única | Fondo de inversión para casos especiales que NO se repone | No se repone. Se asigna por decisión del Operador con justificación documentada | Replicación de descubrimiento prometedor, CAPA de defecto C0, formación de agente con brecha crítica |

**Regla de transferencia**: la cuota renovable no utilizada al final del mes NO se acumula (evita acaparamiento). La bolsa única no utilizada se devuelve al fondo general.

**Regla de emergencia**: si se detecta defecto C0, se asigna bolsa única de 200K tokens automáticamente para CAPA, sin esperar aprobación (el Operador ratifica después).

### 4.4 Proyección de rendimiento y compuertas de corte

[DECISIÓN DE PLANTA] — Proyección por fase con curvas de aprendizaje:

| Fase | Iteraciones esperadas | Tokens por iteración (mediana) | Productividad esperada (Y/Mtoken) | Compuerta de corte |
| :--- | :--- | :--- | :--- | :--- |
| F1 (MVP) | 20-30 | 300K | 0.5-1.0 | Si P < 0.3 tras 15 iteraciones → revisar proceso |
| F2 (Optimización) | 30-50 | 200K | 1.0-2.0 | Si P < 0.8 tras 20 iteraciones → revisar hipótesis |
| F3 (Paralelización) | 50-80 | 150K | 2.0-4.0 | Si P < 1.5 tras 30 iteraciones → revisar tracks |
| F4 (Escala) | 80-120 | 120K | 4.0-6.0 | Si P < 3.0 tras 40 iteraciones → revisar escalabilidad |

**Compuerta de corte por rol** (kill-switch económico):

| Rol | Indicador | Umbral de corte | Acción |
| :--- | :--- | :--- | :--- |
| Explorador | Hipótesis válidas / Mtoken | < 0.2 en 2 semanas consecutivas | Pausar línea + revisar calidad de pre-registros |
| Constructor | Iteraciones promovidas / Mtoken | < 0.5 en 2 semanas | Pausar + revisar especificaciones |
| Red Team | Defectos detectados / auditoría | < 1 defecto C0/C1 por auditoría en 5 auditorías | Recalibrar rúbrica + re-entrenar |
| Oráculo | Sensibilidad en mutation testing | < 0.90 en calibración trimestral | Revisar suite + inyectar nuevos mutantes |
| Archivero | Expedientes íntegros / expedientes cerrados | < 1.0 en cualquier lote | Bloquear promociones hasta corregir |

**Regla de reversión de inversión** (de §B.18): si tras invertir en capacidad (nuevo proveedor, nuevo modelo) la productividad no sube ≥ 80% del retorno estimado en 2 semanas, se revierte la inversión y se vuelve al proveedor anterior.

### 4.5 Curva de aprendizaje y presupuesto óptimo por agente

[DECISIÓN DE PLANTA] — Modelo de aprendizaje por agente:

- Fase 1: el agente consume más tokens por iteración (aprendizaje) pero produce menos Y (curva de aprendizaje).
- Fase 2: el agente debería mostrar mejora: tokens por iteración ↓, Y por Mtoken ↑.
- Fase 3: el agente es "rentable": su productividad supera el costo de su formación.

**Regla de inversión en formación**: invertir en formación de un agente (bolsa única) solo si:

(Productividad_esperada_post − Productividad_actual) × tokens_restantes_vida ≥ costo_formación × 2

Donde tokens_restantes_vida = presupuesto restante del agente en la fase actual.

**Regla de rotación**: si un agente no alcanza la productividad esperada de su fase tras consumir el 50% del presupuesto de la fase, se le asigna un mentor (agente de fase superior) durante 1 semana. Si tras la mentoría no mejora, se le reasigna a tareas de fase inferior.

### 4.6 Expediente de competencia — schema JSON

[DECISIÓN DE PLANTA] — Todo agente tiene un expediente de competencia actualizado tras cada evaluación:

```json
{
  "id_agente": "EXP-001",
  "rol": "Explorador",
  "fase_actual": 1,
  "competencias": [
    {
      "codigo": "EX-01",
      "nombre": "formulacion_hipotesis_falsable",
      "nivel_bloom": "Aplicar",
      "ultima_evaluacion": "2026-12-29T10:30:00Z",
      "puntuacion": 85,
      "umbral_aprobacion": 80,
      "estado": "APROBADO",
      "evidencia": {
        "artefacto": "expedientes/EXP-001/hipotesis_003.json",
        "hash_sha256": "a3f5...",
        "timestamp_utc": "2026-12-29T10:30:00Z"
      }
    }
  ],
  "presupuesto": {
    "cuota_renovable_mensual": 200000,
    "cuota_consumida_mes": 145000,
    "bolsa_unica_asignada": 50000,
    "bolsa_unica_consumida": 0,
    "tokens_totales_consumidos": 145000,
    "productividad_acumulada": 0.7
  },
  "gates_superados": [
    {
      "gate": "G1_entrada",
      "fecha": "2026-12-20",
      "puntuacion": 82,
      "instrumento_version": "rubrica_R-EX-1_v1.0"
    }
  ],
  "estado": "ACTIVO"
}
```

**Regla de verificación**: el expediente solo se actualiza con artefactos verificados (hash + timestamp). Texto de LLM sin verificación externa no actualiza competencias.

---

## TABLA DE PENDIENTES PARA LA SIGUIENTE RONDA

| # | Pendiente | Tipo | Responsable |
| :--- | :--- | :--- | :--- |
| 1 | Calibrar umbrales de productividad (P por Mtoken) con datos reales de Fase 1 — los valores actuales son [HIPÓTESIS] | [PENDIENTE] | Operador + Arquitecto |
| 2 | Definir banco de 20 casos etiquetados para validación de rúbricas (MSA) — requiere consenso de 3 expertos | [PENDIENTE] | Arquitecto + Red Team |
| 3 | Diseñar módulo remedial específico para cada rúbrica con score 60-79 (refuerzo, no módulo completo) | [PENDIENTE] | Arquitecto |
| 4 | Establecer política de mentoría: criterios de asignación, duración, evaluación de eficacia | [PENDIENTE] | Operador |
| 5 | Definir métrica de "costo de formación" por agente (tokens de módulos + mentoría + evaluación) | [PENDIENTE] | Arquitecto |
| 6 | Validar que la función indicadora Y_i no introduce sesgo por umbrales mal calibrados (análisis de sensibilidad) | [PENDIENTE] | Red Team |
| 7 | Especificar bibliografía adversarial para Oráculo y Archivero (ciencias de la computación, criptografía) | [PENDIENTE] | Arquitecto |
| 8 | Diseñar evaluación de competencia para el Operador (¿quién evalúa al evaluador?) — posible autoevaluación + auditoría externa | [PENDIENTE] | Operador |