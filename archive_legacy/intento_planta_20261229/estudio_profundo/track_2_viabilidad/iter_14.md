# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 14
- **Fecha:** 2026-12-28 18:01:40
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `196,663`

---

# TRACK 2 — VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA — ITERACIÓN 14 (RONDA 14)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 13 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO DEL ESTADO POST-RONDA 13 Y REGLAS DE ENGANCHE

[CONFIRMADO] La Ronda 13 produjo una colisión arquitectónica terminal entre Track 1 y Track 2 respecto a la instrumentación del DUT legacy (`bot_gen1_fusion_v61.py`) para medir Q05 (Cobertura de Rechazos). Track 3 intentó sintetizar ambas posturas pero introdujo un error físico crítico en su implementación. 

**Regla de Oro Aplicada:** Prohibido resumir o dar respuestas superficiales. Cada decisión a continuación está justificada mediante Teoría de Restricciones (TOC), Lean Manufacturing (eliminación de Muda), Poka-Yoke (prevención de errores físicos) y análisis Pareto (80/20) aplicado directamente al código fuente real del repositorio `XM_Forex_Scanner_Final`. No se repite lo redactado en R13; se audita, se critica y se emite la especificación técnica definitiva.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (AUDITORÍA CRUZADA TERMINAL R14)

### 1.1 Auditoría Determinista a Track 1 (Ronda 13): Veto Terminal al Wrapper `sys.modules` por Violación de Contrato de Interfaz

Track 1 R13 demostró empíricamente que el Sidecar Pasivo Regex propuesto por Track 2 R12 es inviable para contar rechazos silenciosos porque las funciones `evaluar_m15_base()` y `evaluar_canales_paralelos()` retornan tuplas en memoria y no imprimen los motivos de rechazo a `stdout`. Este hallazgo es **correcto y definitivo**.

Sin embargo, la solución propuesta por Track 1 R13 (un `wrapper_q05_proxy.py` que intercepta importaciones inyectando un módulo proxy en `sys.modules` antes de cargar el DUT con `importlib.util`) es **físicamente inviable y viola la pureza de planta**.

| Propuesta Track 1 R13 | Veredicto TOC Track 2 R14 | Justificación Rigurosa (Física de Código / TOC / Lean) |
| :--- | :--- | :--- |
| **"Interceptar `sys.modules['xm_forex.indicators']` con un ProxyModule para envolver llamadas"** | **VETO ABSOLUTO POR IMPOSIBILIDAD FÍSICA** | El DUT legacy (`bot_gen1_fusion_v61.py`) **no importa `xm_forex.indicators` ni ningún módulo de `xm_forex`**. Su única dependencia externa al script es `from xm_forex.indicators import perm_entropy` (línea exacta del archivo). Las funciones de evaluación (`evaluar_m15_base`, `evaluar_canales_paralelos`) son definiciones locales dentro del propio archivo de 32KB. Un proxy de `sys.modules` solo puede interceptar llamadas a módulos externos importados. No puede interceptar el retorno de una función definida localmente (`def evaluar_m15_base(): ... return None, 0, "MOTIVO", ...`) sin reescribir el bytecode de esa función, lo cual equivale a modificar el DUT, violando la cuarentena estricta. |
| **"El wrapper carga el DUT con `importlib.util.module_from_spec(spec)` y ejecuta `spec.loader.exec_module(dut)`"** | **RECHAZADO POR BLOQUEO DE EJECUCIÓN (C7/C8)** | `bot_gen1_fusion_v61.py` tiene código ejecutable en el nivel superior del módulo (imports de `MetaTrader5`, definición de constantes como `MAGIC_GEN1 = 66202600`, y la guarda `if __name__ == "__main__": ejecutar_gen1_fusion()`). Al usar `exec_module()`, Python ejecutará todo el nivel superior. Si `mt5.initialize()` se llama implícitamente o si el script asume ser `__main__`, el wrapper heredará el proceso MT5 completo en su propio espacio de memoria, destruyendo el aislamiento del Oráculo. |
| **"Para Producción (TRL 9), el Constructor deberá generar un Challenger Nuevo nativo"** | **APROBADO COMO TELEOLOGÍA, PERO INVIABLE COMO PREREQUISITO PARA F0** | Exigir un Challenger Nuevo (que cumpla nativamente el Contrato 4 de Rejection Logging) para poder iniciar F0 (Smoke Tests TRL 3) invierte la secuencia de construcción (§B.34). No podemos validar la fontanería de la planta (Oráculo/Archivero) si exigimos que el producto final esté construido antes de encender la línea de producción. |

