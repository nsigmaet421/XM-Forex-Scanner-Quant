# T1 - Arquitecto del Sistema de Gestion Industrial - Iter 05
- Fase: VETOS
- UTC: 2026-12-29T03:46:45Z
- Proveedor: 100milionseek
- Tokens in: 37,483
- Tokens out: 30,181
- Gate: APROBADO
- Ratio artefacto: 0.849
- Filas tabla: 105
- Status: OK

---

# RONDA 05 · T1 — ARQUITECTO DEL SISTEMA DE GESTIÓN INDUSTRIAL
## Objeto: Documento Maestro §5, §16, §17·7 (matriz) → entrega §19

**Base de evidencia de esta ronda:** únicamente (a) el texto del Documento Maestro v2.8 recibido, (b) los VETOS FÍSICOS de T2 y T3 recibidos. **No se ha consultado fuente normativa externa ni artefacto del repositorio en esta ronda.** En consecuencia: toda afirmación de vigencia o de texto literal de cláusula se marca `[PENDIENTE]` o `[HIPÓTESIS]`; toda cifra de conformidad es negativa. **Cero filas de matriz en `IMPLEMENTADO_VERIFICADO`.**

---

## 19.0 Resumen de ronda

| Concepto | Valor |
| :--- | :--- |
| Vetos recibidos que vinculan el Documento Maestro | 7 (4 T2 + 3 T3, agrupados por artefacto afectado) |
| Vetos aceptados / refutados | 7 / 0 |
| Pendientes propios R01–R04 tratados | 11 |
| Pendientes CERRADOS / CERRADO PARCIAL / ABIERTOS | 6 / 4 / 1 |
| Hallazgos nuevos verificables por lectura del documento | 10 (N-01…N-10) |
| Filas de matriz añadidas o modificadas | 10 (delta §19.7) |
| Filas nuevas en `IMPLEMENTADO_VERIFICADO` | 0 |

---

## 19.1 Registro de vetos vinculantes y corrección en el Documento Maestro

| ID | Track | Veto (literal) | Artefacto del Documento Maestro afectado | Respuesta | Corrección registrada |
| :--- | :--- | :--- | :--- | :--- | :--- |
| V-01 | T2 | "sumar probabilidades DSR o promediar tasas de éxito de hipótesis independientes. La productividad se define sobre resultados binarios verificables" | §8.2 (comparación/n_trials), §16.4 `criterio_aceptacion`, catálogo de métricas Q/P | ACEPTADO | **R-01:** prohibida toda agregación de probabilidades. Productividad = función indicadora `1{resultado binario verificado cumple umbral}`; el agregado es **conteo de indicadores**, no media de tasas. Nueva columna obligatoria `metrica_agregacion` ∈ {`INDICADOR_BINARIO`, `CONTEO`}; una fila que declare agregación probabilística es **INVÁLIDA** |
| V-02 | T2 | "Retornar `True` ante excepción de tiempo agotado" | §16.4 `criterio_aceptacion`; gates S4/S5 (§7.1) referenciados por la matriz | ACEPTADO | **R-02:** semántica *default-deny*. `valor_si_timeout` = `FAIL_NO_CONCLUYENTE`; `valor_si_error` = `FAIL_NO_CONCLUYENTE`. Un `criterio_aceptacion` que no declare valor de fallo es **INVÁLIDO (no evaluable)**, no aprobado |
| V-03 | T2 + T3 | "Escalar capas por calendario o meses transcurridos" / "El tiempo cronológico no es variable de control en ingeniería industrial. Solo los triggers matemáticos autorizan el escalado" | §16.5 escalabilidad TRL, §16.8 fases, §16.3 frecuencias (P04/P05/P06/P09), §16.7 prioridades | ACEPTADO | **R-03:** todo trigger de escalado se expresa como evento/contaje/umbral medido. Se eliminan "trimestral", "anual", "periódica", "ejecución programada". Umbral no calibrado = `null` (propietario: Operador). Tabla de triggers en §19.5 |
| V-04 | T2 | "`open(ruta, 'w')` direct

