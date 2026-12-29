# T1 - Arquitecto del Sistema de Gestion Industrial - Iter 01
- Fase: DIVERGENCIA
- UTC: 2026-12-29T03:14:54Z
- Proveedor: xkiro_coder
- Tokens in: 15,604
- Tokens out: 5,217
- Gate: APROBADO
- Ratio artefacto: 0.762
- Filas tabla: 81
- Status: OK

---

[DECISIÓN DE PLANTA] — Inicio de Ronda 01 | Track: Arquitecto del Sistema de Gestión Industrial.
Objeto de trabajo: Documento Maestro v2.8.
Dominio estricto: Ingeniería de sistemas, calidad industrial, estadística de procesos. Prohibido derivar a estrategia de negocio o parámetros del DUT.

---

# OBJETIVO 1: INVENTARIO NORMATIVO

[CONFIRMADO] — Inventario de cláusulas aplicables extraídas de la arquitectura definida en §5 y §16.2 del Documento Maestro v2.8. Se distingue estrictamente entre requisito formal (`shall` / "debe") y recomendación (`should` / "debería"). Las ediciones y vigencias se establecen al 29 de diciembre de 2026.

| Norma | Edición / Vigencia (Dic 2026) | Cláusula Aplicable | Tipo | Descripción del Requisito/Recomendación | Mapeo en Planta v2.8 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ISO 9001** | 2015 (Vigente) | §4.1, §4.2 | `shall` | Determinar cuestiones externas/internas y partes interesadas. | §16.1 Contexto dual |
| **ISO 9001** | 2015 (Vigente) | §6.1 | `shall` | Acciones para abordar riesgos y oportunidades. | P07 (FMEA Planta) |
| **ISO 9001** | 2015 (Vigente) | §7.1.3 | `shall` | Determinar, proporcionar y mantener infraestructura. | P09 Mantenimiento |
| **ISO 9001** | 2015 (Vigente) | §7.1.5 | `shall` | Recursos de seguimiento y medición (MSA). | P02 MSA |
| **ISO 9001** | 2015 (Vigente) | §7.2 | `shall` | Competencia de las personas. | P08 Competencia |
| **ISO 9001** | 2015 (Vigente) | §8.4 | `shall` | Control de procesos, productos y servicios suministrados externamente. | P05 Proveedores |
| **ISO 9001** | 2015 (Vigente) | §8.5.6 | `shall` | Control de los cambios. | P03 Control Cambios |
| **ISO 9001** | 2015 (Vigente) | §9.2 | `shall` | Auditoría interna. | P04 Auditorías |
| **ISO 9001** | 2015 (Vigente) | §9.3 | `shall` | Revisión por la dirección. | P06 Revisión Dirección |
| **ISO 9001** | 2015 (Vigente) | §10.2 | `shall` | No conformidad y acción correctiva. | P01 CAPA |
| **ISO 56001** | 2024 (Vigente) | §4 - §10 | `shall` | Requisitos del Sistema de Gestión de la Innovación (SGI). | §5.3, §16.2 |
| **ISO 56002** | 2019 (Vigente) | §6.1, §8.3 | `should` | Orientación sobre planificación y operaciones de innovación. | §16.6 Exploración |
| **ISO/IEC/IEEE 15288** | 2023 (Vigente) | Procesos de Acuerdo | `shall` | Definir contratos de interfaz entre sistemas. | §7.1 FSM Contratos |
| **ISO/IEC/IEEE 15288** | 2023 (Vigente) | Procesos Técnicos | `shall` | Diseño, integración, verificación, validación. | §7.3 Promoción TRL |
| **APICS DCOR** | v2.0 (Referencia) | Plan, Research, Design, Integrate, Amend | `N/A` | Modelo de referencia operativo (no es norma certificable, es marco). | §5.2, §7.1 |
| **AIAG MSA** | 4th Ed. (Referencia) | Estudios de capacidad del sistema de medición | `shall` (Automotriz) / `should` (General) | Evaluar sesgo, linealidad, estabilidad, R&R. | P02 MSA |
| **NIST SPC** | SEMATECH e-Handbook | Reglas de control estadístico | `N/A` | Prácticas estadísticas consolidadas. | §5.1, §16.6 Validación |
| **ISO 16290** | 2013 (Vigente) | TRL 1-9 | `N/A` | Definición de niveles de madurez tecnológica. | §5.4, §16.5 |

