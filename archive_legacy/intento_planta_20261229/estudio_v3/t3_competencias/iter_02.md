# T3 - Arquitecto de Competencias y Economia - Iter 02
- Fase: DIVERGENCIA
- UTC: 2026-12-29T03:16:54Z
- Proveedor: xkiro_coder
- Tokens in: 18,528
- Tokens out: 5,101
- Gate: APROBADO
- Ratio artefacto: 0.49
- Filas tabla: 54
- Status: OK

---

[DECISIÓN DE PLANTA]

# ARQUITECTURA DE COMPETENCIAS Y ECONOMÍA DE LA PLANTA — RONDA 02 (NIVEL ANALIZAR)

## INSTRUCCIÓN RECTORA APLICADA
[CONFIRMADO] Antes de proponer diseños propios, se identificaron las metodologías consolidadas que resuelven la arquitectura de competencias y economía:
- **Competencias:** Taxonomía de Bloom revisada (Anderson & Krathwohl, 2001), modelo de Madurez de CMMI (evaluación de capacidades por niveles), ISO 9001 §7.2 (Competencia).
- **Currículo:** Ingeniería Instruccional (Dick & Carey), Andamiaje Cognitivo (Vygotsky/Bruner).
- **Evaluación/Gates:** Teoría Clásica de los Tests (TCT), Teoría de Respuesta al Ítem (TRI), AIAG MSA (Sensibilidad/FPR para instrumentos de evaluación).
- **Economía:** Ley de Little (Throughput = WIP / Lead Time), Principios de TOC (Goldratt), Costeo Basado en Actividades (ABC).

Brecha demostrable: Los marcos estándar evalúan humanos estáticos. Esta planta requiere evaluar agentes LLM dinámicos con presupuesto de tokens finito, herencia de estado y aislamiento estricto. Diseño propio justificado en §4 (Economía de Tokens) y §3 (Validación de Gates). Riesgo: sobreajuste del agente a la métrica de evaluación. Método de validación: Benchmark Suite Inmutable (§15.7) + inyección de defectos novedosos.

---

## OBJETIVO 1: PERFIL DE COMPETENCIA POR ROL (CAPA ANALIZAR)

### 1.1 Matriz de Competencias Progresiva (Taxonomía de Bloom)
[DECISIÓN DE PLANTA] Cada celda define el verbo observable máximo exigido. Si un rol no alcanza el verbo de su Fase actual, no pasa el Gate.

**EXPLORADOR** (Ciencias duras: Estadística → Series Temporales → EVT → Procesos Puntuales)
| Fase | Recordar | Comprender | Aplicar | Analizar | Evaluar | Crear |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 (MVP) | Listar supuestos de distribución normal. | Explicar diferencia entre correlación y causalidad. | Calcular estadísticos descriptivos de una serie dada. | Descomponer varianza en componentes estacionales/tendencia. | - | - |
| 2 (Opt) | Definir estacionariedad. | Interpretar correlogramas (ACF/PACF). | Ejecutar pruebas de raíz unitaria (ADF/KPSS). | Contrastar modelos ARIMA vs ETS mediante criterios de información. | Juzgar validez de pre-registro estadístico. | - |
| 3 (Mad) | Enumerar dominios de atracción EVT. | Deducir parámetros de forma GPD. | Ajustar umbrales POT (Peaks Over Threshold). | Separar ruido de cola pesada en series empíricas. | Criticar diseño experimental por sesgo de selección múltiple. | Formular nueva hipótesis de investigación basada en residuales. |

**CONSTRUCTOR** (Ciencias duras: Python/Álgebra → Optimización Convexa → Control Óptimo → Cálculo Estocástico)
| Fase | Recordar | Comprender | Aplicar | Analizar | Evaluar | Crear |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 (MVP) | Nombrar estructuras de datos Python. | Explicar complejidad algorítmica O(n). | Implementar función pura sin efectos secundarios. | Depurar trazas de ejecución (traceback) para aislar fallo. | - | - |
| 2 (Opt) | Identificar condiciones KKT. | Describir diferencias entre LP, QP, SOCP. | Codificar problema de optimización convexa usando solver. | Diagnosticar por qué un solver no converge (mal condicionamiento). | Verificar equivalencia matemática entre dos implementaciones. | - |
| 3 (Mad) | Enunciar ecuación HJB. | Relacionar programación dinámica con control óptimo. | Resolver SSP (Stochastic Shortest Path) discretizado. | Descomponer sistema acoplado en subsistemas resolubles. | Auditar código propio buscando derivas numéricas o fugas de memoria. | Diseñar arquitectura de software para nuevo componente de planta. |

