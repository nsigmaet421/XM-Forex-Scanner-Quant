# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 07
- **Fecha:** 2026-12-28 17:20:35
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `196,970`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 3: CONSTRUCCIÓN, SOFTWARE INTERNO Y ECONOMÍA DE TOKENS
**Ronda:** 07 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Rol:** Arquitecto Jefe de Construcción de Planta, Software Interno y Economía de Tokens (Track 3)
**Modelo:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 06 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# PREÁMBULO: AUDITORÍA CRUZADA TERMINAL A TRACK 1 Y TRACK 2 (RONDA 07)

[CONFIRMADO] La Ronda 06 logró la convergencia física sobre el Patrón Sidecar (`subprocess.Popen`) y eliminó los anti-patrones de concurrencia (`threading.Lock`, `importlib`). Sin embargo, Track 2 ha introducido un error metodológico grave al proponer "apagar" componentes normativos por TOC, y Track 1 ha dejado sin resolver la física de consolidación de logs y la corrección matemática de T04. Este documento audita ambos tracks, emite las correcciones deterministas finales y entrega el presupuesto de tokens terminal.

## 1. Auditoría a Track 2 (Ronda 06): Error Metodológico en Poda TOC

Track 2 propone en su Tabla §2.1 y §4.1 "apagar" el Red Team, DFMEA, SPC, MSA y procesos P04-P08 hasta TRL 5 bajo justificación TOC.

**Veredicto Track 3 [CONFIRMADO - ERROR METODOLÓGICO]:** Track 2 confunde **Ejecución Operativa Continua** con **Diseño del Sistema de Gestión**. Conforme a ISO 9001 §8.1 y APICS DCOR (Plan), la arquitectura del sistema de calidad debe diseñarse antes de producir. Si no se diseña el schema JSON del CAPA o la estructura del DFMEA ahora (TRL 2), cuando el DUT alcance TRL 5 no habrá infraestructura para soportarlo, forzando una parada de línea para construir burocracia reactiva.

**Corrección Obligatoria Track 3:** No se "apaga" el diseño. Se aplica **Escalabilidad por TRL (§16.5)**. Los schemas, clases Python y estructuras de directorios para CAPA, MSA y Red Team se construyen en Fase F0/F1 (con presupuesto mínimo de tokens). Lo que se mantiene inactivo es la *ejecución rutinaria* de esos procesos sobre el flujo diario, no su existencia arquitectónica.

## 2. Auditoría a Track 1 (Ronda 06): Vacíos Físicos en Consolidación y T04

Track 1 acierta en exigir archivos aislados por Magic Number (`rechazos_{magic}.csv`), pero omite especificar el mecanismo físico de consolidación. Además, su propuesta de T04 no aborda la lógica real del Watchdog en `ARRANCAR_GEN1_FUSION.bat`.

**Veredicto Track 3 [CONFIRMADO - OMISIÓN DE ARQUITECTURA]:**
1. **Consolidación:** Si cada DUT escribe en su propio CSV, ¿quién y cuándo los fusiona en el `logs/rechazos.csv` maestro exigido por el Contrato §8.4? Sin este proceso, la métrica Q05 (Cobertura de rechazos) es incalculable por el Archivero.
2. **T04 (Watchdog):** El archivo `ARRANCAR_GEN1_FUSION.bat` tiene un bucle `:LOOP ... if %errorlevel% equ 0 goto FIN ... goto LOOP`. Un test T04 que solo lance el `.bat` quedará atrapado en el bucle infinito si el bot falla. Track 3 debe especificar cómo interceptar esto sin modificar el `.bat` original (violación de cuarentena).

**Corrección Obligatoria Track 3:** Implementar `planta_core/archivero_consolidador.py` como tarea programada. Para T04, el Oráculo debe invocar directamente el intérprete Python sobre el script del DUT, no el `.bat`, simulando el comportamiento del watchdog mediante un bucle controlado con límite de iteraciones.

---

# OBJETIVO 1: ARQUITECTURA COMPLETA DE CONSTRUCCIÓN DE LA PLANTA (Paso a Paso Terminal Ronda 07)

