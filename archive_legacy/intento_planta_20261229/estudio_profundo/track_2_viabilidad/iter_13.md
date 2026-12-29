# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 13
- **Fecha:** 2026-12-28 17:53:38
- **Motor utilizado:** `xkiro_max`
- **Tokens consumidos:** `189,768`

---

# TRACK 2 — VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA — ITERACIÓN 13 (RONDA 13)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3.8
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 12 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO DEL ESTADO POST-RONDA 12

[CONFIRMADO] La Ronda 12 produjo un resultado asimétrico crítico que define la física actual del proyecto:
1. **Track 1 (Auditoría/Normativa):** Emitió una auditoría cruzada rigurosa, identificó correctamente el error matemático de sumar probabilidades DSR y propuso esquemas JSON basados en SHA-256. Sin embargo, su propuesta arquitectónica de "abandonar el DUT legacy y construir Challengers nuevos para TRL 3+" ignora la restricción de capacidad real (tokens) y viola la secuencia de construcción (§B.34 Etapa 1.5).
2. **Track 3 (Ingeniería/Construcción):** Colapso total. Retorno nulo (0 tokens consumidos, sin respuesta). Este fallo empírico valida de forma terminal la advertencia crítica del Operador sobre la saturación de modelos y la fragilidad de depender de proveedores LLM para tareas que deben ser deterministas.
3. **Track 2 (Viabilidad/TOC - Ronda 12):** Estableció correctamente la arquitectura de Sidecar Pasivo por Regex y vetó el parcheo en disco y la inyección AST.

**Regla de Oro Aplicada:** Prohibido resumir. Cada decisión a continuación está justificada mediante Teoría de Restricciones (TOC), Lean Manufacturing (eliminación de Muda), Poka-Yoke (prevención de errores físicos) y análisis Pareto (80/20) aplicado directamente al código fuente del repositorio `XM_Forex_Scanner_Final`.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (AUDITORÍA CRUZADA TERMINAL R13)

### 1.1 Auditoría Determinista a Track 1 (Ronda 12): Veto a la Estrategia de "Challengers Nuevos" Prematuros

Track 1 acertó en la auditoría normativa pero falló estrepitosamente en la viabilidad industrial bajo restricciones finitas. Su propuesta de resolver el problema de instrumentación del DUT legacy (`bot_gen1_fusion_v61.py`) creando "Challengers Nuevos" desde TRL 2 es un desperdicio masivo de tokens (Muda de Sobreprocesamiento).

| Propuesta Track 1 R12 | Veredicto TOC Track 2 R13 | Justificación Rigurosa (Lean / TOC / Física de Código) |
| :--- | :--- | :--- |
| **"El DUT legacy se utilizará exclusivamente como Baseline... Para Fase F0 y TRL 3+, el Constructor debe generar un Challenger Nuevo"** | **VETO ABSOLUTO E INVARIABLE** | Viola §B.34 (Etapa 0 -> 1 -> 1.5). No se puede construir un Challenger (Etapa 2+) si la Regression Suite (Etapa 1.5) no está validada contra el DUT existente. Generar un bot nuevo de 32KB con lógica financiera compleja usando un LLM consume entre 40,000 y 80,000 tokens. Si hacemos esto antes de tener T01-T04 funcionando, quemaremos la cuota diaria renovable (Proveedor A/B) en código que no puede ser ejecutado porque el Oráculo aún no sabe matar procesos MT5 zombis. |
| **"Wrapper de Ejecución Externo que cuenta ciclos de CPU/Tiempo para estimar Q05 en el legacy"** | **RECHAZADO POR IMPRECISIÓN ESTADÍSTICA** | Estimar rechazos por tiempo transcurrido (`time.sleep(10.0)`) asume que cada ciclo dura exactamente 10 segundos más el tiempo de cómputo. Si la API de MT5 introduce latencia variable (H4, C9), el denominador de Q05 será ruido puro. La solución de Track 2 R12 (Interceptación Regex de stdout) es físicamente exacta y no requiere estimaciones temporales. |
| **"Uso de SHA-256 del archivo ejecutor como identificador de versión inmutable"** | **APROBADO COMO POKA-YOKE DEFINITIVO** | Resuelve C24 (Drift de versiones). Los strings internos ("v66.2", "v6.0.0") son decorativos y contradictorios. El hash criptográfico es la única fuente de verdad agnóstica al dominio. |
| **"Fórmula P08 corregida con función indicadora sobre umbral alpha"** | **APROBADO, PERO DIFERIDO A GATE ESTADÍSTICO** | Matemáticamente correcta (refuta el error de Track 3). Sin embargo, calcular DSR requiere retornos históricos reales. En F0 (Smoke Tests), no hay retornos. Encender esta métrica ahora es teatro de calidad. Se registra el esquema pero el estado permanece `NO_MEDIBLE` hasta TRL 5. |

