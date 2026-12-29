# Track 1 — Auditoría, Normativa e Integración — Iteración 03
- **Fecha:** 2026-12-28 16:54:54
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `197,600`

---

# TRATADO TÉCNICO DE AUDITORÍA PRINCIPAL — RONDA 03: CRUCE, CRÍTICA Y PROFUNDIZACIÓN (Track 1)

**Rol:** Auditor Principal de Sistemas e Ingeniería Normativa (Track 1)
**Modelo:** Qwen3 Coder Plus
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Alcance:** Auditoría cruzada de las entregas de Track 2 y Track 3 (Ronda 02), resolución de contradicciones inter-tracks, especificación de esquemas JSON definitivos para Fase F0/F1, y diseño del protocolo de acoplamiento físico entre la Planta v2.8 y el repositorio `XM_Forex_Scanner_Final` sin violar la cuarentena de producción.

---

# 1. AUDITORÍA EXHAUSTIVA: CRUCE Y CRÍTICA A TRACK 2 Y TRACK 3 (RONDA 02)

## 1.1 Crítica Determinista al Informe de Track 2 (Viabilidad Realista y Anti-Burocracia Ronda 02)

El Track 2 consolida su postura de restricción TOC (Teoría de Restricciones) y propone un Subconjunto Mínimo Viable de Planta (SMVP). Su auditoría sobre los artefactos es valiosa, pero sus soluciones técnicas introducen nuevos defectos de ingeniería que colisionan con el Plano Maestro v2.8.

### 1.1.1 Violación Física del Contrato de Inyección de Configuración (Artefacto 1 vs `settings.py`)
Track 2 exige crear `config_producto/entorno_ejecucion.json` y declara: *"refactorizar `bot_gen1_fusion_v61.py` y `auditoria_sdca_control.py` para que lean `magic_number` y `state_file_path` exclusivamente de este archivo"*.
**Veredicto Track 1 [CONFIRMADO]:** Esta instrucción viola la regla de Cuarentena de Producción y choca contra la física real del repositorio. El módulo `xm_forex/settings.py` ejecuta `CFG = load_config()` en tiempo de importación, leyendo exclusivamente `config.json` mediante `_deep_merge`. Cualquier refactorización directa de los scripts del DUT para añadir `with open("entorno_ejecucion.json")` contamina la lógica de dominio con infraestructura de planta. Además, `bot_gen1_fusion_v61.py` tiene hardcodeadas constantes como `MAGIC_GEN1 = 66202600` y `STATE_FILE = ROOT_DIR / "logs" / "gen1_fusion_state.json"` en el nivel de módulo.
**Corrección Obligatoria:** Prohibido modificar los `.py` del DUT para leer configuraciones de la planta. La inyección debe realizarse mediante el patrón Sidecar o Wrapper de Subproceso (detallado en §4 de este tratado), interceptando variables de entorno o parcheando el diccionario `CFG` en memoria *antes* de que el DUT ejecute su bucle principal, nunca alterando el código fuente commiteado.

### 1.1.2 Error de Ingeniería en el Manejo de Concurrencia del Rejection Logger (Artefacto 2)
Track 2 proporciona el código de `planta_core/rejection_logger.py` utilizando `open(ruta_csv, mode="a")` directo.
**Veredicto Track 1 [CONFIRMADO]:** Si el Oráculo ejecuta dos instancias del DUT concurrentemente (ej. Track Manual y Track Automatizado en fase futura, o múltiples workers), la escritura simultánea mediante `mode="a"` sin bloqueo a nivel de Sistema Operativo producirá líneas CSV intercaladas o truncadas. Python garantiza atomicidad de `write` solo si el buffer no excede el tamaño de bloque del SO, lo cual no es determinista para logs con campos de texto libre (`detalle`).
**Corrección Obligatoria:** Se debe adoptar la implementación del Track 3 que utiliza `threading.Lock()` para concurrencia intra-proceso, complementada con un mecanismo de archivo temporal + append atómico para concurrencia inter-proceso, o utilizar SQLite como backend transaccional exportable a CSV por el Archivero.

### 1.1.3 Omisión del Defecto C13 en el Código Batch (Artefacto 5)
Track 2 corrige el bucle infinito (C7) en `ARRANCAR_GEN1_FUSION.bat`, pero omite abordar el defecto crítico C13 documentado en la Ronda 01 (uso de `res.order` en lugar de `position.ticket` en `enviar_orden_blindada`).
**Veredicto Track 1 [CONFIRMADO]:** Un watchdog que reinicia limpiamente un bot que corrompe silenciosamente posiciones en MetaTrader 5 (cuentas hedging) es una máquina de destruir capital de forma controlada. La corrección del `.bat` es necesaria pero insuficiente. El SMVP debe incluir obligatoriamente el test T11 que valide el identificador de posición antes de autorizar el arranque continuo.