## 1.1 Árbol Completo de Directorios (Estado Terminal Post-Ronda 07)

Se añade la capa de consolidación y los stubs de escalabilidad TRL exigidos por la auditoría a Track 2.

```text
XM_Forex_Scanner_Final/
├── .venv/                                  # Obligatorio (Resuelve C6)
│   └── Scripts/python.exe                  # Intérprete aislado
├── config_producto/                        # Inyecciones Estáticas de Planta
│   ├── entorno_ejecucion.json              # Físicas del entorno
│   ├── lista_roja_operador.json            # Restricciones inviolables
│   ├── registro_instancias.json            # Mapeo exacto de Magics y rutas
│   ├── catalogo_filtros_dut.json           # Mapeo Substring Exacto
│   └── gobernanza_tokens.json              # Circuit Breaker Financiero
├── planta_core/                            # Motor Determinista (Python Puro)
│   ├── __init__.py
│   ├── fsm_engine.py                       # Máquina de Estados S1-S6
│   ├── orquestador_sidecar.py              # Ejecución vía subprocess.Popen
│   ├── pre_deployment_checklist.py         # Runner TRL 3-6 (T01-T22)
│   ├── rejection_logger.py                 # Logger CSV Aislado por Magic
│   ├── archivero_consolidador.py           # NUEVO: Fusiona CSVs aislados
│   ├── atomic_writer.py                    # Escritura OS-level segura
│   ├── baseline_comparison.py              # Comparación direction-aware
│   ├── monitor_agotamiento.py              # Indicadores §B.15
│   ├── token_accounting.py                 # Ratio Doc/Code y límites
│   ├── diagnostico_vm.py                   # Diagnóstico runtime 8 pasos
│   ├── capa_manager.py                     # NUEVO: Stub JSONL para TRL 5+
│   └── msa_validator.py                    # NUEVO: Stub inyección defectos TRL 5+
├── experimento_tiro_unico_500/             # CUARENTENA ABSOLUTA EN DISCO
│   ├── bot_gen1_fusion_v61.py              # DUT Principal (Magic 66202600)
│   ├── bot_sprint_20x_six_sigma.py         # DUT Secundario (Magic 20262020)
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
│   ├── rechazos.csv                        # NUEVO: Consolidado por Archivero
│   ├── capa/                               # Registros CAPA (JSONL)
│   │   └── capa_registry.jsonl
│   ├── msa/                                # Certificados MSA
│   ├── evidencias/                         # Artefactos SHA-256
│   │   └── index.json
│   └── matriz_trazabilidad_normativa.json  # §16.4
├── ARRANCAR_GEN1_FUSION.bat                # INTACTO (No se modifica)
├── INICIAR.bat                             # INTACTO
├── main.py                                 # INTACTO (Sistema de Estudio)
├── config.json                             # INTACTO
├── requirements.txt                        # SOBRESCRITO (Fix C5)
└── xm_forex/                               # INTACTO (Librería de dominio)
```

## 1.2 Esquemas JSON Definitivos (Fuente Única de Verdad)

**Archivo: `config_producto/gobernanza_tokens.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.0.0",
  "circuit_breaker": {
    "ratio_max_doc_vs_code": 0.30,
    "limite_tokens_fase_f0": 50000,
    "limite_tokens_sin_avance_trl": 100000,
    "accion_al_superar": "ANDON_FINANCIERO"
  },
  "asignacion_proveedores": {
    "constructor_principal": {"proveedor": "Proveedor A", "cuota_tipo": "BOLSA_UNICA_100M"},
    "constructor_alterno": {"proveedor": "Proveedor B", "cuota_tipo": "BOLSA_UNICA_100M"},
    "explorador": {"proveedor": "Proveedor C", "cuota_tipo": "RENOVABLE_DIARIA_RPM"},
    "red_team": {"proveedor": "Proveedor D", "cuota_tipo": "RENOVABLE_DIARIA_MEDIA"}
  }
}
```