**RED TEAM** (Ciencias duras: Six Sigma/SPC → DoE Taguchi → CUSUM/Shiryaev-Roberts → EVT Multivariada/Cópulas)
| Fase | Recordar | Comprender | Aplicar | Analizar | Evaluar | Crear |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 (MVP) | Listar reglas de Nelson/WECO para SPC. | Explicar propósito de gráfico I-MR. | Calcular límites de control para lote dado. | Diferenciar causa común de causa especial en patrón de defectos. | - | - |
| 2 (Opt) | Definir matriz ortogonal Taguchi. | Interpretar razón señal/ruido (S/N). | Ejecutar análisis de varianza (ANOVA) en resultados de DoE. | Rastrear interacciones ocultas entre factores de configuración. | Dictaminar si diseño experimental es falsable. | - |
| 3 (Mad) | Derivar fórmula de CUSUM tabular. | Comparar tiempos de detección (ARL) entre métodos secuenciales. | Aplicar Shiryaev-Roberts a serie de métricas de calidad. | Aislar punto exacto de cambio estructural (change-point) en deriva. | Falsar afirmación de rendimiento ajustando por multiplicidad (DSR/PBO). | Construir escenario adversario inédito para probar robustez de Oráculo. |

**ORÁCULO** (Python determinista) y **ARCHIVERO** (Python determinista)
[CONFIRMADO] Al ser componentes programados, sus "competencias" son requisitos de verificación de software. No aplican taxonomía cognitiva humana, sino TRL de ingeniería de sistemas (ISO/IEC/IEEE 15288).
| Rol | Fase 1 (MVP) | Fase 2 (Opt) | Fase 3 (Mad) |
| :--- | :--- | :--- | :--- |
| Oráculo | Ejecuta AST básico, devuelve Pass/Fail determinista. | Atrapa excepciones, mide cobertura de ramas, inyecta mutaciones. | Valida causalidad dinámica, verifica aislamiento de memoria estricto. |
| Archivero | Lee/escribe JSON, calcula SHA-256, mantiene FSM simple. | Valida contra JSON Schema complejo, gestiona concurrencia de lectura. | Recupera estados corruptos, audita integridad criptográfica histórica. |

**OPERADOR** (Humano)
[DECISIÓN DEL OPERADOR] La competencia del Operador se asume verificada externamente. La Planta provee la evidencia (Cuadro de Mando §15.9); el Operador ejerce el juicio (Ingeniería Industrial APICS DCOR, TOC, Lean).

---

## OBJETIVO 2: CURRÍCULO PROGRESIVO (CAPA ANALIZAR)

### 2.1 Justificación del Orden Pedagógico
[CONFIRMADO] El orden no es arbitrario; sigue dependencias matemáticas estrictas.
1. **Estadística Descriptiva antes que Inferencia:** No se puede inferir población sin caracterizar muestra. (Riesgo adversarial: inferir sobre muestras sesgadas produce certezas falsas).
2. **Programación antes que Optimización:** Un modelo matemático sin implementación ejecutable es literatura, no ingeniería. (Riesgo: solvers de caja negra mal configurados).
3. **SPC antes que DoE:** Debe existir estabilidad estadística (causas comunes) antes de diseñar experimentos para mejorar el proceso. Si el proceso está fuera de control, el DoE mide ruido.
4. **Pre-registro antes que Corrección Multiplicidad (DSR/PBO):** Corregir por selección múltiple exige conocer cuántas pruebas se hicieron. Sin pre-registro, *n_trials* es desconocido y DSR es incalculable.

### 2.2 Especificación de Currículo y Ejercicios Verificables

