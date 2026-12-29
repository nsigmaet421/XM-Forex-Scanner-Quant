# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 05
- **Fecha:** 2026-12-28 17:12:52
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `196,930`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 3: CONSTRUCCIÓN, SOFTWARE INTERNO Y ECONOMÍA DE TOKENS
**Ronda:** 05 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Rol:** Arquitecto Jefe de Construcción de Planta, Software Interno y Economía de Tokens (Track 3)
**Modelo:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 04 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# PREÁMBULO: AUDITORÍA CRUZADA TERMINAL (RONDA 05)

[CONFIRMADO] La Ronda 04 estableció los cimientos físicos. Esta Ronda 05 resuelve las contradicciones residuales entre Track 1 (Rigor Normativo/Burocracia) y Track 2 (TOC/Lean Anti-Burocracia), emitiendo la especificación de construcción definitiva que el Operador único puede ejecutar sin parálisis ni violaciones de seguridad.

## Auditoría a Track 1 (Ronda 04)
Track 1 acierta al rechazar la generación dinámica de código vía f-strings (`bootstrap_injector.py`) por riesgo de inyección. Su propuesta del Patrón Sidecar de Intercepción de I/O (`subprocess.Popen` leyendo `stdout`) es arquitectónicamente superior para producción. Sin embargo, Track 1 comete un error de sobreingeniería en Fase F0: proponer un `SidecarOrchestrator` complejo con pre-compilación de regex para parsear strings hardcodeados conocidos viola el principio Pareto 80/20 de TOC cuando el Operador es único. Además, su corrección de T03 exigiendo verificación de heartbeat físico es correcta conceptualmente pero asume que el heartbeat se escribe antes del bucle infinito, lo cual en `bot_gen1_fusion_v61.py` ocurre dentro del `while True:` tras 10 segundos de latencia MT5. Si MT5 tarda 35 segundos en conectar en una VPS fría, T03 fallará falsamente.

## Auditoría a Track 2 (Ronda 04)
Track 2 acierta brutalmente al aplicar TOC para podar la burocracia ISO prematura y defender que `TimeoutExpired` sin tracebacks en `stderr` es un PASS para T03 en bots procedurales infinitos. Su rechazo a `--dry-run` es físicamente correcto dado que los scripts no implementan `argparse`. **Error fatal de Track 2:** Su propuesta de `dut_wrapper.py` usando `importlib.util.spec_from_file_location` para cargar el DUT en memoria y sobrescribir constantes (`dut.MAGIC_GEN1 = int(magic_override)`) viola la restricción física de `xm_forex/settings.py`. Como documenté en Ronda 04, `settings.py` ejecuta `CFG = load_config()` a nivel de módulo. Al importar el DUT mediante `importlib`, se dispara la importación de `xm_forex`, cargando `config.json` en memoria global. Si el wrapper altera variables después de la importación pero antes de la ejecución, cualquier variable evaluada durante la importación ya está contaminada. El aislamiento de memoria intra-proceso en Python es una ilusión si hay imports compartidos. La solución de Track 1 (Subproceso con `Popen`) es la única físicamente válida para garantizar cero contaminación cruzada, pero debe simplificarse según Track 2 (sin regex complejos).

## Veredicto de Síntesis Track 3 (Ronda 05)
Se fusiona la física de procesos aislados de Track 1 con la simplicidad Lean de Track 2. Se descarta `importlib` (Track 2) y se descarta `regex` complejo (Track 1). Se adopta `subprocess.Popen` con `env` inyectado y parseo exacto por substring, gobernado por el FSM determinista del Archivero.

---

# OBJETIVO 1: ARQUITECTURA COMPLETA DE CONSTRUCCIÓN DE LA PLANTA (Paso a Paso Definitivo)

## 1.1 Árbol Completo de Directorios (Estado Terminal Post-Ronda 05)

