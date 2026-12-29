# T2 - Ingeniero Jefe de Construccion de la Planta - Iter 02
- Fase: DIVERGENCIA
- UTC: 2026-12-29T03:17:42Z
- Proveedor: xkiro_coder
- Tokens in: 18,460
- Tokens out: 4,244
- Gate: APROBADO
- Ratio artefacto: 0.658
- Filas tabla: 43
- Status: OK

---

[DECISIÓN DE PLANTA] — Ronda 02. Capa de Análisis y Especificación Estructural Profunda.

# OBJETO DE TRABAJO
Materializar la Planta de I+D+i Industrial (v2.8) mediante contratos verificables, secuencia topológica estricta bajo Teoría de Restricciones (TOC), Implementación Mínima Viable (IMV) con pruebas de falsación y gobernanza de escalado determinista. El dominio es ingeniería de sistemas y calidad industrial. Cero intervención en parámetros del DUT o estrategia operativa.

---

# OBJETIVO 1: SECUENCIA DE CONSTRUCCIÓN (TOC APLICADO A LA CONSTRUCCIÓN)

[CONFIRMADO] — La restricción (cuello de botella) actual de la planta es la ausencia de capacidad de medición determinista. Sin Oráculo funcional y Regression Suite corregida, los procesos P01-P09 (Sección 16.3) no pueden generar evidencia verificable (Sección 16.10). TOC dicta explotar la restricción antes de elevarla.

La secuencia topológica resuelve las Etapas 0 a 1.5 (§B.34) y habilita la Fase F1 (§16.8).

| Etapa TOC | Pieza a Construir | Predecesor Estricto | Gate de Salida (Criterio Numérico) | Defectos v2.8 Resueltos |
| :--- | :--- | :--- | :--- | :--- |
| 1.0 | Entorno Virtual Aislado | Ninguno | `python -c "import sys; print(sys.prefix)"` != intérprete global. Exit code 0. | C5, C6 |
| 1.1 | Módulo `rejection_logging.py` (Anexo A) | 1.0 | Escritura exitosa en `logs/rechazos.csv`. Schema validado por JSON Schema. Tasa explicación = 100%. | C3 |
| 1.2 | Motor del Oráculo (`oraculo_core.py`) | 1.0, 1.1 | Ejecuta AST check + test unitario aislado. Retorna JSON con `hash_sha256` y `timestamp_utc`. | C20, C21 |
| 1.3 | Runner de Regresión Corregido (Anexo B) | 1.2 | Ejecuta T01-T04 (Smoke) en < 5 min. Captura real de `TimeoutExpired` (corrige bug Anexo B). | C7, C8, Bug B |
| 1.4 | Comparador de Baseline Corregido (Anexo C) | 1.3 | Lógica `direction-aware` ejecutada. `estado_validacion` transita de `NO_VALIDADO` a `VALIDADO` o `RECHAZADO` (corrige bug Anexo C). | C19, Bug C |
| 1.5 | Archivero (Control de Cambios P03) | 1.4 | Todo output de 1.1-1.4 persiste en `logs/evidencias/index.json` con hash inmutable. | C24, C26 |

[DECISIÓN DE PLANTA] — Orden topológico justificado: El Archivero (1.5) depende del Comparador (1.4), que depende del Runner (1.3), que depende del Oráculo (1.2). Invertir este orden genera artefactos sin verificación (Teatro de Calidad).

---

# OBJETIVO 2: MÓDULOS Y CONTRATOS (CAPA DE ANÁLISIS)

[DECISIÓN DE PLANTA] — Los contratos de la Ronda 01 se elevan a especificación de manejo de fallos, efectos secundarios y prohibiciones absolutas.

### 2.1 Contrato del Oráculo (`oraculo_core.py`) - Análisis de Fallos