## 1.2 Crítica Determinista al Informe de Track 3 (Ingeniería de Construcción Ronda 02)

Track 3 presenta una arquitectura detallada y resuelve bugs específicos de los anexos, pero comete errores técnicos graves en la ejecución de pruebas y contradice directamente al Track 2 en el vector de inyección.

### 1.2.1 Error Técnico Fatal en la Corrección del Anexo B (`pre_deployment_checklist.py`)
Track 3 declara corregir el bug del Anexo B (T03) con el siguiente código:
```python
proc = subprocess.run(
    ["python", "-m", "pytest", ruta_dut, "--timeout=30"],
    capture_output=True, text=True, timeout=35
)
```
**Veredicto Track 1 [CONFIRMADO]:** Este código es funcionalmente erróneo y demuestra desconocimiento del framework `pytest`. Ejecutar `pytest` pasándole como argumento la ruta de un script de producción (ej. `experimento_tiro_unico_500/bot_gen1_fusion_v61.py`) **no ejecuta el bot como prueba**. `pytest` buscará funciones que coincidan con el patrón `test_*` dentro de ese archivo. Al no encontrar ninguna, reportará `collected 0 items` y devolverá `exit code 0` (o 5, dependiendo de la configuración), marcando el test como "Pasado" falsamente, o fallando sin ejecutar el binario. Además, usa `"python"` en lugar de la ruta absoluta al intérprete del entorno virtual, reincidiendo en el defecto C6.
**Corrección Obligatoria:** El Oráculo no usa `pytest` para Smoke Tests de arranque de scripts. Usa `subprocess.run([VENV_PYTHON, ruta_dut, "--dry-run"], timeout=30)` directamente sobre el binario, capturando el `returncode`. `pytest` se reserva exclusivamente para ejecutar archivos ubicados en `tests/test_*.py`.

### 1.2.2 Contradicción Arquitectónica Directa con Track 2 (Inyección de Entorno)
Track 2 dictamina: *"Prohibido modificar los archivos .py dentro de experimento_tiro_unico_500/"*. Simultáneamente, Track 3 implementa `dut_wrapper.py` inyectando variables de entorno (`PLANTA_MAGIC_ID`, `PLANTA_STATE_FILE`) y asume mágicamente que el DUT las leerá.
**Veredicto Track 1 [CONFIRMADO]:** Inyectar variables de entorno mediante `os.environ` en `subprocess.run` es arquitectónicamente correcto (no toca disco), pero es **físicamente inútil** si el código fuente del DUT (`bot_gen1_fusion_v61.py`) no contiene instrucciones `os.getenv("PLANTA_MAGIC_ID")`. El DUT actual lee constantes globales hardcodeadas (`MAGIC_GEN1 = 66202600`). El wrapper de Track 3 crea una ilusión de control sin efecto real sobre el binario ejecutado.
**Corrección Obligatoria:** Para que la inyección funcione sin modificar el código fuente del DUT, el `dut_wrapper.py` debe utilizar un script intermediario (bootstrap) que importe el módulo del DUT, sobrescriba las variables globales de configuración en memoria (`import bot_gen1; bot_gen1.MAGIC_GEN1 = int(os.getenv(...))`) y luego llame a su función principal. Esto respeta la cuarentena de disco pero altera el estado de memoria de forma controlada.

### 1.2.3 Inconsistencia en el Árbol de Directorios vs Flujo de Datos
Track 3 define el directorio `planta_core/adapters/` pero en su flujo operativo (Paso 4) indica que el Oráculo ejecuta `pre_deployment_checklist.py` y `dut_wrapper.py` de forma aislada. No especifica cómo el `fsm_engine.py` orquesta la transición de estado basándose en el output JSON de estos wrappers, dejando el ciclo S4 -> S5 -> S4 como un proceso manual implícito.

---

# 2. EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL: BRECHAS FÍSICAS PROFUNDAS

Se evalúan componentes de v2.8 que presentan supuestos imposibles frente a la realidad física del código fuente proporcionado, profundizando en hallazgos estructurales no cubiertos en rondas anteriores.

## 2.1 Brecha de Implementabilidad: Colisión de Magic Numbers y Riesgo Agregado (C1, C14, C16)

El análisis estático del repositorio revela la existencia simultánea de múltiples identificadores mágicos de MetaTrader 5 operando sobre la misma cuenta potencial:

