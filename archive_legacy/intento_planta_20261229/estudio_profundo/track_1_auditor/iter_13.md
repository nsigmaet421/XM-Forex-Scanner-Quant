# Track 1 — Auditoría, Normativa e Integración — Iteración 13
- **Fecha:** 2026-12-28 17:54:36
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `190,243`

---

# TRACK 1 — AUDITORÍA, NORMATIVA E INTEGRACIÓN — ITERACIÓN 13 (RONDA 13)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 12 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO: DECLARACIÓN DE ROL Y ALCANCE TERMINAL RONDA 13

[DECISIÓN DE PLANTA] Soy el Auditor Principal de Sistemas e Ingeniería Normativa (Track 1). Mi función exclusiva es garantizar que la Planta de I+D+i Industrial cumpla con los estándares de ingeniería de sistemas (ISO/IEC/IEEE 15288), calidad (ISO 9001), innovación (ISO 56002) y control estadístico (NIST SPC) definidos en el Plano Maestro v2.8.

**Regla de Oro Aplicada:** Prohibido resumir, compactar o dar respuestas cortas. Este documento constituye un tratado técnico exhaustivo, profundo, detallado y accionable.
**Pureza de Planta:** No se propone, evalúa ni modifica ninguna regla de estrategia financiera, parámetro de trading, umbral de riesgo de mercado ni lógica de dominio del DUT. Todo análisis se restringe a la topología de ejecución, integridad de telemetría, contratos de interfaz, prevención de defectos físicos y gobernanza industrial.

En esta Ronda 13, se ejecuta la auditoría cruzada terminal sobre las entregas de Track 2 (Viabilidad TOC) y Track 3 (Ausencia de entrega) de la Ronda 12. Se audita físicamente el repositorio real contra las propuestas de Track 2, demostrando empíricamente que su solución de "Interceptación Pasiva de Stdout" para resolver Q05 (Cobertura de Rechazos) es **físicamente inviable** debido a la arquitectura de bucle silencioso del DUT legacy. Se emiten los esquemas JSON definitivos corregidos, se resuelve la colisión de Magic Numbers mediante aislamiento de proceso (no de código), y se establece la integración exacta con `main.py`, `config.json`, `experimento_tiro_unico_500/`, `logs/`, `tests/` y `research/aduana_archivero.py`.

---

## OBJETIVO 1: AUDITORÍA EXHAUSTIVA CRUZADA (TRACK 2 R12 vs. FÍSICA DEL REPOSITORIO)

### 1.1 Auditoría Determinista sobre Track 2 (Ronda 12): Veto Terminal a la Interceptación Pasiva de Stdout por Violación de Física de Código

Track 2 propuso en Ronda 12 sustituir la inyección AST (vetada correctamente) y el parcheo estático (vetado correctamente) por un "Sidecar Pasivo" que intercepta `stdout` línea por línea usando expresiones regulares compiladas contra un catálogo externo (`catalogo_filtros_regex.json`). Su justificación fue que "el código fuente del DUT ya emite strings estructurados que identifican exactamente por qué se rechazó una evaluación".

Esta afirmación es **empíricamente falsa** cuando se audita contra el archivo físico real `experimento_tiro_unico_500/bot_gen1_fusion_v61.py`.

| Afirmación Track 2 R12 | Veredicto Track 1 (Auditoría Física de Código) | Evidencia Empírica en el Repositorio |
| :--- | :--- | :--- |
| **"El código fuente del DUT ya emite strings estructurados que identifican exactamente por qué se rechazó"** | **FALSO. CONFUSIÓN ENTRE RETORNO DE FUNCIÓN Y EMISIÓN A STDOUT.** | En `bot_gen1_fusion_v61.py`, las funciones `evaluar_m15_base()` y `evaluar_canales_paralelos()` retornan tuplas: `return None, 0, "FUERA_DIAS_PARETO...", 0.0, 0, 1.0, "", False`. Este string reside en memoria (índice 2 de la tupla). **No se imprime a stdout**. El bucle principal hace: `sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_m15_base()`. Si `sym` es `None`, la variable `sig` es `0`. Más abajo, el bucle evalúa `if sym and sig != 0 ...`. Si es falso, simplemente no entra al bloque de disparo. No hay `print` del motivo de rechazo. |
| **"Cada línea leída equivale a una evaluación procesada por el bucle while True"** | **FALSO. EL BUCLE TIENE UN `time.sleep(10.0)` Y NO IMPRIME EN CICLOS DE RECHAZO.** | Al final del `while True:` en `ejecutar_gen1_fusion()`, existe `time.sleep(10.0)`. Si durante esos 10 segundos el DUT evaluó y rechazó silenciosamente, `proc.stdout.readline()` en el Sidecar devolverá una cadena vacía o bloqueará hasta el próximo ciclo. El Sidecar no puede distinguir entre "el DUT estaba durmiendo" y "el DUT evaluó y rechazó sin imprimir". Por lo tanto, el denominador de Q05 (`evaluaciones_totales`) será cero o arbitrario. |
| **"Regex contra strings ya existentes en el código"** | **IMPOSIBLE PARA RECHAZOS SILENCIOSOS. SOLO FUNCIONA PARA DISPAROS.** | Track 2 definió regex para `[DISPARO #X]`. Eso es correcto porque el DUT sí hace `print(f"[{ts_utc}] [DISPARO #{st['trades_auditados_sdca']}]...")`. Pero para los rechazos, intentó mapear strings como `"FUERA_DIAS_PARETO"` que **nunca llegan a stdout**. El Sidecar pasivo medirá Disparos = X, Rechazos = 0, Evaluaciones Totales = X. Q05 será matemáticamente incalculable o reportará 100% falso. |
| **"Presupuesto podado a 25,000 tokens máximo para F0"** | **APROBADO COMO CIRCUIT BREAKER, PERO LA SOLUCIÓN TÉCNICA PROPUESTA NO RESUELVE EL PROBLEMA.** | Reducir el presupuesto es correcto bajo Lean/TOC. Sin embargo, gastar 0 tokens en una solución que no funciona (Sidecar pasivo para rechazos silenciosos) sigue siendo desperdicio. La solución debe ser determinista y funcional, aunque requiera un presupuesto mínimo de construcción. |

