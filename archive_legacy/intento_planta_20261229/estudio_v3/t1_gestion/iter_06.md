# T1 - Arquitecto del Sistema de Gestion Industrial - Iter 06
- Fase: VETOS
- UTC: 2026-12-29T03:54:50Z
- Proveedor: 100milionseek
- Tokens in: 58,501
- Tokens out: 28,342
- Gate: APROBADO
- Ratio artefacto: 0.961
- Filas tabla: 169
- Status: OK

---

## §20 · T1 — ARQUITECTO DEL SISTEMA DE GESTIÓN INDUSTRIAL · RONDA 06 (VETOS)

| Campo | Valor |
| :--- | :--- |
| Objeto de trabajo | Documento Maestro v2.8 — §5, §7.1, §7.3, §8.2, §8.3, §16.1–§16.10 |
| Rol | T1 — Arquitecto del Sistema de Gestión Industrial |
| Ronda | 06 — VETOS |
| Entrada admitida | Documento Maestro v2.8 (texto) + Vetos físicos T2 (extracto) |
| Entrada no admitida | Ejecución, entorno, VM, medición de runtime (competencia T2) |
| Enmienda previa rechazada | Sí — invasión de rol y ratio de artefacto. Corregida: 0 instrucciones de ejecución, 0 propuestas de implementación, cuerpo íntegro en tablas |
| Prosa narrativa en esta entrega | 0 párrafos |
| Afirmaciones de conformidad sin fila de matriz | 0 |
| Filas de matriz en `IMPLEMENTADO_VERIFICADO` | 0 [CONFIRMADO] |

---

### 20.1 Registro de vetos físicos T2 → vinculación en el Documento Maestro

| V | Veto físico (T2, extracto) | Sección DM afectada | Respuesta | Evidencia en v2.8 que confirma el defecto | Corrección | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| V-01 | Escalar a F3 por tiempo cronológico; solo triggers matemáticos autorizan | §16.8, §16.5, §16.3 (P01, P04, P05, P06) | ACEPTA [CONFIRMADO] | §16.3 contiene **4 cadencias calendario** literales: P01 «Tendencia mensual de recurrencia»; P04 «Programa de auditoría anual»; P05 «Plan contingencia probado anualmente»; P06 «Revisión periódica (mínimo trimestral)» | C-01 | ABIERTO |
| V-02 | Escritura de estado directa no atómica; lectura de estado sin validar hash previo | §16.10, §16.3 (P10 no existe) | ACEPTA [CONFIRMADO] | §16.10 exige hash SHA-256 + almacenamiento inmutable en la *definición de evidencia*, pero §16.3 enumera **P01–P09**: ningún proceso rige escritura ni lectura de estado | C-02 | ABIERTO |
| V-03 | Criterio de puerta insuficiente ante traza de error; no aislar el objeto bajo prueba | §7.1 (S4/S5), §8.3 (T01–T04) | ACEPTA [CONFIRMADO] | §7.1 fija gate S4/S5 = «Exit code 0 + TRL 3–6 en verde». §B.26 T03/T04 no definen criterio sobre trazas de error no capturadas | C-03 | ABIERTO |
| V-04 | Asumir dirección «max» por defecto; ignorar tolerancias | §8.2, `baseline_inmutable.json` | ACEPTA [CONFIRMADO] | La regla direction-aware existe, pero los 7 campos de `tolerancia_regresion` = `null` y `estado_validacion` = `NO_VALIDADO`: la regla es inerte y no declara comportamiento fail-closed | C-04 | ABIERTO |
| V-05 | Sumar probabilidades DSR; promediar tasas de éxito de hipótesis independientes; productividad sobre binarios verificables | §7.3 / §B.15 ind. 2, §8.2, §1.3 | ACEPTA [CONFIRMADO] | §B.15 ind. 2 usa «Tasa de éxito < 20% en las últimas 10 hipótesis» **sin definir la variable**; §1.3 y §8.2 citan DSR/PBO sin prohibir agregación | C-05 | ABIERTO |
| V-06 | Devolver éxito ante agotamiento de tiempo | §7.2, §7.3 (GATE 4), §B.26 T21 | ACEPTA [CONFIRMADO] | §7.3 GATE 4 «Dry Run 24h» y §B.26 T21 no contemplan el estado al agotarse el plazo | C-06 | ABIERTO |
| V-07 | Conflicto de responsabilidad interna (derivado de V-01, mismo principio) | §16.3 P01/P05/P07/P09 | ACEPTA [CONFIRMADO] | 4 de 9 procesos tienen **propietario doble**: P01 Archivero+Oráculo; P07 Constructor+Red Team; P05 Archivero+Operador; P09 Oráculo+Archivero | C-07 | ABIERTO |

---