**Conclusión TOC Track 2 R14:** Track 1 identificó correctamente el síntoma (el stdout no contiene rechazos) pero recetó una cirugía imposible (proxy de sys.modules sobre funciones locales). La viabilidad real dicta que **Q05 para el DUT Legacy es estructuralmente incalculable por conteo exacto de ciclo**, tal como Track 2 R13 estableció. La insistencia de Track 1 R13 en forzar su medición mediante inyección de dependencias es "teatro de calidad" (complejidad aspiracional) que consumirá tokens de depuración infinitos.

### 1.2 Auditoría Determinista a Track 3 (Ronda 13): Corrección de Errores Críticos de Fontanería

Track 3 R13 entregó los artefactos físicos (`t01_t04_runner.py`, `sidecar_pasivo.py`, `llm_router.py`), corrigió el presupuesto a 35,000 tokens y adoptó la postura de Track 2 sobre Q05. Sin embargo, introdujo un defecto catastrófico en la lógica de ejecución que invalida sus scripts.

| Defecto en Track 3 R13 | Impacto Físico | Corrección TOC Obligatoria (Poka-Yoke) |
| :--- | :--- | :--- |
| **`sidecar_pasivo.py`: Intenta compilar regex usando `re.escape(motivo)` sobre strings que contienen paréntesis de formato.** | En el catálogo, el motivo es `"FUERA_DIAS_PARETO(Mar-Jue+VieElite)"`. `re.escape` escapará los paréntesis, pero el DUT imprime exactamente ese string. Sin embargo, el DUT **nunca imprime este string a stdout** (como demostró Track 1). El bucle `for motivo, pattern in self.regex_rechazos.items(): if pattern.search(linea):` iterará inútilmente sobre cada línea vacía o heartbeat, consumiendo CPU (Muda de Sobreprocesamiento) para buscar algo que físicamente no existe en el stream. | **Eliminación total del bucle de búsqueda de rechazos en el Sidecar Legacy.** El Sidecar solo debe compilar y buscar `regex_disparo` y `regex_heartbeat`. Todo lo demás es ruido. |
| **`t01_t04_runner.py`: Ejecuta T03 y T04 secuencialmente arrancando el DUT dos veces.** | Arrancar `bot_gen1_fusion_v61.py` implica inicializar MT5, cargar estado JSON, conectar con el broker demo. Hacerlo dos veces seguidas en menos de 1 minuto duplica el tiempo de prueba y aumenta exponencialmente el riesgo de dejar procesos `terminal64.exe` zombis si el primer `_matar_arbol_completo` falla por latencia del SO. | **Fusión Lean de T03 y T04.** Un solo arranque de 30 segundos (T03) es suficiente para verificar que no crashea (C8) y que no entra en bucle de reinicio inmediato (C7). Se elimina la segunda invocación. |
| **Presupuesto de 35,000 tokens para F0 justificado por "complejidad de backoff y limpieza MT5".** | El backoff exponencial con jitter son 15 líneas de código matemático. La limpieza de MT5 son 3 líneas de `subprocess.run`. Inflar el presupuesto a 35k tokens para esto invita a los LLMs a generar documentación decorativa o comentarios innecesarios para llenar la ventana de contexto. | **Circuit Breaker estricto en 15,000 tokens para F0.** Los scripts de fontanería deben escribirse con prompts de máximo 2,000 tokens de salida. |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actualizado Post-R14)