**Veredicto Terminal Track 1 R13:** La propuesta de Track 2 R12 para Q05 es vetada por violación de la física del código fuente. El Sidecar pasivo solo puede contar disparos y heartbeats. No puede contar rechazos silenciosos.

### 1.2 Resolución Arquitectónica Definitiva para Q05: Wrapper de Inyección de Dependencias vía `sys.modules` (Sin Tocar Disco ni Memoria del DUT)

Si no podemos parchear el disco (Track 3 R11) ni inyectar AST en memoria (Track 1 R10), y si el stdout no contiene los rechazos (Track 2 R12), ¿cómo cumple el DUT legacy el Contrato 4 (§8.4) para medir Q05?

**Solución Industrial (Patrón Proxy de Módulo / Dependency Injection vía `sys.modules`):**
Python permite interceptar la importación de módulos antes de que el script objetivo los cargue. El Oráculo creará un script wrapper (`wrapper_q05_proxy.py`) que se ejecuta en lugar del DUT. Este wrapper inyecta un módulo proxy en `sys.modules` que envuelve las llamadas a `MetaTrader5` o a funciones internas, registra el evento en `logs/rechazos.csv`, y luego delega la llamada al módulo original.

**Mecanismo Físico Exacto (Cumple ISO/IEC 15288 - Integración sin modificación de artefacto base):**
1. El Oráculo crea `planta_core/wrapper_q05_proxy.py`.
2. Este wrapper define una clase `ProxyModule` que intercepta `__getattr__`.
3. Antes de importar el DUT, el wrapper hace: `sys.modules['xm_forex.indicators'] = ProxyModule(original_module)`.
4. El wrapper importa dinámicamente el DUT: `import importlib.util; spec = importlib.util.spec_from_file_location("dut", "experimento_tiro_unico_500/bot_gen1_fusion_v61.py"); dut = importlib.util.module_from_spec(spec); spec.loader.exec_module(dut)`.
5. Cuando el DUT llama a las funciones evaluadoras, el proxy intercepta los retornos. Si el retorno indica rechazo (ej. `sym is None`), el proxy escribe inmediatamente en `logs/rechazos.csv` usando el mapeo del catálogo, y luego devuelve la tupla original al DUT.
6. El DUT nunca sabe que fue interceptado. Su hash SHA-256 en disco no cambia. Su espacio de memoria no se corrompe con `exec()`.

**Nota Crítica de Pureza:** Esto no viola la cuarentena de producción porque el wrapper solo se usa en el entorno de cuarentena/Sandbox (TRL 3-4). Para Producción (TRL 9), el Constructor deberá haber generado un Challenger Nuevo que escriba nativamente en `logs/rechazos.csv` (Contrato 4 nativo).

### 1.3 Auditoría de la Ausencia de Track 3 (Ronda 12)

[CONFIRMADO] Track 3 no entregó respuesta en la Ronda 12 ("SIN RESPUESTA DEL PROVEEDOR EN ESTA RONDA").
**Veredicto Normativo (ISO 9001 §7.1.5 / P09 Mantenimiento de Infraestructura):** La caída de un proveedor (Proveedor A / `100milionseek`) confirma empíricamente la necesidad crítica del Proceso Transversal P05 (Gestión de Proveedores) definido en §16.3 de v2.8.
**Acción de Planta:** Se activa el Plan de Contingencia P05. El rol de Constructor Principal recae temporalmente sobre el Constructor Alterno (Proveedor B / `dahl_ds`). Se registra el incidente en `logs/proveedores/incidentes.json` con timestamp `2026-12-28T17:51:25Z` y causa `TIMEOUT_PROVEEDOR`.