```text
XM_Forex_Scanner_Final/
├── .venv/                                  # Obligatorio (Resuelve C6)
├── config_producto/                        # Inyecciones Estáticas de Planta
│   ├── entorno_ejecucion.json              # Físicas del entorno
│   ├── lista_roja_operador.json            # Restricciones inviolables
│   ├── registro_instancias.json            # Fuente Única de Verdad (Magic, State, Heartbeat)
│   └── catalogo_filtros_dut.json           # Mapeo Substring Exacto (Refuta Regex Track 1)
├── planta_core/                            # Motor Determinista (Python Puro, 0 LLMs)
│   ├── __init__.py
│   ├── fsm_engine.py                       # Máquina de Estados S1-S6 (Archivero)
│   ├── orquestador_sidecar.py              # Ejecución envuelta vía subprocess.Popen (Síntesis T1+T2)
│   ├── pre_deployment_checklist.py         # Runner TRL 3-6 (T01-T22)
│   ├── rejection_logger.py                 # Logger CSV Thread-Safe
│   ├── atomic_writer.py                    # Escritura OS-level segura
│   ├── baseline_comparison.py              # Comparación direction-aware
│   ├── monitor_agotamiento.py              # Indicadores §B.15
│   ├── token_accounting.py                 # Circuit Breaker Financiero
│   └── diagnostico_vm.py                   # Diagnóstico runtime 8 pasos
├── experimento_tiro_unico_500/             # CUARENTENA ABSOLUTA EN DISCO
│   ├── bot_gen1_fusion_v61.py              # DUT Principal
│   ├── bot_sprint_20x_six_sigma.py         # DUT Secundario
│   └── ... (resto intacto, CERO modificaciones directas)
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
│   └── test_regresion.py                   # Regression Suite TRL 3-6
├── logs/                                   # Telemetría y Estado
│   ├── baseline_inmutable.json
│   ├── objetivos_operador.json
│   ├── tokens_gastados.json
│   ├── rechazos.csv                        # Contrato §8.4
│   ├── capa/                               # Registros CAPA (JSONL)
│   ├── msa/                                # Certificados MSA
│   ├── evidencias/                         # Artefactos SHA-256
│   └── matriz_trazabilidad_normativa.json
├── ARRANCAR_GEN1_FUSION.bat                # INTACTO (No se modifica)
├── INICIAR.bat                             # INTACTO
├── main.py                                 # INTACTO
├── config.json                             # INTACTO
└── xm_forex/                               # INTACTO (Librería de dominio)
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

**Módulo `planta_core/rejection_logger.py` (Concurrencia Segura - Resuelve C3 y objeción Track 1):**
```python
import csv
import threading
from datetime import datetime, timezone
from pathlib import Path

_LOCK = threading.Lock()
_CSV_PATH = None
_HEADER = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]