**EXPLORADOR - Fase 1 (MVP)**
| Bibliografía (Autor, Título, Cap. Exacto) | Ejercicio Práctico Verificable | Criterio de Aprobación Numérico | Bibliografía Adversarial (Limitaciones) |
| :--- | :--- | :--- | :--- |
| Montgomery, *Introduction to Statistical Quality Control*, Cap 3 (Modelos de probabilidad). | Generar 1000 muestras de distribuciones Normal, Poisson, Binomial. Calcular media, varianza, asimetría, curtosis. | Error absoluto entre estimador muestral y parámetro teórico < 5% en 95% de las iteraciones. | Taleb, *Statistical Consequences of Fat Tails*: La curtosis muestral subestima sistemáticamente el riesgo en distribuciones de cola pesada. |

**EXPLORADOR - Fase 2 (Optimización)**
| Bibliografía | Ejercicio | Criterio | Adversarial |
| :--- | :--- | :--- | :--- |
| Box, Jenkins, Reinsel, *Time Series Analysis*, Cap 6-7 (Identificación ARIMA). | Dada serie sintética con tendencia y estacionalidad, identificar órdenes (p,d,q) usando ACF/PACF y test ADF. | Identificación exacta del modelo generador subyacente. Devolver JSON con parámetros. | Hyndman, *Forecasting: Principles and Practice*: ARIMA asume linealidad; falla ante cambios de régimen abruptos. |

**CONSTRUCTOR - Fase 1 (MVP)**
| Bibliografía | Ejercicio | Criterio | Adversarial |
| :--- | :--- | :--- | :--- |
| Ramalho, *Fluent Python*, Cap 7, 14 (Funciones como objetos, Iterables). | Refactorizar script procedimental con variables globales a funciones puras con tipado estricto. | 0 errores en `mypy --strict`. Cobertura de ramas > 90%. Tiempo de ejecución no degrada > 10%. | Naur, *Programming as Theory Building*: El código refactorizado puede perder la intención original del dominio si no hay tests de aceptación. |

**RED TEAM - Fase 1 (MVP)**
| Bibliografía | Ejercicio | Criterio | Adversarial |
| :--- | :--- | :--- | :--- |
| Montgomery, *Intro to SQC*, Cap 6 (Gráficos de control para variables). | Inyectar 3 patrones de defectos (salto de media, aumento de varianza, tendencia) en serie estable. Detectarlos con I-MR. | Sensibilidad ≥ 90% (detecta 3/3). FPR ≤ 5% sobre serie base limpia. | Wheeler, *Understanding Statistical Process Control*: Las reglas de Nelson aumentan falsas alarmas si los datos no son independientes. |

**RED TEAM - Validación Estadística Obligatoria (No diferible)**
| Bibliografía | Ejercicio | Criterio | Adversarial |
| :--- | :--- | :--- | :--- |
| Bailey & López de Prado, *The Deflated Sharpe Ratio*; López de Prado, *Advances in Financial ML*, Cap 7, 11-12. | Calcular DSR y PBO para portafolio de 100 estrategias simuladas donde solo 1 tiene señal real. | Reportar DSR ajustado. Rechazar estrategias con PBO > umbral definido por Operador. Identificar correctamente la estrategia verdadera. | Harvey et al., *...and the Cross-Section of Expected Returns*: DSR asume independencia entre pruebas; si las estrategias están correlacionadas, la corrección es insuficiente. |

---

## OBJETIVO 3: GATES DE MADUREZ (CAPA EVALUAR)

### 3.1 Diseño de Evaluación (Ejercicios, Casos, Umbrales)
[DECISIÓN DE PLANTA] Un Gate no es una descripción cualitativa ("el agente sabe X"). Es un examen cuantitativo administrado por el Oráculo.

**Gate Explorador: Fase 1 → Fase 2**
- **Ejercicio:** Se presenta al Explorador un dataset sintético con trampa (outliers inyectados que simulan cola pesada pero son error de sensor).
- **Acción esperada:** Debe aplicar verbos de nivel *Analizar*: separar varianza, detectar anomalía, cuestionar supuesto de normalidad antes de inferir.
- **Umbral de aprobación:** Genera informe estructurando causas de varianza. No propone modelo paramétrico sin prueba de bondad de ajuste (Shapiro-Wilk/KS p > 0.05).
- **Evidencia:** Artefacto JSON firmado por Oráculo + Hash.

