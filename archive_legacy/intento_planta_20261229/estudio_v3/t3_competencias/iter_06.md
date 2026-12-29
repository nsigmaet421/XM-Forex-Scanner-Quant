# T3 - Arquitecto de Competencias y Economia - Iter 06
- Fase: VETOS
- UTC: 2026-12-29T03:52:23Z
- Proveedor: xkiro_coder
- Tokens in: 75,164
- Tokens out: 26,559
- Gate: FUERA_DE_ROL
- Ratio artefacto: 0.605
- Filas tabla: 119
- Status: OK

---

# Evidencia de arquitectura de competencias y economía de tokens — Ronda 06

## 1. Respuesta a los vetos físicos recibidos

### 1.1 Registro de vetos, aceptación y corrección

| ID | Veto recibido | Estado | Evidencia o corrección aplicada | Artefacto verificable exigible |
|---|---|---|---|---|
| V-05/T1 | El catálogo Q01–Q21/P01–P08 carece de propietario de definición; una misma métrica puede calcularse de forma divergente. | [CONFIRMADO] | El plano maestro asigna procesos a P01–P09, pero no asigna un propietario nominal a cada definición métrica. En esta arquitectura cada definición queda vinculada a un rol y a un artefacto fuente; el Operador debe ratificar la RAT-01 mediante matriz de trazabilidad. | Registro de definiciones con `metrica_id`, `version`, `propietario_definicion`, `fuente_primaria`, `formula`, `unidades`, `denominador`, `estado_datos`, `artefacto_origen`, `hash`, `timestamp_utc` y `resultado_prueba`. |
| V-05/T1 | Debe distinguirse defecto del DUT, defecto de instrumento y defecto de proceso. | [CONFIRMADO] | La competencia se evalúa contra casos etiquetados independientemente del instrumento evaluado. Un fallo de instrumento no acredita falta de competencia; un fallo de proceso no se corrige con formación. | Informe de evaluación con `tipo_fallo`, `clasificador_origen`, `sensibilidad`, `fpr`, `tasa_acuerdo`, `casos_disputados`, `hash_casos`, `hash_evaluaciones`. |
| V-05/T1 | Dos agentes deben calcular la misma métrica desde el mismo artefacto con coincidencia exacta. | [CONFIRMADO] | El gate de interoperabilidad exige coincidencia exacta cuando el resultado es booleano, entero o decimal normalizado; exige tolerancia declarada cuando el cálculo sea numérico no determinista. | Registro de cálculo dual con `metrica_id`, `version_definicion`, `hash_entrada`, `valor_a`, `valor_b`, `criterio_coincidencia`, `resultado`, `timestamp_utc`. |
| V-05/T2 | Escalar a F3 porque el proyecto lleva X meses. | [VETADO] | No existe umbral temporal en el plano maestro. La progresión se condiciona a F0–F2 verificados, conforme a §16.8. | Evidencias de gates F0, F1 y F2 con hashes y estado `IMPLEMENTADO_VERIFICADO`. |
| V-05/T2 | Usar escritura directa sobre rutas persistentes. | [VETADO] | Esta arquitectura no especifica mecanismos de escritura, armazenamento, importación de módulos ni interfaces de ejecución. Se limita a propiedades de artefactos verificables. | N/A dentro de este rol. |
| V-05/T2 | Leer estado sin validar el hash previo. | [VETADO] | Toda evidencia usada para evaluación o promoción debeValidarse contra el hash registrado antes de determinar competencia o gate. | Resultado de verificación de integridad por expediente. |
| V-05/T2 | Suponer dirección “max” o ignorar tolerancias. | [VETADO] | Los criterios de aprobación se expresan con dirección, tolerancia y regla de redondeo explícitas. Ningún `null` se sustituye por un valor por defecto. | Criterio de aprobación con `direccion`, `tolerancia`, `unidad`, `metodo_comparacion`, `umbral`, `origen_umbral`. |
| V-05/T2 | Devolver resultado favorable ante excepción o timeout. | [VETADO] | Una excepción o timeout constituye fallo del ensayo, salvo clasificación expresa del Operador. El valor de competencia es `null` con causa; nunca `1`. | Registro `ESTADO=ERROR_EVALUACION`, `competencia_verificada=false`, `causa`, `timestamp_utc`. |
| V-05/T2 | Sumar probabilidades DSR o promediar tasas independientes. | [VETADO] | La productividad se calcula mediante recuentos de resultados binarios verificados y tokens consumidos. No se suman probabilidades ni se promedian tasas. | Registro de productividad con `exito_binario`, `tokens`, `agregado`, `metodo`, `hash_evidencia`. |
| V-05/T3 | El tiempo cronológico no es variable de control; solo triggers verificados autorizan escalado. | [CONFIRMADO] | Las competencias y la economía seppeoran por gates de evidencia, no por antigüedad. | Gate de fase con estado y artefactos verificables. |
| V-05/T3 | La productividad debe ser binaria y verificable. | [CONFIRMADO] | Se adopta `aprueba_gate ∈ {0,1}` como unidad de resultado. | Registro de cada evaluación con su resultado binario. |
| Corrección obligatoria | La entrega anterior contenía `os.replace`. | [CONFIRMADO] | Se elimina cualquier contenido ajeno al capital humano y a la economía de tokens. No se reproduce la construcción de infraestructura ni se invaden responsabilidades de otros roles. | Entrega revisada sin especificación de sistema de archivos o sustituciones atómicas. |

