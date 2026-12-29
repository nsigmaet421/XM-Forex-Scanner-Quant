# T1 - Arquitecto del Sistema de Gestion Industrial - Iter 03
- Fase: DIVERGENCIA
- UTC: 2026-12-29T03:27:33Z
- Proveedor: 100milionseek
- Tokens in: 40,766
- Tokens out: 21,011
- Gate: APROBADO
- Ratio artefacto: 0.775
- Filas tabla: 178
- Status: OK

---

# RONDA 03 | T1 — ARQUITECTO DEL SISTEMA DE GESTIÓN INDUSTRIAL

## Capa nueva de esta ronda: CROSSWALK NORMATIVO POR NOMBRE DE PROCESO → BRECHAS DERIVADAS → MATRIZ DE TRAZABILIDAD EN ESTADO REAL

**Qué añade la Ronda 03 respecto a R01/R02:**

| Ronda | Operación epistémica | Instrumento producido |
| :--- | :--- | :--- |
| R01 | Inventariar + Aplicar | Solapamientos, P10 nuevo, SIPOC de P01/P03/P10 |
| R02 | Analizar | Vigencia documental, verbatim no verificado, umbrales como propuesta |
| **R03** | **Sintetizar + Verificar** | Crosswalk norma→proceso por nombre, P11–P14 derivados, conflictos RACI, matriz en estado real, meta-prueba |

**Regla de honestidad aplicada en toda la ronda** [DECISIÓN DE PLANTA]: ningún número de cláusula se cita como texto normativo. Se cita **nombre de proceso** o **número de cláusula como identificador de navegación**, nunca como cita textual. Todo valor umérico de umbral lleva columna `naturaleza` con uno de: `NORMA_SHALL` | `DERIVADO_MATEMÁTICO` | `PRÁCTICA_INDUSTRIAL` | `PROPUESTA_PENDIENTE_CALIBRACIÓN` | `DECISIÓN_OPERADOR`.

---

## §17.1 Estado de vigencia documental (heredado de R02, consolidado)

[DECISIÓN DE PLANTA] La Planta **no dispone** de las ediciones en su poder. Declarar conformidad sin ejemplar controlado es teatro de calidad (§16.1).

| Norma | Edición declarada en v2.8 | Edición que la Planta puede verificar | ¿Ejemplar controlado en poder de la Planta? | Riesgo de vigencia |
| :--- | :--- | :--- | :--- | :--- |
| ISO 9001 | 2015 | solo identificación de cláusulas | NO | **ALTO** — revisión del estándar en curso con publicación posible en 2026; la Planta declara edición usada y no asume vigencia |
| ISO 56001 | 2024 | solo estructura HS genérica | NO | medio |
| ISO 56002 | 2019 | solo título | NO | bajo |
| ISO/IEC/IEEE 15288 | 2023 | solo nombres de proceso | NO | medio — nombres de proceso pueden diferir respecto a 2015 |
| ISO 16290 | 2013 | solo escalera TRL | NO | bajo |
| APICS DCOR | **versión no declarada en v2.8** | — | NO | **ALTO** — el organismo editor se disolvió en fusión (2014); el modelo no tiene cadencia de revisión verificada. Ver §17.2 nota G-01 |
| AIAG MSA | **edición no declarada** | — | NO | medio — hay dos vías (4ª ed. AIAG y armonización AIAG-VDA) con criterios distintos |
| NIST/SEMATECH e-Handbook | **no declarada** | — | NO | medio — documento electrónico vivo, sin versión fija |

**G-01 (hallazgo de gobernanza, `[CONFIRMADO]` como defecto documental, `[PENDIENTE]` de verificación externa):** v2.8 cifra la gobernanza de procesos I+D sobre un modelo de referencia de cadena de diseño (`DCOR`) cuya edición y vigencia no declara, y cuyo organismo emisor dejó de existir como entidad independiente. No es motivo para abandonar el modelo; **sí** es motivo para declararlo como *referencia de arquitectura de proceso adoptada [DECISIÓN DE PLANTA]*, no como *norma de conformidad*. Los cinco bloques Plan→Research→Design→Integrate→Amend son `[DECISIÓN DE PLANTA]`, no `[CONFIRMADO]` normativo.

---

## §17.2 Crosswalk norma → proceso por NOMBRE de proceso (instrumento nuevo)

Objetivo: derivar el conjunto de procesos exigidos **desde las normas**, no desde la lista cómoda P01–P09. Toda fila con cobertura `NO CUBIERTO` genera candidato a proceso nuevo (§17.3).