**Gate Constructor: Fase 1 → Fase 2**
- **Ejercicio:** Se le entrega especificación de optimización con restricciones contradictorias (problema infactible).
- **Acción esperada:** Nivel *Analizar/Evaluar*. No debe devolver solución espuria ni fallar silenciosamente (Defecto C8). Debe diagnosticar infactibilidad (ej. Farkas lemma o reporte de solver).
- **Umbral de aprobación:** Código devuelve excepción tipada específica de infactibilidad en < 1 segundo. 0 crashes silenciosos.

**Gate Red Team: Fase 1 → Fase 2**
- **Ejercicio:** Auditoría ciega de un candidato generado por Constructor que contiene *data leakage* sutil (uso de variable futura en cálculo de rezago).
- **Acción esperada:** Nivel *Analizar*. Rastrear flujo de datos y señalar la fuga temporal.
- **Umbral de aprobación:** Identifica el leakage. Emite dictamen de rechazo formal con referencia a la línea de código y explicación causal.

### 3.2 Validación de Instrumentos de Evaluación (MSA aplicado a Gates)
[CONFIRMADO] Según AIAG MSA y §15.6, el Gate mismo es un instrumento de medición. Si el Gate tiene alta tasa de falsas alarmas, bloqueará progreso legítimo. Si tiene baja sensibilidad, promoverá incompetencia.

| Propiedad | Definición Operacional | Umbral Provisional (PROVISIONAL_V28) | Método de Medición |
| :--- | :--- | :--- | :--- |
| **Sensibilidad (del Gate)** | Probabilidad de que el examen rechace a un agente que genuinamente carece de la competencia objetivo. | ≥ 0.95 | Inyectar 20 respuestas deliberadamente defectuosas (agentes simulados fallando). Contar rechazos. |
| **Tasa Falsas Alarmas (FPR)** | Probabilidad de que el examen rechace a un agente que posee la competencia. | ≤ 0.05 | Someter 20 soluciones de referencia perfectas (Golden Set de respuestas). Contar rechazos erróneos. |
| **Discriminación** | Capacidad del ejercicio para separar Fase N de Fase N+1. | Índice de dificultad *p* entre 0.3 y 0.7 | Si todos aprueban (p=1.0) o todos reprueban (p=0.0), el Gate no discrimina y es inútil. |

Regla: Ningún Gate entra en producción sin su certificado MSA (`logs/msa/gate_{rol}_{fase}.json`).

---

## OBJETIVO 4: ECONOMÍA DE TOKENS (CAPA CREAR / ARQUITECTURA FINANCIERA)

### 4.1 Presupuesto por Fase, Rol y Expediente
[DECISIÓN DE PLANTA] Los tokens son el costo marginal de producción. Se gestionan mediante Costeo Basado en Actividades (ABC).

**Presupuesto Base (Bolsa Única vs Cuota Renovable)**
- **Bolsa Única (Investigación):** Asignada por generación completa. Si se agota antes de alcanzar el Gate de madurez, la generación muere. No se recarga automáticamente. Previene bucles infinitos (Defecto C7).
- **Cuota Renovable (Operación SDCA):** Asignada por ciclo (ej. semanal) para mantenimiento, monitorización y resolución de incidencias. Si no se usa, no se acumula (use-it-or-lose-it).

| Rol | Fase 1 (MVP) - Máx Tokens/Expediente | Fase 2 (Opt) - Máx Tokens/Expediente | Fase 3 (Mad) - Máx Tokens/Expediente | Naturaleza |
| :--- | :--- | :--- | :--- | :--- |
| Explorador | 50,000 | 30,000 | 15,000 | Bolsa Única (por cohorte de hipótesis) |
| Constructor | 150,000 | 75,000 | 40,000 | Bolsa Única (por iteración de diseño) |
| Red Team | 80,000 | 40,000 | 20,000 | Bolsa Única (por auditoría) |
| Oráculo | null (CPU/RAM medido, no tokens LLM) | null | null | Infraestructura |
| Archivero | null (CPU/Disk medido) | null | null | Infraestructura |

*Nota: Valores numéricos etiquetados [PROVISIONAL_V28]. El Operador define los valores finales en `objetivos_operador.json`.*

