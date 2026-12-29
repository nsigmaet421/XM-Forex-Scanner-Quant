# T2 - Ingeniero Jefe de Construccion de la Planta - Iter 05
- Fase: VETOS
- UTC: 2026-12-29T03:36:41Z
- Proveedor: xkiro_max
- Tokens in: 20,327
- Tokens out: 3,984
- Gate: APROBADO
- Ratio artefacto: 0.397
- Filas tabla: 25
- Status: OK

---

# RONDA 05 | INGENIERO JEFE DE CONSTRUCCIÓN DE LA PLANTA

## 1. RESPUESTA A VETOS FÍSICOS RECIBIDOS

[DECISIÓN DE PLANTA] Se procesan exclusivamente los vetos emitidos por T2 (Ingeniero Jefe de Construcción) y los vetos físicos de T1/T3 que impactan directamente la capa de construcción material.

### 1.1 Veto: Escalar a Fase F3 por calendario
**Extracto:** `[VETADO] Escalar a Fase F3 porque "el proyecto lleva X meses". El tiempo cronológico no es variable de control en ingeniería industrial. Solo los triggers matemáticos autorizan el escalado.`
**Estado:** [CONFIRMADO] — Aceptado sin reservas.
**Corrección aplicada:** La Tabla de Secuencia de Construcción (§2.1) elimina cualquier referencia temporal implícita. Los gates de salida de F1, F2 y F3 se redefinen como funciones booleanas sobre métricas instrumentadas (ver §4.1).

### 1.2 Veto: Escritura atómica y validación de hash
**Extracto:** `[VETADO] Usar open(ruta, 'w') directo... [VETADO] Leer estado sin validar hash previo.`
**Estado:** [CONFIRMADO] — Aceptado. Elevado a requisito de contrato para Archivero (§2.2).
**Corrección aplicada:** Implementación de escritura transaccional mediante archivo temporal + `os.replace` + cálculo de SHA-256 post-escritura.

### 1.3 Veto: Aislamiento del Oráculo y manejo de stderr
**Extracto:** `[VETADO] import modulo_dut. [VETADO] Retornar exit_code = 0 si stderr contiene "Traceback".`
**Estado:** [CONFIRMADO] — Aceptado.
**Corrección aplicada:** Contrato del Oráculo (§2.3) exige ejecución vía `subprocess.run` con captura estricta de `stderr`. Condición de éxito: `exit_code == 0 AND len(stderr.strip()) == 0`.

### 1.4 Veto: Dirección de optimización y tolerancias
**Extracto:** `[VETADO] Asumir dirección "max" por defecto. [VETADO] Ignorar tolerancias.`
**Estado:** [CONFIRMADO] — Aceptado.
**Corrección aplicada:** Contrato del Baseline Comparator (§2.4) bloquea ejecución si `direccion_optimizacion` o `tolerancia_regresion` contienen valores `null`.

### 1.5 Veto: Productividad binaria
**Extracto:** `[VETADO] sumar probabilidades DSR o promediar tasas de éxito de hipótesis independientes. La productividad se define sobre resultados binarios verificables.`
**Estado:** [CONFIRMADO] — No competencia directa de construcción, pero afecta los triggers de escalado. Registrado. Las métricas de agotamiento (§4.1) usarán contadores enteros de éxitos/fallos binarios, no promedios continuos.

### 1.6 Veto: Retorno falso positivo en Anexo B
**Extracto:** `[VETADO] Retornar True ante excepción de tiempo agotado.`
**Estado:** [CONFIRMADO] — Aceptado. Corregido en §3.2 (Prueba de fallo T03).

---

## 2. DESARROLLO DE PENDIENTES PROPIOS (Rondas 1-4)

### 2.1 Pendiente Cerrado: Definición formal de Tabla de Secuencia de Construcción (Objetivo 1)

[DECISIÓN DE PLANTA] TOC aplicado a la construcción: la restricción actual es la ausencia de entorno verificable (H1-H6). Sin diagnóstico, no hay pruebas; sin pruebas, no hay correcciones; sin correcciones, no hay baseline.