### 20.2 Cláusulas normativas derivadas (texto a insertar en v2.9)

| C | Sección | Cláusula propuesta | Tipo | Proceso | Control preventivo | Control detectivo | Prueba de verificación de la cláusula | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| C-01 | §16.5 / §16.8 | «Ninguna transición de fase ni escalado de exigencia se autoriza por tiempo transcurrido. Cada transición se dispara por condición numérica tabulada (§20.8). Si la variable del trigger es `null`, la transición = NO_CONFORME.» | shall [DECISIÓN DE PLANTA] | P06 | Validación de esquema de gate: trigger con variable no nula | Auditoría documental de cuentas de calendario en §16.3 y §16.8 | Recuento de cadencias calendario en §16.3 = 0 | DOCUMENTADO_NO_IMPLEMENTADO |
| C-02 | §16.3 (P10) / §16.10 | «Toda escritura de artefacto de estado se realiza en dos fases con verificación de integridad posterior. Toda lectura de estado previa a un gate valida el SHA-256 contra `logs/evidencias/index.json`. Discrepancia o ausencia → gate = NO_CONFORME y se bloquea la operación dependiente.» | shall [DECISIÓN DE PLANTA] | P10 | Esquema de artefacto con campos `hash_sha256` y `timestamp_utc` obligatorios | Verificación de índice antes de cada gate | Inyectar artefacto con hash alterado → gate rechaza y registra no conformidad | DOCUMENTADO_NO_IMPLEMENTADO |
| C-03 | §7.1 S4/S5 | «Gate S4/S5 satisfecho si y solo si: (a) código de salida 0; (b) registro de errores sin traza no capturada; (c) 22/22 tests T01–T22 en verde; (d) artefacto sellado con SHA-256 + timestamp UTC. La ausencia de cualquiera de (a)–(d) = NO_CONFORME.» | shall | P03 + Oráculo | Precondición de artefacto sellado | Red Team por trigger | Suite sobre candidato con defecto inyectado → 22/22 exigido, 1 fallo bloquea | DOCUMENTADO_NO_IMPLEMENTADO |
| C-04 | §8.2 | «Si `direccion_optimizacion[m]` o `tolerancia_regresion[m]` es `null`, el eje es NO EVALUABLE y el candidato es NO_CONFORME. "max" nunca es valor por defecto. Toda tolerancia se declara por eje y por generación.» | shall [DECISIÓN DE PLANTA] | P03 | Validación de esquema de baseline antes de evaluar | Comparación direction-aware §8.2 | Baseline con tolerancia nula → gate devuelve NO_CONFORME, no APROBADO | DOCUMENTADO_NO_IMPLEMENTADO |
| C-05 | §7.3 / §B.15 ind. 2 | «Sea Y_i ∈ {0,1} el resultado binario verificado por Oráculo de la hipótesis i (1 = cumple el criterio de aceptación pre-registrado). Tasa de éxito = (1/n)·ΣY_i sobre n hipótesis pre-registradas consecutivas. Prohibido: agregar probabilidades de éxito como frecuencias; promediar tasas entre hipótesis no independientes; reportar n no declarado.» | shall [DECISIÓN DE PLANTA] | O-02 (Oráculo) | Pre-registro con criterio binario declarado antes de la corrida | Revisión del Red Team sobre denominador n | Toda tasa reportada incluye n y definición de Y_i | DOCUMENTADO_NO_IMPLEMENTADO |
| C-06 | §7.2 / §7.3 | «Agotamiento del tiempo asignado a un gate = NO_CONFORME. Ningún gate se satisface por expiración. Se registra `logs/timeout/{gate}_{timestamp_utc}.json` con el último estado válido conocido.» | shall | P10 | Campo `timeout_state = NO_CONFORME` en el esquema de gate | Registro de expiraciones | Gate con plazo vencido y sin evidencia → estado NO_CONFORME | DOCUMENTADO_NO_IMPLEMENTADO |
| C-07 | §16.3 | «Propietario único por proceso transversal. Los procesos con doble propietario se desdobran en propietario accountable y colaborador. Se elimina la doble asignación en P01, P05, P07 y P09.» | shall (ISO 9001 §5.3) | P03 | Validación de esquema de proceso: un solo `propietario` | Auditoría documental §16.3 | Recuento de `propietario` con «+» en §16.3 = 0 | DOCUMENTADO_NO_IMPLEMENTADO |
| C-08 | §16.4 | «Vocabulario único de estado: IMPLEMENTADO_VERIFICADO \| DOCUMENTADO_NO_IMPLEMENTADO \| PARCIALMENTE_CUBIERTO \| AUSENTE \| NO_APLICABLE_JUSTIFICADO. Se elimina "NO_IMPLEMENTADO" (aparece en el ejemplo §16.4) y "NO_VALIDADO" (aparece en §8.2). Mapeo: NO_IMPLEMENTADO → DOCUMENTADO_NO_IMPLEMENTADO si existe procedimiento; → AUSENTE si no existe.» | shall | P10 | Esquema de fila de matriz con vocabulario enumerado | Validación de `estado_conformidad` en cada auditoría | Cero filas con estado fuera del enum | DOCUMENTADO_NO_IMPLEMENTADO |

