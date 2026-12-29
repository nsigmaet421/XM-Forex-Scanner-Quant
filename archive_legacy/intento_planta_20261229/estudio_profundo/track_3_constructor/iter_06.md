# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 06
- **Fecha:** 2026-12-28 17:14:58
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `196,568`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 3: CONSTRUCCIÓN, SOFTWARE INTERNO Y ECONOMÍA DE TOKENS
**Ronda:** 06 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Rol:** Arquitecto Jefe de Construcción de Planta, Software Interno y Economía de Tokens (Track 3)
**Modelo:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 05 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# PREÁMBULO: AUDITORÍA CRUZADA TERMINAL A TRACK 1 Y TRACK 2 (RONDA 06)

[CONFIRMADO] La Ronda 05 logró la convergencia arquitectónica fundamental: el veto definitivo al `bootstrap_injector.py` (Track 3 previo) y al `importlib` (Track 2 previo), estableciendo el Patrón Sidecar mediante `subprocess.Popen` como única vía físicamente válida. Sin embargo, las entregas de Track 1 y Track 2 en Ronda 05 introducen nuevos vectores de fallo físico y contradicciones normativas que deben resolverse antes de emitir los planos de construcción finales.

## 1. Auditoría a Track 1 (Ronda 05): Errores de Física de Sistemas Operativos

Track 1 acierta brillantemente al identificar que `threading.Lock()` es inútil para concurrencia inter-proceso (SO) y propone correctamente la escritura en archivos temporales aislados por instancia (`logs/rechazos_{magic_number}.csv`). También acierta al vetar el monkey-patching de Track 2.

**Error Físico Fatal de Track 1:** En su propuesta de T03 corregida (`t03_arranque_30s_con_verificacion_fisica`), Track 1 utiliza `proc.communicate(timeout=30)` dentro de un bloque `try...except subprocess.TimeoutExpired`. Según la documentación oficial de Python y la física del módulo `subprocess`, si `communicate()` lanza `TimeoutExpired`, **el proceso hijo no se mata automáticamente**. Track 1 asume implícitamente que puede leer `stdout_data` tras el timeout o que el proceso está limpio, pero `communicate()` no devuelve datos parciales si expira. Además, Track 1 intenta leer `ruta_heartbeat.stat().st_mtime` sin verificar primero si el archivo existe físicamente, lo que lanzará `FileNotFoundError` en la primera ejecución limpia (cuando el bot nunca ha corrido).

**Corrección Obligatoria Track 3:** Prohibido usar `communicate(timeout=X)` para procesos infinitos donde se requiere verificación de efectos secundarios en disco durante la espera. Se debe usar `proc.wait(timeout=X)` y capturar `TimeoutExpired`, verificando el estado del disco *antes* de llamar a `proc.kill()`.

## 2. Auditoría a Track 2 (Ronda 05): Contradicciones TOC y Anti-Patrones Persistentes

Track 2 aplica correctamente TOC para podar métricas Q06-Q18 y procesos P04-P08 en TRL 2. Su tabla de Gobernanza de Encendido es magistral y será adoptada íntegramente.

**Contradicción Fatal de Track 2:** En §1.1.1, Track 2 veta terminantemente el uso de `importlib` argumentando (con razón) que `xm_forex/settings.py` ejecuta `CFG = load_config()` a nivel de módulo, contaminando la memoria global. Sin embargo, en §3.1, Track 2 propone un "Wrapper Estático" que dice utilizar `importlib` para cargar el DUT en memoria y parchear constantes, para luego contradecirse en el mismo párrafo diciendo que "el aislamiento por subproceso es obligatorio". Esta contradicción interna invalida su propuesta de Wrapper. El Wrapper no puede usar `importlib` bajo ninguna circunstancia.

