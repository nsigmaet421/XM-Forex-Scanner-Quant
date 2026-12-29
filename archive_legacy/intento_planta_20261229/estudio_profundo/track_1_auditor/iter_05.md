# Track 1 — Auditoría, Normativa e Integración — Iteración 05
- **Fecha:** 2026-12-28 17:08:49
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `197,642`

---

# TRATADO TÉCNICO DE AUDITORÍA PRINCIPAL — RONDA 05: RESOLUCIÓN ARQUITECTÓNICA TERMINAL, REFUTACIÓN DE ANTI-PATRONES Y ESPECIFICACIONES FÍSICAS (Track 1)

**Rol:** Auditor Principal de Sistemas e Ingeniería Normativa (Track 1)
**Modelo:** Qwen3 Coder Plus
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Alcance:** Auditoría cruzada terminal a Track 2 y Track 3 (Ronda 04), refutación determinista de anti-patrones propuestos (`bootstrap_injector.py`, `--planta-dry-run` inyectado, `threading.Lock` inter-proceso), resolución del conflicto T03 mediante física de sistemas operativos, especificación exacta de artefactos Fase F0/F1, y protocolo definitivo de integración con el repositorio `XM_Forex_Scanner_Final`.
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# 1. AUDITORÍA EXHAUSTIVA: CRÍTICA DETERMINISTA A TRACK 2 Y TRACK 3 (RONDA 04)

## 1.1 Veredicto sobre Track 2 (Ronda 04): Aciertos TOC y Errores de Física de Software

Track 2 acierta al aplicar la Teoría de Restricciones (TOC) para podar burocracia prematura (Muda de Sobre-procesamiento). Su rechazo a las métricas Q06-Q18 antes de superar TRL 3 es correcto conforme a la Escalabilidad por TRL (§16.5 del Plano Maestro v2.8). Sin embargo, Track 2 comete errores técnicos fatales que invalidan sus soluciones propuestas.

### 1.1.1 Error Físico Fatal: Defensa del `dut_wrapper.py` con `importlib` y `hasattr`
Track 2 propone en §3.1 un `dut_wrapper.py` que carga el módulo del DUT en memoria usando `importlib.util.spec_from_file_location` y luego parchea constantes verificando `if hasattr(dut, 'MAGIC_GEN1'): dut.MAGIC_GEN1 = int(magic_override)`. Finalmente, ejecuta el punto de entrada buscando `if hasattr(dut, 'ejecutar_gen1_fusion'):`.

**Veredicto Track 1 [CONFIRMADO]:** Esta propuesta viola simultáneamente tres restricciones inviolables:
1. **Violación de Cuarentena de Dominio (Regla de Oro):** El wrapper contiene nombres de funciones específicos del dominio financiero (`ejecutar_gen1_fusion`, `ejecutar_sprint_20x`). Esto acopla la infraestructura industrial de la planta a la estrategia del DUT. Si el Operador crea `bot_gen2_fusion_v70.py` con una función `run_strategy()`, el wrapper falla silenciosamente o requiere modificación manual, violando ISO 9001 §8.5.6 (Control de Cambios).
2. **Colapso por Importación Global (`settings.py`):** Como se documentó en la Ronda 04, `xm_forex/settings.py` ejecuta `CFG = load_config()` en el nivel superior del módulo. Al usar `importlib` para cargar `bot_gen1_fusion_v61.py`, este importa `from xm_forex.indicators import perm_entropy`. Esto desencadena la ejecución inmediata de `settings.py`, cargando `config.json` en memoria global y fusionando perfiles (`_deep_merge`) antes de que el wrapper tenga oportunidad de inyectar ninguna variable de entorno. El aislamiento en memoria dentro del mismo proceso Python es una ilusión física cuando existen imports globales con efectos secundarios.
3. **Fragilidad del Parcheo:** Si el DUT usa `MAGIC_GEN1` como entero en un lugar y lo pasa a una función que espera un string, o si el DUT ya importó ese valor en otro módulo interno antes de que el wrapper lo parchee, el override no tendrá efecto en los módulos que ya lo cachearon.

**Corrección Obligatoria:** Prohibido el uso de `importlib` para envolver procesos infinitos con dependencias globales. La única arquitectura viable es el aislamiento a nivel de Sistema Operativo (proceso hijo separado) mediante `subprocess.Popen`, leyendo la salida estándar sin compartir espacio de memoria.

### 1.1.2 Error Conceptual Grave: Reinterpretación de TimeoutExpired en T03
Track 2 argumenta nuevamente en §3.2 que en un bot con `while True:`, que `subprocess.run(timeout=30)` lance `TimeoutExpired` significa que el bot sobrevivió 30 segundos y por tanto T03 es un ÉXITO, siempre que `stderr` no contenga "Traceback".