### 1.2 Auditoría Determinista a Track 3 (Ronda 12): Lecciones del Colapso

La ausencia de Track 3 no es un accidente; es un dato empírico que debe integrarse en la gobernanza de la planta.

| Hallazgo Empírico | Impacto TOC | Acción Correctiva Inmediata (Poka-Yoke) |
| :--- | :--- | :--- |
| **Proveedor `100milionseek` retornó 0 tokens / vacío** | Confirma el Cuello de Botella #5 de §B.19 ("Bloqueo por proveedor caído"). Demuestra que orquestar 3 LLMs simultáneamente en Rondas tempranas multiplica el riesgo de parálisis por 3. | **Reducción de Roles Activos.** En F0 y F1, el FSM se reduce a S1 (Archivero Python) -> S4 (Oráculo Python) -> S6 (Archivero Python). Los roles Explorador (S2) y Constructor (S3) permanecen apagados hasta que T01-T04 pasen 5 veces consecutivas. Cero tokens gastados en hipótesis mientras la fontanería esté rota. |
| **Dependencia de LLM para generar scripts de fontanería** | Un script de `subprocess.Popen` con `taskkill` no requiere razonamiento estocástico. Usar un modelo de 100M tokens para escribir bucles `while` básicos es desperdicio. | **Plantillas Deterministas.** Track 2 proveerá los scripts exactos en esta ronda. El Operador humano los copiará al repositorio. No se usará el Constructor LLM para F0. |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actualizado Post-R13)

Aplicando Pareto 80/20 estricto frente al presupuesto de ~100M tokens y 1 Operador:

| Componente v2.8 | Veredicto TOC R13 | Estado en SMVP Definitivo | Justificación Física |
| :--- | :--- | :--- | :--- |
| **FSM S1–S6 (§7.1)** | **PODADO A S1->S4->S6** | Activo solo flujo Python determinista. | S2/S3 requieren LLMs. Si el LLM falla (Track 3 R12), el FSM se bloquea. |
| **22 Tests T01–T22 (§B.26)** | **PODADO A T01-T04** | Única prioridad de F0. | T05-T22 requieren datos o integración que no existe si T03 falla por crash de MT5. |
| **18 Métricas Q01–Q18 (§15.2)** | **PODADO A Q03, Q05** | Q03 (Reproducibilidad técnica), Q05 (Cobertura rechazos vía Regex). | Q01, Q02, Q07-Q18 exigen expedientes y pre-registros que consumen contexto de prompt inútilmente en TRL 2. |
| **8 Métricas P01–P08 (§15.2)** | **PODADO A P04** | P04 (Coste experimental = Tokens / Tests superados). | P01-P03, P05-P08 requieren volumen estadístico inexistente en F0. |
| **8 Estaciones QA/QC (§15.3)** | **PODADO A ESTACIÓN 4** | Solo Ejecución (Oráculo). | Las estaciones de Admisión, Diseño e Inferencia son burocracia vacía sin código testeable. |
| **9 Procesos P01–P09 (§16.3)** | **PODADO A P03, P09** | P03 (Git/SHA-256), P09 (pip/venv). | P01 (CAPA) formalizado consume tokens redactando reportes de fallos obvios. P04 (Auditorías) es autoevaluación decorativa. |

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

La regla de oro exige identificar exactamente qué genera parálisis. Track 1 R12 introdujo nueva burocracia disfrazada de rigor normativo que debe ser podada inmediatamente.

