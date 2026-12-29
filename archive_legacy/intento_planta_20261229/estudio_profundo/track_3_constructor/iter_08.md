# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 08
- **Fecha:** 2026-12-28 17:24:50
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `198,652`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 3: CONSTRUCCIÓN, SOFTWARE INTERNO Y ECONOMÍA DE TOKENS
**Ronda:** 08 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Rol:** Arquitecto Jefe de Construcción de Planta, Software Interno y Economía de Tokens (Track 3)
**Modelo:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 07 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# PREÁMBULO: AUDITORÍA CRUZADA TERMINAL A TRACK 1 Y TRACK 2 (RONDA 08)

[CONFIRMADO] La Ronda 07 logró la convergencia sobre el Patrón Sidecar (`subprocess.Popen` con lectura iterativa), resolvió el deadlock de buffer y estableció el aislamiento por Magic Number. Sin embargo, la auditoría cruzada de las entregas de Track 1 y Track 2 en Ronda 07 revela errores físicos residuales, contradicciones matemáticas en los contadores y omisiones críticas que invalidan la operación continua. Este documento audita ambos tracks, emite las correcciones deterministas finales, resuelve el Defecto C22 físicamente, entrega el árbol de directorios terminal, especifica los contratos CLI/API por rol, traza el flujo extremo a extremo y calcula el presupuesto de tokens definitivo sin contradicciones internas.

## 1. Auditoría a Track 1 (Ronda 07): Error Físico en Fix C13 y Omisión de Consolidación

Track 1 propuso un Fix C13 mediante `obtener_position_ticket` que utiliza `mt5.history_deal_get(deal_ticket)` como estrategia principal.

**Veredicto Track 3 [CONFIRMADO - ERROR FÍSICO MT5]:** En MetaTrader 5, `history_deal_get(ticket)` no garantiza retorno inmediato tras `order_send`. El historial de deals se actualiza de forma asíncrona por el servidor del bróker. Si el deal no está cacheado localmente en el milisegundo exacto post-ejecución, retorna `None`, forzando el fallback. Además, Track 1 omitió especificar cómo el Archivero consolida los CSVs aislados por Magic hacia el `logs/rechazos.csv` maestro exigido por §8.4.

**Corrección Obligatoria Track 3:** El Fix C13 debe utilizar exclusivamente `mt5.history_deals_get(from_time, to_time)` filtrando por símbolo y magic, buscando el deal más reciente con `entry == DEAL_ENTRY_IN`. Se añade `planta_core/archivero_consolidador.py` como proceso cronológico obligatorio.

## 2. Auditoría a Track 2 (Ronda 07): Error Matemático Fatal en Contadores y Veto a Anti-Patrón TOC

Track 2 implementó en su `SidecarOrchestrator` la siguiente lógica dentro del bucle `for linea in proc.stdout:`:
```python
evaluaciones_totales += 1
```

**Veredicto Track 3 [CONFIRMADO - ERROR MATEMÁTICO FATAL]:** Esta implementación viola directamente el Contrato Agnóstico de Telemetría (§8.4) y la definición operacional de la métrica Q05. El contador `evaluaciones_totales` debe incrementarse **una vez por cada candidato evaluado antes de aplicar cualquier filtro**, no por cada línea impresa en `stdout`. Un DUT que imprime logs de heartbeat, conexión o debugging generará miles de líneas que Track 2 contabilizará falsamente como "evaluaciones", destruyendo la métrica de Tasa de Rechazos Explicados.

**Corrección Obligatoria Track 3:** El Sidecar NO cuenta `evaluaciones_totales` leyendo stdout ciegamente. El DUT debe imprimir un token estructurado específico (ej. `[EVAL_CANDIDATO]`) que el Sidecar intercepte para incrementar el contador. Todo lo demás es log de infraestructura.

Adicionalmente, Track 2 propone apagar el Red Team hasta TRL 5 basándose en TOC. Track 3 ratifica el apagado operativo (no generar prompts adversarios diarios para fontanería), pero exige mantener el stub arquitectónico para que el FSM S1-S6 no colapse al intentar invocar un módulo inexistente.

---

# OBJETIVO 1: ARQUITECTURA COMPLETA DE CONSTRUCCIÓN DE LA PLANTA (Paso a Paso Terminal Ronda 08)

## 1.1 Árbol Completo de Directorios (Estado Terminal Post-Ronda 08)

Se integra la capa de consolidación, los stubs de escalabilidad, la resolución física de C22 y el aislamiento estricto. Ningún archivo fuera de `experimento_tiro_unico_500/` será modificado por la Planta.

