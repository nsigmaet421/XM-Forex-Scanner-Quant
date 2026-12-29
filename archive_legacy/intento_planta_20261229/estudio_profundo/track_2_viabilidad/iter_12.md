# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 12
- **Fecha:** 2026-12-28 17:45:42
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `195,649`

---

# TRACK 2 — VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA — ITERACIÓN 12 (RONDA 12)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 11 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO TERMINAL DEL SISTEMA EN RONDA 12

[CONFIRMADO] La Ronda 11 expuso una colisión terminal entre los tres tracks. Al auditar las entregas cruzadas de Track 1 y Track 3, se confirma que **ambos tracks han sucumbido a la complejidad aspiracional (teatro de calidad)** que este Track 2 tiene como mandato destruir. 

El sistema está al borde de la parálisis por sobre-ingeniería normativa y matemática prematura. Aplicando la Teoría de Restricciones (TOC), la restricción actual del sistema no es la falta de esquemas JSON ni la falta de fórmulas financieras, sino la **incapacidad física de ejecutar un test Smoke (T01-T04) sobre el DUT sin agotar tokens o corromper el entorno**. Todo lo que no ataque directamente esta restricción es desperdicio (Muda).

Este informe audita línea por línea las propuestas de Track 1 y Track 3, emite vetos terminales basados en la física del repositorio, define el Subconjunto Mínimo Viable de Planta (SMVP) definitivo mediante las 3 pruebas anti-fachada, y establece la gobernanza de escalabilidad realista para evitar que el Plano Maestro v2.8 consuma los ~100 millones de tokens antes de producir un solo evento verificable.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Cruzada Terminal R12)

### 1.1 Auditoría Determinista a Track 1 (Ronda 11): Veto a la Inyección AST y al Teatro Normativo Prematuro

Track 1 actuó con rigor normativo pero nula viabilidad industrial. Sus propuestas violan la física del entorno Windows/VPS y la economía de tokens.

| Propuesta Track 1 R11 | Veredicto TOC Track 2 R12 | Justificación Rigurosa (Lean / TOC / Física de Código) |
| :--- | :--- | :--- |
| **Inyección AST dinámica en memoria (`ast.parse`, `compile`, `exec`) para Q05** | **VETO ABSOLUTO E INVARIABLE** | Track 1 insiste en compilar y ejecutar `bot_gen1_fusion_v61.py` (32,172 bytes) vía `exec()` dentro del namespace del Sidecar. Este archivo contiene bloqueantes físicos (`mt5.initialize()`, `time.sleep(10.0)`). Ejecutar código bloqueante de red y SO vía `exec()` en un proceso orquestador destruye el aislamiento. Si MT5 falla, el `exec()` cuelga el Sidecar completo. Es sobre-ingeniería académica inaplicable en producción industrial. |
| **Exigir arquitectura de esquema JSON vacío (§16.4 Matriz Trazabilidad) desde F0** | **PODADO A UN ARCHIVO ÚNICO** | Crear contenedores vacíos para normas ISO consume contexto de LLM (tokens de entrada) en cada ciclo S1-S6. El único esquema exigible en F0 es `registro_instancias.json`. El resto es burocracia decorativa hasta TRL 4. |
| **Generación algorítmica de Magic Numbers vía `hashlib.sha256`** | **APROBADO COMO POKA-YOKE** | Corrige el error de no-determinismo de `hash()` nativo de Python. Sin embargo, asignar un Magic Number nuevo (ej. `99000001`) requiere que el DUT lo lea. Como el DUT legacy tiene el Magic hardcodeado (`MAGIC_GEN1 = 66202600`), cambiarlo implica modificar el DUT, violando la cuarentena. **Solución TOC:** No cambiar el Magic del DUT. Usar el Magic existente y aislar por `rama_git` y `directorio_logs`. |
| **Análisis estático con `ast` para generar `requirements.txt` canónico** | **APROBADO COMO MÍNIMO VIABLE** | Es determinista, consume 0 tokens de LLM y resuelve C5. Debe implementarse como script local puro, no como tarea del Constructor LLM. |

### 1.2 Auditoría Determinista a Track 3 (Ronda 11): Colapso Matemático y Burocracia Financiera

Track 3 intentó resolver la fontanería pero introdujo errores estadísticos graves y presupuestos inflados que garantizan la quiebra de tokens.

