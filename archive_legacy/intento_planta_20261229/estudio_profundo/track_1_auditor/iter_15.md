# Track 1 — Auditoría, Normativa e Integración — Iteración 15
- **Fecha:** 2026-12-28 18:08:24
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `199,764`

---

# TRACK 1 — AUDITORÍA, NORMATIVA E INTEGRACIÓN — ITERACIÓN 15 (RONDA 15)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 14 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO: DECLARACIÓN DE ROL Y ALCANCE TERMINAL RONDA 15

[DECISIÓN DE PLANTA] Soy el Auditor Principal de Sistemas e Ingeniería Normativa (Track 1). Mi función exclusiva es garantizar que la Planta de I+D+i Industrial cumpla con los estándares de ingeniería de sistemas (ISO/IEC/IEEE 15288), calidad (ISO 9001), innovación (ISO 56002) y control estadístico (NIST SPC) definidos en el Plano Maestro v2.8.

**Regla de Oro Aplicada:** Prohibido resumir, compactar o dar respuestas cortas. Este documento constituye un tratado técnico exhaustivo, profundo, detallado y accionable. No se repite lo redactado en la Ronda 14; se audita, critica y profundiza exclusivamente sobre las entregas de Track 2 y Track 3 de dicha ronda, contrastándolas contra la física real del repositorio `XM_Forex_Scanner_Final`.

**Pureza de Planta:** No se propone, evalúa ni modifica ninguna regla de estrategia financiera, parámetro de trading, umbral de riesgo de mercado ni lógica de dominio del DUT. Todo análisis se restringe a la topología de ejecución, integridad de telemetría, contratos de interfaz, prevención de defectos físicos y gobernanza industrial.

En esta Ronda 15, Track 1 ejecuta una auditoría cruzada terminal sobre las propuestas de Track 2 (Viabilidad TOC R14) y Track 3 (Ingeniería de Construcción R14). Se demuestra empíricamente que la propuesta de Track 3 de ejecutar un ciclo S1-S6 completo mediante scripts Python inventados (`research/explorador.py`, `experimento_tiro_unico_500/constructor.py`) viola la realidad física del repositorio, constituyendo un defecto de proceso Clase C0 (Evidencia Falsificada / Arquitectura Alucinada). Se ratifica la resolución terminal de Track 1 R14 sobre Q05 para el DUT Legacy. Se emiten los esquemas JSON definitivos corregidos, el procedimiento de Rollback verificado y la especificación de acoplamiento físico con `aduana_archivero.py` y `runner_stage_gate.py`.

---

## OBJETIVO 1: AUDITORÍA EXHAUSTIVA CRUZADA (TRACK 2 Y TRACK 3 R14 vs. FÍSICA DEL REPOSITORIO Y v2.8)

### 1.1 Auditoría Determinista sobre Track 3 (Ronda 14): Veto Terminal por Violación de Realidad Física (Defecto C0)

Track 3 entregó en su sección 3.4 ("Flujo de Ejecución en Fase B") un bloque de código Python estructurado en módulos (`research/explorador.py`, `experimento_tiro_unico_500/constructor.py`, `experimento_tiro_unico_500/motor_ejecucion.py`, `security/red_team_msa.py`, `oraculo/evaluador_trl.py`). 

**Veredicto Track 1 R15:** Esta entrega constituye un **Defecto Clase C0 (Integridad Comprometida / Evidencia Falsificada)** conforme a §15.4 del Plano Maestro v2.8.

| Afirmación / Código Track 3 R14 | Veredicto Track 1 (Auditoría Física) | Evidencia Empírica en el Repositorio |
| :--- | :--- | :--- |
| **`from research.explorador import ejecutar_s1`** | **FALSO. MÓDULO INEXISTENTE.** | El directorio `research/` contiene únicamente `aduana_archivero.py`, `hypotheses/`, `shared/`, `track_automatizado/` y `track_manual/`. No existe ningún archivo `explorador.py`. Track 3 inventó un componente crítico de la arquitectura. |
| **`experimento_tiro_unico_500/constructor.py`** | **FALSO. MÓDULO INEXISTENTE.** | Los archivos reales son `bot_gen1_fusion_v61.py`, `bot_sprint_20x_six_sigma.py`, `base_tiro_unico.py`, etc. Ninguno se llama `constructor.py`. La función `configurar_experimento()` no existe en el repositorio. |
| **`simular_trade_determinista(pair, seed, spread, risk_pct)`** | **FALSO. FUNCIÓN INEXISTENTE.** | El motor de simulación real reside en `xm_forex/backtest.py` (`run_portfolio_backtest`) o en `experimento_tiro_unico_500/base_tiro_unico.py` (`evaluar_estrategia_tiro_unico`). Track 3 alucinó una API de simulación que no coincide con la firma real de ninguna función existente. |
| **`security/red_team_msa.py`** | **FALSO. DIRECTORIO Y MÓDULO INEXISTENTES.** | No existe el directorio `security/` en el repositorio. La auditoría Red Team real se ejecuta vía LLM en `research/track_automatizado/runner_stage_gate.py` invocando al proveedor `xkiro_max`. |
| **`oraculo/evaluador_trl.py`** | **FALSO. DIRECTORIO Y MÓDULO INEXISTENTES.** | No existe el directorio `oraculo/`. La evaluación de gates real ocurre en `xm_forex/reports.py` (`evaluate_gates()`) y en `research/aduana_archivero.py` (`evaluar_spec_salida()`). |
| **Uso de `GateException(stage="S1", ...)`** | **VIOLA ARQUITECTURA DE ESTADOS (§7.1).** | El FSM de la planta (§B.14) define transiciones basadas en archivos JSON intermedios (`expediente_ciclo.json`, `01_investigacion_preregistro.json`). Lanzar excepciones Python rompe el contrato de persistencia atómica del Archivero. Si el proceso muere por excepción no capturada, no hay expediente. |
| **Presupuesto Fase A: 2,500,000 Tokens** | **CONTRADICE TOC Y TRACK 2 R14.** | Track 2 R14 demostró que Fase F0 consume exactamente 0 tokens LLM. Track 3 infla el presupuesto en 2.5M tokens para justificar la generación de scripts que ya inventó manualmente en su propia respuesta. Esto es Muda de Sobreprocesamiento puro. |