---

### 20.3 Cierre de pendientes propios (Rondas 01–05)

| PN | Declarado en | Pendiente | Verificación en v2.8 | Cierre en R06 | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| PN-01 | R01 | Unificar §5 y §16: §5 declaración de alcance, §16 tabla operativa | [CONFIRMADO] §5.1 y §16.2 contienen la **misma tabla de 9 filas** con texto idéntico | Enmienda: §5.1 se reduce a declaración de alcance con referencia a §16.2; se elimina tabla duplicada | DOCUMENTADO_NO_IMPLEMENTADO |
| PN-02 | R01 | Añadir `baseline_hash_sha256` a la fila de matriz | [CONFIRMADO] §16.4 no tiene ese campo | Campo incorporado en §20.5 | CERRADO |
| PN-03 | R02 | Vigencia de APICS DCOR no declarada en el DM | [CONFIRMADO] §5.1/§16.2 citan «APICS DCOR» sin edición, sin fecha, sin organismo vigente | Declarado como [PENDIENTE] propietario Operador/Archivero; valor `vigencia = null` (§20.4) | PENDIENTE |
| PN-04 | R02 | Umbrales presentados sin fuente de calibración | [CONFIRMADO] §5.5 «RPN ≤ 100» sin fuente ni derivación (F-02, R04) | Retirado de v2.9 o marcado como umbral sin fuente; 7 de 9 procesos con criterio numérico = `null` (§20.6) | PENDIENTE |
| PN-05 | R03 | Estado de vigencia documental §17.1 sin cierre | [PENDIENTE] sin fuente primaria en esta ronda | Consolidado en §20.4 con columna `vigencia_verificada = null` | PENDIENTE |
| PN-06 | R04 | Doble propietario en 4 procesos (F-05) | [CONFIRMADO] P01, P05, P07, P09 | C-07 | DOCUMENTADO_NO_IMPLEMENTADO |
| PN-07 | R04 | Dos procesos de ISO/IEC/IEEE 15288 sin transversal (F-04) | [CONFIRMADO] §16.3 solo P01–P09; crosswalk R03 declaró P11–P14 sin SIPOC | Filas M-36, M-37 en §20.5 en estado AUSENTE | PENDIENTE |
| PN-08 | R05 | Cero filas en `IMPLEMENTADO_VERIFICADO` | [CONFIRMADO] recuento §20.5 = 0/17 | Se mantiene 0; ninguna afirmación de conformidad emitida | CERRADO |

---

### 20.4 Inventario normativo: edición, naturaleza, vigencia y verificación

| N | Norma/Modelo | Naturaleza | Edición declarada en DM | Cláusulas invocadas en DM | Requisito formal vs recomendación | Verificación verbatim del texto de cláusula | Vig

| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| N-01 | ISO 9001:2015 | Norma con requisitos formales certificables «shall» | 2015 | §4–§10 invocadas en bloque (§5.1, §16.2); §7.1.5 (P02); §7.1.3 (P09); §7.2 (P08); §8.4 (P05); §8.5.6 (P03); §9.2 (P04); §9.3 (P06); §10.2 (P01); «10.2.1» en el ejemplo de fila §16.4 | Requisito formal [CONFIRMADO por la DM] | null — no hay copia controlada del texto en el repositorio documental; cita literal no verificada [PENDIENTE] | null — edición 2015 declarada; estado de enmiendas vigentes no verificado sin fuente primaria [PENDIENTE] |
| N-01-b | ISO 9001:2015 — defecto de cita interna | No aplica | — | §16.3 P01 cita «§10.2» y el ejemplo de fila §16.4 cita «10.2.1» para el mismo proceso | Defecto documental [CONFIRMADO por lectura] | N/A | Corrección C-07/C-08 exige una sola cláusula de referencia por requisito [PENDIENTE] |
| N-02 | ISO 56001:2024 | Norma con requisitos formales certificables «shall» [HIPÓTESIS sobre el alcance certificable] | 2024 | §16.2 (gestión de innovación); §9.2 citada en P04; §9.3 citada en P06 | Requisito formal — [HIPÓTESIS] pendiente de copia controlada | null — cita literal no verificada [PENDIENTE] | null — numeral de cláusula no verificado sin fuente primaria [PENDIENTE] |
| N-03 | ISO 56002:2019 | Documento de orientación, sin requisitos certificables [HIPÓTESIS sobre su naturaleza de guía] | 2019 | §8.3 citada en P03; §6.1 citada en P07 | Recomendación — no puede ser fuente de «shall»; su uso como fuente de requisito es defecto F-01 [HIPÓTESIS] | null — cita literal no verificada [PENDIENTE] | null — vigencia no verificada sin fuente primaria [PENDIENTE] |
| N-03-b | ISO 56002:2019 — defecto de conteo interno | No aplica | — | §5.3/§16.2 declaran «8 secciones» y enumeran 7 nombres (Contexto, Liderazgo, Planificación, Soporte, Operaciones, Evaluación, Mejora) | Defecto documental [CONFIRMADO por lectura] | N/A | Recuento declarado 8 ≠ recuento enumerado 7 → inconsistencia [PENDIENTE] |
| N-04 | ISO/IEC/IEEE 15288:2023 | Norma con requisitos formales «shall» sobre procesos de ciclo de vida | 2023 | §16.2 invocación en bloque; procesos técnicos y organizacionales sin proceso transversal equivalente (F-04) | Requisito formal | null — cita literal no verificada [PENDIENTE] | null — vigencia no verificada sin fuente primaria [PENDIENTE] |
| N-05 | ISO 16290 | Norma con requisitos formales sobre definición y criterios de TRL | No declarada en el DM (§5.4 cita «ISO 16290» sin año) | §5.4 tabla TRL 1–9; §16.5 escalabilidad por TRL | Requisito formal | null — no verificada | null — edición no declarada en la DM → defecto de inventario [PENDIENTE] |
| N-06 | APICS DCOR | Modelo de referencia de cadena de diseño, no norma certificable [HIPÓTESIS] | No declarada (sin año) | §4.4, §5.2: bloques Plan, Research, Design, Integrate, Amend; §17/§7.1 estados S1–S6 | Recomendación / modelo de referencia — no produce «shall» | null — no verificada | null — edición y organismo vigente no declarados; hallazgo F-03/R02 abierto [PENDIENTE] |
| N-07 | AIAG MSA | Manual de referencia de sistemas de medición, guía no certificable [HIPÓTESIS] | No declarada | §16.3 P02 («ISO 9001 §7.1.5 / AIAG MSA») | Recomendación | null — no verificada | null — edición no declarada en la DM [PENDIENTE] |
| N-08 | NIST/SEMATECH e-Handbook (SPC) | Referencia técnica, guía no certificable [HIPÓTESIS] | No declarada | §5.1, §16.2 («Gráficos de control, capacidad, reglas de reacción») | Recomendación | null — no verificada | null — versión no declarada en la DM [PENDIENTE] |
| N-09 | DFSS / DMADV | Metodología de diseño, no norma | No aplica | §5.5: pre-registro, DFMEA, DoE Taguchi 3 niveles, Cpk ≥ 1.33, RPN ≤ 100 | Recomendación metodológica | N/A | Declarada sin fuente de umbrales [PENDIENTE] |
| N-10 | Lean / TOC | Cuerpo de práctica, no norma | No aplica | §16.2 | Recomendación metodológica | N/A | Usada en §17.5.2 como lente de capacidad (TOC) [CONFIRMADO por lectura] |
| N-11 | Diseño de experimentos e inferencia estadística | Cuerpo de práctica, no norma | No aplica | §5.1, §16.2: pre-registro, aleatorización, corrección de multiplicidad | Recomendación metodológica | N/A | Usada en §8.2 (DSR/PBO) sin procedimiento [PENDIENTE] |
| N-12 | Industria 4.0 / 5.0 / 6.0 | Cuerpos de práctica/nomenclatura de política industrial, no norma | No aplica | §4.4, §5.6: Gemelo Digital, Jidoka/Andon | Recomendación | N/A | Sin fuente normativa declarada en la DM [PENDIENTE] |

---

## 20.5 Modelo de datos obligatorio de fila de matriz (extiende §16.4)