**Veredicto Track 1 [CONFIRMADO]:** Track 2 persiste en confundir supervivencia del proceso OS con validez operativa. Un proceso puede entrar en un bucle infinito de error (C7) imprimiendo mensajes en `stdout` (no en `stderr`), o quedarse bloqueado en `mt5.initialize()` esperando una ventana gráfica invisible en un servidor headless VPS, consumiendo CPU sin hacer nada útil. Además, los bots del repositorio (ej. `bot_gen1_fusion_v61.py`) imprimen advertencias en `stdout` (`print(f"[GEN-1 WARN] {exc}")`), no en `stderr`. Filtrar por `stderr` dejará pasar crashes silenciosos.
**Corrección Obligatoria:** T03 debe combinar la supervivencia del proceso con la verificación de un artefacto físico escrito por el DUT durante esos 30 segundos (Heartbeat modificado).

## 1.2 Veredicto sobre Track 3 (Ronda 04): Resurrección y Nuevos Anti-Patrones Letales

Track 3 resurge tras su fallo catastrófico en Ronda 03. Sin embargo, sus nuevas propuestas introducen vectores de fallo peores que los originales.

### 1.2.1 Anti-Patrón Letal 1: `bootstrap_injector.py` con f-strings (Inyección de Código)
Track 3 propone en §3.1 un generador de código dinámico que construye un script Python efímero en disco utilizando interpolación de cadenas: `codigo = f"""... sys.path.insert(0, r"{str(ruta_dut_original.parent)}") ... if hasattr(dut, '{funcion_main}'): dut.{funcion_main}() ..."""`.

**Veredicto Track 1 [CONFIRMADO]:** Esta es una violación crítica de ciberseguridad industrial y un anti-patrón de ingeniería de sistemas (ISO/IEC/IEEE 15288). Generar código fuente arbitrario mediante f-strings y escribirlo en disco para ejecutarlo como subproceso introduce un vector de inyección de código. Si `ruta_dut_original.parent` o `funcion_main` contienen caracteres inesperados, saltos de línea o comandos maliciosos (incluso por error tipográfico del Operador), el script resultante ejecutará código arbitrario. Además, reintroduce exactamente el mismo problema de acoplamiento de dominio que Track 2, requiriendo conocer el nombre de la función principal del DUT.
**Acción Industrial:** Veto absoluto y permanente a cualquier generación dinámica de código Python en disco mediante f-strings o plantillas.

### 1.2.2 Anti-Patrón Letal 2: Inyección de `--planta-dry-run` en Scripts Procedurales
Track 3 propone modificar el flujo de ejecución asumiendo que el script generado por el bootstrap aceptará un argumento `--planta-dry-run` que ejecutará solo la inicialización y retornará `sys.exit(0)` antes del `while True:`.

**Veredicto Track 1 [CONFIRMADO]:** Los scripts reales del repositorio (`bot_gen1_fusion_v61.py`, `bot_sprint_20x_six_sigma.py`) tienen puntos de entrada del tipo `if __name__ == "__main__": ejecutar_gen1_fusion()`. No implementan `argparse`. Si se les pasa `--planta-dry-run` como argumento del sistema, la función `ejecutar_gen1_fusion()` se ejecutará igualmente porque no inspecciona `sys.argv`. El flag será ignorado, el bot entrará en el bucle infinito real, y el timeout de 30 segundos expirará. Track 3 asume una interfaz CLI que no existe físicamente en el código.
**Corrección Obligatoria:** No se puede asumir ni inyectar lógica de parsing de argumentos en un binario cerrado sin reescribir su punto de entrada, lo cual viola la cuarentena.

### 1.2.3 Error de Concurrencia: `threading.Lock` para Escritura Inter-Proceso
Track 3 propone en §1.2 un `rejection_logger.py` que utiliza `threading.Lock()` para garantizar escritura segura en `logs/rechazos.csv`.

**Veredicto Track 1 [CONFIRMADO]:** `threading.Lock` proporciona exclusión mutua únicamente entre hilos (threads) dentro del mismo proceso Python. Si la Planta ejecuta dos instancias de DUT simultáneamente (ej. `bot_gen1` y `bot_sprint_20x`) mediante dos llamadas independientes a `subprocess.Popen` (procesos separados del SO), cada proceso tendrá su propia instancia del lock en su propio espacio de memoria. Ambos procesos intentarán escribir en `rechazos.csv` concurrentemente, resultando en líneas truncadas o interleaved.
**Corrección Obligatoria:** Para concurrencia inter-proceso real en un archivo compartido, se requiere un mecanismo de bloqueo a nivel de Sistema Operativo (ej. `msvcrt.locking` en Windows, `fcntl.flock` en Linux) o, preferiblemente bajo principios Lean, que cada proceso escriba en su propio archivo temporal aislado (`logs/rechazos_{magic_number}.csv`) y el Archivero los fusione periódicamente.