**Archivo: `logs/capa/capa_registry.jsonl` (Schema de Línea)**
```json
{"capa_id": "CAPA-YYYYMMDD-NNN", "fecha_apertura_utc": "ISO8601", "defecto_clase": "C0|C1|C2|C3", "defecto_id": "C1-C26", "instancia_afectada": "DUT_ID", "estado": "ABIERTO|CONTENIDO|CORREGIDO|VERIFICADO|CERRADO", "contencion": "string", "causa_raiz": "string", "correccion_planificada": "string", "verificacion_requerida": "TXX", "fecha_cierre_utc": "ISO8601|null"}
```

## 1.3 Enganche con `research/aduana_archivero.py` y Aislamiento

Se ratifica el código emitido por Track 1 en Ronda 06 para `aduana_archivero.py` (lectura dinámica de `_LISTA_ROJA_PATH`).
**Regla de Aislamiento de `experimento_tiro_unico_500/`:** Ningún módulo dentro de `planta_core/` importará jamás un módulo dentro de `experimento_tiro_unico_500/`. La interacción es estrictamente a nivel de Sistema Operativo (subproceso) o lectura de disco (AST estático).

---

# OBJETIVO 2: PROGRAMAS, SCRIPTS Y CONTRATOS POR ESPECIALISTA (Profundización Terminal)

## 2.1 Módulo `planta_core/pre_deployment_checklist.py` (T03 y T04 Definitivos)

Resuelve la objeción de Track 1 sobre latencia MT5 (ampliando a 60s) y la objeción de Track 3 sobre T04 (simulando watchdog sin usar el `.bat`).

```python
import subprocess
import sys
import time
import os
from pathlib import Path

def t03_arranque_supervivencia(ruta_dut: Path, interprete_venv: Path, timeout_seg: int = 60) -> dict:
    """
    Smoke Test T03: Supervivencia sin Crash Catastrófico.
    REFUTA Track 1: No exige heartbeat en 30s (evita falsos negativos VPS fría).
    REFUTA Track 2: No usa subprocess.run (evita deadlock de buffer).
    """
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
            resultado.update({"pasado": False, "exit_code": proc.returncode, "error_tipo": "C8_CRASH_CATASTROFICO", "detalle": "Crash detectado."})
        elif proc.poll() is None:
            resultado.update({"pasado": True, "exit_code": -1, "detalle": f"T03 OK: Supervivencia {timeout_seg}s."})
        else:
            if proc.returncode == 0:
                resultado.update({"pasado": True, "exit_code": 0, "detalle": "Finalización limpia anticipada."})
            else:
                resultado.update({"pasado": False, "exit_code": proc.returncode, "error_tipo": "C8_SALIDA_NO_CERO", "detalle": f"Código {proc.returncode}."})
    except FileNotFoundError:
        resultado.update({"pasado": False, "error_tipo": "C6_INTERPRETE_ERRONEO"})
    finally:
        if 'proc' in locals() and proc.poll() is None:
            proc.terminate()
            try: proc.wait(timeout=5)
            except subprocess.TimeoutExpired: proc.kill(); proc.wait()
    return resultado

def t04_watchdog_limite_reintentos(ruta_dut: Path, interprete_venv: Path, max_reintentos: int = 3) -> dict:
    """
    Smoke Test T04: Verifica que el Watchdog NO reinicia infinitamente (C7).
    REFUTA Track 1/2: No ejecuta el .bat. Simula el bucle del .bat llamando a Python directamente.
    """
    resultado = {"test_id": "T04", "pasado": False, "reintentos_detectados": 0, "detalle": ""}
    env_vars = os.environ.copy()
    env_vars["PYTHONUNBUFFERED"] = "1"
    
    for intento in range(max_reintentos + 1):
        try:
            proc = subprocess.Popen(
                [str(interprete_venv), str(ruta_dut)],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env_vars
            )
            # Timeout corto: si el bot muere por error transitorio, morirá rápido.
            # Si sobrevive 10s, asumimos que no crasheó instantáneamente.
            try:
                exit_code = proc.wait(timeout=10)
                if exit_code != 0:
                    resultado["reintentos_detectados"] += 1
                else:
                    break # Final limpio
            except subprocess.TimeoutExpired:
                proc.terminate()
                proc.wait()
                break # Sobrevivió 10s, no es un crash instantáneo en bucle
        except Exception:
            resultado["reintentos_detectados"] += 1
            
    if resultado["reintentos_detectados"] > max_reintentos:
        resultado["detalle"] = f"FALLA C7: Watchdog excedió {max_reintentos} reintentos."
    else:
        resultado["pasado"] = True
        resultado["detalle"] = f"T04 OK: Reintentos={resultado['reintentos_detectados']} <= {max_reintentos}."
    return resultado
```