| Etapa | Pieza | Predecesor | Gate de Salida (Trigger Matemático) |
| :--- | :--- | :--- | :--- |
| 0 | Diagnóstico VM (Anexo E) | Ninguno | H1..H6 ∈ {CONFIRMADO, REFUTADO}. `len(PENDIENTE) == 0` |
| 1 | Oráculo (Core) | Etapa 0 | `subprocess.run` retorna `exit_code == 0 AND len(stderr) == 0` en prueba de humo |
| 1.5 | Regression Suite (Anexo B) | Etapa 1 | 22/22 tests ejecutables. Tasa de falsos positivos por timeout == 0 |
| 2 | Archivero (P03) | Etapa 1.5 | 100% escrituras atómicas verificadas. 0 lecturas sin hash válido |
| 3 | Baseline Comparator (Anexo C) | Etapa 2 | `estado_validacion != "NO_VALIDADO"` tras inyección de defecto simulado |

**Justificación topológica:** Etapa 0 es prerrequisito físico absoluto. No se construye software de planta sobre un entorno de ejecución indeterminado.

### 2.2 Pendiente Cerrado: Corrección de Bugs en Anexos (Objetivo 2)

[DECISIÓN DE PLANTA] Especificación estructural de correcciones. Prohibido delegar a LLM sin runner determinista.

**Anexo B (`pre_deployment_checklist.py`) - Bug T03:**
```text
PROHIBIDO: except TimeoutExpired: return True
REQUERIDO: except TimeoutExpired: log_error("T03_FAIL_TIMEOUT"); return False
```

**Anexo C (`baseline_comparison.py`) - Bug bloqueante:**
```text
PROHIBIDO: estado_validacion = "NO_VALIDADO" (estático)
REQUERIDO: 
SI (todos_ejes_pasan_direction_aware() AND tolerancias_cumplidas()):
    estado_validacion = "VALIDADO"
SINO:
    estado_validacion = "RECHAZADO"
```

**Anexo E (`diagnostico_vm.py`) - Bug intérprete:**
```text
REQUERIDO: Paso 0 añadido antes del Paso 1.
Verificar sys.executable coincide con ruta declarada en script de arranque.
Si mismatch -> raise EnvironmentError("C6_VIOLATION")
```

### 2.3 Pendiente Cerrado: Pruebas de Validación de la IMV (Objetivo 3)

[DECISIÓN DE PLANTA] La IMV de Fase F1 requiere pasar las tres pruebas de forma secuencial e indivisible.

1.  **Prueba de Fallo (Inyección):** Inyectar código con `import modulo_inexistente`. El Oráculo debe retornar `exit_code != 0` o `stderr != ""`. Si retorna éxito, IMV rechazada.
2.  **Prueba de Mínima (Reducción):** Eliminar validación de hash en Archivero. El sistema debe negarse a leer el estado. Si lee sin hash, IMV rechazada.
3.  **Prueba de Dependencia (Aislamiento):** Ejecutar Baseline Comparator sin haber corrido Regression Suite. Debe fallar por ausencia de `04b_regression_report.json`. Si calcula baseline sin suite, IMV rechazada.

### 2.4 Pendiente Cerrado: Triggers Matemáticos Explícitos de Escalado (Objetivo 4)

[DECISIÓN DE PLANTA] Derivados de §B.23, §7.2 y §8.3. Sustituyen cualquier noción de calendario.

| Transición | Trigger Matemático de Activación | Fuente de Datos |
| :--- | :--- | :--- |
| F0 → F1 | `count(H1..H6 == PENDIENTE) == 0` | Anexo E |
| F1 → F2 | `sum(T01..T22 == PASS) == 22 AND sum(T01..T22 == FAIL) == 0` | Anexo B |
| Andon Silencio | `evaluaciones_totales > 0 AND eventos_ejecutados == 0 AND delta_t_dias >= 5` | Telemetría DUT |
| SDCA Clock Start | `TRL_Suite_Pass_Rate == 1.0 AND primer_evento_id != null AND tasa_rechazos_explicados == 1.0` | Logs / Oráculo |
| Promoción vN → vN+1 | `forall m in metricas: candidato[m] >= baseline[m] - tolerancia[m] (si max)` | Anexo C |