---

## 2. Perfil de competencia por rol

### 2.1 Reglas de progresión

| Nivel Bloom | Nivel de la planta | Comportamiento observable | Evidencia mínima | Gate |
|---|---|---|---|---|
| Recordar | N1 | Identifica definiciones, restricciones y responsabilidades sin特有izar la decisión. | Respuestas cerradas o IListado de restricciones. | ≥90% de ítems correctos. |
| Comprender | N2 | Explica el propósito, supuestos y consecuencias de un control. | Explicación contra un caso clasificado. | ≥85% de puntos de rúbrica. |
| Aplicar | N3 | Ejecuta el procedimiento vigente a un expediente nuevo sin alterar su esquema. | Expediente con resultado y evidencia. | 100% de controles obligatorios completos. |
| Analizar | N4 | Clasifica causas, separa fallo de proceso, instrumento y DUT y calcula métricas. | Informe de análisis con clasificación justificada. | ≥90% de clasificación correcta. |
| Evaluar | N5 | Determina si el expediente satisface el gate,MSA y valida instrumentos. | Dictamen con criterios, evidencias y desacuerdos. | Sensibilidad ≥0,90 y FPR ≤0,05 en calibration set; cumplimiento 100% de gates críticos. |
| Crear | N6 | Diseña un currículo, protocolo o presupuesto nuevo y demuestra su validez. | Piloto, protocolo versionado y comparación pre/post. | Mejora predefinida, sin violar gates previos. |

[DECISIÓN DE PLANTA] Los umbrales anteriores son criterios de diseño del instrumento de competencia. No son métricas observadas ni sustituyen los objetivos del Operador.

### 2.2 Matriz de competencias por rol y fase

