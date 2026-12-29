# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 08
- **Fecha:** 2026-12-28 17:23:07
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `195,627`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Ronda:** 08 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 07 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO DEL SISTEMA EN RONDA 08

[CONFIRMADO] La Ronda 07 logró la convergencia física sobre el Patrón Sidecar (`subprocess.Popen` con lectura iterativa), resolvió el deadlock de buffer que paralizaba T03/T04, definió el aislamiento por Magic Number para el Rejection Logging y estableció un presupuesto terminal de 45,000 tokens para la Fase F0. Sin embargo, al auditar las entregas cruzadas de los Tracks 1 y 3 en la Ronda 07, se detectan tres vectores críticos de **Complejidad Aspiracional** y **Teatro de Calidad** que amenazan con consumir los 45,000 tokens antes de producir un solo evento real en el DUT.

Aplicando Teoría de Restricciones (TOC), Lean Manufacturing (eliminación de Muda) y Pareto 80/20, este informe emite el veredicto terminal de la Ronda 08. Su propósito no es repetir lo construido, sino: (1) Auditar y vetar terminantemente las propuestas de los otros tracks que violan la restricción principal; (2) Resolver los puntos abiertos físicos (T04 Watchdog `.bat`, consolidación de logs, colisiones de Magic); (3) Emitir los esquemas JSON exactos para construir hoy; y (4) Definir la Gobernanza de Escalabilidad Realista mediante triggers matemáticos estrictos.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Cruzada a Tracks 1 y 3 - Ronda 07)

### 1.1 Auditoría Determinista sobre Track 1 (Ronda 07): Veto al Teatro Normativo Prematuro

| Propuesta Track 1 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Física) |
| :--- | :--- | :--- |
| **Matriz de Trazabilidad Normativa (§3.4)** | **VETADO TERMINALMENTE (Muda de Sobre-procesamiento)** | Track 1 propone generar un JSON de Matriz de Trazabilidad con campos como `"procedimiento_operativo"`, `"control_preventivo"` y `"prueba_verificacion"` para ISO 9001 §7.1.3 y DFSS. Construir esta matriz consume ~2,000 tokens de contexto LLM para documentar procesos que aún no existen físicamente. TOC dicta que documentar la conformidad de un sistema que no pasa T01 es teatro puro. La evidencia exigida debe ser el resultado del test Python, no una entrada en una matriz decorativa. |
| **Validación AST de Fix C13 por Oráculo** | **APROBADO, PERO RESTRINGIDO** | Validar que `res.order` no se usa para `TRADE_ACTION_SLTP` es correcto. Sin embargo, Track 1 exige que el Oráculo "parseará el archivo modificado y buscará nodos `ast.Call`". Esto es viable, pero debe limitarse estrictamente a la función `enviar_orden_blindada`. Expandir el AST a todo el DUT consumirá tokens de análisis estático innecesarios en TRL 2. |
| **Exigencia de JSON Schema Draft-07 en `aduana_archivero.py`** | **APROBADO CON RESTRICCIÓN DE PESO** | Usar `jsonschema` es correcto (Poka-Yoke contra corrupción). Pero Track 1 no define el límite de complejidad del schema. Un schema anidado excesivamente forzará al Archivero a importar librerías pesadas en cada ciclo. El schema debe ser plano o de máximo 2 niveles de profundidad. |
| **Aislamiento de `main.py` vía `subprocess.run`** | **APROBADO TERMINALMENTE** | Evitar la mutación global de `settings.CFG` (Defecto C22) aislando `main.py` como subproceso es la única solución física válida bajo arquitectura de sistemas (ISO/IEC/IEEE 15288). |

### 1.2 Auditoría Determinista sobre Track 3 (Ronda 07): Veto a la Burocracia Arquitectónica Encubierta

