# T1 - Arquitecto del Sistema de Gestion Industrial - Iter 04
- Fase: VETOS
- UTC: 2026-12-29T03:34:54Z
- Proveedor: 100milionseek
- Tokens in: 57,335
- Tokens out: 46,285
- Gate: APROBADO
- Ratio artefacto: 0.618
- Filas tabla: 113
- Status: OK

---

# RONDA 04 — T1 · ARQUITECTO DEL SISTEMA DE GESTIÓN INDUSTRIAL
## Objeto: Documento Maestro §5, §16, §17·7 (matriz) → entrega §18
Fecha: 2026-12-29 · Versión objeto: v2.8 → v2.9-proposal

**Nota de honestidad epistémica de ronda [CONFIRMADO]:** en esta ronda no hay inspección de disco ni de repositorio. Por tanto, **todo campo de evidencia, verificación y hash se reporta `null` con razón**, y ninguna fila puede declararse IMPLEMENTADO_VERIFICADO. La ausencia de un artefacto no se afirma como hecho: se reporta como no verificado.

---

## 18.0 Resumen de ronda

- [CONFIRMADO] 2 vetos de T2 vinculan directamente mi objeto (§16.8 fases y §16.3 procesos P04/P06/P08). Ambos **ACEPTADOS** y con corrección normativa registrada.
- [CONFIRMADO] 1 veto adicional (V-05, dirección de optimización sin default) afecta a la regla de criterio numérico de mi matriz. **ACEPTADO** como regla *fail-closed*.
- [CONFIRMADO] 1 veto (V-06, escalado por tiempo cronológico) **ACEPTADO** y convierte los gates F0–F4 de fechas a **triggers matemáticos**.
- [DECISIÓN DE PLANTA] Matriz de trazabilidad pasa a **v1.1**: 29 filas, 19 campos, con `baseline_hash_sha256`, `tipo_requisito`, `trigger_activacion`, `direccion_optimizacion` obligatoria sin default.
- [CONFIRMADO] Distribución real v1.1: **0 IMPLEMENTADO_VERIFICADO**, 9 DOCUMENTADO_NO_IMPLEMENTADO, 12 PARCIALMENTE_CUBIERTO, 7 AUSENTE, 1 NO_APLICABLE_JUSTIFICADO.
- [DECISIÓN DE PLANTA] Se cierra la duplicidad §5.1/§16.2 (fuente única de verdad), el pendiente de *verbatim* de cláusulas (se sustituye por paráfrasis controlada + copia licenciada), y el hallazgo de vigencia de DCOR.
- [CONFIRMADO] Autocorrección: retiro mi propio criterio inventado «CAPA en < 5 min» (§16.4 ejemplo) → pasa a `null` con razón.
- [CONFIRMADO] Hallazgo nuevo en mi dominio: el umbral **RPN ≤ 100** de §5.5 es práctica heredada, no requisito; el marco AIAG&VDA sustituye RPN por Action Priority. Requiere decisión del Operador.
- [CONFIRMADO] Hallazgo nuevo: **no existe proceso de Gestión de Configuración** (§16.3 no lo cubre) ni **Gestión de Decisiones**, ambos procesos de 15288. Brechas G-03/G-04.

---

## 18.1 Registro de vetos que vinculan el Documento Maestro

| ID | Veto recibido (extracto) | Track | Alcance sobre mi objeto | Decisión | Corrección registrada |
| :--- | :--- | :--- | :--- | :--- | :--- |
| V-01 | «Sin diagnóstico, no hay entorno válido. Es el prerrequisito físico.» | T2 | Toda fila de matriz que exija evidencia operativa | **ACEPT