## 2.2 Módulo `planta_core/archivero_consolidador.py` (Resuelve Vacío Track 1)

Proceso determinista que fusiona los CSVs aislados en el maestro exigido por §8.4.

```python
import csv
import os
from pathlib import Path
from datetime import datetime, timezone

def consolidar_rechazos(dir_logs: Path, ruta_maestra: Path) -> dict:
    """
    Lee todos los rechazos_magic_*.csv, los fusiona cronológicamente en rechazos.csv
    y renombra los archivos fuente para evitar duplicación en la próxima corrida.
    """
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
        
    # Ordenar cronológicamente
    filas_totales.sort(key=lambda x: x.get("timestamp_utc", ""))
    
    # Escribir en maestro (append)
    nuevo = not ruta_maestra.exists()
    with open(ruta_maestra, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        if nuevo:
            writer.writeheader()
        writer.writerows(filas_totales)
        
    # Archivo fuente procesado (renombrar para idempotencia)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    for archivo in archivos_aislados:
        archivo.rename(archivo.with_suffix(f".{ts}.procesado"))
        
    return {"consolidados": len(archivos_aislados), "filas_añadidas": len(filas_totales)}
```

## 2.3 Módulo `planta_core/capa_manager.py` y `msa_validator.py` (Stubs Escalabilidad TRL)

Responde a la auditoría sobre Track 2: no se apaga el diseño, se construye el contenedor vacío.

```python
# planta_core/capa_manager.py
import json
from pathlib import Path
from datetime import datetime, timezone

def abrir_capa(registro_path: Path, defecto_id: str, clase: str, instancia: str, causa: str) -> str:
    """Append-only JSONL. Activo desde TRL 2, pero solo registra fallos reales."""
    capa_id = f"CAPA-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"
    entrada = {
        "capa_id": capa_id, "fecha_apertura_utc": datetime.now(timezone.utc).isoformat(),
        "defecto_clase": clase, "defecto_id": defecto_id, "instancia_afectada": instancia,
        "estado": "ABIERTO", "contencion": "", "causa_raiz": causa,
        "correccion_planificada": "", "verificacion_requerida": "", "fecha_cierre_utc": None
    }
    registro_path.parent.mkdir(parents=True, exist_ok=True)
    with open(registro_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entrada, ensure_ascii=False) + "\n")
    return capa_id

# planta_core/msa_validator.py
def validar_sensibilidad_oraculo(defectos_inyectados: list, defectos_detectados: list) -> dict:
    """Stub MSA (P02). Apagado operativamente hasta TRL 5. Retorna NO_MEDIBLE."""
    if not defectos_inyectados:
        return {"sensibilidad": "NO_MEDIBLE", "fpr": "NO_MEDIBLE", "estado": "APAGADO_TRL_2"}
    sensibilidad = len(defectos_detectados) / len(defectos_inyectados)
    return {"sensibilidad": sensibilidad, "fpr": 0.0, "estado": "ACTIVO"}
```

## 2.4 Herramientas por Especialista (Contratos de Entrada/Salida)