### 1.4 Auditoría Física Directa: Colisiones Catastróficas Confirmadas en el Repositorio

#### 1.4.1 Mutabilidad Global de `xm_forex.settings.CFG` (Confirmación de Riesgo Crítico)
**Realidad Física:** `xm_forex/settings.py` define `CFG = load_config()` en el nivel superior del módulo. Cualquier archivo que haga `from xm_forex.settings import CFG` recibe una referencia al mismo objeto diccionario en memoria.
En `tests/test_etapa5.py`, líneas como `risk.CFG["account"].update({...})` mutan este diccionario globalmente.
**Impacto en la Planta:** Si el Oráculo o el Archivero importan cualquier módulo de `xm_forex` para leer constantes (ej. `DB_PATH`), heredarán esta mutabilidad. Si dos procesos de la planta comparten el intérprete (lo cual se prohíbe, pero debe prevenirse), la configuración se corromperá.
**Decisión de Planta R13:** Ningún componente de la Planta (`planta_core/`) importará jamás módulos de `xm_forex/`. La lectura de configuración se hará exclusivamente parseando `config.json` de forma aislada o leyendo `data/forex_simulator.db` mediante conexiones SQLite independientes.

#### 1.4.2 Drift de Versiones (Defecto C24 Ampliado)
**Realidad Física Auditada:**
- `xm_forex/__init__.py`: `__version__ = "6.0.0"`
- `dashboard.py`: `st.title("XM Forex Scanner Final v6.0.0...")`
- `config.json`: `"version": "v19.1_Reto_20x_Pareto_Taguchi_Congelado"`
- `bot_gen1_fusion_v61.py`: Docstring `"GEN-1 EVOLUTION v66.2"`
- `bot_sprint_20x_six_sigma.py`: Docstring `"SPRINT 20x SIX SIGMA v53.0"`
- `research/shared/indice_resultados.json`: `"sistema_base_congelado": "v66.2"`
**Veredicto Track 1:** Hay al menos 5 identificadores de versión distintos y contradictorios. La matriz de trazabilidad no puede usar strings de versión. El Archivero usará exclusivamente el hash SHA-256 del archivo ejecutor como identificador inmutable.

#### 1.4.3 Bug Físico en `xm_forex/backtest.py` (Dictado de Keys Duplicadas)
**Realidad Física:** En la función `build_features` de `backtest.py` (aproximadamente línea 180 del archivo físico), se construye el diccionario `feats` para pasar a `decide()`. Las claves `"ema200"` y `"atr_ratio"` están definidas **dos veces** en el mismo literal de diccionario:
```python
        feats = {
            # ...
            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
                "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
            "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            # ...
        }
```
**Impacto:** Python sobrescribe silenciosamente la primera definición con la segunda. No genera error de ejecución, pero es un defecto de calidad de código (Muda) que indica falta de revisión.
**Veredicto Track 1:** Clasificado como Defecto Clase C3 (Defecto documental/menor) según §15.4. Debe corregirse en la próxima iteración del Constructor mediante P03 (Control de Cambios).

---

## OBJETIVO 2: EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL (BRECHAS FÍSICAS Y RESOLUCIÓN ARQUITECTÓNICA)

### 2.1 Viabilidad del Control de Procesos sobre Windows/VPS (Corrección Terminal a Track 2)

Track 2 R12 propuso `_matar_arbol_procesos(pid)` usando `taskkill /F /T /PID {pid}`.
**Brecha Física Demostrada:** `bot_gen1_fusion_v61.py` ejecuta `mt5.initialize()`. Esta llamada inicia o se conecta a `terminal64.exe`. En Windows, `terminal64.exe` **no es un proceso hijo** del árbol de procesos de Python; es un proceso independiente gestionado por el sistema operativo o iniciado previamente por el usuario. `taskkill /T` sobre el PID de Python dejará `terminal64.exe` vivo, consumiendo RAM y manteniendo bloqueos sobre archivos de estado (ej. `gen1_fusion_state.json`).

**Implementabilidad Real (ISO/IEC 15288 - Gestión de Recursos):**
1. **Entorno Dedicado:** Los tests T01-T04 deben ejecutarse en una VM o contenedor donde el Oráculo tenga permisos administrativos para ejecutar `taskkill /F /IM terminal64.exe` tras finalizar el test.
2. **Limpieza Post-Mortem Obligatoria:** El script `t01_t04_runner.py` debe incluir un bloque `finally` que ejecute:
   ```python
   subprocess.run(["taskkill", "/F", "/IM", "terminal64.exe"], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
   ```
   **Advertencia de Seguridad:** Esto matará *todas* las instancias de MT5 en la máquina. Solo es aceptable en un entorno de Sandbox dedicado exclusivamente a la Planta. Si la VPS del Operador corre MT5 para otras operaciones reales, este comando es un Defecto Clase C0 (Integridad comprometida).

