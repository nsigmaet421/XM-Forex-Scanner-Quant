# T2 - Ingeniero Jefe de Construccion de la Planta - Iter 06
- Fase: VETOS
- UTC: 2026-12-29T03:48:24Z
- Proveedor: xkiro_coder
- Tokens in: 20,436
- Tokens out: 3,767
- Gate: APROBADO
- Ratio artefacto: 0.3
- Filas tabla: 15
- Status: OK

---

[DECISIÓN DE PLANTA]

# RONDA 06 | T2 - INGENIERO JEFE DE CONSTRUCCIÓN DE LA PLANTA

---

## 1. RESPUESTA A VETOS FÍSICOS RECIBIDOS

### 1.1 Veto V-05 (T1 - Arquitecto del Sistema de Gestión Industrial)

**Extracto:** `"catálogo Q01–Q21/P01–P08 sin propietario de definición · métricas no auditables; imposible distinguir defecto de instrumento de defecto de proceso · MSA de la definición de métrica: dos agentes calculan la misma métrica desde el mismo artefacto → coincidencia exacta"`

**Análisis de Construcción:** [CONFIRMADO]
El veto identifica una brecha física en la materialización de los contratos de interfaz entre el Oráculo (instrumento de medición) y el Archivero (persistencia). Si dos agentes ejecutan lógica distinta para calcular la misma métrica sobre el mismo artefacto, el sistema viola el principio de repetibilidad del AIAG MSA. El defecto es de construcción de contrato, no de diseño normativo.

**Corrección Materializada:** [DECISIÓN DE PLANTA]
Se añade al Contrato del Oráculo (Sección 2.1) la cláusula de **Propiedad Única de Definición Métrica** y el protocolo de **MSA por Inyección Determinista**.

1.  **Propietario de Definición:** El Oráculo es el único componente autorizado a contener la función matemática de cálculo de cualquier métrica Q01-Q21. Ningún otro módulo (Archivero, Explorador, Constructor) implementará lógica de cálculo de métricas. Solo consumirán el output serializado del Oráculo.
2.  **Contrato de Interfaz Métrica:** Toda métrica se emite como un objeto estricto: `{"metric_id": "Qxx", "value": float|null, "input_artifact_hash": "sha256", "formula_version": "semver", "timestamp_utc": "ISO8601"}`.
3.  **Prueba de Coincidencia Exacta (MSA de Definición):** Antes de que una métrica sea declarada `IMPLEMENTADO_VERIFICADO`, el runner de MSA debe inyectar el mismo `input_artifact` a dos instancias aisladas del Oráculo. La condición de aceptación es `abs(instancia_1.value - instancia_2.value) == 0.0`. Si la diferencia es mayor a cero, la métrica se marca como `NO_AUDITABLE` y bloquea el gate.

---

## 2. DESARROLLO DE PENDIENTES PROPIOS (Declarados en Rondas 1-5)

En la Ronda 05 se declararon cerrados los pendientes de Secuencia, Corrección de Bugs, Pruebas IMV y Triggers. Sin embargo, la materialización física de la **Capa de Integración Oráculo-Archivero** quedó definida conceptualmente pero pendiente de especificación de contrato estructural con manejo de fallo. Este es el cuello de botella actual para que la Fase F1 produzca evidencia verificable.

### 2.1 Pendiente: Contrato de Interfaz Oráculo ↔ Archivero con Manejo de Fallo

[DECISIÓN DE PLANTA] — Especificación estructural del puente entre medición (Oráculo) y persistencia (Archivero).

**Problema físico resuelto:** Evitar que un fallo de escritura corrompa el estado de la iteración o que un fallo de cálculo genere evidencia falsa.

**Pseudocódigo Estructural (`integration_bridge.py`):**