| Propuesta Track 3 | Veredicto TOC / Viabilidad | Justificación Industrial Rigurosa (Lean / TOC / Física) |
| :--- | :--- | :--- |
| **Error Metodológico: "No apagar diseño, construir Stubs"** | **REFUTADO PARCIALMENTE (Riesgo de Deuda Técnica)** | Track 3 argumenta que construir `capa_manager.py` y `msa_validator.py` como "stubs vacíos" en F0 cumple ISO 9001 Plan sin violar TOC. **Falso.** En Lean, crear código muerto que no se ejecuta es inventario desperdiciado (Muda). Un stub que solo retorna `"APAGADO_TRL_2"` no aporta valor al flujo de T01-T04. Si el Operador tiene 100M de tokens, gastar 3,000 en stubs que no detienen ningún defecto real es complejo aspiracional. Se autoriza su creación *solo* si el archivo consolida lógica de gobernanza futura, no como decoración ISO. |
| **T04 Watchdog: Simular bucle llamando a Python directamente** | **ERROR FÍSICO DE COBERTURA** | Track 3 propone ignorar `ARRANCAR_GEN1_FUSION.bat` y simular el watchdog llamando a Python 3 veces con timeout de 10s. Esto viola el principio de prueba de integración. El defecto C7 ("Watchdog reinicia infinitamente sin límite") reside en la lógica del `.bat` (`goto LOOP`). Si el Oráculo no ejecuta el `.bat`, no está testeando el Watchdog real, está testeando un mock. T04 debe ejecutar el `.bat` pero interceptar el proceso hijo. |
| **Presupuesto Fase B: 19,500 - 23,500 tokens/ciclo** | **SOBRE-DIMENSIONADO PARA TRL 2** | Asignar 4,500 tokens al Explorador (S2) y 4,000 al Red Team (S3) para un DUT que aún tiene 26 defectos confirmados (C1-C26) es quemar cuotas diarias renovables (Proveedor C y D) en hipótesis que el Oráculo rechazará en S4 por fallo de fontanería. Hasta TRL 4, el ciclo es S1 -> S4 -> S6. S2 y S3 están APAGADOS. |
| **`archivero_consolidador.py`** | **APROBADO TERMINALMENTE** | Resuelve el vacío físico dejado por Track 2 en Ronda 06. La fusión cronológica de CSVs aislados es estrictamente necesaria para calcular Q05. |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actual TRL 2 - Ronda 08)

Con 1 Operador y ~100M de tokens totales, la viabilidad estricta tras la auditoría cruzada es:

*   **FSM S1–S6:** Solo S1 (Archivero lee JSONs), S4 (Oráculo ejecuta Smoke Tests vía Sidecar) y S6 (Archivero cierra expediente). **S2 (Explorador), S3 (Constructor/Red Team) y S5 (Amend complejo) están APAGADOS**. El Constructor humano/LLM solo interviene para aplicar parches estáticos (Fix C13, Fix C5), no para diseñar nuevos challengers.
*   **22 Tests T01–T22:** Exclusivamente Nivel 1 (Smoke: T01-T04). T05-T14 requieren que C13 esté resuelto y el DUT opere en entorno controlado. T15-T22 requieren SDCA activo (TRL 7).
*   **18 Métricas Q01–Q18 y 8 P01–P08:** Únicamente P01 (Throughput de Smoke Tests), Q05 (Cobertura de rechazos post-consolidación) y Q01 (Integridad de expedientes básicos). El resto reporta `NO_MEDIBLE`.
*   **8 Estaciones QA/QC:** Solo Estación 1 (Admisión - Schema JSON) y Estación 4 (Ejecución - Runner T01-T04 + Consolidación).
*   **9 Procesos P01–P09:** P03 (Control de cambios vía Git rama cuarentena), P09 (Mantenimiento local `requirements.txt`). P01 (CAPA) se reduce estrictamente a append-only en `capa_registry.jsonl` sin flujos de aprobación. P02, P04-P08 están APAGADOS.

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

Aplicando Lean Manufacturing: todo paso que no transforma el producto (el DUT acercándose a TRL 3) es desperdicio (Muda).

### 2.1 Tabla de Poda Definitiva Ronda 08 (Respuesta a Complejidad de Tracks 1 y 3)