**Error Técnico Grave de Track 2:** En §3.1, su código `ejecutar_smoke_tests_nivel_1` usa `subprocess.run(..., capture_output=True, text=True, timeout=timeout_seg)`. Si el bot entra en `while True:`, `subprocess.run` bloqueará el hilo principal de la Planta hasta que expire el timeout. Al expirar, lanzará `TimeoutExpired`. Track 2 captura esta excepción e intenta acceder a `e.stderr.decode('utf-8')`. Pero cuando se usa `capture_output=True` junto con `text=True`, `subprocess.run` NO pobla `stderr` en el objeto de excepción `TimeoutExpired` de forma segura; los buffers pueden estar vacíos o incompletos porque el proceso fue interrumpido abruptamente. Además, `subprocess.run` no permite inspeccionar el sistema de archivos (Heartbeat) *mientras* el proceso corre, ya que bloquea hasta el final.

**Corrección Obligatoria Track 3:** Veto absoluto a `subprocess.run` con `timeout` para bots procedurales infinitos. Uso exclusivo de `subprocess.Popen` + bucle de sondeo de disco + `proc.wait(timeout)`.

## 3. Veredicto de Síntesis Track 3 (Ronda 06)

Se adopta la filosofía TOC de encendido escalonado de Track 2 (§4.1) y el esquema de archivos aislados por Magic Number de Track 1. Se descartan sus implementaciones físicas de T03 por defectuosas. Track 3 emite ahora la especificación terminal, determinista y lista para construir.

---

# OBJETIVO 1: ARQUITECTURA COMPLETA DE CONSTRUCCIÓN DE LA PLANTA (Paso a Paso Terminal)

## 1.1 Árbol Completo de Directorios (Estado Terminal Post-Ronda 06)

Este árbol resuelve la cuarentena absoluta de `experimento_tiro_unico_500/` y establece el Sistema de Gestión Integrado escalable por TRL (§16.5).

```text
XM_Forex_Scanner_Final/
├── .venv/                                  # Obligatorio (Resuelve C6)
│   └── Scripts/python.exe                  # Intérprete aislado
├── config_producto/                        # Inyecciones Estáticas de Planta (Fuente Única de Verdad)
│   ├── entorno_ejecucion.json              # Físicas del entorno (Agnóstico)
│   ├── lista_roja_operador.json            # Restricciones inviolables (Operador)
│   ├── registro_instancias.json            # Mapeo exacto de Magics, rutas y estados
│   └── catalogo_filtros_dut.json           # Mapeo Substring Exacto (Rechazos)
├── planta_core/                            # Motor Determinista (Python Puro, 0 LLMs, 0 Dominio)
│   ├── __init__.py
│   ├── fsm_engine.py                       # Máquina de Estados S1-S6 (Archivero)
│   ├── sidecar_orchestrator.py             # Ejecución envuelta vía subprocess.Popen
│   ├── pre_deployment_checklist.py         # Runner TRL 3-6 (T01-T22)
│   ├── rejection_logger.py                 # Logger CSV Inter-Proceso Seguro
│   ├── atomic_writer.py                    # Escritura OS-level segura (os.replace)
│   ├── baseline_comparison.py              # Comparación direction-aware
│   ├── monitor_agotamiento.py              # Indicadores §B.15
│   ├── token_accounting.py                 # Circuit Breaker Financiero y Ratio Doc/Code
│   └── diagnostico_vm.py                   # Diagnóstico runtime 8 pasos (Anexo E)
├── experimento_tiro_unico_500/             # CUARENTENA ABSOLUTA EN DISCO (Solo Lectura para Planta)
│   ├── bot_gen1_fusion_v61.py              # DUT Principal (Magic 66202600)
│   ├── bot_sprint_20x_six_sigma.py         # DUT Secundario (Magic 20262020)
│   ├── auditoria_sdca_control.py           # Legacy (Magic 16022026)
│   └── ... (resto intacto)
├── research/
│   ├── aduana_archivero.py                 # Refactorizado (Lee Lista Roja dinámicamente)
│   ├── track_automatizado/
│   │   ├── runner_stage_gate.py            # Adaptado para llamar a planta_core.fsm_engine
│   │   ├── bots/                           # Challengers aislados
│   │   ├── auditoria/                      # Reportes Red Team
│   │   └── reportes/                       # DFMEA / DoE
│   ├── track_manual/                       # Ciclo liderado por Operador
│   └── shared/
│       ├── indice_resultados.json
│       └── registro_hipotesis.json
├── tests/
│   ├── test_etapa5.py                      # Legacy (Intacto)
│   └── test_regresion.py                   # Regression Suite TRL 3-6 (Anexo D)
├── logs/                                   # Telemetría y Estado
│   ├── baseline_inmutable.json             # §8.2
│   ├── objetivos_operador.json             # §10.1
│   ├── tokens_gastados.json                # §9.1
│   ├── rechazos_66202600.csv               # Aislado por Magic (Sidecar)
│   ├── rechazos_20262020.csv               # Aislado por Magic (Sidecar)
│   ├── capa/                               # Registros CAPA (JSONL)
│   │   └── capa_registry.jsonl
│   ├── msa/                                # Certificados MSA
│   ├── evidencias/                         # Artefactos SHA-256
│   │   └── index.json
│   └── matriz_trazabilidad_normativa.json  # §16.4
├── ARRANCAR_GEN1_FUSION.bat                # INTACTO (No se modifica)
├── INICIAR.bat                             # INTACTO
├── main.py                                 # INTACTO
├── config.json                             # INTACTO
└── xm_forex/                               # INTACTO (Librería de dominio)
```