ADO** | [DECISIÓN DE PLANTA] F0 tiene una única precondición física: diagnóstico de runtime §8.5 con los 8 resultados registrados. Ninguna fila de la matriz puede alcanzar `IMPLEMENTADO_VERIFICADO` mientras H1–H6 no tengan veredicto. La matriz v1.1 se emite con **0 filas verdes**. | `diagnostico_vm`, `H1-H6`, `precondicion_fisica`, `IMPLEMENTADO_VERIFICADO` |
| V-02 | «[VETADO] Construir P04 (Auditorías), P06 (Revisión Dirección) o P08 (Competencia) en esta fase. No hay datos operativos que auditar ni revisar. Deriva conversacional y teatro de calidad.» | T2 | §16.3 (P04, P06, P08) y §16.8 (ubicación de estos procesos en F3) | **ACEPTADO** | [DECISIÓN DE PLANTA] P04, P06 y P08 salen del plan de fase F0–F2 y pasan a estado `BLOQUEADO_POR_PRECONDICION_OPERATIVA`. Su activación se rige por trigger matemático, no por fase: `eventos_ejecutados_verificados ≥ N_activacion` (N = `null`, definido por Operador) **AND** `≠ 0` líneas base selladas **AND** `≥ 1` artefacto determinista de evidencia en `logs/evidencias/index.json`. Hoy: `eventos_ejecutados_verificados = 0` → los tres procesos quedan bloqueados. | `P04`, `P06`, `P08`, `sin_datos_operativos`, `teatro_de_calidad` |
| V-03 | «[VETADO] Usar `open(ruta, 'w')` directo (riesgo de truncamiento si el proceso muere durante la escritura). [VETADO] Leer estado sin validar hash previo.» | T2 | §16.10 (definición operacional de evidencia) y P10 (Gestión de Información Documentada) | **ACEPTADO** | [DECISIÓN DE PLANTA] Se eleva a requisito de proceso: toda escritura de registro de evidencia es **atómica** (fichero temporal + rename) y toda lectura de estado valida el hash SHA-256 contra `logs/evidencias/index.json` antes de consumir el contenido; hash ausente o discrepante → lectura rechazada, no silenciada. Aplicado a P10, P11, P12 y a la matriz (`baseline_hash_sha256`). | `escritura_atomica`, `hash_previo`, `truncamiento`, `estado_corrupto` |
| V-04 | «[VETADO] `import modulo_dut`. [VETADO] Retornar `exit_code = 0` si `stderr` contiene "Traceback".» | T2 | Criterios de aceptación de los gates S4/S5 (§7.1) y de los tests T03/T04 (§8.3) | **ACEPTADO** | [DECISIÓN DE PLANTA] Donde el documento decía «Exit code 0», se sustituye por: `exit_code == 0 AND stderr no contiene "Traceback" AND veredicto del verificador determinista independiente == PASS`. El verificador no importa el módulo bajo prueba; lo invoca como proceso separado. Un `exit_code` 0 sobre stderr con traza es **FALLA**. | `exit_code`, `stderr`, `traceback`, `import_modulo_dut` |
| V-05 | «[VETADO] Asumir dirección "max" por defecto. [VETADO] Ignorar tolerancias.» | T2 | Regla de comparación direction-aware (§8.2) y campo de matriz para filas con métrica | **ACEPTADO** | [DECISIÓN DE PLANTA] Campo `direccion_optimizacion` obligatorio, valores admitidos `max \| min \| nulo`; **sin default**. `null` → comparación `NO_EVALUABLE` (fail-closed), nunca se infiere `max`. `tolerancia_regresion == null` → `NO_EVALUABLE`. El gate pasa solo si **todos** los ejes son `EVALUABLE` y pasan. | `direccion_max_default`, `tolerancia`, `fail_closed`, `NO_EVALUABLE` |
| V-06 | «[VETADO] Escalar a Fase F3 porque "el proyecto lleva X meses". El tiempo cronológico no es variable de control en ingeniería industrial. Solo los triggers matemáticos autorizan el escalado.» | T2 | §16.8 Plan Maestro de Implantación Escalonado | **ACEPTADO** | [DECISIÓN DE PLANTA] §16.8 se reescribe: se elimina toda referencia temporal como condición; cada fase tiene `trigger_entrada` (predicado booleano sobre variables instrumentadas) y `gate_salida` (predicado). Tiempo cronológico declarado `VARIABLE_NO_CONTROL`. Con los datos actuales (`eventos_ejecutados = 0`, `objetivos_operador.json` con valores `null`, `baseline` en `NO_VALIDADO`) **ningún** trigger es evaluable → escala detenida en F0. | `tiempo_cronologico`, `escalado`, `trigger_matematico`, `F3` |
| V-07 | «[VETADO] sumar probabilidades DSR o promediar tasas de éxito de hipótesis independientes. La productividad se define sobre resultados binarios verificables.» | T3 | Borde: filas de matriz y métricas de gestión que el Documento Maestro referencia | **NO COMPETENCIA — SE REGISTRA, NO SE ADJUDICA** | [CONFIRMADO] No emito juicio sobre la arquitectura de métricas de T3. Efecto acotado a mi objeto: las filas R05, R14, R18, R22 de la matriz no exigen ni permiten agregación de probabilidades DSR ni promedio de tasas de éxito; su evidencia exigida es **conteo de resultados binarios verificados**. Ningún criterio de aceptación de P01–P15 usa DSR sumado. | `DSR`, `promedio_tasas_exito`, `productividad`, `agregacion_ilegitima` |

[CONFIRMADO] Total: 5 vetos vinculantes aceptados íntegros (V-01…V-06), 1 registro de frontera (V-07). 0 vetos rechazados. 0 disputas abiertas con T2.

