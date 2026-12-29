# T2 - Ingeniero Jefe de Construccion de la Planta - Iter 04
- Fase: VETOS
- UTC: 2026-12-29T03:30:22Z
- Proveedor: xkiro_coder
- Tokens in: 19,576
- Tokens out: 3,147
- Gate: APROBADO
- Ratio artefacto: 0.484
- Filas tabla: 23
- Status: OK

---

# RONDA 04 | T2 - INGENIERO JEFE DE CONSTRUCCIÓN DE LA PLANTA

## 1. RESPUESTA A VETOS FÍSICOS RECIBIDOS

### 1.1 Veto de T1 (Arquitecto del Sistema de Gestión Industrial)
**Extracto:** "catálogo Q01–Q21/P01–P08 sin propietario de definición | métricas no auditables; imposible distinguir defecto de instrumento de defecto de proceso | MSA de la definición de métrica: dos agentes calculan la misma métrica desde el mismo artefacto → coincidencia exacta"

[CONFIRMADO] El veto es físicamente correcto y aplicable a mi dominio de construcción. Si el Oráculo (instrumento) calcula una métrica usando una función no determinista o con ambigüedad de definición, el fallo es del instrumento, no del DUT. 
**Acción de construcción:** Se integra el requisito de T1 en el Contrato del Oráculo (§2.1). La función de cálculo de cada métrica debe ser un módulo puro (`def calcular_metrica_X(artefacto) -> float`) cuyo hash SHA-256 se registra. La prueba MSA exigida por T1 (dos agentes, mismo artefacto, coincidencia exacta) se implementa como Test `T_MSA_01` dentro de la Regression Suite. No propongo arquitectura de métricas (dominio de T1); construyo el contrato de ejecución que hace auditable la métrica que T1 defina.

### 1.2 Veto de T3 (Arquitecto de Competencias y Economía)
**Extracto:** "[VETADO] sumar probabilidades DSR o promediar tasas de éxito de hipótesis independientes. La productividad se define sobre resultados binarios verificables"

[CONFIRMADO] Aceptado. En mis contratos de Baseline Comparator y Regression Runner, ninguna operación matemática sumará probabilidades ni promediará tasas continuas para evaluar gates. Los gates de salida de las etapas de construcción evaluarán resultados binarios estrictos: `test_pasado ∈ {True, False}`, `exit_code == 0`, `hash_coincide == True`. La agregación de productividad del laboratorio (Etapa 7/8) usará conteo de pruebas binarias superadas, no esperanzas matemáticas compuestas.

---

## 2. DESARROLLO DE PENDIENTES PROPIOS (Rondas 1-3)

### 2.1 Pendiente: Definición formal de Tabla de Secuencia de Construcción (Objetivo 1)
En rondas anteriores declaré la estructura pero no materialicé la tabla topológica completa con dependencias explícitas conforme a TOC aplicado a la construcción.

[DECISIÓN DE PLANTA] Tabla de secuencia de construcción obligatoria. El cuello de botella actual es el Diagnóstico de Runtime (Anexo E), ya que sin entorno verificado, el Oráculo no puede ejecutarse.

| Etapa | Pieza a construir | Predecesor estricto | Gate de salida (Binario) | Justificación TOC |
| :--- | :--- | :--- | :--- | :--- |
| 0 | `diagnostico_vm.py` (Anexo E corregido) | Ninguno | Exit code 0 + H1-H6 resueltas a `True`/`False` | Sin entorno válido, toda pieza superior es teatro. |
| 1 | `oraculo_core.py` (Runner aislado) | Etapa 0 | Ejecuta script externo, captura stdout/stderr, retorna exit_code real. | El Oráculo es la restricción (cuello de botella) de validación. |
| 1.5 | `pre_deployment_checklist.py` (Anexo B corregido) | Etapa 1 | Ejecuta T01-T22. Falla si T03 captura `TimeoutExpired` y retorna `True`. | La suite depende de que el Oráculo sepa ejecutar. |
| 2 | `baseline_comparator.py` (Anexo C corregido) | Etapa 1.5 | Cambia `estado_validacion` de `NO_VALIDADO` a `VALIDADO`/`RECHAZADO`. | Requiere datos generados por la suite. |
| 3 | `archivero_state.py` (Persistencia P03) | Etapa 2 | Escritura atómica verificada. Hash de estado coincide tras reinicio simulado. | Archiva la evidencia generada en 1.5 y 2. |