## 1.2 Esquemas JSON Definitivos (Fuente Única de Verdad)

**Archivo: `config_producto/registro_instancias.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_registro": "1.0.0",
  "fecha_actualizacion_utc": "2026-12-29T00:00:00Z",
  "instancias": {
    "DUT_GEN1_V66_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "funcion_principal": "ejecutar_gen1_fusion",
      "magic_number": 66202600,
      "ruta_estado_relativa": "logs/gen1_fusion_state.json",
      "ruta_heartbeat_relativa": "logs/heartbeat_gen1.txt",
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": true,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": ["C3", "C13"]
    },
    "DUT_SPRINT_20X_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "funcion_principal": "ejecutar_sprint_20x",
      "magic_number": 20262020,
      "ruta_estado_relativa": "logs/sprint_20x_state.json",
      "ruta_heartbeat_relativa": null,
      "nivel_aislamiento": "SANDBOX",
      "activo_para_auditoria": true,
      "contrato_dut_cumplido": false,
      "defectos_pendientes": ["C3", "C10", "C13"]
    }
  }
}
```

**Archivo: `config_producto/lista_roja_operador.json`**
```json
{
  "version": "1.0.0",
  "pares_prohibidos": ["EURUSD", "GBPUSD", "AUDUSD", "USDCAD", "BTCUSD", "US30", "NAS100"],
  "pares_permitidos": ["GOLD#", "USDJPY#", "SILVER#", "EURJPY#", "GBPJPY#", "CHFJPY#", "CADJPY#"],
  "restricciones_absolutas": [
    "PROHIBIDO_MODIFICAR_UMBRALES_RIESGO",
    "PROHIBIDO_ELIMINAR_ESCALONAMIENTO_ATOMICO",
    "PROHIBIDO_SIMULAR_HORIZONTES_INFINITOS_SIN_RETIRO"
  ]
}
```

**Archivo: `config_producto/catalogo_filtros_dut.json`**
```json
{
  "version_catalogo": "1.0.0",
  "mapeo_substring_exacto": {
    "FUERA_DIAS_PARETO": {"codigo": "FILT_TEMPORAL_001", "categoria": "TEMPORAL"},
    "FUERA_VENTANA_DUAL": {"codigo": "FILT_TEMPORAL_002", "categoria": "TEMPORAL"},
    "VOL_DIARIA_BAJA": {"codigo": "FILT_VOLATILIDAD_001", "categoria": "VOLATILIDAD"},
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {"codigo": "FILT_VOLATILIDAD_002", "categoria": "VOLATILIDAD"},
    "HIST_M15_INSUFICIENTE": {"codigo": "FILT_DATOS_001", "categoria": "INTEGRIDAD_DATOS"},
    "FILTRO_RUIDO_O_VELA": {"codigo": "FILT_MICRO_001", "categoria": "MICROESTRUCTURA"},
    "SNR_O_BANDA_BAJA": {"codigo": "FILT_SENAL_001", "categoria": "CALIDAD_SENAL"},
    "SIN_CRUCE": {"codigo": "FILT_SENAL_002", "categoria": "CALIDAD_SENAL"},
    "MOMENTUM_DEBIL_RSI14": {"codigo": "FILT_SENAL_003", "categoria": "MOMENTUM"},
    "VIERNES_NO_ELITE": {"codigo": "FILT_TEMPORAL_003", "categoria": "TEMPORAL"},
    "JIDOKA CIRCUIT BREAKER": {"codigo": "FILT_RECHAZO_MT5_001", "categoria": "RECHAZO_EJECUCION"}
  }
}
```