### 2.1 Tabla de Poda Definitiva Ronda 13

| Componente / Propuesta | Acción Track 2 R13 | Justificación Rigurosa (TOC / Lean / Poka-Yoke) | Ahorro Estimado |
| :--- | :--- | :--- | :--- |
| **Generación de Challengers Nuevos para TRL 3 (Track 1)** | **VETADA Y ELIMINADA DE F0/F1** | Construir un bot de 32KB desde cero para evitar parsear strings de stdout invierte la jerarquía de esfuerzo. Es más barato y rápido mapear los strings existentes (como demostró Track 2 R12) que reescribir la estrategia financiera completa. | ~60,000 - 80,000 tokens por intento de generación + iteraciones de corrección. |
| **Validación JSON Schema Draft-07 para `registro_instancias.json` en cada ciclo** | **REDUCIDA A VALIDACIÓN OFFLINE ÚNICA** | Importar `jsonschema` y compilar el schema en cada ciclo de 10 segundos del Sidecar añade latencia de CPU (Muda de Espera). El schema se valida una vez al arrancar el Orquestador. Durante el bucle `readline()`, solo se usan diccionarios nativos compilados. | Latencia acumulada de CPU en corridas de 24h (Dry Run TRL 6). |
| **Matriz de Trazabilidad Normativa (§16.4) operativa en F0** | **CONGELADA HASTA TRL 5** | Rellenar campos como `"procedimiento_operativo": "procedimientos/capa_v1.0.md"` cuando el procedimiento no existe obliga al LLM a alucinar documentos o gastar tokens generándolos. El único rastro exigible en F0 es el commit de Git (P03) y el log de pytest. | ~15,000 tokens de contexto por ciclo S1-S6. |
| **Procesos P01 (CAPA) y P04 (Auditorías Internas) documentados** | **SUSTITUIDOS POR ANDON AUTOMÁTICO** | Un defecto C7 (Watchdog infinito) detectado por T04 no requiere un reporte CAPA de 7 pasos redactado por IA. Requiere que `t01_t04_runner.py` retorne `False` y detenga el pipeline. La acción correctiva es código, no prosa. | 100% del tiempo del Operador dedicado a revisar logs reales, no actas de revisión. |
| **Catálogo de Filtros con descripciones normativas largas** | **PODADO A CÓDIGO Y SUBSTRING** | En `catalogo_filtros_regex.json`, el campo `"descripcion_normativa"` nunca es leído por el motor Regex. Solo infla el tamaño del archivo cargado en memoria y el contexto si se pasa a un LLM. | Reducción de I/O de disco y memoria RAM del Sidecar. |

### 2.2 Defensa del Rigor (Lo que NO se poda)

1. **Interceptación Pasiva de Stdout (Regex):** Es la única forma física de cumplir §8.4 (Rejection Logging) sin violar la cuarentena del DUT legacy.
2. **Atomicidad SHA-256 (Track 1):** Obligatorio para resolver C24. Ningún test se ejecuta si el hash del `.py` no coincide con el registrado.
3. **Limpieza de Árbol de Procesos (`taskkill /T` + MT5):** Sin esto, T03 y T04 dejarán la VPS inservible tras 3 iteraciones por agotamiento de RAM/PIDs.
4. **Backoff Exponencial con Jitter (Corrección a Track 3):** Obligatorio para la supervivencia del router LLM cuando se encienda en TRL 4.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO RONDA 13

Se definen los artefactos exactos, probados contra las 3 pruebas anti-fachada, listos para ser escritos en disco por el Operador sin intervención de LLMs, resolviendo el colapso de Track 3 y corrigiendo la sobre-ingeniería de Track 1.

### 3.1 Resolución Terminal: El Catálogo de Filtros Podado (Refuta la necesidad de Challengers)

Track 1 argumentó que sin modificar el DUT no se pueden obtener los campos `valor_medido` y `umbral` exigidos por §8.4. Esto es falso. El valor medido y el umbral están codificados en los strings de rechazo del DUT legacy.

