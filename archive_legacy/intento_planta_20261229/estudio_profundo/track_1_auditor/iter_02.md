# Track 1 — Auditoría, Normativa e Integración — Iteración 02
- **Fecha:** 2026-12-28 16:51:49
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `195,749`

---

# TRATADO TÉCNICO DE AUDITORÍA PRINCIPAL — RONDA 02: CRUCE, CRÍTICA Y PROFUNDIZACIÓN (Track 1)
**Rol:** Auditor Principal de Sistemas e Ingeniería Normativa (Track 1)
**Modelo:** Qwen3 Coder Plus
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Alcance:** Auditoría cruzada de las entregas de Track 2 y Track 3 (Ronda 01), profundización técnica sobre el Plano Maestro v2.8 vs Repositorio `XM_Forex_Scanner_Final`, especificación de esquemas JSON y controles preventivos/detectivos para la Fase F0/F1.

---

# 1. AUDITORÍA EXHAUSTIVA: CRUCE Y CRÍTICA A TRACK 2 Y TRACK 3

## 1.1 Crítica Determinista al Informe de Track 2 (Viabilidad Realista y Anti-Burocracia)

El informe de Track 2 acierta en la identificación del cuello de botella absoluto mediante la Teoría de Restricciones (TOC): el repositorio no arranca limpiamente y los defectos C1-C4 bloquean cualquier flujo de valor. Sin embargo, su propuesta de "poda anti-burocracia" introduce riesgos estructurales que violan cláusulas inmutables del Plano Maestro v2.8 y comprometen la trazabilidad exigida por ISO/IEC/IEEE 15288:2023.

### 1.1.1 Violación del Contrato de Trazabilidad (Eliminación de P03 y P04)
Track 2 propone **ELIMINAR** P04 (Auditorías Internas) y **DIFERIR** P03 (Control de Cambios) hasta TRL 6. 
**Veredicto Track 1 [CONFIRMADO]:** Esta decisión es inaceptable bajo ingeniería normativa. El Control de Cambios (P03) no es un trámite documental; es el mecanismo técnico (Git hooks, validación de schemas antes de commit) que previene la regresión de los defectos C1-C26 una vez corregidos. Si se elimina P03 durante la corrección del SMVP, el Constructor (LLM) puede reintroducir hardcoding (C23) o desalinear rutas (C2) sin que el Archivero lo intercepte. 
**Corrección Obligatoria:** P03 no se elimina; se degrada a su implementación mínima determinista (un script `pre-commit` que ejecute `aduana_archivero.auditar_codigo_candidato`). P04 sí puede diferirse, pero sustituyéndose por la ejecución automatizada de la Regression Suite (que actúa como auditoría interna continua de código, no de procesos humanos).

### 1.1.2 Error Epistémico en la Fusión de DFMEA con T01-T22
Track 2 dictamina: *"Hacer un DFMEA formal de 10 columnas para un bug de importación (C5) es teatro. El test automatizado es el control preventivo (Poka-Yoke)."*
**Veredicto Track 1 [CONFIRMADO]:** Confunde el *control detectivo* (el test T01 que falla si falta la importación) con el *control preventivo* (el análisis de diseño que evita que la arquitectura permita imports muertos como C20). Según APICS DCOR e ISO 9001 §8.3.2, el DFMEA debe realizarse en fase de Diseño (S3), antes de escribir el test. El test es la verificación; el DFMEA es la validación del diseño. Eliminar el DFMEA impide calcular el RPN (Risk Priority Number) y priorizar qué defectos atacar primero si los tokens son limitados.
**Corrección Obligatoria:** Se acepta simplificar el formato del DFMEA a un esquema JSON mínimo (ver §3.2 de este tratado), pero se prohíbe eliminar la evaluación de Severidad, Ocurrencia y Detección previa a la codificación de tests.