### 2.2 Pendiente: Corrección de Bugs en Anexos (Objetivo 2)
El Plano Maestro v2.8 §B.37 declara bugs conocidos. Como Ingeniero Jefe de Construcción, materializo las correcciones contractuales.

**Bug Anexo B (`pre_deployment_checklist.py`):** `t03_arranque_30s` captura `TimeoutExpired` y devuelve `True`.
[VETADO] Retornar `True` ante excepción de tiempo agotado.
[DECISIÓN DE PLANTA] Contrato corregido para T03:
```python
# Pseudocódigo estructural obligatorio
def t03_arranque_30s(ruta_script):
    try:
        proceso = subprocess.run([ruta_script], timeout=30, capture_output=True)
        if proceso.returncode != 0:
            return False, f"Exit code: {proceso.returncode}"
        return True, "OK"
    except subprocess.TimeoutExpired:
        return False, "FALLO: TimeoutExpired > 30s" # Corrección física
    except Exception as e:
        return False, f"FALLO: {str(e)}"
```

**Bug Anexo C (`baseline_comparator.py`):** `bloqueante` siempre `False`; falta código para cambiar `estado_validacion`.
[DECISIÓN DE PLANTA] Lógica direction-aware materializada:
```python
def evaluar_candidato(candidato, baseline, tolerancias, direcciones):
    bloqueante = False
    for eje in direcciones:
        val_c = candidato.get(eje)
        val_b = baseline.get(eje)
        tol = tolerancias.get(eje, 0.0)
        
        if val_c is None or val_b is None:
            bloqueante = True
            break
            
        if direcciones[eje] == "max":
            if val_c < (val_b - tol):
                bloqueante = True
                break
        elif direcciones[eje] == "min":
            if val_c > (val_b + tol):
                bloqueante = True
                break
                
    nuevo_estado = "RECHAZADO" if bloqueante else "VALIDADO"
    return {"estado_validacion": nuevo_estado, "bloqueante": bloqueante}
```

**Bug Anexo E (`diagnostico_vm.py`):** No verifica problema de intérprete en script de arranque (C6).
[DECISIÓN DE PLANTA] Paso 0 añadido al diagnóstico:
```python
def paso_0_verificar_interprete(ruta_bat, ruta_entorno_virtual):
    # Lee el .bat y verifica si invoca al python del venv o al global
    with open(ruta_bat, 'r') as f:
        contenido = f.read()
    if ruta_entorno_virtual not in contenido and "python" in contenido.lower():
        return False, "C6 CONFIRMADO: Script usa intérprete global"
    return True, "Intérprete alineado"
```

### 2.3 Pendiente: Pruebas de Validación de la IMV (Objetivo 3)
La Implementación Mínima Viable (IMV) para Fase F1 se valida mediante tres pruebas físicas. [CONFIRMADO]

1.  **Prueba de Fallo:** Inyectar un DUT con dependencia faltante (C5). El Oráculo (Etapa 1) debe retornar `exit_code != 0` y la Suite (Etapa 1.5) debe fallar T01/T02. Si la IMV reporta éxito, la IMV está defectuosa.
2.  **Prueba de Mínima:** Eliminar el Baseline Comparator (Etapa 2). La IMV aún debe poder ejecutar tests y generar logs crudos. Si la ausencia del comparator impide la ejecución de tests, hay acoplamiento espurio.
3.  **Prueba de Dependencia:** Intentar ejecutar Etapa 1.5 sin haber pasado Etapa 0 (Diagnóstico). El sistema debe abortar con error de precondición no cumplida.

### 2.4 Pendiente: Triggers Matemáticos Explícitos de Escalado (Objetivo 4)
[VETADO] Escalar capas por calendario o meses transcurridos.
[DECISIÓN DE PLANTA] Las capas del Sistema de Gestión (P01-P09) se encienden exclusivamente cuando los triggers físicos medidos por el Oráculo lo exigen.