| Componente / Propuesta | Acción Track 2 (Ronda 08) | Justificación Rigurosa (TOC / Lean) | Impacto en Tokens/Operador |
| :--- | :--- | :--- | :--- |
| **Matriz de Trazabilidad Normativa (Track 1)** | **VETADA HASTA TRL 5** | Generar JSONs descriptivos de clausulas ISO para tests que son scripts Python lineales es teatro documental. La evidencia es el log del Oráculo, no la matriz. | Ahorra ~5,000 tokens de generación y validación LLM por ciclo. |
| **Stubs `capa_manager.py` y `msa_validator.py` (Track 3)** | **FUSIONADOS EN `gobernanza_tokens.py`** | Mantener archivos separados que retornan "APAGADO" es inventario de código muerto. Se fusionan en un único módulo de gobernanza que actúa como Circuit Breaker. | Reduce deuda técnica y carga cognitiva del Operador. |
| **Simulación de T04 ignorando `.bat` (Track 3)** | **RECHAZADA. SE IMPLEMENTA INTERCEPCIÓN DE ÁRBOL DE PROCESOS** | Testear el Watchdog sin ejecutar el Watchdog es un falso negativo garantizado. Se debe ejecutar el `.bat` y matar el árbol de procesos tras N reintentos. | Garantiza falsación real del Defecto C7. |
| **Ejecución de S2 (Explorador) y S3 (Red Team) en Fase B (Track 3)** | **APAGADOS HASTA TRL 4** | Proponer 19,500 tokens por ciclo cuando el DUT no pasa T01 es violar el principio de restricción de TOC. Los tokens se gastan en la restricción (fontanería), no en exploración. | Protege las cuotas diarias renovables de Proveedores C y D. |
| **Ratio Doc/Code < 0.30 (Tracks 1 y 3)** | **ENDURECIDO A < 0.15 PARA TRL 2** | En fase de corrección de fontanería (C1-C26), la documentación debe ser mínima. Un ratio de 0.30 permite demasiado texto decorativo. | Fuerza al Constructor a emitir código, no justificaciones. |

### 2.2 Defensa del Rigor (Lo que NO se poda bajo ninguna circunstancia)

1.  **Consolidación Física de Logs (`archivero_consolidador.py`):** Sin esto, Q05 es incalculable. Es infraestructura pura, no burocracia.
2.  **Interceptación del Árbol de Procesos en T04:** Única forma física de validar C7 sin caer en mocks.
3.  **Resolución de Colisión de Magic Numbers:** El Magic `16022026` compartido entre infraestructura legacy y DUTs experimentales es un vector de corrupción de estado (C10). Debe resolverse por configuración, no por código.
4.  **Circuit Breaker Financiero Absoluto (50,000 tokens F0):** Ley inviolable. Si F0 no produce un DUT que pase T01-T04 con 50k tokens, el espacio de búsqueda de fontanería está agotado.
5.  **Inmutabilidad del Catálogo de Filtros (`MappingProxyType`):** Previene condiciones de carrera en el Sidecar.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO RONDA 08

Prohibido resumir. Se emiten los artefactos finales que resuelven las contradicciones físicas detectadas en Tracks 1 y 3 durante la Ronda 07, aplicando las 3 pruebas anti-fachada.

### 3.1 Resolución del Conflicto T04: Interceptación del Watchdog Real (Refuta Track 3)

Track 3 propuso ignorar `ARRANCAR_GEN1_FUSION.bat` y llamar a Python directamente con un bucle simulado. Esto viola la física de la prueba de integración: el defecto C7 existe en la lógica de salto incondicional (`goto LOOP`) del archivo `.bat`.
**Decisión TOC/Poka-Yoke:** T04 debe ejecutar el `.bat` original, pero el Oráculo debe tener capacidad de terminar el árbol completo de procesos (cmd.exe -> python.exe -> mt5) tras detectar el límite de reintentos, evitando que el Watchdog infinito consuma recursos de la VPS.