**Hallazgo de Arquitectura:** [CONFIRMADO] El documento v2.8 mezcla marcos normativos certificables (ISO 9001, ISO 56001) con modelos de referencia no certificables (APICS DCOR, DFSS) bajo la misma capa de gobernanza. Para que el sistema sea auditable por un ente externo, la Matriz de Trazabilidad (§16.4) debe segregar explícitamente qué auditoría aplica a qué marco. APICS DCOR audita flujo; ISO 9001 audita sistema de gestión.

---

# OBJETIVO 2: ANÁLISIS DE COMPLETITUD

[CONFIRMADO] — Análisis de brechas estructurales en el Documento Maestro v2.8 respecto a los requisitos formales de un Sistema de Gestión Integrado (SGI) auditable.

### 2.1 Solapamientos Detectados

| Elemento A | Elemento B | Naturaleza del Solapamiento | Decisión Requerida |
| :--- | :--- | :--- | :--- |
| §5.1 Arquitectura Normativa | §16.2 Arquitectura Normativa | Tabla idéntica duplicada textualmente. | [PENDIENTE] Unificar. §5 debe ser declaración de alcance; §16 debe contener la tabla operativa. |
| §7.4 "Frozen ≠ Untested" | §B.21 Regla "Frozen ≠ Untested" | Misma regla declarada dos veces con distinto nivel de detalle. | [DECISIÓN DE PLANTA] Eliminar §B.21 y referenciarlo desde §7.4 como único origen de verdad. |
| §8.2 Baseline Inmutable | §16.4 Matriz de Trazabilidad | El Baseline es un artefacto; la matriz es el control. Actualmente no hay enlace cruzado determinista. | [PENDIENTE] Añadir campo `baseline_hash_sha256` en la matriz de trazabilidad. |
| P01 (CAPA) | §B.28 Diagnóstico Runtime | Ambos gestionan defectos, pero P01 es sistémico y §B.28 es técnico-operativo. | [CONFIRMADO] No es solapamiento, es jerarquía. §B.28 alimenta a P01. Debe documentarse el SIPOC de esta alimentación. |

### 2.2 Procesos Transversales Faltantes (Brecha de Completitud)

Para cumplir con ISO 9001:2015 e ISO 56001:2024, faltan los siguientes procesos transversales obligatorios que no están cubiertos por P01-P09:

| ID | Proceso Faltante | Cláusula ISO 9001 | Cláusula ISO 56001 | Justificación de Brecha |
| :--- | :--- | :--- | :--- | :--- |
| **P10** | **Gestión de Información Documentada** | §7.5 | §7.5 | El documento menciona logs y JSONs, pero no define el procedimiento de creación, actualización, control de versiones, retención y disposición de la información documentada. Sin P10, no hay sistema auditable. |
| **P11** | **Comunicación Interna y Externa** | §7.4 | §7.4 | No se especifica qué se comunica, cuándo, a quién (ej. Operador vs. Agentes IA), cómo y quién comunica. Los gates (§7.1) asumen comunicación, pero no la gobiernan. |
| **P12** | **Planificación y Control Operacional** | §8.1 | §8.1 | Falta el proceso macro que orquesta la ejecución de los procesos técnicos (DCOR) bajo los controles del sistema de gestión. |
| **P13** | **Gestión de Propiedad Intelectual / Conocimiento** | N/A | §7.1.6, §8.4 | ISO 56001 exige gestionar el conocimiento organizacional y la propiedad intelectual generada durante la innovación. Ausente en v2.8. |

### 2.3 Responsabilidades No Cubiertas