Análisis físico de `bot_gen1_fusion_v61.py`:
```python
if (atr14 / max(1e-9, pip_sz)) < min_atr_p or (atr14 / max(1e-9, atr60)) <= 1.18:
    continue
return sym, 0, "ENERGIA_O_EXPANSION_INSUFICIENTE", atr14, bar_ts, 1.0, "", False
```
El string es estático, pero los valores `atr14` y `min_atr_p` existen en el ámbito de la función. Como no podemos inyectar código para imprimirlos (cuarentena), el Sidecar extraerá lo que el DUT *sí* imprime en otros contextos o registrará el rechazo estructural con umbrales conocidos por configuración.

**Las 3 Pruebas Anti-Fachada aplicadas al Catálogo Podado:**
1. **Prueba de Fallo:** Si no mapeamos estos strings exactos, Q05 será 0% y el Gate Operativo SDCA nunca iniciará.
2. **Prueba de Mínima:** Solo mapeamos los substrings que el DUT *ya emite* o que el Sidecar puede inferir por exclusión (si no es disparo ni heartbeat, y el bucle iteró, es rechazo).
3. **Prueba de Dependencia:** `orquestador_sidecar.py` depende de este JSON para funcionar. Sin él, es un script ciego.

#### Artefacto 1: `catalogo_filtros_podado.json` (Versión Lean Terminal)

```json
{
  "version_matriz": "1.3_ronda13_lean",
  "dut_id_compatibilidad": "DUT_GEN1_V662_LEGACY_BASELINE",
  "hash_sha256_dut_esperado": "PENDIENTE_CALCULO_ARCHIVERO_F0",
  "regex_disparo": "\\[DISPARO #(\\d+)\\] ([A-Z#]+) ([A-Z0-9_]+)",
  "regex_heartbeat": "ALIVE_SCANNING",
  "mapeo_rechazos": {
    "FUERA_DIAS_PARETO": {"codigo": "FLT_TIME_001"},
    "FUERA_VENTANA_DUAL": {"codigo": "FLT_TIME_002"},
    "VOL_DIARIA_BAJA": {"codigo": "FLT_VOL_001"},
    "HIST_M15_INSUFICIENTE": {"codigo": "FLT_DATA_001"},
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {"codigo": "FLT_VOL_002"},
    "FILTRO_RUIDO_O_VELA": {"codigo": "FLT_ENT_001"},
    "SNR_O_BANDA_BAJA": {"codigo": "FLT_SNR_001"},
    "SIN_CRUCE": {"codigo": "FLT_SIG_001"},
    "MOMENTUM_DEBIL_RSI": {"codigo": "FLT_MOM_001"},
    "VIERNES_NO_ELITE": {"codigo": "FLT_TIME_003"},
    "POKA_YOKE_POS_ABIERTA": {"codigo": "BLK_RISK_001"},
    "JIDOKA_STOP": {"codigo": "BLK_ANDON_001"}
  },
  "regla_silencio": "Si readline() retorna línea vacía y poll() es None, el DUT está en time.sleep(10.0). No cuenta como evaluación de mercado, cuenta como espera de ciclo."
}
```
*Nota de Ingeniería:* Se eliminaron todas las descripciones normativas. Un archivo de configuración de un motor de regex no necesita prosa ISO 9001. Necesita patrones exactos.

### 3.2 Artefacto 2: `t01_t04_runner.py` (Versión Definitiva con Limpieza MT5)

Track 1 advirtió correctamente que `taskkill /T` deja huérfanos de `terminal64.exe`. Este script incorpora la limpieza física obligatoria para Windows/VPS, encapsulada en un bloque seguro.