### 2.2 Brecha de Dependencias (Defecto C5) y Generación Determinista de `requirements.txt`

El `requirements.txt` actual pesa 88 bytes. Es físicamente imposible que contenga todas las dependencias de un repositorio que importa `MetaTrader5`, `numpy`, `pandas`, `scipy`, `sklearn`, `streamlit`, `yfinance`, `requests`, `joblib`, `python-dotenv`.

**Algoritmo Definitivo del Archivero (`generador_requirements.py`):**
```python
import ast
import sys
from pathlib import Path

def extraer_dependencias(repo_root: Path) -> set:
    deps = set()
    stdlib_modules = set(sys.stdlib_module_names) if hasattr(sys, 'stdlib_module_names') else set()
    
    for py_file in repo_root.rglob("*.py"):
        if ".venv" in str(py_file) or "planta_core" in str(py_file):
            continue
        try:
            tree = ast.parse(py_file.read_text(encoding="utf-8", errors="ignore"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        root_mod = alias.name.split(".")[0]
                        if root_mod not in stdlib_modules:
                            deps.add(root_mod)
                elif isinstance(node, ast.ImportFrom):
                    if node.module and node.level == 0:
                        root_mod = node.module.split(".")[0]
                        if root_mod not in stdlib_modules:
                            deps.add(root_mod)
        except SyntaxError:
            continue
            
    # Mapeo de nombres de importación a nombres de paquete PyPI
    mapeo_pypi = {
        "MetaTrader5": "MetaTrader5",
        "sklearn": "scikit-learn",
        "cv2": "opencv-python",
        "dotenv": "python-dotenv",
        "yaml": "PyYAML"
    }
    
    pypi_deps = set()
    for d in deps:
        pypi_deps.add(mapeo_pypi.get(d, d))
        
    return pypi_deps
```
Este script es determinista, consume 0 tokens de LLM y resuelve C5 de raíz.

### 2.3 Implementabilidad del Subconjunto Mínimo Viable de Planta (SMVP) de Track 2

Track 2 propuso podar el FSM a S1 -> S4 -> S6 y apagar los LLMs (Explorador, Red Team) hasta TRL 4.
**Veredicto Track 1:** [APROBADO CON RESTRICCIONES]. Esta poda es coherente con §16.5 (Escalabilidad por TRL) de v2.8, que establece que en TRL 1-2 solo se requieren controles ligeros.
Sin embargo, Track 2 cometió el error de podar métricas científicas (P08, Q05) argumentando que "consumen tokens". Las métricas no consumen tokens; su cálculo es Python puro ejecutado por el Oráculo. Lo que consume tokens es pedirle a un LLM que diseñe la métrica. Una vez diseñado el código (como el `wrapper_q05_proxy.py` propuesto arriba), su ejecución es costo computacional marginal.
**Decisión de Planta:** Se aprueba la poda del FSM a S1->S4->S6 para F0. Se rechaza la eliminación de Q05 y P01. Estas métricas deben instrumentarse desde el día 1 usando scripts deterministas.

---

## OBJETIVO 3: FORTALECIMIENTO BAJO ESTÁNDARES REALES (ESQUEMAS Y CONTROLES DEFINITIVOS R13)

### 3.1 Corrección Matemática Terminal: Productividad Científica (P08)

Track 2 eliminó P08. Track 3 la calculó erróneamente sumando probabilidades en R11. Track 1 R12 estableció la fórmula correcta basada en la función indicadora sobre el umbral $\alpha_{crit}$.

Se ratifica la fórmula de Track 1 R12 como estándar definitivo de la Planta:
$$P08 = \frac{\sum_{i=1}^{N} \mathbb{I}(DSR_i < \alpha_{crit})}{Tokens_{totales} / 1,000,000}$$