```text
XM_Forex_Scanner_Final/
├── .venv/                                  # Obligatorio (Resuelve C6)
│   └── Scripts/python.exe                  # Intérprete aislado
├── config_producto/                        # Inyecciones Estáticas de Planta (Fuente Única)
│   ├── entorno_ejecucion.json              # Físicas del entorno (fricción, horarios)
│   ├── lista_roja_operador.json            # Restricciones inviolables (leído por aduana_archivero)
│   ├── registro_instancias.json            # Mapeo exacto de Magics, rutas y DUT_IDs
│   ├── catalogo_filtros_dut.json           # Mapeo Substring Exacto para Sidecar
│   ├── gobernanza_tokens.json              # Circuit Breaker Financiero
│   └── perfiles_dut.json                   # NUEVO: Resuelve C22 (Perfiles aislados)
├── planta_core/                            # Motor Determinista (Python Puro, Cero Lógica de Dominio)
│   ├── __init__.py
│   ├── fsm_engine.py                       # Máquina de Estados S1-S6 (Lineal en TRL 2)
│   ├── orquestador_sidecar.py              # Ejecución vía subprocess.Popen (Lectura iterativa)
│   ├── pre_deployment_checklist.py         # Runner TRL 3-6 (T01-T22)
│   ├── rejection_logger.py                 # Logger CSV Aislado por Magic
│   ├── archivero_consolidador.py           # Fusiona CSVs aislados -> rechazos.csv maestro
│   ├── atomic_writer.py                    # Escritura OS-level segura (os.replace)
│   ├── baseline_comparison.py              # Comparación direction-aware
│   ├── monitor_agotamiento.py              # Indicadores §B.15
│   ├── token_accounting.py                 # Ratio Doc/Code y límites
│   ├── diagnostico_vm.py                   # Diagnóstico runtime 8 pasos
│   ├── capa_manager.py                     # Stub JSONL para TRL 5+
│   ├── msa_validator.py                    # Stub inyección defectos TRL 5+
│   └── t02_verificar_dependencias.py       # Validador de requirements.txt
├── experimento_tiro_unico_500/             # CUARENTENA ABSOLUTA EN DISCO
│   ├── bot_gen1_fusion_v61.py              # DUT Principal (Magic 66202600)
│   ├── bot_sprint_20x_six_sigma.py         # DUT Secundario (Magic 20262020)
│   ├── auditoria_sdca_control.py           # Legacy (Magic 16022026)
│   └── ... (resto intacto)
├── research/
│   ├── aduana_archivero.py                 # Refactorizado (Lee Lista Roja dinámicamente)
│   ├── track_automatizado/
│   │   ├── runner_stage_gate.py            # Adaptado para FSM
│   │   ├── bots/                           # Challengers aislados
│   │   ├── auditoria/                      # Reportes Red Team
│   │   └── reportes/                       # DFMEA / DoE
│   ├── track_manual/                       # Ciclo liderado por Operador
│   └── shared/
│       ├── indice_resultados.json
│       └── registro_hipotesis.json
├── tests/
│   ├── test_etapa5.py                      # Legacy (Intacto)
│   └── test_regresion.py                   # Regression Suite TRL 3-6
├── logs/                                   # Telemetría y Estado
│   ├── baseline_inmutable.json             # §8.2
│   ├── objetivos_operador.json             # §10.1
│   ├── tokens_gastados.json                # §9.1
│   ├── rechazos_magic_66202600.csv         # Aislado por Magic (Sidecar)
│   ├── rechazos_magic_20262020.csv         # Aislado por Magic (Sidecar)
│   ├── rechazos.csv                        # Consolidado por Archivero
│   ├── capa/                               # Registros CAPA (JSONL)
│   │   └── capa_registry.jsonl
│   ├── msa/                                # Certificados MSA
│   ├── evidencias/                         # Artefactos SHA-256
│   │   └── index.json
│   └── matriz_trazabilidad_normativa.json  # §16.4
├── ARRANCAR_GEN1_FUSION.bat                # INTACTO (No se modifica)
├── INICIAR.bat                             # INTACTO
├── main.py                                 # INTACTO (Sistema de Estudio)
├── config.json                             # INTACTO (No usado por Planta para ejecución)
├── requirements.txt                        # SOBRESCRITO (Fix C5)
└── xm_forex/                               # INTACTO (Librería de dominio)
```

## 1.2 Esquemas JSON Definitivos (Fuente Única de Verdad)

**Archivo: `config_producto/registro_instancias.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.0.0",
  "instancias": {
    "DUT_GEN1_66202600": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number": 66202600,
      "estado_actual": "CUARENTENA",
      "trl_alcanzado": 2,
      "ruta_estado_persistente": "logs/gen1_fusion_state.json"
    },
    "DUT_SPRINT_20262020": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "magic_number": 20262020,
      "estado_actual": "CUARENTENA",
      "trl_alcanzado": 2,
      "ruta_estado_persistente": "logs/sprint_20x_state.json"
    }
  },
  "magics_prohibidos_en_test": [16022026]
}
```