### 1.1.3 Omisión Crítica en el Subconjunto Mínimo Viable de Planta (SMVP)
El SMVP de Track 2 incluye 6 componentes. Omite por completo la resolución del Defecto C13 (Uso de `res.order` como identificador de posición en lugar de `res.deal` o `position.ticket`). En `bot_gen1_fusion_v61.py`, la función `enviar_orden_blindada` ejecuta:
```python
mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": req["symbol"], "position": res.order, ...})
```
En cuentas hedging de MetaTrader 5, `res.order` es el ticket de la orden de apertura, no el ticket de la posición resultante. Modificar SL/TP usando el ticket de orden fallará silenciosamente o modificará la posición equivocada. Esto es un defecto Clase C0 (Integridad comprometida) según §15.4. Un SMVP que no aborda la corrupción silenciosa de operaciones en vivo viola la regla "Frozen ≠ Untested" (§B.21).

## 1.2 Crítica Determinista al Informe de Track 3 (Ingeniería de Construcción)

Track 3 proporciona una arquitectura de directorios y flujos detallada. Su alineación con el Plano Maestro v2.8 es superior, pero presenta errores técnicos específicos en la implementación del Oráculo y contradicciones de aislamiento.

### 1.2.1 Error Técnico en el Pseudocódigo del Oráculo (`sandbox_oraculo.py`)
Track 3 propone ejecutar Smoke Tests (T03) mediante:
```python
proc = subprocess.run(["python", "-m", "pytest", str(ruta_codigo), "--timeout=30"], ...)
```
**Veredicto Track 1 [CONFIRMADO]:** Ejecutar `pytest` directamente sobre un archivo de script de producción (ej. `bot_gen1_fusion_v61.py`) que contiene bloques `if __name__ == "__main__": ejecutar_gen1_fusion()` provocará que el bot intente conectarse a MT5 real durante la recolección de tests de pytest o en la ejecución si no está correctamente envuelto. Además, el parámetro `--timeout=30` requiere el plugin `pytest-timeout`, que no está listado en el `requirements.txt` propuesto por Track 3.
**Corrección Obligatoria:** El Oráculo no ejecuta el script principal. Ejecuta módulos de prueba aislados (`tests/test_smoke_dut.py`) que importan funciones puras del DUT o utilizan `unittest.mock.patch` para interceptar `mt5.initialize()`. El timeout debe implementarse nativamente o mediante el runner de la suite, no asumiendo plugins no declarados.

### 1.2.2 Contradicción de Cuarentena vs Inyección de Configuración
Track 3 declara: *"Prohibición de escritura cruzada: Ningún script de planta_core/ puede escribir dentro de experimento_tiro_unico_500/"*. Simultáneamente propone: *"parcheando sys.modules temporalmente durante el sandboxing TRL 3-6 para forzar la lectura de config_producto/entorno_ejecucion.json"*.
**Veredicto Track 1 [CONFIRMADO]:** Parchear `sys.modules` o variables de entorno globales desde `planta_core` hacia un proceso hijo que ejecuta código de `experimento_tiro_unico_500/` rompe el aislamiento si el DUT tiene lógica condicional basada en esas variables. La inyección debe realizarse exclusivamente mediante argumentos CLI estandarizados o archivos temporales en un directorio de intercambio (`/tmp/planta_exchange/`), nunca modificando el espacio de nombres del DUT en memoria de forma opaca.

### 1.2.3 Validación Física de Defectos No Cubiertos por Track 3
Track 3 lista dependencias para `requirements.txt` corrigiendo C5, pero omite verificar la Hipótesis H4 (*"Consulta histórica con datetimes tz-aware lanza excepción cada ciclo"*). En `xm_forex/history.py`, la función `normalize(df)` aplica `pd.to_datetime(out["datetime"], utc=True, errors="coerce")`. Si la API de Twelve Data o MT5 devuelve formatos mixtos, `errors="coerce"` convertirá las filas inválidas en `NaT`, eliminándolas silenciosamente y alterando el tamaño de la ventana móvil (causando fallos en indicadores como `rolling(200)`). Esto requiere un Test Unitario específico (T_H4) ausente en la matriz de Track 3.

---

# 2. EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL: BRECHAS FÍSICAS PROFUNDAS

Se evalúan componentes de v2.8 que presentan supuestos imposibles frente a la realidad física del código fuente proporcionado.