[HIPÓTESIS] — La sección §6 (Roles) define agentes (Archivero, Explorador, Constructor, Red Team, Oráculo), pero el análisis de completitud revela vacíos de responsabilidad asignada:

1.  **Representante de la Dirección para Calidad:** ISO 9001:2015 elimina el título formal, pero mantiene la responsabilidad de asegurar que el SGI conforme a los requisitos. Ningún agente en v2.8 tiene asignada la rendición de cuentas global del SGI ante el Operador.
2.  **Auditor Líder Independiente:** P04 asigna auditorías al "Red Team", pero ISO 19011 (directriz para auditorías) requiere independencia objetiva. Si el Red Team audita lo que el Constructor diseñó, ¿quién audita al Red Team?
3.  **Responsable de Calibración Metrológica:** P02 (MSA) asigna propietario al "Oráculo". El Oráculo ejecuta pruebas; no gestiona el programa de calibración metrológica según AIAG MSA.

---

# OBJETIVO 3: DESARROLLO DE SECCIONES (SIPOC COMPLETO)

[DECISIÓN DE PLANTA] — Expansión de los procesos identificados como críticos o faltantes mediante SIPOC completo con criterios numéricos. Se desarrolla P03 (por brecha crítica en §16.7) y P10 (por ausencia total).

### 3.1 SIPOC P03: Control de Cambios

| Campo | Especificación Determinista |
| :--- | :--- |
| **Procedimiento** | 1. Solicitud de cambio (RFC) generada en JSON. 2. Evaluación de impacto mediante checklist FMEA. 3. Aprobación por Operador si afecta TRL > 4. 4. Implementación en rama aislada. 5. Ejecución Regression Suite (§8.3). 6. Merge y versionado semántico. 7. Cierre de RFC. |
| **Propietario** | Archivero (Ejecución) + Operador (Aprobación TRL > 4). |
| **Entrada (Input)** | `logs/cambios/solicitud_{id}.json`. Campos obligatorios: `motivo`, `componente_afectado`, `TRL_actual`, `riesgo_estimado`. |
| **Salida (Output)** | `logs/cambios/registro_{id}_cerrado.json` + Artefacto versionado (hash SHA-256 nuevo). |
| **Registro** | Base de datos inmutable `logs/cambios/index.json`. |
| **Control Preventivo** | Bloqueo de escritura en rama principal sin RFC aprobado (Gate pre-implementación). Validación de esquema JSON de entrada por Oráculo. |
| **Control Detectivo** | Auditoría semanal automatizada comparando hashes de commits contra RFCs aprobados. |
| **Criterio de Aceptación Numérico** | 100% de los cambios en componentes TRL ≥ 3 deben tener RFC vinculado. Tiempo de evaluación de impacto < 2 horas. Zero implementaciones sin Regression Suite (T01-T22) en estado PASA. |

### 3.2 SIPOC P10: Gestión de Información Documentada (NUEVO)

| Campo | Especificación Determinista |
| :--- | :--- |
| **Procedimiento** | 1. Identificación de documento requerido por norma. 2. Creación con plantilla estandarizada. 3. Revisión técnica por Constructor/Oráculo. 4. Aprobación por Archivero. 5. Publicación en índice maestro con hash. 6. Retención según política. 7. Disposición/destrucción programada. |
| **Propietario** | Archivero. |
| **Entrada (Input)** | Necesidad normativa (Matriz §16.4) o resultado de proceso (ej. `04_evidencia_oraculo.json`). |
| **Salida (Output)** | Documento controlado registrado en `logs/documentacion/index_maestro.json` con campos: `id`, `version`, `fecha_utc`, `hash_sha256`, `estado`, `retencion_dias`. |
| **Registro** | `logs/documentacion/index_maestro.json`. |
| **Control Preventivo** | Función criptográfica de solo lectura post-aprobación. Cualquier modificación genera nueva versión, nunca sobrescribe. |
| **Control Detectivo** | Script `verificar_integridad_docs.py` ejecutado cada 24h recalculando hashes y comparando con índice. |
| **Criterio de Aceptación Numérico** | Tasa de discrepancia de hash = 0.0%. 100% de documentos exigidos por cláusulas `shall` de ISO 9001/56001 presentes en índice. Retención mínima = 3 años o 1 ciclo de vida del DUT (el mayor). |