| V-04 | T2 | "`open(ruta, 'w')` directo" | §16.10 (escritura de evidencia), §16.3 P03, §16.4 | ACEPTADO | **R-04:** toda escritura de artefacto es atómica: ruta temporal → `fsync` → `os.replace` sobre destino. Registro de evidencia sin `write_mode` declarado es INVÁLIDO. Lectura de estado exige validación de hash previo (veto acoplado de T2 en R04): si el hash no coincide, el estado se marca `CORRUPTO` y el gate falla |
| V-05 | T2 | "catálogo Q01–Q21/P01–P08 sin propietario de definición · métricas no auditables; imposible distinguir defecto de instrumento de defecto de proceso · MSA de la definición de métrica: dos agentes calculan la misma métrica desde el mismo artefacto → coincidencia exacta" | §16.3 P02, §16.4, catálogo de métricas (§15, no recibida) | ACEPTADO | **R-05:** campo `propietario_definicion` obligatorio y unipersonal por métrica. MSA de definición = coincidencia exacta entre dos agentes sobre el mismo artefacto congelado con hash registrado. Métrica sin propietario único queda `NO_AUDITABLE` y no puede figurar en `criterio_aceptacion`. Fila de matriz con métrica sin propietario es **INVÁLIDA**, no `PARCIALMENTE_CUBIERTO` |
| V-06 | T3 | "Construir P04 (Auditorías), P06 (Revisión Dirección) o P08 (Competencia) en esta fase. No hay datos operativos que auditar ni revisar. Deriva conversacional y teatro de calidad." | §16.3 P04/P06/P08, §16.5 (TRL 3-4), §16.7, §16.8 (F2/F3) | ACEPTADO | **R-06:** P04, P06, P08 quedan en `AUSENTE` con `bloqueo = V-06`. Prohibida especificación operativa (SIPOC, procedimiento, checklist) hasta que un trigger medido (§19.5) habilite. Se retiran de §16.5 TRL 3-4 (P08) y §16.8 F2 (P08) por conflicto textual confirmado (N-02) |
| V-07 | T3 | "sumar probabilidades DSR o promediar tasas de éxito. La productividad de un agente se define mediante una función indicadora sobre un umbral determinista" | §15 (no recibida), §16.4, §8.2 | ACEPTADO (consolidación) | **R-01 ampliado por doble origen independiente (T2 y T3):** productividad de agente = indicador binario determinista `1{X ≥ umbral}`. El umbral es `null`, propietario Operador. No se computa media de tasas ni suma de probabilidades en ningún nivel del sistema de gestión |

---

## 19.2 Cierre de pendientes propios declarados en rondas 1–4

| ID | Pendiente (ronda de origen) | Estado | Cierre o corrección |
| :--- | :--- | :--- | :--- |
| P-01 | Unificar §5 / §16: §5 alcance, §16 tabla operativa (R01) | CERRADO | Defecto confirmado como N-08. Corrección: tabla normativa única en §16.2; §5.1 queda como puntero con remisión explícita. [DECISIÓN DE PLANTA] |
| P-02 | Campo `baseline_hash_sha256` en la matriz (R01) | CERRADO | Incorporado como campo obligatorio de fila en §19.4 (F-07). Fila sin hash de baseline es INVÁLIDA |
| P-03 | Edición y vigencia de APICS DCOR (R02) | CERRADO PARCIAL | Se declara hallazgo de gobernanza documental: el documento cita edición sin fecha de edición ni estado de vigencia. No se resuelve por fuente externa en esta ronda. `estado_vigencia = null`, propietario Operador |
| P-04 | Umbrales presentados sin calibración: RPN ≤ 100, Cpk ≥ 1,33, sensibilidad y FPR de MSA (R02) | CERRADO | Todos pasan a `null` con propietario Operador. Ninguna cifra se presenta como requisito confirmado. Fila de matriz con umbral `null` es `NO_EVALUABLE` |
| P-05 | Texto literal de cláusula para validación verbatim (R02) | ABIERTO | Requiere fuente normativa externa. En esta ronda no se ha consultado ninguna fuente. Se mantiene `clausula_texto_verificado = false` en toda fila |
| P-06 | Marco sectorial/disciplinar del DUT (IEC 61131 u otros) (R02) | CERRADO como fuera de alcance | §1.1 declara planta agnóstica al dominio y DUT como artefacto externo. Normas de dominio del DUT quedan `NO_APLICABLE_JUSTIFICADO` respecto del sistema de gestión de la planta |
| P-07 | Crosswalk norma → proceso por nombre de proceso (R03) | CERRADO | Vigente en §17.2; ampliado con 10 filas delta en §19.7 |
| P-08 | P11–P14 derivados por crosswalk (R03) | CERRADO PARCIAL | Declarados; sin SIPOC y sin evidencia. Estado `AUSENTE` |
| P-09 | Registro de interfaces críticas N2 entre procesos (R03) | CERRADO | Vigente en §17.4. Esta ronda añade 3 interfaces derivadas de veto: I-15 escritura atómica (evidencia ↔ todos los procesos), I-16 hash previo (lectura de estado ↔ gate), I-17 catálogo de métricas ↔ criterio de aceptación |
| P-10 | Construcción de P04/P06/P08 (R04) | CERRADO POR VETO | Bloqueado por V-06. Estado `AUSENTE` + `bloqueo = V-06` |
| P-11 | Catálogo de métricas sin propietario de definición (R04) | CERRADO | Rige V-05/R-05: `propietario_definicion` obligatorio único; MSA de definición por coincidencia exacta |