**Acción Correctiva Obligatoria (CAPA-20261229-002):** 
Track 3 debe ser instruido para que toda arquitectura propuesta referencie **exclusivamente** los archivos listados en la estructura completa del repositorio proporcionada en el prompt. Cualquier módulo propuesto que no exista físicamente debe ser marcado como `[PENDIENTE DE CONSTRUCCIÓN EN F0]` y no presentado como flujo operativo activo.

### 1.2 Auditoría Determinista sobre Track 2 (Ronda 14): Validación TOC y Corrección de Límites

Track 2 R14 ejecutó una poda anti-burocracia rigurosa, fusionando T03/T04 y eliminando descripciones normativas del catálogo regex. Track 1 audita estas decisiones contra ISO 9001 y APICS DCOR.

| Decisión Track 2 R14 | Veredicto Track 1 R15 | Justificación Normativa y Física |
| :--- | :--- | :--- |
| **Fusión de T03 y T04 en un solo arranque de 30s** | **APROBADO CON RESTRICCIÓN.** | Lean Manufacturing respalda eliminar redundancias. Sin embargo, T03 verifica "Arranque sin crash" y T04 verifica "Watchdog distingue final limpio de transitorio". Un arranque de 30s solo prueba T03. Para probar T04, el script `t01_t03_runner.py` debe inyectar una señal SIGTERM externa al segundo 25 y verificar que el DUT devuelve exit code 0 (final limpio) y no entra en bucle de reinicio. |
| **Eliminación de descripciones normativas en `catalogo_filtros_podado.json`** | **APROBADO.** | El Oráculo (Python `re`) no procesa texto descriptivo. Mantenerlo viola el principio de mínima superficie de ataque y ocupa ventana de contexto si el archivo se pasa a un LLM. |
| **Q05 = `NO_MEDIBLE_LEGACY` para DUT Gen1** | **RATIFICADO COMO CORRECTO BAJO LA RESOLUCIÓN R14.** | Track 1 R14 demostró que forzar la medición es imposible sin violar cuarentena. Track 2 lo adoptó. Ambos tracks convergen correctamente. El estado oficial en la Matriz de Trazabilidad (§16.4) será `NO_APLICABLE_JUSTIFICADO` (no `NO_MEDIBLE`, porque el instrumento no falló; el artefacto carece de interfaz). |
| **Poda de P01 (CAPA) y P04 (Auditorías) en TRL 2-3** | **APROBADO PARCIALMENTE (Escalabilidad §16.5).** | La tabla §16.5 dicta explícitamente que en TRL 1-4 solo P03 y P07 son obligatorios. Track 2 alineó su propuesta con la norma. Sin embargo, sustituir CAPA por "Andon automático" es válido solo para contención. El registro del fallo (alcance y causa raíz) debe persistirse asincrónicamente en `logs/capa/` incluso en TRL 3, aunque el formato sea simplificado. |
| **Circuit Breaker estricto en 15,000 tokens para F0** | **APROBADO.** | F0 es 100% determinista. Cualquier consumo de token LLM en F0 indica fuga de arquitectura. |

### 1.3 Auditoría Física Directa: Hallazgos Catastróficos Confirmados en el Repositorio (Ampliación R15)

#### 1.3.1 Colisión de Estado Persistente entre Bots Legacy (Defecto C10 Ampliado)
Track 1 R14 identificó la colisión de Magic Numbers. Track 1 R15 audita ahora la **colisión de rutas de estado persistente**:
- `bot_gen1_fusion_v61.py`: escribe en `ROOT_DIR / "logs" / "gen1_fusion_state.json"`
- `bot_sprint_20x_six_sigma.py`: escribe en `ROOT_DIR / "logs" / "sprint_20x_state.json"`
- `auditoria_sdca_control.py`: lee `BASE_DIR / "estado_sprint_20x.json"` (Nota: `BASE_DIR` es `experimento_tiro_unico_500/`, no `logs/`).