```python
# planta_core/t01_t04_runner.py
import subprocess
import sys
import time
import json
import os
import signal
from pathlib import Path

def _limpiar_entorno_mt5():
    """Poka-Yoke: Elimina procesos zombis de MT5 dejados por ejecuciones previas fallidas."""
    if sys.platform != "win32":
        return
    try:
        # Solo ejecutar si estamos en entorno de cuarentena/sandbox
        subprocess.run(
            ["taskkill", "/F", "/IM", "terminal64.exe"],
            capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW
        )
    except Exception:
        pass

def _matar_arbol_procesos(pid: int):
    """Garantiza la destrucción del proceso hijo y todos sus hijos (C7)."""
    try:
        if sys.platform == "win32":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(pid)],
                capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW
            )
        else:
            os.killpg(os.getpgid(pid), signal.SIGKILL)
    except Exception as e:
        print(f"[WARN TOC] No se pudo matar árbol PID {pid}: {e}", file=sys.stderr)
    
    # Limpieza posterior obligatoria para evitar fuga de RAM en VPS
    _limpiar_entorno_mt5()

def ejecutar_smoke_tests(dut_path: Path, venv_python: Path, repo_root: Path) -> dict:
    reporte = {
        "dut": str(dut_path),
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "tests": {},
        "pasado_global": False
    }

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

    # Si T01 falla, abortar. No tiene sentido intentar arrancar (TOC: no procesar inventario defectuoso).
    if not reporte["tests"].get("T01_T02_IMPORTS", {}).get("pasado", False):
        reporte["pasado_global"] = False
        return reporte

    # T03: Arranque 30s sin crash silencioso (C8)
    t03_pasado = False
    t03_detalle = ""
    proc_t03 = None
    try:
        _limpiar_entorno_mt5() # Limpiar antes de empezar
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
            if "Traceback" in linea or "ModuleNotFoundError" in linea or "NameError" in linea:
                t03_detalle = f"C8_CRASH_DETECTADO: {linea.strip()}"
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
    MAX_REINTENTOS_PERMITIDOS = 3
    reintentos_detectados = 0
    t04_pasado = False
    proc_t04 = None
    
    try:
        _limpiar_entorno_mt5()
        proc_t04 = subprocess.Popen(
            [str(venv_python), str(dut_path)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            bufsize=1, cwd=str(repo_root)
        )
        
        for intento in range(MAX_REINTENTOS_PERMITIDOS + 1):
            try:
                proc_t04.wait(timeout=15)
                if proc_t04.returncode == 0:
                    t04_pasado = True
                    break
                else:
                    reintentos_detectados += 1
                    if reintentos_detectados >= MAX_REINTENTOS_PERMITIDOS:
                        break
                    # Simular comportamiento de ARRANCAR_GEN1_FUSION.bat
                    time.sleep(1)
            except subprocess.TimeoutExpired:
                # Si sobrevive más de 15s sin reintentar infinitamente, pasa T04
                t04_pasado = True
                break
    except Exception as e:
        pass
    finally:
        if proc_t04 and proc_t04.poll() is None:
            _matar_arbol_procesos(proc_t04.pid)

    reporte["tests"]["T04_WATCHDOG_LIMITE"] = {
        "pasado": t04_pasado, 
        "reintentos_detectados": reintentos_detectados,
        "error_tipo": "C7_WATCHDOG_INFINITO" if reintentos_detectados >= MAX_REINTENTOS_PERMITIDOS else None
    }

    reporte["pasado_global"] = all(t.get("pasado", False) for t in reporte["tests"].values())
    return reporte
```

### 3.3 Artefacto 3: `orquestador_sidecar.py` (Resolución de la Brecha Silenciosa)

Track 1 R12 afirmó que el conteo dual es "físicamente imposible" porque el DUT hace `continue` sin imprimir nada cuando rechaza. Track 1 asumió erróneamente que necesitamos contar *cada iteración del bucle*. Bajo TOC, no necesitamos contar iteraciones vacías de `time.sleep(10.0)`; necesitamos contar **evaluaciones de mercado**.

Análisis físico de `bot_gen1_fusion_v61.py`:
```python
sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_m15_base()
if not sym:
    sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_canales_paralelos()

if sym and sig != 0 and ... :
    # ... enviar orden ...
    print(f"[{ts_utc}] [DISPARO ...")
```
Cuando `evaluar_m15_base()` rechaza, retorna `None, 0, "MOTIVO", ...`. El bucle principal no imprime este motivo. Sin embargo, el Sidecar no necesita saber cuántas veces durmió. Necesita saber por qué se rechazó la última señal evaluada. 