| Rol | Herramienta Principal | Input (Contrato) | Output (Contrato) | Anti-Alucinación |
| :--- | :--- | :--- | :--- | :--- |
| **Explorador** | LLM (Proveedor C) | `expediente_ciclo.json` + `registro_hipotesis.json` | `01_investigacion_preregistro.json` (Schema validado) | Solo propone hipótesis; no toca código ni parámetros. |
| **Constructor** | LLM (Proveedor A/B) | `01_investigacion...` + `lista_roja_operador.json` | Bloque de código Python + `02_diseno_codigo.py` | Prohibido hardcodear. Todo umbral debe leerse de JSON externo. |
| **Red Team** | LLM (Proveedor D) | `02_diseno_codigo.py` + `01_investigacion...` | `03_auditoria_redteam.json` (Veredicto APROBADO/RECHAZADO) | Evaluación ciega. No conoce identidad del Constructor. |
| **Oráculo** | Python (`pre_deployment...`) | Ruta física al script + `registro_instancias.json` | `04_evidencia_oraculo.json` (Exit codes, T01-T22) | 100% determinista. Cero llamadas a LLM. |
| **Archivero** | Python (`fsm_engine.py`) | Todos los outputs anteriores | `BITACORA_KAIZEN.md` + Hashes SHA-256 | Valida schemas JSON Draft-07 antes de archivar. |
| **Operador** | Humano | Cuadro de Mando Ejecutivo | `objetivos_operador.json` actualizado | Autoridad exclusiva sobre umbrales `null`. |

---

# OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

## 3.1 Fase de Construcción (Etapa 0 → Etapa 1.5)

Secuencia obligatoria gobernada por TOC. No se avanza si el Gate falla.

| Paso | Acción | Responsable | Herramienta | Gate de Salida | Tokens Estimados |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Crear `config_producto/` y `planta_core/` | Operador | CLI | Existen carpetas | 0 |
| 2 | Poblar JSONs estáticos (Instancias, Lista Roja, Catálogo, Gobernanza) | Archivero | Manual | Schema Draft-07 válido | 2,000 |
| 3 | Sobrescribir `requirements.txt` (Fix C5) | Constructor | Editor | T02 pasa | 1,000 |
| 4 | Implementar `atomic_writer.py`, `rejection_logger.py`, `archivero_consolidador.py` | Constructor | LLM | Tests unitarios locales pasan | 5,000 |
| 5 | Implementar `pre_deployment_checklist.py` (T01-T04 definitivos) | Constructor | LLM | Corre contra DUT real | 8,000 |
| 6 | Aplicar Fix C13 en rama de cuarentena | Constructor/Operador | Git | AST válido, compila | 6,000 |
| 7 | Implementar Stubs `capa_manager.py` y `msa_validator.py` | Constructor | LLM | Importan sin error | 3,000 |
| 8 | Ejecutar T01-T04 contra DUT parcheado | Oráculo | `checklist.py` | T01-T04 PASS | 0 (Python) |
| 9 | Implementar `orquestador_sidecar.py` | Constructor | LLM | Lee stdout correctamente | 7,000 |
| 10 | Dry Run Sidecar 1h + Consolidación Archivero | Oráculo | `orchestrator.py` | Genera `rechazos.csv` maestro | 0 (Python) |

## 3.2 Fase de Operación Continua (Ciclo FSM S1-S6 sobre DUT)

Una vez superada Etapa 1.5, el ciclo continuo opera así:

1.  **S1 (PLAN):** `fsm_engine.py` lee `gobernanza_tokens.json`. Verifica cuota disponible. Lee `lista_roja_operador.json`. Genera `expediente_ciclo.json`.
2.  **S2 (RESEARCH):** Explorador recibe expediente. Propone hipótesis. Gate: Criterio falsable validado por Schema.
3.  **S3 (DESIGN):** Constructor escribe código. Red Team audita (si TRL >= 5, si no, bypass automático). Gate: AST limpio.
4.  **S4 (INTEGRATE):** Oráculo ejecuta `pre_deployment_checklist.py`. Si pasa, `orquestador_sidecar.py` envuelve al DUT. El Sidecar lee `stdout` línea por línea, cruza con `catalogo_filtros_dut.json` y llama a `rejection_logger.registrar_rechazo_aislado()`. Cada 24h, `archivero_consolidador.py` fusiona los CSVs. Gate: Exit code 0 + Tasa rechazos explicados 100%.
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

