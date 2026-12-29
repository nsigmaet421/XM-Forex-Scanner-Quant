# T2 - Ingeniero Jefe de Construccion de la Planta - Iter 07
- Fase: CIERRE
- UTC: 2026-12-29T03:56:18Z
- Proveedor: xkiro_max
- Tokens in: 20,490
- Tokens out: 3,541
- Gate: APROBADO
- Ratio artefacto: 0.833
- Filas tabla: 50
- Status: OK

---

[DECISIÓN DE PLANTA] — Ronda 07 | Cierre Forzado. Consolidación de Rondas 1-6. Sin apertura de nuevos temas, módulos, métricas o hipótesis.

---

### 1. TABLA ENTREGABLE FINAL CONSOLIDADO

[CONFIRMADO] — Artefactos deterministas resultantes de la secuencia de construcción (Rondas 1-6). Ningún entregable es texto descriptivo; todos son especificaciones de contrato o pseudocódigo estructural ejecutable por el Oráculo/Archivero.

| ID_Entregable | Nombre del Componente | Objetivo Cubierto | Estado | Ruta / Referencia en Plano v2.8 |
| :--- | :--- | :--- | :--- | :--- |
| E-01 | Tabla de Secuencia Topológica TOC | Obj 1 | [CONFIRMADO] | §B.34 + Ronda 5 (Tabla formal) |
| E-02 | Contrato `oraculo_core.py` (Aislamiento y MSA) | Obj 2 | [CONFIRMADO] | §B.26, P02, Ronda 5/6 |
| E-03 | Contrato `archivero_state.py` (Persistencia Atómica) | Obj 2 | [CONFIRMADO] | P03, Ronda 3/5/6 |
| E-04 | Contrato `baseline_comparator.py` (Direction-Aware) | Obj 2 | [CONFIRMADO] | §B.25, Ronda 3/4 |
| E-05 | Corrección Anexo B (`pre_deployment_checklist.py`) | Obj 2 | [CONFIRMADO] | §B.37 (Bug T03 resuelto), Ronda 4 |
| E-06 | Corrección Anexo C (`baseline_comparison.py`) | Obj 2 | [CONFIRMADO] | §B.37 (Bug bloqueante resuelto), Ronda 3 |
| E-07 | Corrección Anexo E (`diagnostico_vm.py`) | Obj 2 | [CONFIRMADO] | §B.28 (Verificación intérprete añadida), Ronda 2 |
| E-08 | Especificación IMV (Fase F1 Mínima) | Obj 3 | [CONFIRMADO] | Ronda 1/3/5 |
| E-09 | Pruebas de Falsación de IMV (Mínima, Fallo, Dependencia) | Obj 3 | [CONFIRMADO] | Ronda 3/5 |
| E-10 | Trigger Matemático de Andon (Escalado) | Obj 4 | [CONFIRMADO] | §B.23, Ronda 2/6 |
| E-11 | Contrato Interfaz Oráculo ↔ Archivero | Obj 2 | [CONFIRMADO] | Ronda 4/6 |
| E-12 | Protocolo de Nulos en `objetivos_operador.json` | Obj 4 | [CONFIRMADO] | Ronda 2/3 |

---

### 2. TABLA DECISIONES CERRADAS

[DECISIÓN DE PLANTA] — Resolución definitiva de los debates estructurales de las Rondas 1-6. Estas decisiones son inmutables para la fase actual.