**Esquema JSON Definitivo para `config_producto/token_accounting.json`:**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.3_ronda13",
  "metricas_productividad": {
    "P01_throughput_experimental": {
      "formula": "experimentos_validos_completados / horas_transcurridas",
      "valor_actual": null,
      "estado": "NO_MEDIBLE",
      "tipo_umbral": "PROVISIONAL"
    },
    "P08_productividad_cientifica": {
      "formula": "descubrimientos_con_DSR_significativo / (tokens_totales / 1000000)",
      "numerador_acumulado": 0,
      "denominador_tokens": 0,
      "dsr_alpha_critico": 0.05,
      "nota_metodologica": "Función indicadora. Prohibido sumar valores DSR directamente. Refuta Track 3 R11.",
      "valor_actual": null,
      "estado": "NO_MEDIBLE",
      "tipo_umbral": "OPERATIVO"
    }
  },
  "circuit_breakers": {
    "limite_fase_f0_tokens": 25000,
    "accion_al_exceder": "ANDON_BLOQUEO_TOTAL"
  }
}
```

### 3.2 Esquema JSON Definitivo: `config_producto/registro_instancias.json` (Resolución de Colisión de Magic Numbers)

Track 2 R12 propuso mantener el Magic Number hardcodeado (`66202600`) y aislar por rama Git.
**Veredicto Track 1:** Aislar por rama Git es válido para el DUT Legacy en TRL 2. Sin embargo, para Challengers Nuevos (TRL 3+), generar Magic Numbers algorítmicamente es obligatorio para evitar colisiones (C14).

La generación determinista propuesta por Track 1 R12 (`90000000 + hash % 999999`) es aprobada, pero debe implementarse en el momento de creación del Challenger por el Constructor, inyectándolo como constante en el nuevo archivo `.py` antes de que pase por la Aduana.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.3_ronda13",
  "fecha_generacion_utc": "2026-12-29T00:00:00Z",
  "politica_magic_numbers": {
    "legacys_cuarentena": "USAR_MAGIC_EXISTENTE_EN_CODIGO_Y_AISLAR_POR_PROCESO",
    "challengers_nuevos": "GENERAR_DETERMINISTICAMENTE_E_INYECTAR_EN_CONSTRUCCION"
  },
  "instancias": {
    "DUT_GEN1_V662_LEGACY_BASELINE": {
      "dut_id": "DUT_GEN1_V662_LEGACY_BASELINE",
      "tipo": "LEGACY_BASELINE",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number_operativo": 66202600,
      "hash_sha256_actual": "PENDIENTE_CALCULO_ARCHIVERO",
      "cumple_contrato_4_rejection_logging": false,
      "metodo_medicion_q05": "WRAPPER_PROXY_SYS_MODULES",
      "estado_actual": "EN_CUARENTENA_TRL_2",
      "restricciones_ejecucion": {
        "requiere_mt5_demo": true,
        "maximo_reintentos_watchdog": 3,
        "timeout_segundos": 86400,
        "permite_modificacion_disco": false,
        "interprete_ejecucion": ".venv/Scripts/python.exe",
        "limpieza_post_mortem_mt5": true
      },
      "contrato_salida_esperado": {
        "ruta_estado": "logs/gen1_fusion_state.json",
        "ruta_heartbeat": "logs/heartbeat_gen1.txt"
      }
    },
    "PLANTILLA_CHALLENGER_NUEVO": {
      "dut_id": "CHALLENGER_{H_ID}",
      "tipo": "CHALLENGER_NUEVO",
      "archivo_ejecutor_relativo": "research/track_automatizado/bots/challenger_{H_ID}/bot_{H_ID}.py",
      "algoritmo_magic_number": "90000000 + (int(hashlib.sha256(dut_id.encode('utf-8')).hexdigest(), 16) % 999999)",
      "magic_number_operativo": "CALCULAR_EN_CONSTRUCCION",
      "cumple_contrato_4_rejection_logging": true,
      "metodo_medicion_q05": "ESCRITURA_CSV_DIRECTA_NATIVA",
      "estado_actual": "NO_GENERADO",
      "restricciones_ejecucion": {
        "permite_modificacion_disco": false,
        "directorio_trabajo_aislado": "research/track_automatizado/bots/challenger_{H_ID}/sandbox/"
      }
    }
  }
}
```

### 3.3 Esquema JSON Definitivo: `config_producto/catalogo_filtros_dut.json` (Contrato §8.4)