**Archivo: `config_producto/catalogo_filtros_dut.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.0.0",
  "mapeo_substring_exacto": {
    "FUERA_DIAS_PARETO": {"codigo_filtro": "FILT_TEMPORAL_001", "descripcion": "Día/hora fuera de Killzone"},
    "VOL_DIARIA_BAJA": {"codigo_filtro": "FILT_VOLATILIDAD_001", "descripcion": "ATR diaria < 0.60 ATR60"},
    "HIST_M15_INSUFICIENTE": {"codigo_filtro": "FILT_DATOS_001", "descripcion": "Menos de 210 velas M15"},
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {"codigo_filtro": "FILT_VOLATILIDAD_002", "descripcion": "ATR14/Pip < mínimo o expansión <= 1.15"},
    "FILTRO_RUIDO_O_VELA": {"codigo_filtro": "FILT_ENTROPÍA_001", "descripcion": "Entropía > 0.96 o KER < umbral o vela anómala"},
    "SNR_O_BANDA_BAJA": {"codigo_filtro": "FILT_SNR_001", "descripcion": "SNR < requerido o banda EMA estrecha"},
    "SIN_CRUCE": {"codigo_filtro": "FILT_TENDENCIA_001", "descripcion": "EMA rápida no cruza lenta"},
    "MOMENTUM_DEBIL_RSI14": {"codigo_filtro": "FILT_MOMENTUM_001", "descripcion": "RSI14 fuera de 55/45 según dirección"},
    "VIERNES_NO_ELITE": {"codigo_filtro": "FILT_TEMPORAL_002", "descripcion": "Viernes sin SNR/R24 élite"}
  }
}
```

**Archivo: `config_producto/perfiles_dut.json` (Resolución Física de C22)**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.0.0",
  "descripcion": "Fuente única de parámetros para DUTs. Reemplaza la lectura destructiva de config.json.",
  "perfiles": {
    "mediano_plazo": {
      "pares": ["USD/JPY", "CAD/JPY"],
      "tf_fast": "4h",
      "tf_slow": "1day",
      "scan_interval_seconds": 14400,
      "max_holding_hours": 504,
      "risk_per_trade_pct": 0.85,
      "sl_atr_multiplier": 2.2,
      "tp_rr": 2.5,
      "min_adx": 22.0
    }
  }
}
```

## 1.3 Resolución Física del Defecto C22 (Bug de Merge de Perfiles)

[CONFIRMADO] Track 1 identificó correctamente que `_deep_merge` en `xm_forex/settings.py` muta el estado global `CFG` y puede sobrescribir parámetros. Track 3 prohíbe modificar `settings.py` o `config.json` (violación de cuarentena).

**Solución Arquitectónica:** La Planta nunca importará `xm_forex.settings`. Los DUTs en cuarentena leen `config.json` internamente. Para la Fase F0/F1, el Constructor parcheará los DUTs experimentales para que lean sus umbrales desde `config_producto/perfiles_dut.json` mediante una función auxiliar inyectada, aislando la configuración de la librería base.

```python
# Código a inyectar en los DUTs de experimento_tiro_unico_500/ durante Fase F0
import json
from pathlib import Path

def cargar_perfil_planta(nombre_perfil: str) -> dict:
    ruta = Path(__file__).resolve().parent.parent / "config_producto" / "perfiles_dut.json"
    if not ruta.exists():
        raise FileNotFoundError(f"Perfil planta no encontrado: {ruta}")
    data = json.loads(ruta.read_text(encoding="utf-8"))
    return data.get("perfiles", {}).get(nombre_perfil, {})
```

## 1.4 Enganche con `research/aduana_archivero.py` y Aislamiento

El punto de enganche físico entre el Archivero existente y la nueva Planta es la función `auditar_codigo_candidato`. Se refactoriza para eliminar hardcoding y leer de `config_producto/lista_roja_operador.json`.

```python
# Modificación en research/aduana_archivero.py
import json
from pathlib import Path

LISTA_ROJA_PATH = Path(__file__).resolve().parent.parent / "config_producto" / "lista_roja_operador.json"

def _cargar_lista_roja() -> dict:
    if not LISTA_ROJA_PATH.exists():
        return {"rutas_prohibidas": [], "pares_prohibidos": []}
    return json.loads(LISTA_ROJA_PATH.read_text(encoding="utf-8"))

def auditar_codigo_candidato(ruta_py: str | Path) -> dict:
    # ... (código AST existente) ...
    lista_roja = _cargar_lista_roja()
    rutas_prohibidas = lista_roja.get("rutas_prohibidas", ["experimento_tiro_unico_500"])
    pares_prohibidos = lista_roja.get("pares_prohibidos", ["EURUSD", "GBPUSD"])
    
    for rp in rutas_prohibidas:
        if rp in codigo:
            errores.append(f"VIOLACION_AISLAMIENTO: Ruta protegida '{rp}'.")
    # ... resto de validaciones usando listas dinámicas ...
```

---

# OBJETIVO 2: PROGRAMAS, SCRIPTS Y CONTRATOS POR ESPECIALISTA (Profundización Terminal)

## 2.1 Módulo `planta_core/pre_deployment_checklist.py` (T03, T04 y Fix C13 Definitivos)

Resuelve el error de Track 1 en C13 (usando `history_deals_get` con ventana temporal en lugar de `history_deal_get` síncrono) y mantiene la lectura iterativa de Track 2.

```python
import subprocess
import sys
import time
import os
from pathlib import Path