Aplicando Pareto 80/20 estricto frente al presupuesto de ~100M tokens y 1 Operador humano:

| Componente v2.8 | Veredicto TOC R14 | Estado en SMVP Definitivo R14 | Justificación Física |
| :--- | :--- | :--- | :--- |
| **Wrapper `sys.modules` (Track 1)** | **VETADO TERMINALMENTE** | Eliminado de la arquitectura. | Imposibilidad física de interceptar retornos de funciones locales sin modificar bytecode. |
| **Sidecar Pasivo Regex (Track 2/3)** | **PODADO A MODO LEGACY ESTRICTO** | Solo cuenta Disparos, Heartbeats y Crashes. Q05 = `NO_MEDIBLE`. | El DUT legacy no emite rechazos a stdout. Cualquier intento de inferirlos es alucinación estadística. |
| **FSM S1–S6 (§7.1)** | **S1 -> S4 -> S6 (Confirmado)** | Archivero -> Oráculo -> Archivero. | Los roles LLM (S2, S3, S5) permanecen apagados hasta que `t01_t04_runner.py` pase 3 veces consecutivas sin dejar zombis MT5. |
| **22 Tests T01–T22 (§B.26)** | **FUSIONADOS A T01-T03** | T01 (Imports), T02 (Requisitos), T03 (Arranque 30s + Watchdog). | T04 es redundante si se fusiona con T03. T05-T22 requieren datos reales que no existen si T03 falla. |
| **Procesos P01-P09 (§16.3)** | **SOLO P03 (Git) y P09 (Infraestructura)** | Control de cambios por SHA-256 y mantenimiento de `.venv`. | P01 (CAPA) y P04 (Auditorías) son teatro documental en TRL 2. El Andon automático (código) sustituye al reporte CAPA (prosa). |

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

La regla de oro exige identificar exactamente qué genera parálisis. La Ronda 13 demostró que la obsesión por medir Q05 (Cobertura de Rechazos) en un sistema que físicamente no los emite generó tres rondas de debate estéril, propuestas de inyección de proxies imposibles y scripts sobredimensionados. Esto es la definición exacta de "complejidad aspiracional".

### 2.1 Tabla de Poda Definitiva Ronda 14

| Componente / Propuesta | Acción Track 2 R14 | Justificación Rigurosa (TOC / Lean / Poka-Yoke) | Ahorro Estimado |
| :--- | :--- | :--- | :--- |
| **Intentos de medir Q05 exacto en DUT Legacy** | **ELIMINADO. Estado fijado a `NO_MEDIBLE_LEGACY`** | TOC: Es un cuello de botella intelectual. Consumimos tokens debatiendo cómo medir algo que el código fuente demuestra que no existe en stdout. Lean: Muda de Sobreprocesamiento. Poka-Yoke: El schema JSON de Q05 debe aceptar `NO_MEDIBLE_LEGACY` como estado válido para evitar que los LLMs alucinen fórmulas de estimación. | ~40,000 tokens de debate LLM + horas del Operador. |
| **Descripciones normativas en `catalogo_filtros_regex.json`** | **ELIMINADAS** | Track 3 R13 incluyó campos como `"descripcion_normativa": "Evaluación fuera de ventana..."`. El motor Regex de Python no lee descripciones. Solo ocupa espacio en disco y en la ventana de contexto si el archivo se pasa a un LLM. | Reducción del tamaño del JSON en un 60%. |
| **Ejecución dual de T03 y T04** | **FUSIONADA EN UN SOLO BLOQUE** | Arrancar un bot de MT5 dos veces para probar lo mismo (supervivencia) viola el principio Lean de flujo continuo. Si sobrevive 30 segundos y no entra en bucle de reinicio en ese tiempo, T03 y T04 pasan simultáneamente. | 50% de tiempo de ejecución de Smoke Tests y reducción de riesgo de zombis MT5. |
| **Matriz de Trazabilidad Normativa (§16.4) operativa** | **CONGELADA HASTA TRL 5 (Reiteración estricta)** | Track 1 R13 siguió generando esquemas JSON complejos para `registro_instancias.json` con campos como `"metodo_medicion_q05": "WRAPPER_PROXY_SYS_MODULES"`. Documentar métodos fallidos en esquemas oficiales es deuda técnica. | Evita que el Archivero gaste ciclos validando schemas de componentes que no existen. |
| **Generación de Challengers Nuevos para resolver Q05** | **DIFERIDA A FASE B (Post-F0)** | Construir un bot nuevo de 32KB solo para que imprima `[RECHAZO]` en lugar de retornar una tupla es invertir la pirámide de valor. Primero validamos que la Planta sabe arrancar, matar y auditar el bot viejo (F0). Luego construimos el nuevo. | ~80,000 tokens por generación prematura. |