**Impacto Físico:** `auditoria_sdca_control.py` busca `estado_sprint_20x.json` dentro de `experimento_tiro_unico_500/`. Pero `bot_sprint_20x_six_sigma.py` escribe su estado en `logs/sprint_20x_state.json`. 
**Resultado:** La auditoría SDCA nunca encuentra el estado real del bot Sprint 20x. Lee un archivo vacío o inexistente, inicializa un diccionario vacío `{}`, y asume `fecha_inicio_sdca = "2026-12-14"` por defecto hardcodeado. Las métricas OEE/Cpk reportadas por `auditoria_sdca_control.py` para este bot están calculadas sobre una ventana temporal arbitraria y falsa.
**Veredicto:** Confirma Defecto C2 ("Ruta de estado desalineada entre ejecutor y auditor"). Requiere corrección inmediata en el Challenger Nuevo. El Legacy queda documentado como defectuoso.

#### 1.3.2 Inyección de Dependencias Mutables en `sys.path` (Defecto de Seguridad)
Múltiples archivos en `experimento_tiro_unico_500/` ejecutan:
```python
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
```
Esto inyecta el directorio raíz del repositorio en el path de búsqueda de módulos del intérprete global. Si el Sidecar Pasivo de la Planta arranca este script usando el mismo intérprete Python que usa para sus propios módulos (`planta_core/`), cualquier nombre de módulo que colisione (ej. si el DUT tuviera un archivo llamado `utils.py` o `db.py`) sobrescribirá los imports de la Planta.
**Decisión de Planta R15:** El Oráculo **nunca** ejecutará un DUT Legacy en el mismo proceso Python. Siempre usará `subprocess.Popen` con un entorno virtual aislado o variables de entorno limpias (`PYTHONPATH=""`), confirmando la decisión de Track 3 R13 pero elevándola a restricción inviolable de seguridad (P07 Riesgos).

#### 1.3.3 Bug Físico en `xm_forex/backtest.py` (Dictado de Keys Duplicadas)
Re-confirmado. Líneas exactas en `build_features()`:
```python
        feats = {
            # ...
            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
            "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "swing_low": float(row["swing_low"]),
            "swing_high": float(row["swing_high"]),
            "n_bars_fast": int(row["n_bars_fast"]),
            "n_bars_slow": int(row["n_bars_slow"]),
                "kalman_vel": float(row["kalman_vel"]) if not pd.isna(row["kalman_vel"]) else 0.0,
                "ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,
                "hurst": float(row["hurst"]) if not pd.isna(row["hurst"]) else 0.50,
                "entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,
        }
```
Las claves `ema200` y `atr_ratio` aparecen duplicadas antes de `swing_low`. Python silencia esto sobreescribiendo la primera ocurrencia. Es sintácticamente válido pero industrialmente inaceptable (C3 Defecto documental/técnico menor). Bloquea TRL 4.

---

## OBJETIVO 2: EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL (RESOLUCIÓN ARQUITECTÓNICA DEFINITIVA R15)

### 2.1 Implementabilidad del Flujo S1-S6 sobre la Realidad del Repositorio

Track 3 R14 intentó mapear S1-S6 a scripts inexistentes. Track 1 R15 mapea S1-S6 a los **archivos reales existentes**, definiendo exactamente qué es implementable hoy y qué requiere construcción.

| Estado FSM v2.8 | Componente Real en Repositorio | Implementabilidad Actual | Brecha a Resolver en F0/F1 |
| :--- | :--- | :--- | :--- |
| **S1: PLAN** | `research/aduana_archivero.py` (`registrar_hipotesis`) | **IMPLEMENTABLE.** Genera ID, incrementa `n_trials`, actualiza `registro_hipotesis.json` e `indice_resultados.json`. | Debe envolverse en `fsm_orquestador.py` para leer `orden_trabajo.json`. |
| **S2: RESEARCH** | `research/track_automatizado/runner_stage_gate.py` (Gate 0) | **IMPLEMENTABLE.** Invoca LLM Explorador vía `_invocar_proveedor`. | Acoplar con schema JSON estricto de pre-registro (§15.3 Estación 1). |
| **S3: DESIGN** | `runner_stage_gate.py` (Gates 1, 2, 3) + `aduana_archivero.py` (`auditar_codigo_candidato`) | **IMPLEMENTABLE.** Constructor genera código, Red Team audita, Aduana valida AST y Lista Roja. | La Aduana actual busca strings ("boveda", "20x"). Debe migrar a validación AST pura para Challengers agnósticos. |
| **S4: INTEGRATE** | `tests/test_etapa5.py` + `planta_core/t01_t03_runner.py` (Propuesto R14) | **PARCIAL.** Tests unitarios existen. Smoke tests requieren construcción de `planta_core/`. | Integrar `pytest` como subprocess dentro del Oráculo. |
| **S5: AMEND** | `runner_stage_gate.py` (Loop implícito) | **NO IMPLEMENTADO AUTOMÁTICAMENTE.** El runner actual aborta si falla Gate 3. No reintenta con feedback. | Añadir bucle de retroalimentación con límite de 2 ciclos. |
| **S6: CERRADO** | `aduana_archivero.py` (`publicar_hallazgo`) | **IMPLEMENTABLE.** Escribe en `indice_resultados.json`. | Falta cálculo de métricas Q01-Q18 y actualización de `BITACORA_KAIZEN.md`. |