Este catálogo es la Fuente Única de Verdad para que el `wrapper_q05_proxy.py` traduzca los retornos internos del DUT legacy a registros CSV estandarizados.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "dut_id_compatibilidad": "DUT_GEN1_V662_LEGACY_BASELINE",
  "version_catalogo": "1.3_ronda13",
  "mapeo_retorno_a_codigo": {
    "FUERA_DIAS_PARETO": {
      "codigo_filtro": "FLT_TIME_001",
      "categoria": "RECHAZO_TEMPORAL",
      "descripcion_normativa": "Evaluación fuera de ventana horaria autorizada (Mar-Jue+VieElite)."
    },
    "FUERA_VENTANA_DUAL": {
      "codigo_filtro": "FLT_TIME_002",
      "categoria": "RECHAZO_TEMPORAL",
      "descripcion_normativa": "Hora UTC fuera de ventanas M15/M5/M30 definidas."
    },
    "VOL_DIARIA_BAJA": {
      "codigo_filtro": "FLT_VOL_001",
      "categoria": "RECHAZO_CONDICION_MERCADO",
      "descripcion_normativa": "Ratio ATR14/ATR60 diario inferior a 0.60."
    },
    "HIST_M15_INSUFICIENTE": {
      "codigo_filtro": "FLT_DATA_001",
      "categoria": "RECHAZO_DATOS",
      "descripcion_normativa": "Menos de 210 velas M15 disponibles en MT5."
    },
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {
      "codigo_filtro": "FLT_VOL_002",
      "categoria": "RECHAZO_CONDICION_MERCADO",
      "descripcion_normativa": "ATR14 en pips inferior al mínimo requerido o expansión insuficiente."
    },
    "FILTRO_RUIDO_O_VELA": {
      "codigo_filtro": "FLT_ENT_001",
      "categoria": "RECHAZO_ESTRUCTURAL",
      "descripcion_normativa": "Entropía de permutación > 0.96 o KER insuficiente o vela anómala."
    },
    "SNR_O_BANDA_BAJA": {
      "codigo_filtro": "FLT_SNR_001",
      "categoria": "RECHAZO_SEÑAL",
      "descripcion_normativa": "Relación Señal/Ruido inferior a umbral dinámico."
    },
    "SIN_CRUCE": {
      "codigo_filtro": "FLT_SIG_001",
      "categoria": "RECHAZO_SEÑAL",
      "descripcion_normativa": "Tendencia fractal indefinida o neutral (EMA20 vs EMA50)."
    },
    "MOMENTUM_DEBIL_RSI": {
      "codigo_filtro": "FLT_MOM_001",
      "categoria": "RECHAZO_CONFIRMACION",
      "descripcion_normativa": "RSI14 no confirma dirección de tendencia (<55 para BUY, >45 para SELL)."
    },
    "VIERNES_NO_ELITE": {
      "codigo_filtro": "FLT_TIME_003",
      "categoria": "RECHAZO_TEMPORAL",
      "descripcion_normativa": "Viernes sin condiciones SNR>=1.15 y R24."
    }
  }
}
```

### 3.4 Procedimiento de Rollback de Versión (§D.2 Resuelto)

Track 1 R12 dejó esto pendiente. Se define aquí el procedimiento normativo exigido por ISO 9001 §8.5.6.

1. **Reversión de Código:** `git revert --no-commit <hash_commit_fallido>`. No se usa `git reset --hard` para preservar la historia de auditoría.
2. **Operaciones Abiertas:** Si el DUT fallido dejó posiciones abiertas en MT5, el script de rollback debe ejecutar `oms_direct.manage_breakeven_direct()` o cerrar posiciones con comentario `ROLLBACK_V{N}`.
3. **Estado Persistente:** Si el schema de `logs/gen1_fusion_state.json` cambió entre v(N-1) y v(N), el rollback debe restaurar el backup `logs/gen1_fusion_state.json.bak` creado atómicamente antes del despliegue de v(N).
4. **Documentación:** Registrar en `BITACORA_KAIZEN.md` bajo el encabezado `## ROLLBACK v{N} -> v{N-1}` con timestamp, causa raíz (CAPA ID) y hash del commit de reversa.
5. **Marcaje:** El tag `v{N}_FALLIDA` se aplica en Git. El Archivero actualiza `registro_instancias.json` marcando `estado_actual: "ROLLBACK_EJECUTADO"`.

---

## OBJETIVO 4: INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT (ACOPLAMIENTO FÍSICO DETALLADO)

La Planta debe acoplarse al repositorio `XM_Forex_Scanner_Final` sin contaminar la lógica de dominio ni violar la cuarentena de producción. Se detalla la interacción exacta con cada componente físico.

### 4.1 Integración con `main.py` (Simulador/Escáner Base)

**Rol en la Planta:** `main.py` es el motor del Sistema de Estudio (TRL 3-4) para backtesting y simulación offline. No es el DUT de producción (que son los bots en `experimento_tiro_unico_500/`).
**Acoplamiento Físico:**
- El Oráculo invocará `main.py --once` mediante `subprocess.run` dentro del estado S4 (INTEGRATE) para validar que la fontanería de datos (`xm_forex/data.py`, `xm_forex/history.py`) no presenta crashes (C8).
- **Restricción Absoluta:** La Planta nunca modificará los argumentos de `argparse` de `main.py` ni alterará el flujo de `scan_once()`.
- **Lectura de Métricas:** La Planta leerá la base de datos SQLite generada (`data/forex_simulator.db`) mediante consultas `SELECT` de solo lectura usando `sqlite3.connect(DB_PATH)` independiente, para calcular métricas del Sistema de Estudio (Q13, Q15).

### 4.2 Integración con `config.json` (Fuente de Configuración Raíz)

