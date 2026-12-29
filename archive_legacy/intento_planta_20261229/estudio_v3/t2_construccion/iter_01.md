# T2 - Ingeniero Jefe de Construccion de la Planta - Iter 01
- Fase: DIVERGENCIA
- UTC: 2026-12-29T02:51:33Z
- Proveedor: xkiro_max
- Tokens in: 17,721
- Tokens out: 3,692
- Gate: APROBADO
- Ratio artefacto: 0.521
- Filas tabla: 36
- Status: OK

---

[DECISIÓN DE PLANTA]

# RONDA 01 | DIVERGENCIA | T2 - INGENIERO JEFE DE CONSTRUCCIÓN DE LA PLANTA

## OBJETO DE TRABAJO
Materializar la Planta de I+D+i Industrial definida en el Plano Maestro v2.8. No podar, no opinar sobre estrategia, no diseñar currículos. Construir contratos verificables y secuencia topológica de implantación.

---

## OBJETIVO 1: SECUENCIA DE CONSTRUCCIÓN (TOC APLICADO A LA CONSTRUCCIÓN)

[DECISIÓN DE PLANTA]

La restricción (cuello de botella) de construcción es el **Oráculo determinista** (Etapa 1). Sin capacidad de ejecución verificada, ninguna prueba puede correr. La segunda restricción es el **Archivero inmutable** (Etapa 4), sin el cual los gates no tienen estado persistente que comparar. TOC dicta: explotar la restricción, subordinar todo lo demás a ella, elevarla solo cuando esté saturada.

El orden topológico se deriva de las dependencias de datos y control entre Etapas (§B.34) y Fases de Implantación (§16.8).

| Etapa Construcción | Pieza / Componente | Predecesor Estricto | Gate de Salida (Criterio Numérico) | Fase §16.8 Asociada |
| :--- | :--- | :--- | :--- | :--- |
| 1.0 | `entorno_ejecucion.json` + `lista_roja_operador.json` (Inyección externa) | Ninguno | Schema JSON válido, hash SHA-256 generado | F0 |
| 1.1 | Oráculo (`runner_oraculo.py`) | 1.0 | Exit code 0/1 determinista en < 5 min con mock DUT | F1 |
| 1.2 | Regression Suite Nivel 1 (Smoke, T01-T04) | 1.1 | 4/4 tests pasan contra mock; fallan intencionalmente contra DUT roto | F1 |
| 1.3 | Regression Suite Niveles 2-4 (T05-T22) | 1.2 | 22/22 tests ejecutables; reporte `04b_regression_report.json` generado | F1 |
| 1.4 | Módulo Rejection Logging (`rejection_logging.py` Anexo A corregido) | 1.0 | Escritura atómica en `logs/rechazos.csv`; tasa explicación == 100% | F1 |
| 1.5 | Archivero (`archivero.py`, persistencia de estado) | 1.3, 1.4 | Estado serializado con hash; recuperación tras crash simulado sin pérdida | F1 |
| 1.6 | Baseline Comparator (`baseline_comparison.py` Anexo C corregido) | 1.5 | Comparación direction-aware correcta en 7 ejes; bloqueante funcional | F2 |
| 1.7 | Pre-registro + Explorador | 1.5 | Generación de `01_investigacion_preregistro.json` con criterio numérico | F2 |
| 1.8 | Red Team | 1.3 | Inyección de defecto C1 simulado genera rechazo automático | F2 |
| 1.9 | Monitor de Agotamiento | 1.5 | Lee historial de 5 iteraciones; emite alerta si convergen 4 indicadores | F3 |
| 2.0 | FSM Integrado (S1→S6) | 1.1 a 1.9 | Ciclo completo mock S1-S6 sin intervención manual; bitácora generada | F4 |

**Justificación TOC:** Las etapas 1.1 a 1.3 son la ruta crítica. Cualquier trabajo en 1.7 o 1.9 antes de tener 1.3 funcionando es desperdicio (inventario prematuro).

---

## OBJETIVO 2: MÓDULOS Y CONTRATOS

[DECISIÓN DE PLANTA]

Especificación de componentes mínimos para resolver el estado actual (§13.1) y habilitar la Fase F1. Se priorizan los módulos que cierran brechas críticas (P01, P02, P03) y corrigen bugs conocidos de Anexos (§B.37).

### 2.1 Contrato del Oráculo (Componente Crítico - Etapa 1)

-   **Interfaz de Entrada:** `input_payload.json` conteniendo `{"dut_path": str, "config_path": str, "test_level": int}`.
-   **Interfaz de Salida:** `04_evidencia_oraculo.json`. Esquema estricto: `{"exit_code": int, "hash_dut": str, "timestamp_utc": str, "tests_passed": int, "tests_failed": int, "duration_sec": float}`.
-   **Persistencia:** Append-only en `logs/oraculo_executions.jsonl`.
-   **Manejo de Fallo:** Si el proceso hijo (DUT) excede timeout o memoria, el Oráculo mata el árbol de procesos (SIGKILL) y reporta `exit_code = -1`. Nunca devuelve `True` ante `TimeoutExpired` (Corrección bug Anexo B).
-   **Efecto Secundario:** Ejecución de código arbitrario del DUT en entorno aislado.
-   **Prohibiciones:** Prohibido modificar archivos fuera de `dut_path` y `logs/`. Prohibido interpretar resultados estratégicos.