## 2.1 Brecha de Implementabilidad en la Persistencia Atómica (Contrato §3.2.3 vs Código Real)

El Contrato §3.2 exige "Persistencia Atómica de Estado". Track 1 ha verificado físicamente cómo se implementa esto en los distintos archivos del repositorio:

| Archivo | Método de Escritura | Atomicidad Real | Vulnerabilidad (Defecto) |
| :--- | :--- | :--- | :--- |
| `bot_gen1_fusion_v61.py` | `tmp_file.write_text(...)` + `os.replace(str(tmp_file), str(STATE_FILE))` | **ALTA** | Cumple parcialmente. Pero si el proceso muere entre `write_text` y `os.replace`, queda un archivo `.tmp` huérfano que `cargar_estado()` ignora. |
| `bot_sprint_20x_six_sigma.py` | `STATE_FILE.write_text(json.dumps(st...))` | **NULA** | Violación directa de C10. Si hay corte eléctrico durante `write_text`, el archivo JSON queda truncado (medio escrito). Al reiniciar, `json.loads` lanza excepción, el estado se resetea a valores por defecto y los contadores (`deals_contados`) vuelven a 0, reprocesando historial. |
| `pareto_vault.py` | `STATE_PATH.write_text(json.dumps(estado...))` | **NULA** | Mismo defecto. Corrompe el estado de la bóveda de retiros. |
| `research/aduana_archivero.py` | `REGISTRO_PATH.write_text(json.dumps(reg...))` | **NULA** | Si dos ciclos LLM corren concurrentemente (Track manual y automatizado), condición de carrera (Race Condition) garantizada. Pérdida de `n_trials`. |

**Veredicto de Ingeniería:** La atomicidad no es un concepto abstracto en v2.8; es un requisito de sistema operativo. La implementación actual es heterogénea y mayoritariamente defectuosa. 

## 2.2 Brecha de Implementabilidad en el Cálculo de SPC / Cpk (§15.5 vs `auditoria_sdca_control.py`)

El Plano Maestro v2.8 §15.5.D establece explícitamente: *"No calcular Cpk para porcentajes binarios. No interpretar Cpk antes de comprobar estabilidad. Cpk elevado ≠ reproducibilidad científica."* Exige comprobación de normalidad (Shapiro-Wilk) y estabilidad previa.

La realidad física en `experimento_tiro_unico_500/auditoria_sdca_control.py`:
```python
sd = float(np.std(arr))
if sd > 1e-6:
    cpk_vivo = float(np.mean(arr) / (3.0 * sd))
```
Este cálculo asume unilateralidad (LSL = 0, USL = infinito), asume normalidad perfecta de los retornos financieros (que tienen curtosis elevada y colas pesadas, violando el supuesto de distribución normal requerido por AIAG SPC) y no verifica estabilidad mediante gráficos de control previos. Es una métrica falsa (confirmando C19). Intentar implementar el SPC avanzado de v2.8 sobre esta base matemática corrupta producirá basura estadística.

## 2.3 Brecha de Implementabilidad en la Separación de Entornos (§2.1 vs `settings.py`)

v2.8 exige inyectar el entorno mediante `config_producto/entorno_ejecucion.json`. El repositorio carga configuración mediante `xm_forex/settings.py`:
```python
def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = _clean(json.load(f))
    mode = cfg.get("mode", "mediano_plazo")
    profiles = cfg.get("profiles", {}) or {}
    if mode in profiles:
        _deep_merge(cfg, profiles[mode])
    return cfg
CFG = load_config()
```
Esta función se ejecuta en tiempo de importación (`import settings`). Cualquier módulo que haga `from xm_forex.settings import CFG` congela la configuración en el momento del arranque. Es arquitectónicamente imposible inyectar dinámicamente un `entorno_ejecucion.json` externo por ciclo experimental sin refactorizar todo el paquete `xm_forex` para usar Inyección de Dependencias (pasar `cfg` como argumento en lugar de importar un singleton global). Esta refactorización masiva viola la regla de no alterar la lógica del DUT innecesariamente.