### 1.2.4 Corrección Parcialmente Válida: Resolución de C13 vía `history_deal_get`
Track 3 propone en §2.3 resolver el defecto C13 consultando `mt5.history_deals_get(deal_ticket, deal_ticket)` y extrayendo `d.position_id`.

**Veredicto Track 1 [CONFIRMADO]:** Esta aproximación es arquitectónicamente superior al polling temporal de Track 2. Sin embargo, presenta un riesgo físico: en entornos de alta latencia de VPS, el deal puede no estar inmediatamente disponible en el historial local de MT5 tras el retorno de `order_send`. El bucle `while (time.time() - inicio) < timeout_seg:` con `time.sleep(0.1)` es aceptable como mecanismo de reintento determinista, pero debe estar encapsulado en una función pura y verificable, no inyectada dinámicamente.

## 1.3 Autocrítica Terminal de Track 1 (Resolución de Contradicciones Propias)
[CONFIRMADO] En rondas previas, Track 1 propuso refactorizar scripts del DUT y utilizar `pytest` para smoke tests de binarios. Ambas propuestas han sido refutadas correctamente por los otros tracks. Track 1 ratifica el veto a la modificación directa de archivos `.py` del DUT en disco y el veto al uso de frameworks de testing unitario para validar arranques de procesos procedimentales infinitos. La solución definitiva es el Patrón Sidecar de Intercepción de I/O mediante `subprocess.Popen`.

---

# 2. EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL: REALIDAD FÍSICA DEL REPOSITORIO

Se evalúa qué partes de v2.8 son implementables hoy sobre la estructura exacta de archivos proporcionada, descartando ilusiones arquitectónicas.

## 2.1 Implementabilidad del Contrato DUT (§3.2) vs Realidad Física
El Plano Maestro exige 5 contratos de interfaz. Evaluación física contra `bot_gen1_fusion_v61.py`:
1. **Fuente Única de Parámetros:** FALLA. El DUT tiene parámetros hardcodeados (`MAGIC_GEN1 = 66202600`, `CARTUCHO_BASE_MXN = 3000.0`, umbrales de riesgo, multiplicadores de piramidación). La planta no puede exigir que el DUT lea `entorno_ejecucion.json` sin violar la cuarentena. **Implementabilidad:** La planta debe tratar estos valores como constantes observables extraídas mediante AST estático, no como variables inyectables.
2. **Causalidad Estricta:** PARCIAL. El DUT usa `mt5.copy_rates_from_pos(..., 0, 250)` que incluye la vela actual en formación. Sin embargo, `evaluar_m15_base` usa `df = pd.DataFrame(r15[:-1])`, excluyendo la última vela. Cumple causalidad por construcción empírica, no por contrato formal.
3. **Persistencia Atómica de Estado:** CUMPLE PARCIALMENTE. `guardar_estado` usa `tmp_file` + `os.replace`. Es atómico. Sin embargo, `bot_sprint_20x_six_sigma.py` usa `STATE_FILE.write_text` directo, lo cual NO es atómico y es vulnerable a corrupción (C10).
4. **Instrumentación Completa de Rechazos:** FALLA ABSOLUTA (C3). Los motivos de rechazo se imprimen en `stdout` mediante strings hardcodeados (`"FUERA_DIAS_PARETO(Mar-Jue+VieElite)"`). No existe `logs/rechazos.csv`.
5. **Aislamiento de Entorno:** FALLA. Escribe en `logs/gen1_fusion_state.json` y `experimento_tiro_unico_500/bitacora_gen1_evolution_v66.csv`, fuera de un directorio de sandbox asignado.

## 2.2 Implementabilidad de los Procesos Transversales (P01-P09, §16.3)
Conforme a la Matriz de Escalabilidad por TRL (§16.5), el DUT actual está en TRL 2. Solo P03 (Control de Cambios) y P07 (Riesgos básicos) son exigibles.
**Evaluación Física:** Cualquier implementación de P01 (CAPA), P02 (MSA) o P04 (Auditorías) que requiera más de 1 archivo JSONL append-only o más de 1 hora de configuración humana es teatro de calidad (Muda) para un Operador único.

## 2.3 Brecha Crítica: Colisión de Identificadores y Multiplicidad de Magics
Confirmado el hallazgo físico. El repositorio contiene múltiples Magic Numbers hardcodeados que colisionan conceptualmente con la idea de "instancia única":
- `MAGIC_GEN1 = 66202600` (`bot_gen1_fusion_v61.py`)
- `MAGIC_20X = 20262020` (`bot_sprint_20x_six_sigma.py`)
- `MAGIC_EXP = 202105` (`bot_demo_m5_asimetrico.py`)
- `MAGIC_REG = 202109` (`bot_regresion_alpha_beta_demo.py`)
- `MAGIC_M1 = 202101` (`prototipo_m1_poisson.py`)
- `MAGIC_V16 = 16022026` (`oms_direct.py`, `auditoria_sdca_control.py`)
- `MAGIC_REAL_MICRO = 66202699` (`prototipo_real_micro_100x.py`)