---

## 18.2 Cierre de pendientes propios declarados en rondas 1–3

| # | Pendiente propio (ronda) | Estado | Resolución formal | Residuo |
| :--- | :--- | :--- | :--- | :--- |
| P-a | Unificar §5 y §16; §5 = alcance, §16 = tabla operativa (r1) | **CERRADO** | [DECISIÓN DE PLANTA] §5.1 se reduce a declaración de alcance y remite a §16.2 como **fuente única de verdad** de asignación marco→responsabilidad. Se elimina la tabla duplicada de §5.1 en v2.9. Toda mención de marco en §4.4, §5.2–§5.6 remite a la fila de §16.2. | Ninguno |
| P-b | Añadir `baseline_hash_sha256` a la matriz (r1) | **CERRADO** | Campo incorporado al esquema v1.1 (§18.5.1). Valor en todas las filas: `null` — razón: `baseline_inmutable.json` está en `estado_validacion = NO_VALIDADO` y su `hash_sha256` de golden_set figura `PENDIENTE_DE_GENERAR` (§8.2). Un hash sobre baseline no validado institucionalizaría el sobreajuste que §8.2 prohíbe. | Campo presente, valor `null` hasta baseline validado |
| P-c | Validación *verbatim* de cláusulas (r2) | **CERRADO CON POLÍTICA** | [DECISIÓN DE PLANTA] No se reproduce texto literal de normas (restricción de licencia). Las descripciones de la matriz son **paráfrasis controlada** con identificador de cláusula. La verificación de que la paráfrasis es fiel a la cláusula exige copia licenciada y queda como actividad con evidencia propia. Toda paráfrasis no verificada se marca `PARAFRASIS_NO_VERIFICADA_LICENCIA`. La numeración de subcláusula de **ISO/IEC/IEEE 15288:2023** se marca además `[HIPÓTESIS]` y la matriz la indexa por **nombre de proceso** (crosswalk de r3), no por número. | Verificación con licencia: [PENDIENTE], propietario Operador/Archivero |
| P-d | Vigencia y edición de APICS DCOR (r2) | **CERRADO** | Ver §18.6 | Verificación en fuente ASCM: [PENDIENTE] |
| P-e | Umbrales presentados como confirmados (r2) | **CERRADO** | [CONFIRMADO] Autocorrección de mi propio texto: el ejemplo de §16.4 «CAPA generado … en < 5 min tras detección» es un umbral que **yo introduje sin fuente**. Se retira. Pasa a `criterio_aceptacion: null` con razón `umbral_no_calibrado_requiere_operador`. Se aplica el mismo barrido a todo umbral numérico de §16 y §17 que no tenga fuente declarada: «cobertura ≥ X%», «cumplimiento plan ≥ X%», «N iteraciones», «cada N iteraciones», «umbral definido», «frecuencia mínima trimestral». Cada uno se sustituye por `null` + `definido_por: OPERADOR` o por período de calibración declarado. | Ninguno — todos los huecos quedan explícitos como `null` |
| P-f | Referencia IEC 61131 (r2) | **CERRADO** | [CONFIRMADO] Fuera de alcance: no hay lógica programable de automatización en el objeto. Se retira la pregunta; no entra en matriz. | Ninguno |

---

## 18.3 Hallazgos normativos nuevos de esta ronda

### 18.3.1 F-01 · Tratamiento de ISO 56002 como fuente de requisitos

[CONFIRMADO] §5.1 y §16.2 citan «ISO 56001:2024 / ISO 56002:2019» en una sola celda con la etiqueta «Requisitos Clave Aplicables».
[DECISIÓN DE PLANTA] Separación obligatoria de naturaleza:
- **ISO 56001:2024** — sistema de gestión de la innovación: **requisitos** (shall). Es la única de las dos que puede sostener una afirmación de conformidad.
- **ISO 56002:2019** — guía de sistema de gestión de la innovación: **recomendaciones** (should). No genera requisitos auditables; su uso en la Planta es de diseño y buena práctica.
Corrección: §16.2 divide la celda en dos filas (`tipo_requisito`: `SHALL` / `RECOMENDACION`). Las filas R19–R23 de la matriz se reclasifican en consecuencia.

### 18.3.2 F-02 · Umbral RPN ≤ 100 en §5.5

