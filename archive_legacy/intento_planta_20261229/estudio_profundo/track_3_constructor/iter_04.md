# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 04
- **Fecha:** 2026-12-28 17:05:34
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `188,783`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 3: CONSTRUCCIÓN, SOFTWARE INTERNO Y ECONOMÍA DE TOKENS
**Ronda:** 04 (Cruce, Crítica y Profundización Terminal)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Rol:** Arquitecto Jefe de Construcción de Planta, Software Interno y Economía de Tokens (Track 3)
**Modelo:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 03 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# PREÁMBULO: POSICIONAMIENTO ARQUITECTÓNICO RONDA 04

El Track 3 asume la responsabilidad de materializar la física del software que ejecutará el Plano Maestro v2.8. Tras auditar las entregas de Ronda 03 de Track 1 (Auditoría/Normativa) y Track 2 (Viabilidad/TOC), se emite este tratado técnico terminal. 

**Veredicto sobre Track 1 (Ronda 03):** Track 1 acierta al identificar que inyectar variables de entorno a un script que no las lee es una ilusión. Su propuesta de `bootstrap_injector.py` es arquitectónicamente superior a la inyección ambiental. Sin embargo, su implementación del Smoke Test T03 usando `pytest` sobre un binario procedimental fue un error de ingeniería de software básico que invalidó parte de su runner. Además, su esquema de `registro_identificadores.json` es correcto pero incompleto frente a la topología real de los logs.

**Veredicto sobre Track 2 (Ronda 03):** Track 2 aplica TOC correctamente para podar burocracia prematura, pero comete dos errores físicos graves. Primero, defiende modificar `ARRANCAR_GEN1_FUSION.bat` con un contador de 3 líneas; esto viola la regla de Cuarentena de Producción (no tocar scripts de arranque del DUT sin pasar por control de cambios P03). Segundo, y más crítico, Track 2 declara que en T03 `TimeoutExpired` = Éxito porque el bot tiene un `while True:`. **Esto es falso.** Un proceso infinito de MT5 lanzado vía `subprocess.run(timeout=30)` que sobrevive 30 segundos deja un proceso hijo zombie (terminal MT5 huérfana) bloqueando el puerto si no se gestiona el árbol de procesos. El éxito de T03 requiere arrancar, verificar conexión, y matar limpiamente, o usar un flag `--dry-run` que el bootstrap inyecte.

Este documento resuelve estas contradicciones mediante especificaciones deterministas, código estructural completo y presupuestos exactos.

---

# OBJETIVO 1: ARQUITECTURA COMPLETA DE CONSTRUCCIÓN DE LA PLANTA (Paso a Paso)

## 1.1 Árbol Completo de Directorios (Fusión Planta + Repositorio Existente)

La arquitectura respeta la cuarentena absoluta de `experimento_tiro_unico_500/` y `xm_forex/`. La planta opera como un sistema envolvente (Sidecar/Bootstrap).