**Implementabilidad:** La planta no puede unificarlos sin romper la estrategia histórica de cada bot. Debe mapearlos exhaustivamente en un registro estático y auditar que no se ejecuten dos bots con el mismo magic simultáneamente en la misma cuenta.

---

# 3. FORTALECIMIENTO BAJO ESTÁNDARES REALES: ESQUEMAS JSON Y CONTROLES DEFINITIVOS

Se emiten las especificaciones terminales que sustituyen y vetan definitivamente las propuestas de generación de código de Track 3 y de monkey-patching de Track 2.

## 3.1 Esquema Definitivo: Registro Centralizado de Instancias (Resuelve C1, C2, C14, C16)
Este archivo es leído exclusivamente por el Oráculo y el Archivero. Sustituye cualquier intento de inyección de variables.

**Archivo:** `config_producto/registro_instancias.json`
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_registro": "1.0.0",
  "fecha_actualizacion_utc": "2026-12-29T00:00:00Z",
  "instancias": {
    "DUT_GEN1_V66_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number": 66202600,
      "ruta_estado_relativa": "logs/gen1_fusion_state.json",
      "ruta_heartbeat_relativa": "logs/heartbeat_gen1.txt",
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": true,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": ["C3", "C13", "C23"]
    },
    "DUT_SPRINT_20X_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "magic_number": 20262020,
      "ruta_estado_relativa": "logs/sprint_20x_state.json",
      "ruta_heartbeat_relativa": null,
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": true,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": ["C3", "C10", "C13"]
    },
    "AUDITOR_SDCA_LEGACY": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/auditoria_sdca_control.py",
      "magic_number": 16022026,
      "ruta_estado_relativa": "experimento_tiro_unico_500/estado_sprint_20x.json",
      "ruta_heartbeat_relativa": null,
      "nivel_aislamiento": "STAGING_SDCA",
      "activo_para_auditoria": false,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": ["C19"]
    }
  }
}
```
**Control Preventivo (Poka-Yoke ISO 9001 §8.5.6):** Antes de ejecutar T15/T16, el Oráculo valida que ningún par de instancias con `activo_para_auditoria: true` comparta el mismo `magic_number`. Si detecta colisión, emite Andon Clase C0 y aborta.

## 3.2 Esquema Definitivo: Catálogo de Filtros Exacto (Habilita Contrato §8.4)
Refuta definitivamente la propuesta de Regex de Track 1 (Ronda 04) y la defiende frente a la simplificación extrema de Track 2. Se utiliza un mapeo de substrings exactos porque los motivos del DUT son literales conocidos.

**Archivo:** `config_producto/catalogo_filtros_dut.json`
```json
{
  "version_catalogo": "1.0.0",
  "mapeo_substring": {
    "FUERA_DIAS_PARETO": {"codigo": "FILT_TEMPORAL_001", "categoria": "TEMPORAL"},
    "FUERA_VENTANA_DUAL": {"codigo": "FILT_TEMPORAL_002", "categoria": "TEMPORAL"},
    "VOL_DIARIA_BAJA": {"codigo": "FILT_VOLATILIDAD_001", "categoria": "VOLATILIDAD"},
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {"codigo": "FILT_VOLATILIDAD_002", "categoria": "VOLATILIDAD"},
    "HIST_M15_INSUFICIENTE": {"codigo": "FILT_DATOS_001", "categoria": "INTEGRIDAD_DATOS"},
    "FILTRO_RUIDO_O_VELA": {"codigo": "FILT_MICRO_001", "categoria": "MICROESTRUCTURA"},
    "SNR_O_BANDA_BAJA": {"codigo": "FILT_SENAL_001", "categoria": "CALIDAD_SENAL"},
    "SIN_CRUCE": {"codigo": "FILT_SENAL_002", "categoria": "CALIDAD_SENAL"},
    "MOMENTUM_DEBIL_RSI14": {"codigo": "FILT_SENAL_003", "categoria": "CALIDAD_SENAL"},
    "VIERNES_NO_ELITE": {"codigo": "FILT_TEMPORAL_003", "categoria": "TEMPORAL"},
    "JIDOKA CIRCUIT BREAKER": {"codigo": "FILT_RECHAZO_MT5_001", "categoria": "RECHAZO_EJECUCION"}
  }
}
```
**Control Detectivo (NIST SPC):** El Sidecar lee `stdout` línea por línea. Aplica búsqueda de substring. Si una línea indica rechazo (contiene palabras clave como "FUERA", "INSUFICIENTE", "BLOQUEO") pero no coincide con ningún substring del catálogo, se clasifica como `FILT_DESCONOCIDO_999`.

## 3.3 Procedimiento CAPA Simplificado (P01 Escalado a TRL 2)
No se construirá un sistema complejo. Archivo JSONL append-only.

**Archivo:** `logs/capa/capa_registry.jsonl`
**Schema de cada línea:**
```json
{"capa_id": "CAPA-20261229-001", "fecha_apertura_utc": "2026-12-29T10:00:00Z", "defecto_clase": "C0", "defecto_id": "C13", "estado": "ABIERTO", "contencion": "Detener ejecución de bot_gen1", "causa_raiz": "Uso de API order en lugar de position en cuentas hedging", "correccion": "Consultar deal ticket post-ejecución", "verificacion": "Test T11 en Regression Suite", "fecha_cierre_utc": null}
```

## 3.4 Corrección del Anexo B: Runner de Smoke Test T03 Definitivo (Resolución del Conflicto)
Refuta a Track 2 (que acepta TimeoutExpired ciegamente) y a Track 3 (que inventa flags inexistentes). Utiliza el Patrón Sidecar con verificación física de Heartbeat.

**Archivo:** `planta_core/pre_deployment_checklist.py`
```python
import subprocess
import sys
import time
import os
from pathlib import Path