[CONFIRMADO] §5.5 fija «DFMEA con RPN ≤ 100 por modo de falla» sin declarar fuente. El marco AIAG & VDA FMEA (1ª ed., 2019) sustituye la priorización por número de RPN por **Action Priority (AP: High/Medium/Low)** y desaconseja el corte por RPN.
[HIPÓTESIS] El marco AIAG&VDA sigue siendo la edición de referencia vigente en el sector automotriz-industrial. Verificación documental pendiente.
[DECISIÓN DE PLANTA] No se cambia el criterio por iniciativa propia (afecta a §5.5, fuera de mi mandato de decisión y con impacto en P07). Se registra como **decisión a cerrar D-04**: mantener RPN ≤ 100 (requiere fijarlo como umbral del Operador, no como requisito normativo) o migrar a AP. Hasta decisión: el umbral queda `null` y marcado «no es requisito normativo; es práctica heredada».

### 18.3.3 F-03 · APICS DCOR: edición y vigencia

[CONFIRMADO] v2.8 invoca DCOR en §4.4, §5.1, §5.2, §16.2 sin edición, número de versión ni año. Verificable por lectura del propio documento.
[HIPÓTESIS] DCOR (Design Chain Operations Reference) no ha recibido mantenimiento activo desde inicios de la década de 2000; el Supply Chain Council fue incorporado a APICS (2014) y APICS en ASCM (2019). Plausibilidad alta. Método de verificación: consulta documental en fuente ASCM/APICS registrada con timestamp y hash; resultado a archivar. [PENDIENTE]
[DECISIÓN DE PLANTA] Consecuencias operativas inmediatas, independientes de la verificación:
1. §16.2 declara `edicion_vigencia_declarada: "NO_DEC

`edicion_vigencia_declarada": "NO_DECLARADA_EN_EL_DOCUMENTO"` — [CONFIRMADO] por lectura de v2.8: DCOR se cita en §4.4, §5.1, §5.2 y §16.2 sin año, sin versión y sin editor. Ninguna de las cuatro citas permite identificar la edición aplicable.

Consecuencias operativas inmediatas, independientes del resultado de la verificación documental:

1. §16.2 incorpora el campo `edicion_vigencia_declarada` con valor `"NO_DECLARADA_EN_EL_DOCUMENTO"`, marcado `[PENDIENTE]`.
2. DCOR pasa a clasificarse como **modelo de referencia arquitectónico** (los 5 bloques Plan→Research→Design→Integrate→Amend), **no** como fuente de requisitos auditables. Ninguna fila de matriz puede citar DCOR con `tipo_requisito = SHALL`.
3. §5.2 baja de `[CONFIRMADO]` a `[HIPÓTESIS]` en todo lo relativo a **vigencia**: `[CONFIRMADO]` queda limitado a «el documento invoca DCOR con 5 bloques», que es verificable por lectura del propio documento.
4. La fila R26 de la matriz se emite con `tipo_requisito = RECOMENDACION` y `estado_conformidad = PARCIALMENTE_CUBIERTO`, no como requisito.

### 18.3.4 F-04 · Dos procesos de ISO/IEC/IEEE 15288:2023 sin proceso transversal correspondiente

[CONFIRMADO] §16.3 define nueve procesos (P01–P09). Contrastados por **nombre de proceso** contra los procesos de gestión técnica de 15288 (crosswalk de R03, no por número de cláusula):

| Proceso 15288 (por nombre) | Proceso transversal en §16.3 | Veredicto |
| :--- | :--- | :--- |
| Gestión de configuración | Ninguno | **BRECHA G-03 — AUSENTE** |
| Gestión de decisiones | Ninguno | **BRECHA G-04 — AUSENTE** |
| Gestión de riesgos | P07 (FMEA de planta) | Cubierto parcialmente |
| Aseguramiento de la calidad | P02 + P04 | Cubierto parcialmente |
| Verificación / Validación | P02 + §8.3 (suite) | Cubierto parcialmente, sin propietario formal |
| Gestión de la información | P10 (añadido en R01) | Documentado, no implementado |
| Medición | P14 (derivado en R03) | Sin instrumentación |

[DECISIÓN DE PLANTA] Se crean **P15 · Gestión de Configuración** y **P16 · Gestión de Decisiones**, ambos en estado `AUSENTE` en la matriz y **sometidos a la misma precondición física de V-01/V-02**: no se construyen en F0–F2. Su valor en el documento es de trazabilidad, no de ejecución.

Distinción explícita de solapamiento para evitar duplicidad con P03: **P03 Control de Cambios** decide *si* un cambio se aprueba; **P15 Gestión de Configuración** registra *qué* configuración existe y su línea base verificable (hash, versión, relación de elementos). Hoy §16.3 no tiene quién mantenga la línea base, y esa es propiedad de configuración, no de control de cambios.

### 18.3.5 F-05 · Doble propietario en cuatro procesos transversales