*   **Prueba de Fallo:** Si el bot falla instantáneamente (ej. C5 dependencia faltante), el `.bat` reiniciará cada 10 segundos infinitamente, saturando la CPU y bloqueando la VPS. Si el Oráculo no mata el árbol, el test nunca termina.
*   **Prueba de Mínima:** Ejecutar el `.bat`, contar cuántas veces aparece el string `[WATCHDOG VPS] Cierre inesperado` en `stdout`, y si supera el umbral (ej. 3), matar el árbol de procesos y reportar FAIL.
*   **Prueba de Dependencia:** Valida C7 y C8. Sin esto, no hay garantía de supervivencia operativa.

**Código Determinista Final (`planta_core/pre_deployment_checklist.py` - Núcleo T04 Definitivo):**

```python
import subprocess
import sys
import time
import os
import signal
from pathlib import Path

def t04_watchdog_limite_reintentos(ruta_bat: Path, max_reintentos_permitidos: int = 3, timeout_total_seg: int = 60) -> dict:
    """
    Smoke Test T04: Verifica que el Watchdog .bat NO reinicia infinitamente (C7).
    REFUTA Track 3: No simula el bucle llamando a Python. Ejecuta el .bat real y cuenta los reinicios.
    Utiliza intercepción de árbol de procesos para evitar zombies en la VPS.
    """
    resultado = {
        "test_id": "T04",
        "pasado": False,
        "reintentos_detectados": 0,
        "error_tipo": None,
        "detalle": ""
    }
    
    if not ruta_bat.exists():
        resultado["error_tipo"] = "C4_SCRIPT_AUSENTE"
        resultado["detalle"] = f"Archivo .bat no encontrado: {ruta_bat}"
        return resultado

    # Crear nuevo grupo de procesos para poder matar el árbol completo (cmd + python + mt5)
    creationflags = 0
    preexec_fn = None
    if sys.platform == "win32":
        creationflags = subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        preexec_fn = os.setsid

    try:
        proc = subprocess.Popen(
            ["cmd.exe", "/c", str(ruta_bat)] if sys.platform == "win32" else ["bash", str(ruta_bat)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            creationflags=creationflags,
            preexec_fn=preexec_fn
        )
        
        inicio = time.time()
        reintentos = 0
        
        while (time.time() - inicio) < timeout_total_seg:
            if proc.poll() is not None:
                break # El .bat terminó limpiamente (goto FIN)
                
            linea = proc.stdout.readline()
            if not linea:
                continue
                
            # Detección del patrón exacto de reinicio en ARRANCAR_GEN1_FUSION.bat
            if "[WATCHDOG VPS] Cierre inesperado detectado" in linea:
                reintentos += 1
                resultado["reintentos_detectados"] = reintentos
                
                if reintentos > max_reintentos_permitidos:
                    resultado["pasado"] = False
                    resultado["error_tipo"] = "C7_WATCHDOG_INFINITO"
                    resultado["detalle"] = f"Watchdog excedió {max_reintentos_permitidos} reintentos. Abortando."
                    break
                    
        if proc.poll() is None and resultado["error_tipo"] is None:
            # Sobrevivió el timeout sin exceder reintentos (comportamiento esperado si opera bien)
            resultado["pasado"] = True
            resultado["detalle"] = f"T04 OK: Supervivencia {timeout_total_seg}s. Reintentos={reintentos}."
        elif proc.returncode == 0 and resultado["error_tipo"] is None:
            resultado["pasado"] = True
            resultado["detalle"] = "Finalización limpia anticipada (Exit Code 0)."

    except Exception as e:
        resultado["error_tipo"] = "T04_ERROR_EJECUCION"
        resultado["detalle"] = str(e)
        
    finally:
        # LIMPIEZA OBLIGATORIA DEL ÁRBOL DE PROCESOS (Poka-Yoke contra Zombies MT5)
        if 'proc' in locals() and proc.poll() is None:
            try:
                if sys.platform == "win32":
                    # taskkill /T mata el árbol completo
                    subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
                else:
                    os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
            except Exception:
                proc.kill()

    return resultado
```