| Interfaz | Especificación Determinista |
| :--- | :--- |
| **Entrada** | `ruta_codigo_dut` (string), `config_producto/entorno_ejecucion.json` (JSON object). |
| **Salida** | `04_evidencia_oraculo.json` conteniendo: `test_id`, `status` (PASS/FAIL/BLOCKED), `hash_sha256`, `timestamp_utc`. |
| **Persistencia** | Append-only a `logs/evidencias/index.json`. |
| **Manejo de Fallo** | Si `FileNotFoundError`: retorna `BLOCKED` con motivo. Si `SyntaxError` en DUT: retorna `FAIL` inmediato. Si timeout > 30s (T03): mata proceso hijo, retorna `FAIL`. Nunca retorna `True` en excepción no controlada. |
| **Efecto Secundario** | Generación de subproceso OS aislado. Lectura de disco. |
| **Prohibiciones** | [VETADO] Modificar variables de entorno globales. [VETADO] Importar módulos del DUT directamente al namespace del Oráculo (usar subprocess/AST). [VETADO] Retornar exit code 0 si el proceso hijo falló (Resuelve C8). |

### 2.2 Contrato del Archivero y Control de Cambios (P03) - Análisis Estructural

El Archivero materializa el Proceso P03 (§16.3) y previene C24/C26.

```text
// PSEUDOCÓDIGO ESTRUCTURAL: ARCHIVERO (CONTROL DE CAMBIOS)
FUNCTION archivar_evidencia(artefacto, tipo_proceso):
    // 1. Validación de entrada
    IF artefacto IS NULL OR tipo_proceso NOT IN ["ORACULO", "REGRESSION", "BASELINE"]:
        RAISE ERROR "Contrato de interfaz violado"
    
    // 2. Generación de evidencia verificable (§16.10)
    timestamp = GET_UTC_ISO8601()
    payload = SERIALIZE_JSON(artefacto)
    hash_sha = SHA256(payload)
    
    // 3. Persistencia Atómica (Previene corrupción por crash)
    temp_path = "logs/evidencias/.tmp_" + hash_sha
    WRITE_FILE(temp_path, payload)
    RENAME_ATOMIC(temp_path, "logs/evidencias/" + hash_sha + ".json")
    
    // 4. Actualización de Índice (Append-only)
    index_entry = {"hash": hash_sha, "timestamp": timestamp, "tipo": tipo_proceso}
    APPEND_JSON_LINE("logs/evidencias/index.json", index_entry)
    
    RETURN hash_sha
```

### 2.3 Contrato de Diagnóstico de Runtime (Anexo E Corregido)

[HIPÓTESIS] — El bug reportado en §B.37 ("No verifica problema de intérprete en script de arranque") se resuelve inyectando un paso cero obligatorio.

| Paso | Verificación | Método Determinista | Defecto/Hipótesis Cubierta |
| :--- | :--- | :--- | :--- |
| 0 | Intérprete del script `.bat`/`.sh` coincide con entorno virtual | Parsear línea `shebang` o comando de ejecución. Comparar con `sys.executable` del venv. | C6, Bug E |
| 1 | Dependencia crítica importable | `subprocess.run([venv_python, "-c", "import dep"])` == 0 | H2, C5 |
| 2 | Permisos de ejecución | API call `account_info()` != `None` AND `execution_allowed == True` | H3, C8 |

### 2.4 Contrato del Baseline Comparator (Anexo C Corregido)

[CONFIRMADO] — El bug "bloqueante siempre False" (§B.37) invalida el gate estadístico. La corrección exige lógica booleana estricta sobre todos los ejes.

```text
// PSEUDOCÓDIGO ESTRUCTURAL: COMPARADOR DIRECTION-AWARE CORREGIDO
FUNCTION evaluar_promocion(candidato_metrics, baseline_metrics, direcciones, tolerancias):
    estado_final = "VALIDADO"
    
    FOR EACH eje IN direcciones.keys():
        valor_c = candidato_metrics[eje]
        valor_b = baseline_metrics[eje]
        tol = tolerancias[eje]
        dir = direcciones[eje]
        
        IF valor_c IS NULL OR valor_b IS NULL:
            RETURN "BLOQUEADO_NULL" // No rellenar nulls
        
        IF dir == "max":
            pasa_eje = (valor_c >= (valor_b - tol))
        ELSE IF dir == "min":
            pasa_eje = (valor_c <= (valor_b + tol))
            
        IF pasa_eje == FALSE:
            estado_final = "RECHAZADO"
            BREAK // Un solo fallo rechaza todo (Gate Estadístico estricto)
            
    // Corrección del Bug Anexo C:
    UPDATE logs/baseline_inmutable.json SET estado_validacion = estado_final
    
    RETURN estado_final
```

---

# OBJETIVO 3: IMPLEMENTACIÓN MÍNIMA VIABLE (IMV)