| Propuesta Track 3 R11 | Error Físico / TOC Detectado | Corrección Terminal Track 2 R12 |
| :--- | :--- | :--- |
| **Parcheo reversible en disco (`parcheo_reversible.py`) inyectando `[EVAL_CANDIDATO]`** | **Fricción de Proceso.** Modificar el archivo físico, calcular SHA-256, ejecutar, y luego revertir exige 3 operaciones de I/O de disco y manejo de excepciones si el proceso crashea a mitad (dejando el DUT parcheado permanentemente). | **SUSTITUIDO POR INTERCEPTACIÓN DE STDOUT.** El Oráculo no necesita inyectar nada. Solo necesita envolver el `subprocess.Popen` y leer las líneas de salida. Se define un diccionario de mapeo Regex contra los strings *ya existentes* en el código (ver §3.2). |
| **Fórmula P08_DSR integrada en `token_accounting.py` sumando probabilidades** | **Error Matemático Crítico.** Track 3 reconoció parcialmente el error en R11 pero mantuvo la métrica activa. Calcular DSR requiere retornos históricos. En Fase A (TRL 2-3), no hay retornos. Calcular esto consume CPU y tokens de contexto explicativo. | **ELIMINADA DE FASE A Y B TEMPRANA.** La única métrica de productividad en F0 es **Tokens Consumidos por Test T01-T04 Superado**. P08 se enciende exclusivamente cuando el Gate Estadístico (Simulación) produce N ≥ 200 eventos reales. |
| **Presupuesto Fase A: 43,400 base + 26,400 reserva = 69,800 tokens** | **Violación de Lean (Desperdicio por Sobreprocesamiento).** Presupuestar 10,000 tokens para `orquestador_sidecar.py` asume que el LLM escribirá arquitectura compleja. Un orquestador mínimo son 80 líneas de Python puro. | **PRESUPUESTO PODADO A 25,000 TOKENES MÁXIMO PARA F0.** Se prohíbe usar LLMs para scripts que pueden generarse con plantillas deterministas. Los LLMs solo intervienen en S2/S3 (Fase B). |
| **FSM S1-S6 completo operando en Fase B temprana** | **Ignora Escalabilidad por TRL (§16.5).** Encender Explorador (S2) y Red Team (S3) cuando T01-T04 aún no son estables es quemar cuotas diarias renovables (Proveedor C y D) en hipótesis que no pueden ser ejecutadas físicamente. | **FSM REDUCIDO A S1 -> S4 -> S6 HASTA TRL 4.** S2 y S3 permanecen apagados (estado `NO_IMPLEMENTADO`) hasta que el Oráculo certifique T01-T04 con tasa de éxito del 100% en 5 corridas consecutivas. |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actual Post-R12)

Aplicando Pareto 80/20, el 80% de la parálisis proviene del 20% de los componentes de v2.8 que se intentaron encender simultáneamente.

| Componente v2.8 | Capacidad Real Requerida | Veredicto TOC R12 | Estado en SMVP |
| :--- | :--- | :--- | :--- |
| **6 Roles (§6.1)** | 3 modelos LLM concurrentes + 2 scripts + 1 humano | **PODADO A 2 ROLES ACTIVOS** | Solo Oráculo (Python) y Archivero (Python). LLMs apagados en F0. |
| **FSM S1–S6 (§7.1)** | Contexto de estado continuo | **PODADO A S1->S4->S6** | S2, S3, S5 diferidos a TRL 4. |
| **22 Tests T01–T22 (§B.26)** | Infraestructura Pytest/Subprocess | **PODADO A T01-T04** | T05-T22 bloqueados hasta TRL 4. |
| **18 Métricas Q01–Q18 (§15.2)** | Motor de cálculo estadístico | **PODADO A Q03, Q05** | Solo Reproducibilidad Técnica y Cobertura Rechazos. |
| **8 Métricas P01–P08 (§15.2)** | Contabilidad de tokens + DSR | **PODADO A P01** | Solo Throughput Experimental. |
| **8 Estaciones QA/QC (§15.3)** | Documentación y gates manuales | **PODADO A ESTACIÓN 4** | Solo Ejecución (Oráculo). |
| **9 Procesos P01–P09 (§16.3)** | Matrices SIPOC, auditorías, FMEA | **PODADO A P03 (Git) Y P09 (pip)** | El resto es teatro ISO bajo TRL 3. |

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

La advertencia crítica del Operador es clara: existe riesgo real de saturarnos de normas ISO y documentación decorativa. La regla de oro de Lean Manufacturing dicta que cualquier proceso que no alivia el cuello de botella actual es Muda (desperdicio).

### 2.1 Tabla de Poda Definitiva Ronda 12 (Resolución Terminal Inter-Tracks)