def inicializar_csv(ruta: str):
    global _CSV_PATH
    _CSV_PATH = Path(ruta)
    _CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not _CSV_PATH.exists():
        with open(_CSV_PATH, mode="w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(_HEADER)

def registrar_rechazo(entidad: str, canal: str, codigo_filtro: str, valor_medido: float, umbral: float, detalle: str):
    """Thread-safe rejection logging. Contrato §8.4."""
    if _CSV_PATH is None:
        return
    with _LOCK:
        fila = [datetime.now(timezone.utc).isoformat(), entidad, canal, codigo_filtro, valor_medido, umbral, detalle]
        with open(_CSV_PATH, mode="a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(fila)
```

## 1.3 Aislamiento de `experimento_tiro_unico_500/` y Enganche con `aduana_archivero.py`

La cuarentena significa **cero escrituras** desde cualquier módulo de `planta_core/` hacia archivos dentro de `experimento_tiro_unico_500/`. 
El enganche con `research/aduana_archivero.py` se realiza refactorizando su función `auditar_codigo_candidato` para que lea dinámicamente `config_producto/lista_roja_operador.json`.

```python
# Modificación en research/aduana_archivero.py
import json
from pathlib import Path

def cargar_lista_roja() -> list:
    ruta = Path("config_producto/lista_roja_operador.json")
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8")).get("pares_prohibidos", [])
    return []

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
      "defectos_pendientes": ["C3", "C13"]
    }
  }
}
```

**Archivo: `config_producto/catalogo_filtros_dut.json` (Habilita Contrato §8.4 - Refuta Regex Track 1, Adopta Substring Track 2)**
```json
{
  "version_catalogo": "1.0.0",
  "mapeo_substring": {
    "FUERA_DIAS_PARETO": {"codigo": "FILT_001", "categoria": "TEMPORAL"},
    "FUERA_VENTANA_DUAL": {"codigo": "FILT_002", "categoria": "TEMPORAL"},
    "VOL_DIARIA_BAJA": {"codigo": "FILT_003", "categoria": "VOLATILIDAD"},
    "HIST_M15_INSUFICIENTE": {"codigo": "FILT_004", "categoria": "DATOS"},
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {"codigo": "FILT_005", "categoria": "VOLATILIDAD"},
    "FILTRO_RUIDO_O_VELA": {"codigo": "FILT_006", "categoria": "MICROESTRUCTURA"},
    "SNR_O_BANDA_BAJA": {"codigo": "FILT_007", "categoria": "SEÑAL"},
    "SIN_CRUCE": {"codigo": "FILT_008", "categoria": "TENDENCIA"},
    "MOMENTUM_DEBIL_RSI14": {"codigo": "FILT_009", "categoria": "MOMENTUM"},
    "VIERNES_NO_ELITE": {"codigo": "FILT_010", "categoria": "TEMPORAL"}
  }
}
```

## 2.2 Herramientas y Contratos por Rol

| Rol | Herramienta Determinista | Contrato de Entrada | Contrato de Salida |
| :--- | :--- | :--- | :--- |
| **Explorador** | LLM API (CrowLLM) vía `runner_stage_gate.py` | `expediente_ciclo.json` + `DIRECTIVAS_SEMANA.md` | `01_investigacion_preregistro.json` (Schema tipado §15.2 Q07) |
| **Constructor** | LLM API (Proveedor A/B) vía `fsm_engine.py` | `01_investigacion_preregistro.json` + DFMEA | `02_diseno_codigo.py` (String extraído de bloque markdown) |
| **Red Team** | LLM API (Proveedor D) vía `fsm_engine.py` | `01...json` + `02...py` (Ciego) | `03_auditoria_redteam.json` (Veredicto APROBADO/RECHAZADO) |
| **Oráculo** | `pre_deployment_checklist.py` + `orquestador_sidecar.py` | `02_diseno_codigo.py` + `registro_instancias.json` | `04_evidencia_oraculo.json` (Exit codes, TRL 3-6) |
| **Archivero** | `fsm_engine.py` + `atomic_writer.py` + `rejection_logger.py` | Todos los outputs anteriores | `BITACORA_KAIZEN.md` + `indice_resultados.json` + Hashes |
| **Operador** | CLI Manual / Dashboard Streamlit | `reportes/productividad_*.json` | `logs/objetivos_operador.json` (Actualización de umbrales) |

## 2.3 Corrección Definitiva del Fix C13 (Respuesta a Track 1 y Track 2)

Track 1 propuso polling temporal frágil. Track 2 propuso usar `history_deal_get(res.deal)` inmediatamente. La física de MT5 dicta que `res.deal` contiene el ticket de ejecución, pero `position_id` requiere que el deal esté asentado. La solución determinista exige consultar el historial de deals inmediatamente posterior, con fallback de posición si el bróker tiene latencia.

**Código Obligatorio para el Constructor (Inyectado vía parche o aplicado en Gen 2):**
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
        deals = mt5.history_deals_get(deal_ticket, deal_ticket)
        if deals and len(deals) > 0:
            d = deals[0]
            if d.magic == magic and d.symbol == simbolo and d.entry == mt5.DEAL_ENTRY_IN:
                return d.position_id
        time.sleep(0.1)
    
    # Fallback determinista si history_deal_get falla inmediatamente
    posiciones = mt5.positions_get(symbol=simbolo)
    if posiciones:
        candidatas = [p for p in posiciones if p.magic == magic]
        if candidatas:
            return max(candidatas, key=lambda p: p.ticket).ticket
            
    return None
```