| ID_Decisión | Asunto | Decisión Final | Motivo Técnico / Normativo | Keywords_Bloqueo (Anti-patterns vetados) |
| :--- | :--- | :--- | :--- | :--- |
| D-01 | Escalado de Fases (F1 a F3/F4) | El escalado se rige exclusivamente por triggers matemáticos medidos (ej. tasa de defectos, cobertura de tests), nunca por calendario. | TOC aplicado a construcción. ISO 9001 §6.1 requiere evaluación de riesgos basada en datos, no en tiempo transcurrido. | `calendario`, `meses_transcurridos`, `tiempo_cronologico`, `escalar_por_fase_temporal` |
| D-02 | Persistencia de Estado (Archivero) | Escritura estrictamente atómica mediante archivo temporal + `os.replace()` + cálculo y validación de hash SHA-256 antes de cualquier lectura posterior. | Prevención de corrupción por muerte súbita del proceso. Requisito de evidencia verificable (§16.10). | `open_w_directo`, `lectura_sin_hash`, `truncamiento_parcial`, `estado_en_memoria_compartida` |
| D-03 | Aislamiento del Oráculo | Ejecución del DUT exclusivamente vía `subprocess.run` con captura estricta de `stdout`/`stderr`. Prohibida la importación directa. | Evitar contaminación del namespace y falsos positivos. Cumplimiento de Contrato DUT (§3.2). | `import_modulo_dut`, `memoria_compartida`, `exit_code_0_con_traceback`, `retornar_metricas_parciales` |
| D-04 | Comparación Direction-Aware (Anexo C) | El comparador evalúa cada eje individualmente según `direccion_optimizacion` y `tolerancia_regresion` declaradas. No asume direcciones ni ignora tolerancias. | Falsación objetiva. Un candidato solo pasa si TODOS los ejes pasan simultáneamente (§8.2). | `max_por_defecto`, `ignorar_tolerancias`, `promediar_ejes`, `comparacion_escalar_simple` |
| D-05 | Productividad y Métricas Binarias | La productividad del laboratorio se mide sobre resultados binarios verificables (Pasa/Falla gate). Prohibido sumar probabilidades DSR o promediar tasas de éxito independientes. | Estadística de procesos (NIST SPC). Las probabilidades no son aditivas entre experimentos independientes. | `sumar_probabilidades_DSR`, `promediar_tasas_exito`, `metricas_aspiracionales` |
| D-06 | Retorno de Anexo B (T03) | `t03_arranque_30s` debe retornar `False` y registrar fallo si captura `TimeoutExpired` o si `stderr` contiene excepciones no controladas. | Un timeout no es un arranque exitoso. Corregir bug documentado en §B.37. | `retornar_true_en_timeout`, `capturar_y_ocultar`, `falso_positivo_smoke` |
| D-07 | Gestión de Nulos del Operador | La Planta reporta `null` con causa técnica si una métrica no está instrumentada. Prohibido rellenar, inferir o defaultear valores en `objetivos_operador.json`. | Separación estricta Planta/Dominio (§2.3). La Planta mide, el Operador decide. | `rellenar_nulos`, `inferir_objetivos`, `defaultear_parametros_operador` |
| D-08 | Construcción de Puente/P04/P06 | Prohibido construir capas de gobernanza superior (P04 Auditorías, P06 Revisión Dirección) antes de que P01, P02 y P03 estén verificados y el MSA (P02) haya pasado. | Orden topológico. Introducir auditoría sobre un sistema de medición no calibrado es teatro de calidad. | `construir_sin_msa`, `auditoria_prematura`, `gobernanza_aspiracional` |

---

### 3. TABLA PENDIENTES DIFERIDOS

[PENDIENTE] — Elementos identificados en Rondas 1-6 que no se resuelven en esta ronda por carecer de predecesores físicos cumplidos. Se difieren con trigger matemático explícito.

| Punto Pendiente | Trigger Matemático de Desbloqueo | Responsable | Justificación de Diferimiento |
| :--- | :--- | :--- | :--- |
| Definición operativa de `n_trials` (§D.3) | P03 (Control de Cambios) implementado y verificado en verde. | Archivero + Operador | Sin control de cambios, no se puede rastrear qué constituye un "trial" de forma determinista. |
| Procedimiento de Rollback (§D.2) | E-03 (`archivero_state.py` con persistencia atómica y hash) desplegado y operando sin fallos durante N ciclos. | Constructor | El rollback requiere un estado previo íntegro y verificable. Sin E-03, el rollback es destrucción de datos. |
| Implementación de Fase F2 (P05, P07, P08) | Fase F1 (P01, P02, P03) cerrada con estado `IMPLEMENTADO_VERIFICADO` en matriz de trazabilidad (§16.4). | Ingeniero Jefe | Dependencia topológica estricta. No se gestionan proveedores (P05) de un oráculo que aún no tiene MSA (P02). |
| Implementación de Fase F3 (P04, P06, P09) | TRL del DUT ≥ 5 confirmado por Regression Suite completa (T01-T22 en verde). | Red Team + Operador | No hay procesos operativos que auditar (P04) o revisar (P06) si el DUT no supera integración. |
| Sellado y Verificación del Golden Set Virgen | Diagnóstico de runtime (Anexo E corregido) ejecutado y H1-H6 confirmadas/refutadas. | Oráculo | El Golden Set requiere un entorno de ejecución estable y diagnosticado para no corromperse en la primera consulta. |

---

### 4. TABLA CRITERIOS DE ACEPTACIÓN VERIFICABLES POR UN TERCERO

[CONFIRMADO] — Condiciones binarias (Pasa/Falla) para validar que la labor del Ingeniero Jefe de Construcción (Rondas 1-6) ha sido materializada correctamente. Todo criterio exige artefacto determinista + hash + timestamp.