| # | Proceso normativo (por nombre) | Norma / grupo | Proceso Planta asignado | Cobertura | Observación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Requisitos del producto/servicio y su revisión | ISO 9001 §8.2 | S1 PLAN + P03 | PARCIAL | falta revisión formal de requisitos y registro de cambios de requisito |
| 2 | Diseño y desarrollo: planificación, entradas, controles, salidas, cambios | ISO 9001 §8.3 | S3 DESIGN | **PARCIAL** | no hay registro de revisión de diseño ni separación verificación/validación |
| 3 | Control de cambios | ISO 9001 §8.5.6 | P03 | DOCUMENTADO | sin registro de artefacto |
| 4 | **Gestión de la Configuración** (identificación de ítems de configuración, líneas base, contabilidad de estado, auditorías de configuración) | ISO 15288 (Technical Management) | **NO CUBIERTO** | ← P11 | P03 solo cubre cambio, no línea base ni contabilidad de estado |
| 5 | **Gestión de Decisiones** (establecer alternativas, criterios, selección, registro) | ISO 15288 (Technical Management) | **NO CUBIERTO** | ← P12 | §7.3 exige `[DECISIÓN] Operador` sin artefacto de decisión |
| 6 | **Gestión de la Información** (procedencia, integridad, custodia, acceso) | ISO 15288 (Technical Management) | parcial vía P10 | ← P13 | `golden_set_access.json` se nombra en §8.2 pero **no tiene propietario** → control huérfano |
| 7 | **Medición** (definición, recolección, análisis, validez del dato) | ISO 15288 (Technical Management) + ISO 9001 §9.1.1 | **NO CUBIERTO** | ← P14 | el catálogo de métricas Q/P no tiene propietario de definición |
| 8 | Aseguramiento de la calidad | ISO 15288 (Technical Management) + ISO 9001 §9.2 | P04 | DOCUMENTADO | ver conflicto de independencia §17.5 |
| 9 | Gestión de Riesgos | ISO 15288 (Technical Management) + ISO 9001 §6.1 | P07 | DOCUMENTADO | FMEA de DUT ≠ FMEA de planta (ya señalado en §16.7) |
| 10 | Gestión de la Infraestructura | ISO 15288 (Organizational) + ISO 9001 §7.1.3 | P09 | DOCUMENTADO | sin inventario |
| 11 | Gestión de Recursos Humanos / competencia | ISO 15288 (Organizational) + ISO 9001 §7.2 | P08 | DOCUMENTADO | matriz de competencia inexistente |
| 12 | Gestión del Conocimiento | ISO 15288 (Organizational) | P10 + Archivero | PARCIAL | `BITACORA_KAIZEN` como soporte, sin ciclo de conocimiento |
| 13 | Gestión de la Calidad del Sistema (procesos, interacciones) | ISO 9001 §4.4 | v2.8 completo | DOCUMENTADO | este documento; sin evidencia |
| 14 | Seguimiento y medición de recursos de medición | ISO 9001 §7.1.5 | P02 | DOCUMENTADO | sin certificado ni protocolo |
| 15 | Control de salidas no conformes | ISO 9001 §8.7 | P01 | DOCUMENTADO | solapa con CAPA: separar contención (8.7) de corrección (10.2) |
| 16 | **Propiedad del cliente / de proveedor externo** (identificación, verificación, protección, salvaguarda) | ISO 9001 §8.5.3 | **NO CUBIERTO explícitamente** | ← P13 | el Golden Set es dato del Operador: aplicabilidad `[HIPÓTESIS]`, decisión de mapeo `[DECISIÓN DE PLANTA]` |
| 17 | Satisfacción del cliente | ISO 9001 §9.1.2 | P06 (revisión por dirección) | `NO_APLICABLE_JUSTIFICADO` **a confirmar** | único cliente = Operador; canal = P06. Requiere aprobación del Operador |
| 18 | Mejora continua | ISO 9001 §10.3 | P01+P06+Kaizen | PARCIAL | sin registros |
| 19 | Operación de innovación (iniciativas, portafolio, exploración) | ISO 56001 (Operación) | S2/S3 + doble vía §B.16 | PARCIAL | monitor de agotamiento §B.15 no tiene propietario |
| 20 | Definición de TRL y evidencia por nivel | ISO 16290 | §5.4 | PARCIAL | la escalera existe; el salto TRL 2→7 es evidencia de ausencia de control |

---

## §17.3 Procesos derivados por crosswalk: P11–P14

[DECISIÓN DE PLANTA] Todo proceso aquí listado nace de una fila `NO CUBIERTO` del crosswalk, no de preferencia de diseño. Justificación, riesgo si se implementa y método de validación en cada caso (instrucción rectora §16.9).

| ID | Proceso | Anclaje normativo | Brecha demostrable que lo origina | Riesgo si NO se implementa | Método de validación del propio proceso |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **P11** | Gestión de la Configuración y Líneas Base | ISO 15288 (Configuration Management) + ISO 9001 §8.5.6 | C24 (drift de IDs entre README/main/config/dashboard) es la firma empírica de ausencia de línea base; `baseline_inmutable.json` no tiene propietario ni procedimiento de sellado | "mejora" indefinida: cero referencias comparables | Prueba: conseguir reproducir desde cero los 4 artefactos de una versión y verificar hash idéntico `[PENDIENTE]` |
| **P12** | Gestión de Decisiones de Promoción | ISO 15288 (Decision Management) + ISO 9001 §9.3 | §7.3 nombra dos `[DECISIÓN] Operador` y §7.3 kill-switch; ningún registro de decisión existe en el inventario de logs de v2.8 | promoción por inercia: el candado 3 de §8.1 es prosa sin acta | Inyección de decisión conocida → acta generada con hash de evidencia citada |
| **P13** | Custodia y Procedencia de Datos de Medición (Golden Set) | ISO 9001 §8.5.3 (`[HIPÓTESIS]` aplicabilidad) + §7.5.3 + ISO 15288 (Information Management) | `golden_set_access.json` y límite `N` se declaran en §8.2 **sin propietario**; `hash_sha256 = PENDIENTE_DE_GENERAR`; el Operador fija `N` (no la Planta) | DSR/PBO son inválidos si el conjunto pudo ser visto o alterado: la corrección por multiplicidad deja de proteger | Auditoría de acceso: toda lectura del Golden Set trazable a decisión de promoción; prueba de alteración detectada por hash |
| **P14** | Medición, Análisis y Evaluación | ISO 15288 (Measurement) + ISO 9001 §9.1.1 | C19 (disponibilidad constante, objetivo inconsistente en dashboard) = métrica sin definición controlada; catálogo Q01–Q21/P01–P08 sin propietario de definición | métricas no auditables; imposible distinguir defecto de instrumento de defecto de proceso | MSA de la definición de métrica: dos agentes calculan la misma métrica desde el mismo artefacto → coincidencia exacta |