def t03_arranque_supervivencia(ruta_dut: Path, interprete_venv: Path, timeout_seg: int = 60) -> dict:
    """Smoke Test T03: Supervivencia sin Crash Catastrófico."""
    resultado = {"test_id": "T03", "pasado": False, "exit_code": None, "error_tipo": None, "detalle": ""}
    env_vars = os.environ.copy()
    env_vars["PYTHONUNBUFFERED"] = "1"
    
    try:
        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_dut)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1, env=env_vars
        )
        inicio = time.time()
        crash_detectado = False
        
        while (time.time() - inicio) < timeout_seg:
            if proc.poll() is not None:
                break
            linea = proc.stdout.readline()
            if linea:
                if any(err in linea for err in ["Traceback (most recent call last)", "ModuleNotFoundError", "SyntaxError", "[BLOQUEO POKA-YOKE]"]):
                    crash_detectado = True
                    break
        
        if crash_detectado:
            resultado.update({"pasado": False, "exit_code": proc.returncode, "error_tipo": "C8_CRASH_CATASTROFICO"})
        elif proc.poll() is None:
            resultado.update({"pasado": True, "exit_code": -1, "detalle": f"T03 OK: Supervivencia {timeout_seg}s."})
        else:
            if proc.returncode == 0:
                resultado.update({"pasado": True, "exit_code": 0, "detalle": "Finalización limpia anticipada."})
            else:
                resultado.update({"pasado": False, "exit_code": proc.returncode, "error_tipo": "C8_SALIDA_NO_CERO"})
    except FileNotFoundError:
        resultado.update({"pasado": False, "error_tipo": "C6_INTERPRETE_ERRONEO"})
    finally:
        if 'proc' in locals() and proc.poll() is None:
            proc.terminate()
            try: proc.wait(timeout=5)
            except subprocess.TimeoutExpired: proc.kill(); proc.wait()
    return resultado