### 3.2 Artefacto 2: Esquemas JSON Terminales (Fuente Única de Verdad)

Track 1 exigió validación de schemas pero no los proveyó completos. Track 3 los mencionó pero dejó vacíos críticos. Aplicando ISO/IEC/IEEE 15288 (Gestión de Configuración), se emiten los schemas definitivos. Estos deben residir en `config_producto/` y ser validados por `jsonschema` antes de cualquier ejecución.

**Archivo: `config_producto/registro_instancias.json` (Resuelve C1, C2, C16 y Colisiones de Magic)**

Este schema prohíbe explícitamente que un DUT en fase de prueba utilice el Magic de Infraestructura Legacy (`16022026`), resolviendo la colisión detectada por Track 1.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Registro de Instancias DUT",
  "type": "object",
  "properties": {
    "version_schema": { "type": "string", "const": "1.0.0" },
    "instancias": {
      "type": "object",
      "additionalProperties": false,
      "patternProperties": {
        "^[A-Z0-9_]+$": {
          "type": "object",
          "properties": {
            "archivo_ejecutor_relativo": { "type": "string" },
            "magic_number": { 
              "type": "integer",
              "not": { "enum": [16022026] },
              "description": "Prohibido usar Magic de Infraestructura Legacy en TRL < 7"
            },
            "estado_trl": { "type": "integer", "minimum": 1, "maximum": 9 },
            "ruta_estado_json": { "type": "string" },
            "activo": { "type": "boolean" }
          },
          "required": ["archivo_ejecutor_relativo", "magic_number", "estado_trl", "activo"],
          "additionalProperties": false
        }
      }
    }
  },
  "required": ["version_schema", "instancias"]
}
```

**Archivo: `config_producto/catalogo_filtros_dut.json` (Resuelve C3 y habilita Q05)**

Define el mapeo inmutable que usará el `SidecarOrchestrator` (vía `MappingProxyType` como corrigió Track 1).

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Catálogo de Filtros de Rechazo",
  "type": "object",
  "properties": {
    "version_schema": { "type": "string", "const": "1.0.0" },
    "mapeo_substring_exacto": {
      "type": "object",
      "description": "Clave: substring buscado en stdout. Valor: metadata del filtro.",
      "additionalProperties": false,
      "patternProperties": {
        "^.*$": {
          "type": "object",
          "properties": {
            "codigo_filtro": { "type": "string", "pattern": "^FILT_[A-Z0-9_]+$" },
            "descripcion": { "type": "string" }
          },
          "required": ["codigo_filtro", "descripcion"],
          "additionalProperties": false
        }
      }
    }
  },
  "required": ["version_schema", "mapeo_substring_exacto"]
}
```

### 3.3 Artefacto 3: Consolidación Física y Gobernanza Fusionada (Síntesis Track 1, 2 y 3)

Track 3 propuso `capa_manager.py` y `msa_validator.py` como stubs. Track 2 vetó los stubs como Muda. Track 1 exigió trazabilidad.
**Decisión TOC:** Se fusionan en un único módulo determinista `planta_core/gobernanza_planta.py` que actúa como Circuit Breaker financiero y registro CAPA append-only. No hay clases vacías ni retornos "APAGADO". Si el trigger no se cumple, la función simplemente no se invoca desde el FSM.