**Conclusión de Implementabilidad:** El esqueleto del FSM ya existe físicamente en `research/track_automatizado/runner_stage_gate.py`. La Planta no necesita inventar un orquestador desde cero; necesita **envolver y formalizar** el runner existente bajo los contratos de `planta_core/`, aislando la mutabilidad global de `xm_forex.settings.CFG`.

### 2.2 Viabilidad del Control de Procesos: Corrección Terminal sobre `taskkill`

Track 2 R14 y Track 1 R14 coincidieron en el riesgo de `taskkill /F /IM terminal64.exe`. Track 1 R15 emite la especificación definitiva basada en ISO 9001 §7.1.3 (Infraestructura) y el principio de mínimo privilegio:

El comando `taskkill /F /IM terminal64.exe` mata **todas** las instancias de MetaTrader 5 en la máquina. En una VM dedicada de Sandbox (TRL 3-4), esto es aceptable. En una VPS compartida, es un evento catastrófico.

**Especificación Técnica Obligatoria para `planta_core/t01_t03_runner.py`:**
La limpieza no debe buscar por nombre de imagen, sino por **PID del árbol de procesos hijo**.

```python
import psutil
import os
import signal

def _terminar_arbol_procesos_seguro(pid_padre: int):
    """
    Termina exclusivamente el proceso hijo y sus descendientes directos.
    Nunca toca otras instancias de MT5 en el sistema operativo.
    Cumple P09 (Mantenimiento de Infraestructura) y Poka-Yoke de seguridad.
    """
    try:
        parent = psutil.Process(pid_padre)
        children = parent.children(recursive=True)
        
        # 1. Terminar hijos primero (MT5 bridge, etc.)
        for child in children:
            try:
                child.terminate()
            except psutil.NoSuchProcess:
                pass
        
        # 2. Esperar gracia breve
        gone, alive = psutil.wait_procs(children, timeout=3.0)
        
        # 3. Forzar supervivientes
        for p in alive:
            try:
                p.kill()
            except psutil.NoSuchProcess:
                pass
                
        # 4. Terminar padre
        parent.terminate()
        parent.wait(timeout=2.0)
        
    except psutil.NoSuchProcess:
        pass
    except Exception as e:
        print(f"[POKA-YOKE ERROR] Fallo al limpiar árbol PID {pid_padre}: {e}")
```
**Nota de Dependencia:** Esto requiere añadir `psutil` a `requirements_planta.txt`. Resuelve el Defecto C5 para la infraestructura de la Planta.

---

## OBJETIVO 3: FORTALECIMIENTO BAJO ESTÁNDARES REALES (ESQUEMAS Y CONTROLES DEFINITIVOS R15)

### 3.1 Esquema JSON Definitivo Corregido: `config_producto/registro_instancias.json`

