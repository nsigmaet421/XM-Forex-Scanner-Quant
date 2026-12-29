# T2 - Ingeniero Jefe de Construccion de la Planta - Iter 03
- Fase: DIVERGENCIA
- UTC: 2026-12-29T03:26:58Z
- Proveedor: xkiro_max
- Tokens in: 18,552
- Tokens out: 4,213
- Gate: APROBADO
- Ratio artefacto: 0.517
- Filas tabla: 22
- Status: OK

---

[DECISIÓN DE PLANTA]

# RONDA 03 | INGENIERO JEFE DE CONSTRUCCIÓN DE LA PLANTA | CAPA: ANÁLISIS E INTEGRACIÓN FÍSICA

## OBJETIVO 1: SECUENCIA DE CONSTRUCCIÓN (TOC APLICADO A LA CONSTRUCCIÓN)

[CONFIRMADO] — Metodología consolidada: Teoría de Restricciones (TOC, Goldratt) aplicada a la gestión de proyectos mediante Cadena Crítica (CCPM). La restricción actual es el cuello de botella de verificación física. Sin Oráculo determinista y Regression Suite ejecutable, los procesos P01-P09 son teatro de calidad.

[DECISIÓN DE PLANTA] — Orden topológico estricto para materializar Fase F1 + Etapa 1/1.5. No se construye en paralelo lo que tiene dependencia secuencial de evidencia.

| Etapa | Pieza a Materializar | Predecesor Estricto | Gate de Salida (Criterio Numérico) | Justificación TOC |
| :--- | :--- | :--- | :--- | :--- |
| 1.0 | `diagnostico_vm.py` (Anexo E corregido) | Ninguno | Exit code 0 o 1 documentado. H1-H6 resueltas a `[CONFIRMADO]` o `[VETADO]`. | Sin diagnóstico, no hay entorno válido. Es el prerrequisito físico. |
| 1.1 | `oraculo_core.py` (Módulo de ejecución aislada) | 1.0 | Ejecuta script externo vía `subprocess`, captura `stdout/stderr`, retorna exit code real. | El Oráculo es la restricción del sistema. Sin él, no hay medición. |
| 1.2 | `regression_runner.py` (Anexo B corregido) | 1.1 | Ejecuta T01-T04 (Smoke) contra un DUT mock. Reporta JSON con hash. | Depende del Oráculo para ejecutar. Sin runner, no hay suite. |
| 1.3 | `archivero_state.py` (Persistencia atómica P03) | 1.2 | Escritura segura de `estado.json.tmp` -> `os.replace()`. Lectura validada por schema. | Sin persistencia atómica, el runner corrompe estado en reinicio (C10). |
| 1.4 | `baseline_comparator.py` (Anexo C corregido) | 1.3 | Compara dos JSONs direction-aware. Retorna `bool` y `dict` de desviaciones. | Requiere estado archivado para comparar. Sin esto, el gate de promoción no existe. |
| 1.5 | Integración CAPA Automática (P01) | 1.2, 1.4 | Fallo en T01-T04 genera automáticamente `logs/capa/{id}.json` con campos mínimos. | Cierra el ciclo F1. El defecto detectado se convierte en no-conformidad registrada. |

[VETADO] Construir P04 (Auditorías), P06 (Revisión Dirección) o P08 (Competencia) en esta fase. No hay datos operativos que auditar ni revisar. Deriva conversacional y teatro de calidad.

---

## OBJETIVO 2: MÓDULOS Y CONTRATOS (CAPA DE ANÁLISIS ESTRUCTURAL)

[HIPÓTESIS] — Los contratos definidos en Ronda 01 y 02 carecen de especificación de concurrencia y manejo de estado transitorio. Se añade capa de análisis de integridad física.

### 2.1 Contrato del Archivero (`archivero_state.py`) - Persistencia Atómica

[DECISIÓN DE PLANTA] — Resuelve defectos C10 (contaminación de contadores) y C21 (operaciones antes de inicializar DB).