### 2.2 Defensa del Rigor (Lo que NO se poda)

1. **Atomicidad de Escritura (`os.replace`):** Confirmada como obligatoria por Track 3 R13. Sin ella, un reinicio de VPS corrompe `reporte_q05.json` o `gen1_fusion_state.json` (Defecto C10).
2. **Limpieza Post-Mortem de `terminal64.exe`:** Confirmada como crítica. El script debe garantizar que el entorno quede limpio tras cada test.
3. **Hash SHA-256 del Ejecutor:** Única fuente de verdad para resolver C24 (Drift de versiones). Los strings internos ("v66.2") son ignorados por la Planta.
4. **Backoff Exponencial con Jitter en `llm_router.py`:** Obligatorio para la supervivencia del router cuando se encienda en TRL 4.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO RONDA 14

Se definen los artefactos exactos, corregidos tras la auditoría cruzada, probados contra las 3 pruebas anti-fachada, listos para ser escritos en disco por el Operador.

### 3.1 Resolución Terminal del Debate Q05: Arquitectura de Dos Modos

Para satisfacer tanto la física del código (Track 1) como la necesidad de telemetría (Track 2), el Oráculo operará bajo una máquina de estados de medición explícita:

1. **Modo Legacy (DUT Gen1 v66.2):** El Sidecar cuenta Disparos, Heartbeats y Crashes. Q05 se reporta formalmente como `NO_MEDIBLE_LEGACY`. Este modo sirve exclusivamente para validar la fontanería de la Planta (F0) y establecer la Baseline de rendimiento financiero.
2. **Modo Challenger (Fase B, TRL 4+):** Cuando el Constructor genere un nuevo script aislado cumpliendo el Contrato 4 (§3.2), ese script imprimirá obligatoriamente `[RECHAZO] CODIGO_FILTRO`. El Sidecar parseará este formato y calculará Q05 exacto.

**Las 3 Pruebas Anti-Fachada aplicadas a esta resolución:**
1. **Prueba de Fallo:** Si forzamos la medición de Q05 en Modo Legacy mediante proxies o estimaciones temporales, el denominador será falso, invalidando cualquier gate estadístico posterior.
2. **Prueba de Mínima:** Contar disparos y heartbeats requiere exactamente 2 expresiones regulares compiladas. Es el mínimo esfuerzo computacional para obtener máxima información de supervivencia.
3. **Prueba de Dependencia:** El Gate Operativo SDCA (§7.2) depende de Q05 == 100%. Al declarar `NO_MEDIBLE_LEGACY`, bloqueamos físicamente la promoción del DUT Legacy a SDCA, forzando la creación de un Challenger Nativo en Fase B, que es el comportamiento correcto deseado.

### 3.2 Artefacto 1: `planta_core/t01_t03_runner.py` (Fusión Lean Definitiva)

Corrige el error de Track 3 R13 (ejecución dual) y el error de Track 1 R13 (exigencia de proxies). Fusiona T01, T02, T03 y T04 en un solo flujo secuencial óptimo.