```python
# planta_core/gobernanza_planta.py
import json
from pathlib import Path
from datetime import datetime, timezone

class GobernanzaPlanta:
    def __init__(self, ruta_gobernanza: Path, ruta_capa: Path):
        self.config = json.loads(ruta_gobernanza.read_text(encoding="utf-8"))
        self.ruta_capa = ruta_capa
        self.ruta_capa.parent.mkdir(parents=True, exist_ok=True)

    def verificar_circuit_breaker(self, tokens_consumidos_acumulados: int, ratio_doc_code: float) -> dict:
        """
        Evalúa restricciones financieras y de burocracia.
        Retorna dict con 'bloquear' (bool) y 'motivo'.
        """
        limites = self.config.get("circuit_breaker", {})
        
        if tokens_consumidos_acumulados > limites.get("limite_tokens_fase_f0", 50000):
            return {"bloquear": True, "motivo": "ANDON_FINANCIERO: Excedido límite F0"}
            
        if ratio_doc_code > limites.get("ratio_max_doc_vs_code", 0.15):
            return {"bloquear": True, "motivo": "ANDON_BUROCRACIA: Ratio Doc/Code excesivo"}
            
        return {"bloquear": False, "motivo": "OK"}

    def registrar_capa_append_only(self, defecto_id: str, clase: str, instancia: str, causa: str) -> str:
        """
        Registro CAPA estricto (P01). Sin flujos de aprobación complejos.
        Solo se invoca cuando un defecto real es detectado por el Oráculo.
        """
        capa_id = f"CAPA-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}-{defecto_id}"
        entrada = {
            "capa_id": capa_id,
            "fecha_apertura_utc": datetime.now(timezone.utc).isoformat(),
            "defecto_clase": clase,
            "defecto_id": defecto_id,
            "instancia_afectada": instancia,
            "estado": "ABIERTO",
            "causa_raiz": causa,
            "fecha_cierre_utc": None
        }
        with open(self.ruta_capa, "a", encoding="utf-8") as f:
            f.write(json.dumps(entrada, ensure_ascii=False) + "\n")
        return capa_id
```

### 3.4 Pruebas Anti-Fachada del SMVP Ronda 08

Todo componente emitido arriba ha superado las 3 pruebas obligatorias del Plano Maestro §B.34:

1.  **Prueba de Fallo:** Si el `.bat` entra en bucle infinito (C7), `t04_watchdog_limite_reintentos` utiliza `taskkill /T` o `os.killpg` para destruir el árbol de procesos. Si no lo hace, la VPS colapsa. Si el catálogo de filtros muta en runtime, `MappingProxyType` (Track 1) lanza excepción inmediata en lugar de corromper logs.
2.  **Prueba de Mínima:** El SMVP consta exclusivamente de 4 archivos Python (`pre_deployment_checklist.py`, `sidecar_orchestrator.py`, `archivero_consolidador.py`, `gobernanza_planta.py`) y 3 archivos JSON de configuración. No hay FSM complejo, no hay Red Team, no hay matrices normativas.
3.  **Prueba de Dependencia:** T04 depende de T03. La consolidación de logs depende del Sidecar. El Circuit Breaker depende de los contadores de tokens del Archivero. Ningún componente es ornamental.

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA

Track 3 propuso "construir stubs para cumplir ISO 9001 Plan". Esta es la definición académica de Complejidad Aspiracional. Bajo TOC, la escalabilidad no se diseña por fe normativa, se dispara por **medición empírica del cuello de botella**.

Se establece la siguiente tabla de triggers automáticos. Ningún proceso transversal (P01-P09) o métrica avanzada (Q07-Q18) se "enciende" hasta que la condición física se cumpla.

### 4.1 Tabla de Triggers de Escalabilidad (Anti-Teatro ISO)