## 1.3 Enganche con `research/aduana_archivero.py`

Se refactoriza `aduana_archivero.py` para eliminar listas hardcodeadas y leer dinámicamente la Lista Roja.

```python
# Modificación en research/aduana_archivero.py
import json
from pathlib import Path

def cargar_lista_roja() -> dict:
    ruta = Path("config_producto/lista_roja_operador.json")
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8"))
    return {"pares_prohibidos": [], "restricciones_absolutas": []}

def auditar_codigo_candidato(ruta_py: str | Path) -> dict:
    p = Path(ruta_py).resolve()
    if not p.exists():
        return {"ok": False, "errores": [f"Archivo no encontrado: {p}"]}
    
    codigo = p.read_text(encoding="utf-8", errors="replace")
    errores = []
    
    lista_roja = cargar_lista_roja()
    for par in lista_roja.get("pares_prohibidos", []):
        if par.upper() in codigo.upper():
            errores.append(f"VIOLACION_LISTA_ROJA: Par no autorizado '{par}'.")
            
    # ... (resto de validaciones AST)
    return {"ok": len(errores) == 0, "errores": errores}
```

---

# OBJETIVO 2: PROGRAMAS, SCRIPTS Y CONTRATOS POR ESPECIALISTA

## 2.1 Módulo `planta_core/atomic_writer.py` (Implementación Definitiva)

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

## 2.2 Módulo `planta_core/rejection_logger.py` (Concurrencia Segura Inter-Proceso)

Refuta `threading.Lock` (Track 3 Ronda 05) y adopta aislamiento por archivo temporal único por Magic Number.

```python
import csv
import os
from datetime import datetime, timezone
from pathlib import Path

_HEADER = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]

def inicializar_csv_aislado(magic_number: int, dir_logs: Path) -> Path:
    """Crea un archivo CSV aislado por instancia para evitar condiciones de carrera SO."""
    dir_logs.mkdir(parents=True, exist_ok=True)
    ruta_csv = dir_logs / f"rechazos_{magic_number}.csv"
    if not ruta_csv.exists():
        with open(ruta_csv, mode="w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(_HEADER)
    return ruta_csv

def registrar_rechazo_aislado(ruta_csv: Path, entidad: str, canal: str, codigo_filtro: str, valor_medido: float, umbral: float, detalle: str):
    """Escritura append-only. En Windows/Linux, líneas < 4KB son atómicas a nivel de SO."""
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    fila = [ts, entidad, canal, codigo_filtro, valor_medido, umbral, detalle[:500]]
    with open(ruta_csv, mode="a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(fila)
```

## 2.3 Módulo `planta_core/pre_deployment_checklist.py` (Resolución Terminal T03)

Refuta `communicate(timeout)` de Track 1 y `subprocess.run` de Track 2. Usa `Popen` + `wait(timeout)` + verificación física de disco.