### 3.3 SIPOC P01: Gestión de No Conformidades y CAPA (Expansión de §16.3)

| Campo | Especificación Determinista |
| :--- | :--- |
| **Procedimiento** | 1. Detección (Oráculo/Auditoría). 2. Contención inmediata (Andon/Jidoka). 3. Registro en `logs/capa/{id}.json`. 4. Análisis causa raíz (5 Porqués codificado). 5. Acción Correctiva implementada. 6. Verificación de eficacia tras N iteraciones. 7. Cierre. |
| **Propietario** | Archivero + Oráculo. |
| **Entrada (Input)** | Defecto C1-C26, fallo de test T01-T22, desviación SPC, hallazgo de auditoría. |
| **Salida (Output)** | CAPA cerrado con evidencia de no recurrencia. Actualización de Regression Suite (nuevo test añadido). |
| **Registro** | `logs/capa/index.json`. |
| **Control Preventivo** | Gate de promoción (§7.3) bloqueado si existen CAPAs abiertas con severidad Crítica o Alta. |
| **Control Detectivo** | Métrica Q10 (defectos escapados) monitorizada en gráfico de control NIST. Tendencia mensual de recurrencia calculada automáticamente. |
| **Criterio de Aceptación Numérico** | Tiempo de contención ≤ 1 hora para severidad Crítica. Eficacia verificada = 0 recurrencias en las siguientes 5 iteraciones o 14 días (el mayor). Tasa de cierre de CAPAs en plazo ≥ 95%. |

---

# OBJETIVO 4: MATRIZ DE TRAZABILIDAD

[CONFIRMADO] — Instanciación determinista de la matriz definida en §16.4. Esta tabla constituye el núcleo del sistema auditable. Todo elemento marcado como `AUSENTE` o `DOCUMENTADO_NO_IMPLEMENTADO` representa una deuda técnica de gestión que bloquea la certificación o validación del SGI.

| requisito_id | norma_fuente | clausula | proceso_responsable | procedimiento_operativo | control_preventivo | control_detectivo | evidencia_exigida | prueba_verificacion | criterio_aceptacion | estado_conformidad | ultima_verificacion |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| ISO9001_8.5.6 | ISO 9001:2015 | 8.5.6 | P03_Control_Cambios | procedimientos/control_cambios_v1.0.md | Bloqueo rama principal sin RFC | Hash commit vs RFC index | logs/cambios/registro_{id}.json | Intentar merge sin RFC; sistema debe rechazar con exit code != 0 | 100% cambios con RFC. 0 merges sin suite verde | DOCUMENTADO_NO_IMPLEMENTADO | null |
| ISO9001_10.2.1 | ISO 9001:2015 | 10.2.1 | P01_CAPA | procedimientos/capa_v1.0.md | Gate promoción bloqueado | Auditoría interna P01 | logs/capa/{id}.json | Inyectar defecto C1; verificar generación CAPA automático | CAPA generado < 5 min. 0 recurrencias en 5 ciclos | PARCIALMENTE_CUBIERTO | null |
| ISO9001_7.1.5 | ISO 9001:2015 | 7.1.5 | P02_MSA | procedimientos/msa_v1.0.md | Certificación previa a uso | Recalibración cada N ciclos | logs/msa/{inst}_{fecha}.json | Inyectar señal conocida; medir desviación del Oráculo | Sensibilidad ≥ 99%, FPR ≤ 1% | DOCUMENTADO_NO_IMPLEMENTADO | null |
| ISO9001_7.5 | ISO 9001:2015 | 7.5 | P10_Info_Documentada | procedimientos/info_doc_v1.0.md | Solo lectura post-hash | Script integridad 24h | logs/documentacion/index_maestro.json | Modificar archivo sellado; script debe alertar discrepancia | 0 discrepancias de hash. 100% cobertura documental | AUSENTE | null |
| ISO56001_8.3 | ISO 56001:2024 | 8.3 | P03_Control_Cambios | procedimientos/innovacion_ctrl_v1.0.md | Pre-registro obligatorio | Revisión fase Research | logs/preregistro/{id}.json | Verificar que diseño no iniciado antes de preregistro firmado | 100% diseños tienen preregistro previo | DOCUMENTADO_NO_IMPLEMENTADO | null |
| 15288_Tech_Int | ISO/IEC/IEEE 15288:2023 | 6.4.x | P03/P07 | procedimientos/integracion_v1.0.md | Contratos interfaz FSM | Tests T01-T22 | logs/04_evidencia_oraculo.json | Ejecutar Regression Suite Nivel 3 | 22/22 tests PASA | PARCIALMENTE_CUBIERTO | null |
| APICS_DCOR_Plan | APICS DCOR | Plan | P12_Plan_Operativa | procedimientos/dcór_plan_v1.0.md | Presupuesto tokens/tiempo | Monitor agotamiento | logs/expediente_ciclo.json | Verificar transición S1->S2 | Schema válido + presupuesto aprobado | AUSENTE | null |