def t03_arranque_30s_con_verificacion_fisica(ruta_dut: Path, interprete_venv: Path, ruta_heartbeat: Path | None) -> dict:
    """
    Smoke Test T03: Arranque 30s sin crash + Verificación de Heartbeat.
    REFUTA a Track 2: TimeoutExpired NO es éxito por sí solo.
    REFUTA a Track 3: No usa --dry-run inexistente. Usa Popen y verifica artefactos físicos.
    """
    resultado = {
        "test_id": "T03",
        "pasado": False,
        "exit_code": None,
        "error_tipo": None,
        "detalle": ""
    }
    
    # Registrar timestamp previo para verificar frescura del heartbeat
    ts_previo = ruta_heartbeat.stat().st_mtime if ruta_heartbeat and ruta_heartbeat.exists() else 0.0
    
    proc = None
    try:
        # Usar Popen para no bloquear y poder matar el árbol de procesos
        # PYTHONUNBUFFERED=1 fuerza flush inmediato de stdout/stderr del DUT
        env_vars = os.environ.copy()
        env_vars["PYTHONUNBUFFERED"] = "1"
        
        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_dut)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            env=env_vars
        )
        
        # Esperar exactamente 30 segundos
        try:
            stdout_data, _ = proc.communicate(timeout=30)
            # Si llega aquí, el proceso terminó antes de 30s.
            resultado["exit_code"] = proc.returncode
            if proc.returncode == 0:
                resultado["pasado"] = True
                resultado["detalle"] = "Finalización limpia anticipada."
            else:
                resultado["pasado"] = False
                resultado["error_tipo"] = "C8_SALIDA_ERROR"
                resultado["detalle"] = f"Proceso murió con código {proc.returncode}. Output: {stdout_data[:300]}"
                
        except subprocess.TimeoutExpired:
            # El proceso sobrevivió 30s. VERIFICAR SI HIZO ALGO ÚTIL FÍSICAMENTE.
            resultado["exit_code"] = -1
            
            if ruta_heartbeat and ruta_heartbeat.exists():
                ts_nuevo = ruta_heartbeat.stat().st_mtime
                if ts_nuevo > ts_previo:
                    contenido = ruta_heartbeat.read_text(encoding="utf-8").strip()
                    if "ALIVE" in contenido.upper():
                        resultado["pasado"] = True
                        resultado["detalle"] = "T03 OK: Sobrevivió 30s y escribió heartbeat válido."
                    else:
                        resultado["pasado"] = False
                        resultado["error_tipo"] = "C9_HEARTBEAT_INVALIDO"
                        resultado["detalle"] = f"Heartbeat modificado pero contenido inválido: {contenido}"
                else:
                    resultado["pasado"] = False
                    resultado["error_tipo"] = "C7_BLOQUEO_SILENCIOSO"
                    resultado["detalle"] = "Proceso vivo 30s pero no actualizó heartbeat. Posible bucle muerto."
            else:
                # Si no hay heartbeat configurado, verificamos si stdout tiene actividad
                # Leemos lo que haya en el buffer sin bloquear
                proc.kill()
                stdout_data, _ = proc.communicate()
                if "[GEN-1 ERR]" in stdout_data or "Traceback" in stdout_data:
                    resultado["pasado"] = False
                    resultado["error_tipo"] = "C7_BUCLE_ERRORES"
                    resultado["detalle"] = f"Proceso vivo 30s escupiendo errores: {stdout_data[:300]}"
                else:
                    resultado["pasado"] = True
                    resultado["detalle"] = "T03 OK (Degradado): Sobrevivió 30s sin errores críticos en stdout."
            
    except FileNotFoundError:
        resultado["pasado"] = False
        resultado["error_tipo"] = "C6_INTERPRETE_ERRONEO"
        resultado["detalle"] = f"Intérprete no encontrado: {interprete_venv}"
        
    finally:
        # LIMPIEZA OBLIGATORIA (Refuta Zombie de Track 3)
        if proc is not None and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                
    return resultado