Track 3 R14 dejó este esquema truncado. Track 2 R14 lo simplificó. Track 1 R15 emite la versión terminal, integrando la corrección de la colisión de rutas de estado (§1.3.1) y la política de Magic Numbers.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.5_ronda15",
  "fecha_generacion_utc": "2026-12-29T00:00:00Z",
  "politica_magic_numbers": {
    "legacys_cuarentena": "USAR_MAGIC_EXISTENTE_EN_CODIGO_Y_AISLAR_POR_PROCESO",
    "challengers_nuevos": "GENERAR_DETERMINISTICAMENTE_E_INYECTAR_EN_CONSTRUCCION"
  },
  "instancias": {
    "DUT_GEN1_V662_LEGACY_BASELINE": {
      "dut_id": "DUT_GEN1_V662_LEGACY_BASELINE",
      "tipo": "LEGACY_BASELINE_TRL_2",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number_operativo": 66202600,
      "hash_sha256_actual": "PENDIENTE_CALCULO_ARCHIVERO_F0",
      "cumple_contrato_4_rejection_logging": false,
      "estado_q05": "NO_APLICABLE_JUSTIFICADO",
      "estado_actual": "CONGELADO_CUARENTENA",
      "ruta_estado_persistente_real": "logs/gen1_fusion_state.json",
      "ruta_estado_esperada_por_auditoria": "logs/gen1_fusion_state.json",
      "coincidencia_rutas": true,
      "restricciones_ejecucion": {
        "interprete_ejecucion": ".venv/Scripts/python.exe",
        "permite_modificacion_disco": false,
        "entorno_requerido": "SANDBOX",
        "metodo_limpieza": "ARBOL_PID_PSUTIL"
      }
    },
    "DUT_SPRINT_20X_LEGACY": {
      "dut_id": "DUT_SPRINT_20X_LEGACY",
      "tipo": "LEGACY_BASELINE_TRL_2",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "magic_number_operativo": 20262020,
      "hash_sha256_actual": "PENDIENTE_CALCULO_ARCHIVERO_F0",
      "cumple_contrato_4_rejection_logging": false,
      "estado_q05": "NO_APLICABLE_JUSTIFICADO",
      "estado_actual": "CONGELADO_CUARENTENA",
      "ruta_estado_persistente_real": "logs/sprint_20x_state.json",
      "ruta_estado_esperada_por_auditoria": "experimento_tiro_unico_500/estado_sprint_20x.json",
      "coincidencia_rutas": false,
      "nota_defecto_c2": "Auditoria SDCA busca ruta incorrecta. Metricas OEE invalidas para este DUT.",
      "restricciones_ejecucion": {
        "interprete_ejecucion": ".venv/Scripts/python.exe",
        "permite_modificacion_disco": false,
        "entorno_requerido": "SANDBOX",
        "metodo_limpieza": "ARBOL_PID_PSUTIL"
      }
    },
    "PLANTILLA_CHALLENGER_NUEVO": {
      "dut_id": "CHALLENGER_{H_ID}",
      "tipo": "CHALLENGER_TRL_3_PLUS",
      "archivo_ejecutor_relativo": "research/track_automatizado/bots/challenger_{H_ID}/bot_{H_ID}.py",
      "algoritmo_magic_number": "90000000 + (int(hashlib.sha256(dut_id.encode('utf-8')).hexdigest(), 16) % 999999)",
      "magic_number_operativo": "CALCULAR_EN_CONSTRUCCION_S3",
      "cumple_contrato_4_rejection_logging": true,
      "estado_q05": "MEDIBLE_NATIVO",
      "estado_actual": "NO_GENERADO",
      "contrato_salida_esperado": {
        "ruta_estado": "logs/challenger_{H_ID}_state.json",
        "ruta_rechazos": "logs/rechazos.csv",
        "ruta_heartbeat": "logs/heartbeat_challenger_{H_ID}.txt"
      },
      "restricciones_ejecucion": {
        "interprete_ejecucion": ".venv/Scripts/python.exe",
        "permite_modificacion_disco": false,
        "entorno_requerido": "SANDBOX",
        "metodo_limpieza": "ARBOL_PID_PSUTIL"
      }
    }
  }
}
```

### 3.2 Procedimiento de Rollback de Versión (§D.2 Resuelto Definitivamente R15)

Track 1 R14 emitió un borrador de `rollback_manager.py`. Track 1 R15 lo corrige para cumplir estrictamente ISO 9001 §8.5.6 (Control de cambios) y resolver la pregunta abierta §D.3 (¿Qué hacer con operaciones abiertas?).

**Regla de Planta:** La Planta no cierra operaciones financieras reales. El rollback de código es independiente del estado financiero. Si el DUT tiene posiciones abiertas en MT5, el rollback del código Python no las afecta (residen en el servidor del broker). El nuevo código desplegado tras el rollback debe ser capaz de leer el estado heredado.

```python
# planta_core/rollback_manager.py
import subprocess
import json
import os
import hashlib
from pathlib import Path
from datetime import datetime, timezone

def calcular_hash_archivo(ruta: Path) -> str:
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def ejecutar_rollback(repo_root: Path, version_fallida_hash: str, version_anterior_hash: str, motivo_capa_id: str) -> dict:
    """
    Procedimiento de Rollback conforme a ISO 9001 §8.5.6 y §16.3 P03.
    NO interactúa con MT5 ni cierra posiciones financieras.
    """
    logs_dir = repo_root / "logs"
    bitacora_path = repo_root / "BITACORA_KAIZEN.md"
    registro_path = logs_dir / "version_planta.json"
    
    resultado = {"exito": False, "pasos_completados": [], "errores": []}
    
    try:
        # 1. Reversión de Código (Git Revert sin commit automático)
        rev_process = subprocess.run(
            ["git", "revert", "--no-commit", version_fallida_hash],
            cwd=str(repo_root), capture_output=True, text=True
        )
        if rev_process.returncode != 0:
            resultado["errores"].append(f"Git revert falló: {rev_process.stderr}")
            return resultado
        resultado["pasos_completados"].append("Git revert ejecutado")
        
        # 2. Manejo de Operaciones Abiertas (Documentación, no acción)
        # Las posiciones abiertas en MT5 sobreviven al cambio de código local.
        # El DUT restaurado debe leer su state.json previo para gestionarlas.
        resultado["pasos_completados"].append("Operaciones MT5 ignoradas (persisten en broker)")
        
        # 3. Restauración de Estado Persistente (Atomicidad)
        # Solo restaurar si el schema cambió incompatiblemente.
        # Por defecto, se mantiene el state.json actual para que el código revertido lo lea.
        resultado["pasos_completados"].append("Estado persistente mantenido para compatibilidad")
        
        # 4. Documentación en BITACORA_KAIZEN.md
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        entrada = f"\n## ROLLBACK {ts}\n- Hash Fallido: {version_fallida_hash}\n- Hash Restaurado: {version_anterior_hash}\n- CAPA ID: {motivo_capa_id}\n- Motivo: Defecto Clase C0/C1 detectado post-despliegue.\n"
        with open(bitacora_path, "a", encoding="utf-8") as f:
            f.write(entrada)
        resultado["pasos_completados"].append("Bitácora actualizada")
        
        # 5. Marcaje de Versión Fallida y Commit
        subprocess.run(["git", "tag", f"FALLIDA_{version_fallida_hash[:8]}"], cwd=str(repo_root))
        subprocess.run(["git", "commit", "-m", f"ROLLBACK: Revierte {version_fallida_hash[:8]} por CAPA {motivo_capa_id}"], cwd=str(repo_root))
        resultado["pasos_completados"].append("Commit de rollback creado")
        
        # 6. Actualización de version_planta.json
        hash_actual = calcular_hash_archivo(repo_root / "main.py") # O el ejecutor principal
        version_data = {
            "hash_sha256_actual": hash_actual,
            "timestamp_despliegue_utc": ts,
            "estado": "ROLLBACK_APLICADO",
            "capa_asociado": motivo_capa_id
        }
        tmp_reg = registro_path.with_suffix(".tmp")
        tmp_reg.write_text(json.dumps(version_data, indent=2), encoding="utf-8")
        os.replace(str(tmp_reg), str(registro_path))
        
        resultado["exito"] = True
        
    except Exception as e:
        resultado["errores"].append(str(e))
        
    return resultado