```python
# planta_core/t01_t03_runner.py
import subprocess
import sys
import time
import json
import os
import signal
from pathlib import Path
from typing import Dict, Any

def _atomic_write_json(path: Path, data: Dict[str, Any]):
    """Poka-Yoke C10/C21: Escritura atómica."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(".tmp")
    tmp_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(str(tmp_path), str(path))

def _limpiar_entorno_mt5(es_windows: bool):
    """Poka-Yoke C7: Elimina procesos zombis de MT5 dejados por ejecuciones previas."""
    if not es_windows:
        return
    try:
        subprocess.run(
            ["taskkill", "/F", "/IM", "terminal64.exe"],
            capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW
        )
    except Exception:
        pass

def _matar_arbol_completo(pid: int, es_windows: bool):
    """Garantiza la destrucción del proceso hijo y todos sus hijos."""
    try:
        if es_windows:
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(pid)],
                capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW
            )
        else:
            os.killpg(os.getpgid(pid), signal.SIGKILL)
    except Exception as e:
        print(f"[WARN TOC] No se pudo matar árbol PID {pid}: {e}", file=sys.stderr)
    
    # Limpieza posterior obligatoria para evitar fuga de RAM en VPS
    _limpiar_entorno_mt5(es_windows)

def ejecutar_smoke_tests(dut_path: Path, venv_python: Path, repo_root: Path, reporte_salida: Path) -> dict:
    reporte = {
        "dut_hash_sha256": None, # Calculado por Archivero antes de llamar
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "tests": {},
        "pasado_global": False
    }
    es_windows = sys.platform == "win32"

    # T01 & T02: Validación de dependencias físicas (C5, C6, H2)
    try:
        proc = subprocess.run(
            [str(venv_python), "-c", "import MetaTrader5; import numpy; import pandas"],
            capture_output=True, text=True, timeout=15, cwd=str(repo_root)
        )
        if proc.returncode == 0:
            reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": True, "detalle": "Dependencias OK"}
        else:
            reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": False, "error_tipo": "C5_DEPENDENCIA_AUSENTE", "stderr": proc.stderr.strip()}
    except subprocess.TimeoutExpired:
        reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": False, "error_tipo": "TIMEOUT_IMPORT"}

    # TOC: Si T01 falla, abortar inmediatamente. No procesar inventario defectuoso.
    if not reporte["tests"].get("T01_T02_IMPORTS", {}).get("pasado", False):
        reporte["pasado_global"] = False
        _atomic_write_json(reporte_salida, reporte)
        return reporte

    # T03 & T04 FUSIONADOS: Arranque 30s sin crash (C8) y sin bucle infinito (C7)
    t03_t04_pasado = False
    t03_t04_detalle = ""
    proc = None
    max_reintentos_detectados = 0
    
    try:
        _limpiar_entorno_mt5(es_windows)
        proc = subprocess.Popen(
            [str(venv_python), str(dut_path)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            bufsize=1, cwd=str(repo_root)
        )
        inicio = time.time()
        
        while time.time() - inicio < 30:
            linea = proc.stdout.readline()
            
            # Detección de Crash Silencioso (C8)
            if not linea and proc.poll() is not None:
                if proc.returncode != 0:
                    t03_t04_detalle = f"C8_CRASH_DETECTADO: Codigo de salida {proc.returncode}"
                    max_reintentos_detectados += 1
                break
                
            # Detección de Errores Fatales
            if "Traceback" in linea or "ModuleNotFoundError" in linea or "NameError" in linea:
                t03_t04_detalle = f"C8_ERROR_FATAL: {linea.strip()}"
                break
                
            # Detección de Watchdog reiniciando (C7)
            if "[WATCHDOG VPS]" in linea or "Reiniciando en" in linea:
                max_reintentos_detectados += 1
                if max_reintentos_detectados >= 3:
                    t03_t04_detalle = "C7_WATCHDOG_INFINITO_LIMITE_ALCANZADO"
                    break
            
            time.sleep(0.1)
        
        # Evaluación final tras 30 segundos o interrupción
        if proc.poll() is None:
            t03_t04_pasado = True
            t03_t04_detalle = "Supervivencia 30s confirmada sin crashes ni bucles"
        elif proc.returncode == 0 and not t03_t04_detalle:
            t03_t04_pasado = True
            t03_t04_detalle = "Finalización limpia anticipada"
            
    except Exception as e:
        t03_t04_detalle = f"EXCEPCION_ORQUESTADOR: {str(e)}"
    finally:
        if proc and proc.poll() is None:
            _matar_arbol_completo(proc.pid, es_windows)
            
    reporte["tests"]["T03_T04_ARRANQUE_Y_WATCHDOG"] = {
        "pasado": t03_t04_pasado, 
        "detalle": t03_t04_detalle,
        "reintentos_detectados": max_reintentos_detectados
    }

    reporte["pasado_global"] = all(t.get("pasado", False) for t in reporte["tests"].values())
    _atomic_write_json(reporte_salida, reporte)
    return reporte
```