*   **Interfaz de Entrada:** `ruta_archivo: str`, `datos: dict`, `schema_validacion: dict`.
*   **Interfaz de Salida:** `bool` (éxito/fracaso).
*   **Persistencia:** Sistema de archivos local. Prohibido uso de bases de datos relacionales para estado transitorio de iteración.
*   **Manejo de Fallo:** Si `os.replace()` falla por permiso o disco lleno, lanza excepción controlada y detiene el pipeline. Nunca deja archivo `.tmp` huérfano sin log de error.
*   **Efecto Secundario:** Modifica estado en disco.
*   **Prohibiciones:** [VETADO] Usar `open(ruta, 'w')` directo (riesgo de truncamiento si el proceso muere durante la escritura). [VETADO] Leer estado sin validar hash previo.

```python
# Pseudocódigo estructural obligatorio
import os, json, hashlib

def guardar_estado_atomico(ruta_destino: str, datos: dict) -> bool:
    ruta_tmp = f"{ruta_destino}.tmp"
    try:
        # 1. Serialización determinista
        payload = json.dumps(datos, sort_keys=True, separators=(',', ':'))
        hash_actual = hashlib.sha256(payload.encode('utf-8')).hexdigest()
        datos['_hash'] = hash_actual
        
        # 2. Escritura en archivo temporal
        with open(ruta_tmp, 'w', encoding='utf-8') as f:
            json.dump(datos, f, sort_keys=True)
            
        # 3. Reemplazo atómico (garantía de OS)
        os.replace(ruta_tmp, ruta_destino)
        return True
    except Exception as e:
        if os.path.exists(ruta_tmp):
            os.remove(ruta_tmp)
        registrar_error_p01(e) # Dispara CAPA
        return False
```

### 2.2 Contrato del Oráculo (`oraculo_core.py`) - Aislamiento de Memoria

[DECISIÓN DE PLANTA] — Resuelve defectos C5, C6, C8, C20. El Oráculo no comparte espacio de memoria con el DUT.

*   **Interfaz de Entrada:** `ruta_script_dut: str`, `ruta_config: str`, `timeout_segundos: int`.
*   **Interfaz de Salida:** `OraculoResult` (dataclass inmutable con `exit_code`, `stdout_hash`, `stderr_hash`, `duracion_ms`).
*   **Persistencia:** Null. El Oráculo es stateless entre ejecuciones.
*   **Manejo de Fallo:** Si `TimeoutExpired` ocurre, mata el árbol de procesos hijo (no solo el padre) y retorna `exit_code = -1`.
*   **Efecto Secundario:** Consumo de CPU/RAM del sistema host.
*   **Prohibiciones:** [VETADO] `import modulo_dut`. [VETADO] Retornar `exit_code = 0` si `stderr` contiene "Traceback".

```python
# Pseudocódigo estructural obligatorio
import subprocess, time, hashlib

def ejecutar_prueba(ruta_script: str, env_aislado: dict, timeout: int) -> dict:
    inicio = time.monotonic()
    try:
        proceso = subprocess.run(
            ['python', ruta_script],
            env=env_aislado,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        duracion = time.monotonic() - inicio
        return {
            "exit_code": proceso.returncode,
            "stdout_hash": hashlib.sha256(proceso.stdout.encode()).hexdigest(),
            "stderr_hash": hashlib.sha256(proceso.stderr.encode()).hexdigest(),
            "duracion_ms": round(duracion * 1000, 2)
        }
    except subprocess.TimeoutExpired:
        return {"exit_code": -1, "error": "TIMEOUT", "duracion_ms": timeout * 1000}
```

### 2.3 Contrato del Baseline Comparator (`baseline_comparator.py`) - Lógica Direction-Aware

[DECISIÓN DE PLANTA] — Corrige bug de Anexo C v2.8 (bloqueante siempre `False`).

*   **Interfaz de Entrada:** `candidato_metrics: dict`, `baseline_metrics: dict`, `directions: dict`, `tolerances: dict`.
*   **Interfaz de Salida:** `bool` (pasa_gate), `dict` (desglose_por_eje).
*   **Persistencia:** Null. Función pura.
*   **Manejo de Fallo:** Si una métrica requerida es `null` en candidato o baseline, retorna `pasa_gate = False` y registra causa.
*   **Prohibiciones:** [VETADO] Asumir dirección "max" por defecto. [VETADO] Ignorar tolerancias.