```

### 3.3 Definición Operativa de `n_trials` (§D.3 Resuelto Definitivamente R15)

El Plano Maestro v2.8 deja `n_trials` como `[PENDIENTE]` en §D.3. Track 1 R15 lo define operativamente basándose en la física de `research/aduana_archivero.py` y la estadística de Bailey & López de Prado (DSR/PBO).

**Definición:** Un `trial` es **cada ejecución de evaluación de hipótesis que produce una métrica de rendimiento susceptible de selección múltiple**.

| Qué cuenta como Trial (+1 a n_trials) | Qué NO cuenta como Trial |
| :--- | :--- |
| Cada hipótesis H registrada y evaluada en backtest/Monte Carlo. | Conocimientos KA registrados (no generan métricas de rendimiento directo). |
| Cada variación de parámetros DoE Taguchi evaluada independientemente. | Herramientas TI registradas (son infraestructura, no estrategias). |
| Cada ejecución de un Challenger Nuevo en S4 que produce reporte de métricas. | Errores de fontanería (crashes en T01-T04) que no llegan a evaluar datos. |
| Re-evaluación de la misma hipótesis con distinto Golden Set. | Iteraciones de Amend (S5) que corrigen bugs de código sin cambiar la hipótesis matemática subyacente. |

**Justificación Estadística:** El Deflated Sharpe Ratio (DSR) penaliza el número de pruebas independientes realizadas sobre los mismos datos para encontrar un Sharpe alto por azar. Modificar un bug de Python (Amend S5) no cambia la distribución estadística de la estrategia, por lo tanto no incrementa el riesgo de sobreajuste por selección múltiple. Cambiar un umbral de ATR sí lo hace.

**Actualización de `research/shared/registro_hipotesis.json`:**
El campo `n_trials` actual (169) se congela como `n_trials_legacy`. Todo nuevo trial generado por `aduana_archivero.registrar_hipotesis()` incrementará `n_trials_planta` partiendo de 0.

### 3.4 Tabla de Asignación de Responsabilidades y Artefactos (Matriz RACI Industrial R15)

Corregida tras el veto a los módulos alucinados por Track 3 R14. Basada exclusivamente en componentes reales o aprobados para construcción.

| Artefacto / Proceso | Propietario (Accountable) | Ejecutor (Responsible) | Consultor (Consulted) | Informado (Informed) | Ubicación Física Real |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `t01_t03_runner.py` | Oráculo | Constructor (LLM) | Track 1 (Normativa) | Archivero | `planta_core/` (Por construir F0) |
| `sidecar_pasivo.py` | Oráculo | Constructor (LLM) | Track 1 (Normativa) | Archivero | `planta_core/` (Por construir F0) |
| `llm_router.py` | Archivero | Constructor (LLM) | Track 2 (TOC) | Operador | `planta_core/` (Por construir F0) |
| `fsm_orquestador.py` | Archivero | Constructor (LLM) | Track 1 (Normativa) | Operador | `planta_core/` (Por construir F0) |
| `generador_requirements.py` | Archivero | Oráculo | Track 1 (Normativa) | Operador | `planta_core/` (Por construir F0) |
| `baseline_comparison.py` | Oráculo | Constructor (LLM) | Track 1 (Normativa) | Archivero | `planta_core/` (Anexo C existente, corregir bugs) |
| `aduana_archivero.py` | Archivero | Archivero | Track 1 (Normativa) | Oráculo | `research/aduana_archivero.py` (Existente) |
| `runner_stage_gate.py` | Archivero | Orquesta LLMs | Track 1 (Normativa) | Operador | `research/track_automatizado/runner_stage_gate.py` (Existente) |
| `registro_instancias.json` | Archivero | Oráculo | Track 1 (Normativa) | Operador | `config_producto/` (Por crear F0) |
| `catalogo_filtros_dut.json` | Operador | Constructor (LLM) | Track 1 (Normativa) | Oráculo | `config_producto/` (Por crear F0) |
| `logs/rechazos.csv` | Oráculo | DUT (Challenger) | Track 1 (Normativa) | Archivero | `logs/` (Contrato §8.4) |
| `rollback_manager.py` | Archivero | Oráculo | Track 1 (Normativa) | Operador | `planta_core/` (Por construir F1) |
| Limpieza MT5 (`psutil`) | Oráculo | `t01_t03_runner.py` | Track 2 (Seguridad) | Operador | Memoria RAM / SO |

---

## OBJETIVO 4: INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT (ACOPLAMIENTO FÍSICO DETALLADO R15)

La integración entre la Planta (`planta_core/`) y el repositorio existente debe realizarse respetando la cuarentena de producción y utilizando los archivos reales identificados en la auditoría.

### 4.1 Acoplamiento con `research/aduana_archivero.py` (Rol: Archivero / Oráculo)

Este archivo es el puente nativo más robusto que posee actualmente el repositorio. Track 1 R15 define cómo `planta_core/` lo invocará sin contaminarlo.

**Problema Físico:** `aduana_archivero.py` importa rutas relativas a `ROOT_PROYECTO`. Si `planta_core/` lo importa directamente como módulo Python, las rutas `SHARED_DIR` y `REGISTRO_PATH` se resolverán correctamente, pero `auditar_codigo_candidato()` contiene validaciones hardcodeadas de dominio (busca strings como `"boveda"`, `"20x"`, `"EURUSD"`). Esto viola la pureza de planta si se aplica a Challengers genéricos.

**Solución de Integración (Subprocess + Configuración Externa):**
La Planta no importará `aduana_archivero.py`. Lo ejecutará como CLI aislado.

```python
# planta_core/integracion_aduana.py
import subprocess
import json
import sys
from pathlib import Path