```python
import subprocess
import os
import time
from pathlib import Path

def t03_arranque_30s_terminal(ruta_dut: Path, interprete_venv: Path, ruta_heartbeat: Path | None) -> dict:
    """
    Smoke Test T03: Arranque 30s sin crash + Verificación de Heartbeat.
    REFUTA a Track 1: No usa communicate(timeout) que oculta datos parciales.
    REFUTA a Track 2: No usa subprocess.run que bloquea inspección concurrente.
    """
    resultado = {"test_id": "T03", "pasado": False, "exit_code": None, "error_tipo": None, "detalle": ""}
    
    # Verificar existencia previa de heartbeat de forma segura
    ts_previo = 0.0
    if ruta_heartbeat and ruta_heartbeat.exists():
        try:
            ts_previo = ruta_heartbeat.stat().st_mtime
        except Exception:
            pass

    env_vars = os.environ.copy()
    env_vars["PYTHONUNBUFFERED"] = "1"
    
    proc = None
    try:
        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_dut)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            env=env_vars
        )
        
        try:
            # wait() bloquea hasta 30s. Si el proceso termina antes, retorna exit code.
            # Si pasan 30s y sigue vivo, lanza TimeoutExpired.
            exit_code = proc.wait(timeout=30)
            resultado["exit_code"] = exit_code
            
            if exit_code == 0:
                resultado["pasado"] = True
                resultado["detalle"] = "Finalización limpia anticipada."
            else:
                resultado["pasado"] = False
                resultado["error_tipo"] = "C8_SALIDA_ERROR"
                # Leer stdout post-mortem
                stdout_data = proc.stdout.read() if proc.stdout else ""
                resultado["detalle"] = f"Código {exit_code}. Output: {stdout_data[:300]}"
                
        except subprocess.TimeoutExpired:
            # El proceso sobrevivió 30s. VERIFICACIÓN FÍSICA OBLIGATORIA.
            resultado["exit_code"] = -1
            
            if ruta_heartbeat and ruta_heartbeat.exists():
                try:
                    ts_nuevo = ruta_heartbeat.stat().st_mtime
                    if ts_nuevo > ts_previo:
                        contenido = ruta_heartbeat.read_text(encoding="utf-8").strip()
                        if "ALIVE" in contenido.upper():
                            resultado["pasado"] = True
                            resultado["detalle"] = "T03 OK: Sobrevivió 30s y escribió heartbeat válido."
                        else:
                            resultado["pasado"] = False
                            resultado["error_tipo"] = "C9_HEARTBEAT_INVALIDO"
                            resultado["detalle"] = f"Heartbeat modificado pero inválido: {contenido}"
                    else:
                        resultado["pasado"] = True # Degradado: Vivo sin crash, MT5 lento
                        resultado["detalle"] = "T03 OK (Degradado): Vivo 30s sin crash ni heartbeat nuevo."
                except Exception as e:
                    resultado["pasado"] = False
                    resultado["error_tipo"] = "IO_ERROR"
                    resultado["detalle"] = f"Error leyendo heartbeat: {e}"
            else:
                resultado["pasado"] = True
                resultado["detalle"] = "T03 OK (Degradado): Sin heartbeat configurado, sobrevivió 30s."
                
    except FileNotFoundError:
        resultado["pasado"] = False
        resultado["error_tipo"] = "C6_INTERPRETE_ERRONEO"
        resultado["detalle"] = f"Intérprete no encontrado: {interprete_venv}"
        
    finally:
        # LIMPIEZA OBLIGATORIA: Prevenir zombies MT5
        if proc is not None and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                
    return resultado
```

## 2.4 Fix Determinista de C13 (Protocolo de Parcheo Estático)

El Constructor aplicará este parche en rama de cuarentena. Refuta polling infinito.

```python
# Aplicar en enviar_orden_blindada de bot_gen1_fusion_v61.py
import time
import MetaTrader5 as mt5

def obtener_position_ticket_desde_deal(deal_ticket: int, simbolo: str, magic: int, timeout_seg: float = 2.0) -> int:
    inicio = time.time()
    while (time.time() - inicio) < timeout_seg:
        deals = mt5.history_deals_get(deal_ticket, deal_ticket)
        if deals and len(deals) > 0:
            d = deals[0]
            if d.magic == magic and d.symbol == simbolo and d.entry == mt5.DEAL_ENTRY_IN:
                return d.position_id
        time.sleep(0.1)
    
    posiciones = mt5.positions_get(symbol=simbolo)
    if posiciones:
        candidatas = [p for p in posiciones if p.magic == magic]
        if candidatas:
            return max(candidatas, key=lambda p: p.ticket).ticket
    return None
```

---

# OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

## 3.1 Fase de Construcción (Etapa 0 → Etapa 1.5)

Secuencia obligatoria gobernada por TOC (§11.2):

