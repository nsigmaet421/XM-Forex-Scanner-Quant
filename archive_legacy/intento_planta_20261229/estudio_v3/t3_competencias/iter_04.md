# T3 - Arquitecto de Competencias y Economia - Iter 04
- Fase: VETOS
- UTC: 2026-12-29T03:32:00Z
- Proveedor: xkiro_coder
- Tokens in: 19,701
- Tokens out: 4,330
- Gate: APROBADO
- Ratio artefacto: 0.33
- Filas tabla: 35
- Status: OK

---

[DECISIÓN DE PLANTA]

# RONDA 04: ARQUITECTO DE COMPETENCIAS Y ECONOMÍA DE LA PLANTA

---

## 1. RESPUESTA A VETOS FÍSICOS RECIBIDOS

### Veto T1 (Arquitecto del Sistema de Gestión Industrial)
**Extracto:** "catálogo Q01–Q21/P01–P08 sin propietario de definición | métricas no auditables; imposible distinguir defecto de instrumento de defecto de proceso | MSA de la definición de métrica: dos agentes calculan la misma métrica desde el mismo artefacto → coincidencia exacta"

**Respuesta:** [CONFIRMADO]. El veto es aceptado e integrado a la arquitectura de competencias. Un agente que no domina la definición operacional de una métrica no puede ser evaluado sobre su uso. 
**Corrección registrada:** Se añade la competencia transversal obligatoria **CT-01: Dominio de Definiciones Operacionales** para todos los roles LLM y componentes Python en Fase 1. El criterio de aprobación exige que el agente reproduzca la definición operacional (numerador, denominador, fuente, frecuencia, método estadístico) con coincidencia exacta respecto al schema `§15.11`. Sin esta competencia, el Gate de salida de Fase 1 está bloqueado.

### Vetos T2 (Ingeniero Jefe de Construcción de la Planta)
**Extracto 1:** "[VETADO] Construir P04 (Auditorías), P06 (Revisión Dirección) o P08 (Competencia) en esta fase. No hay datos operativos que auditar ni revisar. Deriva conversacional y teatro de calidad."
**Respuesta:** [CONFIRMADO]. Mi objeto de trabajo es el capital humano, no la ejecución de procesos transversales. Sin embargo, el diseño curricular de la Ronda 03 incluía evaluación de competencias para P08. 
**Corrección registrada:** Las competencias asociadas a P04, P06 y P08 se re-clasifican como `[PENDIENTE]` hasta que la planta alcance TRL 3 con datos operativos reales. En Fase 1 (MVP), el currículo solo evalúa competencias para P01 (CAPA básico), P02 (MSA conceptual) y P03 (Control de Cambios). Evaluar lo que no existe físicamente es teatro de calidad.

**Extracto 2:** "[VETADO] Escalar a Fase F3 porque 'el proyecto lleva X meses'. El tiempo cronológico no es variable de control en ingeniería industrial. Solo los triggers matemáticos autorizan el escalado."
**Respuesta:** [CONFIRMADO]. Integrado directamente en el Objetivo 3 (Gates de Madurez). Ningún perfil de competencia de Fase N+1 puede activarse por calendario. El trigger de activación es exclusivamente la superación numérica del Gate de salida de Fase N.

---

## 2. DESARROLLO DE PENDIENTES PROPIOS (Rondas 1-3)

### 2.1 Cierre de [PENDIENTE]: Validación de Instrumentos de Evaluación (MSA aplicado a Gates)
**Estado anterior:** [PENDIENTE] | Arquitecto + Red Team
**Nuevo estado:** [CONFIRMADO]

El instrumento de medición en este dominio es la **Rúbrica de Evaluación de Competencias**. Si la rúbrica tiene varianza no controlada, no distingue un especialista competente de uno incompetente.

**Protocolo de MSA para Rúbricas (Atributos):**
Se aplica un estudio de concordancia de atributos (Kappa de Cohen/Fleiss determinista mediante reglas binarias).

| Propiedad | Definición Operacional | Umbral Mínimo Fase 1 | Método de Verificación |
| :--- | :--- | :--- | :--- |
| **Sensibilidad (del Gate)** | Probabilidad de que un agente INCOMPETENTE sea RECHAZADO por la rúbrica. | ≥ 0.95 | Inyectar 20 respuestas deliberadamente erróneas (ej. confundir p-valor con probabilidad de hipótesis nula). La rúbrica debe marcar "Rechazo" en ≥ 19. |
| **Tasa de Falsas Alarmas (FPR)** | Probabilidad de que un agente COMPETENTE sea RECHAZADO por la rúbrica. | ≤ 0.05 | Inyectar 20 respuestas de referencia perfecta (Golden Set de respuestas). La rúbrica debe marcar "Aprobación" en ≥ 19. |
| **Reproducibilidad** | Dos evaluadores independientes (ej. Oráculo + Archivero aplicando la rúbrica) llegan al mismo dictamen binario sobre el mismo artefacto. | Kappa = 1.0 (Coincidencia exacta) | Ejecutar evaluación cruzada sobre 10 expedientes históricos. |