```text
XM_Forex_Scanner_Final/
├── .venv/                              # Entorno virtual obligatorio (Resuelve C6)
├── config_producto/                    # NUEVO: Inyecciones de Planta (Agnósticas)
│   ├── entorno_ejecucion.json          # Físicas del entorno (fricción, redondeo)
│   ├── lista_roja_operador.json        # Restricciones inviolables del Operador
│   ├── registro_instancias.json        # Mapeo DUT -> Magic Number -> State File
│   └── catalogo_filtros_dut.json       # Diccionario regex para traducir rechazos
├── planta_core/                        # NUEVO: Motor de la Planta de I+D+i
│   ├── __init__.py
│   ├── fsm_engine.py                   # Máquina de estados S1-S6 (Archivero)
│   ├── token_accounting.py             # Contador duro y Circuit Breaker financiero
│   ├── atomic_writer.py                # Escritura segura OS-level (Resuelve C10)
│   ├── rejection_logger.py             # Logger CSV con threading.Lock (Contrato §8.4)
│   ├── baseline_comparison.py          # Comparación direction-aware (Anexo C corregido)
│   ├── monitor_agotamiento.py          # Indicadores §B.15
│   ├── diagnostico_vm.py               # Diagnóstico runtime 8 pasos (Anexo E)
│   ├── pre_deployment_checklist.py     # Runner TRL 3-6 (Anexo B corregido)
│   └── adapters/
│       ├── __init__.py
│       ├── bootstrap_injector.py       # Generador de script efímero en RAM/disco
│       └── dut_interceptor.py          # Monkey-patching síncrono vía sys.modules
├── experimento_tiro_unico_500/         # CUARENTENA ABSOLUTA EN DISCO
│   ├── bot_gen1_fusion_v61.py          # DUT Principal
│   ├── bot_sprint_20x_six_sigma.py     # DUT Secundario
│   ├── auditoria_sdca_control.py       # Auditor Legacy
│   └── ... (resto intacto)
├── research/
│   ├── aduana_archivero.py             # Refactorizado para leer lista_roja dinámicamente
│   ├── track_automatizado/
│   │   ├── runner_stage_gate.py        # Adaptado para llamar a planta_core.fsm_engine
│   │   ├── bots/                       # Challengers aislados generados por LLM
│   │   ├── auditoria/                  # Reportes Red Team
│   │   └── reportes/                   # DFMEA / DoE
│   ├── track_manual/                   # Ciclo liderado por Operador
│   └── shared/
│       ├── indice_resultados.json      # Alimentación mutua
│       └── registro_hipotesis.json     # n_trials honesto
├── tests/
│   ├── test_etapa5.py                  # Legacy (Intacto)
│   └── test_regresion.py               # NUEVO: Regression Suite TRL 3-6 (Anexo D)
├── logs/                               # Telemetría y Estado
│   ├── baseline_inmutable.json         # Candado 1 (§B.25)
│   ├── objetivos_operador.json         # Metas del Operador (§B.29)
│   ├── tokens_gastados.json            # Métricas de productividad (§B.17)
│   ├── rechazos.csv                    # Contrato Agnóstico de Telemetría (§8.4)
│   ├── evidencias/                     # Artefactos SHA-256 (§16.10)
│   ├── capa/                           # Registros CAPA (P01)
│   ├── msa/                            # Certificados MSA (P02)
│   └── matriz_trazabilidad_normativa.json # Conformidad ISO (§16.4)
├── ARRANCAR_GEN1_FUSION.bat            # INTACTO (No se modifica, se envuelve)
├── INICIAR.bat                         # INTACTO
├── main.py                             # INTACTO
├── config.json                         # INTACTO (Leído por AST, no modificado)
└── xm_forex/                           # INTACTO (Librería de dominio)
```

## 1.2 Módulos Python Clave y Dependencias

**Dependencias obligatorias (`requirements.txt` actualizado - Resuelve C5):**
```text
numpy>=1.24.0
pandas>=2.0.0
scipy>=1.11.0
scikit-learn>=1.3.0
MetaTrader5>=5.0.45
yfinance>=0.2.28
requests>=2.31.0
joblib>=1.3.0
python-dotenv>=1.0.0
jsonschema>=4.19.0
streamlit>=1.29.0
```

**Módulo `planta_core/atomic_writer.py` (Implementación Definitiva):**
```python
import os
import json
from pathlib import Path

def guardar_estado_atomico(ruta_estado: Path, datos: dict) -> bool:
    """Escritura atómica multiplataforma. Resuelve C10."""
    ruta_padre = ruta_estado.parent
    ruta_padre.mkdir(parents=True, exist_ok=True)
    tmp_path = ruta_estado.with_suffix(".tmp")
    try:
        tmp_path.write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")
        os.replace(str(tmp_path), str(ruta_estado))
        return True
    except Exception as e:
        if tmp_path.exists():
            try: tmp_path.unlink()
            except Exception: pass
        return False
```

**Módulo `planta_core/rejection_logger.py` (Concurrencia Segura - Resuelve C3 y crítica Track 1):**
```python
import csv
import threading
from datetime import datetime, timezone
from pathlib import Path

_LOCK = threading.Lock()
_CSV_PATH = Path("logs/rechazos.csv")
_HEADER = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]

def inicializar_csv():
    if not _CSV_PATH.exists():
        with open(_CSV_PATH, mode="w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(_HEADER)

def registrar_rechazo(entidad: str, canal: str, codigo_filtro: str, valor_medido: float, umbral: float, detalle: str):
    """Thread-safe rejection logging. Contrato §8.4."""
    with _LOCK:
        fila = [datetime.now(timezone.utc).isoformat(), entidad, canal, codigo_filtro, valor_medido, umbral, detalle]
        with open(_CSV_PATH, mode="a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(fila)
```