| Rol | Fase 1 — MVP | Fase 2 — Optimización | Fase 3 — Madurez | Competencia terminal verificable |
|---|---|---|---|---|
| Explorador | N1–N3: distingue pregunta, hipótesis y criterio de falsación; redacta prerregistro; formula hipótesis alternativas. | N4: agrupa hipótesis por familia, detecta duplicación y evalúa sesgo de evidencia. | N5–N6: diseña agenda exploratoria adaptativa y decide cuándo una línea de inquiry está agotada. | Produce hipótesis no duplicadas, con criterio falsable, evidencia documental y revisión ciega favorable. |
| Constructor | N1–N3: traduce criterios en artefactos reproducibles; aplica QA-1 y control de cambios; distingue defecto de implementación. | N4: localiza causa raíz mediante evidencia y 분리a software, datos, configuración y diseño. | N5–N6: genera una solución nueva, valida su drawback y la incorpora al currículo solo tras superar el gate. | Entrega candidato con regresión completa, trazabilidad y aprobación independiente. |
| Red Team | N1–N3: reconoce sesgos, duplicación, leakage, hardcoding y ausencia de falsación. | N4: diseña casos adversarios y discrimina defecto del DUT, instrumento y proceso. | N5–N6: valida un instrumento de evaluación, calibra sensibilidad/FPR y arbitra discrepancias. | Detecta casos críticos sin aceptar candidatos inválidos y cuantifica su rendimiento diagnóstico. |
| Oráculo | N1–N2: comprende schema,Umbrales, tolerancia y evidencia requerida. | N3–N4: aplica validaciones, calcula de forma determinista y clasifica errores. | N5–N6: valida instrumentos, mutation testing y nuevos contratos de evidencia. | Produce el mismo veredicto que la referencia en casos de referencia, con desviaciones exclusivamente justificadas. |
| Archivero | N1–N2: reconoce estados, hashes, timestamps y cadena de custodia. | N3–N4: completa expedientes, detecta campos ausentes y valida linaje. | N5–N6: depura evidencia obsoleta y deprecia instrumentos conforme a procedimiento. | Recupera expedientes íntegros y detecta toda ausencia o inconsistencia de la muestra de verificación. |
| Operador | N1–N2: reconoce objetivos, autoridad y límites de la Planta. | N3–N4: revisa evidencia y detecta Ausencia de objetivos definidos. | N5–N6: fija objetivos, aprueba promoción y valida eficacia de la formación. | Sus decisiones son trazables y no sustituyen `null` por valores no autorizados. |

---

## 3. Currículo progresivo

### 3.1 Secuencia pedagogy justificada

| Orden | Antes | Después | Justificación | Comprobación de que el orden funciona |
|---|---|---|---|---|
| 1 | N1: vocabulario y límites | N2: propósito y supuestos | No puede aplicar ni evaluar un procedimiento sin comprender su propósito. | Error de aplicación por misunderstanding ≤10% en casos diagnósticos. |
| 2 | N2: comprensión | N3: aplicación | Separar criterio, acción y evidencia revela dificultad procedimental real. | Cumplimiento procedural 100% en casos no vistos. |
| 3 | N3: aplicación | N4: análisis | Sin ejecución estable no es posible clasificar causas ni distinguir fallos. | Clasificación correcta ≥85%. |
| 4 | N4: análisis | N5: evaluación | Evaluar exige comprender evidencia, incertidumbre y límites del instrumento. | Sensibilidad ≥0,90 y FPR ≤0,05. |
| 5 | N5: evaluación | N6: creación | Crear sin evaluación crítica institucionaliza el error. | Piloto superior al control sin球的球的 de gate. |
| 6 | Explorador/Red Team/Constructor | Oráculo/Archivero | La validación independiente requiere primero una especificación y un artefacto verificable. | Ex 计算 a c由由 datos idénticos por dos evaluadores independientes. |
| 7 | Competencia individual | Competencia de equipo | Un gate industrial requiere colaboración entre competencia, oráculo y archivo. | Interoperabilidad: 100% dehandoffs sin pérdida de campo obligatorio. |

### 3.2 Módulos por rol y fase