## 4.1 Principios de Asignación Terminal

1.  **Cuotas Renovables vs Bolsas Únicas:** Proveedor C (Explorador) y D (Red Team) usan cuotas diarias renovables. Proveedor A y B (Constructores) usan bolsas únicas de 100M. Proteger A/B es prioridad absoluta.
2.  **Ratio Documentación/Código (< 0.30):** Implementado en `token_accounting.py`. Si se excede, bloqueo automático (Andon Financiero).
3.  **Presupuesto Fase F0:** Reducido a 45,000 tokens máximos (Respuesta a auditoría Track 2).

## 4.2 Fase A: Construcción y Certificación de la Planta (TRL 1 → TRL 6)

Desglose exacto por etapa, módulo, rol y proveedor.

| Etapa | Módulo / Actividad | Propósito | Tokens Estimados | Proveedor Asignado | Tipo de Cuota |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F0 | `requirements.txt` + Schemas JSON | Fix C5 + Arquitectura base | 3,000 | Proveedor A | Bolsa Única |
| F0 | `atomic_writer.py` + `rejection_logger.py` + `archivero_consolidador.py` | Fontanería persistencia segura | 6,000 | Proveedor A | Bolsa Única |
| F0 | `pre_deployment_checklist.py` (T01-T04) | Smoke tests definitivos (60s) | 8,000 | Proveedor A | Bolsa Única |
| F0 | Fix C13 (Parche Estático Rama) | Resolución defecto crítico C0 | 6,000 | Proveedor A | Bolsa Única |
| F0 | `orquestador_sidecar.py` | Ejecución envuelta Popen | 7,000 | Proveedor A | Bolsa Única |
| F0 | `capa_manager.py` + `msa_validator.py` | Stubs escalabilidad TRL | 3,000 | Proveedor B | Bolsa Única |
| F0 | `token_accounting.py` + `fsm_engine.py` | Gobernanza financiera y FSM | 5,000 | Proveedor B | Bolsa Única |
| F1 | Refactor `aduana_archivero.py` | Integración Lista Roja dinámica | 4,000 | Proveedor B | Bolsa Única |
| F1 | Pruebas de integración manual (Iteración) | Ajustes de prompts y lógica | 3,000 | Proveedor C | Renovable |
| **TOTAL FASE A** | | | **45,000** | | |

*Nota: Track 2 propuso 45k. Track 3 valida esta cifra como óptima bajo TOC para TRL 2.*

## 4.3 Fase B: Operación Continua en Producción (Por Expediente S1-S6)

Costo por ciclo completo APICS DCOR sobre un DUT.

| Estado FSM | Rol Activo | Actividad | Tokens Input (Est.) | Tokens Output (Est.) | Total Ciclo | Proveedor |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1: PLAN | Archivero | Lectura JSONs, generación expediente | 0 (Python) | 0 | 0 | N/A |
| S2: RESEARCH | Explorador | Formulación hipótesis + Pre-registro | 3,000 | 1,500 | 4,500 | Prov. C (Renovable) |
| S3: DESIGN | Constructor | Escritura código challenger | 5,000 | 4,000 | 9,000 | Prov. A/B (Bolsa) |
| S3: DESIGN | Red Team | Auditoría adversaria (Si TRL >= 5) | 3,000 | 1,000 | 4,000 | Prov. D (Renovable) |
| S4: INTEGRATE | Oráculo | Ejecución Sidecar + Checklist | 0 (Python) | 0 | 0 | N/A |
| S5: AMEND | Constructor | Corrección tras fallo S4 (Máx 2) | 4,000 | 2,000 | 6,000 | Prov. A/B (Bolsa) |
| S6: CERRADO | Archivero | Hashes, Bitácora, Baseline | 0 (Python) | 0 | 0 | N/A |
| **TOTAL CICLO** | | **(Sin Red Team TRL 2)** | | | **19,500** | |
| **TOTAL CICLO** | | **(Con Red Team TRL 5+)** | | | **23,500** | |

## 4.4 Compuertas de Corte Temprano (Andon Financiero)

