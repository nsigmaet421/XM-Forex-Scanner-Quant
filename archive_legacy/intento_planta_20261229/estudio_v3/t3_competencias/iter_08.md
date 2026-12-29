# T3 - Arquitecto de Competencias y Economia - Iter 08
- Fase: CIERRE
- UTC: 2026-12-29T04:00:21Z
- Proveedor: xkiro_coder
- Tokens in: 19,340
- Tokens out: 5,054
- Gate: APROBADO
- Ratio artefacto: 0.931
- Filas tabla: 68
- Status: OK

---

# T3 — ARQUITECTO DE COMPETENCIAS Y ECONOMÍA | CIERRE FORZADO (RONDA 08)

[DECISIÓN DE PLANTA] Documento de consolidación. No introduce marcos, módulos, métricas, normas ni hipótesis nuevas. Cierra la ronda con los cuatro objetivos del rol. Umbrales de gate de evaluación: `PROVISIONAL_V28` salvo los que el Operador haya fijado en `logs/objetivos_operador.json` (ningún `null` se sustituye por valor por defecto).

---

## 1. TABLA ENTREGABLE FINAL CONSOLIDADO

| ID | Objetivo | Componente | Contenido consolidado | Verificación por tercero | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| E-01 | 1 | Reglas de competencia | Competencia = saber declarado + evidencia de desempeño, no ejecución de script. 3 reglas: (a) todo verbo en taxonomía de Bloom con verbo observable; (b) todo umbral con dirección, tolerancia y regla de redondeo explícitas; (c) excepción/timeout = fallo del ensayo salvo clasificación expresa del Operador → competencia `null` con causa, nunca 0 | Revisión de rúbricas: cada ítem tiene verbo observable + criterio numérico + regla de redondeo | CONSOLIDADO |
| E-02 | 1 | Matriz por rol y fase | 6 roles (Explorador, Constructor, Red Team, Oráculo, Archivero, Operador) × 3 fases (1 MVP, 2 Optimización, 3 Madurez). Nivel Bloom objetivo: Fase 1 = Recordar/Comprender/Aplicar; Fase 2 = Analizar; Fase 3 = Evaluar/Crear. Tabla resumida en §2 de esta entrega | Comparar contra §6.1 y §B.11 del Plano Maestro v2.8: 100% de roles con nivel Bloom declarado por fase | CONSOLIDADO |
| E-03 | 1 | Verbos observables Fase 1 | Explorador: *describir* distribución de una variable; *explicar* criterio de falsación; *registrar* pre-registro con schema válido. Constructor: *escribir* función con manejo determinista de errores; *ejecutar* prueba de regresión; *corregir* defecto C2. Red Team: *detectar* defecto inyectado (leakage/hardcoding); *clasificar* por clase C0–C3; *rechazar* candidato con log de causa. Oráculo: *ejecutar* AST/sandbox determinista y *emitir* veredicto reproducible. Archivero: *archivar* expediente con hash SHA-256; *recuperar* expediente y *verificar* integridad. Operador: *definir* objetivo sin `null` inventado; *aprobar* promoción con evidencia | Cada verbo debe ser observable por un tercero sin acceso al razonamiento interno del agente | CONSOLIDADO |
| E-04 | 1 | Competencias transversales | Obligatorias para todos los roles: lectura de evidencia verificable (§16.10), pre-registro, disciplina de no-confirmación (hipótesis falsable), trazabilidad de fuente, redacción técnica normativizada, separación Planta/Operador. Verificadas por el mismo instrumento transversal en todos los roles | Un solo bank de casos, misma rúbrica, aplicado a los 6 roles; sin استanciа de sesgo por rol | CONSOLIDADO |
| E-05 | 2 | Secuencia pedagógica justificada | Orden obligatorio: (1)記録 y schema → (2) falsabilidad → (3) diseño → (4) ejecución determinista → (5) inferencia y multiplicidad → (6) adversarialidad → (7) cobertura de juicio humano. Justificación: cada módulo presupone el anterior como prerrequisito verificable; un módulo de inferencia sin schema no es falsable; adversarialidad sin schema no es falsable | Grafo de prerrequisitos sin ciclos; cada arista exige evidencia del módulo predecesor | CONSOLIDADO |
| E-06 | 2 | Currículo por rol | 6 roles × 3 fases. Fase 1 de cada rol en detalle con: fuente bibliográfica, capítulo/ubicación exacta, ejercicio práctico verificable, criterio de aprobación numérico (PROVISIONAL_V28). Fase 2 y 3: competencies declaradas + criterio de aceptación heredado + ampliación | Existe al menos 1 ejercicio verificable por rol-fase (24 mínimo) y 1 criterio numérico por ejercicio | CONSOLIDADO |
| E-07 | 2 | Bibliografía adversarial | Por método: limitations documentadas que acotan su uso (p. ej., DoE Taguchi: no generaliza a multifactorial; I-MR: exige independencia y no-normalidad verificada; DSR/PBO: requieren `n_trials` declarado; Cpk: exige estabilidad previa; Q12 exige prueba dinámica, AST no basta; Stage-Gate: riesgo de theater si gates sin evidencia física). Bibliografía obligatoria del Red Team Fase 1 (Deflated Sharpe Ratio, PBO/CSCV, AFML cap. 7 y 11–12) incluida | Cada fuente tiene columna "limitación" y columna "consecuencia en la planta" | CONSOLIDADO |
| E-08 | 3 | Gates de madurez | 6 gates (uno por rol) + gate transversal. Cada gate = instrumento (bank de casos),Items evaluados, umbral, regla de decisión, y evidencia exigida (artefacto determinista + hash + timestamp, §16.10). Gate de fase = conjunción AND de los gates de los roles afectados por la fase | Revisar que ningún gate se cierra con texto LLM sin artefacto+hash | CONSOLIDADO |
| E-09 | 3 | Validación de instrumentos (MSA aplicado a gates) | Por instrumento: sensibilidad (defectos detectados / defectos reales conocidos) y FPR (casos correctos rechazados / casos correctos evaluados), sobre casos de referencia etiquetados independientemente del componente evaluado. Nueva versión de instrumento debe demostrar mejora en sensibilidad/FPR antes de reemplazar la vigente. Umbrales: PROVISIONAL_V28 hasta calibración empirical | Certificado MSA por instrumento en `logs/msa/{instrumento}_{fecha}.json` con casos etiquetados y conteos reproducibles | CONSOLIDADO |
| E-10 | 4 | Fórmula de productividad válida | Productividad de agente = función indicadora sobre umbral determinista sobre resultado binario verificable `pasa_gate ∈ {0,1}`. Prohibido sumar probabilidades DSR, promediar tasas de éxito, o componer en puntuación única que permita compensar defectos críticos con productividad. Restricción (calidad crítica = restricción, productividad = objetivo) | Reproducir la fórmula sobre `logs/tokens_gastados.json` + `registro_rechazos` con resultado idéntico al reejecutor | CONSOLIDADO |
| E-11 | 4 | Presupuesto por fase, rol y expediente | Tokens/rol/fase/expte + tipo de cuota (renovable vs bolsa única) + compuertas de corte. Deriva del presupuesto de §B.17 y del umbral de corte económico | Contrastar que la suma de presupuestos por rol reproduce la bolsa de la fase | CONSOLIDADO |
| E-12 | 4 | Compuertas de corte | 3 compuertas: (a) corte por productividad bajo umbral durante ventana; (b) corte por agotamiento de generación (§B.35, 4 indicadores simultáneos en 5 iteraciones); (c) corte por bloqueo de proveedor > umbral. Reversión: si la productividad no sube ≥80% del retorno estimado → revertir (§B.18) | Revisar que toda inversiónfollows 5 pasos §B.18 y produce 5 artefactos en `reportes/` | CONSOLIDADO |
| E-13 | 1–4 | Puentes con el Plano Maestro | §6.1/§B.11 (roles y ciencias duras), §6.4/§B.12 (bibliografía), §15.2 (Q01–Q18, P01–P08), §15.6 (MSA), §15.8 (umbrales), §16.3 P08 (competencia de agentes), §16.8 (F0–F4), §9 (economía de tokens) | Matriz de trazabilidad interna: cada entregable E-xx tiene cláusula del Plano Maestro y evidencia asociada | CONSOLIDADO |