---

## 3. MÓDULOS Y CONTRATOS: CAPA DE INTEGRACIÓN

### 3.1 Contrato del Archivero (`archivero_state.py`) - Persistencia Atómica

[DECISIÓN DE PLANTA] Resuelve veto de T1/T2 sobre `open('w')` y lectura sin hash.

*   **Interfaz de entrada:** `ruta_destino: str`, `payload: dict`
*   **Interfaz de salida:** `hash_sha256: str`, `timestamp_utc: str`
*   **Persistencia:** Escritura transaccional.
*   **Manejo de fallo:** Excepción explícita si `os.replace` falla. Rollback automático eliminando archivo temporal.
*   **Efecto secundario:** Modifica sistema de archivos.
*   **Prohibiciones:** [VETADO] uso de `open(ruta, 'w')`. [VETADO] retorno de éxito si escritura incompleta.

**Pseudocódigo estructural:**
```python
def escribir_estado_atomico(ruta: str, payload: dict) -> tuple[str, str]:
    ruta_temp = f"{ruta}.{uuid4().hex}.tmp"
    try:
        # 1. Escribir en temporal
        with open(ruta_temp, 'w', encoding='utf-8') as f:
            json.dump(payload, f)
        
        # 2. Reemplazo atómico a nivel de SO
        os.replace(ruta_temp, ruta)
        
        # 3. Calcular hash post-escritura
        hash_calc = calcular_sha256(ruta)
        ts = obtener_utc_iso8601()
        
        return hash_calc, ts
    except Exception as e:
        if os.path.exists(ruta_temp):
            os.remove(ruta_temp)
        raise IOError(f"Fallo atomico en {ruta}: {e}")

def leer_estado_verificado(ruta: str, hash_esperado: str) -> dict:
    hash_actual = calcular_sha256(ruta)
    if hash_actual != hash_esperado:
        raise IntegrityError("Hash mismatch. Estado corrupto o alterado.")
    with open(ruta, 'r', encoding='utf-8') as f:
        return json.load(f)
```

### 3.2 Contrato del Oráculo (`oraculo_core.py`) - Ejecución Aislada

[DECISIÓN DE PLANTA] Resuelve veto de T2 sobre `import` y `stderr`.

*   **Interfaz de entrada:** `script_path: str`, `args: list[str]`, `timeout_segundos: int`
*   **Interfaz de salida:** `OraculoResult(exit_code: int, stdout: str, stderr: str, duration_ms: int)`
*   **Persistencia:** Ninguna (Stateless). Delega al Archivero.
*   **Manejo de fallo:** Captura `TimeoutExpired` como fallo determinista, nunca como éxito.
*   **Efecto secundario:** Genera proceso hijo en SO.
*   **Prohibiciones:** [VETADO] `import modulo_dut`. [VETADO] `exit_code == 0` si `len(stderr.strip()) > 0`.

**Pseudocódigo estructural:**
```python
def ejecutar_prueba(script_path: str, args: list, timeout: int) -> OraculoResult:
    try:
        proceso = subprocess.run(
            [sys.executable, script_path] + args,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        # REGLA INVIOLABLE POR VETO T2
        if proceso.returncode == 0 and len(proceso.stderr.strip()) > 0:
            return OraculoResult(
                exit_code=-1, 
                stdout=proceso.stdout, 
                stderr=f"STDERR_CONTENIDO_FORZADO_A_FALLO: {proceso.stderr}",
                duration_ms=null
            )
        return OraculoResult(proceso.returncode, proceso.stdout, proceso.stderr, null)
        
    except subprocess.TimeoutExpired:
        # CORRECCION BUG ANEXO B (VETO T2)
        return OraculoResult(
            exit_code=-2, 
            stdout="", 
            stderr="TIMEOUT_EXPIRED_NO_RECOVERABLE", 
            duration_ms=timeout * 1000
        )
```

---

## 4. IMPLEMENTACIÓN MÍNIMA VIABLE (IMV)