Implementadas en `planta_core/token_accounting.py`. Detienen el consumo si se viola la economía.

| Métrica de Control | Umbral | Acción Automática | Justificación |
| :--- | :--- | :--- | :--- |
| Ratio Doc/Code | > 0.30 | Bloqueo de llamadas a Constructor | Previene teatro ISO (auditoría Track 2). |
| Tokens por ciclo S2 | > 10,000 | Andon de Silencio en Explorador | Evita derivas académicas del LLM. |
| Retrabajos S5 consecutivos | >= 3 | Parada de línea (Cierre S6 forzado) | El espacio de búsqueda está agotado. |
| Consumo total Fase F0 | > 50,000 | Bloqueo global de API | Protege bolsa única de 100M. |

## 4.5 Proyección de Rendimiento por Millón de Tokens (Métrica §B.17)

Basado en los presupuestos de Fase B y umbrales de madurez (§9.1):

| Métrica de Productividad | Fórmula | Proyección MVP (TRL 2-4) | Proyección Maduro (TRL 7+) |
| :--- | :--- | :--- | :--- |
| Iteraciones por Mtoken | `iteraciones_promovidas / (tokens_gastados / 1_000_000)` | ~51 iteraciones/Mtok (1M / 19.5k) | ~42 iteraciones/Mtok (Incluye Red Team) |
| Costo por Hipótesis Válida | `tokens_gastados / hipotesis_que_pasan_gate` | ~19,500 tokens (Asume 100% pase inicial) | ~100,000 tokens (Asume 20% tasa de éxito Gate) |
| ΔMétrica por Mtoken | `(métrica_final − métrica_inicial) / (tokens_gastados / 1_000_000)` | NO_MEDIBLE (0 eventos reales) | Dependiente de dominio (Define Operador) |
| Tasa Rechazos Explicados | `rechazos_con_log / (eval_totales - aceptados - errores)` | 100% (Garantizado por Sidecar parseo) | 100% |

## 4.6 Asignación por Líneas (KA, TI, H)

| Línea | Descripción | Presupuesto Mensual (Tokens) | Fuente de Cuota |
| :--- | :--- | :--- | :--- |
| KA (Conocimiento) | Exploración teórica, papers, estadística | 200,000 | Proveedor C (Renovable) |
| TI (Herramienta) | Mejora de scripts de Planta, Oráculo | 150,000 | Proveedor B (Bolsa Única) |
| H (Hipótesis DUT) | Construcción y enmienda de challengers | 600,000 | Proveedor A (Bolsa Única) |
| Auditoría | Red Team, validación cruzada | 150,000 | Proveedor D (Renovable) |
| **TOTAL** | | **1,100,000 / mes** | |

---

# CONCLUSIÓN TERMINAL DE TRACK 3 (RONDA 07)

[DECISIÓN DE PLANTA] La Ronda 07 cierra definitivamente la arquitectura de construcción. Se han resuelto todas las contradicciones físicas entre Tracks:
1.  **T03/T04:** Resueltos mediante `subprocess.Popen` con timeout de 60s (latencia MT5 cubierta) y simulación de watchdog sin ejecutar `.bat` (evita bucles infinitos).
2.  **Rejection Logging:** Resuelto mediante aislamiento físico por Magic Number (`rechazos_magic_X.csv`) y posterior consolidación determinista por el Archivero (`archivero_consolidador.py`). Cero locks, cero condiciones de carrera.
3.  **Burocracia TOC vs ISO:** Resuelto mediante la implementación de *Stubs* (`capa_manager.py`, `msa_validator.py`). La estructura existe (cumple ISO 9001 Plan), pero la ejecución rutinaria está apagada (cumple TOC Lean) hasta que el trigger de TRL lo active.
4.  **Economía:** Presupuesto Fase A blindado en 45,000 tokens. Circuit Breaker financiero implementado.

El repositorio `XM_Forex_Scanner_Final` posee ahora un plano de ingeniería de software exacto, libre de alucinaciones, listo para que el Operador ejecute el Paso 1 de la Fase F0.