[CONFIRMADO] §16.3 asigna propietario conjunto en P01 (Archivero + Oráculo), P05 (Archivero + Operador), P07 (Constructor + Red Team) y P09 (Oráculo + Archivero).

[DECISIÓN DE PLANTA] La responsabilidad debe ser unívoca para ser auditable. Se separa `propietario_individual` (accountable único) de `colaboradores` (informados/consultados):

| Proceso | Propietario declarado v2.8 | Propietario único (v2.9) | Colaboradores | Conflicto e independencia |
| :--- | :--- | :--- | :--- | :--- |
| P01 CAPA | Archivero + Oráculo | **Archivero** | Oráculo | Bajo: el Oráculo ejecuta verificación, no el cierre |
| P05 Proveedores | Archivero + Operador | **Operador** | Archivero | Bajo: el Operador es juez externo del pool |
| P07 Riesgos de planta | Constructor + Red Team | **Red Team** | Constructor | **Alto corregido**: el Constructor era evaluador de su propio FMEA |
| P09 Mantenimiento | Oráculo + Archivero | **Oráculo** | Archivero | Bajo: el Oráculo mantiene el propio instrumento de medición → se registra en P02 |

[CONFIRMADO] El caso P07 era un conflicto de independencia estructural: el Constructor diseña el código (S3) y a la vez mantenía el análisis de riesgos de la planta. Al trasladar la titularidad al Red Team, la independencia queda preservada en el rol, no en la declaración.
[CONFIRMADO] Residual no resuelto: en P09 el Oráculo mantiene la infraestructura **y** es el instrumento de medición (P02). Este solapamiento sigue abierto y se registra como conflicto RACI en §18.4.3 (no bloquea F0).

### 18.3.6 F-06 · Numeración de cláusulas de §16.3 no verificada

[CONFIRMADO] §16.3 cita numeraciones concretas (ISO 9001 §10.2, §7.1.5, §8.5.6, §9.2, §9.3, §8.4, §6.1, §7.2, §7.1.3; ISO 56002 §8.3, §9.2, §9.3, §6.1). Ninguna procede de copia licenciada ni de verificación registrada.

[DECISIÓN DE PLANTA] Coherente con P-c: toda numeración de §16.3 se etiqueta `NUMERACION_NO_VERIFICADA_LICENCIA` en v2.9, y la matriz indexa **por nombre de proceso** cuando la numeración no pueda verificarse. La matriz v1.1 usa cláusula donde ISO 9001:2015 la numeración es de dominio público y estable, y usa nombre de proceso para ISO/IEC/IEEE 15288:2023 e ISO 56001:2024.

---

## 18.4 Brechas derivadas y procesos nuevos de esta ronda

### 18.4.1 Registro de brechas (consolidado R03 + R04)

| ID | Brecha | Norma/proceso que la origina | Proceso asignado | Estado matriz | Trigger de activación | Prioridad |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| G-01 | Aseguramiento independiente de la conformidad sin datos operativos | ISO 9001 §9.2 · 15288 «Aseguramiento de la calidad» | P04 | DOCUMENTADO_NO_IMPLEMENTADO | `eventos_ejecutados_verificados ≥ N` **AND** `≠0` baselines selladas (V-02) | 🟡 ALTA |
| G-02 | Revisión por la dirección sin insumos instrumentados | ISO 9001 §9.3 · ISO 56001 evaluación | P06 | DOCUMENTADO_NO_IMPLEMENTADO | idem G-01 | 🟡 ALTA |
| G-03 | **Gestión de configuración ausente** | 15288 «Gestión de configuración» | **P15 (NUEVO)** | AUSENTE | idem G-01 | 🔴 CRÍTICA |
| G-04 | **Gestión de decisiones ausente** (no hay registro trazable de decisiones del Operador) | 15288 «Gestión de decisiones» | **P16 (NUEVO)** | AUSENTE | idem G-01 | 🔴 CRÍTICA |
| G-05 | Competencia de agentes no verificada | ISO 9001 §7.2 | P08 | DOCUMENTADO_NO_IMPLEMENTADO | idem G-01 | 🟢 MEDIA |
| G-06 | Comunicación y retroalimentación de partes interesadas sin proceso | ISO 9001 §7.4 | P06 (insumo de revisión) | AUSENTE | idem G-01 | 🟢 MEDIA |
| G-07 | Seguimiento y medición sin métricas instrumentadas | ISO 9001 §9.1 | P14 (R03) | AUSENTE | `instrumentos MSA certificados ≥ 1` | 🟡 ALTA |
| G-08 | SPC sin gráficos ni reglas de reacción operativas | NIST/SEMATECH SPC | P14 (R03) | AUSENTE | idem G-07 | 🟢 MEDIA |
| G-09 | Mejora continua sin ciclo demostrable (más allá de CAPA) | ISO 9001 §10.3 | P14 (R03) | AUSENTE | idem G-07 | 🟢 MEDIA |
| G-10 | Operaciones del sistema de innovación sin procedimiento | ISO 56001:2024 | P11 (R03) | AUSENTE | `preregistro con criterio numérico falsable ≥ 1` | 🟡 ALTA |
| G-11 | Orquestación del FSM S1–S6 sin propietario ni contrato de interfaz verificado | DCOR (referencia) · §7.1 | **P17 (NUEVO)** | PARCIALMENTE_CUBIERTO | `fila TRL 3 en verde` | 🔴 CRÍTICA |