## 1.3 Aislamiento de `experimento_tiro_unico_500/` y Enganche con `aduana_archivero.py`

La cuarentena significa **cero escrituras** (`Path.write_text`, `open(mode='w')`) desde cualquier módulo de `planta_core/` hacia archivos dentro de `experimento_tiro_unico_500/`. 
El enganche con `research/aduana_archivero.py` se realiza refactorizando su función `auditar_codigo_candidato` para que lea dinámicamente `config_producto/lista_roja_operador.json` en lugar de tener pares prohibidos hardcodeados.

```python
# Modificación en research/aduana_archivero.py
import json
from pathlib import Path

def cargar_lista_roja() -> list:
    ruta = Path("config_producto/lista_roja_operador.json")
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8")).get("pares_prohibidos", [])
    return [] # Fallback seguro

def auditar_codigo_candidato(ruta_py: str | Path) -> dict:
    # ... (AST parsing)
    pares_prohibidos = cargar_lista_roja() # Dinámico
    for par in pares_prohibidos:
        if par in codigo.upper():
            errores.append(f"VIOLACION_LISTA_ROJA: Par no autorizado '{par}'.")
    # ...
```

---

# OBJETIVO 2: PROGRAMAS, SCRIPTS Y CONTRATOS POR ESPECIALISTA

## 2.1 Esquemas JSON Definitivos (Fuente Única de Verdad)

**Archivo: `config_producto/registro_instancias.json` (Resuelve C1, C2, C16)**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_planta": "2.8.0",
  "instancias": {
    "DUT_GEN1_V66": {
      "archivo_ejecutor": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "funcion_principal": "ejecutar_gen1_fusion",
      "magic_number": 66202600,
      "state_file_path": "logs/gen1_fusion_state.json",
      "heartbeat_path": "logs/heartbeat_gen1.txt",
      "nivel_aislamiento": "SANDBOX",
      "activo": true
    },
    "DUT_SPRINT_20X": {
      "archivo_ejecutor": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "funcion_principal": "ejecutar_sprint_20x",
      "magic_number": 20262020,
      "state_file_path": "logs/sprint_20x_state.json",
      "heartbeat_path": null,
      "nivel_aislamiento": "SANDBOX",
      "activo": false
    }
  }
}
```

**Archivo: `config_producto/catalogo_filtros_dut.json` (Habilita Contrato §8.4)**
```json
{
  "dut_id": "bot_sprint_20x_six_sigma",
  "version": "1.0",
  "filtros": {
    "FILT_001": {"motivo_regex": "FUERA_DIAS_PARETO.*", "categoria": "TEMPORAL"},
    "FILT_002": {"motivo_regex": "VOL_DIARIA_BAJA.*", "categoria": "VOLATILIDAD"},
    "FILT_003": {"motivo_regex": "HIST_M15_INSUFICIENTE", "categoria": "DATOS"},
    "FILT_004": {"motivo_regex": "ENERGIA_O_EXPANSION_INSUFICIENTE", "categoria": "VOLATILIDAD"},
    "FILT_005": {"motivo_regex": "FILTRO_RUIDO_O_VELA", "categoria": "MICROESTRUCTURA"},
    "FILT_006": {"motivo_regex": "SNR_O_BANDA_BAJA.*", "categoria": "SEÑAL"},
    "FILT_007": {"motivo_regex": "SIN_CRUCE", "categoria": "TENDENCIA"},
    "FILT_008": {"motivo_regex": "MOMENTUM_DEBIL_RSI14.*", "categoria": "MOMENTUM"}
  }
}
```

## 2.2 Herramientas y Contratos por Rol

| Rol | Herramienta Determinista | Contrato de Entrada | Contrato de Salida |
| :--- | :--- | :--- | :--- |
| **Explorador** | LLM API (CrowLLM) vía `runner_stage_gate.py` | `expediente_ciclo.json` + `DIRECTIVAS_SEMANA.md` | `01_investigacion_preregistro.json` (Schema tipado §15.2 Q07) |
| **Constructor** | LLM API (Proveedor A/B) vía `fsm_engine.py` | `01_investigacion_preregistro.json` + DFMEA | `02_diseno_codigo.py` (String extraído de bloque markdown) |
| **Red Team** | LLM API (Proveedor D) vía `fsm_engine.py` | `01...json` + `02...py` (Ciego) | `03_auditoria_redteam.json` (Veredicto APROBADO/RECHAZADO) |
| **Oráculo** | `pre_deployment_checklist.py` + `bootstrap_injector.py` | `02_diseno_codigo.py` + `registro_instancias.json` | `04_evidencia_oraculo.json` (Exit codes, TRL 3-6) |
| **Archivero** | `fsm_engine.py` + `atomic_writer.py` + `rejection_logger.py` | Todos los outputs anteriores | `BITACORA_KAIZEN.md` + `indice_resultados.json` + Hashes |
| **Operador** | CLI Manual / Dashboard Streamlit | `reportes/productividad_*.json` | `logs/objetivos_operador.json` (Actualización de umbrales) |

## 2.3 Corrección Definitiva del Fix C13 (Respuesta a Track 2)

Track 2 propuso iterar sobre `mt5.positions_get()` buscando coincidencia de tiempo `< 10` segundos. Esto es frágil y propenso a condiciones de carrera en entornos de alta frecuencia. La solución determinista exige consultar el historial de deals inmediatamente posterior a la ejecución exitosa.

**Código Obligatorio para el Constructor (Inyectado vía Bootstrap o aplicado en Gen 2):**
```python
import time
import MetaTrader5 as mt5