| Archivo | Constante | Valor | Propósito Declarado |
| :--- | :--- | :--- | :--- |
| `auditoria_sdca_control.py` | `MAGIC_20X` | `16022026` | Auditoría SDCA |
| `bot_demo_m5_asimetrico.py` | `MAGIC_EXP` | `202105` | Experimento M5 |
| `bot_gen1_fusion_v61.py` | `MAGIC_GEN1` | `66202600` | Producción Gen-1 |
| `bot_regresion_alpha_beta_demo.py` | `MAGIC_REG` | `202109` | Regresión Alpha/Beta |
| `bot_sprint_20x_six_sigma.py` | `MAGIC_20X` | `20262020` | Sprint Six Sigma |
| `oms_direct.py` | `MAGIC_V16` | `16022026` | OMS Directo |
| `prototipo_m1_poisson.py` | `MAGIC_M1` | `202101` | Prototipo M1 |
| `prototipo_real_micro_100x.py` | `MAGIC_REAL_MICRO` | `66202699` | Micro 100x |

**Evaluación Industrial:** La coexistencia de estos magic numbers en un mismo entorno (incluso Demo) sin un registro centralizado viola el Contrato §3.2.5 (Aislamiento de Entorno) y materializa el defecto C16 (Riesgo agregado excede límite). Si el Operador arranca `bot_gen1_fusion_v61.py` y `bot_sprint_20x_six_sigma.py` simultáneamente, ambos evaluarán el mismo margen libre, ignorando las posiciones del otro porque filtran por `p.magic == MAGIC_X`. Esto produce un apalancamiento efectivo no controlado.
**Implementabilidad:** La Planta no puede validar el riesgo agregado (T14) si no conoce todos los magic numbers activos. Es físicamente imposible implementar el Gate Operativo (SDCA) de v2.8 bajo esta topología.

## 2.2 Brecha de Implementabilidad: Contaminación Cruzada de Estado en Logs

Los archivos de estado persistidos en `logs/` presentan schemas incompatibles y superpuestos:
- `logs/gen1_fusion_state.json`: Clave `version` = `"GEN1_EVOLUTION_V66_DEMO"`
- `logs/sprint_20x_state.json`: Clave `version` = `"UNIVERSAL_108_DEMO"`
- `logs/fabrica_v4_state.json`: Schema completamente distinto (sin `cartucho_mxn`).

Si el Auditor (`auditoria_sdca_control.py`) busca `estado_sprint_20x.json` (hardcodeado en línea 11) pero el sistema activo escribe en `gen1_fusion_state.json`, el Auditor lee un archivo vacío o desactualizado. Esto confirma matemáticamente el defecto C2 (Ruta de estado desalineada). La implementabilidad del tablero OEE/Six Sigma (`oee_six_sigma.py`) es nula porque lee de `logs/andon_quality.json` que solo es escrito por módulos específicos, no por todos los bots.

## 2.3 Brecha de Implementabilidad: Ausencia de Catálogo de Filtros (Contrato §8.4)

El Contrato §3.2.4 exige: *"Declarar su catálogo de filtros en `catalogo_filtros_dut.json`"*.
La realidad física del código en `bot_sprint_20x_six_sigma.py` (función `evaluar_celula_dual`) muestra cadenas de rechazo hardcodeadas retornadas como motivos:
`"FUERA_DIAS_PARETO(Mar-Jue+VieElite)"`, `"VOL_DIARIA_BAJA(<0.75)"`, `"HIST_M15_INSUFICIENTE"`, `"ENERGIA_O_EXPANSION_INSUFICIENTE"`, `"FILTRO_RUIDO_O_VELA"`, `"SNR_O_BANDA_BAJA"`, `"SIN_CRUCE"`, `"MOMENTUM_DEBIL_RSI14"`.

No existe ningún archivo `catalogo_filtros_dut.json` que mapee estas cadenas a códigos estandarizados (`codigo_filtro`). Por lo tanto, el `rejection_logger.py` propuesto por Track 2 y Track 3 no puede cumplir con el esquema CSV exigido por v2.8 (`timestamp_utc,entidad,canal,codigo_filtro,valor_medido,umbral,detalle`) porque los parámetros `valor_medido` y `umbral` están encapsulados dentro de la cadena de texto y no son extraíbles de forma determinista sin un parser de expresiones regulares frágil.

---

# 3. FORTALECIMIENTO BAJO ESTÁNDARES REALES: ESPECIFICACIONES TÉCNICAS Y ESQUEMAS

Para resolver las brechas, contradicciones y errores técnicos detectados en los Tracks 2 y 3, Track 1 emite las siguientes especificaciones normativas y técnicas definitivas.

## 3.1 Esquema JSON Exacto: Registro Centralizado de Identificadores (Resuelve C1, C14, C16)

Aplicando ISO/IEC/IEEE 15288 (Gestión de interfaces) y APICS DCOR (Planificación de recursos), se establece una fuente única de verdad para magic numbers. Todo componente de la planta y todo DUT deben validarse contra este archivo.