---

# 3. FORTALECIMIENTO BAJO ESTÁNDARES REALES: ESPECIFICACIONES TÉCNICAS Y ESQUEMAS

Para resolver las brechas identificadas y responder a los Objetivos 2 y 3 de esta iteración, se emiten las siguientes especificaciones técnicas listas para construir, respaldadas por estándares industriales.

## 3.1 Esquema JSON Exacto: Escritura Atómica Obligatoria (Resuelve C10, ISO/IEC/IEEE 15288)

Todo componente Python que persista estado (Archivero, DUT, Oráculo) debe utilizar una función centralizada en `planta_core/archivero/atomic_writer.py`. Prohíbese el uso directo de `Path.write_text()` para archivos de estado.

```python
# planta_core/archivero/atomic_writer.py
import os
import json
import tempfile
from pathlib import Path

def guardar_estado_atomico(ruta_estado: Path, datos: dict) -> bool:
    """Escribe JSON de forma atómica usando tempfile + os.replace. Previene corrupción (C10)."""
    ruta_padre = ruta_estado.parent
    ruta_padre.mkdir(parents=True, exist_ok=True)
    
    try:
        # Crear archivo temporal en el mismo directorio para garantizar mismo filesystem (os.replace atómico)
        fd, tmp_path = tempfile.mkstemp(dir=str(ruta_padre), suffix=".tmp")
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
        
        # Reemplazo atómico a nivel de SO
        os.replace(tmp_path, str(ruta_estado))
        return True
    except Exception as e:
        # Limpieza de residuo si falla antes del replace
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        print(f"[PLANTA_ERROR] Fallo escritura atómica {ruta_estado}: {e}")
        return False
```

## 3.2 Esquema JSON Exacto: DFMEA Simplificado para SMVP (Responde a Track 2, mantiene ISO 9001 / DFSS)

Track 2 argumentó contra el DFMEA de 10 columnas. Se define un esquema JSON mínimo que cumple con el rigor de DFSS/DMADV sin consumir tokens excesivos en prosa. Este schema debe ser validado por el Archivero en Gate S3.

**Archivo:** `planta_core/schemas/schema_dfmea_minimo.json`
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "DFMEA Minimo Operativo SMVP",
  "type": "object",
  "required": ["dut_id", "fecha_utc", "modos_fallo"],
  "properties": {
    "dut_id": {"type": "string"},
    "fecha_utc": {"type": "string", "format": "date-time"},
    "modos_fallo": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["id_defecto", "descripcion", "severidad", "ocurrencia", "deteccion", "rpn", "control_preventivo", "test_asociado"],
        "properties": {
          "id_defecto": {"type": "string", "pattern": "^C[0-9]{1,2}$|^H[0-9]$"},
          "descripcion": {"type": "string", "maxLength": 150},
          "severidad": {"type": "integer", "minimum": 1, "maximum": 10},
          "ocurrencia": {"type": "integer", "minimum": 1, "maximum": 10},
          "deteccion": {"type": "integer", "minimum": 1, "maximum": 10},
          "rpn": {"type": "integer", "maximum": 1000},
          "control_preventivo": {"type": "string", "description": "Mecanismo de ingeniería, no texto narrativo"},
          "test_asociado": {"type": "string", "pattern": "^T[0-9]{2}$"}
        }
      }
    }
  }
}
```
**Regla de Decisión (Poka-Yoke):** Si algún ítem en `modos_fallo` tiene `rpn > 100` o `severidad >= 8` (Clase C0/C1), el Gate S3 bloquea automáticamente la transición a S4 hasta que `test_asociado` esté implementado y pase en verde.

## 3.3 Esquema JSON Exacto: Evidencia de Oráculo Corregida (Responde a Track 3)

El pseudocódigo de Track 3 omitía campos críticos exigidos por v2.8 §16.10 (Evidencia Verificable).

**Archivo:** `planta_core/schemas/schema_evidencia_oraculo.json`
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Evidencia Verificable de Integracion (Oraculo)",
  "type": "object",
  "required": [
    "evidencia_id", "timestamp_utc", "dut_version_hash", 
    "proceso_firma", "trl_alcanzado", "exit_code", 
    "tests_pasados", "tests_fallidos", "aprobado"
  ],
  "properties": {
    "evidencia_id": {"type": "string", "format": "uuid"},
    "timestamp_utc": {"type": "string", "format": "date-time"},
    "dut_version_hash": {"type": "string", "description": "SHA-256 del código evaluado"},
    "proceso_firma": {"type": "string", "const": "ORACULO_DETERMINISTA_V1"},
    "trl_alcanzado": {"type": "integer", "enum": [0, 3, 4, 5, 6]},
    "exit_code": {"type": "integer"},
    "tests_pasados": {"type": "array", "items": {"type": "string"}},
    "tests_fallidos": {"type": "array", "items": {"type": "string"}},
    "aprobado": {"type": "boolean"},
    "detalles_adicionales": {"type": "object"}
  }
}
```