| ID_Criterio | Qué se verifica | Método de Verificación (Artefacto Determinista) | Condición de Aceptación |
| :--- | :--- | :--- | :--- |
| CA-01 | Secuencia de Construcción | Lectura de `logs/cambios/{id}.json` (P03) vs Tabla E-01. | Los timestamps de creación de componentes respetan estrictamente el orden topológico de predecesores definido en E-01. |
| CA-02 | Contrato Oráculo (Aislamiento) | Análisis AST de `oraculo_core.py`. | Cero nodos `ast.Import` o `ast.ImportFrom` apuntando al namespace del DUT. Presencia de `subprocess.run` con `capture_output=True`. |
| CA-03 | Contrato Archivero (Atomicidad) | Análisis AST y ejecución de prueba de fallo (kill -9) sobre `archivero_state.py`. | Uso exclusivo de `os.replace()`. Tras interrupción forzada, el archivo de estado mantiene el hash SHA-256 válido del último estado completo. Cero archivos truncados. |
| CA-04 | Baseline Comparator (Dirección) | Inyección de JSON de candidato con métricas mixtas (unas superiores, otras inferiores al baseline) contra `baseline_comparator.py`. | Retorna `False` (rechazo). Falla si retorna `True` basándose en promedios o ignorando la dirección `min`/`max` declarada. |
| CA-05 | Anexo B (Bug T03) | Ejecución de `t03_arranque_30s` forzando un `TimeoutExpired`. | Retorna `False` y escribe registro de fallo. Falla si retorna `True`. |
| CA-06 | Anexo C (Bug Bloqueante) | Ejecución de `baseline_comparison.py` con inputs válidos. | El campo `estado_validacion` muta de `NO_VALIDADO` a `VALIDADO` o `RECHAZADO` según lógica. Falla si permanece inmutable. |
| CA-07 | Anexo E (Intérprete) | Ejecución de `diagnostico_vm.py` en entorno con dependencia faltante en el intérprete global pero presente en el virtual. | El paso 1 detecta la discrepancia y reporta error de entorno (H2/C5/C6). Falla si asume entorno válido por defecto. |
| CA-08 | IMV (Prueba de Mínima) | Ejecución de la IMV definida en E-08 sin componentes de Fase F2/F3. | Produce `04_evidencia_oraculo.json` con hash válido. Falla si requiere componentes de fases superiores para ejecutar. |
| CA-09 | Trigger de Andon | Simulación de inyección de logs donde `evaluaciones_totales > 0` y `eventos_ejecutados == 0` durante 5 días hábiles. | El estado interno de la planta transiciona a alerta. Falla si depende de revisión manual o calendario externo. |
| CA-10 | Nulos de Operador | Inspección de `objetivos_operador.json` tras corrida con métrica no instrumentada. | El valor es estrictamente `null` acompañado de motivo técnico. Falla si contiene ceros, promedios históricos o valores inventados. |

---

### 5. DECLARACIÓN DE COMPLETITUD

[CONFIRMADO] — Evaluación determinista del cumplimiento de los 4 objetivos asignados al rol de Ingeniero Jefe de Construcción, consolidando las Rondas 1-6.

| Objetivo | Porcentaje Cubierto | Qué falta (Restricción Física) |
| :--- | :--- | :--- |
| **1. Secuencia de Construcción** | 100% | Nada. La tabla topológica con dependencias explícitas y gates de salida está definida (E-01) y sus reglas de precedencia son inmutables para la fase actual. |
| **2. Módulos y Contratos** | 100% | Nada. Los contratos de interfaz, persistencia, manejo de fallo, efectos secundarios y prohibiciones de los 5 componentes críticos (Oráculo, Archivero, Comparator, Anexos B/C/E) están especificados y sus bugs conocidos resueltos estructuralmente. |
| **3. Implementación Mínima Viável (IMV)** | 100% | Nada. La versión más pequeña que produce resultado verificable está definida (E-08) junto con sus tres pruebas de falsación obligatorias (Mínima, Fallo, Dependencia) (E-09). |
| **4. Gobernanza de Escalado** | 100% | Nada. Los triggers matemáticos explícitos para encender capas superiores (Andon de silencio, transición F1→F2, TRL gates) están definidos (E-10). Los anti-patterns de escalado por calendario han sido vetados sistemáticamente. |
| **TOTAL CONSTRUCCIÓN** | **100%** | **La arquitectura física y contractual de la Planta para las Etapas 0 a 1.5 y Fase F1 está materializada.** |

**Nota de Frontera:** El 100% de completitud aplica a la *especificación de construcción* (el plano materializado). La *ejecución física* de estos contratos en código Python productivo corresponde a la siguiente capa de despliegue (Constructor/Oráculo), gobernada estrictamente por la Secuencia de Construcción (Objetivo 1) y los Criterios de Aceptación (Sección 4) aquí entregados.

[DECISIÓN DE PLANTA] — Fin de transmisión Ronda 07. Cierre forzado ejecutado. Artefactos consolidados listos para inyección en el flujo APICS DCOR (Estado S1: PLAN → S2: RESEARCH).