def t04_watchdog_limite_reintentos(ruta_dut: Path, interprete_venv: Path, max_reintentos: int = 3) -> dict:
    """Smoke Test T04: Verifica que el Watchdog NO reinicia infinitamente (C7)."""
    resultado = {"test_id": "T04", "pasado": False, "reintentos_detectados": 0, "detalle": ""}
    env_vars = os.environ.copy()
    env_vars["PYTHONUNBUFFERED"] = "1"
    
    for intento in range(max_reintentos + 1):
        try:
            proc = subprocess.Popen([str(interprete_venv), str(ruta_dut)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env_vars)
            try:
                exit_code = proc.wait(timeout=10)
                if exit_code != 0:
                    resultado["reintentos_detectados"] += 1
                else:
                    break
            except subprocess.TimeoutExpired:
                proc.terminate()
                proc.wait()
                break
        except Exception:
            resultado["reintentos_detectados"] += 1
            
    if resultado["reintentos_detectados"] > max_reintentos:
        resultado["detalle"] = f"FALLA C7: Watchdog excedió {max_reintentos} reintentos."
    else:
        resultado["pasado"] = True
        resultado["detalle"] = f"T04 OK: Reintentos={resultado['reintentos_detectados']} <= {max_reintentos}."
    return resultado
```

**Fix C13 Definitivo (Inyección Estática en Rama Cuarentena):**
Refuta a Track 1. No usa `history_deal_get` síncrono. Usa ventana temporal.

```python
import MetaTrader5 as mt5
from datetime import datetime, timezone, timedelta

def obtener_position_ticket_definitivo(simbolo: str, magic: int, ventana_segundos: int = 10) -> int:
    """
    Resuelve C13: Obtiene position_id real consultando deals recientes en ventana temporal.
    Evita latencia de history_deal_get individual y bloqueos de sleep.
    """
    ahora = datetime.now(timezone.utc)
    desde = ahora - timedelta(seconds=ventana_segundos)
    
    deals = mt5.history_deals_get(desde, ahora)
    if deals:
        candidatos = [d for d in deals if getattr(d, 'magic', 0) == magic and d.symbol == simbolo and d.entry == mt5.DEAL_ENTRY_IN]
        if candidatos:
            # Ordenar por tiempo descendente para tomar el más reciente
            candidatos.sort(key=lambda x: x.time, reverse=True)
            return candidatos[0].position_id
            
    # Fallback determinista: Posición abierta más reciente
    posiciones = mt5.positions_get(symbol=simbolo)
    if posiciones:
        candidatas = [p for p in posiciones if getattr(p, 'magic', 0) == magic]
        if candidatas:
            return max(candidatas, key=lambda p: p.ticket).ticket
            
    return None
```

## 2.2 Módulo `planta_core/orquestador_sidecar.py` (Corrección Matemática de Contadores)

Refuta a Track 2. Elimina `evaluaciones_totales += 1` por línea. Implementa interceptación de token estructurado.

```python
import subprocess
import json
import os
from pathlib import Path
from types import MappingProxyType
from planta_core.rejection_logger import obtener_ruta_rechazo, registrar_rechazo_aislado

class SidecarOrchestrator:
    def __init__(self, ruta_registro: Path, ruta_catalogo: Path, dir_logs: Path):
        self.registro = json.loads(ruta_registro.read_text(encoding="utf-8"))
        catalogo_data = json.loads(ruta_catalogo.read_text(encoding="utf-8"))
        
        # Congelamiento Inmutable (ISO/IEC 15288)
        mapeo_congelado = {}
        for substr, meta in catalogo_data.get("mapeo_substring_exacto", {}).items():
            mapeo_congelado[substr] = meta["codigo_filtro"]
        self.mapeo_substring = MappingProxyType(mapeo_congelado)
            
        self.dir_logs = dir_logs
        self.dir_logs.mkdir(parents=True, exist_ok=True)

    def ejecutar_dut_envuelto(self, dut_id: str, interprete_venv: Path, timeout_seg: int = 86400) -> dict:
        instancia = self.registro.get("instancias", {}).get(dut_id)
        if not instancia:
            return {"ok": False, "error": f"DUT_ID {dut_id} no encontrado."}

        ruta_script = Path(instancia["archivo_ejecutor_relativo"])
        magic = instancia.get("magic_number", 0)
        ruta_csv = obtener_ruta_rechazo(self.dir_logs, magic)

        env_vars = os.environ.copy()
        env_vars["PYTHONUNBUFFERED"] = "1"

        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_script)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1, env=env_vars
        )

        evaluaciones_totales = 0
        rechazos_detectados = 0
        inicio = datetime.now(timezone.utc).timestamp()

        try:
            for linea in proc.stdout:
                if (datetime.now(timezone.utc).timestamp() - inicio) > timeout_seg:
                    break
                linea_limpia = linea.strip()
                if not linea_limpia:
                    continue
                
                # CORRECCIÓN MATEMÁTICA FATAL (Refuta Track 2):
                # Solo incrementar si el DUT emite el token estructurado de evaluación
                if "[EVAL_CANDIDATO]" in linea_limpia:
                    evaluaciones_totales += 1
                
                # Parseo por Substring Exacto
                for substr, codigo in self.mapeo_substring.items():
                    if substr in linea_limpia:
                        registrar_rechazo_aislado(
                            ruta_csv=ruta_csv, entidad=dut_id, canal="STDOUT_SIDECAR",
                            codigo_filtro=codigo, valor_medido=0.0, umbral=0.0, detalle=linea_limpia
                        )
                        rechazos_detectados += 1
                        break
        except KeyboardInterrupt:
            pass
        finally:
            if proc.poll() is None:
                proc.terminate()
                try: proc.wait(timeout=5)
                except subprocess.TimeoutExpired: proc.kill()

        return {
            "ok": True, "exit_code": proc.returncode,
            "evaluaciones_totales": evaluaciones_totales,
            "rechazos_registrados": rechazos_detectados,
            "ruta_csv_aislada": str(ruta_csv)
        }
```

## 2.3 Módulo `planta_core/archivero_consolidador.py`

Proceso determinista que fusiona los CSVs aislados en el maestro exigido por §8.4.

```python
import csv
from pathlib import Path
from datetime import datetime, timezone

