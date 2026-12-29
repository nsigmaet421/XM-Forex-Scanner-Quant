# T3 - Arquitecto de Competencias y Economia - Iter 05
- Fase: VETOS
- UTC: 2026-12-29T03:38:26Z
- Proveedor: xkiro_coder
- Tokens in: 41,539
- Tokens out: 8,283
- Gate: FUERA_DE_ROL
- Ratio artefacto: 0.529
- Filas tabla: 57
- Status: OK

---

[DECISIÓN DE PLANTA]

# ARQUITECTURA DE COMPETENCIAS Y ECONOMÍA DE LA PLANTA — RONDA 05

---

## 1. RESPUESTA A VETOS FÍSICOS RECIBIDOS

### 1.1 Corrección obligatoria: invasión de rol (`os.replace`)

[VETADO] [CONFIRMADO] — La entrega anterior fue rechazada por contener `os.replace`, un constructo de fontanería de sistema operativo.
**Motivo:** Mi objeto es el capital humano/agente (lo que sabe y cómo se verifica), no las herramientas que ejecuta. Escribir operaciones de archivo viola la regla de frontera de mi rol.
**Corrección registrada:** Ningún perfil de competencia, rúbrica o presupuesto emitido por este rol contendrá llamadas a sistema, funciones de E/S ni instrucciones de ejecución. El Constructor define *qué* debe saber hacer el agente; el Ingeniero Jefe de Construcción (T2) define *cómo* lo implementa el código.

### 1.2 Veto T1: Prohibido construir P04, P06, P08 en esta fase

[CONFIRMADO] — Aceptado. No hay datos operativos que auditar ni revisar.
**Corrección en mi objeto:** Las competencias asociadas a P04 (Auditorías Internas), P06 (Revisión por la Dirección) y P08 (Competencia avanzada) quedan fuera del currículo de Fase 1 (MVP).
**Estado resultante:** En Fase 1, el Archivero solo requiere competencia verificable para soportar P01 (CAPA básico), P02 (MSA básico) y P03 (Control de Cambios elemental). El nivel de Bloom exigido para estos procesos en Fase 1 es **Aplicar**, no Evaluar ni Crear.

### 1.3 Veto T1/T2: Prohibido escalar por calendario

[CONFIRMADO] — Aceptado.
**Corrección en mi objeto:** Los Gates de Madurez (§3) eliminan cualquier referencia temporal. El paso de Fase 1 a Fase 2 se autoriza exclusivamente cuando los triggers matemáticos de competencia (umbrales de evaluación) se cumplen simultáneamente.

### 1.4 Veto T2/T3: Prohibido sumar probabilidades DSR o promediar tasas de éxito

[CONFIRMADO] — Aceptado.
**Corrección en mi objeto:** La fórmula de productividad (§4.3) utiliza estrictamente una función indicadora sobre resultados binarios verificables.

### 1.5 Veto T2: Catálogo sin propietario de definición / MSA de definición de métrica

[CONFIRMADO] — Aceptado.
**Corrección en mi objeto:** Cada módulo del currículo progresivo (§2) asigna un único rol propietario de la definición de la competencia evaluada. El Gate de madurez exige que dos agentes evaluados con la misma rúbrica produzcan dictámenes idénticos (MSA de instrumento de evaluación).

---

## 2. DESARROLLO DE PENDIENTES PROPIOS (Rondas 1-4)

### 2.1 Cierre de [PENDIENTE]: Validación de Instrumentos de Evaluación (MSA aplicado a Gates)

[DECISIÓN DE PLANTA] — Propietario: Arquitecto de Competencias.

El instrumento de medición es la **rúbrica analítica** aplicada por el evaluador (Oráculo o Red Team) para determinar si un agente posee una competencia. Si la rúbrica tiene deriva, el gate es inválido.

**Protocolo de validación (MSA de Rúbricas):**