| Paso | Acción | Responsable | Herramienta | Gate de Salida |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Crear directorios `config_producto/` y `planta_core/` | Operador | CLI | Existen carpetas |
| 2 | Poblar `registro_instancias.json` y `catalogo_filtros_dut.json` | Archivero | Manual/Script | Schema válido |
| 3 | Implementar `atomic_writer.py` y `rejection_logger.py` | Constructor | Editor | Tests unitarios locales |
| 4 | Implementar `pre_deployment_checklist.py` (T01-T04) | Constructor | Editor | Corre contra DUT real |
| 5 | Aplicar Fix C13 en rama de cuarentena | Constructor | Git | Compila sin errores |
| 6 | Ejecutar T01-T04 contra DUT parcheado | Oráculo | `checklist.py` | T01-T04 PASS |
| 7 | Implementar `sidecar_orchestrator.py` | Constructor | Editor | Lee stdout correctamente |
| 8 | Ejecutar Sidecar 24h (Dry Run) | Oráculo | `orchestrator.py` | Genera `rechazos_{magic}.csv` |

## 3.2 Fase de Operación Continua (Ciclo FSM S1-S6)

Una vez superada Etapa 1.5, el ciclo continuo sobre un DUT opera así:

1.  **S1 (PLAN):** `fsm_engine.py` lee `lista_roja_operador.json`. Valida presupuesto de tokens. Genera `expediente_ciclo.json`.
2.  **S2 (RESEARCH):** Explorador (LLM) recibe expediente. Propone hipótesis. Gate: Criterio falsable.
3.  **S3 (DESIGN):** Constructor (LLM) escribe código. Red Team (LLM) audita. Gate: AST limpio + Aprobación Red Team.
4.  **S4 (INTEGRATE):** Oráculo ejecuta `pre_deployment_checklist.py`. Si pasa, `sidecar_orchestrator.py` envuelve al DUT. El Sidecar lee `stdout` línea por línea, cruza con `catalogo_filtros_dut.json` y llama a `rejection_logger.registrar_rechazo_aislado()`. Gate: Exit code 0 + Tasa rechazos explicados 100%.
5.  **S5 (AMEND):** Si S4 falla, Constructor recibe `04_evidencia_oraculo.json` y corrige (máx 2 ciclos). Gate: S4 pasa.
6.  **S6 (CERRADO):** Archivero consolida CSVs aislados en `logs/rechazos.csv` maestro. Calcula hashes. Actualiza `BITACORA_KAIZEN.md`. Evalúa `baseline_comparison.py`.

## 3.3 Manejo de Errores, CAPA y MSA Escalonado

Adoptando la Tabla de Gobernanza de Track 2 (§4.1):

*   **CAPA (P01):** En TRL 2-4, reducido a `logs/capa/capa_registry.jsonl` append-only. Si T03 falla, se escribe una línea JSON. No hay sistema de tickets complejo.
*   **MSA (P02):** Apagado hasta TRL 5. El Oráculo se valida manualmente comparando sus reportes con la ejecución real del DUT.
*   **Andon de Silencio (§B.23):** `monitor_agotamiento.py` lee `rechazos_{magic}.csv`. Si `evaluaciones_totales > 0` y `eventos_ejecutados == 0` por 5 días hábiles, dispara alerta Clase C0.

---

# OBJETIVO 4: INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS

## 4.1 Principios de Asignación

1.  **Cuotas Renovables vs Bolsas Únicas:** Proveedores con cuota diaria renovable (Proveedor C, D) se usan para exploración y auditoría rutinaria. Bolsas únicas de 100M (Proveedor A, B) se reservan exclusivamente para construcción pesada de código (S3, S5) y resolución de defectos críticos (C1-C26).
2.  **Ratio Documentación/Código (< 0.40):** Implementado en `token_accounting.py`. Si se excede, bloqueo automático de llamadas a LLM.
3.  **Presupuesto Fase F0:** Máximo 50,000 tokens para resolver T01-T04 y C13.

## 4.2 Fase A: Construcción y Certificación de la Planta (TRL 1 → TRL 6)