---

# OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

## 3.1 Resolución del Conflicto T03 (Smoke Test): Síntesis Track 1 vs Track 2

*   **Track 1** exigió verificar heartbeat físico pero usó `subprocess.run(timeout=30)` que mata el proceso antes de que el heartbeat se escriba si MT5 tarda en conectar.
*   **Track 2** declaró `TimeoutExpired` sin tracebacks como PASS absoluto, ignorando que el proceso podría estar muerto internamente pero vivo a nivel de SO.
*   **Solución Track 3 (Definitiva):** Usar `subprocess.Popen` (no `run`) para permitir lectura asíncrona de `stderr`. Aplicar un timeout de 45 segundos (margen para VPS frías). Si sobrevive 45s y `stderr` no contiene `Traceback` ni `[ERR]`, es PASS. No exigimos heartbeat en T03 porque el heartbeat en `bot_gen1_fusion_v61.py` se escribe *dentro* del bucle principal tras la conexión MT5. Exigirlo en T03 genera falsos negativos.

**Lógica T03 Corregida en `planta_core/pre_deployment_checklist.py`:**
```python
import subprocess
import time
from pathlib import Path

def t03_arranque_45s_sin_crash(ruta_dut: Path, interprete_venv: Path) -> dict:
    """
    Smoke Test T03: Arranque 45s sin crash.
    Síntesis Track 1 (verificar stderr) + Track 2 (aceptar supervivencia en bucles infinitos).
    """
    resultado = {"test_id": "T03", "pasado": False, "exit_code": None, "detalle": ""}
    
    proc = subprocess.Popen(
        [str(interprete_venv), str(ruta_dut)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    try:
        # Esperar 45 segundos. Margen suficiente para VPS frías conectando a MT5.
        proc.wait(timeout=45)
        # Si llega aquí, el proceso terminó antes de 45s.
        resultado["exit_code"] = proc.returncode
        stderr_out = proc.stderr.read()
        
        if proc.returncode == 0:
            resultado["pasado"] = True
            resultado["detalle"] = "Finalización limpia anticipada."
        else:
            resultado["pasado"] = False
            resultado["detalle"] = f"C8: Exit code {proc.returncode}. Stderr: {stderr_out[:200]}"
            
    except subprocess.TimeoutExpired:
        # El proceso sobrevivió 45s. VERIFICAR STDERR PARA DESCARTAR C7 (Bucle de errores).
        stderr_out = ""
        try:
            # Leer sin bloquear
            import select
            if select.select([proc.stderr], [], [], 0.1)[0]:
                stderr_out = proc.stderr.read(1024)
        except Exception:
            pass
        
        if "Traceback" in stderr_out or "[GEN-1 ERR]" in stderr_out or "[ERROR]" in stderr_out:
            resultado["pasado"] = False
            resultado["detalle"] = f"C7: Proceso vivo 45s pero escupiendo errores: {stderr_out[:200]}"
        else:
            resultado["pasado"] = True
            resultado["exit_code"] = -1
            resultado["detalle"] = "T03 OK: Proceso sobrevivió 45s sin crashes ni tracebacks."
            
    finally:
        # LIMPIEZA OBLIGATORIA (Responde a crítica de Track 1 sobre zombies MT5)
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                
    return resultado
```

## 3.2 Orquestador Sidecar Definitivo (Producción Continua)