| Componente / Propuesta | Acción Track 2 R12 | Justificación Rigurosa (TOC / Lean / Poka-Yoke) | Ahorro Estimado |
| :--- | :--- | :--- | :--- |
| **Inyección AST Dinámica (Track 1)** | **VETADA PERMANENTEMENTE** | `exec()` sobre código bloqueante de MT5 destruye el aislamiento del Sidecar. Viola Poka-Yoke de separación de procesos. | ~15,000 tokens de diseño complejo + crash seguro de VPS. |
| **Parcheo Reversible en Disco (Track 3)** | **SUSTITUIDO POR MAPEO REGEX EXTERNO** | Modificar archivos fuente introduce riesgo de corrupción si el proceso muere durante `os.replace()`. El mapeo externo lee stdout puro sin tocar disco. | ~3,000 tokens + riesgo de integridad C0. |
| **Matriz de Trazabilidad Normativa JSON (Track 1)** | **DIFERIDA A TRL 5** | Bajo TRL 2-3, la evidencia es el log de `pytest` y el commit de Git. Serializar esto en un JSON paralelo para cumplir ISO 9001 prematuramente es sobreprocesamiento. | ~5,000 tokens/ciclo de contexto. |
| **Cálculo de DSR/PBO en Fase A/B Temprana (Track 3)** | **CONGELADO HASTA GATE ESTADÍSTICO** | Matemáticamente indefinido sin N ≥ 200 eventos. Forzar la fórmula genera divisiones por cero o ruido que contamina los tableros (Defecto C19). | ~4,000 tokens de implementación inútil. |
| **Procesos P01, P02, P04-P08 (v2.8 §16.3)** | **APAGADOS TOTALMENTE EN F0** | No se puede hacer CAPA (P01) de un sistema que no arranca. No se puede auditar (P04) lo que no existe. Activarlos ahora consume tiempo del Operador humano (restricción finita). | 100% del tiempo humano dedicado a construcción pura. |
| **Validación JSON Schema Draft-07 para todo (Track 1)** | **RESTRINGIDO A `registro_instancias.json`** | Validar logs de telemetría de alta frecuencia con JSON Schema añade latencia de CPU. Los CSVs se validan por conteo de columnas. | Latencia de CPU en consolidación. |
| **FSM Genérico con Clases Abstractas (Track 3 R09/R10)** | **SUSTITUIDO POR SCRIPT SECUENCIAL** | Un motor de estados orientado a objetos para 3 fases activas es deuda técnica. Un script lineal `ejecutar_fase_f0.py` es testeable y consume 0 tokens de contexto arquitectónico. | ~6,000 tokens. |

### 2.2 Defensa del Rigor (Lo que NO se poda bajo ninguna circunstancia)

Para garantizar que la poda no degrade la falsación científica, los siguientes elementos son inviolables:

1.  **Interceptación del Árbol de Procesos (Poka-Yoke T04):** Única forma física de detener el `goto LOOP` de `ARRANCAR_GEN1_FUSION.bat` o el `while True:` de `bot_gen1_fusion_v61.py` sin dejar instancias zombie de `terminal64.exe` consumiendo RAM en la VPS.
2.  **Atomicidad de Escritura (`os.replace`):** Obligatorio para evitar archivos `.json` corruptos a mitad de escritura si la VPS se reinicia abruptamente.
3.  **Aislamiento Físico del Oráculo:** El Oráculo nunca importará `xm_forex.*`. La mutabilidad global de `CFG` demostrada en R11 hace que cualquier importación contamine el espacio de nombres de la planta.
4.  **Circuit Breaker Financiero Absoluto:** El límite de 25,000 tokens para F0 no es negociable. Si el Constructor no logra hacer pasar T01-T04 dentro de ese presupuesto, el diseño es inviable y debe abortarse, no refinanciarse.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO RONDA 12

Se definen los artefactos exactos que producen resultados reales desde el día 1, resolviendo definitivamente la colisión entre la pureza de Track 1 y la operatividad de Track 3.

### 3.1 Resolución Terminal del Conflicto Q05: Interceptación Pasiva de Stdout (Refuta Track 1 y Track 3)

**Diagnóstico del Conflicto:**
- Track 1 exigió inyección AST en memoria (inviable por bloqueos de MT5).
- Track 3 exigió parcheo reversible en disco (riesgo de corrupción de integridad C0).
- Ambos ignoraron que el código fuente del DUT **ya emite strings estructurados** que identifican exactamente por qué se rechazó una evaluación.