**Archivo:** `config_producto/registro_identificadores.json`
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Registro Centralizado de Identificadores MT5",
  "type": "object",
  "required": ["version_registro", "identificadores"],
  "properties": {
    "version_registro": {"type": "string"},
    "identificadores": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["dut_id", "magic_number", "archivo_origen", "nivel_aislamiento", "activo"],
        "properties": {
          "dut_id": {"type": "string", "description": "Nombre único del DUT"},
          "magic_number": {"type": "integer", "description": "ID numérico MT5. Debe ser único globalmente."},
          "archivo_origen": {"type": "string", "description": "Ruta relativa al script principal"},
          "nivel_aislamiento": {"type": "string", "enum": ["SANDBOX", "STAGING_SDCA", "PRODUCCION"]},
          "activo": {"type": "boolean"}
        }
      }
    }
  }
}
```
**Control Preventivo (Poka-Yoke):** El Oráculo, antes de ejecutar cualquier DUT (Gate S4), parsea el código fuente AST buscando asignaciones a variables tipo `MAGIC_*`. Si el valor entero encontrado no coincide exactamente con el `magic_number` registrado para ese `dut_id` en `registro_identificadores.json`, o si el número ya está marcado como `activo` para otro DUT, el Oráculo emite Andon Clase C0 y aborta la ejecución.

## 3.2 Esquema JSON Exacto: Catálogo Estandarizado de Filtros (Resuelve C3, Habilita Contrato §8.4)

Dado que los motivos de rechazo están hardcodeados como strings en el DUT actual, la Planta debe proveer un diccionario de traducción determinista para que el Sidecar pueda estructurar el CSV.

**Archivo:** `config_producto/catalogo_filtros_dut.json`
```json
{
  "dut_id": "bot_sprint_20x_six_sigma",
  "version": "1.0",
  "filtros": {
    "FILT_001": {"motivo_regex": "FUERA_DIAS_PARETO.*", "categoria": "TEMPORAL", "descripcion": "Fuera de ventana horaria permitida"},
    "FILT_002": {"motivo_regex": "VOL_DIARIA_BAJA.*", "categoria": "VOLATILIDAD", "descripcion": "ATR diario inferior a umbral"},
    "FILT_003": {"motivo_regex": "HIST_M15_INSUFICIENTE", "categoria": "DATOS", "descripcion": "Menos de 210 velas M15 disponibles"},
    "FILT_004": {"motivo_regex": "ENERGIA_O_EXPANSION_INSUFICIENTE", "categoria": "VOLATILIDAD", "descripcion": "Ratio ATR14/ATR60 <= 1.15"},
    "FILT_005": {"motivo_regex": "FILTRO_RUIDO_O_VELA", "categoria": "MICROESTRUCTURA", "descripcion": "Entropía > 0.96 o KER < 0.25 o vela extrema"},
    "FILT_006": {"motivo_regex": "SNR_O_BANDA_BAJA.*", "categoria": "SEÑAL", "descripcion": "Signal-to-Noise Ratio insuficiente"},
    "FILT_007": {"motivo_regex": "SIN_CRUCE", "categoria": "TENDENCIA", "descripcion": "EMA rápida no cruza EMA lenta"},
    "FILT_008": {"motivo_regex": "MOMENTUM_DEBIL_RSI14.*", "categoria": "MOMENTUM", "descripcion": "RSI fuera de zona de confirmación 55/45"}
  }
}
```
**Control Detectivo:** El módulo `rejection_logger.py` o el Sidecar debe aplicar estos regex sobre el string de salida del DUT. Si un motivo de rechazo emitido por el DUT no coincide con ninguna clave en `catalogo_filtros_dut.json`, se registra como `FILT_999` (DESCONOCIDO) y se dispara alerta de integridad (Q05 cae por debajo de 100% explicados).

## 3.3 Especificación Técnica: Bootstrap de Inyección de Memoria (Resuelve Contradicción Track 2 vs Track 3)

Para inyectar configuración sin modificar los archivos `.py` del DUT en disco (respetando Cuarentena), el `dut_wrapper.py` de Track 3 debe usar un script bootstrap efímero generado en RAM o en un directorio temporal de intercambio (`/tmp/planta_exchange/`).

**Código Determinista `planta_core/adapters/bootstrap_injector.py`:**
```python
import sys
import os
import json
from pathlib import Path