### 2.2 Contrato del Regression Runner (Anexo B Corregido)

-   **Interfaz de Entrada:** `dut_path`, `nivel_trl` (1 a 4).
-   **Interfaz de Salida:** `04b_regression_report.json`.
-   **Persistencia:** Resultados por test en `logs/regression/{run_id}/`.
-   **Manejo de Fallo:** Un test fallido detiene la promoción, pero no detiene la ejecución de los tests restantes del mismo nivel (para diagnóstico completo).
-   **Efecto Secundario:** Modifica estado temporal en directorio de pruebas.
-   **Prohibiciones:** Prohibido omitir tests. Prohibido marcar como "Warning" un fallo de aserción.
-   **Corrección Bug Anexo B (T03):**
    ```text
    // ANTES (VETADO):
    try: subprocess.run(..., timeout=30) -> return True
    except TimeoutExpired: return True

    // DESPUÉS (CONFIRMADO):
    try: result = subprocess.run(..., timeout=30)
         if result.returncode != 0: return False
         return True
    except TimeoutExpired: kill_process_tree(); return False
    ```

### 2.3 Contrato del Baseline Comparator (Anexo C Corregido)

-   **Interfaz de Entrada:** `candidato_metrics.json`, `baseline_inmutable.json`.
-   **Interfaz de Salida:** `promotion_gate_result.json` con campo `"aprobado": bool`.
-   **Persistencia:** Registro de comparación en `logs/comparisons/`.
-   **Manejo de Fallo:** Si falta una métrica requerida en el candidato, `aprobado = false`, motivo = "Métrica ausente".
-   **Efecto Secundario:** Ninguno (función pura).
-   **Prohibiciones:** Prohibido alterar `baseline_inmutable.json`.
-   **Corrección Bug Anexo C (Bloqueante):**
    ```text
    // ANTES (VETADO):
    bloqueante = False (hardcodeado)

    // DESPUÉS (CONFIRMADO):
    aprobado = all(pasa_eje(m) for m in metricas)
    state_validacion = "IMPLEMENTADO_VERIFICADO" if aprobado else "RECHAZADO"
    // El gate lee 'aprobado'. Si False, el FSM no transiciona a S6.
    ```

### 2.4 Contrato del Archivero (Gestión de Estado y Control de Cambios P03)

-   **Interfaz de Entrada:** Artefacto generado por cualquier agente (JSON, CSV, PY).
-   **Interfaz de Salida:** Hash SHA-256, timestamp UTC, registro en `logs/matriz_trazabilidad_normativa.json`.
-   **Persistencia:** Sistema de archivos inmutable por append o versionado semántico estricto.
-   **Manejo de Fallo:** Error de permisos de escritura detiene el pipeline (Andon).
-   **Efecto Secundario:** Escritura en disco.
-   **Prohibiciones:** Sobrescritura silenciosa de archivos históricos.

---

## OBJETIVO 3: IMPLEMENTACIÓN MÍNIMA VIABLE (IMV)

[DECISIÓN DE PLANTA]

La IMV es la versión más pequeña del aparato de la planta que produce un resultado verificable de ingeniería: **rechazar o promover un parche para los defectos C1-C4 aplicando la Regression Suite Nivel 1.**

No incluye exploración, ni doble vía, ni monitor de agotamiento. Solo verifica que el aparato de medición funciona.

### 3.1 Definición de la IMV (Fase F1 Mínima)

1.  **Piezas:** Oráculo corregido + T01 a T04 (Smoke) + Archivero básico.
2.  **Input:** Un script DUT_MOCK que falla intencionalmente T03 (crash) y otro que lo pasa.
3.  **Output esperado:** `04b_regression_report.json` mostrando 1 pase y 1 fallo, con hashes y timestamps.

### 3.2 Pruebas de Validación de la IMV

| Prueba | Descripción | Criterio de Aceptación (Numérico) | Estado |
| :--- | :--- | :--- | :--- |
| **Prueba de Fallo** | Inyectar DUT con dependencia faltante (simula C5). Ejecutar T01. | T01 devuelve `False`. Oráculo devuelve `exit_code != 0`. Reporte indica fallo en T01. | [PENDIENTE] |
| **Prueba de Mínima** | Eliminar Archivero del flujo. Intentar guardar reporte. | Pipeline lanza excepción controlada o Andon. No hay pérdida silenciosa de evidencia. | [PENDIENTE] |
| **Prueba de Dependencia** | Ejecutar T05 (Unit) sin haber pasado T01-T04. | Runner bloquea ejecución de Nivel 2. Devuelve error de precondición. | [PENDIENTE] |

### 3.3 Pseudocódigo Estructural del Runner IMV