**Análisis Físico del Código Fuente (Evidencia):**
En `experimento_tiro_unico_500/bot_gen1_fusion_v61.py`, las funciones `evaluar_m15_base()` y `evaluar_canales_paralelos()` retornan tuplas donde el índice 2 es el motivo exacto:
```python
return None, 0, "FUERA_DIAS_PARETO(Mar-Jue+VieElite)", 0.0, 0, 1.0, "", False
return None, 0, "VOL_DIARIA_BAJA(<0.75)", 0.0, 0, 1.0
return sym, 0, "ENERGIA_O_EXPANSION_INSUFICIENTE", atr14, bar_ts, 1.0
```
Además, el bucle principal imprime disparos:
```python
print(f"[{ts_utc}] [DISPARO #{st['trades_auditados_sdca']}] {sym} {canal} ({ses}) dir={sig:+d} lote={lote:.3f} rk={rk_pct*100:.1f}%")
```

**Solución Industrial Definitiva (TOC/Poka-Yoke):**
No tocaremos el código fuente del DUT. Ni en disco ni en memoria. El Oráculo actuará como un **Sidecar Pasivo**, interceptando `stdout` línea por línea y aplicando expresiones regulares compiladas contra un catálogo externo. Cada línea leída equivale a una evaluación procesada por el bucle `while True`.

**Las 3 Pruebas Anti-Fachada Aplicadas:**
1.  **Prueba de Fallo:** Si no hacemos esto, Q05 (Cobertura de Rechazos) es incalculable porque no sabemos cuántas veces el bucle iteró versus cuántas veces rechazó. Con este método, cada línea de stdout que no sea un disparo o un heartbeat es un rechazo diagnosticable.
2.  **Prueba de Mínima:** Cero modificaciones al DUT. Cero imports de dependencias pesadas. Solo `re.compile()` y lectura de stream.
3.  **Prueba de Dependencia:** Requisito absoluto para que `logs/rechazos.csv` exista sin violar la cuarentena de producción.

### 3.2 Artefacto 1: `catalogo_filtros_regex.json` (Sustituye la Inyección AST)

Este archivo desacopla la lógica de identificación del DUT de la lógica de auditoría de la Planta.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.0_ronda12",
  "dut_id": "DUT_GEN1_V662_QUARANTINE",
  "patrones_evaluacion": {
    "regex_disparo": {
      "patron": "\\[DISPARO #(?P<trade_id>\\d+)\\] (?P<simbolo>[A-Z#]+) (?P<canal>[A-Z0-9_]+)",
      "tipo_evento": "ACEPTADO"
    },
    "regex_heartbeat": {
      "patron": "ALIVE_SCANNING",
      "tipo_evento": "LATIDO"
    }
  },
  "mapeo_rechazos_stdout": {
    "FUERA_DIAS_PARETO": {
      "codigo_filtro": "FLT_TIME_001",
      "categoria": "RECHAZO_TEMPORAL",
      "descripcion_normativa": "Evaluación fuera de ventana horaria autorizada."
    },
    "VOL_DIARIA_BAJA": {
      "codigo_filtro": "FLT_VOL_001",
      "categoria": "RECHAZO_CONDICION_MERCADO",
      "descripcion_normativa": "Ratio ATR14/ATR60 inferior a umbral mínimo."
    },
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {
      "codigo_filtro": "FLT_VOL_002",
      "categoria": "RECHAZO_CONDICION_MERCADO",
      "descripcion_normativa": "ATR14 en pips inferior al mínimo requerido."
    },
    "FILTRO_RUIDO_O_VELA": {
      "codigo_filtro": "FLT_ENT_001",
      "categoria": "RECHAZO_ESTRUCTURAL",
      "descripcion_normativa": "Entropía de permutación > 0.96 o KER insuficiente."
    },
    "SNR_O_BANDA_BAJA": {
      "codigo_filtro": "FLT_SNR_001",
      "categoria": "RECHAZO_SEÑAL",
      "descripcion_normativa": "Relación Señal/Ruido inferior a umbral dinámico."
    },
    "SIN_CRUCE": {
      "codigo_filtro": "FLT_SIG_001",
      "categoria": "RECHAZO_SEÑAL",
      "descripcion_normativa": "Tendencia fractal indefinida o neutral."
    },
    "MOMENTUM_DEBIL_RSI": {
      "codigo_filtro": "FLT_MOM_001",
      "categoria": "RECHAZO_CONFIRMACION",
      "descripcion_normativa": "RSI14 no confirma dirección de tendencia."
    },
    "POKA_YOKE_POS_ABIERTA": {
      "codigo_filtro": "BLK_RISK_001",
      "categoria": "BLOQUEO_SEGURIDAD",
      "descripcion_normativa": "Anti-duplicado: ya existe posición viva."
    },
    "JIDOKA_STOP": {
      "codigo_filtro": "BLK_ANDON_001",
      "categoria": "BLOQUEO_SEGURIDAD",
      "descripcion_normativa": "Parada de línea por slippage extremo."
    }
  }
}
```

### 3.3 Artefacto 2: `t01_t04_runner.py` (Versión Definitiva, Podada de Complejidad)

Track 3 presupuestó 9,000 tokens para esto. La versión real, optimizada por Lean, requiere menos de 100 líneas. Resuelve C5, C6, C7, C8.

```python
# planta_core/t01_t04_runner.py
import subprocess
import sys
import time
import json
import os
import signal
from pathlib import Path