| Campo | Tipo | Obligatorio | Origen del valor | Regla de validación | Estado en v2.8 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `requisito_id` | string | SÍ | Arquitecto | Único en la matriz | EXISTE en §16.4 |
| `norma_fuente` | string | SÍ | Inventario §20.4 (referencia N-xx) | Debe resolver a fila N-xx existente | EXISTE sin enlace a N-xx |
| `clausula` | string | SÍ | §20.4 | Sin cláusula literal verificada → `estado = DOCUMENTADO_NO_IMPLEMENTADO` | EXISTE |
| `descripcion` | string | SÍ | Fuente controlada | No admite paráfrasis sin cita | EXISTE |
| `proceso_responsable` | string | SÍ | §16.3 | Un solo propietario; prohibido «+» (C-07) | EXISTE |
| `procedimiento_operativo` | path | SÍ | P10 | Ruta existente y sellada | EXISTE |
| `control_preventivo` | string | SÍ | Proceso | Acción antes del evento | EXISTE |
| `control_detectivo` | string | SÍ | Proceso | Acción después del evento | EXISTE |
| `evidencia_exigida` | path | SÍ | Registro | Debe tener entrada en `logs/evidencias/index.json` (§16.10) | EXISTE |
| `prueba_verificacion` | string | SÍ | P02 | Debe ser reproducible por inyección de defecto | EXISTE |
| `criterio_aceptacion` | string+valor | SÍ | Operador o derivación tabulada | Si `valor = null` → fila no puede pasar a `IMPLEMENTADO_VERIFICADO` | EXISTE |
| `baseline_hash_sha256` | hex64 | SÍ | Sellado de baseline | 64 hex; vacío → NO_CONFORME (C-04) | **AUSENTE en §16.4** |
| `evidencia_hash_sha256` | hex64 | SÍ | §16.10 | Verificado antes de leer estado (C-02) | **AUSENTE en §16.4** |
| `timestamp_utc` | ISO-8601 | SÍ | Sellado | UTC con sufijo Z | **AUSENTE en §16.4** |
| `estado_conformidad` | enum 5 valores | SÍ | §20.2 C-08 | «NO_IMPLEMENTADO» (§16.4 ejemplo) y «NO_VALIDADO» (§8.2) fuera del enum | DEFECTO C-08 |
| `ultima_verificacion` | ISO-8601 | SÍ/no nulo tras verificar | Auditoría | `null` permitido solo con estado distinto de `IMPLEMENTADO_VERIFICADO` | EXISTE |
| `version_matriz` | string | SÍ | P10 | Incremento por ronda | EXISTE (1.0) |

---

## 20.6 Matriz de trazabilidad — delta de esta ronda (M-34 a M-41)

| ID | Requisito | Norma / cláusula | Proceso | Control preventivo | Control detectivo | Evidencia exigida | Prueba de verificación | `baseline_hash_sha256` | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| M-34 | Escritura de artefacto de estado en dos fases con verificación de integridad posterior | C-02 [DECISIÓN DE PLANTA] | P10 | Esquema con `hash_sha256` + `timestamp_utc` obligatorios | Índice de evidencias verificado antes de cada gate | `logs/evidencias/index.json` + artefacto sellado | Inyectar artefacto con hash alterado → gate devuelve NO_CONFORME | null | AUSENTE |
| M-35 | Lectura de estado con validación de hash previo | C-02 [DECISIÓN DE PLANTA] | P10 | Validación previa obligatoria en la puerta de lectura | Registro de discrepancias `logs/no_conformidades/{id}.json` | Registro de discrepancia con ambos hashes | Leer artefacto sin cotejo → lectura prohibida por esquema | null | AUSENTE |
| M-36 | Gestión de la configuración del producto, servicio y del propio sistema de gestión | ISO/IEC/IEEE 15288:2023 — proceso de gestión de configuración [HIPÓTESIS de numeral, verificación literal null] | P11 (propuesto) | Esquema de línea base y elementos de configuración | Auditoría de líneas base por trigger (T-03) | `logs/configuracion/linea_base_{version}.json` | Candidato con parámetro distinto al configurado → bloqueo | null | AUSENTE |
| M-37 | Proceso de medición: definir qué se mide, cómo, con qué criterio de aceptación y con qué instrumento certificado | ISO/IEC/IEEE 15288:2023 — proceso de medición [HIPÓTESIS de numeral, verificación literal null] | P12 (propuesto) | Catálogo de medidas con propietario, unidad, dirección y umbral | Conciliación medición vs §20.7 | `logs/medicion/catalogo.json` | Medida sin dirección declarada → no evaluable (C-04) | null | AUSENTE |
| M-38 | Gestión del conocimiento de ingeniería (lecciones, activos reutilizables, divulgación interna) | ISO/IEC/IEEE 15288:2023 — proceso de gestión del conocimiento [HIPÓTESIS de numeral, verificación literal null] | P13 (propuesto) | Índice estandarizado `research/shared/indice_resultados.json` (§B.16) | Revisión de adopción cruzada (ADPxxx / DIVxxx) | Índice + registros ADP/DIV | Publicación sin interface normalizada → rechazo | null | AUSENTE |
| M-39 | Trazabilidad de requisitos de partes interesadas hasta la evidencia de verificación | ISO/IEC/IEEE 15288:2023 — definición de requisitos de partes interesadas [HIPÓTESIS de numeral, verificación literal null] | P13 (propuesto) / interface N2 con P10 | Requisito registrado antes de la corrida (pre-registro) | Auditoría de enlace requisito → evidencia | Matriz §16.4 sellada | Requisito sin fila de matriz → gate NO_CONFORME | null | AUSENTE |
| M-40 | Gate de puerta satisfecho solo por criterio documental completo: salida verificada, traza de error no capturada ausente, 22/22, artefacto sellado | C-03 [DECISIÓN DE PLANTA] | P03 + Oráculo | Precondición de artefacto sellado (M-34) | Red Team por trigger T-02 | `logs/gates/{gate}_{ts}.json` | Candidato con 1 test fallido → estado NO_CONFORME | null | DOCUMENTADO_NO_IMPLEMENTADO |
| M-41 | Ninguna transición de fase o escalado se autoriza por tiempo transcurrido | C-01 [DECISIÓN DE PLANTA] | P06 | Esquema de trigger numérico (§20.8) | Auditoría de cuentas de calendario | Recuento de cadencias de calendario = 0 en §16.3 | Recuento sobre §16.3 y §16.8 | null | DOCUMENTADO_NO_IMPLEMENTADO |