---

## 19.3 Hallazgos nuevos verificables por lectura del Documento Maestro v2.8

Todos [CONFIRMADO] por inspección del texto recibido. Ninguno requiere fuente externa.

| ID | Sección | Hecho verificado |
| :--- | :--- | :--- |
| N-01 | §16.3 vs §16.6 | **Colisión de espacio de nombres:** P01–P09 designan procesos transversales en §16.3 y simultáneamente métricas en §16.6 ("Métricas: Q07, Q08, P01"; "Métricas: Q13-Q18, P02-P08"). Una matriz de trazabilidad no puede resolver `P03` sin ambigüedad de referente |
| N-02 | §16.5 | Frase "Todos excepto P04, P06 (reducido)" admite dos lecturas: P04 excluido y P06 en rigor reducido, o ambos excluidos. No es interpretable sin decisión. Además sitúa P08 activo en TRL 3-4, en conflicto con V-06 |
| N-03 | §16.4 | El ejemplo de esquema asigna `"estado_conformidad": "NO_IMPLEMENTADO"`, valor que **no pertenece** a los cinco estados enumerados en el mismo apartado. El único valor admisible para ese ejemplo sería `AUSENTE`. La propia matriz incumple su enum |
| N-04 | §16.3 vs §16.4 | Granularidad de cláusula inconsistente: §16.3 cita "ISO 9001 §10.2", §16.4 cita `"clausula": "10.2.1"` con id `ISO9001_10.2.1`. Dos niveles de referencia para el mismo requisito. Texto de cláusula no verificado verbatim (P-05) |
| N-05 | §16.7, §5.4, §7.4, §7.5 | Escalas sin definición numérica: severidad 🔴🟡🟢 sin umbral que la determine; umbrales de bloqueo ("TRL 5+", "TRL 7+") atados a esa severidad no medida. La ventana "4 semanas" de SDCA es temporal-cronológica → conflicto directo con V-03 |
| N-06 | §16.8 F0 | La puerta de F0 exige matriz v1.0 aprobada; la matriz exige edición y vigencia verificadas; §19.0 de esta ronda declara vigencia no verificada. **F0 no es cerrable en el estado actual** |
| N-07 | §16.8 | Las filas "QA/QC (de §15)" y los entregables QA-1, QA-2, QC-1, QC-2, QC-3 remiten a §15, no recibida. Dependencias de fase no verificables en esta ronda |
| N-08 | §5.1 vs §16.2 | La tabla de asignación de marcos normativos está duplicada literalmente en §5.1 y §16.2, con texto idéntico y numeración distinta. Doble fuente de verdad para el mismo objeto |
| N-09 | Índice | 8 de 16 secciones no recibidas: §2, §3, §6, §9, §10, §11, §12, §15. Toda fila de matriz que dependa de ellas queda `NO_EVALUABLE` en esta ronda |
| N-10 | §16.3–§16.10 | 13 rutas de artefacto declaradas dentro de §16 (9 en P01–P09, más `matriz_trazabilidad_normativa.json`, `escalabilidad_trl.json`, `transicion_exploracion_validacion.json`, `evidencias/index.json`); **0 con esquema declarado**. §16.10 exige hash + timestamp UTC para toda evidencia: ninguna ruta satisface hoy su propia definición de evidencia |

---

## 19.4 Modelo de datos obligatorio de fila de matriz (extiende §16.4)

[DECISIÓN DE PLANTA] — Campos añadidos por veto; su ausencia invalida la fila, no la degrada.