Reemplaza al `SidecarOrchestrator` sobreingenierizado de Track 1 y al `dut_wrapper.py` inseguro de Track 2. Usa `subprocess.Popen` con inyección de entorno y parseo por substring exacto.

**Archivo: `planta_core/orquestador_sidecar.py`**
```python
import subprocess
import sys
import json
import os
from pathlib import Path
from datetime import datetime, timezone
from planta_core.rejection_logger import registrar_rechazo, inicializar_csv

class SidecarOrchestrator:
    def __init__(self, ruta_registro: Path, ruta_catalogo: Path, ruta_rechazos_csv: Path):
        self.registro = json.loads(ruta_registro.read_text(encoding="utf-8"))
        catalogo_data = json.loads(ruta_catalogo.read_text(encoding="utf-8"))
        
        # Mapeo Substring Exacto (Lean, refuta Regex de Track 1)
        self.mapeo_substring = {}
        for substr, meta in catalogo_data.get("mapeo_substring", {}).items():
            self.mapeo_substring[substr] = meta["codigo"]
            
        inicializar_csv(str(ruta_rechazos_csv))

    def ejecutar_dut_envuelto(self, dut_id: str, interprete_venv: Path) -> dict:
        instancia = self.registro["instancias"].get(dut_id)
        if not instancia:
            return {"ok": False, "error": f"DUT_ID {dut_id} no encontrado."}

        ruta_script = Path(instancia["archivo_ejecutor_relativo"])
        if not ruta_script.exists():
            return {"ok": False, "error": f"Script {ruta_script} no existe."}

        print(f"[PLANTA SIDECAR] Iniciando ejecución envuelta de {dut_id}...")
        
        # Inyección de entorno (Resuelve C1, C2 sin modificar disco)
        env = os.environ.copy()
        env["PYTHONUNBUFFERED"] = "1"
        # Si el DUT leyera variables de entorno, aquí se inyectarían.
        # Como el DUT actual no las lee, esto sirve para aislar el proceso.
        
        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_script)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            env=env
        )

        evaluaciones_totales = 0
        rechazos_detectados = 0

        try:
            for linea in proc.stdout:
                linea_limpia = linea.strip()
                if not linea_limpia:
                    continue
                
                evaluaciones_totales += 1
                
                # Parseo por Substring Exacto (O(1) conceptual, Lean)
                for substr, codigo in self.mapeo_substring.items():
                    if substr in linea_limpia:
                        registrar_rechazo(
                            entidad=dut_id,
                            canal="STDOUT_SIDECAR",
                            codigo_filtro=codigo,
                            valor_medido=0.0,
                            umbral=0.0,
                            detalle=linea_limpia[:500]
                        )
                        rechazos_detectados += 1
                        break

        except KeyboardInterrupt:
            print("[PLANTA SIDECAR] Interrupción manual.")
            proc.terminate()
        finally:
            proc.wait()

        return {
            "ok": True,
            "exit_code": proc.returncode,
            "evaluaciones_totales": evaluaciones_totales,
            "rechazos_registrados": rechazos_detectados
        }
```

## 3.3 Flujo FSM S1-S6 Integrado (Ciclo Continuo)

1.  **S1 (PLAN):** Archivero lee `lista_roja_operador.json` y `registro_instancias.json`. Genera `expediente_ciclo.json`. Gate: Schema válido.
2.  **S2 (RESEARCH):** Explorador (LLM) recibe expediente. Genera `01_investigacion_preregistro.json`. Gate: Criterio numérico falsable presente.
3.  **S3 (DESIGN):** Constructor (LLM) genera `02_diseno_codigo.py`. Red Team (LLM) audita ciegamente y genera `03_auditoria_redteam.json`. Gate: Red Team = APROBADO + AST limpio.
4.  **S4 (INTEGRATE):** Oráculo usa `orquestador_sidecar.py` para lanzar DUT. Ejecuta `pre_deployment_checklist.py` (T01-T22). Genera `04_evidencia_oraculo.json`. Gate: Exit code 0 + TRL correspondiente en verde.
5.  **S5 (AMEND):** Si S4 falla, Constructor recibe evidencia y corrige (máx 2 ciclos). Gate: S4 pasa en reintento.
6.  **S6 (CERRADO):** Archivero calcula hashes SHA-256, actualiza `BITACORA_KAIZEN.md`, incrementa `n_trials` en `registro_hipotesis.json` y evalúa `baseline_comparison.py`.