| Recuento derivado | Valor |
| :--- | :--- |
| Filas de matriz acumuladas (R03 23 + R05 10 + R06 8) | 41 [CONFIRMADO por suma] |
| `IMPLEMENTADO_VERIFICADO` en el acumulado | 0 |
| `DOCUMENTADO_NO_IMPLEMENTADO` | 10 (C-01..C-08 en §20.2 + M-40, M-41) |
| `AUSENTE` | 6 (M-34..M-39) |

---

## 20.7 Criterios numéricos: valor declarado, derivación y fuente

| ID | Proceso | Criterio en el DM | Valor declarado | Fuente de calibración | Derivable de datos existentes | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| K-01 | P01 | Tiempo máximo de resolución por clase | null | No declarada | No | PENDIENTE |
| K-02 | P01 | Tendencia mensual de recurrencia | null | No declarada | No — cadencia de calendario [VETADO V-01] | VETADO como condición de escalado |
| K-03 | P02 | Sensibilidad mínima del instrumento | null | No declarada | No | PENDIENTE |
| K-04 | P02 | FPR máximo | null | No declarada | No | PENDIENTE |
| K-05 | P02 | Deriva máxima entre calibraciones | null | No declarada | No | PENDIENTE |
| K-06 | P03 | Cambios sin evaluación documentada | 0 | Requisito lógico | Sí — cuenta binaria sobre registro de cambios | Definido |
| K-07 | P04 | Cobertura mínima de requisitos por ciclo («≥ X%») | null | Letra X sin valor en el DM | No | PENDIENTE |
| K-08 | P05 | Disponibilidad mínima («≥ SLA») | null | SLA no definido | No | PENDIENTE |
| K-09 | P05 | Prueba de contingencia «anual» | null | Cadencia calendario | No | VETADO V-01 |
| K-10 | P06 | Frecuencia «mínimo trimestral» | null | Cadencia calendario | No | VETADO V-01 |
| K-11 | P07 | RPN residual máximo («≤ umbral») | null | No declarada | No | PENDIENTE |
| K-12 | P07 | RPN ≤ 100 por modo de falla (§5.5, DFMEA) | 100 | No declarada — cifra sin fuente (F-02) | No | PENDIENTE de fuente o retiro |
| K-13 | P08 | Competencia verificada antes de promoción | 100% de agentes | Universo de agentes no enumerado en el DM | Parcial | PENDIENTE |
| K-14 | P09 | Cumplimiento del plan («≥ X%») | null | Letra X sin valor | No | PENDIENTE |
| K-15 | §5.5 | Cpk ≥ 1.33 | 1.33 | Convención de capacidad de proceso, no declarada en el DM | Precisión de la estimación: n no declarado | PARCIALMENTE_CUBIERTO |
| K-16 | §5.5 | Variación de meseta < 5% (DoE Taguchi 3 niveles) | 5% | No declarada | n de réplicas no declarado | PENDIENTE |
| K-17 | §B.15 | Tasa de éxito < 20% sobre últimas 10 hipótesis | 20% | No declarada | Variable no definida → sustituida por C-05 | Definido por C-05, valor PENDIENTE |
| K-18 | §8.2 | Tolerancia de regresión por eje | null (7 de 7 ejes) | Operador | No | PENDIENTE |

| Cierre de PN-04 | Valor |
| :--- | :--- |
| Criterios numéricos declarados con valor | 4 de 18 (K-06, K-12, K-13, K-15) |
| Criterios con valor `null` | 14 de 18 |
| Criterios vetados por V-01 | 3 (K-02, K-09, K-10) |

---

## 20.8 Triggers numéricos de escalado (sustituyen toda cadencia de calendario)