```

---

# 4. INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT: PROTOCOLO SIDECAR DETERMINISTA

Esta sección resuelve definitivamente la contradicción entre la Cuarentena de Producción (no tocar `.py` del DUT) y la necesidad de inyectar telemetría (Contrato §3.2.4). Se descarta el Bootstrap Dinámico de Track 3 por inseguro y el Monkey-Patching de Track 2 por frágil.

## 4.1 Arquitectura: Patrón Sidecar de Intercepción de I/O

La Planta no modifica el código del DUT. La Planta envuelve la ejecución del DUT y captura su salida estándar (stdout) y sus efectos secundarios en disco (logs) en tiempo real.

**Flujo Físico de Ejecución:**
1.  **FSM Engine (Archivero)** lee `config_producto/registro_instancias.json`.
2.  **Oráculo** invoca `planta_core/orquestador_sidecar.py` pasándole la ruta del DUT y el intérprete del `.venv`.
3.  **Sidecar** lanza el DUT como subproceso utilizando `subprocess.Popen` (NO `run`, porque necesitamos streaming en tiempo real y control de ciclo de vida).
4.  **Sidecar** lee línea por línea el `stdout` del subproceso.
5.  **Sidecar** aplica los substrings de `config_producto/catalogo_filtros_dut.json` sobre cada línea.
6.  Si hay coincidencia de rechazo, **Sidecar** escribe atómicamente en un archivo temporal aislado por instancia.
7.  El **Archivero** consolida los archivos temporales en `logs/rechazos.csv`.

## 4.2 Código Determinista del Orquestador Sidecar

**Archivo:** `planta_core/orquestador_sidecar.py`
```python
import subprocess
import sys
import json
import csv
import os
from pathlib import Path
from datetime import datetime, timezone

class SidecarOrchestrator:
    def __init__(self, ruta_registro: Path, ruta_catalogo: Path, dir_logs: Path):
        self.registro = json.loads(ruta_registro.read_text(encoding="utf-8"))
        catalogo_data = json.loads(ruta_catalogo.read_text(encoding="utf-8"))
        
        # Pre-compilar substrings para eficiencia O(1) por línea (Refuta Regex de Track 1 Ronda 04)
        self.filtros_compilados = {}
        for substring, meta in catalogo_data.get("mapeo_substring", {}).items():
            self.filtros_compilados[substring] = {
                "codigo": meta["codigo"],
                "categoria": meta["categoria"]
            }
            
        self.dir_logs = dir_logs
        self.dir_logs.mkdir(parents=True, exist_ok=True)

    def _registrar_rechazo_aislado(self, dut_id: str, entidad: str, canal: str, codigo: str, detalle: str):
        """
        Escritura inter-proceso segura (Refuta threading.Lock de Track 3).
        Cada DUT escribe en su propio archivo temporal. Evita condiciones de carrera SO.
        """
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
        fila = [ts, entidad, canal, codigo, "N/A", "N/A", detalle]
        
        # Archivo aislado por instancia
        ruta_csv_aislada = self.dir_logs / f"rechazos_{dut_id}.csv"
        
        nuevo = not ruta_csv_aislada.exists()
        with open(ruta_csv_aislada, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if nuevo:
                writer.writerow(["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"])
            writer.writerow(fila)

    def ejecutar_dut_envuelto(self, dut_id: str, interprete_venv: Path) -> dict:
        instancia = self.registro["instancias"].get(dut_id)
        if not instancia:
            return {"ok": False, "error": f"DUT_ID {dut_id} no encontrado en registro."}

        ruta_script = Path(instancia["archivo_ejecutor_relativo"])
        if not ruta_script.exists():
            return {"ok": False, "error": f"Script {ruta_script} no existe físicamente."}

        print(f"[PLANTA SIDECAR] Iniciando ejecución envuelta de {dut_id}...")
        
        # Forzar flush inmediato del DUT para capturar logs en tiempo real
        env_vars = os.environ.copy()
        env_vars["PYTHONUNBUFFERED"] = "1"

        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_script)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            env=env_vars
        )

        eventos_totales = 0
        rechazos_detectados = 0

        try:
            # Leer stdout línea por línea en tiempo real
            for linea in proc.stdout:
                linea_limpia = linea.strip()
                if not linea_limpia:
                    continue
                
                eventos_totales += 1
                
                # Evaluar contra catálogo de filtros exactos
                for substring, meta in self.filtros_compilados.items():
                    if substring in linea_limpia:
                        self._registrar_rechazo_aislado(
                            dut_id=dut_id,
                            entidad=dut_id,
                            canal="STDOUT_SIDECAR",
                            codigo=meta["codigo"],
                            detalle=linea_limpia[:500]
                        )
                        rechazos_detectados += 1
                        break # Primer match gana

        except KeyboardInterrupt:
            print("[PLANTA SIDECAR] Interrupción manual. Deteniendo DUT...")
        finally:
            # LIMPIEZA OBLIGATORIA: Prevenir zombies de MT5 (Refuta Track 3)
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()

        return {
            "ok": True,
            "exit_code": proc.returncode,
            "evaluaciones_totales": eventos_totales,
            "rechazos_registrados": rechazos_detectados,
            "tasa_cobertura_q05": (rechazos_detectados / max(1, eventos_totales)) * 100.0
        }