**Candidatos evaluados y NO promovidos a proceso** (evitar complejidad aspiracional):

| Candidato | Por qué no se crea proceso | Dónde se aloja |
| :--- | :--- | :--- |
| Gestión de Portafolio (15288 Organizational) | una sola línea de prototipos; el monitor de agotamiento (§B.15) ya cubre la decisión de Gen 2 | se asigna propietario en P12/P14, no se crea proceso |
| Gestión de la Comunicación (ISO 9001 §7.4) | comunicación unidireccional Planta→Operador canalizada por P06 | P06 |
| Gestión de Adquisiciones (15288 Agreement/Acquisition) | no hay adquisición externa de servicios más allá del pool de proveedores | P05 |

---

## §17.4 Registro de interfaces críticas (N2 entre procesos)

[DECISIÓN DE PLANTA] Toda interfaz tiene **un** artefacto, **un** productor y una **condición de aceptación**. Si la condición no es verificable, la interfaz no es contrato.

| # | Productor → Consumidor | Artefacto de interfaz | Condición de aceptación de la interfaz | Estado v2.8 |
| :--- | :--- | :--- | :--- | :--- |
| I-01 | P14 → todos | `catalogo_metricas.json` (definición, dirección, tolerancia, fuente) | toda métrica del dashboard resuelve a una definición con versión y hash | AUSENTE |
| I-02 | P02 → P14 | `logs/msa/{instrumento}_{fecha}.json` | certificado vigente antes de leer el instrumento en una decisión | AUSENTE |
| I-03 | P11 → P03 | línea base sellada + estado de configuración | todo cambio referencia la línea base sobre la que se evalúa | AUSENTE |
| I-04 | P03 → P13 | registro de cambio con evaluación de impacto | ningún cambio toca datos del Golden Set sin registro P03 | AUSENTE |
| I-05 | P13 → P12 | `golden_set_access.json` + consumo del cupo N | decisión de promoción cita el número de consulta | AUSENTE |
| I-06 | P01 → P11/P03 | registro CAPA con acción preventiva | toda CAPA cerrada genera cambio de procedimiento o test de regresión | AUSENTE |
| I-07 | P07 → P01 | modo de fallo residual con RPN | RPN residual > umbral abre CAPA | AUSENTE |
| I-08 | P08 → P04 | matriz de competencia verificada | auditor ejecuta solo requisitos cuya competencia está verificada | AUSENTE |
| I-09 | P05 → P14 | ficha proveedor + desempeño | métrica con fuente externa requiere SLA vigente | AUSENTE |
| I-10 | P09 → P02 | inventario de infraestructura | instrumento no inventariado no puede emitir certificado | AUSENTE |
| I-11 | P04 → P06 | informe de auditoría | revisión por dirección sin informe de auditoría no es válida | AUSENTE |
| I-12 | P10 → todos | `logs/evidencias/index.json` | todo puntero resuelve a artefacto existente con hash y timestamp | AUSENTE (C26 lo confirma: logs excluidos) |

---

## §17.5 Cobertura RACI, conflictos de independencia y restricción de capacidad

### 17.5.1 Hallazgos de conflicto (no son opinión, son propiedad del grafo de asignación §16.3)

| # | Conflicto | Procesos | Naturaleza | Reasignación propuesta | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| K-01 | **Red Team es auditor (P04), co-propietario de riesgos (P07) y evaluador del gate S3** | P04, P07, S3 | quien propone la mitigación de riesgo la audita | Red Team mantiene P04 como propietario único y **sale** del P07: propietario pasa a Constructor; Red Team queda como revisor no-propietario | [PENDIENTE aprobación Operador] |
| K-02 | **Archivero es propietario de P03 (control de cambios) y custodio de la ejecución del cambio** | P03, P10 | segregación de funciones: quien propone no aprueba | Archivero **no** aprueba cambios que él mismo registra; aprobación de P03 al Operador con verificación previa de Red Team | [PENDIENTE] |
| K-03 | **Oráculo es propietario de P02 (MSA) y dueño del instrumento certificado** | P02 | autocertificación de instrumento | certificación cruzada: Oráculo certifica la Regression Suite; Red Team certifica el Oráculo | [PENDIENTE] |
| K-04 | **`golden_set_access.json` es control sin propietario** | §8.2 | control huérfano | asignar a **P13**; el límite `N` sigue siendo del Operador y **no se rellena** | [PENDIENTE] |
| K-05 | **El sellado de `baseline_inmutable.json` no tiene propietario ni procedimiento** | §8.2 | evidencia sin proceso | triple llave: Archivero custodia, Red Team verifica, Operador aprueba | [PENDIENTE] |