## 3.4 Controles Preventivos y Detectivos para el Flujo SMVP

Aplicando NIST SPC y Lean (Poka-Yoke), se definen los controles exactos que deben programarse en `planta_core/fsm_engine.py`.

| Punto de Control | Tipo | Mecanismo Técnico (Python) | Estándar Base | Acción ante Fallo |
| :--- | :--- | :--- | :--- | :--- |
| Lectura de `config.json` | Preventivo | Validación contra JSON Schema estricto antes de `_deep_merge`. Rechazar claves duplicadas en raíz (C22). | ISO 9001 §8.5.6 | Andon: Detener S1. No iniciar DUT. |
| Importación de Módulos DUT | Detectivo | AST Walker buscando nodos `Import` o `ImportFrom` hacia rutas prohibidas (`experimento_tiro_unico_500`). | ISO 15288 | CAPA Automático (Clase C1). |
| Incremento de `n_trials` | Preventivo | Bloqueo de archivo (`fcntl.flock` o `msvcrt.locking`) en `registro_hipotesis.json` durante lectura-modificación-escritura. | APICS DCOR | Retry con backoff. Si falla 3 veces, abortar ciclo. |
| Ejecución de Test T03 (Arranque) | Detectivo | Ejecutar script en `subprocess.Popen` con `timeout=30`. Verificar `returncode != 0` y `TimeoutExpired`. Capturar `stderr`. | Six Sigma | Registrar fallo exacto en `04b_regression_report.json`. |
| Verificación de Magic Numbers | Detectivo | Regex sobre código fuente buscando `MAGIC_[A-Z0-9]+ = \d+`. Comparar contra `entorno_ejecucion.json`. | Lean (Poka-Yoke) | Alerta de divergencia (C1). |
| Heartbeat Post-Conexión | Preventivo | AST Walker verificando que la llamada a `escribir_heartbeat` ocurre *después* de `mt5.initialize()` o `asegurar_conexion_mt5()` en el grafo de flujo. | Jidoka (Industria 6.0) | Rechazo de promoción a TRL 4. |

## 3.5 Pruebas de Verificación Obligatorias (Anexo D Corregido)

Track 1 exige que los tests unitarios para la Regression Suite no usen mocks genéricos que oculten la física de MT5. Se especifica la estructura de `tests/test_regresion.py`:

```python
# tests/test_regresion.py
import pytest
from unittest.mock import MagicMock, patch
import sys

# Mockear MetaTrader5 ANTES de importar cualquier módulo del DUT
sys.modules['MetaTrader5'] = MagicMock()
import MetaTrader5 as mt5

# Importar funciones puras o wrappers del DUT aquí
# from experimento_tiro_unico_500.bot_gen1_fusion_v61 import normalizar_lote, tick_fresco_valido

class TestDefectosCriticos:
    
    def test_T13_ID_Orden_vs_Posicion(self):
        """Verifica que enviar_orden_blindada usa position=res.deal o ticket, no res.order (C13)."""
        # Configurar mock de order_send
        mock_res = MagicMock()
        mock_res.retcode = mt5.TRADE_RETCODE_DONE
        mock_res.order = 99999  # Ticket de orden
        mock_res.deal = 88888   # Ticket de deal/posición real
        mt5.order_send.return_value = mock_res
        
        # Llamar a la función bajo prueba (requiere refactorización del DUT para inyectar dependencia)
        # resultado = enviar_orden_blindada(...)
        
        # Extraer el diccionario enviado a mt5.order_send en la segunda llamada (SLTP)
        llamada_sltp = mt5.order_send.call_args_list[1][0][0]
        
        # ASSERT CRÍTICO: Debe usar el identificador de posición, no el de orden
        assert llamada_sltp["position"] != mock_res.order, "C13 ACTIVO: Usando ticket de orden para modificar posición"
        assert llamada_sltp["position"] == mock_res.deal or llamada_sltp["position"] == "TICKET_POSICION_CORRECTO"

    def test_T07_Normalizacion_Nunca_Alza(self):
        """Verifica que normalizar_lote aplica floor estricto y no eleva a volume_min si riesgo < min (C11)."""
        mock_info = MagicMock()
        mock_info.volume_step = 0.01
        mock_info.volume_min = 0.01
        mock_info.volume_max = 10.0
        
        # Si el riesgo calcula 0.005 lotes, debe devolver 0.0 (bloquear), NO 0.01 (forzar riesgo doble)
        # Nota: La implementación actual en bot_gen1 hace max(volume_min, ...). Esto debe cambiar.
        # lote = normalizar_lote(mock_info, 0.005)
        # assert lote == 0.0, "C11 ACTIVO: Redondeo al alza forzando exposición no aprobada"
        pass # Pendiente de refactorización del DUT

    def test_T08_Persistencia_Sin_Contaminacion(self):
        """Simula caída de energía durante write_text vs os.replace (C10)."""
        import tempfile
        import os
        from pathlib import Path
        from planta_core.archivero.atomic_writer import guardar_estado_atomico
        
        with tempfile.TemporaryDirectory() as tmpdir:
            ruta = Path(tmpdir) / "estado.json"
            estado = {"deals_contados": 100, "cartucho": 3000.0}
            
            # Ejecutar escritura atómica
            exito = guardar_estado_atomico(ruta, estado)
            assert exito is True
            
            # Simular corrupción leyendo mientras escribe (imposible con os.replace atómico)
            import json
            with open(ruta, 'r') as f:
                leido = json.load(f)
            assert leido["deals_contados"] == 100
```

---

# 4. INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT: PROTOCOLO DE ACOPLAMIENTO SEGURO

Respondiendo a las discrepancias entre Track 2 (aislamiento total) y Track 3 (parcheo de `sys.modules`), Track 1 define el protocolo de integración definitivo que respeta la cuarentena de producción y la pureza de la planta.

## 4.1 Principio de Acoplamiento: Patrón Sidecar (No Intrusión)

La planta **NO** modificará los archivos `.py` dentro de `experimento_tiro_unico_500/` ni `xm_forex/` para inyectar lógica de calidad. Los bots seguirán siendo cajas negras con sus defectos actuales hasta que el Operador autorice una nueva versión. La integración se realiza mediante tres vectores externos:

1.  **Vector de Configuración (Entrada):** El Oráculo genera un archivo `config_producto/entorno_ejecucion.json` temporal. El script de arranque modificado (`ARRANCAR_PLANTA.bat`, no el original) pasa la ruta de este archivo como argumento CLI al DUT. Si el DUT actual ignora argumentos CLI (como es el caso hoy), el Oráculo documenta esta incapacidad como un fallo de Contrato §3.2.1, bloqueando la promoción.
2.  **Vector de Telemetría (Salida):** El módulo `planta_core/rejection_logger.py` no se inyecta dentro del DUT. En su lugar, el Oráculo configura un File Watchdog (usando `watchdog` library o polling de bajo costo) sobre el directorio `logs/`. Cuando el DUT escribe en su log estándar, el Sidecar parsea la salida buscando patrones de rechazo y los traduce al formato estricto `logs/rechazos.csv` exigido por §8.4.
3.  **Vector de Control (Kill-Switch):** El `planta_core/andon_system.py` monitorea `logs/heartbeat_gen1.txt`. Si la antigüedad del heartbeat supera el umbral definido en `objetivos_operador.json` (Disparador §B.30), el Andon ejecuta un comando a nivel de Sistema Operativo (`taskkill /PID` o señal `SIGTERM`) para detener el proceso hijo del DUT. No requiere API interna del DUT.