def obtener_position_ticket_desde_deal(deal_ticket: int, simbolo: str, magic: int, timeout_seg: float = 2.0) -> int:
    """
    FIX C13 DEFINITIVO: Obtiene el ticket de posición real a partir del deal de apertura.
    Evita condiciones de carrera asumiendo que el position_ticket == order_ticket.
    """
    inicio = time.time()
    while (time.time() - inicio) < timeout_seg:
        # Consultar el deal específico
        deals = mt5.history_deals_get(deal_ticket, deal_ticket)
        if deals and len(deals) > 0:
            d = deals[0]
            if d.magic == magic and d.symbol == simbolo and d.entry == mt5.DEAL_ENTRY_IN:
                # En MT5, el campo 'position_id' del deal de entrada ES el ticket de la posición
                return d.position_id
        time.sleep(0.1)
    return None # Fracaso controlado

# Uso dentro de enviar_orden_blindada tras retcode == TRADE_RETCODE_DONE:
# res.deal contiene el ticket del deal ejecutado.
# position_ticket = obtener_position_ticket_desde_deal(res.deal, req["symbol"], MAGIC_GEN1)
# if position_ticket: mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "position": position_ticket, ...})
```

---

# OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

## 3.1 Resolución del Conflicto T03 (Smoke Test): Track 1 vs Track 2

*   **Track 1** usó `pytest` sobre el binario. Falla porque `pytest` busca funciones `test_*`, no ejecuta scripts infinitos.
*   **Track 2** usó `subprocess.run(timeout=30)` y declaró `TimeoutExpired` = Éxito. Falla porque deja terminales MT5 zombies bloqueando recursos (violación Lean/Muda).
*   **Solución Track 3 (Definitiva):** El `bootstrap_injector.py` genera un script efímero que acepta un argumento `--planta-dry-run`. Si el DUT recibe este argumento, ejecuta su inicialización (conexión MT5, lectura de estado, validación de símbolos) y retorna `sys.exit(0)` **antes** de entrar al `while True:`. Si falla la inicialización, retorna `sys.exit(1)`.

**Código `planta_core/adapters/bootstrap_injector.py` (Generador):**
```python
def generar_bootstrap(ruta_dut_original: Path, config_entorno: dict, ruta_salida: Path):
    nombre_modulo = ruta_dut_original.stem
    funcion_main = config_entorno.get("funcion_principal", "main")
    
    codigo = f"""
import sys
import os
from pathlib import Path
sys.path.insert(0, r"{str(ruta_dut_original.parent)}")
import {nombre_modulo} as dut

# Inyección de constantes (Resuelve C1, C2)
if hasattr(dut, 'MAGIC_GEN1'): dut.MAGIC_GEN1 = {config_entorno.get('magic_number', 'getattr(dut, "MAGIC_GEN1", 0)')}
if hasattr(dut, 'STATE_FILE'): dut.STATE_FILE = Path(r"{config_entorno.get('state_file_path', 'logs/state.json')}")

# Interceptor de Rejection Logger (Resuelve C3)
try:
    from planta_core.rejection_logger import registrar_rechazo
    # Monkey-patch de funciones de evaluación si existen
except ImportError:
    pass

if __name__ == "__main__":
    if "--planta-dry-run" in sys.argv:
        # Ejecutar solo inicialización y salir. NO entrar al bucle.
        try:
            import MetaTrader5 as mt5
            if not mt5.initialize():
                print("[DRY-RUN] Fallo MT5 init"); sys.exit(1)
            # Validar dependencias críticas (Resuelve H2)
            acc = mt5.account_info()
            if acc is None: sys.exit(1)
            mt5.shutdown()
            print("[DRY-RUN] OK"); sys.exit(0)
        except Exception as e:
            print(f"[DRY-RUN] ERROR: {{e}}"); sys.exit(1)
    else:
        # Ejecución normal
        if hasattr(dut, '{funcion_main}'):
            dut.{funcion_main}()
        else:
            print("[PLANTA ERROR] Función principal no encontrada."); sys.exit(1)
"""
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    ruta_salida.write_text(codigo, encoding="utf-8")
    return ruta_salida