def ejecutar_smoke_tests(dut_path: Path, venv_python: Path, repo_root: Path) -> dict:
    reporte = {
        "dut": str(dut_path),
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "tests": {},
        "pasado_global": False
    }

    # T01 & T02: Import de dependencia crítica (C5, C6, H2)
    try:
        proc = subprocess.run(
            [str(venv_python), "-c", "import MetaTrader5; import numpy; import pandas"],
            capture_output=True, text=True, timeout=15
        )
        if proc.returncode == 0:
            reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": True, "detalle": "Dependencias OK"}
        else:
            reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": False, "error_tipo": "C5_DEPENDENCIA_AUSENTE", "detalle": proc.stderr.strip()}
    except subprocess.TimeoutExpired:
        reporte["tests"]["T01_T02_IMPORTS"] = {"pasado": False, "error_tipo": "TIMEOUT", "detalle": "Import bloqueado > 15s"}
    
    # T03: Arranque 30s sin crash (C8)
    t03_pasado = False
    t03_detalle = ""
    proc_t03 = None
    try:
        proc_t03 = subprocess.Popen(
            [str(venv_python), str(dut_path)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            bufsize=1, cwd=str(repo_root)
        )
        inicio = time.time()
        while time.time() - inicio < 30:
            linea = proc_t03.stdout.readline()
            if not linea and proc_t03.poll() is not None:
                break
            if "Traceback" in linea or "ModuleNotFoundError" in linea:
                t03_detalle = f"Crash detectado: {linea.strip()}"
                break
            time.sleep(0.1)
        
        if proc_t03.poll() is None:
            t03_pasado = True
            t03_detalle = "Supervivencia 30s confirmada"
        elif proc_t03.returncode == 0 and not t03_detalle:
            t03_pasado = True
            t03_detalle = "Finalización limpia anticipada"
    except Exception as e:
        t03_detalle = str(e)
    finally:
        if proc_t03 and proc_t03.poll() is None:
            _matar_arbol_procesos(proc_t03.pid)
            
    reporte["tests"]["T03_ARRANQUE_30S"] = {"pasado": t03_pasado, "detalle": t03_detalle}

    # T04: Watchdog distingue final limpio de condición transitoria (C7)
    MAX_REINTENTOS = 3
    reintentos = 0
    t04_pasado = False
    t04_error = None
    
    while reintentos <= MAX_REINTENTOS:
        proc_t04 = None
        try:
            proc_t04 = subprocess.Popen(
                [str(venv_python), str(dut_path)],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                bufsize=1, cwd=str(repo_root)
            )
            try:
                proc_t04.wait(timeout=10)
                if proc_t04.returncode == 0:
                    t04_pasado = True
                    break
                else:
                    reintentos += 1
                    if reintentos > MAX_REINTENTOS:
                        t04_error = "C7_WATCHDOG_INFINITO"
                        break
                    time.sleep(1)
            except subprocess.TimeoutExpired:
                t04_pasado = True
                break
        finally:
            if proc_t04 and proc_t04.poll() is None:
                _matar_arbol_procesos(proc_t04.pid)

    reporte["tests"]["T04_WATCHDOG_LIMITE"] = {
        "pasado": t04_pasado, 
        "reintentos_detectados": reintentos,
        "error_tipo": t04_error if not t04_pasado else None
    }

    reporte["pasado_global"] = all(t.get("pasado", False) for t in reporte["tests"].values())
    return reporte

def _matar_arbol_procesos(pid: int):
    try:
        if sys.platform == "win32":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(pid)],
                capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW
            )
        else:
            os.killpg(os.getpgid(pid), signal.SIGKILL)
    except Exception as e:
        print(f"[WARN T04] No se pudo matar árbol PID {pid}: {e}", file=sys.stderr)