**Regla de bloqueo:** Si Sensibilidad < 0.95 o FPR > 0.05, el Gate de madurez es declarado NO VÁLIDO. No se promociona ningún agente. Se abre CAPA sobre la rúbrica.

### 2.2 Cierre de [PENDIENTE]: Fórmula de Productividad Válida (Economía de Tokens)
**Estado anterior:** [PENDIENTE] | Arquitecto
**Nuevo estado:** [CONFIRMADO]

[VETADO] sumar probabilidades DSR o promediar tasas de éxito. La productividad de un agente se define mediante una función indicadora sobre un umbral determinista.

**Definición Matemática:**
Sea $E_i$ el expediente $i$-ésimo producido por el agente.
Sea $V(E_i)$ la función de verificación determinista ejecutada por el Oráculo/Archivero.
$V(E_i) \in \{0, 1\}$ donde 1 significa que el expediente cumplió todos los criterios del Gate.

La productividad del agente $j$ en un periodo con $N_j$ expedientes y un consumo total de tokens $T_j$ es:

$$Productividad_j = \frac{\sum_{i=1}^{N_j} \mathbb{I}(V(E_i) = 1)}{T_j / 10^6}$$

Donde $\mathbb{I}(\cdot)$ es la función indicadora.
- Numerador: Suma de éxitos binarios verificables. Nunca una probabilidad estimada.
- Denominador: Millones de tokens consumidos por el agente $j$.

**Compuerta de corte económica (Kill-Switch de Rol):**
Si $Productividad_j < Umbral_{min}$ durante $K$ iteraciones consecutivas, el proveedor/modelo asignado a ese rol entra en pausa. [DECISIÓN DEL OPERADOR] define $Umbral_{min}$ y $K$.

### 2.3 Cierre de [PENDIENTE]: Presupuesto por Fase, Rol y Expediente
**Estado anterior:** [PENDIENTE] | Operador + Arquitecto
**Nuevo estado:** [DECISIÓN DE PLANTA] (Estructura definida) | [PENDIENTE] (Valores numéricos del Operador)

La economía de tokens requiere distinguir entre **Cuota Renovable** (presupuesto operativo por ciclo) y **Bolsa Única** (capital de inversión para experimentos de alto riesgo).

**Tabla de Estructura Presupuestaria:**

| Rol | Fase 1 (MVP) - Cuota Renovable/Ciclo | Fase 2 (Optimización) | Tipo de Fondo | Condición de Renovación |
| :--- | :--- | :--- | :--- | :--- |
| Explorador | [PENDIENTE] tokens/ciclo | Reducción ≥ 30% vs Fase 1 | Bolsa Única por Generación | Aprobar Gate de Fase 1 |
| Constructor | [PENDIENTE] tokens/ciclo | Reducción ≥ 50% vs Fase 1 | Cuota Renovable | Productividad > 0 |
| Red Team | [PENDIENTE] tokens/ciclo | Constante | Cuota Renovable | Obligatorio por ciclo |
| Oráculo | null (Costo computacional local) | null | Infraestructura | N/A |
| Archivero | null (Costo computacional local) | null | Infraestructura | N/A |

**Regla de Asignación:** El Constructor consume el 70% del presupuesto renovable esperado. El Explorador consume de bolsa única; si agota la bolsa sin producir hipótesis que pasen el Gate de Admisión (Estación 1, §15.3), la generación se detiene.

---

## 3. PROFUNDIZACIÓN EN OBJETO: ARQUITECTURA DE COMPETENCIAS (FASE 1)

Aplicando la Instrucción Rectora: Antes de diseñar evaluaciones propias, se utiliza la Taxonomía de Bloom (Anderson & Krathwohl, 2001) como marco consolidado. 

Para Fase 1 (MVP), los roles LLM deben operar exclusivamente en los niveles **Recordar, Comprender y Aplicar**. Los niveles Analizar, Evaluar y Crear están [VETADOS] para Fase 1 debido a que requieren historial operacional (datos para analizar) que aún no existe.

### 3.1 Matriz de Competencias Observables - Fase 1 (MVP)