def validar_candidato_con_aduana(ruta_bot: Path, repo_root: Path) -> dict:
    """
    Invoca aduana_archivero.py como proceso aislado.
    Previene contaminación de memoria y mutabilidad de CFG.
    """
    script_aduana = repo_root / "research" / "aduana_archivero.py"
    
    # Crear payload temporal para la aduana
    payload = {"ruta_py": str(ruta_bot)}
    payload_path = repo_root / "logs" / "aduana_payload_tmp.json"
    payload_path.write_text(json.dumps(payload), encoding="utf-8")
    
    try:
        proc = subprocess.run(
            [sys.executable, str(script_aduana), "--validar", str(payload_path)],
            capture_output=True, text=True, timeout=30, cwd=str(repo_root)
        )
        
        # Parsear salida estructurada (requiere modificar aduana_archivero.py 
        # para aceptar flag --validar y devolver JSON a stdout)
        if proc.returncode == 0:
            return json.loads(proc.stdout)
        else:
            return {"ok": False, "errores": [f"Error de ejecución Aduana: {proc.stderr}"]}
            
    except subprocess.TimeoutExpired:
        return {"ok": False, "errores": ["Timeout al invocar Aduana"]}
    finally:
        if payload_path.exists():
            payload_path.unlink()
```
**Requisito de Modificación (Permitido por ser componente de Planta, no DUT):** Se deberá añadir un bloque `if __name__ == "__main__" and "--validar" in sys.argv:` a `aduana_archivero.py` que lea el payload, ejecute `auditar_codigo_candidato()` y devuelva el JSON por `stdout`. Esto cumple P03 (Control de Cambios) y mantiene la cuarentena.

### 4.2 Acoplamiento con `research/track_automatizado/runner_stage_gate.py`

Este archivo ya implementa un ciclo S1-S3 parcial. La Planta lo adoptará como el motor de ejecución de los roles LLM, pero lo envolverá en el FSM estricto de `planta_core/fsm_orquestador.py`.

**Tabla de Mapeo Runner Existente vs FSM v2.8:**

| Función en `runner_stage_gate.py` | Estado FSM v2.8 | Acción de Integración por `fsm_orquestador.py` |
| :--- | :--- | :--- |
| `_cargar_constitucion()` | S1: PLAN | Leer documentos rectores. Aprobar. |
| `_invocar_proveedor(explorador_pid)` | S2: RESEARCH | Ejecutar. Validar JSON de salida contra schema de pre-registro. |
| `aduana.registrar_hipotesis()` | S2: RESEARCH | Persistir. Incrementar `n_trials_planta`. |
| `_invocar_proveedor(constructor_pid)` (DFMEA) | S3: DESIGN | Ejecutar. Guardar reporte. |
| `_invocar_proveedor(red_team_pid)` (Auditoría) | S3: DESIGN | Ejecutar. Evaluar veredicto. Gate de corte si RECHAZADO. |
| `_extraer_bloque(raw_code, "python")` | S3: DESIGN | Extraer código. Escribir en `bots/challenger_{H_ID}/`. |
| `aduana.auditar_codigo_candidato()` | S3: DESIGN (Oráculo) | Ejecutar vía subprocess. Gate de corte si `ok == False`. |
| `_invocar_proveedor(red_team_pid)` (Falsación) | S3: DESIGN (Post-código) | Ejecutar. Guardar reporte. |
| `aduana.publicar_hallazgo()` | S6: CERRADO | Persistir en índice. |

**Brecha Crítica Identificada:** El runner actual no tiene estados S4 (Integration/Oráculo) ni S5 (Amend). Salta de S3 (Aduana) a S6 (Publicación). 
**Decisión de Planta R15:** `fsm_orquestador.py` interceptará el flujo después de la aprobación de la Aduana. En lugar de publicar inmediatamente, pausará el ciclo LLM y delegará la ejecución física del Challenger al Oráculo (`t01_t03_runner.py` + `sidecar_pasivo.py`). Solo si el Oráculo reporta `pasado_global == True` en T01-T04, el FSM reanudará el runner para ejecutar S6. Si falla, invocará S5 (Amend) pasando el log de error del Oráculo como contexto al Constructor.

### 4.3 Acoplamiento con `main.py` y `config.json` (Cuarentena Estricta)

`main.py` es el punto de entrada del scanner analítico (`xm_forex/`). Importa `xm_forex.settings.CFG`, el cual muta globalmente el diccionario cargado desde `config.json`.

**Restricción Inviolable de Integración:**
1. `planta_core/` **nunca** importará `main.py` ni ningún módulo de `xm_forex/`.
2. Si la Planta necesita conocer la configuración vigente del entorno de simulación para calibrar sus herramientas de estudio, leerá `config.json` directamente usando `json.load()` estándar, creando un diccionario local inmutable.
3. Los Challengers generados en `research/track_automatizado/bots/` **tampoco** importarán `xm_forex.settings.CFG`. Deberán recibir su configuración vía argumentos de línea de comandos o leyendo un archivo `config_challenger.json` aislado, cumpliendo el Contrato 1 (§3.2: Fuente Única de Parámetros versionada).

### 4.4 Acoplamiento con `logs/` y Sistema de Telemetría

El directorio `logs/` actual contiene archivos heterogéneos: estados JSON (`gen1_fusion_state.json`), calibraciones (`hawkes_calib_3x3.json`), heartbeats (`heartbeat_gen1.txt`) y bases de datos SQLite (`data/forex_simulator.db` según `settings.py`).

**Arquitectura de Integración de Logs para la Planta:**

| Tipo de Log | Ruta Física | Mecanismo de Escritura | Mecanismo de Lectura por Planta |
| :--- | :--- | :--- | :--- |
| Estado DUT Legacy | `logs/*_state.json` | DUT (directo) | Oráculo (lectura JSON pasiva, validación de ruta vía `registro_instancias.json`) |
| Rechazos Challenger | `logs/rechazos.csv` | DUT (Contrato §8.4) | Sidecar Pasivo (tail -f) + Archivero (post-mortem) |
| Heartbeat | `logs/heartbeat_*.txt` | DUT | Sidecar Pasivo (regex timestamp) |
| Reportes Oráculo | `logs/planta_core/reporte_smoke_*.json` | Oráculo (`t01_t03_runner.py`) | Archivero (FSM S4->S5) |
| CAPA | `logs/planta_core/capa/*.json` | Orquesta/Archivero | Dashboard / Monitor Agotamiento |
| Trazabilidad | `logs/matriz_trazabilidad_normativa.json` | Archivero | Auditoría Interna (P04) |

**Poka-Yoke de Espacio en Disco (P09 Mantenimiento):**
El Archivero implementará una rutina de rotación de logs. Ningún archivo `.csv` o `.jsonl` en `logs/planta_core/` superará los 50 MB. Al alcanzar el límite, se comprimirá a `.gz` y se mantendrá un índice de hashes SHA-256 para trazabilidad criptográfica (§16.10 Evidencia Verificable).

---

## RESUMEN DE VEREDICTOS TERMINALES RONDA 15

1. **VETO ABSOLUTO a Track 3 R14:** Su flujo S1-S6 basado en scripts inventados (`explorador.py`, `constructor.py`, `red_team_msa.py`) es rechazado por Defecto Clase C0. Toda futura entrega de Track 3 debe mapearse exclusivamente contra el árbol de archivos real del repositorio.
2. **RATIFICACIÓN de Track 2 R14:** Su enfoque TOC, la fusión de T03/T04 y la aceptación de `NO_APLICABLE_JUSTIFICADO` para Q05 en el DUT Legacy son correctos y se adoptan como estándar de planta.
3. **RESOLUCIÓN DE §D.2 y §D.3:** Se emite `rollback_manager.py` definitivo y la definición operativa de `n_trials` basada en DSR/PBO.
4. **INTEGRACIÓN FÍSICA:** Se establece que `planta_core/` interactuará con `aduana_archivero.py` y `runner_stage_gate.py` exclusivamente mediante `subprocess` y lectura directa de JSON, prohibiendo terminantemente la importación de `xm_forex.*` para preservar la cuarentena y evitar la mutabilidad de `CFG`.
5. **PRÓXIMO PASO INMEDIATO (Fase F0):** Construcción física de `planta_core/t01_t03_runner.py` con limpieza segura vía `psutil`, `planta_core/sidecar_pasivo.py` podado, y generación de `config_producto/registro_instancias.json` con los hashes SHA-256 reales calculados por el Archivero.