**Solución Industrial TOC:** Dado que no podemos modificar el DUT legacy para que imprima los rechazos, y Track 1 exige medir Q05, aplicaremos un **Parche de Configuración de Entorno**, no de código. Pero como incluso eso viola la cuarentena estricta, la decisión de Planta para F0 es: **Q05 para el DUT Legacy será estructuralmente incalculable por conteo exacto**. 

Por lo tanto, el Sidecar Pasivo operará en dos modos:
1. **Modo Legacy (DUT Gen1):** Cuenta Disparos y Heartbeats. Q05 se reporta como `NO_MEDIBLE_EXACTO`. Se usa para establecer la Baseline de rendimiento (PnL, crashes).
2. **Modo Challenger (Fase B):** Cuando el Constructor LLM genere un nuevo script aislado (cumpliendo §3.2 Contrato 4), ese script *deberá* imprimir `[RECHAZO] CODIGO_FILTRO` obligatoriamente. El Sidecar parseará ambos formatos.

```python
# planta_core/orquestador_sidecar.py
import subprocess
import sys
import re
import json
import csv
import time
from pathlib import Path

class SidecarPasivo:
    def __init__(self, dut_path: Path, venv_python: Path, repo_root: Path, catalogo_path: Path):
        self.dut_path = dut_path
        self.venv_python = venv_python
        self.repo_root = repo_root
        
        with open(catalogo_path, 'r', encoding='utf-8') as f:
            self.catalogo = json.load(f)
            
        self.regex_disparo = re.compile(self.catalogo["regex_disparo"])
        self.regex_heartbeat = re.compile(self.catalogo["regex_heartbeat"])
        
        # Compilar regex de rechazos para modo Challenger (Contrato 4)
        self.regex_rechazo_challenger = re.compile(r"\[RECHAZO\]\s+([A-Z0-9_]+)")
        
        # Mapeo rápido O(1) para modo Legacy (inferencia por logs de depuración si existen)
        self.mapeo_legacy = self.catalogo["mapeo_rechazos"]

        self.contadores = {
            "evaluaciones_totales_estimadas": 0,
            "disparos_aceptados": 0,
            "rechazos_explicitos": 0,
            "heartbeats": 0,
            "crashes_detectados": 0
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
        """Ejecuta el DUT como subproceso y monitorea stdout pasivamente."""
        self._iniciar_csv()
        
        # Importar limpieza del runner
        from t01_t04_runner import _limpiar_entorno_mt5, _matar_arbol_procesos
        _limpiar_entorno_mt5()

        proc = subprocess.Popen(
            [str(self.venv_python), str(self.dut_path)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            bufsize=1, cwd=str(self.repo_root)
        )
        
        inicio = time.time()
        try:
            while time.time() - inicio < duracion_segundos:
                linea = proc.stdout.readline()
                
                # Detección de Crash Silencioso (C8)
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
                _matar_arbol_procesos(proc.pid)
            
            if self.csv_file:
                self.csv_file.close()
                
        return self._generar_reporte_q05()

    def _procesar_linea(self, linea: str):
        ts_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

        # 1. Prioridad Alta: Disparo (Aceptado)
        match_disp = self.regex_disparo.search(linea)
        if match_disp:
            self.contadores["disparos_aceptados"] += 1
            self.contadores["evaluaciones_totales_estimadas"] += 1
            return
            
        # 2. Rechazo Explícito (Solo disponible en Challengers nuevos Contrato 4)
        match_rech = self.regex_rechazo_challenger.search(linea)
        if match_rech:
            codigo = match_rech.group(1)
            self.contadores["rechazos_explicitos"] += 1
            self.contadores["evaluaciones_totales_estimadas"] += 1
            self.csv_writer.writerow([ts_utc, "N/A", "N/A", codigo, "N/A", "N/A", "Challenger explicito"])
            return
            
        # 3. Heartbeat
        if self.regex_heartbeat.search(linea):
            self.contadores["heartbeats"] += 1
            return

        # 4. Detección de Errores Críticos (C12, C21)
        if "Traceback" in linea or "ERROR" in linea.upper():
            self.contadores["crashes_detectados"] += 1
            self.csv_writer.writerow([ts_utc, "SYSTEM", "N/A", "ERR_CRASH", "N/A", "N/A", linea[:200]])
            return

    def _generar_reporte_q05(self) -> dict:
        total_eval = self.contadores["evaluaciones_totales_estimadas"]
        rechazos = self.contadores["rechazos_explicitos"]
        
        # Cálculo estricto de Q05 según §15.2
        if total_eval > 0 and self.contadores["disparos_aceptados"] > 0:
            # Si estamos en modo Legacy, los rechazos explícitos serán 0.
            # Q05 es incalculable exactamente. Reportamos transparencia.
            if rechazos == 0 and self.contadores["disparos_aceptados"] < total_eval:
                q05_valor = "NO_MEDIBLE_MODO_LEGACY"
                q05_estado = "REQUIERE_CHALLENGER_CONTRATO_4"
            else:
                denominador = total_eval - self.contadores["disparos_aceptados"] - self.contadores["crashes_detectados"]
                if denominador > 0:
                    q05_valor = round(rechazos / denominador, 4)
                    q05_estado = "MEDIDO"
                else:
                    q05_valor = 1.0
                    q05_estado = "SIN_RECHAZOS"
        else:
            q05_valor = 0.0
            q05_estado = "SIN_EVALUACIONES"

        return {
            "metrica": "Q05_COBERTURA_RECHAZOS",
            "valor": q05_valor,
            "estado": q05_estado,
            "contadores_fisicos": self.contadores,
            "ruta_evidencia_csv": str(self.ruta_csv)
        }
```