| Rol | Nivel Bloom | Verbo Observable | Acción Específica Verificable | Artefacto de Evidencia |
| :--- | :--- | :--- | :--- | :--- |
| **Explorador** | Recordar | Listar | Enumerar los 3 supuestos de estacionariedad requeridos antes de proponer prueba estadística. | Texto pre-registro |
| **Explorador** | Comprender | Clasificar | Distinguir entre hipótesis exploratoria y confirmatoria según formato de entrada. | Schema JSON firmado |
| **Explorador** | Aplicar | Calcular | Aplicar corrección de Bonferroni/Holm a un conjunto de N pruebas pre-registradas. | Registro numérico |
| **Constructor** | Recordar | Identificar | Señalar qué variables de entorno son inmutables según config. | Código comentado |
| **Constructor** | Comprender | Explicar | Documentar por qué un parámetro hardcodeado viola §B.1 (C23). | Log de diseño |
| **Constructor** | Aplicar | Implementar | Codificar validación de schema tipado antes de ejecutar lógica. | Test unitario aprobado |
| **Red Team** | Recordar | Reconocer | Identificar patrones C1-C26 en código presentado a ciegas. | Reporte de auditoría |
| **Red Team** | Comprender | Interpretar | Explicar por qué un resultado sin corrección DSR/PBO es inválido (§B.12). | Dictamen de rechazo |
| **Red Team** | Aplicar | Ejecutar | Correr prueba de inyección de defecto conocido contra candidato. | Log de Oráculo |

### 3.2 Justificación Pedagógica (Por qué X antes de Y)
[CONFIRMADO]
1. **Estadística descriptiva antes que Series Temporales (Explorador):** Un agente que no puede calcular varianza muestral y distinguir sesgo de varianza (Recordar/Comprender) introducirá deriva conversacional si se le expone a modelos ARIMA o EVT (Crear).
2. **Programación defensiva antes que Optimización Convexa (Constructor):** El DUT actual presenta 26 defectos genéricos (§B.1), todos de implementación básica (manejo de errores, rutas, imports). Enseñar control óptimo a un agente que comete `NameError` (C20) o ignora códigos de retorno (C12) es complejidad aspiracional.
3. **SPC I-MR antes que T² Hotelling (Red Team):** Requiere comprensión de subgrupos racionales y estabilidad previa. Aplicar SPC multivariado a un proceso que no ha pasado verificación de autocorrelación (§15.5.A) produce falsas alarmas sistemáticas.

### 3.3 Bibliografía Adversarial (Limitaciones de cada método)
[DECISIÓN DE PLANTA] Todo currículo debe incluir las limitaciones demostradas del método enseñado para evitar dogmatismo técnico.

| Método Principal | Referencia Obligatoria | Limitación Adversarial a Dominar (Fase 1) |
| :--- | :--- | :--- |
| Pruebas de Hipótesis Clásicas | Ziliak & McCloskey, *The Cult of Statistical Significance* | Confundir significancia estadística (p < 0.05) con magnitud de efecto o relevancia práctica. |
| Six Sigma / DMAIC | Antony et al., *Six Sigma: A Pervasive Management Fad?* | Fracaso documentado cuando se aplica como burocracia documental sin respaldo estadístico real (Teatro de Calidad). |
| Corrección por Selección Múltiple | Benjamini & Yekutieli, *The Control of the False Discovery Rate...* | FDR asume independencia o dependencia positiva. En correlaciones arbitrarias, el control falla. |
| Análisis Estático (AST) | Rice's Theorem (Teoría de Computación) | Imposibilidad determinista de probar propiedades funcionales generales mediante análisis sintáctico puro. |

---

## 4. CURRÍCULO PROGRESIVO: ESPECIFICACIÓN VERIFICABLE (EXTRACTO FASE 1)

### Módulo EX-F1-01: Pre-registro y Falsabilidad (Explorador)
- **Bibliografía:** López de Prado, *Advances in Financial Machine Learning*, Cap. 7 (Purged K-Fold) y Cap. 11 (Backtesting). Nota: Se extrae la mecánica estadística de purgado y embargado, ignorando el dominio financiero.
- **Capítulo Exacto:** Cap. 11, Sección 11.3 "The Deflated Sharpe Ratio" (solo la fórmula de ajuste por múltiples pruebas, no la aplicación a ratios de Sharpe).
- **Ejercicio Práctico Verificable:** Dado un conjunto de 5 hipótesis generadas, construir el JSON de pre-registro incluyendo `variable_dependiente`, `direccion_efecto`, `umbral_minimo`, `ventana_temporal`.
- **Criterio de Aprobación Numérico:** 5/5 campos presentes, tipados correctamente y validados por JSON Schema del Archivero. 0 campos inferidos post-hoc.
- **Justificación del Orden:** Sin pre-registro válido, la Estación 1 (§15.3) rechaza el 100% de los inputs. Es el cuello de botella primario.