| T | Sustituye a | Condición numérica del disparador | Variable | Valor | Evaluable hoy | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| T-01 | §16.8 «el proyecto lleva X meses» | Conteo de vueltas de ciclo cerradas sin superar baseline en la métrica principal = N declarado | `iteraciones_sin_mejora` | null | No | PENDIENTE |
| T-02 | P04 «auditoría anual» | Defectos de clase C0 registrados ≥ 1 **o** cambios mayores acumulados ≥ 1 **o** cambio de generación | Contador CAPA C0 | 1 | No — 0 CAPAs emitidas | PENDIENTE |
| T-03 | P09 «plan anual» | Desviación de inventario de infraestructura respecto a la última verificación ≥ 1 elemento | `elementos_desviados` | 1 | No | PENDIENTE |
| T-04 | P05 «reevaluación periódica» | Incumplimiento de SLA en ≥ 1 ventana de medición consecutiva | `ventanas_sla_incumplidas` | 1 | No — SLA y ventana = null | PENDIENTE |
| T-05 | P05 «contingencia anual» | Fallo simple de proveedor registrado ≥ 1 **o** primera ejecución del plan de contingencia | `eventos_fallo_proveedor` | 1 | No | PENDIENTE |
| T-06 | P06 «revisión trimestral» | CAPAs críticas abiertas ≥ 1 **o** hallazgos de auditoría abiertos ≥ 1 **o** cierre de generación | `acciones_abiertas_criticas` | 1 | No | PENDIENTE |
| T-07 | P01 «cierre tras N iteraciones sin recurrencia» | Iteraciones consecutivas sin recurrencia del mismo modo de falla | `n_iteraciones_sin_recurrencia` | null | No | PENDIENTE |
| T-08 | §7.3 GATE 4 «Dry Run 24h» | Plazo máximo asignado a la ventana de prueba, con resultado por expiración = NO_CONFORME (C-06) | `ventana_max_utc` | null | No | PARCIALMENTE_CUBIERTO |
| T-09 | §16.5 escalado por TRL | Set de disparadores por umbral: 22/22 verde y criterios de §7.3 cumplidos | `tests_verdes` / `tests_totales` | 22/22 | No — suite no construida (§13.3) | PENDIENTE |
| T-10 | §B.15 indicador 1 | ΔMétrica < ε durante 5 iteraciones seguidas | `ΔMétrica` / `ε` | 5 / null | No — baseline no validado | PENDIENTE |

| Cierre V-01 | Valor |
| :--- | :--- |
| Cadencias de calendario localizadas en §16.3 | 4 (P01, P04, P05, P06) |
| Cadencias de calendario localizadas en §16.8 | 1 (justificación de escalado por tiempo) |
| Triggers numéricos definidos sin valor calibrado | 10 de 10 |
| Triggers evaluables con datos instrumentados hoy | 0 de 10 [CONFIRMADO por lectura: cero eventos, cero CAPAs, cero auditorías] |

---

## 20.9 SIPOC P10 — Gestión de Información Documentada (nuevo, requerido por C-02)

| Proceso | Propietario | Entrada | Salida | Registro | Control preventivo | Control detectivo | Criterio de aceptación numérico |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P10 Gestión de Información Documentada | Archivero (propietario único, C-07) | Documento o artefacto a incorporar (normativo, procedimiento, registro, evidencia, baseline) | Copia sellada + entrada de índice + versión vigente | `logs/evidencias/index.json`, `logs/documentos/{id}.json`, `docs/docs_controlados_indice.csv` | Esquema obligatorio: `hash_sha256`, `timestamp_utc`, `version`, `propietario`, `estado_conformidad` en enum de 5 valores; escritura en dos fases con verificación posterior (C-02) | Cotejo de hash antes de cada lectura de estado; recuento de documentos con estado fuera de enum; recuento de ediciones no declaradas en §20.4 | 100% de artefactos con `hash_sha256` de 64 hex y `timestamp_utc` con sufijo Z; 0 lecturas de estado sin cotejo de hash; 0 documentos con estado fuera del enum; 100% de filas de §20.4 con edición declarada o `null` explícito |

| Cierre | Valor |
| :--- | :--- |
| Procesos transversales en §16.3 antes de esta ronda | 9 (P01–P09) |
| Procesos transversales tras esta ronda | 10 (P01–P10) |
| Procesos con propietario único exigido por C-07 | 10 de 10 |
| Procesos con propietario doble en v2.8 | 4 (P01, P05, P07, P09) |
| Procesos nuevos solo declarados, sin SIPOC | P11, P12, P13 (filas M-36 a M-39, estado AUSENTE) |

---

## 20.10 DECISIONES A CERRAR (Ronda 06 → Operador / siguiente ronda)