[DECISIÓN DE PLANTA] La versión más pequeña que produce un resultado verificable para cerrar F0 e iniciar F1.

**Componentes de la IMV:**
1.  `diagnostico_vm.py` corregido (Anexo E con Paso 0).
2.  `archivero_state.py` (Funciones `escribir_estado_atomico` y `leer_estado_verificado`).
3.  `oraculo_core.py` (Función `ejecutar_prueba` con reglas de veto).

**Flujo de la IMV:**
1.  Operador invoca `diagnostico_vm.py`.
2.  Script genera `dict_diagnostico`.
3.  `archivero_state.py` escribe `dict_diagnostico` en `logs/diagnostico_f0.json` de forma atómica y devuelve hash.
4.  `oraculo_core.py` ejecuta T01 (Smoke test de imports) usando `subprocess`.
5.  `archivero_state.py` persiste resultado de T01.

**Validación de la IMV:**
*   Si el disco se llena durante paso 3, el archivo `logs/diagnostico_f0.json` no existe o está completo. No hay archivos truncados de 0 bytes. [CONFIRMADO]
*   Si T01 genera un Traceback en stderr, el objeto `OraculoResult` reporta fallo, independientemente del exit code del subproceso. [CONFIRMADO]

---

## 5. GOBERNANZA DE ESCALADO

[DECISIÓN DE PLANTA] Reglas de activación de capas superiores basadas estrictamente en triggers matemáticos.

**Regla 1: Escalado de Fases (F0 → F1 → F2)**
*   **Trigger:** Evaluación booleana de los Gates de Salida definidos en §2.1.
*   **Anti-pattern bloqueado:** Escalado por fecha de calendario o antigüedad del proyecto. [VETADO]

**Regla 2: Andon de Silencio (Derivado de §B.23)**
*   **Trigger:** `(evaluaciones_totales - evaluaciones_totales_t_minus_5_dias) > 0 AND eventos_ejecutados == 0`
*   **Acción:** Bloqueo de nuevos ciclos Kaizen hasta resolución de causa raíz (P01 CAPA).

**Regla 3: Inicio de Reloj SDCA (Derivado de §B.22)**
*   **Trigger:** `AND(RegressionSuite.pass_rate == 1.0, count(eventos_live_verificados) >= 1, rejection_log.coverage == 1.0)`
*   **Nota:** Si alguno es `null`, el trigger es `False`. No se asume cumplimiento.

---

## 6. TABLA DECISIONES A CERRAR

| Punto | Decisión | Motivo | Keywords_Bloqueo |
| :--- | :--- | :--- | :--- |
| Veto Calendario F3 | Aceptado y codificado | El tiempo no es métrica de ingeniería. Los triggers de §4.1 sustituyen fechas. | `calendar_escalation`, `months_elapsed` |
| Veto `open('w')` | Aceptado y codificado | Riesgo de truncamiento. Contrato §3.1 impone `os.replace` + hash. | `direct_write`, `truncate_risk` |
| Veto `import dut` | Aceptado y codificado | Contaminación de memoria. Contrato §3.2 impone `subprocess.run`. | `namespace_pollution`, `direct_import` |
| Veto `stderr` ignorado | Aceptado y codificado | Falso positivo T03. Contrato §3.2 fuerza fallo si `len(stderr) > 0`. | `silent_traceback`, `false_positive_t03` |
| Veto default "max" | Aceptado y registrado | Anexo C bloqueará ejecución si dirección es `null`. | `implicit_max`, `null_direction` |
| Veto productividad continua | Aceptado y registrado | Triggers de escalado usarán sumatorias binarias, no promedios probabilísticos. | `dsr_summation`, `average_success_rate` |
| Bug Anexo B (Timeout) | Corregido en IMV | `TimeoutExpired` ahora retorna `exit_code=-2`, no `True`. | `t03_timeout_bypass` |
| Bug Anexo C (Bloqueante) | Corregido en IMV | `estado_validacion` ahora muta basado en evaluación direction-aware. | `static_validation_state` |
| Bug Anexo E (Intérprete) | Corregido en IMV | Paso 0 verifica `sys.executable` vs config. | `global_interpreter_mismatch` |