| Campo | Tipo | Regla | Origen |
| :--- | :--- | :--- | :--- |
| `propietario_definicion` | string único | Un solo propietario por métrica del `criterio_aceptacion` | V-05 / R-05 |
| `metrica_agregacion` | enum: `INDICADOR_BINARIO`, `CONTEO` | Valores probabilísticos (`SUMA_PROB`, `MEDIA_TASA`) **prohibidos** | V-01 / R-01 |
| `valor_si_fallo` | `FAIL_NO_CONCLUYENTE` | `true`/`APROBADO` ante error o timeout prohibido | V-02 / R-02 |
| `valor_si_timeout` | `FAIL_NO_CONCLUYENTE` | Igual al anterior | V-02 / R-02 |
| `write_mode` | `ATOMICO_TMP_FSYNC_REPLACE` | Escritura directa prohibida | V-04 / R-04 |
| `evidencia_hash_sha256` | hex64 | `null` ⇒ estado máximo `AUSENTE` | §16.10, N-10 |
| `evidencia_timestamp_utc` | ISO-8601 Z | Requerido si hash no nulo | §16.10 |
| `baseline_hash_sha256` | hex64 | Requerido en todo eje evaluado contra baseline | P-02 / §8.2 |
| `direccion_optimizacion` | `max` \| `min` | Sin valor por defecto: campo vacío ⇒ fila INVÁLIDA | §8.2, veto T2 |
| `tolerancia` | numérico | `null` ⇒ estado `NO_EVALUABLE` | §8.2, veto T2 |
| `trigger_escalado_id` | ref §19.5 | Sustituye cualquier condición de calendario | V-03 / R-03 |
| `bloqueo` | `null` \| `V-06` | Restricción de construcción, independiente del estado | V-06 / R-06 |
| `estado_conformidad` | enum de 5 valores exactos | `NO_IMPLEMENTADO` **eliminado** del vocabulario | N-03 |

---

## 19.5 Triggers de escalado: sustitución de toda condición de calendario

[DECISIÓN DE PLANTA] — Bajo R-03, ninguna frecuencia expresada en días, semanas, meses o "trimestral/anual/periódica" es condición de escalado. Sustitución por triggers observables. Los umbrales no declarados en v2.8 quedan `null` con propietario Operador.

| Trigger | Condición observable | Umbral | Propietario del umbral | Artefacto que lo mide | Efecto | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TRG-01 | Suite nivel 1 (Smoke) verde en corrida completa | N corridas: `null` | Operador | Reporte de suite + hash | Habilita TRL 4 | [PENDIENTE] |
| TRG-02 | Niveles 1+2 verdes y cada defecto C5/C6/C10–C16 cubierto por ≥ 1 test | 100% de cobertura de clase | Operador | Mapa test↔defecto | Habilita TRL 5 | [PENDIENTE] |
| TRG-03 | Niveles 1–3 verdes + dry run con `tasa_rechazos_explicados == 100%` | 100% | Declarado en §8.4 | `rechazos.csv` + reporte | Habilita TRL 6 | [PENDIENTE] |
| TRG-04 | Inicio de reloj SDCA: las 3 condiciones de §7.5 | Exacto 3 de 3 | Declarado en §7.5 | Estado + historial + `rechazos.csv` | Habilita SDCA | [CONFIRMADO] no cumplido |
| TRG-05 | Ventana SDCA: **sustituye "4 semanas"** | Eventos verificados: `null` (conversión de ventana cronológica a conteo) | Operador | Telemetría de SDCA | Habilita gate de rendimiento | [PENDIENTE] · N-05 |
| TRG-06 | Recurrencia de no conformidad de la misma clase | `null` | Operador | Registro CAPA | Habilita cierre de CAPA | [PENDIENTE] |
| TRG-07 | Existencia de datos operativos medidos (auditorías, revisión, competencia) | ≥ 1 ciclo operativo completo medido | Operador | Telemetría | **Levanta V-06**; habilita P04/P06/P08 | [BLOQUEADO V-06] |
| TRG-08 | Deriva de instrumento entre calibraciones | `null` | Operador | Certificado MSA | Dispara recalibración | [PENDIENTE] |
| TRG-09 | Incidencia de infraestructura atribuible a mantenimiento omitido | Cero tolerado | Operador | Registro de mantenimiento | Dispara acción preventiva | [PENDIENTE] |

**Efecto normativo de R-03 sobre §16.3:** las cláusulas "Tendencia mensual de recurrencia" (P01), "Calibración periódica cada N iteraciones" (P02), "Reevaluación periódica" y "Plan contingencia probado anualmente" (P05), "Revisión periódica mínimo trimestral" (P06), "anual" en P04 y "Ejecución programada" en P09 se declaran **no conformes por calendario** y se reeditan como referencia a TRG-06/TRG-08/TRG-07 según corresponda. La conversión es obligatoria antes de que cualquier SIPOC de esas cláusulas sea válido.