```python
# Pseudocódigo estructural obligatorio
def evaluar_promocion(candidato: dict, baseline: dict, direcciones: dict, tolerancias: dict) -> tuple[bool, dict]:
    resultados = {}
    pasa_gate = True
    
    for metrica, direccion in direcciones.items():
        val_c = candidato.get(metrica)
        val_b = baseline.get(metrica)
        tol = tolerancias.get(metrica, 0.0)
        
        if val_c is None or val_b is None:
            resultados[metrica] = {"estado": "FALLO_NULL", "pasa": False}
            pasa_gate = False
            continue
            
        if direccion == "max":
            limite = val_b - tol
            ok = val_c >= limite
        elif direccion == "min":
            limite = val_b + tol
            ok = val_c <= limite
        else:
            raise ValueError(f"Dirección desconocida: {direccion}")
            
        resultados[metrica] = {"valor": val_c, "limite": limite, "pasa": ok}
        if not ok:
            pasa_gate = False
            
    return pasa_gate, resultados
```

---

## OBJETIVO 3: IMPLEMENTACIÓN MÍNIMA VIABLE (IMV)

[CONFIRMADO] — Definición de IMV para Fase F1: El conjunto mínimo de scripts que puede detectar un fallo conocido (C1-C4) en el DUT, registrar la no conformidad (P01) y archivar la evidencia de forma atómica (P03), sin intervención manual intermedia.

### 3.1 Pruebas de Validación de la IMV (Falsación)

[DECISIÓN DE PLANTA] — Las tres pruebas obligatorias aplicadas al Runner integrado:

1.  **Prueba de Fallo (Inyección de Defecto):** Se crea un `dut_mock_falso.py` que simula el defecto C8 (salida código 0 ante error).
    *   *Criterio de éxito:* El `regression_runner.py` ejecuta T03/T04, el Oráculo lee el `stderr`, detecta la traza de error, fuerza `exit_code = 1` internamente, y el test T03 reporta `FALLA`.
    *   *Si el test reporta PASA:* La IMV está defectuosa.
2.  **Prueba de Mínima (Reducción de Complejidad):** Se elimina la lógica de reporte HTML/Dashboard del runner.
    *   *Criterio de éxito:* El runner sigue produciendo `04b_regression_report.json` válido y legible por el `baseline_comparator.py`. Todo lo que no alimente el gate de salida es desperdicio (Lean).
3.  **Prueba de Dependencia (Corte de Suministro):** Se revoca el permiso de escritura en el directorio de logs antes de ejecutar la suite.
    *   *Criterio de éxito:* El `archivero_state.py` captura la excepción, no deja archivos `.tmp` corruptos, detiene la ejecución limpiamente y dispara alerta. No entra en bucle infinito.

### 3.2 Flujo de Datos de la IMV (Diagrama Estructural)

```text
[DUT_MOCK] --(subprocess)--> [ORACULO_CORE] --(OraculoResult)--> [REGRESSION_RUNNER]
                                                                          |
                                                                          v
[BASELINE_COMPARATOR] <--(JSON)----------------------------------- [ARCHIVERO_STATE]
       |                                                                  |
       v                                                                  v
(PASA_GATE: bool)                                                  (P01_CAPA_TRIGGER si falla)
```

---

## OBJETIVO 4: GOBERNANZA DE ESCALADO

[CONFIRMADO] — Metodología: Control Estadístico de Procesos (NIST SPC) y Gráficos de Control (Shewhart). El escalado de capas de gobernanza no se rige por calendarios, sino por violaciones estadísticas medidas en las métricas de ingeniería de la planta.

### 4.1 Triggers Matemáticos Explícitos para Escalado de Capas

[DECISIÓN DE PLANTA] — Reglas inmutables para encender fases superiores de la planta (F2, F3, F4).