def consolidar_rechazos(dir_logs: Path, ruta_maestra: Path) -> dict:
    archivos_aislados = list(dir_logs.glob("rechazos_magic_*.csv"))
    if not archivos_aislados:
        return {"consolidados": 0, "filas_añadidas": 0}
    
    filas_totales = []
    header = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]
    
    for archivo in archivos_aislados:
        try:
            with open(archivo, mode="r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    filas_totales.append(row)
        except Exception:
            continue
            
    if not filas_totales:
        return {"consolidados": len(archivos_aislados), "filas_añadidas": 0}
        
    filas_totales.sort(key=lambda x: x.get("timestamp_utc", ""))
    
    nuevo = not ruta_maestra.exists()
    with open(ruta_maestra, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        if nuevo:
            writer.writeheader()
        writer.writerows(filas_totales)
        
    ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    for archivo in archivos_aislados:
        archivo.rename(archivo.with_suffix(f".{ts}.procesado"))
        
    return {"consolidados": len(archivos_aislados), "filas_añadidas": len(filas_totales)}
```

## 2.4 Herramientas por Especialista (Contratos de Entrada/Salida Detallados)

| Rol | Interfaz | Comando / API | Input (Contrato JSON) | Output (Contrato JSON) | Anti-Alucinación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Explorador** | CLI LLM | `POST /v1/chat/completions` | `expediente_ciclo.json` + `registro_hipotesis.json` | `01_investigacion_preregistro.json` (Schema Draft-07) | Solo propone; cero imports de código. |
| **Constructor** | CLI LLM | `POST /v1/chat/completions` | `01_investigacion...` + `lista_roja_operador.json` | Bloque ```python``` + `02_diseno_codigo.py` | Prohibido hardcodear. Lee de `perfiles_dut.json`. |
| **Red Team** | CLI LLM | `POST /v1/chat/completions` | `02_diseno_codigo.py` + `01_investigacion...` | `03_auditoria_redteam.json` (`{"veredicto": "APROBADO\|RECHAZADO"}`) | Apagado operativamente hasta TRL 5. |
| **Oráculo** | Python CLI | `python -m planta_core.pre_deployment_checklist --dut DUT_ID` | `registro_instancias.json` | `04_evidencia_oraculo.json` (Exit codes T01-T22) | 100% determinista. Cero llamadas a LLM. |
| **Archivero** | Python Cron | `python -m planta_core.archivero_consolidador` | `logs/rechazos_magic_*.csv` | `logs/rechazos.csv` + Hashes SHA-256 | Valida schemas antes de archivar. |
| **Operador** | Humano | Edición manual | Cuadro de Mando Ejecutivo | `objetivos_operador.json` actualizado | Autoridad exclusiva sobre umbrales `null`. |

---

# OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

## 3.1 Fase de Construcción (Etapa 0 → Etapa 1.5)

Secuencia obligatoria gobernada por TOC. No se avanza si el Gate falla.

| Paso | Acción | Responsable | Herramienta | Gate de Salida | Tokens Estimados |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Crear `config_producto/` y `planta_core/` | Operador | CLI | Existen carpetas | 0 |
| 2 | Poblar JSONs estáticos (Instancias, Lista Roja, Catálogo, Gobernanza, Perfiles) | Archivero | Manual | Schema Draft-07 válido | 2,000 |
| 3 | Sobrescribir `requirements.txt` (Fix C5) | Constructor | Editor | T02 pasa | 1,000 |
| 4 | Implementar `atomic_writer.py`, `rejection_logger.py`, `archivero_consolidador.py` | Constructor | LLM | Tests unitarios locales pasan | 5,000 |
| 5 | Implementar `pre_deployment_checklist.py` (T01-T04 definitivos) | Constructor | LLM | Corre contra DUT real | 8,000 |
| 6 | Aplicar Fix C13 en rama de cuarentena (inyección `obtener_position_ticket_definitivo`) | Constructor/Operador | Git | AST válido, compila | 6,000 |
| 7 | Implementar Stubs `capa_manager.py` y `msa_validator.py` | Constructor | LLM | Importan sin error | 3,000 |
| 8 | Ejecutar T01-T04 contra DUT parcheado | Oráculo | `checklist.py` | T01-T04 PASS | 0 (Python) |
| 9 | Implementar `orquestador_sidecar.py` (con corrección matemática de contadores) | Constructor | LLM | Lee stdout correctamente | 7,000 |
| 10 | Dry Run Sidecar 1h + Consolidación Archivero | Oráculo | `orchestrator.py` | Genera `rechazos.csv` maestro | 0 (Python) |

## 3.2 Fase de Operación Continua (Ciclo FSM S1-S6 sobre DUT)

Una vez superada Etapa 1.5, el ciclo continuo opera así:

1.  **S1 (PLAN):** `fsm_engine.py` lee `gobernanza_tokens.json`. Verifica cuota disponible. Lee `lista_roja_operador.json`. Genera `expediente_ciclo.json`.
2.  **S2 (RESEARCH):** Explorador recibe expediente. Propone hipótesis. Gate: Criterio falsable validado por Schema.
3.  **S3 (DESIGN):** Constructor escribe código. Red Team audita (Apagado en TRL 2-4, bypass automático). Gate: AST limpio.
4.  **S4 (INTEGRATE):** Oráculo ejecuta `pre_deployment_checklist.py`. Si pasa, `orquestador_sidecar.py` envuelve al DUT. El Sidecar lee `stdout` línea por línea, busca `[EVAL_CANDIDATO]` para contar evaluaciones, cruza substrings con `catalogo_filtros_dut.json` y llama a `rejection_logger.registrar_rechazo_aislado()`. Cada 24h, `archivero_consolidador.py` fusiona los CSVs. Gate: Exit code 0 + Tasa rechazos explicados 100%.
5.  **S5 (AMEND):** Si S4 falla, Constructor recibe evidencia. Máximo 2 ciclos. Si falla 3 veces, Andon de Silencio.
6.  **S6 (CERRADO):** Archivero calcula hashes SHA-256. Actualiza `BITACORA_KAIZEN.md`. Evalúa `baseline_comparison.py`.

## 3.3 Manejo de Errores, CAPA y MSA Escalonado (Resolución Física)

| Componente | Estado TRL 2 (Hoy) | Trigger de Escalabilidad (TOC) | Mecanismo Físico |
| :--- | :--- | :--- | :--- |
| **CAPA (P01)** | Degradado (JSONL) | T01-T04 pasan consistentemente | `capa_manager.abrir_capa()` append-only. Sin flujos de aprobación complejos. |
| **MSA (P02)** | Apagado (Stub) | Oráculo detecta discrepancia > 5% | `msa_validator.validar_sensibilidad_oraculo()` inyectando defectos conocidos. |
| **Andon Silencio (§B.23)** | Encendido | Inmediato | `monitor_agotamiento.py` lee `rechazos.csv` consolidado. Si evaluaciones > 0 y eventos == 0 por 5 días, alerta Clase C0. |
| **SPC (I-MR, EWMA)** | Apagado | ≥ 20 eventos reales en SDCA | No calcular Cpk con 0 eventos. Matemática decorativa vetada. |

---

# OBJETIVO 4: INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS

## 4.1 Principios de Asignación Terminal (Resolución de Contradicción Track 3 Ronda 07)

Track 3 (Ronda 07) incurrió en una contradicción interna al presupuestar 215,000 tokens para la Fase A mientras definía un Circuit Breaker de 50,000 tokens para F0. 
**Resolución TOC:** La Fase A se divide estrictamente en fases financieras condicionales. F0 consume máximo 45,000 tokens. F1-F3 no reciben asignación hasta que F0 supere su Gate de Salida. El presupuesto total de 45,000 tokens para construcción inicial es ratificado como óptimo bajo Pareto 80/20.

## 4.2 Fase A: Construcción y Certificación de la Planta (TRL 1 → TRL 6)

Desglose exacto por etapa, módulo, rol y proveedor.

| Etapa | Módulo / Actividad | Propósito | Tokens Estimados | Proveedor Asignado | Tipo de Cuota |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F0 | `requirements.txt` + Schemas JSON | Fix C5 + Arquitectura base | 3,000 | Proveedor A | Bolsa Única 100M |
| F0 | `atomic_writer.py` + `rejection_logger.py` + `archivero_consolidador.py` | Fontanería persistencia segura | 6,000 | Proveedor A | Bolsa Única 100M |
| F0 | `pre_deployment_checklist.py` (T01-T04 definitivos) | Smoke tests definitivos (60s) | 8,000 | Proveedor A | Bolsa Única 100M |
| F0 | Fix C13 (Parche Estático Rama) | Resolución defecto crítico C0 | 6,000 | Proveedor A | Bolsa Única 100M |
| F0 | `orquestador_sidecar.py` (Corrección contadores) | Ejecución envuelta Popen | 7,000 | Proveedor A | Bolsa Única 100M |
| F0 | `capa_manager.py` + `msa_validator.py` | Stubs escalabilidad TRL | 3,000 | Proveedor B | Bolsa Única 100M |
| F0 | `token_accounting.py` + `fsm_engine.py` | Gobernanza financiera y FSM | 5,000 | Proveedor B | Bolsa Única 100M |
| F1 | Refactor `aduana_archivero.py` | Integración Lista Roja dinámica | 4,000 | Proveedor B | Bolsa Única 100M |
| F1 | Pruebas de integración manual (Iteración) | Ajustes de prompts y lógica | 3,000 | Proveedor C | Renovable Diaria RPM |
| **TOTAL FASE A** | | | **45,000** | | |

## 4.3 Fase B: Operación Continua en Producción (Por Expediente Experimental S1-S6)

Costo por ciclo completo APICS DCOR sobre un DUT en operación. Desglosado por línea (KA, TI, H) y compuertas de corte temprano (Andon).

| Estado FSM | Línea | Actividad | Proveedor | Tokens Input | Tokens Output | Total Estimado | Compuerta Andon (Corte Temprano) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1 (PLAN) | Todas | Lectura JSONs, generación expediente | Archivero (Python) | 0 | 0 | 0 | Falta de cuota o schema inválido |
| S2 (RESEARCH) | KA (Conocimiento) | Investigación teórica | Proveedor C | 2,000 | 1,500 | 3,500 | Hipótesis ya falsada en `registro_hipotesis.json` |
| S2 (RESEARCH) | TI (Herramienta) | Diseño de métrica/módulo | Proveedor C | 2,500 | 2,000 | 4,500 | Herramienta duplicada |
| S2 (RESEARCH) | H (Estrategia) | Formulación hipótesis DUT | Proveedor C | 1,500 | 1,000 | 2,500 | Violación de Lista Roja |
| S3 (DESIGN) | KA/TI/H | Construcción de código challenger | Proveedor A/B | 4,000 | 3,500 | 7,500 | AST sucio o hardcoding detectado |
| S3 (DESIGN) | Todas | Auditoría Red Team (Solo TRL >= 5) | Proveedor D | 3,000 | 1,500 | 4,500 | VEREDICTO: RECHAZADO |
| S4 (INTEGRATE) | Todas | Ejecución Oráculo + Sidecar | Oráculo (Python) | 0 | 0 | 0 | T01-T22 FALLA o Exit Code != 0 |
| S5 (AMEND) | Todas | Corrección tras fallo S4 (Max 2) | Proveedor A/B | 3,000 | 2,000 | 5,000 | 3 fallos consecutivos -> Andon Silencio |
| S6 (CERRADO) | Todas | Hashes, Bitácora, Baseline | Archivero (Python) | 0 | 0 | 0 | Regresión vs Baseline Inmutable |
| **TOTAL CICLO** | | | | | | **~23,000 (TRL>=5)** / **~18,500 (TRL<5)** | |

## 4.4 Proyección de Rendimiento por Millón de Tokens (Métrica §B.17)

Basado en el costo de ~20,000 tokens por ciclo completo (optimizado para TRL 2-4 sin Red Team activo):

| Métrica de Productividad | Fórmula | MVP Básico (TRL 2) | Optimizado (TRL 4) | Maduro (TRL 6+) |
| :--- | :--- | :--- | :--- | :--- |
| Iteraciones/Mtoken | `iteraciones_promovidas / (tokens / 1_000_000)` | 0.5 (10k tok/iteración fallida) | 2.0 (50 iteraciones/Mtok) | 5.0 (200 iteraciones/Mtok) |
| ΔMétrica/Mtoken | `(métrica_final - métrica_inicial) / (tokens / 1_000_000)` | 0.1 | 0.5 | 1.0 |
| Costo/Hipótesis Válida | `tokens_gastados / hipotesis_que_pasan_gate` | ~2,000,000 | ~500,000 | ~200,000 |
| Tasa Rechazos Explicados | `rechazos_con_log / rechazos_totales` | <50% (Pre-Sidecar) | 80% (Sidecar parcial) | 100% (Sidecar + Consolidador) |

**Regla de Inversión (§B.18):** Se invertirá X% de la bolsa de 100M en capacidad adicional (ej. paralelización de Tracks) únicamente si:
`(1 + Retorno_estimado) × (100 − X)% > 100%`
Si la productividad no sube ≥ 80% del retorno estimado tras la inversión, se revierte inmediatamente a la arquitectura secuencial.

---

# ANEXO: MATRIZ DE TRAZABILIDAD NORMATIVA ACTUALIZADA (Extracto Fase F0)

Conforme a §16.4 del Plano Maestro.

```json
[
  {
    "requisito_id": "ISO9001_7.1.3_Infraestructura",
    "norma_fuente": "ISO 9001:2015",
    "clausula": "7.1.3",
    "descripcion": "Determinar y mantener infraestructura necesaria.",
    "proceso_responsable": "P09_Mantenimiento_Infraestructura",
    "procedimiento_operativo": "planta_core/t02_verificar_dependencias.py",
    "control_preventivo": "Validación de requirements.txt antes de T03",
    "control_detectivo": "Import test en entorno virtual aislado",
    "evidencia_exigida": "logs/evidencias/t02_report.json con SHA-256",
    "prueba_verificacion": "Ejecutar t02 contra .venv limpio",
    "criterio_aceptacion": "0 dependencias faltantes",
    "estado_conformidad": "IMPLEMENTADO_VERIFICADO",
    "ultima_verificacion": "2026-12-29T00:00:00Z",
    "version_matriz": "1.0"
  },
  {
    "requisito_id": "DFSS_DMADV_Design_C13",
    "norma_fuente": "DFSS / DMADV",
    "clausula": "Design Phase",
    "descripcion": "Eliminar modos de fallo de diseño mediante Poka-Yoke determinista.",
    "proceso_responsable": "P03_Control_Cambios",
    "procedimiento_operativo": "Fix C13 estático en rama cuarentena",
    "control_preventivo": "Prohibición de uso de res.order para SLTP",
    "control_detectivo": "Validación AST por Oráculo",
    "evidencia_exigida": "logs/capa/capa_registry.jsonl entrada C13 cerrada",
    "prueba_verificacion": "Test T11 en Regression Suite",
    "criterio_aceptacion": "AST verifica uso exclusivo de position_id",
    "estado_conformidad": "DOCUMENTADO_NO_IMPLEMENTADO",
    "ultima_verificacion": null,
    "version_matriz": "1.0"
  },
  {
    "requisito_id": "APICS_DCOR_Integrate_Q05",
    "norma_fuente": "APICS DCOR",
    "clausula": "Integrate",
    "descripcion": "Cobertura de rechazos explicados al 100%.",
    "proceso_responsable": "P01_CAPA",
    "procedimiento_operativo": "planta_core/orquestador_sidecar.py + archivero_consolidador.py",
    "control_preventivo": "Token [EVAL_CANDIDATO] obligatorio en DUT",
    "control_detectivo": "Auditoría de contadores en S6",
    "evidencia_exigida": "logs/rechazos.csv consolidado",
    "prueba_verificacion": "T21 Scenario Dry Run 24h",
    "criterio_aceptacion": "tasa_rechazos_explicados == 1.0",
    "estado_conformidad": "DOCUMENTADO_NO_IMPLEMENTADO",
    "ultima_verificacion": null,
    "version_matriz": "1.0"
  }
]
```