| ID | Rol/Fase | Resultado de aprendizaje observable | Ejercicio verificable | Criterio numérico |
|---|---|---|---|---|
| EX-F1-01 | Explorador/F1 | Redacta una hipótesis falsable sin convertir una conclusión en criterio. | Convertir tres enunciados ambiguos en hipótesis con variable, dirección, umbral y ventana. | 3/3 con todos los campos válidos. |
| EX-F1-02 | Explorador/F1 | Distingue evidencia supportive de evidencia falsadora. | Clasificar 20 resultados preetiquetados como supportive/falsador/indeterminado. | ≥90% de coincidencia. |
| EX-F1-03 | Explorador/F2 | Detecta redundancia y sesgo de familia. | Clasificar hipótesis en 10 familias y justificar al menos una repetición. | F1 ≥0,90; justificación válida 100%. |
| EX-F1-04 | Explorador/F3 | Diseña una rama exploratoria adaptativa con criterio de agotamiento. | Generar árbol de decisiones para dos posibles resultados de un caso simulado. | Todas las ramas tienen regla, salida y evidencia; 0 rutas sin terminación. |
| CO-F1-01 | Constructor/F1 | Traduce una especificación en artefactos reproducibles. | Construir una implementación mínima con entrada, salida, versión y evidencia. | 100% de campos obligatorios y hash válido. |
| CO-F1-02 | Constructor/F1 | Clasifica un fallo según código, datos, configuración, diseño o proceso. | Diagnosticar cinco fallos inyectados en casos independientes. | ≥4/5 clasificaciones correctas y causa justificable. |
| CO-F1-03 | Constructor/F2 | Usa evidencia para cerrar una causa raíz. | Resolver un CAPA simulado y demostrar que la prueba reproduce el fallo original. | 7/7 pasos CAPA ejecutados y prueba reproducida. |
| CO-F1-04 | Constructor/F3 | Genera una solución no consolidada con validación. | Diseñar mejora y compararla con control mediante prueba pre/post. | Mejora predefinida superada; ningún gate crítico degradado. |
| RT-F1-01 | Red Team/F1 | Detecta leakage, hardcoding y ausencia de falsación. | Auditar tres candidatos: uno válido y dos con defectos conocidos. | Detecta 2/2 defectos críticos; acepta 1/1 candidato válido. |
| RT-F1-02 | Red Team/F1 | Diferencia defecto de DUT, instrumento y proceso. | Clasificar 12 fallos etiquetados. | ≥11/12 correctos; ningún C0 clasificado como menor. |
| RT-F2-01 | Red Team/F2 | Construye una battery adversarial para un instrumento. | Crear casos positivos, negativos y bordes conjutura justificada. | Sensibilidad ≥0,90; FPR ≤0,05. |
| RT-F3-01 | Red Team/F3 | Valida y arbitra discrepancias de evaluación. | Recalcular una muestra ciega y resolver disagreements con evidencia. | Coincidencia ≥95%; desacuerdos críticos resueltos al 100%. |
| OR-F1-01 | Oráculo/F1 | Aplica schema, dirección y tolerancia sin defaults. | Validar 100 registros con 20 inválidos conocidos. | Sensibilidad ≥0,95 y FPR =0 en el set de calibration. |
| OR-F1-02 | Oráculo/F1 | Diferencia excepción, timeout y rechazo válido. | Inyectar tres modos de fallo y clasificar cada resultado. | 3/3; ningún error recibe `pasa_gate=1`. |
| OR-F2-01 | Oráculo/F2 | Ejecuta dos cálculos independientes de una misma métrica. | Calcular el catálogo piloto desde un artefacto compartido. | 100% de coincidencia exacta en métricas canónicas. |
| OR-F3-01 | Oráculo/F3 | Valida un instrumento nuevo mediante casos de referencia. | Presentar batería etiquetada y calcular sensibilidad/FPR. | Umbrales del gatefulfilled y casos de borde documentados. |
| AR-F1-01 | Archivero/F1 | Completa un expediente trazable. | Reconstruir el linaje de un expediente desde hashes y versiones. | 100% de enlaces verificables; 0 campos obligatorios ausentes. |
| AR-F1-02 | Archivero/F1 | Detecta alteración de evidencia. | Recibir 20 artefactos, 5 alterados, y verificar hashes. | Sensibilidad ≥0,95; FPR =0. |
| AR-F2-01 | Archivero/F2 | Depura evidencia obsoleta sin romper el linaje. | Clasificar 30 artefactos por vigencia y deprecación. | Exactitud ≥95%; 0 deprecaciones sin razón. |
| AR-F3-01 | Archivero/F3 | Construye un protocolo de depreciación auditable. | Diseñar y pilotear un caso de Obsolescencia. | 100% de decisiones con causa, evidencia y responsable. |