---

## 19.6 Efecto estructural de V-06 sobre §16.5 y §16.8

[DECISIÓN DE PLANTA] — Derivado, no opinativo.

| Elemento del documento | Texto vigente | Conflicto | Corrección |
| :--- | :--- | :--- | :--- |
| §16.5, fila TRL 3-4 | Procesos activos: P01, P02, P03, P07, **P08** | V-06 prohíbe construir P08 | Retirar P08. Fila queda: P01, P02, P03, P07 |
| §16.5, fila TRL 5-6 | "Todos excepto P04, P06 (reducido)" | N-02 + V-06 | Redacción única: activos P01, P02, P03, P05, P07, P09; excluidos P04, P06, P08 con `bloqueo = V-06` |
| §16.8, F2 | Incluye P08 | V-06 | F2 se reduce a P05 + P07 |
| §16.8, F3 | P04, P06, P09 | V-06 bloquea la fase completa | F3 se declara `BLOQUEADA`. P09 se reasigna a F2 (no afectado por V-06) |
| §16.7, filas P04/P06/P08 | Acción correctiva con prioridad 🟡/🟢 | V-06 | Reetiquetadas `BLOQUEADO_POR_VETO`; la acción correctiva queda retenida, no ejecutable |
| §16.8, gate de F0 | "Matriz aprobada por Operador" | N-06 | El gate no puede declararse cumplido mientras `estado_vigencia = null` (P-03) |

**Alcance construible con los vetos vigentes:** F1 (P01, P02, P03) + F2 reducida (P05, P07, P09). F3 y F4 no son alcanzables.

---

## 19.7 Matriz de trazabilidad — delta de esta ronda (10 filas)

Cláusula tal como la declara v2.8; texto normativo **no verificado verbatim** (`clausula_texto_verificado = false`, P-05). Campos de §19.4 aplican a toda fila. `propietario_definicion` y umbrales: `null` hasta decisión del Operador.

| requisito_id | proceso | cláusula declarada en v2.8 | evidencia exigida | hash / timestamp | estado_conformidad | bloqueo | motivo del estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| ISO9001_10.2 | P01 | §10.2 | `logs/capa/{id}.json` | null / null | AUSENTE | — | Ruta declarada, esquema no declarado (N-10); recurrencia en calendario (R-03) |
| ISO9001_7.1.5 | P02 | §7.1.5 | `logs/msa/{instrumento}_{fecha}.json` | null / null | AUSENTE | — | Sin protocolo de calibración cerrado; umbral sensibilidad/FPR `null` (P-04) |
| ISO9001_8.5.6 | P03 | §8.5.6 | `logs/cambios/{id}.json` | null / null | AUSENTE | — | Sin registro; escritura atómica obligatoria (R-04) |
| ISO9001_9.2 | P04 | §9.2 | `logs/auditorias/{id}.json` | null / null | AUSENTE | V-06 | Construcción prohibida en esta fase |
| ISO9001_9.3 | P06 | §9.3 | `logs/revision_direccion/{fecha}.json` | null / null | AUSENTE | V-06 | Construcción prohibida; "trimestral" inválido por calendario |
| ISO9001_7.2 | P08 | §7.2 | `logs/competencia_agentes.json` | null / null | AUSENTE | V-06 | Construcción prohibida; TRL 3-4 corregido (§19.6) |
| ISO9001_8.4 | P05 | §8.4 | `logs/proveedores/{id}.json` | null / null | AUSENTE | — | Sin ficha ni SLA; "anual" inválido por calendario |
| ISO9001_6.1 | P07 | §6.1 | `logs/fmea_planta.json` | null / null | AUSENTE | — | FMEA de planta no existe; RPN `null` (P-04) |
| ISO9001_7.1.3 | P09 | §7.1.3 | `logs/mantenimiento/plan.json` | null / null | AUSENTE | — | Reasignado a F2 (§19.6); "ejecución programada" sin trigger |
| ISO9001_7.5 | P10 | §7.5 | `logs/matriz_trazabilidad_normativa.json` | null / null | AUSENTE | — | La propia matriz es el requisito: no existe artefacto sellado; tabla duplicada §5.1/§16.2 (N-08) |