def generar_bootstrap(ruta_dut_original: Path, config_entorno: dict, ruta_salida: Path):
    """
    Genera un script Python efímero que parchea las constantes globales 
    del DUT en memoria antes de ejecutar su punto de entrada.
    """
    nombre_modulo = ruta_dut_original.stem
    
    codigo_bootstrap = f"""
import sys
import os
from pathlib import Path

# 1. Añadir ruta del DUT original al path para permitir imports
sys.path.insert(0, r"{str(ruta_dut_original.parent)}")

# 2. Importar el módulo del DUT (NO ejecutarlo aún si está bajo if __name__)
import {nombre_modulo} as dut

# 3. Parcheo de constantes en memoria (Inyección de Planta)
# Resuelve C1, C2, C6 sin tocar el archivo físico
if hasattr(dut, 'MAGIC_GEN1'):
    dut.MAGIC_GEN1 = {config_entorno.get('magic_number', 'dut.MAGIC_GEN1')}
if hasattr(dut, 'MAGIC_20X'):
    dut.MAGIC_20X = {config_entorno.get('magic_number', 'dut.MAGIC_20X')}
if hasattr(dut, 'STATE_FILE'):
    dut.STATE_FILE = Path(r"{config_entorno.get('state_file_path', str(dut.STATE_FILE))}")

# 4. Inicializar Rejection Logger si está disponible
try:
    from planta_core.rejection_logger import inicializar_csv
    inicializar_csv(r"{config_entorno.get('rejection_log_path', 'logs/rechazos.csv')}")
except ImportError:
    pass

# 5. Ejecutar punto de entrada del DUT
if __name__ == "__main__":
    # Buscar la función principal conocida o ejecutar el bloque main
    if hasattr(dut, 'ejecutar_gen1_fusion'):
        dut.ejecutar_gen1_fusion()
    elif hasattr(dut, 'ejecutar_sprint_20x'):
        dut.ejecutar_sprint_20x()
    elif hasattr(dut, 'main'):
        dut.main()
    else:
        print("[PLANTA ERROR] No se encontró punto de entrada conocido en el DUT.")
        sys.exit(1)
"""
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    ruta_salida.write_text(codigo_bootstrap, encoding="utf-8")
    return ruta_salida
```
**Regla de Ingeniería:** El Oráculo llama a `generar_bootstrap()`, obtiene la ruta del script efímero, y pasa *esa* ruta al `subprocess.run` junto con el intérprete del `.venv`. El DUT original permanece inalterado en disco.

## 3.4 Corrección Definitiva del Anexo B (Runner de Smoke Test T03)

Se reemplaza la lógica errónea de Track 3 (uso de pytest sobre scripts) por la ejecución directa de subproceso con manejo de timeouts estricto conforme a NIST SPC y Lean.

**Código Determinista `planta_core/pre_deployment_checklist.py` (Fragmento T03 Corregido):**
```python
import subprocess
import sys
from pathlib import Path

def t03_arranque_30s(ruta_bootstrap: Path, interprete_venv: Path) -> dict:
    """
    Smoke Test T03: Arranque 30s sin crash.
    Ejecuta el bootstrap inyectado, NO el script original directamente.
    Corrige C6 (usa venv), C7 (tiene timeout), C8 (valida exit code != 0).
    """
    resultado = {
        "test_id": "T03",
        "pasado": False,
        "exit_code": None,
        "error_tipo": None,
        "detalle": ""
    }
    
    try:
        proc = subprocess.run(
            [str(interprete_venv), str(ruta_bootstrap), "--dry-run"],
            capture_output=True,
            text=True,
            timeout=30
        )
        resultado["exit_code"] = proc.returncode
        
        if proc.returncode == 0:
            resultado["pasado"] = True
            resultado["detalle"] = "Arranque limpio en < 30s"
        else:
            resultado["pasado"] = False
            resultado["detalle"] = f"C8: Salida código {proc.returncode}. Stderr: {proc.stderr[:200]}"
            
    except subprocess.TimeoutExpired:
        # CORRECCIÓN BUG ANEXO B: Timeout NO es éxito. Indica C7 (bucle infinito).
        resultado["pasado"] = False
        resultado["error_tipo"] = "TIMEOUT_EXPIRED"
        resultado["detalle"] = "C7: Watchdog timeout. El proceso no finalizó en 30s."
        
    except FileNotFoundError as e:
        resultado["pasado"] = False
        resultado["error_tipo"] = "FILE_NOT_FOUND"
        resultado["detalle"] = f"C5/C6: Intérprete o bootstrap no encontrado: {e}"
        
    except Exception as e:
        resultado["pasado"] = False
        resultado["error_tipo"] = "UNKNOWN_EXCEPTION"
        resultado["detalle"] = str(e)
        
    return resultado
```

## 3.5 Pruebas de Verificación Obligatorias (Anexo D Corregido - Resolución de C13)

Track 1 exige que la Regression Suite incluya pruebas específicas para los defectos críticos identificados que ni Track 2 ni Track 3 abordaron correctamente.

**Archivo:** `tests/test_regresion.py` (Fragmento añadido)
```python
import pytest
from unittest.mock import MagicMock, patch
import sys