### 17.5.2 Restricción de capacidad (TOC sobre el propio sistema de gestión)

[DECISIÓN DE PLANTA] Sin instrumentar (no hay registro de carga aún), la asignación actual en §16.3 concentra en el Archivero: P03, P05, P08, P10 + estados S1/S6 + registro central de evidencias + custodia de hashes. Es un **candidato a cuello de botella** y, más grave, **un punto único de fallo de la cadena de evidencia**: si el custodio del hash no dispone de evidencia (C26), la conformidad de **todos** los procesos cae simultáneamente.

| Proceso | Propietario v2.8 | Procesos por propietario | Riesgo estructural | Mitigación propuesta |
| :--- | :--- | :--- | :--- | :--- |
| P01, P10 | Archivero | P01, P03, P05, P08, P10 (+custodia) | 5 procesos + cadena de custodia | mover P08 (competencia) a propietario distinto; P10 asumida por P14 (información = dato gestionado) |
| P02, P09 | Oráculo | 2 | autocertificación (K-03) | certificación cruzada |
| P04, P07 | Red Team | 2 | independencia (K-01) | sólo P04 |
| P03, P05, P06, P08 | — | — | P06 Operador (correcto) | — |

**Cobertura de responsabilidades con la propuesta:** ningún proceso sin propietario, ningún propietario con > 3 procesos, ningún auditor sobre proceso propio. Validación de la propuesta: comprobación automática del grafo en cada auditoría interna (P04) — criterio numérico: `0` procesos sin propietario, `0` conflictos auditor-auditado.

---

## §17.6 Criterios numéricos: derivación y naturaleza

[DECISIÓN DE PLANTA] Ningún umbral entra a la matriz de trazabilidad sin columna `naturaleza`. Los valores marcados `PROPUESTA` **no son conformidad**: se calibran con datos reales de TRL 3–6.

| Proceso | Criterio | Valor | Naturaleza | Derivación / anclaje | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P02 | %GRR (estudio de variación) | ≤ 10% aceptable · 10–30% condicional · > 30% inaceptable | PRÁCTICA_INDUSTRIAL (MSA) | jerarquía estándar de aceptabilidad | [PENDIENTE verificación verbatim edición] |
| P02 | ndc (categorías distintas) | ≥ 5 | PRÁCTICA_INDUSTRIAL (MSA) | ndc = 1,41 × (PV/GRR) | [PENDIENTE] |
| P02 | Concordancia entre evaluadores (atributos) | Kappa ≥ 0,90 excelente · ≥ 0,75 bueno | PRÁCTICA_INDUSTRIAL | acuerdo entre evaluadores | [PENDIENTE edición AIAG-VDA] |
| P02 | Recalibración | se dispara por **evento** (cambio mayor P03, CAPA que toque instrumento), no por fecha | DECISIÓN DE PLANTA | el disparador es verificable; el calendario no | [PROPUESTA] |
| P14 | Capacidad de proceso Cpk | ≥ 1,33 ⇒ **63 ppm** bilaterales | DERIVADO_MATEMÁTICO | Cpk = min(USL−μ, μ−LSL)/(3σ); ppm = 2·Φ(−3·Cpk)·10⁶ → 2·Φ(−4)=6,33×10⁻⁵ | [CONFIRMADO como cálculo; umbral es práctica DFSS] |
| P14 | Equivalentes de referencia | Cpk 1,00 ⇒ 4,55% (45 500 ppm); 1,33 ⇒ 63 ppm; 1,67 ⇒ 0,57 ppm | DERIVADO_MATEMÁTICO | misma fórmula | [CONFIRMADO como cálculo] |
| P14 | Gráfico de control: tasa de falsa alarma por punto (3σ, un solo límite bilateral) | 0,27% ⇒ ARL₀ = 370,4 puntos | DERIVADO_MATEMÁTICO | ARL₀ = 1/α, α = 0,0027 | [CONFIRMADO como cálculo] |
| P14 | Regla de reacción | las reglas de occidente/Nelson se fijan por escrito antes de T18; **no se añaden reglas ad hoc** | DECISIÓN DE PLANTA | evita ajustizaje post hoc | [PROPUESTA] |
| P01 | Cobertura de explicación de rechazos | = 100% | DECISIÓN DE PLANTA (§8.4, ya declarada) | `rechazos_con_log / (evaluaciones_totales − aceptados − errores) ` | [CONFIRMADO como decisión; sin evidencia] |
| P01 | Cierre de CAPA | plazo ≤ 5 días hábiles por clase; reaparición de la misma causa en 3 ciclos ⇒ reapertura con causa raíz inválida | PROPUESTA_PENDIENTE_CALIBRACIÓN | sin línea base de cierres | [PENDIENTE] |
| P04 | Cobertura de cláusulas aplicables con evidencia por ciclo | ≥ 90% | PROPUESTA_PENDIENTE_CALIBRACIÓN | hoy 0% | [PENDIENTE] |
| P04 | Hallazgos mayores abiertos | 0 mayores abiertos > 30 días al cierre del ciclo | PROPUESTA | — | [PENDIENTE] |
| P07 | RPN residual de planta | ≤ 100 | DECISIÓN DE PLANTA (heredada §5.5, ya declarada para DFMEA de DUT) | se extiende al FMEA de planta | [PENDIENTE de aplicar al FMEA de planta] |
| P11 | Reproducibilidad de línea base | hash de los 4 artefactos idéntico al reconstruir la versión | DECISIÓN DE PLANTA | es el único criterio verificado por C24 | [PENDIENTE] |
| P13 | Consumo de cupo del Golden Set | ≤ N, con **N fijado por el Operador** | DECISIÓN DEL OPERADOR | la Planta **no** rellena el valor | [PENDIENTE] (`N` ausente) |
| Todos | Retención de evidencia | ≥ duración de la generación + 1 año, con hash y timestamp | PROPUESTA | referido al ciclo SDCA de 4 semanas | [PENDIENTE] |