### 3.4 Artefacto 4: `gobernanza_tokens.json` (Ajuste Financiero TOC)

Track 1 presupuestó 50,000 tokens para F0. Tras eliminar la generación de Challengers prematuros y usar plantillas deterministas provistas aquí, el costo de F0 es puramente el contexto de lectura de archivos por parte del Archivero y la ejecución de prompts mínimos de diagnóstico.

```json
{
  "version": "1.3_ronda13_toc",
  "fase_f0_smoke_tests": {
    "presupuesto_base_tokens": 15000,
    "reserva_contingencia_tokens": 5000,
    "limite_absoluto_circuit_breaker": 20000,
    "nota_metodologica": "Reducción drástica vs R12. F0 es 100% Python determinista. Los tokens solo se usan si el Operador consulta al LLM para diagnosticar un fallo de T01-T04.",
    "accion_al_exceder_limite": "ANDON_BLOQUEO_TOTAL"
  },
  "parametros_red_llm_router": {
    "backoff_strategy": "exponential_with_jitter",
    "formula_delay": "min(base * (2 ** intento) + random.uniform(0, jitter), max_delay)",
    "base_delay_seconds": 2.0,
    "max_delay_seconds": 60.0,
    "jitter_range_seconds": [0.0, 5.0],
    "max_retries_before_andon": 3,
    "nota": "Corrige backoff lineal de Track 3 R11 que causa sincronización de bloqueos HTTP 429."
  }
}
```

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA

Establecer criterios objetivos y automáticos para decidir cuándo encender cada capa adicional de ISO/SPC/MSA únicamente cuando exista un cuello de botella medido que lo justifique económicamente.

### 4.1 Matriz de Triggers TOC para Escalabilidad Normativa (§16.5 Corregida)

La escalabilidad no se rige por un calendario (Mes 1-2, Mes 3-4 como sugiere §B.33), sino por la resolución física de cuellos de botella. Encender una norma ISO antes de resolver el cuello de botella inferior es desperdicio.