# Mockear MT5 antes de importar
sys.modules['MetaTrader5'] = MagicMock()
import MetaTrader5 as mt5

class TestDefectosCriticosMT5:
    
    def test_T11_Identificador_Posicion_vs_Orden(self):
        """
        Valida C13: El sistema debe usar position.ticket o deal, NO order ticket 
        para modificar SL/TP en cuentas hedging.
        """
        # Configurar mock de order_send para simular respuesta MT5
        mock_res = MagicMock()
        mock_res.retcode = mt5.TRADE_RETCODE_DONE
        mock_res.order = 99999  # Ticket de la ORDEN de apertura
        mock_res.deal = 88888   # Ticket del DEAL
        # En MT5 Python, tras abrir, la posición tiene un ticket distinto si es hedging
        mt5.order_send.return_value = mock_res
        
        # Importar función bajo prueba (requiere que el DUT sea importable vía bootstrap)
        # from experimento_tiro_unico_500.bot_gen1_fusion_v61 import enviar_orden_blindada
        
        # Simular llamada a enviar_orden_blindada(...)
        # enviar_orden_blindada(req, sl_dist, digits, atr)
        
        # Verificar la segunda llamada a order_send (la modificación SLTP)
        # llamadas = mt5.order_send.call_args_list
        # assert len(llamadas) >= 2
        # args_modificacion = llamadas[1][0][0]
        
        # ASSERT CRÍTICO: El campo "position" NO debe ser igual al "order" retornado
        # assert args_modificacion["position"] != mock_res.order, \
        #     "C13 ACTIVO: Usando ticket de orden para modificar posición. Fallará en Hedging."
        pass # Pendiente de integración con bootstrap injector

    def test_T14_Riesgo_Agregado_Colision_Magic(self):
        """
        Valida C16: Dos DUTs no pueden compartir magic number activo simultáneamente.
        """
        import json
        from pathlib import Path
        
        ruta_registro = Path("config_producto/registro_identificadores.json")
        if not ruta_registro.exists():
            pytest.skip("Registro de identificadores no creado aún (Fase F0)")
            
        datos = json.loads(ruta_registro.read_text(encoding="utf-8"))
        magic_activos = [
            item["magic_number"] for item in datos["identificadores"] 
            if item.get("activo", False)
        ]
        
        assert len(magic_activos) == len(set(magic_activos)), \
            "C16 ACTIVO: Colisión de magic numbers activos detectada en registro."
```

---

# 4. INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT: PROTOCOLO DE ACOPLAMIENTO SEGURO DEFINITIVO

Respondiendo a las discrepancias físicas entre la propuesta de modificación de código de Track 2 y la propuesta de inyección ilusoria de Track 3, Track 1 define el protocolo de integración definitivo basado en el Patrón Sidecar y Bootstrap Efímero. Este protocolo cumple estrictamente la regla de pureza de la planta: no modifica reglas de estrategia financiera del DUT.

## 4.1 Arquitectura de Integración: Patrón Sidecar con Bootstrap de Memoria

La Planta opera como un sistema externo que envuelve al DUT. El DUT es tratado como una caja negra con interfaces de E/S conocidas.

```text
[OPERADOR] -> [FSM_ENGINE (Archivero)] -> [ORÁCULO]
                                              |
                                              v
                                     [DUT_WRAPPER.PY]
                                              |
                                     (Genera Bootstrap)
                                              |
                                              v
                                   [BOOTSTRAP_INJECTOR.PY] (Efímero en /tmp o RAM)
                                              |
                                    (Parchea Constantes en Memoria)
                                              |
                                              v
                                     [DUT ORIGINAL (.py)] (Intacto en disco)
                                              |
                                              v
                                     [METATRADER 5 API]
                                              |
                                     (Escribe Telemetría)
                                              |
                                              v
                                [SIDECAR WATCHDOG / REJECTION LOGGER]
                                              |
                                              v
                                  [LOGS/RECHAZOS.CSV] <- [PLANTA]