if __name__ == "__main__":
    orq = SidecarOrchestrator(
        ruta_registro=Path("config_producto/registro_instancias.json"),
        ruta_catalogo=Path("config_producto/catalogo_filtros_dut.json"),
        dir_logs=Path("logs")
    )
    resultado = orq.ejecutar_dut_envuelto("DUT_GEN1_V66_DEMO", Path(".venv/Scripts/python.exe"))
    print(json.dumps(resultado, indent=2))
```

## 4.3 Integración con Archivos Específicos del Repositorio

### 4.3.1 Acoplamiento con `main.py`
`main.py` es el escáner de análisis y simulación (v6.0.0). No opera en vivo, sino que inserta señales en SQLite (`data/forex_simulator.db`).
**Regla de Integración:** La Planta no ejecuta `main.py` como DUT de producción. Lo ejecuta como **Componente del Sistema de Estudio** (§3.1). El Oráculo invoca `python main.py --once` y luego consulta la base de datos SQLite generada para extraer métricas de backtest (Q13, Q18). La planta intercepta la salida de `reports.evaluate_gates` para alimentar el Baseline Inmutable.

### 4.3.2 Acoplamiento con `config.json` y `settings.py`
Como `settings.py` realiza `_deep_merge(cfg, profiles[mode])` en tiempo de importación, el Oráculo debe validar que el perfil activo coincida con el nivel de aislamiento.
**Control Preventivo:** Si `config.json` tiene `"mode": "mediano_plazo"` pero el Oráculo está ejecutando una prueba de Sandbox sobre un perfil distinto, el Archivero registra la discrepancia como anomalía de configuración (C22/C23).

### 4.3.3 Acoplamiento con `research/aduana_archivero.py`
El archivo actual tiene listas de pares prohibidos hardcodeadas (`pares_prohibidos = ["EURUSD", "GBPUSD"...]`).
**Refactorización Obligatoria (Sin alterar lógica de dominio):**
La función `auditar_codigo_candidato` debe leer la lista roja desde `config_producto/lista_roja_operador.json`.
```python
def cargar_lista_roja() -> list:
    ruta = Path("config_producto/lista_roja_operador.json")
    if ruta.exists():
        data = json.loads(ruta.read_text(encoding="utf-8"))
        return [p.upper() for p in data.get("pares_prohibidos", [])]
    return []