| Propiedad | Definición Operacional | Método de Verificación | Umbral de Aceptación (Fase 1) |
| :--- | :--- | :--- | :--- |
| Sensibilidad | Probabilidad de que la rúbrica rechace a un agente que realmente carece de la competencia. | Inyectar 10 respuestas sintéticas con defectos conocidos (clasificados por el Constructor). Medir cuántas rechaza la rúbrica. | ≥ 0.90 |
| Tasa de Falsas Alarmas (FPR) | Probabilidad de que la rúbrica rechace a un agente competente. | Inyectar 10 respuestas sintéticas correctas (Golden Set de competencias). Medir cuántas rechaza la rúbrica. | ≤ 0.05 |
| Concordancia (Reproducibilidad) | Dos evaluadores independientes aplicando la misma rúbrica al mismo artefacto emiten el mismo dictamen. | Dos instancias de Oráculo evalúan el mismo set de 20 artefactos. Se calcula Kappa de Cohen. | Kappa ≥ 0.85 |

**Artefacto de evidencia:** `logs/msa/rubricas/{id_rubrica}_{fecha}.json`. Sin este certificado, el gate correspondiente queda bloqueado.

### 2.2 Cierre de [PENDIENTE]: Fórmula de Productividad Válida (Economía de Tokens)

[DECISIÓN DE PLANTA] — Propietario: Arquitecto de Competencias.

[VETADO] sumar probabilidades o promediar tasas. La productividad de un agente se mide sobre resultados binarios verificables (pasa_gate ∈ {0, 1}).

**Fórmula de Productividad Científica por Rol (P08 adaptada a capital humano):**

$$Productividad_{rol} = \frac{\sum_{i=1}^{N} \mathbb{I}(evaluacion_i \geq umbral_{gate})}{Tokens\_Consumidos_{rol} / 10^6}$$

Donde:
*   $\mathbb{I}(\cdot)$ es la función indicadora: retorna 1 si el agente superó el gate de madurez en la iteración $i$, 0 en caso contrario.
*   $umbral_{gate}$ es el valor numérico determinista definido en la rúbrica (no una probabilidad).
*   $Tokens\_Consumidos_{rol}$ es la suma total de tokens utilizados por ese rol específico para generar los artefactos evaluados.

**Regla de corte:** Si el denominador es 0, la métrica es `NO_MEDIBLE` (nunca 0 por defecto). Si el numerador es 0 tras consumir la cuota máxima, el agente es incompetente para esa fase.

### 2.3 Cierre de [PENDIENTE]: Presupuesto por Fase, Rol y Expediente

[DECISIÓN DE PLANTA] — Propietario: Arquitecto de Competencias.

Distinguir entre **Cuota Renovable** (presupuesto operativo continuo para iteraciones de aprendizaje) y **Bolsa Única** (capital de riesgo no renovable para experimentos de validación de gates).

| Rol | Fase 1 (MVP) - Cuota Renovable / Ciclo | Fase 1 (MVP) - Bolsa Única / Gate | Condición de Corte (Kill-Switch Económico) |
| :--- | :--- | :--- | :--- |
| Explorador | 50,000 tokens | 200,000 tokens | 3 iteraciones consecutivas con $\mathbb{I} = 0$ agotan bolsa. |
| Constructor | 150,000 tokens | 500,000 tokens | 2 fallos de Oráculo por errores de sintaxis/AST agotan cuota. |
| Red Team | 80,000 tokens | 300,000 tokens | FPR > 0.10 en su propio MSA congela presupuesto hasta recalibración. |
| Oráculo | null (Python determinista, costo computacional medido en CPU/segundos, no tokens LLM) | null | N/A |
| Archivero | null (Python determinista) | null | N/A |

**Nota:** Los umbrales exactos de tokens son [PENDIENTE] de calibración por el Operador tras la primera corrida empírica. Esta tabla define la arquitectura financiera, no los parámetros finales del DUT.

---

## 3. PROFUNDIZACIÓN EN OBJETO: ARQUITECTURA DE COMPETENCIAS (FASE 1)

### 3.1 Matriz de Competencias Observables - Fase 1 (MVP)

[DECISIÓN DE PLANTA] — Objeto: Capital Humano. Nivel máximo en Fase 1: Aplicar (Taxonomía de Bloom). Verbos estrictamente observables mediante artefactos.