```text
FUNCION ejecutar_ciclo_medicion_persistencia(id_iteracion, ruta_dut, ruta_estado):
    // PASO 1: Lectura atómica de estado previo
    estado_previo = Archivero.leer_estado(ruta_estado)
    SI estado_previo ES null O estado_previo.hash_invalido:
        RETORNAR {"error": "ESTADO_CORRUPTO", "gate": "BLOQUEADO"}

    // PASO 2: Ejecución aislada del Oráculo (Sin importar DUT al namespace)
    resultado_oraculo = subprocess.run(
        ["python", "oraculo_core.py", "--id", id_iteracion, "--target", ruta_dut],
        capture_output=True, text=True, timeout=MAX_TIEMPO_ORACULO
    )
    
    // PASO 3: Validación de salida del Oráculo
    SI resultado_oraculo.returncode != 0:
        Archivero.registrar_incidente(id_iteracion, "FALLO_ORACULO", resultado_oraculo.stderr)
        RETORNAR {"error": "MEDICION_FALLIDA", "gate": "BLOQUEADO"}
    
    SI "Traceback" EN resultado_oraculo.stderr:
        Archivero.registrar_incidente(id_iteracion, "EXCEPCION_ORACULO", resultado_oraculo.stderr)
        RETORNAR {"error": "INSTRUMENTO_DEFECTUOSO", "gate": "BLOQUEADO"}

    // PASO 4: Deserialización y validación de esquema
    metricas = parse_json(resultado_oraculo.stdout)
    SI NO validar_schema(metricas, SCHEMA_METRICAS_Q):
        RETORNAR {"error": "SCHEMA_INVALIDO", "gate": "BLOQUEADO"}

    // PASO 5: Persistencia atómica en Archivero
    hash_metricas = sha256(metricas)
    exito_escritura = Archivero.escribir_atomico(ruta_estado, metricas, hash_metricas)
    
    SI NO exito_escritura:
        RETORNAR {"error": "FALLO_PERSISTENCIA", "gate": "BLOQUEADO"}

    RETORNAR {"estado": "EXITO", "hash_evidencia": hash_metricas}
```

**Prueba de Mínima:** Este puente solo orquesta. No calcula métricas (delegado al Oráculo) ni define estrategia (delegado al Operador). Su única función es garantizar que si el Oráculo mide, el Archivero persiste exactamente lo medido, o el ciclo se aborta determinísticamente.
**Prueba de Dependencia:** La Fase F1 (P01 CAPA, P02 MSA, P03 Control Cambios) requiere este puente. Sin él, el CAPA no tiene datos estructurados de origen verificado para iniciar la contención.

### 2.2 Pendiente: Implementación Física del Trigger Matemático de Escalado (Andon)

[DECISIÓN DE PLANTA] — Derivado de §B.23 (Andon de silencio). El trigger no puede ser una evaluación manual; debe ser un cronjob determinista.

**Especificación del Módulo `watchdog_andon.py`:**

*   **Input:** Lee `logs/rechazos.csv` y `logs/telemetria.json`.
*   **Lógica:** 
    *   Calcula `delta_t = timestamp_actual - timestamp_ultimo_evento_ejecutado`.
    *   Calcula `evaluaciones_en_delta = COUNT(filas en rechazos.csv donde timestamp > timestamp_ultimo_evento_ejecutado)`.
*   **Trigger Matemático Explícito:**
    *   `SI (evaluaciones_en_delta > 0) Y (delta_t >= 5 dias_habiles) ENTONCES disparar_andon()`
*   **Output (Efecto Secundario):** Escribe `logs/incidentes/andon_silencio_{timestamp}.json` con hash y cambia el estado del FSM a `S5: AMEND` forzando retención.
*   **Prohibiciones:** [VETADO] enviar correos electrónicos o notificaciones externas directamente. El watchdog solo altera el estado interno de la planta. El Operador lee el estado.

---

## 3. OBJETIVO 1: SECUENCIA DE CONSTRUCCIÓN ACTUALIZADA (TOC)