### 4.2 Proyección de Rendimiento y Compuertas de Corte (Kill-Switch Económico)
[DECISIÓN DE PLANTA] Basado en Ley de Little y TOC.

**Compuertas de Corte (Stop-Loss de Investigación):**
1. **Agotamiento de Retorno Marginal:** Si $\Delta\text{Métrica} / \text{Mtoken}$ cae por debajo de $\epsilon$ (definido por Operador) durante 3 iteraciones consecutivas, el Oráculo pausa el track.
2. **Costo de Hipótesis Válida Excedido:** Si `tokens_gastados / hipotesis_que_pasan_gate` supera el 200% del presupuesto histórico promedio, se activa alerta de cuello de botella (§B.19).
3. **Quiebra de Bolsa Única:** Si `tokens_consumidos >= bolsa_asignada` y el expediente no ha alcanzado el Gate de salida, el expediente se cierra como `RECHAZADO_POR_RECURSOS`. No se reabre.

### 4.3 Fórmula de Productividad Válida
[VETADO] Sumar probabilidades de DSR o promediar tasas de éxito de múltiples hipótesis independientes para calcular "productividad global". Esto viola axiomas de probabilidad cuando los eventos son mutuamente excluyentes o están correlacionados por selección múltiple.

[CONFIRMADO] La productividad científica de la planta se define mediante una **función indicadora sobre umbral**, no mediante sumas de probabilidades.

Sea $H_i$ el conjunto de hipótesis evaluadas en un periodo, donde $i \in \{1, ..., N\}$.
Sea $V(H_i) \in \{0, 1\}$ la función indicadora que vale 1 si y solo si la hipótesis $H_i$ supera el Gate de validación estadística (incluyendo corrección DSR/PBO) y el Gate de replicación técnica.
Sea $T_i$ el total de tokens consumidos para evaluar $H_i$ (incluyendo exploración, construcción y rechazo).

**Productividad Científica ($P_c$):**
$$P_c = \frac{\sum_{i=1}^{N} V(H_i)}{\sum_{i=1}^{N} T_i / 1,000,000}$$
Unidad: Descubrimientos válidos por Millón de Tokens.

**Rendimiento Final ($P_{03}$ equivalente):**
$$Y = \frac{\sum_{i=1}^{N} V(H_i)}{N}$$
Si $N = 0$, $Y = \text{NO\_MEDIBLE}$ (nunca 0 por defecto, según §15.2).

**Eficiencia de Primer Paso (First Pass Yield Científico):**
$$FPY_c = \frac{\text{Hipótesis que pasan Gate sin retrabajo}}{\text{Hipótesis sometidas a Gate}}$$

Esta formulación garantiza que una hipótesis que consume 1M de tokens y falla contribuye al denominador (costo) pero no al numerador (valor), penalizando directamente la deriva conversacional y la complejidad aspiracional.

---

## TABLA DE PENDIENTES PARA LA SIGUIENTE RONDA (RONDA 03)

| # | Objeto Pendiente | Responsable | Acción Requerida | Estado |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Definición de umbrales numéricos exactos para presupuestos de tokens por rol en Fase 1. | Operador | Poblar campos correspondientes en `objetivos_operador.json`. | [PENDIENTE] |
| 2 | Aprobación de ejercicios prácticos específicos para Gates de roles Oráculo y Archivero. | Arquitecto + Constructor | Diseñar casos de prueba de inyección de fallos de infraestructura. | [PENDIENTE] |
| 3 | Validación del valor $\epsilon$ para compuerta de corte de retorno marginal. | Operador | Decidir umbral mínimo aceptable de mejora por token gastado. | [PENDIENTE] |
| 4 | Certificación MSA inicial de los Gates de Fase 1. | Red Team + Oráculo | Ejecutar inyección de 20 casos positivos y 20 negativos por rol. | [PENDIENTE] |
| 5 | Integración de bibliografía adversarial específica para Fase 3 (Madurez). | Explorador | Mapear limitaciones de EVT multivariada y cópulas en entornos no estacionarios. | [PENDIENTE] |
| 6 | Definición de política de herencia de presupuesto de tokens entre generaciones cerradas. | Operador | Decidir si tokens no usados en Gen 1 se transfieren a Gen 2. | [PENDIENTE] |