| Capa a Escalar | Trigger Matemático Obligatorio | Métrica Medida | Acción Resultante |
| :--- | :--- | :--- | :--- |
| **F2 (Soporte: P05, P07, P08)** | Tasa de fallos en Regression Suite (T01-T22) > Límite de Control Superior (UCL) en gráfico p (proporción defectuosa) durante 3 iteraciones consecutivas. | `p_defectos = sum(fallos) / sum(tests_ejecutados)` | Activar FMEA de Planta (P07) para rediseñar infraestructura de testing. Evaluar proveedores de VM/API (P05). |
| **F3 (Gobernanza: P04, P06)** | Tiempo Medio de Resolución de CAPA (MTTR_CAPA) excede el umbral definido por Operador en más de 2 desviaciones estándar (σ) respecto a la media histórica. | `MTTR = t_cierre_capa - t_apertura_capa` | Disparar Auditoría Interna (P04) sobre el proceso P01. Elevar a Revisión por Dirección (P06). |
| **F4 (Integración: SPC completo)** | Capacidad del proceso de construcción (Cpk) de la propia planta cae por debajo de 1.33. Medido sobre el tiempo de ciclo de iteración (Plan to Amend). | `Cpk_planta = min((USL - μ) / 3σ, (μ - LSL) / 3σ)` | Detener nuevas hipótesis. Optimizar flujo (TOC) hasta recuperar Cpk ≥ 1.33. |
| **Andon de Silencio (§B.23)** | `evaluaciones_totales > 0` AND `eventos_ejecutados == 0` durante `t >= 5 días hábiles`. | Contadores de telemetría DUT | Bloqueo automático de gates. Alerta obligatoria al Operador. |

### 4.2 Anti-Patterns de Gobernanza Rechazados

*   [VETADO] Escalar a Fase F3 porque "el proyecto lleva X meses". El tiempo cronológico no es variable de control en ingeniería industrial. Solo los triggers matemáticos autorizan el escalado.
*   [VETADO] Activar P04 (Auditorías Internas) si P01 (CAPA) y P03 (Control de Cambios) no tienen `estado_conformidad = IMPLEMENTADO_VERIFICADO` en la matriz de trazabilidad (§16.4). Auditar un proceso inexistente es teatro de calidad.
*   [VETADO] Calcular Cpk de la planta con n < 30 iteraciones. La distribución de medias no garantiza normalidad. Usar reglas de gráficas I-MR (Individuales y Rango Móvil) hasta alcanzar tamaño de muestra suficiente.

### 4.3 Gestión Determinista de Nulos en Objetivos del Operador

[DECISIÓN DE PLANTA] — Protocolo estricto para variables de `objetivos_operador.json`:

1.  Si un trigger requiere un umbral definido por el Operador (ej. USL, LSL, tolerancia) y el valor es `null`, el módulo de gobernanza **no asume un valor por defecto**.
2.  El sistema emite estado `PENDIENTE_DECISION_OPERADOR` y bloquea el gate dependiente.
3.  La planta calcula y reporta la métrica actual (ej. `MTTR = 45h`), pero la evaluación contra límite (`45h > null`) se evalúa como `INDETERMINADO`.
4.  [VETADO] Rellenar `null` con promedios históricos o benchmarks industriales genéricos. La autoridad sobre límites de aceptación es exclusiva del Operador.

---

## TABLA DE PENDIENTES PARA LA SIGUIENTE RONDA (RONDA 04)

[PENDIENTE]

| ID | Objeto Pendiente | Razón Técnica / Dependencia | Norma/Metodología Aplicable |
| :--- | :--- | :--- | :--- |
| P-R04-01 | Implementación física de `diagnostico_vm.py` (Etapa 1.0) | Prerrequisito absoluto para validar entorno. Sin esto, H1-H6 permanecen como hipótesis. | ISO/IEC/IEEE 15288 (Procesos Técnicos) |
| P-R04-02 | Definición de Schema JSON para registro CAPA (P01) | El pseudocódigo de Archivero invoca `registrar_error_p01()`, pero el contrato de datos de salida no está tipado. | ISO 9001 §10.2 |
| P-R04-03 | Diseño de mecanismo de Mutation Testing para Regression Suite | Requerido en §B.38. Necesario para probar que T01-T22 realmente detectan los defectos C1-C26. | DFSS / Validación Experimental |
| P-R04-04 | Procedimiento de cálculo de DSR/PBO con muestra real | Pendiente de v2.9. Necesario para corregir el baseline inmutable antes de activar `baseline_comparator.py` en producción. | Inferencia Estadística |
| P-R04-05 | Contratos de interfaz para Módulo Explorador (Etapa 5) | Fuera de alcance de F1, pero requiere definición de inputs/outputs antes de iniciar construcción de Etapa 4. | APICS DCOR (Research) |
| P-R04-06 | Definición operativa de `n_trials` para corrección de multiplicidad | Pendiente de v2.9. Impacta directamente la lógica del Baseline Comparator y los límites del Golden Set. | Diseño de Experimentos (DoE) |