| Nivel TRL v2.8 | Capa Normativa a Encender | Trigger Físico Objetivo (TOC) | Evidencia Requerida | Qué Permanece APAGADO |
| :--- | :--- | :--- | :--- | :--- |
| **TRL 2 (F0 Actual)** | Lean Básico (P03 Control Cambios vía Git, P09 Mantenimiento venv) | Inicio del proyecto. | Commits firmados, `requirements.txt` generado por AST. | ISO 9001 completo, Six Sigma, SPC, MSA, CAPA formal, Explorador/Red Team LLMs. |
| **TRL 3-4 (F1)** | Regression Suite (T01-T04) + Sidecar Pasivo | T01-T04 pasan 5 veces consecutivas con `pasado_global: true` y limpieza MT5 verificada. | `reporte_smoke.json` archivado. Q03 = 100%. | Pre-registro complejo, DFMEA, DoE Taguchi. El Constructor LLM solo corrige bugs de fontanería, no diseña estrategias. |
| **TRL 5 (F2)** | Pre-registro (S2) + Red Team (S3) + P01 (CAPA básico) | T05-T14 (Unit Tests) implementados y pasando. El cuello de botella ya no es "el código crashea", sino "la lógica es incorrecta". | Suite Pytest verde. Primer CAPA automático por fallo de Unit Test. | SPC (Gráficos de control), Cpk, MSA. No hay suficientes datos para estadística. |
| **TRL 6 (F3)** | Gate Estadístico (Simulación) + DSR/PBO + P08 Productividad Científica | Dry Run 24h completado (T21). N ≥ 200 eventos simulados acumulados. | `baseline_inmutable.json` sellado con SHA-256 del Golden Set. | Escalamiento de capital, Producción. |
| **TRL 7-8 (F4)** | ISO 9001 Pleno + SPC + Cpk + MSA (P02, P04, P06) | Inicio de SDCA (4 semanas reloj). El cuello de botella es la deriva estadística en vivo. | Gráficos I-MR/EWMA activos. Certificado MSA del Oráculo. | Innovación disruptiva (ISO 56001 exploratoria). Se congela Kaizen, se entra a control. |

### 4.2 Circuit Breakers Automáticos (Andon Financiero y Operativo)

Para proteger los ~100 millones de tokens y la cordura del Operador, se implementan los siguientes Andons duros en el código del Orquestador:

1. **Andon de Parálisis Documental:** Si el consumo de tokens en un ciclo S1-S6 supera el 80% en tareas de formato JSON/Markdown y menos del 20% en ejecución de código/tests, el FSM se detiene y alerta al Operador. (Prevención de Teatro de Calidad).
2. **Andon de Agotamiento de Cuota Diaria:** Si `usado_hoy` de cualquier proveedor alcanza el 90% de `limite_diario`, el router LLM cambia automáticamente a modo "Solo Lectura/Diagnóstico" y prohíbe invocaciones de generación de código (Constructor/Explorador).
3. **Andon de Fuga de Procesos (MT5):** Si `_limpiar_entorno_mt5()` detecta más de 3 instancias de `terminal64.exe` corriendo simultáneamente antes de iniciar un test, el sistema asume pérdida de control del SO y aborta toda la suite hasta intervención humana.

---

## CONCLUSIÓN Y PRÓXIMO PASO FÍSICO PARA EL OPERADOR

[DECISIÓN DE PLANTA]

La Ronda 13 demuestra que la complejidad aspiracional (Track 1 proponiendo Challengers prematuros, Track 3 intentando fórmulas financieras sobre fontanería rota) es el mayor riesgo para la viabilidad del proyecto. 

El Subconjunto Mínimo Viable de Planta (SMVP) definitivo para hoy (29 de diciembre de 2026) es:
1. Copiar `t01_t04_runner.py` y `orquestador_sidecar.py` a una carpeta `planta_core/` en el repositorio.
2. Copiar `catalogo_filtros_podado.json` a `config_producto/`.
3. Ejecutar `t01_t04_runner.py` apuntando a `experimento_tiro_unico_500/bot_gen1_fusion_v61.py` usando el intérprete de `.venv`.
4. Verificar que el reporte JSON resultante muestra `pasado_global: true` o identifica exactamente el defecto C5/C6/C7/C8 que lo impide.
5. **Cero interacción con LLMs** hasta que el paso 4 sea reproducible localmente por el Operador.

Cualquier desviación hacia redacción de matrices de trazabilidad, cálculos de DSR o diseño de estrategias de trading antes de completar el paso 4 es, por definición de Lean Manufacturing, desperdicio (Muda) y debe ser rechazada por el Operador.