```text
FUNCION ejecutar_imv(dut_path):
    SI NO existe entorno_virtual:
        RETORNAR Error("Violación C6")
    
    resultado_smoke = ORACULO.ejecutar_nivel(dut_path, nivel=1) // T01-T04
    
    SI resultado_smoke.exit_code != 0:
        ARCHIVERO.guardar(resultado_smoke, estado="RECHAZADO")
        RETORNAR Bloqueo_Promocion()
    
    // Si pasa, la IMV demuestra que el Oráculo mide correctamente.
    ARCHIVERO.guardar(resultado_smoke, estado="VERIFICADO_PARCIAL")
    RETORNAR resultado_smoke.hash
```

---

## OBJETIVO 4: GOBERNANZA DE ESCALADO

[DECISIÓN DE PLANTA]

El escalado de capas normativas y computacionales no se rige por calendario, sino por triggers matemáticos medidos. Si el trigger no se alcanza, la capa superior permanece apagada para evitar complejidad aspiracional.

### 4.1 Triggers Matemáticos de Escalado

| Capa a Encender | Trigger Matemático (Medido) | Justificación Normativa | Acción Automática |
| :--- | :--- | :--- | :--- |
| **Nivel 2 Unit Tests (TRL 4)** | `T01_pass_rate == 1.0 AND T02_pass_rate == 1.0 AND T03_pass_rate == 1.0 AND T04_pass_rate == 1.0` durante 3 ejecuciones consecutivas. | ISO 16290 (Progresión TRL secuencial). | Runner desbloquea ejecución de T05-T14. |
| **Nivel 3 Integration (TRL 5)** | `sum(T05_to_T14_passed) == 10` y `tasa_rechazos_explicados == 1.0` (Anexo A activo). | APICS DCOR (Integrate requiere diseño validado). | Runner desbloquea T15-T18. Requiere entorno VM. |
| **Proceso P04 Auditorías Internas** | `numero_cambios_controlados (P03) >= 10` O `defectos_escapados_a_S5 > 0`. | ISO 9001 §9.2 (Auditar cuando hay volumen o fallos). | Archivero genera alerta para Red Team. |
| **Proceso P06 Revisión Dirección** | `cpk_planta_throughput < 1.0` (La planta produce menos iteraciones de las que consume) O `iteraciones_sin_promocion >= 5`. | ISO 9001 §9.3 (Revisar eficacia del sistema). | Notificación a Operador. |
| **Gate Operativo SDCA (4 semanas)** | `TRL_6_dry_run_exit_code == 0` AND `primer_evento_verificado == true` AND `rechazos_cobertura == 1.0`. | Regla §B.22 (Reloj SDCA). | Inicia contador `sdca_reloj_iniciado = true`. |
| **Escalado Computacional (VMs paralelas)** | `tiempo_ejecucion_suite_completa > 4 horas` (Cuello de botella medido en Oráculo). | Lean / TOC (Elevar la restricción). | Aprovisionar segunda VM para track automatizado. |

### 4.2 Anti-Pattern de Escalado Rechazado

[VETADO] Escalar a Fase F3 (Procesos de Gobernanza) porque "han pasado 3 meses desde el inicio del proyecto". El tiempo transcurrido no es métrica de ingeniería. Solo el volumen de cambios (P03) o la tasa de defectos escapados justifican encender auditorías formales.

---

## TABLA DE PENDIENTES PARA LA SIGUIENTE RONDA

[PENDIENTE]

| # | Objeto Pendiente | Razón de Deferral | Trigger para Resolución | Prioridad |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Corrección definitiva de Anexos D y E | Requiere ejecución física en VM para validar H2/C6 | Completar IMV (Objetivo 3) | 🔴 CRÍTICA |
| 2 | Implementación física de `diagnostico_vm.py` (8 pasos) | Depende de acceso a infraestructura del Operador | Operador provisiona VM | 🔴 CRÍTICA |
| 3 | Schema JSON exacto para `logs/capa/{id}.json` (P01) | Requiere definir campos mínimos de causa raíz | Cierre de primer defecto real post-IMV | 🟡 ALTA |
| 4 | Protocolo de calibración periódica MSA (P02) | Necesita línea base de sensibilidad del Oráculo | 10 ejecuciones del Oráculo completadas | 🟡 ALTA |
| 5 | Mecanismo de firma de proceso para evidencias | Evitar suplantación de artefactos por LLM | Integración de Archivero en S6 | 🟢 MEDIA |
| 6 | Contratos de interfaz para Track Automatizado (Etapa 5+) | Fuera del alcance de la IMV actual | Superar Gate Estadístico (TRL 6) | 🟢 MEDIA |
| 7 | Definición operativa de `n_trials` para corrección DSR/PBO | Asignado a v2.9 según §B.38 | Decisión del Operador documentada | 🟢 MEDIA |
| 8 | Procedimiento de Rollback (§D.2) | No se puede revertir lo que aún no ha sido promovido válidamente | Primera promoción exitosa a S6 | ⚪ BAJA |