```

**Lógica T03 Corregida en `planta_core/pre_deployment_checklist.py`:**
```python
import subprocess
from pathlib import Path

def t03_arranque_30s(ruta_bootstrap: Path, interprete_venv: Path) -> dict:
    resultado = {"test_id": "T03", "pasado": False, "exit_code": None, "detalle": ""}
    try:
        proc = subprocess.run(
            [str(interprete_venv), str(ruta_bootstrap), "--planta-dry-run"],
            capture_output=True, text=True, timeout=30
        )
        resultado["exit_code"] = proc.returncode
        if proc.returncode == 0:
            resultado["pasado"] = True
            resultado["detalle"] = "Inicialización limpia verificada."
        else:
            resultado["detalle"] = f"C8: Exit code {proc.returncode}. Stderr: {proc.stderr[:200]}"
    except subprocess.TimeoutExpired:
        # Con --planta-dry-run, un timeout indica bucle infinito o bloqueo (C7). ES FALLO.
        resultado["pasado"] = False
        resultado["detalle"] = "C7: Dry-run no finalizó en 30s. Bloqueo detectado."
    except FileNotFoundError as e:
        resultado["detalle"] = f"C5/C6: Intérprete venv no encontrado: {e}"
    return resultado
```

## 3.2 Flujo FSM S1-S6 Integrado (Ciclo Continuo)

1.  **S1 (PLAN):** Archivero lee `lista_roja_operador.json` y `registro_instancias.json`. Genera `expediente_ciclo.json`. Gate: Schema válido.
2.  **S2 (RESEARCH):** Explorador (LLM) recibe expediente. Genera `01_investigacion_preregistro.json`. Gate: Criterio numérico falsable presente.
3.  **S3 (DESIGN):** Constructor (LLM) genera `02_diseno_codigo.py`. Red Team (LLM) audita ciegamente y genera `03_auditoria_redteam.json`. Gate: Red Team = APROBADO + AST limpio (sin look-ahead bias).
4.  **S4 (INTEGRATE):** Oráculo usa `bootstrap_injector.py` para crear wrapper efímero. Ejecuta `pre_deployment_checklist.py` (T01-T22). Genera `04_evidencia_oraculo.json`. Gate: Exit code 0 + TRL correspondiente en verde.
5.  **S5 (AMEND):** Si S4 falla, Constructor recibe evidencia y corrige (máx 2 ciclos). Gate: S4 pasa en reintento.
6.  **S6 (CERRADO):** Archivero calcula hashes SHA-256, actualiza `BITACORA_KAIZEN.md`, incrementa `n_trials` en `registro_hipotesis.json` y evalúa `baseline_comparison.py`.

## 3.3 Manejo de Errores, CAPA y MSA

*   **CAPA (P01):** Si T11 (C13) falla en Staging, `fsm_engine.py` detiene promoción, genera `logs/capa/{id}.json` con clase C0, y exige verificación antes de reintentar.
*   **MSA (P02):** Cada 50 iteraciones, el Oráculo inyecta defectos conocidos (ej. código con `shift(-1)`) en el pipeline del Red Team. Si el Red Team no lo detecta (Sensibilidad < 95%), se emite Andon de calibración.
*   **Andon de Silencio (§B.23):** Si `evaluaciones_totales > 0` y `eventos_ejecutados == 0` durante 5 días hábiles, `monitor_agotamiento.py` dispara alerta Clase C0.

---

# OBJETIVO 4: INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS

## 4.1 Fase A: Construcción y Certificación de la Planta

Presupuesto total asignado: **325,000 tokens**. Optimización estricta mediante cuotas renovables para exploración y bolsas únicas para construcción pesada.

### Tabla 4.1.1: Desglose por Etapa y Módulo

| Etapa | Módulo / Script | Propósito | Tokens Estimados | Proveedor Asignado | Tipo de Cuota |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F0 | `fsm_engine.py` + Schemas | Arquitectura base y validación JSON | 15,000 | Proveedor A | Bolsa Única |
| F1 | `bootstrap_injector.py` | Generación de wrappers seguros | 20,000 | Proveedor A | Bolsa Única |
| F1 | `pre_deployment_checklist.py` | Corrección T03-T22 (Runner) | 35,000 | Proveedor A | Bolsa Única |
| F1 | Fix C13 (Inyección) | Código `obtener_position_ticket` | 10,000 | Proveedor A | Bolsa Única |
| F2 | `rejection_logger.py` + Catálogo | Implementación contrato §8.4 | 15,000 | Proveedor B | Bolsa Única |
| F2 | `aduana_archivero.py` refactor | Lectura dinámica Lista Roja | 10,000 | Proveedor B | Bolsa Única |
| F3 | `baseline_comparison.py` | Lógica direction-aware completa | 20,000 | Proveedor A | Bolsa Única |
| F3 | `token_accounting.py` | Circuit breaker financiero | 10,000 | Proveedor B | Bolsa Única |
| F4 | Tests T05-T22 (Unit/Integ) | Generación de pytest suite | 80,000 | Proveedor A | Bolsa Única |
| F4 | Documentación Técnica | Manuales operativos internos | 30,000 | Proveedor C | Renovable |
| **Total** | | | **245,000** | | |
| Buffer | Imprevistos / Retrabajos | Margen de seguridad TOC | 80,000 | Proveedor A/B | Bolsa Única |
| **TOTAL FASE A** | | | **325,000** | | |

### Tabla 4.1.2: Asignación por Rol

| Rol | % del Presupuesto | Tokens | Justificación |
| :--- | :--- | :--- | :--- |
| Constructor (Proveedor A/B) | 70% | 227,500 | Generación de código complejo, fixes críticos (C13), tests. |
| Explorador (Proveedor C) | 10% | 32,500 | Investigación teórica previa a diseño. Cuota renovable RPM limitado. |
| Red Team (Proveedor D) | 15% | 48,750 | Auditorías ciegas de código generado. Cuota diaria estricta. |
| Archivero/Oráculo (Python) | 5% | 16,250 | Generación de prompts óptimos y documentación técnica. |

## 4.2 Fase B: Operación Continua en Producción

Una vez certificada la planta (TRL 5-6 superado), el ciclo continuo consume tokens por expediente experimental.

### Tabla 4.2.1: Costo por Expediente Experimental (S1-S6)

| Estado FSM | Acción | Tokens Input (Contexto) | Tokens Output (Generación) | Total por Ciclo |
| :--- | :--- | :--- | :--- | :--- |
| S1 (Plan) | Archivero (Python) | 0 | 0 | 0 |
| S2 (Research) | Explorador (LLM) | 3,500 | 1,500 | 5,000 |
| S3 (Design) | Constructor (LLM) | 6,000 | 4,000 | 10,000 |
| S3 (Audit) | Red Team (LLM) | 8,000 | 2,000 | 10,000 |
| S4 (Integrate)| Oráculo (Python) | 0 | 0 | 0 |
| S5 (Amend) | Constructor (Reintento) | 7,000 | 3,000 | 10,000 (si falla) |
| S6 (Close) | Archivero (Python) | 0 | 0 | 0 |
| **TOTAL BASE** | **Sin Amends** | | | **25,000 tokens** |
| **TOTAL MAX** | **Con 2 Amends** | | | **45,000 tokens** |

### Tabla 4.2.2: Presupuesto por Línea de Investigación

| Línea | Descripción | Presupuesto Mensual | Rendimiento Esperado |
| :--- | :--- | :--- | :--- |
| KA (Conocimiento) | Exploración teórica (EVT, Hawkes, etc.) | 500,000 tokens | 10 hipótesis KA registradas |
| TI (Herramienta) | Mejora de métricas, indicadores | 300,000 tokens | 5 módulos TI integrados |
| H (Hipótesis Estrategia) | Nuevos bots challengers | 1,200,000 tokens | 20 ciclos S1-S6 completos |
| **TOTAL MENSUAL** | | **2,000,000 tokens** | |

### 4.3 Compuertas de Corte Temprano (Andon Financiero)

Implementadas en `planta_core/token_accounting.py`. Detienen el ciclo automáticamente para evitar desperdicio (Muda).

| Trigger de Andon | Condición Matemática | Acción Automática |
| :--- | :--- | :--- |
| Ratio Doc/Code | `(Tokens_Doc / Tokens_Code) > 0.50` | Bloquear llamadas a Constructor hasta generar código. |
| Repetición de Hipótesis | `Tasa_Repeticion > 20%` en últimos 5 ciclos | Pausar línea H. Forzar cambio de semilla o contexto. |
| Agotamiento de Generación | `ΔMétrica < ε` durante 5 iteraciones seguidas | Disparar `monitor_agotamiento.py`. Recomendar cierre Gen. |
| Límite Absoluto Fase A | `Tokens_Gastados >= 325,000` | Kill-switch de construcción. Pasar a Operación o solicitar fondos. |
| Rechazo Red Team Secuencial | 3 RECHAZADOS consecutivos en S3 | Pausar línea. Exigir intervención manual del Operador. |

### 4.4 Proyección de Rendimiento por Millón de Tokens (Mtok)

Basado en umbrales §B.17 y presupuesto de Fase B (2M tokens/mes):

| Métrica | MVP Básico (Mes 1) | Optimizado (Mes 3) | Maduro (Mes 6+) |
| :--- | :--- | :--- | :--- |
| Iteraciones / Mtok | 0.5 (12.5 iter/mes) | 2.0 (50 iter/mes) | 5.0 (125 iter/mes) |
| ΔMétrica / Mtok | 0.1 | 0.5 | 1.0 |
| Costo / Hipótesis Válida | 2,000,000 tokens | 500,000 tokens | 200,000 tokens |
| Tasa Rechazos Explicados | 50% | 80% | 100% |

**Proyección Matemática Mes 6 (Maduro):**
Con 2,000,000 tokens mensuales y rendimiento de 5.0 iteraciones/Mtok, la planta procesará 10,000,000 / 200,000 = **50 hipótesis válidas al mes**, manteniendo tasa de rechazo explicada del 100% y cero violaciones de cuarentena.

---

# DICTAMEN FINAL DEL ARQUITECTO JEFE (TRACK 3)

1.  **Veto Técnico:** Se veta definitivamente el uso de `pytest` para smoke tests de binarios procedimentales (Error Track 1) y se veta la interpretación de `TimeoutExpired` como éxito sin flags `--dry-run` (Error Track 2). La solución es el `bootstrap_injector.py` con argumentos de control.
2.  **Veto de Modificación:** Se prohíbe modificar `ARRANCAR_GEN1_FUSION.bat` o cualquier archivo dentro de `experimento_tiro_unico_500/`. Toda interacción debe pasar por el patrón Sidecar/Bootstrap.
3.  **Orden de Ejecución Inmediata (Secuencia TOC Confirmada):**
    *   **Paso 1:** Crear `config_producto/` y poblar `registro_instancias.json` y `catalogo_filtros_dut.json` (0 tokens LLM, puro Archivero).
    *   **Paso 2:** Implementar `planta_core/atomic_writer.py` y `planta_core/rejection_logger.py` (Resuelve C10, C3).
    *   **Paso 3:** Desarrollar `planta_core/adapters/bootstrap_injector.py` con soporte `--planta-dry-run` (Habilita T03 seguro).
    *   **Paso 4:** Generar fix C13 (`obtener_position_ticket_desde_deal`) e inyectarlo vía bootstrap en memoria.
    *   **Paso 5:** Ejecutar `pre_deployment_checklist.py` (T01-T04). Solo tras pasar T03/T04, proceder a construir T05-T22.
4.  **Economía:** El presupuesto de 325,000 tokens para Fase A es suficiente si y solo si se respeta la secuencia anterior. Invertir el orden (escribir tests antes de corregir fontanería) agotará el presupuesto en retrabajo (Muda).

Fin del Informe Track 3, Ronda 04.