[DECISIÓN DE PLANTA] — La IMV no es el DUT funcionando. Es la **infraestructura mínima de la planta capaz de medir, rechazar y archivar evidencia de forma determinista**. Corresponde a las Etapas TOC 1.0 a 1.3.

### 3.1 Definición de la IMV (Fase F1 Mínima Operativa)

La IMV consta de exactamente 4 scripts ejecutables en orden topológico:
1. `setup_env.sh` (Garantiza Etapa 1.0)
2. `rejection_logger.py` (Garantiza Etapa 1.1)
3. `oraculo_smoke.py` (Ejecuta exclusivamente T01-T04 de §B.26) (Garantiza Etapa 1.2 y 1.3)
4. `archivar.py` (Garantiza Etapa 1.5)

### 3.2 Las Tres Pruebas de Falsación de la IMV

Para que la IMV sea aceptada como infraestructura válida, debe fallar predictiblemente ante inyecciones de error.

| Prueba | Inyección de Error (Setup) | Resultado Esperado de la IMV | Anti-pattern evitado |
| :--- | :--- | :--- | :--- |
| **Prueba de Fallo** | Se elimina una dependencia crítica del `requirements.txt` antes de correr `oraculo_smoke.py`. | Test T01 retorna `FAIL`. `oraculo_smoke.py` termina con exit code 1. Archivero registra `FAIL` con hash. | Teatro de calidad (Oráculo que aprueba entornos rotos). |
| **Prueba de Mínima** | Se intenta ejecutar `archivar.py` sin haber corrido primero `oraculo_smoke.py`. | `archivar.py` lanza excepción `MissingDependencyError: oraculo_smoke no ha generado evidencia`. | Complejidad aspiracional (módulos sueltos sin flujo). |
| **Prueba de Dependencia** | Se inyecta un defecto C8 (exit code 0 tras error) en un script falso del DUT. | `oraculo_smoke.py` (Test T03/T04) detecta inconsistencia entre logs internos y exit code. Retorna `FAIL`. | Deriva conversacional (confiar en el reporte del DUT). |

### 3.3 Integración con el Sistema de Gestión (P01 CAPA)

[CONFIRMADO] — Cuando la Prueba de Fallo detecta un defecto real en el DUT durante la ejecución de la IMV, el Oráculo emite el trigger para P01 (§16.3).

```json
{
  "capa_trigger": {
    "id_defecto": "C8",
    "fuente_deteccion": "oraculo_smoke.py -> T04",
    "evidencia_hash": "<SHA256_DEL_LOG>",
    "timestamp_utc": "2026-12-29TXX:XX:XXZ",
    "accion_requerida": "CONTENCION_INMEDIATA",
    "estado": "ABIERTO"
  }
}
```
Este JSON es el input inmutable para el proceso P01. La planta no corrige el DUT; genera el ticket CAPA estructurado.

---

# OBJETIVO 4: GOBERNANZA DE ESCALADO

[DECISIÓN DE PLANTA] — El escalado de fases (F1 → F2 → F3 → F4) y de capas normativas no obedece a calendarios. Obedece a triggers matemáticos medidos por la propia IMV.

### 4.1 Triggers Matemáticos Explícitos

| Transición | Condición Matemática Necesaria y Suficiente | Variable Medida | Instrumento |
| :--- | :--- | :--- | :--- |
| **F0 → F1** | `COUNT(matriz_trazabilidad WHERE estado == 'IMPLEMENTADO_VERIFICADO') / TOTAL_REQUISITOS_F1 >= 1.0` | Cobertura de requisitos críticos | Archivero |
| **F1 → F2** | `SUM(capas_cerradas_P01) >= 3` AND `TASA_RECURRENCIA_DEFECTOS_SMOKE < 0.05` (en últimas 20 iteraciones) | Estabilidad del Oráculo y madurez CAPA | Dashboard P01 |
| **F2 → F3** | `RPN_RESIDUAL_FMEA_PLANTA <= UMBRAL_OPERADOR` AND `PROVEEDORES_CON_SLA_ACTIVO / TOTAL_PROVEEDORES == 1.0` | Riesgo controlado y cadena de suministro estable | P07, P05 |
| **Escalado TRL 4 → TRL 5** | `SUM(tests_T01_to_T22 WHERE status == 'PASS') == 22` | Suite completa en verde | Regression Runner |
| **Inicio Reloj SDCA** | `(TRL >= 3 AND TRL <= 6)` AND `EVENT_COUNT_LIVE >= 1` AND `REJECTION_RATE_EXPLAINED == 1.0` | Cumplimiento §B.22 | Oráculo + Rejection Logger |