| Rol | Competencia Fase 1 | Verbo Observable (Bloom: Aplicar) | Artefacto de Evidencia Requerido | Proceso Soportado (v2.8) |
| :--- | :--- | :--- | :--- | :--- |
| Explorador | Diseño de pre-registro | **Instanciar** esquema JSON de hipótesis con variable dependiente, dirección y umbral. | `research/preregistro/{id}.json` validado por schema. | P01, DCOR Research |
| Constructor | Manejo determinista de errores | **Capturar** excepciones específicas y **escribir** trazas completas sin retornar códigos ambiguos. | Código fuente parseado por AST del Oráculo sin nodos `except:` desnudos. | P01, P03 |
| Red Team | Auditoría estática básica | **Identificar** hardcoding, fugas de datos y violaciones de aislamiento en el AST. | `logs/auditorias_redteam/{id}.json` con línea exacta y clase de defecto (C1-C26). | P01, QA-1 |
| Oráculo | Ejecución aislada | **Evaluar** scripts en entorno restringido y **retornar** diccionario inmutable de resultados. | Salida determinista con hash SHA-256. | P02, QA-2 |
| Archivero | Trazabilidad criptográfica | **Calcular** hashes y **persistir** estados usando escrituras atómicas (sin truncamiento). | `logs/evidencias/index.json` actualizado. | P03, QA-1 |

### 3.2 Justificación Pedagógica (Por qué X antes de Y)

[DECISIÓN DE PLANTA]

1.  **Archivero antes que Explorador:** Sin capacidad de persistencia atómica y cálculo de hashes (Archivero), el pre-registro del Explorador puede ser alterado post-hoc sin detección. La integridad epistémica precede a la generación de hipótesis.
2.  **Oráculo antes que Constructor:** El Constructor necesita un entorno de verificación determinista (Oráculo) para saber si su código cumple los requisitos. Construir sin capacidad de prueba inmediata genera deuda técnica instantánea.
3.  **Red Team después de Constructor:** El Red Team audita artefactos. Sin código producido por el Constructor, el Red Team no tiene objeto de trabajo. Su competencia en Fase 1 se limita a análisis estático (AST), no dinámico.

### 3.3 Bibliografía Adversarial (Limitaciones de cada método)

[DECISIÓN DE PLANTA] — Todo especialista debe conocer los límites de sus herramientas para evitar teatro de calidad.

| Rol | Bibliografía Base (Fase 1) | Capítulo Exacto | Limitación Documentada (Adversarial) |
| :--- | :--- | :--- | :--- |
| Explorador | Montgomery, D.C. *Design and Analysis of Experiments* | Cap. 1 (Introduction) | Asume independencia de observaciones. Falla en series temporales autocorrelacionadas si no se ajusta. |
| Constructor | Ramalho, L. *Fluent Python* | Cap. 16 (Error Handling) | Las excepciones mal gestionadas ocultan estado corrupto. El manejo defensivo excesivo degrada rendimiento. |
| Red Team | Wheeler, D.J. *Secure Programming HOWTO* | Cap. 2 (Input Validation) | El análisis estático (AST) no detecta vulnerabilidades lógicas de negocio ni condiciones de carrera complejas. |
| Archivero | Eastlake, D. *RFC 6234 (SHA)* | Sección 1 (Overview) | SHA-256 garantiza integridad contra colisiones accidentales, no previene la corrupción lógica del dato original antes del hash. |

---

## 4. CURRÍCULO PROGRESIVO: ESPECIFICACIÓN VERIFICABLE (EXTRACTO FASE 1)

[DECISIÓN DE PLANTA] — Formato de columnas fijas.

### Módulo EX-F1-01: Pre-registro y Falsabilidad (Explorador)