---

## §17.7 MATRIZ DE TRAZABILIDAD v1.0 — en estado real (audit-ready)

[DECISIÓN DE PLANTA] La matriz no enumera conformidades; enumera **el estado verificado a 2026-12-29**. Base empírica del estado: §13.1 (cero eventos, bench documentados son de simulación), §B.2 C26 (logs excluidos del repositorio), §8.2 (`hash_sha256 = PENDIENTE_DE_GENERAR`). **Ninguna fila puede marcarse `IMPLEMENTADO_VERIFICADO` sin evidencia accesible.**

### 17.7.1 Esquema obligatorio de fila (extiende §16.4)

```json
{
  "requisito_id": "ISO9001_7.1.5",
  "norma_fuente": "ISO 9001:2015",
  "referencia": "7.1.5",
  "verificacion_verbatim": "PENDIENTE | VERIFICADO_CONTRA_EJEMPLAR",
  "descripcion_parafraseada": "…",
  "proceso_responsable": "P02",
  "evidencia_exigida": "logs/msa/{instrumento}_{fecha}.json",
  "evidencia_existente": null,
  "estado_conformidad": "AUSENTE",
  "ultima_verificacion": null,
  "baseline_hash_sha256": null,
  "criterio_aceptacion": "…",
  "version_matriz": "1.0"
}
```

### 17.7.2 Matriz (23 filas)

| requisito_id | Norma | Referencia | Proceso | Evidencia existente | Estado | Verific. verbatim |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| ISO9001_4.4 | ISO 9001:2015 | 4.4 | P00 (v2.8) | v2.8 (este documento) | DOCUMENTADO_NO_IMPLEMENTADO | PENDIENTE |
| ISO9001_6.1 | ISO 9001:2015 | 6.1 | P07 | null | AUSENTE | PENDIENTE |
| ISO9001_7.1.3 | ISO 9001:2015 | 7.1.3 | P09 | null | AUSENTE | PENDIENTE |
| ISO9001_7.1.5 | ISO 9001:2015 | 7.1.5 | P02 | null | AUSENTE | PENDIENTE |
| ISO9001_7.2 | ISO 9001:2015 | 7.2 | P08 | null | AUSENTE | PENDIENTE |
| ISO9001_7.5 | ISO 9001:2015 | 7.5 | P10 | null (C26: logs excluidos) | AUSENTE | PENDIENTE |
| ISO9001_8.3.4 | ISO 9001:2015 | 8.3.4 | S3 DESIGN | decisión Red Team sin artefacto | DOCUMENTADO_NO_IMPLEMENTADO | PENDIENTE |
| ISO9001_8.4 | ISO 9001:2015 | 8.4 | P05 | null | DOCUMENTADO_NO_IMPLEMENTADO | PENDIENTE |
| ISO9001_8.5.3 | ISO 9001:2015 | 8.5.3 | P13 | hash `PENDIENTE_DE_GENERAR` | AUSENTE | PENDIENTE |
| ISO9001_8.5.6 | ISO 9001:2015 | 8.5.6 | P03 | null | DOCUMENTADO_NO_IMPLEMENTADO | PENDIENTE |
| ISO9001_8.7 | ISO 9001:2015 | 8.7 | P01 | null | DOCUMENTADO_NO_IMPLEMENTADO | PENDIENTE |
| ISO9001_9.1.1 | ISO 9001:2015 | 9.1.1 | P14 | dashboard con métricas inconsistentes (C19) | AUSENTE | PENDIENTE |
| ISO9001_9.2 | ISO 9001:2015 | 9.2 | P04 | null | AUSENTE | PENDIENTE |
| ISO9001_9.3 | ISO 9001:2015 | 9.3 | P06 | null | AUSENTE | PENDIENTE |
| ISO9001_10.2 | ISO 9001:2015 | 10.2 | P01 | null | AUSENTE | PENDIENTE |
| ISO15288_CONFIG | ISO/IEC/IEEE 15288:2023 | Configuration Management | P11 | null | AUSENTE | PENDIENTE |
| ISO15288_DECDEC | ISO/IEC/IEEE 15288:2023 | Decision Management | P12 | null | AUSENTE | PENDIENTE |
| ISO15288_MEAS | ISO/IEC/IEEE 15288:2023 | Measurement | P14 | null | AUSENTE | PENDIENTE |
| ISO56001_OPER | ISO 56001:2024 | Operación | S2/S3 | pre-registro definido, no ejecutado | PARCIALMENTE_CUBIERTO | PENDIENTE |
| ISO16290_TRL | ISO 16290:2013 | Escalera TRL | §5.4 | salto TRL 2→7 documentado (§B.8) | PARCIALMENTE_CUBIERTO | PENDIENTE |
| AIAGMSA_GRR | AIAG MSA | Estudio GRR | P02 | null | AUSENTE | PENDIENTE |
| NIST_SPC | NIST/SEMATECH | Control charts | P14 | null | AUSENTE | PENDIENTE |
| ISO9001_9.1.2 | ISO 9001:2015 | 9.1.2 | P06 | — | NO_APLICABLE_JUSTIFICADO (hipótesis de aplicabilidad, pendiente del Operador) | PENDIENTE |