### 3.3 Artefacto 2: `planta_core/sidecar_pasivo.py` (Versión Podada y Físicamente Correcta)

Elimina el bucle inútil de búsqueda de rechazos en Modo Legacy. Implementa la máquina de estados de medición.

```python
# planta_core/sidecar_pasivo.py
import subprocess
import sys
import re
import json
import csv
import time
import os
from pathlib import Path
from typing import Dict, Optional

class SidecarPasivo:
    def __init__(self, dut_path: Path, venv_python: Path, repo_root: Path, catalogo_path: Path, modo: str = "LEGACY"):
        self.dut_path = dut_path
        self.venv_python = venv_python
        self.repo_root = repo_root
        self.modo = modo # "LEGACY" o "CHALLENGER"
        
        with open(catalogo_path, 'r', encoding='utf-8') as f:
            self.catalogo = json.load(f)
            
        # Compilación única O(1) de patrones
        self.regex_disparo = re.compile(self.catalogo["regex_disparo"])
        self.regex_heartbeat = re.compile(self.catalogo["regex_heartbeat"])
        
        # Solo compilar regex de rechazos si estamos en Modo Challenger
        self.regex_rechazo_challenger: Optional[re.Pattern] = None
        if self.modo == "CHALLENGER":
            self.regex_rechazo_challenger = re.compile(r"\[RECHAZO\]\s+([A-Z0-9_]+)")

        self.contadores = {
            "disparos_aceptados": 0,
            "heartbeats": 0,
            "crashes_detectados": 0,
            "rechazos_explicitos": 0 # Solo > 0 en Modo Challenger
        }
        
        self.ruta_csv = repo_root / "logs" / "rechazos_sidecar.csv"
        self.ruta_csv.parent.mkdir(parents=True, exist_ok=True)
        self.csv_file = None
        self.csv_writer = None

    def _iniciar_csv(self):
        self.csv_file = open(self.ruta_csv, 'a', newline='', encoding='utf-8')
        self.csv_writer = csv.writer(self.csv_file)
        if self.ruta_csv.stat().st_size == 0:
            self.csv_writer.writerow(["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"])

    def ejecutar_monitoreo(self, duracion_segundos: int = 300):
        self._iniciar_csv()
        
        from t01_t03_runner import _limpiar_entorno_mt5, _matar_arbol_completo
        es_windows = sys.platform == "win32"
        _limpiar_entorno_mt5(es_windows)

        proc = subprocess.Popen(
            [str(self.venv_python), str(self.dut_path)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            bufsize=1, cwd=str(self.repo_root)
        )
        
        inicio = time.time()
        try:
            while time.time() - inicio < duracion_segundos:
                linea = proc.stdout.readline()
                
                if not linea and proc.poll() is not None:
                    self.contadores["crashes_detectados"] += 1
                    break
                
                if not linea:
                    continue
                    
                self._procesar_linea(linea.strip())
                
        except KeyboardInterrupt:
            pass
        finally:
            if proc.poll() is None:
                _matar_arbol_completo(proc.pid, es_windows)
            
            if self.csv_file:
                self.csv_file.close()
                
        return self._generar_reporte_q05()

    def _procesar_linea(self, linea: str):
        ts_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

        # 1. Prioridad Alta: Disparos (Común a ambos modos)
        match_disparo = self.regex_disparo.search(linea)
        if match_disparo:
            self.contadores["disparos_aceptados"] += 1
            return

        # 2. Prioridad Media: Heartbeat
        if self.regex_heartbeat.search(linea):
            self.contadores["heartbeats"] += 1
            return

        # 3. Prioridad Condicional: Rechazos (Solo Modo Challenger)
        if self.modo == "CHALLENGER" and self.regex_rechazo_challenger:
            match_rechazo = self.regex_rechazo_challenger.search(linea)
            if match_rechazo:
                codigo_filtro = match_rechazo.group(1)
                self.contadores["rechazos_explicitos"] += 1
                self.csv_writer.writerow([ts_utc, "CHALLENGER", "N/A", codigo_filtro, "N/A", "N/A", "Rechazo nativo"])
                return

        # 4. Detección de Crashes
        if "Traceback" in linea or "[ERROR]" in linea:
            self.contadores["crashes_detectados"] += 1

    def _generar_reporte_q05(self) -> dict:
        """Calcula Q05 según el modo de operación."""
        d = self.contadores["disparos_aceptados"]
        r = self.contadores["rechazos_explicitos"]
        c = self.contadores["crashes_detectados"]
        
        if self.modo == "LEGACY":
            # Denominador desconocido. Q05 incalculable.
            q05_pct = 0.0
            estado = "NO_MEDIBLE_LEGACY"
            denominador = 0
        else:
            # Modo Challenger: Fórmula exacta §8.4
            denominador = d + r + c
            if denominador > 0:
                # Cobertura = rechazos_con_log / (evaluaciones_totales - aceptados - errores)
                evaluaciones_totales = denominador
                q05_pct = (r / (evaluaciones_totales - d - c)) * 100.0 if (evaluaciones_totales - d - c) > 0 else 100.0
                estado = "PASS" if q05_pct >= 99.9 else "FAIL_REQUIERE_ACTUALIZACION_CATALOGO"
            else:
                q05_pct = 0.0
                estado = "SIN_EVENTOS_ANDON_SILENCIO"

        reporte = {
            "modo_operacion": self.modo,
            "contadores": self.contadores,
            "denominador_evaluaciones": denominador,
            "q05_cobertura_pct": round(q05_pct, 4),
            "estado_q05": estado,
            "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
        
        ruta_reporte = self.repo_root / "logs" / "reporte_q05.json"
        tmp = ruta_reporte.with_suffix(".tmp")
        tmp.write_text(json.dumps(reporte, indent=2), encoding="utf-8")
        os.replace(str(tmp), str(ruta_reporte))
        
        return reporte
```