[CONFIRMADO] G-01 y G-02 son los dos casos vetados por V-02. Se registran con estado documental y **sin construcción**, que es exactamente lo que el veto exige; el veto no prohíbe que existan en la matriz, prohíbe construirlos sin datos operativos.

### 18.4.2 Procesos nuevos declarados en R04

| ID | Proceso | Propietario único | Entrada | Salida | Evidencia exigida | Estado | Trigger |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P15 | Gestión de Configuración | Archivero | Elementos de configuración (DUT, planta, config, Golden Set) | Línea base con hash SHA-256 + relación de elementos + estado de versión | `logs/configuracion/linea_base.json` con hash y timestamp UTC | AUSENTE | G-01 |
| P16 | Gestión de Decisiones | Archivero | Decisión del Operador con contexto y alternativas evaluadas | Registro de decisión inmutable con justificación y trazabilidad a requisito | `logs/decisiones/{id}.json` con hash + timestamp UTC | AUSENTE | G-01 |
| P17 | Orquestación del FSM S1–S6 | Archivero | Contratos inmutables de §7.1 | Transición de estado con gate evaluado y registrado | `logs/fsm/{ciclo}_{transicion}.json` con veredicto y hash | PARCIALMENTE_CUBIERTO | TRL 3 verde |

### 18.4.3 Conflictos RACI residuales (no bloquean F0)

| # | Conflicto | Procesos implicados | Gravedad | Mitigación registrada | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| K-01 | El Oráculo mantiene la infraestructura y es el instrumento de medición | P09 ↔ P02 | Media | Certificado MSA independiente sobre el propio Oráculo (P02) | [PENDIENTE] |
| K-02 | El Red Team ejecuta la auditoría y a la vez actuó en S3 como constructor del candidato | P04 ↔ FSM S3 | Media | Auditoría de S3 solo por el Red Team del ciclo, no del candidato evaluado | [PENDIENTE] |
| K-03 | El Archivero es propietario de P01, P03, P10, P15, P16 y P17 | capacidad | Alta (TOC) | Registrado en §17.5.2 (restricción de capacidad); no se resuelve por declaración | [CONFIRMADO] abierto |

---

## 18.5 MATRIZ DE TRAZABILIDAD NORMATIVA v1.1 (estado real, audit-ready)

### 18.5.1 Esquema obligatorio de fila (extiende §16.4: 14 → 19 campos)

| # | Campo | Tipo | Origen | Obligatorio | Default | Valor en las 29 filas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `requisito_id` | string | §16.4 | Sí | — | R01…R29 |
| 2 | `norma_fuente` | enum | §16.4 | Sí | — | ISO 9001:2015, ISO 56001:2024, ISO 56002:2019, ISO/IEC/IEEE 15288:2023, NIST/SEMATECH SPC, AIAG MSA, DFSS/DMADV, APICS DCOR |
| 3 | `clausula` | string | §16.4 | Sí | — | Numérica ISO 9001; **nombre de proceso** en 15288/ISO 56001 (F-06) |
| 4 | `tipo_requisito` | enum | **NUEVO** | Sí | — | `SHALL` \| `RECOMENDACION` \| `GUIA` |
| 5 | `proceso_responsable` | enum | §16.4 | Sí | — | P01–P17 |
| 6 | `propietario_individual` | enum | **NUEVO** | Sí | — | Archivero, Oráculo, Constructor, Red Team, Operador |
| 7 | `procedimiento_operativo` | ruta | §16.4 | Sí | — | En todas: `null` — razón: no existe procedimiento escrito aprobado |
| 8 | `control_preventivo` | string | §16.4 | Sí | — | Ver tabla M-B |
| 9 | `control_detectivo` | string | §16.4 | Sí | — | Ver tabla M-B |
| 10 | `evidencia_exigida` | ruta/schema | §16.4 | Sí | — | Ver tabla M-B |
| 11 | `prueba_verificacion` | string | §16.4 | Sí | — | Ver tabla M-B |
| 12 | `criterio_aceptacion` | string | §16.4 | Sí | **`null` prohibido de rellenar por la IA** | `null` — razón: requiere Operador (P-e, V-05) |
| 13 | `direccion_optimizacion` | enum | **NUEVO (V-05)** | Sí | **sin default** | `max` \| `min` \| `null`; `null` ⇒ `NO_EVALUABLE` |
| 14 | `tolerancia_regresion` | numérico | **NUEVO (V-05)** | Sí | **sin default** | `null` en las 29 filas — razón: baseline `NO_VALIDADO` |
| 15 | `baseline_hash_sha256` | hash | **NUEVO (V-03/P-b)** | Sí | **sin default** | `null` en las 29 filas — razón: `golden_set.hash_sha256 = PENDIENTE_DE_GENERAR` |
| 16 | `trigger_activacion` | predicado | **NUEVO (V-01/V-02)** | Sí | — | Predicado booleano sobre variables instrumentadas |
| 17 | `estado_conformidad` | enum | §16.4 | Sí | — | 5 estados de §16.4 |
| 18 | `ultima_verificacion` | ISO-8601 | §16.4 | Sí | — | `null` en las 29 filas — razón: ninguna verificación ejecutada |
| 19 | `version_matriz` | string | §16.4 | Sí | — | `1.1` |