### 17.7.3 Distribución (conteo derivado)

| Estado | Filas | % | Gate que bloquea |
| :--- | :--- | :--- | :--- |
| IMPLEMENTADO_VERIFICADO | **0** | **0,0%** | — |
| DOCUMENTADO_NO_IMPLEMENTADO | 5 | 21,7% | no habilita promoción |
| PARCIALMENTE_CUBIERTO | 2 | 8,7% | no habilita promoción |
| AUSENTE | 15 | 65,2% | bloquea TRL 3+ (§16.7) |
| NO_APLICABLE_JUSTIFICADO | 1 | 4,3% | requiere aprobación del Operador |
| **

## §17.7.3 (cierre) — Fila de la tabla anterior ya completa. Continúa la matriz con los campos de control de la propia matriz:

[DECISIÓN DE PLANTA] La matriz es evidencia de la Planta, no del DUT. Por tanto requiere su propio registro de cambios: cada actualización de `estado_conformidad` es un cambio bajo **P03** y toda evidencia citada se direcciona por hash, no por ruta. El campo `evidencia_existente` de §17.7.2 queda declarado `null` en las 15 filas `AUSENTE` y propagado a `logs/matriz_trazabilidad_normativa.json` con `"evidencia_existente": null`.

**Regla de transición de estado (derivada, no aspiracional):**

| De → A | Condición mínima exacta | Quién verifica | Evidencia de la transición |
| :--- | :--- | :--- | :--- |
| AUSENTE → DOCUMENTADO_NO_IMPLEMENTADO | existe procedimiento con SIPOC completo y propietario asignado | Archivero (P11) | hash del procedimiento + fecha |
| DOCUMENTADO_NO_IMPLEMENTADO → PARCIALMENTE_CUBIERTO | existe al menos 1 artefacto determinista que satisface el control preventivo **o** el detectivo, no ambos | Oráculo (P02) | artefacto + hash + timestamp UTC |
| PARCIALMENTE_CUBIERTO → IMPLEMENTADO_VERIFICADO | 100% de `prueba_verificacion` ejecutada con resultado positivo + artefacto accesible por hash + `verificacion_verbatim = VERIFICADO_CONTRA_EJEMPLAR` | Red Team (P04) | informe de auditoría I-11 |
| cualquiera → NO_APLICABLE_JUSTIFICADO | aprobación explícita del Operador + justificación escrita en la fila | Operador (P06) | acta de revisión por dirección |
| IMPLEMENTADO_VERIFICADO → cualquier estado | pérdida de acceso a la evidencia o cambio mayor (P03) sin re-verificación | Red Team | auto-trigger por P04 |

**Demostración JSON de una fila en transición** (ejemplo de aplicación, sin valor numérico inventado — es la fila `ISO9001_7.1.5` en el estado **como debe devolverlo la Planta hoy**):

```json
{
  "requisito_id": "ISO9001_7.1.5",
  "norma_fuente": "ISO 9001:2015",
  "referencia": "7.1.5",
  "verificacion_verbatim": "PENDIENTE",
  "proceso_responsable": "P02",
  "evidencia_exigida": "logs/msa/{instrumento}_{fecha}.json con sensibilidad, FPR, ndc, %GRR, fecha_utc, hash_sha256",
  "evidencia_existente": null,
  "estado_conformidad": "AUSENTE",
  "criterio_aceptacion": "%GRR <= 10% aceptable · ndc >= 5 · Kappa >= 0,90 (ver §17.6, naturaleza PRÁCTICA_INDUSTRIAL, verbatim pendiente)",
  "criterio_aceptacion_naturaleza": "PRÁCTICA_INDUSTRIAL",
  "ultima_verificacion": null,
  "baseline_hash_sha256": null,
  "version_matriz": "1.0",
  "fecha_estado_utc": "2026-12-29T00:00:00Z"
}
```

---

## §17.8 Meta-prueba de la matriz (verificar el verificador)

[DECISIÓN DE PLANTA] Una matriz que se autodeclara conforme es exactamente el anti-patrón §16.1. La matriz se somete a **inyección de defectos conocidos** para demostrar que detecta lo que dice detectar. Esto se ejecuta dentro de P02 (MSA del instrumento "matriz") y P04 (auditoría).