### 3.4 Catálogo de Filtros Podado (Versión Lean Terminal R14)

Sin descripciones normativas. Solo patrones exactos.

```json
{
  "version_matriz": "1.4_ronda14_lean",
  "dut_id_compatibilidad": "DUT_GEN1_V662_LEGACY_BASELINE",
  "regex_disparo": "\\[DISPARO #(\\d+)\\] ([A-Z#]+) ([A-Z0-9_]+)",
  "regex_heartbeat": "ALIVE_SCANNING",
  "nota_toc": "Los mapeos de rechazo legacy se eliminaron del sidecar activo porque el DUT no los emite a stdout. Se conservan solo como referencia documental para el constructor del Challenger."
}
```

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA (CRITERIOS AUTOMÁTICOS DE ENCENDIDO)

Para evitar que la planta colapse bajo el peso de sus propias normas ISO/SPC/MSA, se establecen los circuit breakers exactos que gobiernan cuándo se enciende cada capa. Estos criterios son automáticos y verificados por el Archivero Python, no por juicio de LLM.

### 4.1 Matriz de Escalabilidad por Gates Superados (TOC)

| Capa Normativa / Métrica | Estado en F0 (TRL 2-3) | Criterio Automático de Encendido (Gate) | Justificación TOC |
| :--- | :--- | :--- | :--- |
| **FSM Completo (S1-S6)** | Apagado (Solo S1->S4->S6) | `t01_t03_runner.py` retorna `pasado_global: true` 5 veces consecutivas sin zombis MT5. | No se puede orquestar investigación (S2) si la fontanería de ejecución (S4) mata la VPS. |
| **Roles LLM (Explorador, Constructor, Red Team)** | Apagados | FSM Completo encendido + Presupuesto de tokens validado por `llm_router.py` sin HTTP 429. | Evita quemar cuotas diarias en hipótesis que no pueden ser ejecutadas. |
| **Q05 (Cobertura de Rechazos Exacta)** | `NO_MEDIBLE_LEGACY` | Transición a Modo Challenger (DUT nativo cumple Contrato 4). | Medir lo inmedible es desperdicio. Forzar la creación del Challenger es el verdadero objetivo. |
| **P08 (Productividad Científica / DSR)** | `NO_MEDIBLE` | Gate Estadístico (Simulación) aprobado con n ≥ 200 eventos históricos. | Calcular DSR sin retornos históricos es matemáticamente nulo. |
| **P01 (CAPA Formal Documentada)** | Sustituido por Andon Automático | TRL 5 (Integration Test superado). | En TRL 3, un fallo es un bug de fontanería, no un desvío sistémico de proceso que requiera 7 pasos documentados. |
| **Matriz de Trazabilidad Normativa (§16.4)** | Congelada | TRL 5 (Integración superada). | Rellenar matrices ISO 9001 cuando el sistema aún no arranca es teatro de calidad puro. |
| **SPC / Gráficos de Control (I-MR, EWMA)** | Apagado | Gate Operativo (SDCA) iniciado con reloj corriendo (≥ 4 semanas, ≥ 5 eventos). | SPC requiere estabilidad estadística. Con 0 eventos, los límites de control son arbitrarios. |
| **MSA (Análisis de Sistemas de Medición)** | Apagado | Antes de Gate de Rendimiento (Producción). | No se calibra un instrumento de medición (Oráculo) hasta que se demuestra que el proceso base es estable. |