**Rol en la Planta:** Archivo de configuración legado. Contiene defectos estructurales confirmados (keys duplicadas, mezcla de perfiles, drift de versiones C24).
**Acoplamiento Físico:**
- La Planta **no usará** `xm_forex.settings.CFG` debido a su mutabilidad global (auditada en §1.4.1).
- En su lugar, el Archivero leerá `config.json` directamente usando `json.loads(Path("config.json").read_text())` para extraer parámetros de validación (ej. `starting_balance_mxn`, `min_lot`, `contract_size`) necesarios para verificar las restricciones físicas del entorno (§2.1).
- **Validación de Coherencia:** El Oráculo ejecutará un test de integración (T18) comparando los valores de `config.json` contra los parámetros hardcodeados en `bot_gen1_fusion_v61.py` (ej. `CARTUCHO_BASE_MXN = 3000.0`). Si difieren, se levanta Andon por C23.

### 4.3 Integración con `experimento_tiro_unico_500/` (Directorio de Cuarentena del DUT)

**Rol en la Planta:** Contiene los artefactos bajo prueba (DUTs legacys y experimentos). Es el núcleo de la validación SDCA (TRL 7-8).
**Acoplamiento Físico:**
- **Cuarentena Estricta:** Ningún script de la Planta (`planta_core/`) residirá dentro de este directorio.
- **Ejecución Aislada:** Los archivos `bot_gen1_fusion_v61.py`, `bot_sprint_20x_six_sigma.py`, etc., se ejecutarán exclusivamente a través del `wrapper_q05_proxy.py` descrito en §1.2, utilizando el intérprete `.venv/Scripts/python.exe` (resolviendo C6).
- **Lectura de Estado:** La Planta leerá los archivos de estado (`estado_demo_m5.json`, `logs/gen1_fusion_state.json`, `logs/sprint_20x_state.json`) para verificar la persistencia atómica (Contrato 3, C10). El Oráculo validará que los contadores no retroceden tras un reinicio simulado (T08).
- **Prohibición de Modificación:** La Planta no escribirá ni modificará ningún archivo `.py` dentro de `experimento_tiro_unico_500/`.

### 4.4 Integración con `logs/` (Telemetría y Evidencia)

**Rol en la Planta:** Directorio de salida para evidencia verificable (§16.10).
**Acoplamiento Físico:**
- **`logs/rechazos.csv`:** Será escrito exclusivamente por el `wrapper_q05_proxy.py` (para legacys) o nativamente por los Challengers nuevos. Cumplirá estrictamente el esquema §8.4.
- **`logs/heartbeat_gen1.txt`:** Leído por el Oráculo para verificar frescura (C9, H1). El test T22 validará que el timestamp dentro del heartbeat no excede el umbral de antigüedad respecto al reloj UTC del sistema.
- **Archivos JSON de Estado:** `bellman_policy_250.json`, `boveda_pareto.json`, `evt_quantile_calib.json`, `hawkes_calib_3x3.json`, `spc_baseline.json`. Estos archivos contienen calibraciones matemáticas del DUT. La Planta los tratará como artefactos inmutables durante una corrida SDCA. Cualquier cambio en sus hashes SHA-256 durante una fase de congelamiento disparará un Andon Clase C0 (Violación de integridad de parámetros).
- **`logs/matriz_trazabilidad_normativa.json`:** Escrito y mantenido por el Archivero.
- **`logs/capa/`, `logs/msa/`, `logs/cambios/`:** Directorios creados por los procesos transversales P01, P02, P03.

### 4.5 Integración con `tests/` (Regression Suite)

**Rol en la Planta:** Contiene la evidencia de validación TRL 3-4.
**Acoplamiento Físico:**
- **`tests/test_etapa5.py`:** Este archivo contiene pruebas de fontanería con datos sintéticos. La Planta lo adopta como la base del Nivel 2 (Unit) de la Regression Suite (§B.26).
- **Corrección de Mutabilidad:** El Oráculo detectó que `test_pip_value_crosses_micro` muta `risk.CFG` globalmente. Aunque lo restaura en un bloque `finally`, si el test crashea antes, corrompe el estado global. La Planta exige que este test se refactorice para usar `unittest.mock.patch.dict` en lugar de mutación directa, garantizando aislamiento (Poka-Yoke).
- **Ejecución:** El Oráculo ejecutará `pytest tests/test_etapa5.py -v --tb=short` como Gate de salida de TRL 4. Si falla un solo test, la promoción se bloquea (§7.3).
- **Ausencia de Tests de Producción (C25):** No existen tests para `bot_gen1_fusion_v61.py`. La Planta generará `tests/test_dut_legacy_smoke.py` implementando T01-T04 mediante el runner definido en §3.3 de Track 2 (corregido con limpieza de MT5).