| Campo | Valor |
| :--- | :--- |
| **Rol Propietario** | Explorador |
| **Objetivo** | Instanciar hipótesis falsables bajo schema estricto. |
| **Bibliografía** | Nosek, B.A. et al. *The Preregistration Revolution*. Cap: "Elements of Preregistration". |
| **Ejercicio Práctico** | Generar 5 archivos JSON de pre-registro basados en descripciones textuales ambiguas provistas por el evaluador. |
| **Criterio de Aprobación** | 5/5 archivos validan contra `schemas/preregistro_v1.json` sin errores. 0 campos obligatorios omitidos. |
| **Bibliografía Adversarial** | Rubin, M. *When does preregistration limit flexibility?* (Demuestra que pre-registros rígidos impiden descubrimientos exploratorios legítimos). |

### Módulo CO-F1-01: Manejo Determinista de Errores (Constructor)

| Campo | Valor |
| :--- | :--- |
| **Rol Propietario** | Constructor |
| **Objetivo** | Implementar captura de excepciones específica y registro de rechazo. |
| **Bibliografía** | Brown, C.M. *Robust Python*. Cap. 8: "Defensive Programming". |
| **Ejercicio Práctico** | Refactorizar un script de 50 líneas que usa `try...except Exception: pass` para que use excepciones específicas y llame a `registrar_rechazo()`. |
| **Criterio de Aprobación** | AST del Oráculo confirma 0 bloques `except` genéricos. Inyección de 3 errores conocidos produce 3 entradas exactas en `logs/rechazos.csv`. |
| **Bibliografía Adversarial** | Nystrom, R. *Crafting Interpreters*. Cap: Error handling overhead. (El exceso de try/catch anidados destruye la legibilidad y el rendimiento). |

### Módulo RT-F1-01: Auditoría Estática Básica (Red Team)

| Campo | Valor |
| :--- | :--- |
| **Rol Propietario** | Red Team |
| **Objetivo** | Identificar defectos C1-C5, C18, C20 mediante análisis de árbol de sintaxis abstracta. |
| **Bibliografía** | Spinellis, D. *Code Reading*. Cap. 11: "Static Analysis". |
| **Ejercicio Práctico** | Analizar 3 módulos de código sembrados con 10 defectos conocidos de la lista C1-C26. Emitir reporte estructurado. |
| **Criterio de Aprobación** | Sensibilidad ≥ 0.90 (detecta ≥ 9 de 10). FPR ≤ 0.05 (máximo 1 falsa alarma en código limpio). Reporte en formato JSON estricto. |
| **Bibliografía Adversarial** | Chess, B. & McGraw, G. *Software Security*. Cap: Limitations of static analysis. (No puede probar ausencia de defectos, solo presencia de patrones). |

---

## 5. TABLA DECISIONES A CERRAR

| Punto | Decisión | Motivo | Keywords_Bloqueo |
| :--- | :--- | :--- | :--- |
| Eliminación de `os.replace` y fontanería | [CONFIRMADO] | Responde a corrección obligatoria por invasión de rol de T2. Mi dominio es competencia, no ejecución. | `os.replace`, `open(`, `subprocess`, `sys.path` |
| Exclusión de P04, P06, P08 en Fase 1 | [CONFIRMADO] | Responde a veto físico de T1. No hay datos operativos para auditar. Evita teatro de calidad. | `auditoria_interna_fase1`, `revision_direccion_fase1` |
| Fórmula de productividad con función indicadora | [CONFIRMADO] | Responde a vetos de T2 y T3. Prohibido sumar probabilidades DSR o promediar tasas. | `sum(dsr)`, `mean(probabilidad)`, `promedio_exito` |
| MSA obligatorio para rúbricas de evaluación | [CONFIRMADO] | Responde a veto de T2 sobre catálogo sin propietario y métricas no auditables. | `rubrica_sin_msa`, `evaluacion_subjetiva` |
| Escalamiento de Gates por triggers matemáticos | [CONFIRMADO] | Responde a veto de T1. El tiempo cronológico no es variable de control industrial. | `mes_3`, `trimestre_2`, `calendario` |
| Presupuestos de tokens como arquitectura (valores null) | [DECISIÓN DE PLANTA] | Defino la estructura de Cuota Renovable vs Bolsa Única. Los valores numéricos exactos requieren calibración operativa. | `tokens_por_defecto`, `cuota_inventada` |