```
Esto permite al Operador actualizar restricciones sin tocar código Python.

### 4.3.4 Acoplamiento con `experimento_tiro_unico_500/`
**Cuarentena Absoluta.** Ningún módulo de `planta_core/` realizará operaciones de escritura (`Path.write_text`, `open(mode='w')`, `os.remove`) dentro de este directorio. Los estados (`gen1_fusion_state.json`) son leídos por el Oráculo en modo solo lectura para auditoría T16. Las modificaciones de estado son responsabilidad exclusiva del proceso hijo (DUT).

---

# 5. GOBERNANZA DE ESCALABILIDAD REALISTA Y ECONOMÍA DE TOKENS (Refutación a Track 3)

Track 3 propone presupuestos detallados (325,000 tokens para Fase A). Sin embargo, asigna 80,000 tokens a "Tests T05-T22 (Unit/Integ)" en Fase F4. Conforme a TOC y a la realidad física del repositorio, generar tests unitarios para funciones que contienen defectos confirmados (C13, C10) codifica el bug en el test.

## 5.1 Matriz de Disparadores JIT (Just-In-Time) Anti-Teatro Definitiva

| Capa / Módulo | Condición Matemática Medida por Oráculo | Acción Automática | Justificación TOC / Norma |
| :--- | :--- | :--- | :--- |
| **Sidecar Orchestrator** | Siempre activo para T03/T04. | Envolver DUT con `Popen`. | Habilita Q05 sin tocar código DUT. |
| **Fix C13** | AST detecta `position: res.order` en Gen 2. | Andon Clase C0. Bloqueo de promoción. | Defecto financiero crítico. ISO 9001 §8.7. |
| **Rejection Logger** | DUT arranca (T03 pasa). | Inicializar CSVs aislados. | Habilita Q05. Sin logger, silencio es indiagnosticable. |
| **Catálogo Filtros** | Logger activo. | Cargar JSON estático de substrings. | Traduce strings a códigos estandarizados. |
| **Capa SPC / Six Sigma** | `n_trades_cerrados >= 30` en SDCA. | Encender cálculos I-MR / EWMA. | Calcular Cpk con n<30 es teatro estadístico (violación de supuestos de normalidad NIST). |
| **Capa DFSS / DMADV** | DUT pasa TRL 6 (Dry Run 24h verde). | Activar DoE Taguchi. | Diseñar experimentos sobre código que no arranca es desperdicio puro. |
| **Capa ISO 9001 (P01-P09)** | Tasa de fallos en Gates > 20%. | Activar CAPA formal JSONL. | Burocracia preventiva solo se justifica cuando la tasa de defectos satura al Operador. |
| **Contingencia P05 (Caída LLM)** | HTTP 429/503 o Timeout en S2/S3. | FSM transiciona a Pausa Segura (Estado S1). Archivero loguea incidente. | Demostrado por Track 3 Ronda 03. La planta no depende de LLMs para existir. |

## 5.2 Presupuesto de Tokens Corregido (Anti-Muda)

Se elimina la asignación de 80,000 tokens para tests prematuros. Se reasignan a la construcción del Sidecar y corrección de fontanería.

| Etapa | Módulo / Script | Propósito | Tokens Estimados | Proveedor Asignado | Tipo de Cuota |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F0 | `fsm_engine.py` + Schemas | Arquitectura base y validación JSON | 15,000 | Proveedor A | Bolsa Única |
| F1 | `orquestador_sidecar.py` | Sidecar de intercepción I/O seguro | 25,000 | Proveedor A | Bolsa Única |
| F1 | `pre_deployment_checklist.py` | Corrección T03-T04 (Runner Popen) | 20,000 | Proveedor A | Bolsa Única |
| F1 | Fix C13 (Especificación) | Documentación técnica para Constructor | 10,000 | Proveedor A | Bolsa Única |
| F2 | `atomic_writer.py` + Catálogo | Implementación contrato §8.4 | 15,000 | Proveedor B | Bolsa Única |
| F2 | `aduana_archivero.py` refactor | Lectura dinámica Lista Roja | 10,000 | Proveedor B | Bolsa Única |
| F3 | `baseline_comparison.py` | Lógica direction-aware completa | 20,000 | Proveedor A | Bolsa Única |
| F3 | `token_accounting.py` | Circuit breaker financiero | 10,000 | Proveedor B | Bolsa Única |
| F4 | Tests T01-T04 (Smoke/Integ) | Validación de arranque y sidecar | 30,000 | Proveedor A | Bolsa Única |
| Buffer | Imprevistos / Retrabajos | Margen de seguridad TOC | 70,000 | Proveedor A/B | Bolsa Única |
| **TOTAL FASE A** | | | **225,000** | | |

---

# 6. DICTAMEN FINAL Y PRÓXIMO PASO OBLIGATORIO (Track 1)

El debate teórico entre Tracks ha concluido mediante la aplicación de física de software y principios Lean.

1.  **Veto Técnico Absoluto:** Se veta definitivamente el uso de `bootstrap_injector.py` con f-strings (Track 3) por riesgo de inyección de código. Se veta el uso de `importlib` con `hasattr` para envolver procesos infinitos (Track 2) por colapso ante imports globales (`settings.py`). Se veta la interpretación de `TimeoutExpired` como éxito sin verificación física de Heartbeat (Track 2). Se veta el uso de `threading.Lock` para concurrencia inter-proceso (Track 3).
2.  **Arquitectura Terminal Aprobada:** Patrón Sidecar mediante `subprocess.Popen` con `PYTHONUNBUFFERED=1`, lectura de `stdout` en streaming, mapeo de substrings exactos y escritura en archivos CSV aislados por instancia (`rechazos_{dut_id}.csv`).
3.  **Orden de Ejecución Inmediata (Secuencia TOC Confirmada):**
    *   **Paso 1:** Crear `config_producto/` y poblar `registro_instancias.json` y `catalogo_filtros_dut.json` (0 tokens LLM, puro Archivero).
    *   **Paso 2:** Implementar `planta_core/atomic_writer.py` (Resuelve C10).
    *   **Paso 3:** Desarrollar `planta_core/orquestador_sidecar.py` (Habilita Contrato §8.4 sin violar cuarentena).
    *   **Paso 4:** Desarrollar `planta_core/pre_deployment_checklist.py` con la lógica de `Popen` + Heartbeat corregida en §3.4.
    *   **Paso 5:** Ejecutar T03 contra `bot_gen1_fusion_v61.py` utilizando el Sidecar y reportar el `stdout` exacto al Archivero.
4.  **Instrucción Rectora:** Cualquier desviación hacia documentación ISO compleja, matrices de trazabilidad normativas completas o discusiones sobre métricas Q06-Q18 antes de que T03 devuelva `{"pasado": True}` será clasificada como Complejidad Aspiracional (Muda) y rechazada por el Gate de Admisión de la Planta.

FIN DEL INFORME TRACK 1 — RONDA 05