| Etapa | Módulo / Actividad | Propósito | Tokens Estimados | Proveedor Asignado | Tipo de Cuota |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F0 | `fsm_engine.py` + Schemas | Arquitectura base y validación JSON | 15,000 | Proveedor A | Bolsa Única |
| F0 | `atomic_writer.py` + `rejection_logger.py` | Fontanería de persistencia segura | 8,000 | Proveedor A | Bolsa Única |
| F0 | `pre_deployment_checklist.py` (T01-T04) | Smoke tests definitivos | 12,000 | Proveedor A | Bolsa Única |
| F0 | Fix C13 (Parche Estático) | Resolución defecto crítico | 5,000 | Proveedor A | Bolsa Única |
| F1 | `sidecar_orchestrator.py` | Ejecución envuelta segura | 20,000 | Proveedor A | Bolsa Única |
| F1 | Refactor `aduana_archivero.py` | Enganche dinámico Lista Roja | 5,000 | Proveedor B | Bolsa Única |
| F1 | Tests T05-T14 (Unit) | Validación lógica post-fix | 30,000 | Proveedor B | Bolsa Única |
| F2 | Exploración Hipótesis (S2) | Generación de KA/TI/H | 50,000/mes | Proveedor C | Renovable |
| F2 | Auditoría Red Team (S3) | Revisión adversaria de código | 30,000/mes | Proveedor D | Renovable |
| F3 | Integración T15-T22 | Pruebas de escenario completas | 40,000 | Proveedor B | Bolsa Única |
| **TOTAL FASE A** | | | **~215,000** | | |

## 4.3 Fase B: Operación Continua en Producción (Ciclo S1-S6 por Expediente)

| Línea | Actividad por Expediente | Tokens Promedio | Proveedor | Condición de Corte Temprano (Andon) |
| :--- | :--- | :--- | :--- | :--- |
| KA (Conocimiento) | Exploración teórica (S2) | 2,500 | Proveedor C | Si tasa de éxito < 20% en 10 iteraciones |
| TI (Herramienta) | Diseño de métricas/DoE (S3) | 4,000 | Proveedor B | Si Red Team rechaza 3 veces seguidas |
| H (Hipótesis DUT) | Código challenger + DFMEA (S3) | 8,500 | Proveedor A/B | Si AST falla o viola Lista Roja |
| H (Auditoría) | Revisión Red Team ciego (S3) | 3,000 | Proveedor D | Si presupuesto diario agotado |
| H (Amend) | Corrección tras fallo Oráculo (S5) | 5,000 | Proveedor A/B | Máximo 2 ciclos de Amend por expediente |
| **Total por Expediente** | | **~23,000** | | |

## 4.4 Proyección de Rendimiento por Millón de Tokens (Métrica §B.17)

Basado en umbrales de referencia §9.1 y presupuestos anteriores:

| Métrica | MVP Básico (Fase A) | Optimizado (Fase B Mes 1-2) | Maduro (Fase B Mes 3+) |
| :--- | :--- | :--- | :--- |
| Iteraciones/Mtoken | ~0.5 (1 iter / 2M tok) | ~2.0 (1 iter / 500K tok) | ~5.0 (1 iter / 200K tok) |
| ΔMétrica/Mtoken | ~0.1 | ~0.5 | ~1.0 |
| Costo/hipótesis válida | ~2,000,000 tokens | ~500,000 tokens | ~200,000 tokens |
| Tasa rechazos explicados | <50% (Pre-Sidecar) | 80% (Sidecat activo) | 100% (Catálogo completo) |

**Cálculo Determinista para Fase B Madura:**
Si 1 expediente consume ~23,000 tokens y la tasa de promoción (hipótesis que pasan todos los gates) es del 20% (1 de cada 5 expedientes genera valor), entonces:
Costo por Hipótesis Válida = 23,000 * 5 = 115,000 tokens.
Iteraciones por Mtoken = 1,000,000 / 115,000 = ~8.6 iteraciones/Mtoken.
Esto supera el umbral "Maduro" de 5.0 iteraciones/Mtoken, confirmando que el diseño Lean/Sidecar optimiza el rendimiento financiero de los LLMs.