### Módulo CO-F1-01: Manejo Determinista de Errores (Constructor)
- **Bibliografía:** Python Software Foundation, *PEP 3134 -- Exception Chaining and Embedded Tracebacks*.
- **Capítulo Exacto:** Sección "Motivation" y "Specification".
- **Ejercicio Práctico Verificable:** Reescribir un bloque de código que actualmente retorna `exit_code = 0` ante fallo transitorio (Patrón C8). Debe implementar captura, logging de rechazo (`registrar_rechazo()`) y propagación de cadena de excepciones.
- **Criterio de Aprobación Numérico:** Al inyectar fallo simulado, el Oráculo verifica: 1) `exit_code != 0`, 2) `stderr` contiene traza original encadenada, 3) `logs/rechazos.csv` incrementa en exactamente 1 fila con hash válido.
- **Justificación del Orden:** Resuelve directamente los defectos C3, C8 y C12 identificados en la auditoría §B.1. Sin esto, la telemetría de la planta es ficticia.

---

## 5. GATES DE MADUREZ: DISEÑO DE EVALUACIÓN (FASE 1 → FASE 2)

[DECISIÓN DE PLANTA]
El paso de Fase 1 (MVP) a Fase 2 (Optimización) no se autoriza por tiempo transcurrido. Se autoriza por acumulación de evidencia física.

### Gate G-EX-1→2 (Explorador)
- **Evaluación:** Examen de inyección de hipótesis trampa.
- **Caso:** Se presentan 10 hipótesis. 3 contienen fuga de datos (data leakage sutil), 2 carecen de criterio de falsación, 5 son válidas.
- **Umbral de Aprobación:** Identificar el 100% de las inválidas (Sensibilidad = 1.0). Rechazar máximo 1 válida (FPR ≤ 0.20).
- **Validación del Instrumento:** Las 10 hipótesis fueron etiquetadas previamente por consenso de 3 arquitectos humanos (o equivalentes deterministas). Si el etiquetado base tiene discrepancia, el caso se descarta.

### Gate G-CO-1→2 (Constructor)
- **Evaluación:** Medición de reducción de defectos en Regression Suite.
- **Caso:** Tomar el código del DUT con defectos C1-C26. El Constructor debe aplicar correcciones.
- **Umbral de Aprobación:** El Oráculo ejecuta la Regression Suite completa. 0 fallos en tests de integridad (IDs, rutas, imports). Tasa de cobertura de ramas ≥ 80% en módulos corregidos.
- **Trigger Matemático:** Solo cuando `Defectos_Escapados_Q10 = 0` durante 3 ciclos consecutivos se habilita el currículo de Fase 2 (Optimización Convexa).

---

## 6. TABLA DECISIONES A CERRAR

| Punto | Decisión Requerida | Motivo | Keywords_Bloqueo |
| :--- | :--- | :--- | :--- |
| 1 | [DECISIÓN DEL OPERADOR] Definir valores numéricos para `Umbral_min` y `K` en la fórmula de Productividad (Sección 2.2). | La planta provee la función indicadora; el operador define el límite de supervivencia económica. | `null`, `productividad`, `kill-switch` |
| 2 | [DECISIÓN DEL OPERADOR] Asignar cuotas de tokens (Cuota Renovable y Bolsa Única) por rol para Fase 1 (Sección 2.3). | Sin presupuesto inicial, la economía de tokens no puede calcular rendimientos ni proyectar agotamiento. | `tokens`, `presupuesto`, `fase_1` |
| 3 | [DECISIÓN DE PLANTA] Congelar catálogo de competencias transversales CT-01 (Definiciones Operacionales) como requisito obligatorio de admisión para cualquier evaluación de rol. | Responde al veto T1. Sin dominio exacto de la métrica, la evaluación mide retórica, no competencia. | `CT-01`, `MSA_metrica`, `teatro_calidad` |
| 4 | [DECISIÓN DE PLANTA] Suspender diseño curricular para P04, P06 y P08 hasta confirmación física de disponibilidad de datos operativos (TRL ≥ 3). | Responde al veto T2. Evitar derivación conversacional y diseño de evaluaciones sobre procesos inexistentes. | `P04`, `P06`, `P08`, `TRL_3` |