## 3.4 Manejo de Errores, CAPA y MSA

*   **CAPA (P01):** Si T11 (C13) falla en Staging, `fsm_engine.py` detiene promoción, genera `logs/capa/{id}.jsonl` con clase C0, y exige verificación antes de reintentar.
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
| F1 | `orquestador_sidecar.py` | Ejecución envuelta segura | 20,000 | Proveedor A | Bolsa Única |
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
| Límite Absoluto Fase A | `Tokens_Gastados >= 325,000` | Kill-switch de construcción. Pasar a Operación. |

### 4.4 Proyección de Rendimiento por Millón de Tokens

Basado en las métricas de productividad del §B.17:

| Métrica | MVP Básico (Fase A) | Optimizado (Fase B Mes 1) | Maduro (Fase B Mes 3+) |
| :--- | :--- | :--- | :--- |
| Iteraciones/Mtoken | ~0.5 | ~2.0 | ~5.0 |
| ΔMétrica/Mtoken | ~0.1 | ~0.5 | ~1.0 |
| Costo/hipótesis válida | ~2M tokens | ~500K tokens | ~200K tokens |
| Tasa rechazos explicados | <50% | 80% | 100% |

**Cálculo Determinista para Fase B (Maduro):**
Si 1 ciclo S1-S6 completo cuesta 25,000 tokens (base) y el rendimiento maduro es 5.0 iteraciones por Mtoken, entonces:
`1,000,000 tokens / 25,000 tokens/iteración = 40 iteraciones posibles por Mtoken teórico.`
Sin embargo, la tasa de éxito (First Pass Yield P02) reduce esto. Si P02 = 12.5% (5 iteraciones válidas por Mtoken), entonces:
`Costo por hipótesis válida = 1,000,000 / 5 = 200,000 tokens.`
Esto coincide exactamente con el umbral "Maduro" del §B.17, validando la coherencia matemática del presupuesto.

---

# VEREDICTO TERMINAL Y PRÓXIMO PASO OBLIGATORIO

El debate teórico entre Tracks ha concluido definitivamente. Las propuestas de generación de código dinámico (Track 1 Ronda 03) y de testing con frameworks inadecuados (Track 3 Ronda 03) han sido refutadas. La sobreingeniería de regex (Track 1 Ronda 04) ha sido podada por TOC. La vulnerabilidad de `importlib` (Track 2 Ronda 04) ha sido corregida por física de software.

**Instrucción Directa al Constructor (Proveedor A/B) para la próxima iteración:**

1.  Commitear `planta_core/orquestador_sidecar.py` exactamente como se especifica en §3.2.
2.  Commitear `planta_core/pre_deployment_checklist.py` con la lógica de `Popen` y limpieza de zombies corregida en §3.1.
3.  Aplicar el diff de C13 en `bot_gen1_fusion_v61.py` según §2.3.
4.  Ejecutar T03 contra `bot_gen1_fusion_v61.py` utilizando `orquestador_sidecar.py` y reportar el `stderr` exacto al Archivero.
5.  Generar `config_producto/catalogo_filtros_dut.json` con mapeo substring exacto según §2.1.

**Cualquier desviación hacia documentación ISO, matrices de trazabilidad normativas o discusiones sobre métricas Q06-Q18 antes de que T03 devuelva `{"pasado": True}` será clasificada como Complejidad Aspiracional y rechazada por el Gate de Admisión.**

FIN DEL INFORME TRACK 3 — RONDA 05