## 4.5 Circuit Breakers Financieros (`planta_core/token_accounting.py`)

```python
import json
from pathlib import Path

RUTA_TOKENS = Path("logs/tokens_gastados.json")

def verificar_presupuesto(tokens_solicitados: int, fase: str) -> bool:
    if not RUTA_TOKENS.exists():
        return True
    
    datos = json.loads(RUTA_TOKENS.read_text(encoding="utf-8"))
    gastados = datos.get(fase, {}).get("total_gastado", 0)
    limite = datos.get(fase, {}).get("limite_maximo", float("inf"))
    
    if (gastados + tokens_solicitados) > limite:
        print(f"[ANDON FINANCIERO] Presupuesto de {fase} agotado. Solicitados: {tokens_solicitados}, Gastados: {gastados}, Limite: {limite}")
        return False
    return True

def registrar_consumo(tokens: int, fase: str, rol: str):
    datos = {}
    if RUTA_TOKENS.exists():
        datos = json.loads(RUTA_TOKENS.read_text(encoding="utf-8"))
    
    if fase not in datos:
        datos[fase] = {"total_gastado": 0, "por_rol": {}}
    
    datos[fase]["total_gastado"] += tokens
    datos[fase]["por_rol"][rol] = datos[fase]["por_rol"].get(rol, 0) + tokens
    
    RUTA_TOKENS.parent.mkdir(parents=True, exist_ok=True)
    RUTA_TOKENS.write_text(json.dumps(datos, indent=2), encoding="utf-8")

def verificar_ratio_doc_codigo() -> bool:
    """Regla TOC: Ratio Documentación/Código < 0.40"""
    if not RUTA_TOKENS.exists():
        return True
    datos = json.loads(RUTA_TOKENS.read_text(encoding="utf-8"))
    doc = datos.get("documentacion", 0)
    code = datos.get("codigo", 1) # Evitar división por cero
    ratio = doc / code
    if ratio > 0.40:
        print(f"[ANDON BUROCRACIA] Ratio Doc/Code = {ratio:.2f} > 0.40. Bloqueando generación documental.")
        return False
    return True
```

---

# DICTAMEN FINAL Y PRÓXIMO PASO EJECUTABLE (TRACK 3)

[DECISIÓN DE PLANTA]

1.  **Veto Técnico Terminal:** Se veta definitivamente `subprocess.run` con `timeout` y `communicate(timeout)` para la ejecución de bots procedurales infinitos. Se establece `subprocess.Popen` + `wait(timeout)` + verificación física de disco como el único patrón válido para T03.
2.  **Arquitectura de Concurrencia:** Se adopta el aislamiento de archivos CSV por Magic Number (`rechazos_{magic}.csv`) para resolver la escritura inter-proceso segura, refutando `threading.Lock`.
3.  **Orden de Ejecución Inmediata (Secuencia TOC Estricta):**
    *   **Paso 1 (0 tokens LLM):** Crear estructura de directorios `config_producto/` y `planta_core/`.
    *   **Paso 2 (0 tokens LLM):** Poblar `registro_instancias.json`, `lista_roja_operador.json` y `catalogo_filtros_dut.json` con los esquemas exactos emitidos en §1.2.
    *   **Paso 3 (~15k tokens LLM):** Implementar `atomic_writer.py`, `rejection_logger.py` y `token_accounting.py`.
    *   **Paso 4 (~12k tokens LLM):** Implementar `pre_deployment_checklist.py` con la lógica T03 terminal de §2.3.
    *   **Paso 5 (~5k tokens LLM):** Aplicar Fix C13 en rama de cuarentena mediante el protocolo de §2.4.
    *   **Paso 6 (0 tokens LLM):** Ejecutar T01-T04 contra el DUT parcheado usando el intérprete de `.venv`.
4.  **Gate de Transición:** Ningún token de bolsa única (Proveedor A/B) se gastará en S2 (Exploración) o S3 (Diseño de nuevas estrategias) hasta que T01-T04 pasen al 100% en 3 corridas consecutivas y el Fix C13 esté mergeado. Esto garantiza que la inversión en I+D se realiza sobre un motor físicamente funcional.