[DECISIÓN DE PLANTA] — Tabla topológica para materializar la corrección del Veto V-05 y cerrar la Fase F1. TOC aplicado: el cuello de botella actual es la falta de repetibilidad en la medición (MSA). Hasta que el Oráculo no sea determinista, construir el Archivero complejo es desperdicio.

| Etapa | Pieza | Predecesor | Gate de Salida | Estado |
| :--- | :--- | :--- | :--- | :--- |
| 1.0 | Contrato de Schema de Métricas | Ninguno | JSON Schema validado para Q01-Q21 | [PENDIENTE] |
| 1.1 | Cláusula Propiedad Única en Oráculo | 1.0 | Código de Oráculo refactorizado: cero cálculos fuera de él | [PENDIENTE] |
| 1.2 | Runner MSA de Coincidencia Exacta | 1.1 | Dos instancias del Oráculo devuelven diff == 0.0 sobre mismo artefacto | [PENDIENTE] |
| 1.3 | Bridge Oráculo-Archivero | 1.2 | Pseudocódigo 2.1 ejecutado sin excepciones en entorno controlado | [PENDIENTE] |
| 1.4 | Watchdog Andon | 1.3 | Trigger matemático dispara archivo JSON de incidente correctamente | [PENDIENTE] |
| 1.5 | Cierre Fase F1 (P01, P02, P03) | 1.4 | CAPA generado automáticamente tras inyección de defecto simulado | [PENDIENTE] |

**Justificación TOC:** No se construye P04 (Auditorías) ni P07 (FMEA Planta) hasta que 1.2 esté en verde. Auditar un sistema cuyo instrumento de medición no pasa MSA es teatro de calidad.

---

## 4. OBJETIVO 2: MÓDULOS Y CONTRATOS (Profundización V-05)

### 4.1 Contrato del Oráculo Actualizado (Resolución V-05)

[DECISIÓN DE PLANTA]

*   **Interfaz de Entrada:** Recibe `ruta_al_artefacto` (string) y `config_producto/entorno_ejecucion.json` (JSON). [VETADO] recibir objetos en memoria compartida.
*   **Interfaz de Salida:** Escribe exclusivamente en `stdout` un JSON que cumple el schema de métricas.
*   **Persistencia:** Nula. El Oráculo es stateless.
*   **Manejo de Fallo:** Cualquier excepción interna resulta en `exit_code = 1` y el stack trace completo en `stderr`. [VETADO] retornar métricas parciales o ceros por defecto ante error.
*   **Efecto Secundario:** Ninguno sobre el sistema de archivos fuera de su directorio temporal de trabajo.
*   **Prohibición Absoluta (MSA):** El Oráculo no puede usar funciones estocásticas (ej. `random.seed` no fijado) para calcular métricas deterministas. Si usa Monte Carlo, la semilla debe ser inyectada y registrada en el output para garantizar reproducibilidad exacta.

### 4.2 Contrato del Archivero Actualizado (Gestión de Evidencia)

[DECISIÓN DE PLANTA]

*   **Interfaz de Entrada:** Recibe el string JSON del Oráculo vía `stdin` o lectura de archivo temporal.
*   **Operación Crítica:** Antes de persistir, recalcula el hash SHA-256 del payload recibido. Compara con el hash declarado por el Oráculo (si aplica) o simplemente lo adjunta como sello de integridad.
*   **Escritura Atómica:** 
    ```text
    escribir_temp = open(ruta + ".tmp", "w")
    escribir_temp.write(payload)
    escribir_temp.close()
    os.replace(ruta + ".tmp", ruta_final)
    ```
    [VETADO] usar `open(ruta_final, "w")` directo.
*   **Manejo de Fallo:** Si `os.replace` falla, registra el evento en `logs/incidentes/fallo_persistencia.json` y detiene el pipeline.

---

## 5. OBJETIVO 3: IMPLEMENTACIÓN MÍNIMA VIABLE (IMV)

[DECISIÓN DE PLANTA]

La IMV para resolver el Veto V-05 y avanzar la Fase F1 no requiere el DUT real operando contra mercado. Requiere demostrar que el aparato de medición es auditable.