[VETADO] Escalar a Fase F3 (Procesos de Gobernanza P04, P06, P09) porque "han pasado 3 meses desde el inicio del proyecto". El tiempo transcurrido no es métrica de ingeniería.
[VETADO] Escalar a TRL 5 si `T01-T04` pasan pero `T05-T22` no están implementados. La suite es indivisible para promoción de nivel.

### 4.2 Protocolo de Andon Automático (Derivado de §B.23)

[CONFIRMADO] — La regla de silencio de 5 días hábiles se implementa como función de vigilancia continua dentro de la IMV.

```text
// PSEUDOCÓDIGO ESTRUCTURAL: ANDON DE SILENCIO
CONSTANTE DIAS_HABILES_MAX = 5

FUNCTION verificar_andon_silencio():
    eval_totales = LEER("logs/evaluaciones_totales.counter")
    eventos_ejec = LEER("logs/eventos_ejecutados.counter")
    dias_sin_evento = CALCULAR_DIAS_HABILES(ULTIMO_EVENTO_TIMESTAMP, NOW_UTC())
    
    IF (eval_totales > 0) AND (eventos_ejec == 0) AND (dias_sin_evento >= DIAS_HABILES_MAX):
        GENERAR_ALERTA("ANDON_SILENCIO_DISPARADO")
        BLOQUEAR_PROMOCION() // Impide transición de estado FSM
        CREAR_CAPA(tipo="INCIDENTE_INTEGRACION", ref="§B.23")
```

### 4.3 Gestión de Nulos en Objetivos del Operador

[DECISIÓN DE PLANTA] — Conforme a la Regla de Frontera 6 y §14:
Si `objetivos_operador.json` contiene valores `null` para umbrales de escalado, la función de evaluación del Baseline Comparator retorna `BLOQUEADO_NULL`.
*   **Razón:** La planta mide contra límites. Sin límite declarado por el Operador, la métrica es `null`.
*   **Acción:** Se emite alerta al Operador. La planta NO infiere ni rellena valores por defecto basados en literatura o promedios históricos.

---

# TABLA DE PENDIENTES PARA LA SIGUIENTE RONDA

| ID | Pendiente | Justificación Técnica | Dependencia | Estado |
| :--- | :--- | :--- | :--- | :--- |
| P-R2-01 | Definir estructura exacta de `catalogo_filtros_dut.json` | Requerido para que `rejection_logger.py` valide códigos de filtro dinámicamente (C3). | Operador | [PENDIENTE] |
| P-R2-02 | Procedimiento de cálculo de DSR/PBO integrado en Baseline Comparator | §B.25 exige corrección por selección múltiple. El pseudocódigo actual compara métricas directas. | F1 | [PENDIENTE] |
| P-R2-03 | Mecanismo de Mutation Testing para la Regression Suite | Garantizar que T01-T22 realmente detectan los defectos C1-C26 y no son tests ciegos. | F2 | [PENDIENTE] |
| P-R2-04 | Diseño de esquema JSON para P02 (Certificado MSA del Oráculo) | El Oráculo es un instrumento de medición. Requiere calibración documentada según AIAG MSA. | F1 | [PENDIENTE] |
| P-R2-05 | Regla de pausa del reloj SDCA en días de silencio | §B.23 dispara alerta, pero no define si el reloj de 4 semanas se congela o se resetea. | Operador | [PENDIENTE] |
| P-R2-06 | Materialización de `diagnostico_vm.py` (Anexo E) con corrección de intérprete | Bug reportado en §B.37. Necesario para confirmar/refutar H1-H6. | F0 | [PENDIENTE] |
| P-R2-07 | Definición operacional de `n_trials` para alimentar matriz de trazabilidad | §D.3 pendiente. Impacta directamente el cálculo de PBO en el Baseline Comparator. | Operador | [PENDIENTE] |
| P-R2-08 | Contratos de interfaz para Track Manual vs Track Automatizado (§B.16) | Evitar colisión de escritura en `research/shared/indice_resultados.json`. | F3 | [PENDIENTE] |