[CONFIRMADO] `descripcion` (campo 4 de §16.4) se **externaliza** a `logs/diccionario_clausulas.json` para no duplicar paráfrasis 29 veces; la fila referencia la cláusula y el diccionario conserva la paráfrasis con marca `PARAFRASIS_NO_VERIFICADA_LICENCIA`. Balance: 14 − 1 + 6 = **19 campos**.

### 18.5.2 Tabla M-A — Identificación del requisito (29 filas)

| ID | requisito_id | norma_fuente | clausula | tipo_requisito | proceso_responsable | propietario_individual | estado_conformidad |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| R01 | ISO9001_4.4.1 | ISO 9001:2015 | 4.4.1 | SHALL | P10 | Archivero | PARCIALMENTE_CUBIERTO |
| R02 | ISO9001_5.3 | ISO 9001:2015 | 5.3 | SHALL | P10 | Archivero | DOCUMENTADO_NO_IMPLEMENTADO |
| R03 | ISO9001_6.1 | ISO 9001:2015 | 6.1 | SHALL | P07 | Red Team | PARCIALMENTE_CUBIERTO |
| R04 | ISO9001_7.1.3 | ISO 9001:2015 | 7.1.3 | SHALL | P09 | Oráculo | PARCIALMENTE_CUBIERTO |
| R05 | ISO9001_7.1.5 | ISO 9001:2015 | 7.1.5 | SHALL | P02 | Oráculo | PARCIALMENTE_CUBIERTO |
| R06 | ISO9001_7.2 | ISO 9001:2015 | 7.2 | SHALL | P08 | Archivero | DOCUMENTADO_NO_IMPLEMENTADO |
| R07 | ISO9001_7.4 | ISO 9001:2015 | 7.4 | SHALL | P06 | Operador | AUSENTE |
| R08 | ISO9001_7.5 | ISO 9001:2015 | 7.5 | SHALL | P10 | Archivero | DOCUMENTADO_NO_IMPLEMENTADO |
| R09 | ISO9001_8.4 | ISO 9001:2015 | 8.4 | SHALL | P05 | Operador | PARCIALMENTE_CUBIERTO |
| R10 | ISO9001_8.5.6 | ISO 9001:2015 | 8.5.6 | SHALL | P03 | Archivero | DOCUMENTADO_NO_IMPLEMENTADO |
| R11 | ISO9001_8.7 | ISO 9001:2015 | 8.7 | SHALL | P01 | Archivero | PARCIALMENTE_CUBIERTO |
| R12 | ISO9001_9.1 | ISO 9001:2015 | 9.1 | SHALL | P14 | Oráculo | AUSENTE |
| R13 | ISO9001_9.2 | ISO 9001:2015 | 9.2 | SHALL | P04 | Red Team | DOCUMENTADO_NO_IMPLEMENTADO |
| R14 | ISO9001_9.3 | ISO 9001:2015 | 9.3 | SHALL | P06 | Operador | DOCUMENTADO_NO_IMPLEMENTADO |
| R15 | ISO9001_10.2 | ISO 9001:2015 | 10.2 | SHALL | P01 | Archivero | PARCIALMENTE_CUBIERTO |
| R16 | ISO9001_10.3 | ISO 9001:2015 | 10.3 | SHALL | P14 | Oráculo | AUSENTE |
| R17 | ISO56001_Auditoria_Interna | ISO 56001:2024 | Auditoría interna (nombre de proceso; numeración NUMERACION_NO_VERIFICADA_LICENCIA) | SHALL | P04 | Red Team | DOCUMENTADO_NO_IMPLEMENTADO |
| R18 | ISO56001_Operaciones | ISO 56001:2024 | Operaciones del sistema de innovación (nombre de proceso) | SHALL | P11 | Archivero | AUSENTE |
| R19 | ISO56002_Guia | ISO 56002:2019 | Guía completa (sin cláusula exigible) | GUIA | — | Operador | NO_APLICABLE_JUSTIFICADO |
| R20 | ISO15288_Gestion_Configuracion | ISO/IEC/IEEE 15288:2023 | Gestión de configuración (nombre de proceso) | SHALL | P15 | Archivero | AUSENTE |
| R21 | ISO15288_Gestion_Decisiones | ISO/IEC/IEEE 15288:2023 | Gestión de decisiones (nombre de proceso) | SHALL | P16 | Archivero | AUSENTE |
| R22 | ISO15288_Verificacion | ISO/IEC/IEEE 15288:2023 | Verificación (nombre de proceso) | SHALL | P13 | Oráculo | PARCIALMENTE_CUBIERTO |
| R23 | ISO15288_Validacion | ISO/IEC/IEEE 15288:2023 | Validación (nombre de proceso) | SHALL | P13 | Oráculo | PARCIALMENTE_CUBIERTO |
| R24 | ISO15288_Gestion_Riesgos | ISO/IEC/IEEE 15288:2023 | Gestión de riesgos (nombre de proceso) | SHALL | P07 | Red Team | PARCIALMENTE_CUBIERTO |
| R25 | ISO15288_Aseguramiento_Calidad | ISO/IEC/IEEE 15288:2023 | Aseguramiento de la calidad (nombre de proceso) | SHALL | P04 | Red Team | DOCUMENTADO_NO_IMPLEMENTADO |
| R26 | DCOR_5_Bloques | APICS DCOR | Plan/Research/Design/Integrate/Amend (edición no declarada) | RECOMENDACION | P17 | Archivero | PARCIALMENTE_CUBIERTO |
| R27 | NIST_SPC_Graficos_Control | NIST/SEMATECH SPC | Gráficos de control y reglas de reacción | RECOMENDACION | P14 | Oráculo | AUSENTE |
| R28 | AIAG_MSA_Estudios | AIAG MSA | Estudios de sistemas de medición | RECOMENDACION | P02 | Oráculo | PARCIALMENTE_CUBIERTO |
| R29 | DFSS_PreRegistro_DFMEA_Cpk | DFSS / DMADV | Pre-registro, DFMEA, Cpk | RECOMENDACION | P07 | Red Team | DOCUMENTADO_NO_IMPLEMENTADO |