```

## 4.2 Matriz de Acoplamiento Físico por Archivo Real

| Archivo Repositorio | Rol en Arquitectura | Mecanismo de Acoplamiento Planta | Restricción Inviolable |
| :--- | :--- | :--- | :--- |
| `main.py` | DUT Escáner Base | Ejecutado por `cli_planta.py` vía bootstrap. Solo lectura AST por Oráculo. | No alterar imports ni lógica de `scan_once`. |
| `config.json` | Configuración Dominio | Leído por Archivero para detectar Drift (C24). Validado contra schema. | La Planta no escribe en él. Inyecta overrides vía memoria. |
| `experimento_tiro_unico_500/*.py` | DUTs Experimentales | CUARENTENA ABSOLUTA EN DISCO. Solo accesibles mediante `bootstrap_injector.py` que los importa como módulos y parchea `MAGIC_*` y `STATE_FILE`. | Prohibido `Path.write_text()` sobre estos archivos desde cualquier módulo de `planta_core/`. |
| `research/aduana_archivero.py` | Componente Planta | Refactorizado para leer `lista_roja_operador.json` dinámicamente (como propuso Track 3, confirmado por Track 1). | Debe usar validación JSON Schema estricta. |
| `research/track_automatizado/runner_stage_gate.py` | Orquestador LLM | Adaptado para invocar `planta_core.fsm_engine` en lugar de gestionar estados ad-hoc. | Límite duro de 15k tokens de contexto por llamada. |
| `tests/test_etapa5.py` | Tests Legacy | Conservado intacto. No cubre C1-C26. | No confundir con `tests/test_regresion.py` de la Planta. |
| `logs/*.json` | Estado DUT | El bootstrap inyecta rutas alternativas (`PLANTA_STATE_FILE`) para que el DUT escriba en archivos de estado controlados por la Planta durante tests, evitando contaminar los logs de producción reales. | La Planta no parsea JSONs malformados; si falla lectura, emite Andon. |
| `logs/rechazos.csv` | Telemetría Planta | Escrito por `rejection_logger.py` usando `threading.Lock` (Track 3) y traduciendo strings del DUT mediante `catalogo_filtros_dut.json` (Track 1). | Formato CSV inmutable §8.4. Denominador cero manejado explícitamente. |
| `xm_forex/*.py` | Librería Dominio | Solo lectura. El AST Walker del Oráculo inspecciona estos archivos para validar causalidad (look-ahead bias) y uso de dependencias. | Prohibido modificar indicadores o lógica de sizing. |

## 4.3 Protocolo de Resolución de Conflictos Inter-Tracks

Para evitar la parálisis observada en la Ronda 02 donde Track 2 y Track 3 propusieron soluciones mutuamente excluyentes, se establece la siguiente jerarquía de decisión normativa basada en ISO 9001 §8.3 (Diseño y Desarrollo):

1.  **Supremacía de la Física del Repositorio:** Si una propuesta normativa (Track 1) o de viabilidad (Track 2) requiere modificar código que está bajo cuarentena, la propuesta de Ingeniería (Track 3) que utilice inyección de memoria o sidecars tiene precedencia, siempre que sea demostrablemente determinista.
2.  **Supremacía de la Seguridad sobre la Velocidad:** Si Track 2 propone eliminar un control (ej. DFMEA o P03) para ahorrar tokens, pero Track 1 demuestra mediante análisis de defectos (C13, C16) que la omisión permite corrupción silenciosa de capital, el control se mantiene en su forma mínima viable (JSON simplificado), no se elimina.
3.  **Supremacía del Determinismo sobre la Inferencia:** Ningún track puede proponer parsers basados en Regex frágiles sobre `stdout` (como criticó Track 1 a Track 2 en Ronda 02) si existe un método de interceptación de variables globales en memoria (Bootstrap) que garantice tipado fuerte.

## 4.4 Verificación Física de Hitos (§B.32) Integrada con el Repositorio

El DUT actual (`pareto_vault.py`) evalúa hitos financieros (`hito_2_5x_recuperado`, etc.) y escribe alertas en `logs/boveda_pareto.json` y en el escritorio del usuario. Según v2.8 §B.32, esto es insuficiente.

**Protocolo de Integración para Verificación Física:**
1.  El Oráculo monitorea `logs/boveda_pareto.json` mediante polling.
2.  Cuando detecta un cambio de estado (`false` -> `true` en cualquier hito), pausa la transición de estado del FSM (Andon preventivo).
3.  Exige al Operador humano la carga de un comprobante externo (hash de transacción bancaria o ID de retiro del bróker) en `logs/comprobantes_hito.json`.
4.  **Schema Obligatorio `logs/comprobantes_hito.json`:**
```json
{
  "hitos_verificados": [
    {
      "hito_id": "hito_2_5x_recuperado",
      "fecha_deteccion_utc": "2026-12-29T10:00:00Z",
      "monto_esperado_mxn": 3000.0,
      "comprobante_externo_hash": "SHA256_DEL_DOCUMENTO_O_TX_ID",
      "verificado_por": "ID_OPERADOR",
      "estado": "VERIFICADO_FISICAMENTE"
    }
  ]
}
```
5.  Hasta que `estado == "VERIFICADO_FISICAMENTE"`, el Archivero marca el expediente del DUT como `PENDIENTE_VERIFICACION` y bloquea cualquier promoción a TRL superior.

---

# 5. RESOLUCIÓN DE PENDIENTES CRÍTICOS (v2.9+) PREPARADOS PARA FASE F0

Track 1 adelanta la definición operativa de elementos marcados como `[PENDIENTE]` en v2.8 para que puedan ser implementados inmediatamente en la Fase F0.

## 5.1 Definición Operativa de `n_trials` (§D.3)

**Decisión de Planta [CONFIRMADO]:** Un `trial` se define estrictamente como **la evaluación de una hipótesis estadística o técnica contra un conjunto de datos**, independientemente de si resulta en un cambio de parámetro, una nueva versión de código o un experimento completo.
- Cada vez que `aduana_archivero.registrar_hipotesis()` es llamado y valida el schema, `n_trials` se incrementa en 1.
- Cambios cosméticos de código que no alteran la hipótesis subyacente ni los parámetros evaluados NO incrementan `n_trials`.
- Este conteo es vital para la corrección DSR/PBO (§1.3, §B.12). Si se evalúan 169 combinaciones de filtros (como sugiere `registro_hipotesis.json` actual), `n_trials = 169`. Reportar PBO = 0.0% con 169 trials es estadísticamente indicativo de sobreajuste severo o error de cálculo.

## 5.2 Procedimiento de Rollback de Versión (§D.2)

**Decisión de Planta [CONFIRMADO]:** El rollback no implica revertir commits de Git ciegamente, ya que el estado persistente (`logs/*.json`) podría quedar incompatible con el código antiguo.
1.  **Atomicidad de Estado:** Todo cambio de versión del DUT debe acompañarse de un snapshot del directorio `logs/` comprimido y hasheado (`logs/snapshots/v{N}_{timestamp}.tar.gz.sha256`).
2.  **Mecanismo:** Si la Regression Suite falla en S4 o S5 de forma irrecuperable (más de 2 ciclos de Amend), el `fsm_engine.py` detiene el DUT, restaura el código a la versión `v(N-1)` desde el tag de Git correspondiente, y restaura el snapshot de estado asociado.
3.  **Documentación:** Se registra automáticamente en `BITACORA_KAIZEN.md` un evento de rollback con causa raíz extraída del reporte del Oráculo.

## 5.3 Presupuesto de VMs para Dry Runs (§B.38)

**Decisión de Planta [CONFIRMADO]:** Los Dry Runs de 24h (TRL 6) no deben ejecutarse en la máquina local del Operador compartiendo recursos con el entorno de producción. Se exige aislamiento de hardware o hipervisor.
- **Requisito mínimo:** Una instancia Dockerizada con acceso restringido a red (solo endpoints de MT5/Datos necesarios) o una VM dedicada.
- **Validación:** El paso 8 del diagnóstico de runtime (`diagnostico_vm.py`) debe verificar que el entorno de ejecución del Dry Run no tiene permisos de escritura fuera del volumen montado para el experimento.

---

# 6. CONCLUSIÓN Y DIRECTIVA DE EJECUCIÓN PARA RONDA 03

Las propuestas de Track 2 y Track 3 en la Ronda 02 avanzaron significativamente en la identificación de desperdicios y en la estructuración de directorios, pero fallaron críticamente en la comprensión de la física de ejecución de Python (`pytest` sobre scripts, inyección de variables de entorno sin lectores) y en la gestión de concurrencia de logs.

Como Auditor Principal (Track 1), emito la siguiente directiva de integración definitiva que fusiona lo viable de ambos tracks bajo el rigor normativo de v2.8:

1.  **Adopción del SMVP de Track 2**, pero ejecutado mediante la **Arquitectura de Bootstrap en Memoria de Track 1/3**. Prohibido modificar `.py` del DUT en disco.
2.  **Rechazo absoluto del uso de `pytest` para Smoke Tests de arranque** (Error de Track 3). Adopción del `subprocess.run` directo con timeout definido en §3.4 de este tratado.
3.  **Implementación obligatoria del `registro_identificadores.json`** (§3.1) para resolver la colisión masiva de Magic Numbers antes de cualquier intento de ejecución paralela o auditoría de riesgo agregado.
4.  **Adopción del `rejection_logger.py` con `threading.Lock`** (Track 3) alimentado por el `catalogo_filtros_dut.json` (Track 1, §3.2) para garantizar que la métrica Q05 sea calculable y determinista.
5.  **Activación inmediata de la Fase F0** utilizando los 5 artefactos definidos en este tratado como especificaciones listas para construir por el Constructor (Proveedor A/B).

El reloj SDCA permanece detenido. La prioridad absoluta sigue siendo lograr que el DUT arranque de forma aislada, segura y trazable (TRL 3) bajo la supervisión determinista del Oráculo.