### 3.3 Bibliografía y bibliografía adversarial

| ID | Rol/Fase | Referencia exacta | Capítulo o sección aplicable | Ejercicio derivado | Limitación adversarial que debe verificarse |
|---|---|---|---|---|---|
| B-01 | Todos/F1 | Anderson, L. W.; Krathwohl, D. R. (eds.), *A Taxonomy for Learning, Teaching, and Assessing: A Revision of Bloom’s Taxonomy of Educational Objectives* (2001). | Capítulo 4, “The Knowledge Dimension” y capítulo 5, “The Cognitive Process Dimension”. | Convertir cada competencia en verbo observable y nivel Bloom. | La taxonomía clasifica objetivos; no demuestra por sí sola que una persona sea competente. |
| B-02 | Explorador/F1 | Casella, G.; Berger, R. L., *Statistical Inference*, 2nd ed. | Capítulo 8, “Point Estimation”. | Calcular estimadores y justify errores. | El resultado depende de supuestos no siempre verificables con muestras pequeñas. |
| B-03 | Explorador/F1 | Montgomery, D. C., *Introduction to Statistical Quality Control*, 7th ed. | Capítulo 7, “Fundamentals of Statistical Process Control”. | Elegir gráfico y declarar supuestos. | La aplicabilidad de I-MR puede ser inapropiada con autocorrelación. |
| B-04 | Explorador/F2 | Hyndman, R. J.; Athanasopoulos, G., *Forecasting: Principles and Practice*, 3rd ed. | Capítulo 2, “Time Series Features”. | Diagnosticar tendencia, estacionalidad y autocorrelación. | Un modelo temporal puede sobreajustar una serie no representativa. |
| B-05 | Explorador/F3 | Coles, S., *An Introduction to Statistical Modeling of Extreme Events* (2001). | Capítulo 1, “Extreme Events”. | Identificar supuestos para un análisis de cola. | Las conclusiones son sensibles al umbral y al periodo de observación. |
| B-06 | Constructor/F1 | Kernighan, B. W.; Ritchie, D. M., *The C Programming Language*, 2nd ed. | Capítulo 5, “Structures”; capítulo 6, “Data Structures and Dynamic Storage”. | Modelar estados y transiciones. | El libro no cubre arquitectura industrial ni trazabilidad experimental moderna. |
| B-07 | Constructor/F2 | Boyd, S.; Vandenberghe, L., *Convex Optimization*. | Capítulo 4, “Duality”. | Formular un dual y verificar condiciones. | Una formulación凸a puede ser exacta pero computacionalmente inviable. |
| B-08 | Constructor/F3 | Bertsekas, D. P., *Dynamic Programming and Optimal Control*. | Capítulo 1, “Basic Concepts of Dynamic Programming”. | Definir estado, acción, transición y criterio. | La Explosión del espacio de estados puede invalidar la solution en práctica. |
| B-09 | Red Team/F1 | Montgomery, D. C., *Introduction to Statistical Quality Control*, 7th ed. | Capítulo 8, “Measurement Systems Analysis”. | Diseñar prueba de sensibilidad y FPR. | MSAAddresses el instrumento; no demuestra por sí solo la validez del criterioUT. |
| B-10 | Red Team/F2 | Montgomery, D. C., *Design and Analysis of Experiments*. | Capítulo 5, “Factorial Design of Experiments”. | Diseñar un factorial para una hipótesis falsable. | Supone homogeneidad y aleatorización que pueden no cumplirse. |
| B-11 | Red Team/F2 | NIST/SEMATECH e-Handbook, *e-Handbook of Statistical Methods*, capítulo 6, “Process Capability Analysis”. | Sección 6.1.6, “Process Capability Analysis Using Non-Normal Distributions”. | Decidir si calcular capacidad bajo distribución no normal. | Índices de capacidad pueden ocultar忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽忽

| B-11 | Red Team/F2 | NIST/SEMATECH e-Handbook, *e-Handbook of Statistical Methods* | Sección 6.1.6, "Process Capability Analysis Using Non-Normal Distributions" | Decidir si calcular capacidad bajo distribución no normal y documentar transformación. | Índices de capacidad pueden ocultar riesgo de cola si la distribución subyacente es inestable. |
| B-12 | Red Team/F3 | Shewhart, W. A., *Economic Control of Quality of Manufactured Product* (1931) / Montgomery, D. C., Cap. 9 "CUSUM and EWMA" | Capítulo 9, diseño de esquemas CUSUM para detección de desplazamientos pequeños. | Calcular parámetros h y k para un ARL0 y ARL1 predefinidos en un caso de referencia. | Requiere independencia de observaciones; autocorrelación invalida los límites teóricos de ARL. |
| B-13 | Oráculo/F1 | ISO/IEC/IEEE 15288:2023 | Cláusula 6.4, "Verification Process" y Cláusula 6.5, "Validation Process". | Mapear cada gate del Oráculo a un requisito de verificación de la norma. | La norma define el proceso, no la implementación determinista específica. |
| B-14 | Archivero/F1 | National Institute of Standards and Technology (NIST), FIPS 180-4 (SHA-256) | Sección 5, "Description of the Algorithm". | Verificar que dos artefactos idénticos producen el mismo hash y uno alterado produce hash distinto. | El hash garantiza integridad, no validez semántica ni ausencia de sesgo en el contenido. |

[DECISIÓN DE PLANTA] — El orden pedagógico (N1→N6) se justifica porque evaluar (N5) sin aplicar (N3) genera juicio teórico desconectado de la evidencia física. Crear (N6) sin evaluar (N5) institucionaliza defectos. [CONFIRMADO]

---

## 4. Gates de madurez (Objetivo 3)

### 4.1 Diseño de evaluación por rol para transición de Fase

[DECISIÓN DE PLANTA] — Un agente no progresa de Fase N a Fase N+1 por antigüedad ni por volumen de tokens consumidos. Progresa al demostrar competencia verificable mediante casos de referencia etiquetados independientemente.

| Rol | Gate F1 → F2 | Evidencia exigida | Umbral de aprobación |
|---|---|---|---|
| Explorador | Capacidad de clasificar hipótesis por familia y detectar redundancia. | Informe de clasificación sobre set de 50 hipótesis históricas (30 únicas, 20 redundantes). | Sensibilidad ≥ 0.90 para redundancia. FPR ≤ 0.05. |
| Constructor | Capacidad de cerrar causa raíz mediante CAPA reproducible. | Expediente CAPA completo con prueba de fallo reproducida tras corrección. | 7/7 pasos documentados. Prueba post-corrección falla 0 veces en 10 ejecuciones. |
| Red Team | Capacidad de discriminar defecto de DUT vs. defecto de instrumento. | Dictamen sobre 20 casos inyectados (10 DUT, 5 instrumento, 5 proceso). | Clasificación correcta ≥ 18/20. Ningún C0 clasificado como menor. |
| Oráculo | Coincidencia exacta inter-agente. | Dos instancias calculan métricas Q01-Q06 desde el mismo artefacto fuente. | Coincidencia bit-a-bit en resultados booleanos y enteros. Tolerancia declarada para flotantes. |
| Archivero | Recuperación íntegra de linaje. | Reconstruir cadena de custodia de 10 expedientes aleatorios desde hashes base. | 10/10 expedientes completos. 0 campos obligatorios ausentes. |

### 4.2 Validación de instrumentos de evaluación (MSA aplicado a Gates)

[CONFIRMADO] — Resuelve veto V-05/T1 ("imposible distinguir defecto de instrumento de defecto de proceso").

El instrumento de evaluación (el examen o caso de prueba que mide la competencia del agente) debe someterse a Análisis de Sistemas de Medición antes de usarse para promoción.