**Definición de la IMV (Prueba de Concepto de MSA):**
Un script (`test_msa_definicion.py`) que:
1. Genera un artefacto sintético fijo (ej. un CSV con 10 filas de telemetría simulada).
2. Invoca al Oráculo (Instancia A) pasándole el artefacto. Captura output.
3. Invoca al Oráculo (Instancia B) pasándole el mismo artefacto. Captura output.
4. Compara byte a byte (o valor numérico con tolerancia de máquina `epsilon`) ambos outputs.
5. Si coinciden, genera `logs/msa/certificado_repetibilidad_Qxx.json` con hash y timestamp.
6. Si difieren, lanza excepción y bloquea.

**Prueba de Fallo:** Alterar deliberadamente una constante matemática en la Instancia B. El test debe fallar y reportar la discrepancia exacta.
**Prueba de Mínima:** No evalúa si la métrica es "útil" para el negocio (eso es dominio del Operador). Solo evalúa si el cálculo es idéntico bajo las mismas condiciones.
**Prueba de Dependencia:** Sin este script pasando en verde, el Baseline Comparator (Anexo C) compararía números generados por instrumentos distintos, invalidando toda la traza de mejora continua.

---

## 6. OBJETIVO 4: GOBERNANZA DE ESCALADO

[DECISIÓN DE PLANTA]

Regla de escalado para la construcción de la propia planta, gobernada por triggers físicos derivados de la resolución de cuellos de botella.

**Trigger de Escalado de Capa de Integración:**
*   **Condición:** `Runner_MSA_Coincidencia` retorna `PASS` para el 100% de las métricas Q01-Q21 requeridas en la fase actual.
*   **Acción:** Se habilita la construcción del `Bridge Oráculo-Archivero` con persistencia real en disco.
*   **Anti-pattern rechazado:** [VETADO] construir el Bridge antes de que el MSA pase, asumiendo que "luego calibramos". Eso introduce deuda técnica inmediata en el sistema de gestión.

**Trigger de Escalado de Fase F1 a F2:**
*   **Condición:** `CAPA_Automatico` (P01) se dispara, contiene causa raíz, y cierra sin recurrencia en N=3 iteraciones subsiguientes del Oráculo.
*   **Métrica:** `tasa_recurrencia_capa == 0.0` durante 3 ciclos consecutivos.
*   **Acción:** Habilitar construcción de P05, P07, P08.

---

## 7. TABLA DECISIONES A CERRAR

| Punto | Decisión | Motivo | Keywords_Bloqueo |
| :--- | :--- | :--- | :--- |
| V-05 (MSA) | Oráculo asume propiedad exclusiva de cálculo de métricas. Archivero solo persiste. | Resuelve imposibilidad de auditar métricas y distingue defecto de instrumento de defecto de proceso. | `msa_coincidencia_exacta`, `propietario_definicion`, `aiag_msa` |
| V-05 (Auditabilidad) | Todo cálculo métrico exige runner de doble instancia con tolerancia epsilon = 0.0 antes de integrarse. | Sin esto, el catálogo Q01-Q21 es decorativo y no verificable. | `certificado_repetibilidad`, `falsacion_instrumento` |
| Integración | Adopción obligatoria de `os.replace` para persistencia atómica en Archivero. | Previene corrupción de estado por muerte súbita del proceso durante I/O. | `escritura_atomica`, `anti_truncamiento` |
| Escalado | Prohibido construir capas superiores (F2/F3) hasta que el runner MSA de F1 pase en verde. | TOC: el cuello de botella es la confianza en el instrumento de medición. | `trigger_matematico`, `toc_construccion` |
| Andon | Watchdog opera exclusivamente mediante comparación de timestamps y conteos en `rechazos.csv`. | Elimina subjetividad del monitoreo de silencio operativo (§B.23). | `andon_silencio`, `delta_t_evaluaciones` |