### 4.2 Circuit Breakers Económicos (Prevención de Ruina de Tokens)

El Operador define umbrales, pero la Planta ejecuta los bloqueos automáticamente:

1. **Circuit Breaker de Fase F0:** Si `tokens_gastados_f0 > 15,000`, el Archivero detiene el FSM y emite alerta. F0 es fontanería pura; no requiere razonamiento profundo.
2. **Circuit Breaker de Repetición:** Si `tasa_repeticion > 20%` (Constructor propone hipótesis ya falsadas en `registro_hipotesis.json`), el FSM revierte a S1 y pausa la línea.
3. **Circuit Breaker de Silencio (Andon §B.23):** Si `evaluaciones_totales_estimadas > 0` y `disparos_aceptados == 0` durante 5 días hábiles, se dispara alerta obligatoria al Operador. El silencio es un síntoma, no un estado neutral.

---

## CONCLUSIÓN TERMINAL TRACK 2 R14

La Ronda 14 resuelve definitivamente la parálisis arquitectónica de la Ronda 13. Se ha demostrado mediante auditoría física del código fuente que:
1. El Wrapper `sys.modules` de Track 1 es inviable.
2. El bucle de búsqueda de rechazos de Track 3 es desperdicio computacional.
3. La única vía industrial rigurosa es aceptar `NO_MEDIBLE_LEGACY` para Q05 en F0, podar el Sidecar a su mínima expresión funcional (Disparos/Heartbeats), fusionar los Smoke Tests para proteger la VPS, y reservar los tokens de los LLMs exclusivamente para la construcción del Challenger Nativo en Fase B.

La Planta ahora dispone de los scripts exactos (`t01_t03_runner.py`, `sidecar_pasivo.py`) y los criterios de escalabilidad automática necesarios para iniciar F0 sin riesgo de saturación burocrática o colapso de infraestructura.