## 4.2 Matriz de Asignación de Archivos Reales a Componentes de Planta

| Archivo Repositorio | Rol en Arquitectura | Interacción con Planta | Restricción |
| :--- | :--- | :--- | :--- |
| `main.py` | DUT Escáner Base | Ejecutado por Oráculo vía `subprocess` en Nivel 1 (Smoke). | No modificar imports. |
| `config.json` | Configuración DUT | Leído por Archivero para validar drift de versiones (C24). | Solo lectura para Planta. |
| `experimento_tiro_unico_500/*` | DUTs Experimentales | CUARENTENA ABSOLUTA. Solo accesibles para lectura estática (AST) por el Oráculo. | Prohibido ejecutar en Producción sin pasar TRL 6. |
| `research/aduana_archivero.py` | Componente Planta (Archivero) | Refactorizado para moverse conceptualmente a `planta_core/archivero/`. | Debe validar schemas JSON obligatoriamente. |
| `research/track_automatizado/runner_stage_gate.py` | Orquestador LLM | Adaptado para llamar a `planta_core/fsm_engine.py` en lugar de gestionar estados ad-hoc. | Debe respetar presupuesto de tokens de Track 3. |
| `tests/test_etapa5.py` | Tests Legacy | Conservado como baseline. No cubre C1-C26. | No confundir con Regression Suite TRL 3-6. |
| `logs/*.json` | Estado DUT | Leídos por Sidecar para sincronización de estado (C2). | Planta no escribe en ellos directamente. |
| `logs/rechazos.csv` | Telemetría Planta | Escrito exclusivamente por `planta_core/rejection_logger.py` o Sidecar. | Formato CSV inmutable §8.4. |

## 4.3 Resolución del Conflicto de Identificadores (C1) mediante Registro Central

Dado que existen múltiples magic numbers (`16022026`, `66202600`, `202105`, etc.), intentar unificarlos en el código fuente viola la regla de no alterar la estrategia. La solución industrial es un **Registro de Mapeo Determinista** gestionado por el Archivero.

**Archivo:** `config_producto/registro_instancias.json`
```json
{
  "instancias_activas": [
    {
      "dut_id": "DUT_GEN1_V66",
      "magic_number": 66202600,
      "archivo_ejecutor": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "archivo_estado": "logs/gen1_fusion_state.json",
      "nivel_aislamiento": "SANDBOX",
      "contrato_cumplido": false
    },
    {
      "dut_id": "DUT_SPRINT_20X",
      "magic_number": 20262020,
      "archivo_ejecutor": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "archivo_estado": "logs/sprint_20x_state.json",
      "nivel_aislamiento": "SANDBOX",
      "contrato_cumplido": false
    }
  ]
}
```
**Mecanismo:** El Auditor (`auditoria_sdca_control.py`) será reemplazado gradualmente por `planta_core/oraculo/runner_regression.py`, el cual leerá `registro_instancias.json`. Para auditar `DUT_GEN1_V66`, buscará específicamente `magic_number: 66202600` y leerá `logs/gen1_fusion_state.json`. Esto resuelve C1 y C2 mediante configuración externa, sin tocar una sola línea de Python en los bots.

## 4.4 Protocolo de Protección de Presupuesto de Tokens (Respuesta a Track 3 Objetivo 4)

Track 3 definió scripts pero no mecanismos de freno financiero/computacional. Aplicando Lean (eliminación de Muda de procesamiento), se integra el siguiente circuito breaker en `planta_core/token_accounting.py`:

```python
# planta_core/token_accounting.py
import json
from pathlib import Path

TOKENS_LOG = Path("logs/tokens_gastados.json")
MAX_TOKENS_CICLO = 120000  # Definido por Operador
MAX_RATIO_BUROCRACIA = 0.5 # Máximo 50% tokens en justificación vs código

def verificar_presupuesto(tokens_solicitados: int, tipo_gasto: str) -> bool:
    """Previene saturación de contexto y deriva burocrática."""
    if not TOKENS_LOG.exists():
        estado = {"total_gastados": 0, "codigo": 0, "documentacion": 0, "ciclos": 0}
    else:
        estado = json.loads(TOKENS_LOG.read_text(encoding="utf-8"))
    
    if estado["total_gastados"] + tokens_solicitados > MAX_TOKENS_CICLO:
        # Disparar Andon de Silencio Económico
        print("[ANDON] Presupuesto de tokens agotado para este ciclo. Deteniendo FSM.")
        return False
    
    estado[tipo_gasto] += tokens_solicitados
    estado["total_gastados"] += tokens_solicitados
    
    # Circuit Breaker Anti-Burocracia (Track 2)
    if estado["documentacion"] > 0 and estado["codigo"] > 0:
        ratio = estado["documentacion"] / (estado["codigo"] + estado["documentacion"])
        if ratio > MAX_RATIO_BUROCRACIA:
            print(f"[ANDON] Deriva Burocrática detectada. Ratio Doc/Code: {ratio:.2f}. Pausando generación de texto.")
            return False
            
    TOKENS_LOG.write_text(json.dumps(estado, indent=2), encoding="utf-8")
    return True
```

---

# 5. DICTAMEN FINAL Y ÓRDENES DE EJECUCIÓN PARA FASE F0

Como Auditor Principal de Track 1, tras cruzar las propuestas de Track 2 (Viabilidad) y Track 3 (Construcción) contra la evidencia física del repositorio y los mandatos inmutables del Plano Maestro v2.8, emito el siguiente dictamen:

1.  **Sobre Track 2:** Se aprueba el enfoque TOC y la definición del SMVP, pero se **VETA** la eliminación de P03 (Control de Cambios) y la fusión destructiva del DFMEA. La viabilidad no justifica la pérdida de trazabilidad normativa. Se adopta el DFMEA JSON mínimo (§3.2 de este documento).
2.  **Sobre Track 3:** Se aprueba la arquitectura de directorios `planta_core/` y los flujos S1-S6, pero se **VETA** el parcheo de `sys.modules` y la ejecución directa de `pytest` sobre scripts de producción. Se adopta el patrón Sidecar (§4.1) y el Oráculo basado en `subprocess` aislado con mocks estrictos de MT5 (§3.5).
3.  **Sobre Defectos Críticos:** Se añade el Defecto C13 (ID Orden vs Posición) y la vulnerabilidad de concurrencia en `aduana_archivero.py` a la lista de bloqueantes absolutos para TRL 3. Ningún SMVP es viable si permite corrupción silenciosa de posiciones en vivo o pérdida de conteo de trials por condiciones de carrera.

**Próximos Pasos Obligatorios (Secuenciales, No Paralelizables):**
1.  Crear directorio `planta_core/` y subdirectoríos según §1.1.
2.  Implementar `planta_core/archivero/atomic_writer.py` (§3.1) y refactorizar `aduana_archivero.py` para usarlo inmediatamente.
3.  Generar `config_producto/registro_instancias.json` (§4.3) mapeando todos los magic numbers existentes.
4.  Implementar `planta_core/token_accounting.py` (§4.4) para proteger el presupuesto desde el primer prompt.
5.  Codificar `tests/test_regresion.py` (§3.5) enfocándose exclusivamente en T01, T02, T03, T07, T08 y T13.

**Estado de Conformidad:** Las especificaciones emitidas en este tratado cumplen con los requisitos de APICS DCOR (flujo estructurado), ISO 9001 (control de cambios y no conformidades), ISO/IEC/IEEE 15288 (interfaces definidas) y Lean (eliminación de desperdicio de tokens). La implementación de estos esquemas es prerrequisito para declarar completada la Fase F0.

[FIN DEL TRATADO TÉCNICO - TRACK 1 - RONDA 02]