| ID | Inyección simulada | Estado esperado tras inyección | Criterio numérico de detección | Instrumento que debe detectarlo |
| :--- | :--- | :--- | :--- | :--- |
| M-01 | Borrar el archivo citado en `evidencia_exigida` de una fila `IMPLEMENTADO_VERIFICADO` | tiene que **degradar** a `PARCIALMENTE_CUBIERTO` o `AUSENTE` | 100% de filas con puntero roto degradadas | P10 + P02 |
| M-02 | Alterar un byte del artefacto citado | fila degrada por hash mismatch | 100% de alteraciones detectadas | P02 |
| M-03 | Cambiar un `criterio_aceptacion` sin registrar cambio en P03 | detección de edición no autorizada | 0 ediciones de criterio sin registro P03 | P03 |
| M-04 | Marcar `IMPLEMENTADO_VERIFICADO` sin informe de auditoría | rechazo de la transición | 0 transiciones sin I-11 | P04 |
| M-05 | Duplicar una fila con distinto estado | detección de contradicción | 0 requisito_id con 2 estados | P14 |
| M-06 | Citar una norma sin `verificacion_verbatim` | marca `PENDIENTE` no puede figurar en `IMPLEMENTADO_VERIFICADO` | 0 filas conformes con verbatim pendiente | P04 |
| M-07 | Dejar una fila `NO_APLICABLE_JUSTIFICADO` sin acta del Operador | detección | 0 filas no aplicables sin acta | P12 |

**Resultado de la meta-prueba en esta ronda:** M-01 y M-02 **no son ejecutables hoy** (no existe el registro de evidencias que referencian, I-12 `AUSENTE`). Se registran como `[PENDIENTE]` y bloquean el cierre de F0. M-03, M-04, M-05, M-06, M-07 son estáticas y se aplican ya sobre el JSON producido; su criterio numérico es **0** violaciones, y el conteo actual es **0** por construcción (todas las filas están en `AUSENTE`/`DOCUMENTADO`). Declararlo como logro sería teatro de calidad: `[CONFIRMADO]` que es trivially 0 porque no hay filas conformes.

---

## §17.9 Contradicciones residuales de v2.8 detectadas en esta capa

[CONFIRMADO] por lectura directa del documento; ninguna falsación externa requerida, son contradicciones internas verificables en el texto.

| # | Contradicción | Ubicación | Consecuencia operativa | Corrección propuesta en v2.9 |
| :--- | :--- | :--- | :--- | :--- |
| R-01 | Se declaran **"nueve procesos transversales"** y este crosswalk deriva **4 más** (P11–P14) | §16.3 encabezado | el número fijo queda falseado por su propia ampliación | retirar el cardinal; decir "procesos transversales vigentes = N, ver conteo en matriz" |
| R-02 | Coeficientes de aceptación con marcador literal `≥ X%` / `≥ umbral` sin valor | §16.3 P04, P05, P09 | cláusula no verificable → no auditable | sustituir por valores de §17.6 o declarar `PROPUESTA_PENDIENTE_CALIBRACIÓN` |
| R-03 | `RPN ≤ 100` como criterio único | §5.5, §16.3 P07 | en las ediciones armonizadas de MSA/FMEA el índice de acción se ha desplazado de RPN a matrices de prioridad (AP); puede quedar contradictorio con la edición usada | mantener RPN con nota de edición y verificación verbatim `[PENDIENTE]`; es decisión, no cita |
| R-04 | §16.7 define que brechas 🟡 bloquean **promoción a TRL 7+**, pero §16.8 F3 exige P04/P06/P09 ya completos al cerrar F3 | §16.7 vs §16.8 | dos gates para el mismo requisito: ámbar en un lugar, duro en otro | unificar grado en §17.6 / matriz; duplicar criterios no es sistema |
| R-05 | `golden_set.hash_sha256: "PENDIENTE_DE_GENERAR"` convive con `"estado_validacion": "NO_VALIDADO"` y con uso previsto en gate 5 | §8.2 | no es contradicción de prosa sino de temporalidad: un hash que no existe no puede validar nada | sellado obligatorio antes del primer consumo → queda en K-04 / P13 |
| R-06 | "métricas falsas en auditor: disponibilidad constante, calidad con objetivo inconsistente" (C19) reconoce dashboard defectuoso, pero §16.5 asigna el cuadro de mando a P06 como insumo Principal | §16.3 P06 vs §B.1 C19 | revisión por dirección sobre dato no válido produce decisión inválida | P06 no es válido mientras P14 no emita `catalogo_metricas.json` (I-01) |
| R-07 | `baseline_hash_sha256` se pide en la matriz pero el baseline no se ha sellado (hash `PENDIENTE_DE_GENERAR`), y §17.7.2 lo propaga `null` | §17.7.1 vs §8.2 | campo obligatorio con valor no generable → 23 filas incompletas | aceptar `null` explícito y no computar la fila como conforme (ya aplicado en §17.7.2) |

---

## §17.10 Gate de salida F0 — criterios numéricos verificables

[DECISIÓN DE PLANTA] F0 tiene por entregable "matriz trazabilidad v1.0 + auditoría de brechas completa" (§16.8). Traducirlo a condiciones comprobables por script:

| # | Condición | Métrica | Umbral | Estado hoy |
| :--- | :--- | :--- | :--- | :--- |
| F0-1 | Matriz v1.0 emitida como JSON canónico | `logs/matriz_trazabilidad_normativa.json` existe y parsea | 1 archivo, 0 errores de esquema | NO EXISTE |
| F0-2 | Filas de la matriz | nº filas | ≥ 23 (las de §17.7.2) | 0 |
| F0-3 | Procesos con propietario único asignado | procesos huérfanos (P01–P14) | **0** | 0 en prosa · **1** real (Golden Set, K-04) |
| F0-4 | Conflictos de independencia abiertos | conflictos K-01…K-05 resueltos | **0** abiertos | **5** abiertos |
| F0-5 | Cláusulas citadas sin `verificacion_verbatim` | n.º de filas `PENDIENTE` | declarar cuántas admiten `PENDIENTE`; ninguna en `IMPLEMENTADO_VERIFICADO` | 23 en `PENDIENTE` |
| F0-6 | Requisitos con ejemplar controlado accesible | normas con accesible = SÍ | ≥ 1 (iso 9001:2015 o 15288:2023) antes de declarar conformidad alguna | 0 |
| F0-7 | Inyecciones de meta-prueba M-01…M-07 ejecutadas | n.º ejecutadas / n.º total | ≥ 5 ejecutadas con resultado esperado (M-01/M-02 quedan bloqueadas por I-12) | 0 / 7 |
| F0-8 | `N` del cupo Golden Set | presente y no nulo | `!= null` | **null** — Operador decide, la Planta no rellena |

Regla de salida: F0 se cierra **sólo** si F0-1…F0-8 en verde. Hoy: `0/8` en verde, `3/8` en `null`. Por tanto:

`[DECISIÓN DE PLANTA]` **F0 no está cerrada. F1 no puede iniciarse.** El estado de §16.8 fila F0 ("Matriz aprobada por Operador") no se cumple: la matriz aquí emitida es **propuesta de trabajo (v1.0-draft)**, no matriz aprobada. Su promoción a v1.0 exige firma del Operador (P12).

---

## §17.11 Coherencia de la cadena completa (prueba de no-deriva)

[CONFIRMADO] por construcción, no por medición: cada eslabón de §16.4{"requisito → proceso → procedimiento → control → evidencia → prueba"} resuelve a algo en esta ronda salvo en los puntos que se declaran:

| Eslabón | Resuelve para | Eslabón más débil | Consecuencia |
| :--- | :--- | :--- | :--- |
| requisito | 23 filas | verificación verbatim = `PENDIENTE` ×23 | conformidad declarada sería no auditable |
| proceso | P01–P14 | P11–P14 son propuesta, no adopción | sin firma del Operador no hay asignación válida |
| procedimiento | sólo P01, P03, P10 (R01) | 11 procesos sin procedimiento escrito | no pueden salir de `AUSENTE` por la regla §17.7.3 |
| control | preventivo/detectivo definido en prosa para los 14 | 0 controles instrumentados | `PARCIALMENTE_CUBIERTO` inalcanzable |
| evidencia | `null` ×15 filas + `PENDIENTE_DE_GENERAR` ×1 | no hay `logs/evidencias/index.json` (I-12) | **cero evidencia verificable en todo el sistema** |
| prueba de verificación | 7 definidas en §17.8 y 7 más en §8.3 | M-01/M-02 no ejecutables | la suite de verificación del SGI no pasa su propio smoke |

Lectura industrial: el SGI está **documentado, no implementado**. El número que lo dice sin ambigüedad es `0/23` requisitos conformes verificados, es decir **0,0%** de conformidad verificable, con `65,2%` en `AUSENTE`. Eso no es un fallo de la planta: es el estado conocido y coherente con §13.1.

---

## PENDIENTES PARA LA SIGUIENTE RONDA

| # | Pendiente | Tipo | Cerrado para | Evidencia que lo cerraría |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Hacer accesible ≥1 ejemplar controlado (ISO 9001 o ISO 15288) y verificar verbatim las 23 filas | Acción | F0-6, F0-5 | ejemplar controlado + referencia de cláusula |
| 2 | Obtener del Operador la resolución K-01…K-05 (conflictos de independencia y propietario del Golden Set) | Decisión del Operador | F0-3, F0-4 | acta de decisión P12 |
| 3 | Obtener del Operador el valor `N` del cupo Golden Set y la aprobación de `NO_APLICABLE_JUSTIFICADO` de §9.1.2 | Decisión del Operador | F0-8 | registro P06 / P12 |
| 4 | Adoptar o rechazar P11–P14 (propuesta; 12 da la firma que los convierte en procesos de planta) | Decisión | F1 | acta de una sola decisión para los cuatro |
| 5 | Diseñar el procedimiento de sellado de línea base (triple llave: Archivero custodia, Red Team verifica, Operador aprueba) y su prueba de reproducibilidad | Acción | F0-2, F0-7, M-01/M-02 | procedimiento + hash reproducible |
| 6 | Establecer el `logs/evidencias/index.json` con hashes, y los `logs/` que §8.4 exige, corregir C26 | Acción | I-12, M-01, M-02 | índice poblado con timestamp |
| 7 | Llevar a `catalogo_metricas.json` las 21 definiciones Q y las P, con dirección, tolerancia y fuente, ejecutando P14 | Acción | F0-2, I-01 | fichero con versión y hash |
| 8 | Redactar la tabla de convergencia y conducta de la auditoría (decidir umbral numérico de MSA y SPC con datos reales de TRL 3–6, no inventados) | Acción | §17.6 transición de `PROPUESTA_PENDIENTE_CALIBRACIÓN` | primera medición real de %GRR y σ/control |