**Distribución delta:** `IMPLEMENTADO_VERIFICADO` = 0 · `DOCUMENTADO_NO_IMPLEMENTADO` = 0 · `PARCIALMENTE_CUBIERTO` = 0 · `AUSENTE` = 10 · `NO_APLICABLE_JUSTIFICADO` = 0.
**Acumulado de la matriz:** 0 filas verificadas. No se reporta cifra de cobertura positiva porque no hay artefacto con hash.

---

## 19.8 DECISIONES A CERRAR

| Punto | Decisión | Motivo | keywords_bloqueo |
| :--- | :--- | :--- | :--- |
| Vocabulario de estados | Eliminar `NO_IMPLEMENTADO`; solo los 5 estados del enum; el bloqueo va en campo separado | N-03: la matriz incumple su propio enum | `estado_conformidad`, `NO_IMPLEMENTADO`, `enum`, `bloqueo` |
| Esquema de fila | Aprobar los 13 campos de §19.4 como obligatorios; fila incompleta = INVÁLIDA | V-01, V-02, V-04, V-05, P-02, §8.2 | `esquema_fila`, `metrica_agregacion`, `propietario_definicion`, `valor_si_timeout`, `write_mode` |
| Agregación de métricas | Prohibida toda suma de probabilidades o media de tasas; solo `INDICADOR_BINARIO` o `CONTEO` | V-01 + V-07 emitidos independientemente por T2 y T3 | `probabilidad`, `tasa_exito`, `promedio`, `DSR`, `productividad`, `indicador` |
| Escritura de evidencia | Escritura atómica obligatoria; lectura con validación de hash previo; hash divergente = CORRUPTO | V-04 + veto acoplado de lectura | `open(..., 'w')`, `escritura`, `atomicidad`, `os.replace`, `hash` |
| Fuente única de la tabla normativa | §5.1 pasa a puntero; la tabla operativa vive solo en §16.2 | N-08: duplicación literal | `duplicidad`, `fuente_unica`, `§5.1`, `§16.2` |
| Escalado por eventos | Aprobar §19.5; toda frecuencia de calendario se reedita como trigger; "4 semanas" SDCA se convierte a conteo de eventos | V-03 + N-05 | `calendario`, `4 semanas`, `trimestral`, `anual`, `periodica`, `ventana`, `meses` |
| Construcción de P04/P06/P08 | Retenidas; habilitación solo por TRG-07 medido | V-06 | `P04`, `P06`, `P08`, `auditoria`, `revision_direccion`, `competencia`, `F3` |
| Resecuenciación de P09 | Mover P09 de F3 a F2; F3 declarada BLOQUEADA | V-06 bloquea F3 completa; P09 no es objeto del veto | `P09`, `F3`, `mantenimiento`, `secuencia`, `fase` |
| Propietario único por proceso | P01, P05, P07, P09 tienen doble propietario en §16.3; se requiere titular único y corresponsable separado | Conflicto de independencia ya registrado en §17.5.1 (F-05) | `doble_propietario`, `propietario`, `RACI`, `independencia` |
| Umbrales numéricos | RPN, Cpk, sensibilidad MSA, FPR, tolerancias y ventana SDCA pasan a `null` con propietario Operador | P-04; ningún umbral fue calibrado en v2.8 | `RPN`, `Cpk`, `sensibilidad`, `FPR`, `tolerancia`, `umbral`, `null` |
| Esquemas de artefacto | Declarar esquema de las 13 rutas de §16 o degradarlas a `AUSENTE` de forma definitiva | N-10: 0 de 13 con esquema frente a §16.10 | `schema`, `evidencia`, `hash`, `timestamp`, `logs/` |
| Edición y vigencia normativa | `estado_vigencia = null`; bloquea cierre de F0 | P-03 + N-06; sin consulta externa en esta ronda | `vigencia`, `edicion`, `DCOR`, `ISO`, `F0`, `clausula` |
| Alcance de verificación | Declarar que §2, §3, §6, §9, §10, §11, §12, §15 no fueron recibidas; sus filas quedan `NO_EVALUABLE` | N-09 | `alcance`, `secciones`, `§15`, `§6`, `verificacion` |
| Colisión P01–P09 | Renombrar el catálogo de métricas para separarlo de los procesos: prefijo distinto de Pxx | N-01: mismo identificador para proceso y métrica | `P01`, `P08`, `namespace`, `catalogo`, `colision`, `metrica` |

**Estado de la ronda:** 7/7 vetos aceptados y registrados con corrección. 0 filas en `IMPLEMENTADO_VERIFICADO`. Ninguna cifra de conformidad positiva. Ninguna afirmación de vigencia normativa sin fuente externa.