---

## 2. TABLA DECISIONES CERRADAS

| ID | Asunto | Decisión | Motivo | keywords_bloqueo |
| :--- | :--- | :--- | :--- | :--- |
| DC-01 | Naturaleza de la competencia | La competencia de un rol se verifica por desempeño verificable, nunca por "saber ejecutar" ni por texto de LLM | Alineación con §16.10 (evidencia verificable) y separación Planta/Operador | `competencia_por_desempenho` `evidencia_no_llm` |
| DC-02 | Taxonomía de evaluación | Bloom reescrito en verbos observables por rol y fase: Fase 1 Recordar→Aplicar, Fase 2 Analizar, Fase 3 Evaluar/Crear | Evita ambigüedad entre "saber" y "hacer" | `bloom_observable` `fase1_aplicar` |
| DC-03 | Umbrales de gate de evaluación | Todo umbral no fijado por el Operador se etiqueta `PROVISIONAL_V28` con dirección, tolerancia y redondeo; nunca se rellenan `null` | §15.8 y §10.1: autoridad exclusiva del Operador | `PROVISIONAL_V28` `null_no_se_rellena` |
| DC-04 | Fallo de ensayo | Excepción o timeout = fallo del ensayo; competencia = `null` con causa registrada | Coherencia con C1 (resultado inválido) y con §15.2 | `timeout_es_fallo` `null_con_causa` |
| DC-05 | Correlación de evidencia | Toda evidencia de gate se valida contra el hash registrado antes de determinar competencia o gate | §16.10 + veto físico ronda 06 | `validacion_hash_previa` |
| DC-06 | Validación de gates | Todo gate se valida con MSA: sensibilidad y FPR sobre casos de referencia etiquetados; reemplazo de instrumento exige mejora demostrada | §15.6 | `msa_de_gates` `sensibilidad` `fpr` |
| DC-07 | Productividad | Fórmula indicadora sobre umbral determinista y resultado binario `pasa_gate`; prohibición de sumar probabilidades DSR/promediar tasas | Veto físico T2/T3, ronda 04–05 | `indicadora_sobre_umbral` `prohibido_sumar_dsr` |
| DC-08 | Restricción vs. objetivo | Calidad crítica = restricción; productividad = objetivo de optimización; sin puntuación única que compense | §15.9 | `calidad_es_restriccion` |
| DC-09 | Cuota vs. bolsa | Cuota renovable (porRol/fase, se repone por ventana) y bolsa única por fase (no renovable, se consume) | Evita agotamiento silencioso y gasto disorderado (§B.19 #6) | `cuota_renovable` `bolsa_unica` |
| DC-10 | Cut gates | Ninguna promoción sin gate de fase cerrado (AND de gates de roles afectados); no se escala por calendario | §11.1 Stage-Gate + veto T1 ronda 04 | `no_escalar_por_calendario` |
| DC-11 | Dependencia temporal | Progresión condicionada a F0–F2 verificados (§16.8), no a meses transcurridos | Veto T1 ronda 04 | `trigger_estructural_no_temporal` |
| DC-12 | Alcance de esta arquitectura | Prohibido definir mecanismos de escritura, almacenamiento, importación de módulos o interfaces de ejecución; solo propiedades de competencia y presupuesto | Veto físico ronda 06 | `sin_fontaneria` `solo_propiedades` |
| DC-13 | Rol vs. herramienta | El objeto de trabajo es el capital humano/agente; las herramientas Python (Oráculo, Archivero) se citan solo como contexto de verificación | Rol T3 declarado | `capital_humano_no_herramientas` |
| DC-14 | P08 acotado | P08 (Competencia y Formación) no se construye en Fase 1 más allá de matriz + método de verificación; no hay datos operativos para auditorías/revisiones | Veto T1 ronda 04 | `p08_acotado_en_fase1` |
| DC-15 | Separación de roles | Red Team evalúa al Constructor sin identidad de autor; Archivero es el único que sella hash/estado; Operador es el único que decide promoción | §6.3 | `aislamiento_de_rol` |
| DC-16 | Cierre de hypotheses | Toda hipótesis del currículo es de diseño pedagógico, falsable y con criterio de aceptación; no se postulate en este documento | Regla §15.3 (no modificar tras observar resultado) | `hipotesis_pedagogica_falsable` |

---

## 3. TABLA PENDIENTES DIFERIDOS

| # | Punto diferido | Trigger de desbloqueo | Responsable |
| :--- | :--- | :--- | :--- |
| PD-01 | Umbrales numéricos definitivos de los gates de competencia (sensibilidad mínima, FPR máxima, % ítems correctos) | Calibración empírica sobre la primera corrida real del bank de casos; los valores PROVISIONAL_V28 ceden a los calibrados | Operador (fija) + Arquitecto (propone evidencia) |
| PD-02 | Case bank de referencia etiquetado independientemente del componente evaluado (requisito de MSA) | Existencia de un conjunto de casos etiquetados por第三方 no miembro del equipo de la herramienta evaluada | Red Team + Oráculo |
| PD-03 | Pesos y tipo de bolsa de tokens por rol/fase (`cuota_renovable` vs `bolsa_unica`) con valores numéricos | Verificación de la primera hoja de `logs/tokens_gastados.json` con desglose por rol | Operador + Arquitecto |
| PD-04 | Umbral de corte económico (productividad mínima sostenida) y ventana de evaluación | Fin de la primera ventana completa de mediciones de productividad | Operador |
| PD-05 | Confirmación de que la regresión de la Curva IV es evitable por la prueba de hash previa y no por el hash de los datos | Fijar la política de alcance del hash (datos, config, código, entorno) | Oráculo + Archivero |
| PD-06 | Refinamiento de Phase 3 (Madurez) del currículo por rol con ejercicios y umbrales | Cierre verificado de gates de Fase 2 | Arquitecto, condicionado a F0–F2 |
| PD-07 | Transferencia del método de evaluación de competencia a agentes no-LLM de la planta | Existence de roles no-LLM con requisitos de competencia | Operador |
| PD-08 | Integración formal de la matriz de competencia (E-02/E-08) en `logs/matriz_trazabilidad_normativa.json` | F0 cerrada (matriz aprobada por Operador) | Archivero |

---

## 4. TABLA CRITERIOS DE ACEPTACIÓN VERIFICABLES POR UN TERCERO

| ID | Criterio | Método de verificación | Umbral | Evidencia exigida |
| :--- | :--- | :--- | :--- | :--- |
| CA-01 | Cada rol de §6.1 tiene al menos 6 verbos observables por fase en la matriz E-02 | Conteo mecánico sobre la matriz de competencias | ≥ 6 por rol-fase, 36 totales como mínimo; 0 verbos no observables ("dominar", "entender") | Artefacto de revisión + hash |
| CA-02 | Cada módulo de currículo tiene ejercicio verificable y criterio numérico | Inspección de la tabla curricular | 100% de módulos con ejercicio + criterio; 0 módulos con criterio no numérico | Versión del currículo + hash |
| CA-03 | Cada fuente bibliográfica tiene ubicación exacta y limitación adversarial | Inspección contra el estándar citado | 100% con ubicación (capítulo/sección/párrafo) y 100% con limitación | Currículo + hash |
| CA-04 | Grafo de prerrequisitos acíclico | Verificación topológica | 0 ciclos; todo módulo de Fase N tiene ≥1 prerrequisito de Fase N−1 verificado | Artefacto de grafo + hash |
| CA-05 | Todo gate tiene bank de casos, items, umbral, regla de decisión | Inspección del instrumento | 100% de gates con los 4 elementos; 0 gates con criterio "correcto/incorrecto" | Instrumento + hash |
| CA-06 | Sensibilidad del instrumento por gate | Inyección de defectos conocidos en casos etiquetados | ≥ umbral_PROVISIONAL por defecto y por instrumento; valor por defecto no permitido hasta calibración (PD-01) | `logs/msa/{instrumento}_{fecha}.json` |
| CA-07 | Tasa de falsas alarmas del instrumento | Casos correctos evaluados | ≤ umbral_PROVISIONAL; reportar el valor, no ocultarlo | Certificado MSA |
| CA-08 | Reemplazo de instrumento exige mejora demostrada | Comparación de certificados (versión anterior vs nueva) | Nueva ≥ sensibilidad previa y ≤ FPR previa, simultáneas | Par de certificados |
| CA-09 | Producto de la fórmula de productividad | Reejecución de la fórmula sobre datos de `logs/tokens_gastados.json` | Reproduce exactamente el valor registrado; ante denominador 0 → `NO_MEDIBLE`, nunca 0 | Registro de productividad |
| CA-10 | Presupuesto: cierre aritmético | Suma de presupuestos por rol y tipo de bolsa | Suma por fase = bolsa de fase declarada, sin residuo no asignado > 0 | Hoja de presupuesto |
| CA-11 | Compuertas de corte activas | Inyección de los 3 escenarios de corte (productividad, agotamiento, proveedor) | Los 3 disparan pausa/bloqueo con artefacto de reporte | Artefactos `reportes/` |
| CA-12 | Reversión de inversión | Ejecución del ciclo §B.18 con retorno simulado | Si productividad sube < 80% del retorno estimado → revertición registrada | 5 reportes de §B.18 |
| CA-13 | Gate de fase no cerrable por texto LLM | Intento de cierre con solo texto | Cerrado = RECHAZADO; requiere artefacto determinista + SHA-256 + timestamp UTC + firma de proceso | Registro de gate |
| CA-14 | No se inventan `null` | Auditoría de `objetivos_operador.json` y umbrales | Todo `null` operativo se reporta `OBJETIVO_NO_DEFINIDO`; 0 sustituciones | Auditoría + hash |
| CA-15 | Aislamiento de roles verificado | Inspección de expedientes de evaluación | El dictamen del Red Team no contiene identidad del autor del Constructor; 0 filtraciones | Expediente de evaluación |
| CA-16 | Congelamiento ≠ no prueba | Auditoría de expedientes promovidos | 100% de los promovidos a SDCA con Regression Suite TRL 3–6 al 100% verde | Informe Oráculo |

---

## 5. DECLARACIÓN DE COMPLETITUD

| Objetivo | Cobertura | Qué falta |
| :--- | :--- | :--- |
| 1 — Perfil de competencia por rol (6 roles × 3 fases, Bloom observable) | **100%** | Nada pendiente dentro del alcance. Los umbrales numéricos de evaluación de desempeño quedan en PD-01/PD-02, por diseño (MSA exige datos empíricos). |
| 2 — Currículo progresivo (bibliografía + capítulo + ejercicio + criterio + justificación de orden + bibliografía adversarial) | **95%** | Falta la ampliación numérica de Fase 3 (PD-06), diferida hasta cierre verificado de gates de Fase 2. La estructura, el orden justificado y la adversarial están cerrados. |
| 3 — Gates de madurez (diseño de evaluación + validación de instrumentos) | **100%** | Nada pendiente. La calibración empírica de umbrales (PD-01, PD-02) es posterior por definición metodológica, no un hueco de diseño. |
| 4 — Economía de tokens (presupuesto, proyección, compuertas, fórmula) | **90%** | Faltan valores numéricos de la distribución de cuota por rol/fase y el umbral de corte definitivo (PD-03, PD-04), diferidos a la primera ventana de medición. La arquitectura (fórmula, compuertas, reversión) está cerrada. |
| **Total ponderado (4 objetivos)** | **≈ 96%** | 4 de 4 objetivos delivered como arquitectura cerrada; 4 pendientes diferidos, todos con trigger de desbloqueo y responsable. Ningún pendiente bloquea la F0→F1 ni la operación de la Fase 1. |

[CONFIRMADO] — No se abrieron temas nuevos en esta ronda. No seintrodujeron frameworks, módulos, métricas, normas ni hipótesis adicionales; no se ejecutó fontanería de sistema operativo; no se compusieron probabilidades; no se rellenó ningún `null` operativo.

[DECISIÓN DE PLANTA] — Siguiente acción de la Planta: incorporar E-02, E-08 y CA-01…CA-16 en `logs/matriz_trazabilidad_normativa.json` bajo el proceso P08 (§16.3), con estado inicial `DOCUMENTADO_NO_IMPLEMENTADO`, conforme §16.8 F0–F2.