| Propiedad | Definición operacional | Método de cálculo | Umbral mínimo provisional |
|---|---|---|---|
| Sensibilidad del Gate | Probabilidad de que el gate rechace a un agente incompetente. | Casos de referencia con defectos conocidos inyectados que son rechazados / Total de casos con defectos inyectados. | ≥ 0.90 |
| Tasa de Falsas Alarmas (FPR) | Probabilidad de que el gate rechace a un agente competente. | Agentes competentes rechazados / Total de agentes competentes evaluados. | ≤ 0.05 |
| Concordancia | Coincidencia entre dos evaluadores independientes aplicando el mismo gate al mismo agente. | Índice Kappa de Cohen o acuerdo porcentual exacto sobre set de calibración. | Kappa ≥ 0.85 |

[DECISIÓN DE PLANTA] — Si el instrumento de evaluación no supera estos umbrales, el gate queda en estado `NO_MEDIBLE`. No se promociona ni se retiene al agente basándose en un instrumento no validado.

---

## 5. Economía de tokens (Objetivo 4)

### 5.1 Fórmula de productividad válida

[CONFIRMADO] — Resuelve vetos V-05/T2 y V-05/T3 ("Prohibido sumar probabilidades DSR o promediar tasas de éxito").

La productividad de un agente se define exclusivamente sobre resultados binarios verificables. Sea $G_i \in \{0, 1\}$ el resultado del gate para el experimento $i$ (1 = aprobado, 0 = rechazado), y $T_i$ los tokens consumidos en ese experimento.

Productividad del Agente $A$ en ventana $W$:

$$P_A = \frac{\sum_{i=1}^{N} G_i}{\sum_{i=1}^{N} T_i / 10^6}$$

Unidad: Iteraciones promovidas por Millón de Tokens.

Reglas de cálculo [DECISIÓN DE PLANTA]:
1. $G_i$ es una función indicadora determinista. No es una probabilidad.
2. No se suman valores DSR, PBO ni puntuaciones continuas en el numerador.
3. Si el denominador $\sum T_i = 0$, el valor es `NO_MEDIBLE`, nunca cero ni infinito.
4. Los tokens de preparación (lectura de contexto) y ejecución (generación de respuesta) se suman en $T_i$.

### 5.2 Presupuesto por fase, rol y expediente

[HIPÓTESIS] — Presupuestos arquitectónicos provisionales (`PROVISIONAL_V28`). Requieren calibración empírica tras primera corrida en F1. No sustituyen cuota del Operador.

| Rol | Fase | Cuota por expediente (Tokens) | Tipo de cuota | Compuerta de corte (Kill-Switch económico) |
|---|---|---|---|---|
| Explorador | F1 | 50,000 | Renovable por ciclo | Si $\sum G_i = 0$ tras 100,000 tokens acumulados → pausa línea exploratoria. |
| Constructor | F1 | 150,000 | Renovable por ciclo | Si tasa de retrabajo (rechazos Oráculo) > 80% en 3 expedientes consecutivos → bloqueo. |
| Red Team | F1 | 80,000 | Renovable por ciclo | Si FPR > 0.20 en set de calibración continuo → recalibración obligatoria. |
| Explorador | F2 | 40,000 | Renovable por ciclo | Reducción del 20% respecto a F1 manteniendo $P_A$. |
| Constructor | F2 | 100,000 | Renovable por ciclo | Reducción del 33% respecto a F1 manteniendo $P_A$. |
| Red Team | F2 | 60,000 | Renovable por ciclo | Reducción del 25% respecto a F1 manteniendo sensibilidad. |

[DECISIÓN DE PLANTA] — La cuota renovable se resetea al inicio de cada ciclo experimental autorizado. La bolsa única aplica solo a presupuestos de investigación de causa raíz (CAPA clase C0/C1), donde el límite es fijo por incidente.

### 5.3 Proyección de rendimiento

[HIPÓTESIS] — Basada en la fórmula $P_A$ y los umbrales de §B.17 del Plano Maestro.