### 4.6 Integración con `research/aduana_archivero.py` (Componente Archivero)

**Rol en la Planta:** Es el componente Python determinista que ejecuta el Rol de Archivero (§6.1). Actúa como Gate S3/S4.
**Acoplamiento Físico:**
- **`auditar_codigo_candidato(ruta_py)`:** Esta función implementa el candado AST (Contrato 2 del DUT). Busca look-ahead bias (`.shift(-N)`) y violaciones de aislamiento.
  - *Mejora Exigida por Track 1:* La búsqueda de look-ahead bias actual usa `re.search(r"\[\s*[a-zA-Z_]\w*\s*\+\s*[1-9]\d*\s*\]", codigo)`. Esto genera falsos positivos masivos (ej. `array[i + 1]` en un bucle forward es causal y válido). La Planta exige reemplazar esta regex por un análisis AST estricto que verifique si el índice futuro se usa para calcular una señal en el tiempo `t`.
- **`evaluar_spec_salida(metricas)`:** Evalúa métricas contra umbrales.
  - *Alineación con v2.8:* Los umbrales hardcodeados en `SPEC_SALIDA` (ej. `"PF_OOS": (">=", 3.5)`) violan §10.1 y §15.8, que dictan que los umbrales operativos deben leerse de `logs/objetivos_operador.json`. La función debe modificarse para aceptar un diccionario de umbrales inyectado, leído por el Archivero desde el archivo del Operador, en lugar de usar constantes internas.
- **`registrar_hipotesis(...)`:** Incrementa `n_trials`.
  - *Defecto de Concurrencia:* Lee, incrementa y escribe `registro_hipotesis.json` sin bloqueo de archivo (file lock). Si dos tracks (manual y automatizado) registran simultáneamente, habrá condición de carrera y pérdida de conteo. La Planta exige implementar `fcntl.flock` (Linux) o `msvcrt.locking` (Windows) durante la operación de escritura.
- **`publicar_hallazgo(...)`:** Escribe en `indice_resultados.json`. Requiere la misma protección de concurrencia.

### 4.7 Matriz de Interacciones Prohibidas (Cuarentena)

Para garantizar la pureza de la Planta, se definen las interacciones terminantemente prohibidas:

| Componente Planta | Componente Repositorio | Interacción Prohibida | Razón Normativa |
| :--- | :--- | :--- | :--- |
| `planta_core/orquestador_sidecar.py` | `xm_forex/*` | `import xm_forex.*` | Mutabilidad global de `CFG` (C22/C23). |
| `planta_core/t01_t04_runner.py` | `config.json` | Escritura/Modificación | La configuración es input inmutable del Operador. |
| `research/aduana_archivero.py` | `experimento_tiro_unico_500/*.py` | Modificación de código fuente | Violación de Contrato 5 (Aislamiento) y Cuarentena. |
| Cualquier script Planta | `main.py` | Ejecución con flags no documentados | Riesgo de alterar estado de BD compartida. |
| Cualquier script Planta | `mt5_ea/XM_Bridge_Executor.mq5` | Lectura/Escritura | Dominio MQL5 fuera del alcance de validación Python de la Planta. |

---

## CONCLUSIÓN Y PRÓXIMO PASO OPERATIVO (FASE F0)

[DECISIÓN DE PLANTA]

La Ronda 13 ha demostrado empíricamente que la solución de "Interceptación Pasiva de Stdout" propuesta por Track 2 R12 es físicamente inviable para medir Q05 en el DUT legacy debido a la arquitectura de bucles silenciosos y `time.sleep(10.0)` en `bot_gen1_fusion_v61.py`. Asimismo, se ha confirmado la ausencia de Track 3, activando los protocolos de contingencia P05.

La única arquitectura viable que respeta la cuarentena de producción (sin tocar disco), evita la corrupción de memoria (sin `exec()` sobre imports bloqueantes) y resuelve la ceguera del Sidecar es el **Wrapper de Inyección de Dependencias vía `sys.modules`** combinado con el **Catálogo de Filtros Externo** (`catalogo_filtros_dut.json`).

**Próximo Paso Físico (Asignación al Constructor Alterno / Proveedor B):**
1. Construir `planta_core/wrapper_q05_proxy.py` implementando el patrón Proxy de Módulo.
2. Construir `planta_core/t01_t04_runner.py` integrando la limpieza post-mortem de `terminal64.exe`.
3. Generar `config_producto/catalogo_filtros_dut.json` y `config_producto/registro_instancias.json` usando los esquemas exactos emitidos en este documento.
4. Ejecutar T01-T04 sobre `bot_gen1_fusion_v61.py` en entorno Sandbox.
5. Presupuesto máximo autorizado para esta construcción: 25,000 tokens (Circuit Breaker Lean aprobado).

Fin del Informe de Auditoría Track 1, Iteración 13.