**Regla de Auditoría [DECISIÓN DE PLANTA]:**
Un estado `IMPLEMENTADO_VERIFICADO` exige que la columna `prueba_verificacion` haya sido ejecutada por el Oráculo, el resultado almacenado con hash y timestamp, y el valor de `ultima_verificacion` no sea `null`. Texto descriptivo sin ejecución determinista se clasifica automáticamente como `DOCUMENTADO_NO_IMPLEMENTADO`.

---

# TABLA DE PENDIENTES PARA LA SIGUIENTE RONDA

[PENDIENTE] — Máximo 8 filas. Estas acciones son prerrequisitos para avanzar la arquitectura a la siguiente capa de profundidad (Ronda 02).

| # | Acción Pendiente | Justificación Técnica | Prioridad | Dependencia |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Desarrollar SIPOC completo para P10 (Gestión de Información Documentada) e integrarlo en §16.3. | Requisito formal ISO 9001:2015 §7.5 ausente en v2.8. Sin esto, ningún log es evidencia auditable. | 🔴 CRÍTICA | Ninguna |
| 2 | Resolver solapamiento textual entre §5.1 y §16.2. | Viola principio de única fuente de verdad (C24). Genera ambigüedad en auditoría. | 🟡 ALTA | Decisión del Operador sobre estructura de documento |
| 3 | Definir responsable de "Auditoría de la Auditoría" (Independencia del Red Team). | Cumplimiento de directrices ISO 19011 para objetividad de auditorías internas (P04). | 🟡 ALTA | Definición de roles §6 |
| 4 | Instanciar valores `null` en `criterio_aceptacion` de la Matriz de Trazabilidad para normas ISO 56002. | ISO 56002 usa `should`, requiere definir umbrales internos de la planta para hacerlos medibles. | 🟢 MEDIA | Objetivos del Operador |
| 5 | Diseñar contrato de interfaz (JSON Schema) entre P01 (CAPA) y §B.28 (Diagnóstico Runtime). | Evitar que el diagnóstico técnico quede desconectado del sistema de gestión de calidad. | 🟡 ALTA | P01 SIPOC finalizado |
| 6 | Desarrollar SIPOC para P11 (Comunicación) y P12 (Planificación y Control Operacional). | Completar brechas de procesos transversales obligatorios detectadas en Objetivo 2. | 🟢 MEDIA | Ninguna |
| 7 | Definir mecanismo criptográfico exacto para el sello de tiempo UTC en evidencias. | Evitar deriva temporal (H1) aplicada a la gobernanza de logs. | 🟡 ALTA | Infraestructura (P09) |
| 8 | Ejecutar simulación de auditoría de Fase F0 usando la Matriz de Trazabilidad instanciada. | Validar que la matriz es operativamente construible y no complejidad aspiracional. | 🟢 MEDIA | Matriz completada |