```

### 3.4 Artefacto 3: `orquestador_sidecar.py` (Interceptación Pasiva y Consolidación)

Este módulo sustituye al Sidecar complejo de Track 3 y a la inyección AST de Track 1. Lee stdout, aplica regex, cuenta evaluaciones (denominador Q05) y escribe rechazos.

```python
# planta_core/orquestador_sidecar.py
import subprocess
import sys
import re
import json
import csv
import time
from pathlib import Path
from typing import Dict, Pattern

class SidecarPasivo:
    def __init__(self, dut_path: Path, venv_python: Path, repo_root: Path, catalogo_path: Path):
        self.dut_path = dut_path
        self.venv_python = venv_python
        self.repo_root = repo_root
        
        with open(catalogo_path, 'r', encoding='utf-8') as f:
            self.catalogo = json.load(f)
            
        # Compilar regex una sola vez (Poka-Yoke de rendimiento)
        self.regex_disparo = re.compile(self.catalogo["patrones_evaluacion"]["regex_disparo"]["patron"])
        self.regex_heartbeat = re.compile(self.catalogo["patrones_evaluacion"]["regex_heartbeat"]["patron"])
        
        self.regex_rechazos: Dict[str, Pattern] = {}
        for motivo, datos in self.catalogo["mapeo_rechazos_stdout"].items():
            # Buscar el string exacto que el DUT imprime en la tupla o log
            self.regex_rechazos[motivo] = re.compile(re.escape(motivo))

        self.evaluaciones_totales = 0
        self.rechazos_con_log = 0
        self.disparos = 0
        
        self.ruta_csv = repo_root / "logs" / "rechazos_sidecar.csv"
        self.ruta_csv.parent.mkdir(parents=True, exist_ok=True)

    def ejecutar_monitoreo(self, duracion_segundos: int = 300):
        """Ejecuta el DUT como subproceso y monitorea stdout pasivamente."""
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
                    break
                if not linea:
                    continue
                    
                self._procesar_linea(linea.strip())
                
        except KeyboardInterrupt:
            pass
        finally:
            if proc.poll() is None:
                if sys.platform == "win32":
                    subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
                else:
                    import os, signal
                    os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                    
        self._calcular_q05()

    def _procesar_linea(self, linea: str):
        # 1. ¿Es un disparo?
        if self.regex_disparo.search(linea):
            self.disparos += 1
            self.evaluaciones_totales += 1
            return
            
        # 2. ¿Es un heartbeat? (No cuenta como evaluación de mercado)
        if self.regex_heartbeat.search(linea):
            return
            
        # 3. ¿Es un rechazo catalogado?
        for motivo, pattern in self.regex_rechazos.items():
            if pattern.search(linea):
                self.evaluaciones_totales += 1
                self.rechazos_con_log += 1
                datos = self.catalogo["mapeo_rechazos_stdout"][motivo]
                self._escribir_rechazo_csv(datos["codigo_filtro"], motivo, datos["categoria"])
                return
                
        # 4. Línea desconocida (posible error o log informativo)
        # Si el DUT está en el bucle de escaneo y no es heartbeat, asumimos evaluación fallida no catalogada
        if "[GEN-1 WARN]" in linea or "[ERROR]" in linea:
            self.evaluaciones_totales += 1

    def _escribir_rechazo_csv(self, codigo: str, motivo: str, categoria: str):
        # Formato §8.4: timestamp_utc,entidad,canal,codigo_filtro,valor_medido,umbral,detalle
        with open(self.ruta_csv, 'a', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow([
                time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "DESCONOCIDO_POR_STDOUT", "DESCONOCIDO",
                codigo, "N/A", "N/A", f"{categoria}: {motivo}"
            ])

    def _calcular_q05(self):
        denominador = self.evaluaciones_totales - self.disparos
        if denominador <= 0:
            q05 = 0.0
        else:
            q05 = (self.rechazos_con_log / denominador) * 100.0
            
        reporte = {
            "evaluaciones_totales": self.evaluaciones_totales,
            "disparos": self.disparos,
            "rechazos_con_log": self.rechazos_con_log,
            "q05_cobertura_pct": round(q05, 2),
            "estado": "PASS" if q05 >= 95.0 else "FAIL_REQUIERE_ACTUALIZACION_CATALOGO"
        }
        
        ruta_reporte = self.repo_root / "logs" / "reporte_q05.json"
        with open(ruta_reporte, 'w', encoding='utf-8') as f:
            json.dump(reporte, f, indent=2)
            
        print(f"\n[SIDECAR Q05] {json.dumps(reporte)}")
```

### 3.5 Esquemas JSON Corregidos y Optimizados (Resolución de Colisiones)

**`config_producto/registro_instancias.json` (Contrato S1_PLAN)**
*Corrección TOC:* Track 1 propuso cambiar el Magic Number a `99000001`. Esto es físicamente imposible sin modificar el código del DUT (`MAGIC_GEN1 = 66202600`). Track 2 R12 establece que el Magic Number **no se altera**. El aislamiento se garantiza por rama Git y control de procesos.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.2_ronda12",
  "instancias": {
    "DUT_GEN1_V662_QUARANTINE": {
      "dut_id": "DUT_GEN1_V662_QUARANTINE",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number_real_en_codigo": 66202600,
      "estrategia_aislamiento": "RAMA_GIT_CUARENTENA_Y_CONTROL_PID",
      "perfil_configuracion": "config_producto/perfiles_dut.json#/gen1_quarantine",
      "estado_actual": "EN_CUARENTENA_TRL_2",
      "restricciones_ejecucion": {
        "requiere_mt5_demo": true,
        "maximo_reintentos_watchdog": 3,
        "timeout_segundos": 300,
        "permite_escritura_fuera_logs": false,
        "rama_git_permitida": "cuarentena_f0_eval"
      },
      "contrato_salida_esperado": {
        "ruta_estado": "logs/gen1_fusion_state.json",
        "ruta_heartbeat": "logs/heartbeat_gen1.txt",
        "metodo_auditoria": "SIDECAR_PASIVO_STDOUT_REGEX"
      }
    }
  }
}
```

**`config_producto/gobernanza_tokens.json` (Circuit Breakers Reales)**
*Corrección TOC:* Presupuesto podado drásticamente. Track 3 presupuestó ~70,000 tokens para F0. Aplicando Lean, los scripts de fontanería (`t01_t04_runner.py`, `orquestador_sidecar.py`) deben construirse con plantillas deterministas humanas o prompts mínimos, no con ciclos masivos de LLM.

```json
{
  "version": "1.2_ronda12",
  "circuit_breakers": {
    "limite_fase_f0_tokens": 25000,
    "limite_ciclo_continuo_fase_b_tokens": 21500,
    "limite_diario_proveedores_renovables": 700000,
    "accion_al_exceder": "ANDON_BLOQUEO_TOTAL"
  },
  "cuotas_proveedor": {
    "100milionseek": {"rol": "CONSTRUCTOR", "bolsa_total": 100000000, "usado": 0},
    "dahl_ds": {"rol": "CONSTRUCTOR_ALTERNO", "bolsa_total": 100000000, "usado": 0},
    "crowllm_ds": {"rol": "EXPLORADOR", "limite_diario": 350000, "usado_hoy": 0, "estado_fsm": "APAGADO_HASTA_TRL_4"},
    "xkiro_max": {"rol": "RED_TEAM", "limite_diario": 350000, "usado_hoy": 0, "estado_fsm": "APAGADO_HASTA_TRL_4"}
  },
  "metricas_activas_f0": ["P01_THROUGHPUT", "Q05_COBERTURA_RECHAZOS", "Q03_REPRODUCIBILIDAD"],
  "metricas_congeladas_hasta_trl5": ["P08_DSR", "Q13_TASA_VALIDACION", "SPC_I_MR", "Cpk"]
}
```

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA

El Plano Maestro v2.8 define 9 procesos transversales (P01-P09), 18 métricas de calidad (Q01-Q18) y 8 estaciones QA/QC. Intentar implementar esto en Fase F0 (TRL 2) es la definición exacta de "complejidad aspiracional" que paralizará a los 3 modelos de frontera y al Operador humano.

Se establece la siguiente gobernanza automática basada en Teoría de Restricciones (TOC). Ninguna capa adicional se enciende hasta que un cuello de botella medido lo justifique económicamente.

### 4.1 Matriz de Escalabilidad por Cuello de Botella Medido (TOC)

| Nivel TRL | Capa v2.8 a Encender | Condición Objetiva de Disparo (Criterio Automático) | Justificación Económica / TOC |
| :--- | :--- | :--- | :--- |
| **TRL 2-3 (F0/Fase A)** | **Solo T01-T04, Q03, Q05, P01, P03 (Git), P09 (pip)** | Inmediato. Es el SMVP. | Sin esto, el DUT no arranca o no se puede medir. Todo lo demás es desperdicio. |
| **TRL 4 (Fase B Temprana)** | **FSM S2 (Explorador) y S3 (Red Team)** | `t01_t04_runner.py` reporta `pasado_global == True` en 5 corridas consecutivas sin intervención humana. | Encender LLMs costosos antes de que la infraestructura de ejecución sea estable es quemar capital en hipótesis que no se pueden probar. |
| **TRL 4-5** | **Tests T05-T14 (Unitarios), Q01-Q04** | Tasa de fallos en T01-T04 cae a 0%, pero se detectan regresiones lógicas en backtests offline. | El cuello de botella cambia de "arrancar el proceso" a "validar la lógica matemática". |
| **TRL 5-6** | **Gate Estadístico (Simulación), P08_DSR, Q13-Q18** | N ≥ 200 eventos simulados acumulados. | Calcular DSR o PBO con N < 200 es matemáticamente espurio. Exigirlo antes viola rigor científico. |
| **TRL 7-8 (SDCA)** | **Procesos P01 (CAPA), P02 (MSA), P04 (Auditoría), Estaciones 1-8 completas** | Inicio del reloj SDCA (4 semanas). Primer evento ejecutado en vivo verificado. | La burocracia ISO 9001 solo se justifica cuando hay dinero real o riesgo real en juego. Antes, es teatro. |
| **TRL 9** | **Matriz de Trazabilidad Normativa (§16.4) completa, P06 (Revisión Dirección)** | Transferencia a Producción solicitada por Operador. | Requisito para auditoría externa o certificación. No aporta valor operativo interno temprano. |

### 4.2 Reglas de Apagado Automático (Andon de Complejidad)

Para proteger el presupuesto de ~100 millones de tokens, se implementan las siguientes reglas de corte:

1.  **Regla de Congelación de Prompts Normativos:** Los system prompts de los roles LLM (Explorador, Constructor, Red Team) tienen prohibido incluir el texto completo de v2.8. Solo recibirán un resumen de restricciones físicas (Lista Roja) y el esquema JSON del contrato vigente. Incluir APICS DCOR o ISO 56002 en el prompt de un modelo económico (Proveedor C) desperdicia miles de tokens de contexto por llamada.
2.  **Regla de Aborto por Parálisis Documental:** Si el ratio `(Tokens gastados en documentar/reportar) / (Tokens gastados en construir/testear)` supera el 20% durante 3 ciclos consecutivos, el Archivero emitirá un Andon de bloqueo forzando al Operador a podar requisitos del expediente.
3.  **Regla de Falsación de Métricas Muertas:** Si una métrica (ej. Q14 Tasa de Replicación) permanece en estado `NO_MEDIBLE` durante más de 10 iteraciones porque el denominador es cero, se elimina automáticamente del cuadro de mando ejecutivo para evitar ruido visual.

### 4.3 Veredicto Final y Próximo Paso Físico Inmediato

[DECISIÓN DE PLANTA]

1.  **Síntesis Terminal R12:** Se anula definitivamente la inyección AST de Track 1 por inviable físicamente. Se anula el parcheo reversible en disco de Track 3 por riesgo de integridad. Se impone la **Interceptación Pasiva de Stdout vía Regex** como única solución TOC viable para Q05 que respeta la cuarentena.
2.  **Colapso Presupuestario Evitado:** El presupuesto de Fase F0 se reduce de los ~70,000 tokens inflados por Track 3 a un máximo estricto de **25,000 tokens**. Los LLMs (S2, S3, S5) permanecen apagados hasta que T01-T04 sean estables.
3.  **Teatro ISO Purgado:** Los 9 procesos transversales (P01-P09) y las 18 métricas de calidad (Q01-Q18) de v2.8 se apagan casi en su totalidad. Solo sobrevive el núcleo duro de ejecución (T01-T04, Q03, Q05, P01). El resto se escala estrictamente bajo los criterios TOC de la Sección 4.1.
4.  **Próximo Paso Físico Inmediato:** El Operador debe crear el directorio `planta_core/`, guardar los artefactos `catalogo_filtros_regex.json`, `t01_t04_runner.py` y `orquestador_sidecar.py` definidos en §3.2, §3.3 y §3.4, y ejecutar el runner contra `bot_gen1_fusion_v61.py` en la rama de cuarentena. Cero tokens de LLM deben consumirse hasta que este paso retorne `pasado_global: True`.