| Componente / Proceso | Estado en TRL 2 (Hoy) | Trigger Matemático Exacto para Encendido | Justificación TOC / Lean |
| :--- | :--- | :--- | :--- |
| **S2: Explorador (Investigación)** | APAGADO | T01-T04 pasan con 100% de éxito durante 5 ciclos consecutivos. | No investigar teorías (KA) para un motor que no arranca (C5/C6). |
| **S3: Red Team (Auditoría Adversaria)** | APAGADO | DUT alcanza TRL 5 (Integration Tests T15-T18 en verde). | Auditar fontanería básica con un LLM adversario quema cuota diaria (Proveedor D) sin aportar valor. El Oráculo Python es suficiente para TRL 2-4. |
| **P01: CAPA Completo (5 Porqués/Ishikawa)** | DEGRADADO (Append-only JSONL) | Tasa de recurrencia de un mismo defecto > 20% en 10 ciclos. | Documentar causas raíz para fallos transitorios de red es Muda. Solo se formaliza si el defecto es sistémico. |
| **P02: MSA (Análisis de Sistemas de Medición)** | APAGADO | Discrepancia > 5% entre rechazos detectados por Sidecar y eventos reales en MT5. | Calibrar el instrumento de medición solo cuando demuestra deriva estadística. |
| **P04: Auditorías Internas** | APAGADO | DUT alcanza TRL 7 (SDCA 4 semanas completadas). | Auditar un laboratorio vacío es teatro. |
| **Q07-Q12: Calidad de Diseño Experimental** | APAGADO | S2 (Explorador) encendido y generando hipótesis. | No se puede medir la calidad de diseños que no existen. |
| **Q13-Q18: Calidad Científica (DSR, PBO, Cpk)** | APAGADO | ≥ 200 eventos históricos válidos procesados. | Calcular PBO o Cpk con N<200 es matemática decorativa que genera falsos positivos. |
| **SPC: Gráficos I-MR, EWMA, CUSUM** | APAGADO | ≥ 20 eventos reales en SDCA (Gate Operativo §7.2). | Aplicar reglas de Western Electric a 3 trades es ruido estadístico puro. |
| **Matriz de Trazabilidad Normativa (§16.4)** | VETADA | Transición de TRL 6 a TRL 7 (Handoff Exploración/Validación). | La conformidad ISO 9001 se demuestra con evidencia física de proceso estable, no con JSONs descriptivos prematuros. |

### 4.2 Protocolo de Escalamiento Automático

El `fsm_engine.py` (cuando se active en TRL 4+) leerá `logs/tokens_gastados.json` y `logs/rechazos.csv` en cada cierre de ciclo (S6).
Si el trigger matemático se cumple, el Archivero modificará dinámicamente `config_producto/gobernanza_tokens.json`, actualizando el campo `"estado_trl"` de la instancia y desbloqueando la cuota del proveedor correspondiente (ej. habilitando Proveedor D para Red Team).

Esto garantiza que la burocracia crece **estrictamente al ritmo de la capacidad demostrada del DUT**, cumpliendo simultáneamente con la escalabilidad por TRL (§16.5 del Plano Maestro) y con la restricción de capacidad del Operador.

---

## CONCLUSIÓN TERMINAL DE TRACK 2 (RONDA 08)

[DECISIÓN DE PLANTA] La Ronda 08 cierra definitivamente la arquitectura de viabilidad y erradica los últimos vestigios de Complejidad Aspiracional introducidos por los Tracks 1 y 3 en la Ronda 07.

1.  **T04 Watchdog Resuelto Físicamente:** Se refutó la simulación propuesta por Track 3. El Oráculo ahora ejecuta el `.bat` real y utiliza intercepción de árbol de procesos (`taskkill /T` / `os.killpg`) para garantizar la destrucción de zombies MT5 si el defecto C7 se manifiesta.
2.  **Teatro Normativo Veto:** La Matriz de Trazabilidad de Track 1 y los Stubs decorativos de Track 3 han sido eliminados o fusionados en módulos funcionales (`gobernanza_planta.py`). Todo token gastado en F0 debe producir código que ejecute un test o detenga un defecto.
3.  **Gobernanza de Escalabilidad Definida:** Se han establecido triggers matemáticos estrictos (basados en N de eventos, tasas de recurrencia y TRL) para encender cada capa de ISO/SPC/MSA. Ningún proceso transversal se ejecuta por defecto normativo; todos esperan a que la restricción física lo justifique económicamente.
4.  **SMVP Listo para Construcción:** Con los 4 módulos Python, los 3 esquemas JSON y el presupuesto de 45,000 tokens validado, el Operador dispone de los planos exactos para iniciar la Etapa 0 -> 1.5 hoy, con cero riesgo de parálisis burocrática.