[CONFIRMADO] Distribución derivada de M-A, conteo directo sobre las 29 filas:

| Estado | Nº | Filas |
| :--- | :--- | :--- |
| IMPLEMENTADO_VERIFICADO | **0** | — |
| DOCUMENTADO_NO_IMPLEMENTADO | 9 | R02, R06, R08, R10, R13, R14, R17, R25, R29 |
| PARCIALMENTE_CUBIERTO | 12 | R01, R03, R04, R05, R09, R11, R15, R22, R23, R24, R26, R28 |
| AUSENTE | 7 | R07, R12, R16, R18, R20, R21, R27 |
| NO_APLICABLE_JUSTIFICADO | 1 | R19 |

[CONFIRMADO] `procedimiento_operativo = null` en 29/29 filas. Razón: no existe ningún procedimiento escrito y aprobado en el repositorio; los procesos de §16.3 están descritos en el Documento Maestro, que no es un procedimiento operativo. Esta es la razón estructural de que **ninguna** fila pueda salir de estado no-verde: sin procedimiento, sin evidencia, sin hash.

[CONFIRMADO] Justificación de R19 = NO_APLICABLE_JUSTIFICADO: ISO 56002:2019 es guía (should), no genera requisitos auditables (F-01). Se conserva en la matriz para que la decisión de no exigibilidad sea trazable, no para contarla como cobertura.

---

**Corte de continuidad:** sigue en **Tabla M-B — Controles, evidencia y prueba de verificación (filas R01…R29)**, luego **Tabla M-C — Control de la propia matriz** (`direccion_optimizacion`, `tolerancia_regresion`, `baseline_hash_sha256`, `trigger_activacion`, `ultima_verificacion`, `version_matriz`), **§18.6 Plan Maestro reescrito por triggers (corrección V-06)** y **§18.7 Tabla DECISIONES A CERRAR**.