| Punto | Decisión | Motivo | keywords_bloqueo |
| :--- | :--- | :--- | :--- |
| D-01 | Adoptar C-01: prohibir toda cadencia de calendario como condición de escalado en §16.3, §16.5, §16.8 | Veto V-01 de T2 vincula el Documento Maestro | calendario; meses; trimestral; anual; escalado temporal |
| D-02 | Adoptar C-02 y crear P10 con SIPOC de §20.9; añadir `baseline_hash_sha256`, `evidencia_hash_sha256`, `timestamp_utc` al esquema de fila | Veto V-02; §16.10 exige hash e inmutabilidad sin proceso que las rija | escritura directa; truncamiento; lectura sin hash; inmutabilidad |
| D-03 | Adoptar C-03: gate S4/S5 de cuatro condiciones, sin excepción por traza de error ni por plazo | Veto V-03 y V-06; §7.1 declara «Exit code 0» como sola condición | exit code; Traceback; timeout; código 0 ante error |
| D-04 | Adoptar C-04: `null` en dirección o tolerancia → eje NO EVALUABLE; «max» nunca es valor por defecto | Veto V-04; tolerancias = null en 7 de 7 ejes | dirección por defecto; max; tolerancia nula |
| D-05 | Adoptar C-05: definir Y_i binario verificado, tasa = (1/n)ΣY_i, prohibir agregación de probabilidades y promedio de tasas entre hipótesis no independientes | Veto V-05; §B.15 ind. 2 usa tasa de éxito sin definición | DSR; PBO; tasa de éxito; promediar tasas; sumar probabilidades |
| D-06 | Adoptar C-06: T-08 con resultado por expiración = NO_CONFORME y registro de timeout | Veto V-06 | tiempo agotado; expiración; dry run 24h |
| D-07 | Adoptar C-07: propietario único en P01, P05, P07, P09 | §16.3 tiene 4 propietarios dobles; ISO 9001 §5.3 exige responsabilidad asignada | doble propietario; archiv+oraculo; constructor+redteam |
| D-08 | Adoptar C-08: enum único de 5 estados y retiro de «NO_IMPLEMENTADO» (§16.4) y «NO_VALIDADO» (§8.2) | Coexistencia de tres vocabularios de estado en v2.8 | estado_conformidad; NO_IMPLEMENTADO; NO_VALIDADO |
| D-09 | Declarar en §20.4 edición, organismo y vigencia de APICS DCOR, AIAG MSA, NIST/SEMATECH e ISO 16290, o fijarlos `null` de forma explícita | 4 de 12 referencias sin edición declarada elevan el inventario a incompleto | DCOR; vigencia; edición; inventario normativo |
| D-10 | Tratar ISO 56002 como recomendación y retirar citas de cláusula como fuente de requisito (P03 §8.3, P07 §6.1); resolver discrepancia «8 secciones vs 7 enumeradas» | No es fuente de «shall»; inconsistencia de conteo verificada | 56002; 8 secciones; recomendación; F-01 |
| D-11 | Decidir sobre los 14 criterios numéricos con valor null (§20.7): el Operador fija valor o el criterio se retira del DM | La Planta no puede fijar umbrales de aceptación; `null` no admite fila en `IMPLEMENTADO_VERIFICADO` | umbral; X%; SLA; RPN; criterio numérico; null |
| D-12 | Retirar «RPN ≤ 100» (§5.5) o declarar su fuente de calibración | F-02 abierto desde R04; cifra sin fuente | RPN 100; DFMEA; umbral; calibración |
| D-13 | Declarar P11, P12, P13 como procesos derivados y autorizar o rechazar su construcción; dos procesos de ISO/IEC/IEEE 15288 quedan sin transversal | F-04 abierto; §16.3 solo P01–P10 tras esta ronda | 15288; configuración; medición; conocimiento |
| D-14 | Consolidar §5.1 y §16.2 en una sola tabla operativa y convertir §5.1 en declaración de alcance | Tablas duplicadas byte a byte en v2.8; una única fuente de verdad | duplicidad; §5.1; §16.2; una sola fuente |
| D-15 | Resolver doble marco de medición del inventario normativo: 12 referencias del DM, de las cuales 5 requieren edición y vigencia verificada | Cierre de PN-03 y PN-05 | vigencia documental; verificación primaria; PN-03; PN-05 |

| Estado de ronda | Valor |
| :--- | :--- |
| Vetos recibidos | 6 |
| Vetos aceptados con evidencia de lectura | 6 |
| Vetos refutados | 0 |
| Pendientes propios cerrados | 2 de 8 (PN-02, PN-08) |
| Pendientes propios con acción documentada y no cerrados | 6 de 8 |
| Filas de matriz en `IMPLEMENTADO_VERIFICADO` | 0 [CONFIRMADO] |
| Cláusulas propuestas que exigen ejecución o implementación | 0 — solo texto normativo y criterio de verificación |