| Capa a Escalar | Trigger Matemático Explícito | Instrumento de Medición |
| :--- | :--- | :--- |
| P01 (CAPA Completo) | `count(Tx == FAIL) > 0` en Regression Suite TRL 4+ | Oráculo (Anexo B) |
| P02 (MSA) | `abs(Metrica_Agente1 - Metrica_Agente2) > 0.0` sobre mismo JSON | Oráculo (Test MSA) |
| P03 (Control Cambios) | `hash(DUT_vN) != hash(DUT_vN-1)` | Archivero |
| P04 (Auditoría Interna) | `iteraciones_desde_ultima_auditoria >= 10` AND `TRL >= 5` | Archivero |
| P07 (FMEA Planta) | `tasa_falsos_positivos_oraculo > 0.05` en 20 ejecuciones | Baseline Comparator |

Si la variable medida es `null` (no instrumentada), el trigger no se evalúa y la capa permanece diferida. [CONFIRMADO]

---

## 3. MÓDULOS Y CONTRATOS: CAPA DE INTEGRACIÓN (Profundización)

### 3.1 Contrato de Interfaz entre Oráculo y Archivero
[DECISIÓN DE PLANTA] Para evitar C1 (Desalineación de ID) y C2 (Ruta desalineada), el contrato de comunicación entre el ejecutor de pruebas y el persistidor de estado es un JSON estricto.

**Interfaz de Salida del Oráculo (Input del Archivero):**
```json
{
  "ejecucion_id": "UUIDv4_determinista",
  "dut_id_hash": "SHA256_del_codigo_fuente",
  "timestamp_utc_inicio": "ISO8601",
  "timestamp_utc_fin": "ISO8601",
  "resultados_tests": [
    {"test_id": "T01", "paso": false, "error_msg": "ModuleNotFoundError"}
  ],
  "exit_code_agregado": 1,
  "hash_evidencia": "SHA256_del_payload_completo"
}
```
**Regla de rechazo:** Si `ejecucion_id` es `null` o no coincide con el esperado por el Archivero, el evento se descarta y se registra como incidente de integración (C1).

### 3.2 Manejo de Fallo y Efectos Secundarios
[DECISIÓN DE PLANTA]
-   **Oráculo:** Prohibido escribir en disco fuera de `stdout`/`stderr` capturados o del directorio temporal asignado. Si el proceso hijo muere (C8), el Oráculo debe registrar `exit_code` real, no `0`.
-   **Archivero:** Toda escritura usa patrón `write-to-temp -> fsync -> atomic-rename`. [VETADO] `open(ruta, 'w')` directo.
-   **Baseline Comparator:** Efecto secundario nulo sobre el código del DUT. Solo lee artefactos y emite dictamen.

---

## 4. TABLA DECISIONES A CERRAR

| Punto | Decisión | Motivo | Keywords_bloqueo |
| :--- | :--- | :--- | :--- |
| Integración Veto T1 | Añadir `T_MSA_01` a Regression Suite | Sin prueba de coincidencia exacta entre agentes, la métrica no es auditable. Defecto de instrumento indistinguible de defecto de proceso. | `MSA`, `coincidencia_exacta`, `determinismo` |
| Integración Veto T3 | Gates de construcción binarios | Sumar probabilidades DSR oculta fallos individuales. Productividad de planta requiere resultados verificables discretos. | `DSR`, `probabilidades`, `binario` |
| Bug Anexo B (T03) | `TimeoutExpired` retorna `False` | Retornar `True` ante crash por tiempo simula estabilidad inexistente (Teatro de calidad). | `TimeoutExpired`, `T03`, `falso_positivo` |
| Bug Anexo C (Comparator) | Implementar lógica `direction-aware` con cambio de estado | Un comparator que nunca cambia `estado_validacion` es código muerto (C20). | `bloqueante`, `estado_validacion`, `direction-aware` |
| Bug Anexo E (Diagnóstico) | Paso 0 verifica intérprete vs `.bat` | Ignorar C6 impide diagnosticar por qué las dependencias instaladas no se encuentran en runtime. | `C6`, `interprete`, `entorno_virtual` |
| Gobernanza de Escalado | Triggers basados en variables medidas, no tiempo | Escalar por calendario es un anti-pattern rechazado por la constitución de la planta. | `trigger_matematico`, `TOC`, `medicion` |
| Persistencia Archivero | Escritura atómica obligatoria | Prevención directa de corrupción de contadores (C10) y pérdida de estado por muerte abrupta (C8). | `atomic_rename`, `fsync`, `C10` |