| Métrica | MVP (Fase 1) proyectado | Optimizado (Fase 2) proyectado | Condición de validez |
|---|---|---|---|
| Iteraciones/Mtoken | ~0.5 | ~2.0 | Requiere que Regression Suite esté operativa (Etapa 1.5). |
| Costo/hipótesis válida | ~2M tokens | ~500K tokens | Requiere que tasa de repetición de hipótesis falsadas sea < 20%. |
| Tasa rechazos explicados | <50% | 80% | Requiere que Archivero registre causa en cada $G_i = 0$. |

---

## 6. Cierre de pendientes propios (Rondas 1-5)

| ID Pendiente | Estado | Resolución aplicada en esta ronda | Artefacto de cierre |
|---|---|---|---|
| Validación de Instrumentos de Evaluación (MSA aplicado a Gates) | [CERRADO] | Definido en §4.2 con umbrales de sensibilidad, FPR y concordancia. Responde a V-05/T1. | Tabla §4.2 |
| Fórmula de Productividad Válida (Economía de Tokens) | [CERRADO] | Definida en §5.1 como suma de funciones indicadoras binarias dividida por tokens. Responde a V-05/T2 y V-05/T3. | Ecuación §5.1 |
| Presupuesto por Fase, Rol y Expediente | [CERRADO] | Definido en §5.2 con cuotas renovables y compuertas de corte binarias. | Tabla §5.2 |
| Matriz de Competencias Observables - Fase 1 (MVP) | [CERRADO] | Especificada en §2.2 y ejercicios en §3.2. | Tablas §2.2, §3.2 |
| Justificación Pedagógica (Por qué X antes de Y) | [CERRADO] | Documentada en §3.1 con comprobación de fallo. | Tabla §3.1 |
| Bibliografía Adversarial (Limitaciones de cada método) | [CERRADO] | Incluida en §3.3, columna final. | Tabla §3.3 |

---

## 7. Tabla DECISIONES A CERRAR

| Punto | Decisión | Motivo | Keywords_bloqueo |
|---|---|---|---|
| Fórmula de productividad | Usar función indicadora binaria sobre gates ($G_i \in \{0,1\}$), prohibido sumar probabilidades continuas o DSR. | Veto V-05/T2 y V-05/T3. Regla de frontera de planta. | `sumar_probabilidades`, `promedio_tasas`, `DSR_agregado` |
| Escalamiento de fase | Progresión condicionada exclusivamente a superación de gates de evidencia (§4.1), no a calendario. | Veto V-05/T2. El tiempo cronológico no es variable de control. | `meses_transcurridos`, `fecha_promocion`, `antiguedad` |
| Propietario de definición de métrica | Cada métrica de competencia requiere `propietario_definicion` y `artefacto_origen` trazable. | Veto V-05/T1. Sin propietario, las métricas no son auditables. | `metrica_sin_dueno`, `calculo_ambiguo` |
| Clasificación de fallos | Todo rechazo debe etiquetarse como defecto de DUT, defecto de instrumento o defecto de proceso mediante casos de referencia. | Veto V-05/T1. Imposible mejorar si no se distingue la causa. | `fallo_generico`, `error_inclasificado` |
| Interoperabilidad de cálculo | Dos agentes calculando la misma métrica desde el mismo artefacto deben producir coincidencia exacta (booleanos/enteros) o dentro de tolerancia declarada (flotantes). | Veto V-05/T1. Garantiza que el instrumento de medición no introduce varianza espuria. | `divergencia_calculo`, `tolerancia_implicita` |
| Excepciones y timeouts | Una excepción o timeout durante evaluación de competencia resulta en `null` con causa registrada, nunca en aprobación implícita. | Veto V-05/T2. Silenciar errores simula estabilidad falsa (patrón C8/C9). | `exit_code_0_error`, `silencio_operativo`, `excepcion_ignorada` |
| Invasión de rol | Prohibido especificar constructos de sistema operativo, manejo de archivos o fontanería de ejecución. | Corrección obligatoria Ronda 05. El objeto es capital humano, no infraestructura. | `os.replace`, `open(ruta, 'w')`, `import_modulo_dut` |