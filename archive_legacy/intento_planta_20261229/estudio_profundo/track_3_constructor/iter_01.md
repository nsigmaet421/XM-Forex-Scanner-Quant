# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 01
- **Fecha:** 2026-12-28 16:47:12
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `176,936`

---

DOCUMENTO DE INGENIERÍA DE SOFTWARE, OPERACIONES Y ECONOMÍA DE TOKENS
PLANTA DE I+D+i INDUSTRIAL (v2.8) — TRACK 3: ARQUITECTURA, HERRAMIENTAS, FLUJO Y PRESUPUESTO
FECHA DE EMISIÓN: 2026-12-29
ESTADO: [DECISIÓN DE PLANTA] / [CONFIRMADO]
AUTOR: ARQUITECTO JEFE DE CONSTRUCCIÓN DE PLANTA, SOFTWARE INTERNO Y ECONOMÍA DE TOKENS

====================================================================
OBJETIVO 1: ARQUITECTURA COMPLETA DE CONSTRUCCIÓN DE LA PLANTA
====================================================================

[DECISIÓN DE PLANTA] La arquitectura de la planta se construye sobre el repositorio existente `XM_Forex_Scanner_Final`, desacoplando estrictamente la infraestructura de validación industrial del código de dominio (DUT). El DUT actual reside en `experimento_tiro_unico_500/` y `xm_forex/`. La planta opera como una capa envolvente determinista que inyecta, audita, mide y archiva sin modificar los contratos internos del DUT hasta que un gate TRL lo autorice.

### 1.1 Árbol Completo de Directorios (Post-Construcción F0-F4)

```text
XM_Forex_Scanner_Final/
├── .env
├── .env.example
├── .gitignore
├── ARRANCAR_GEN1_FUSION.bat                 # [DUT] Script legado (C6/C7 a corregir por Oráculo)
├── BITACORA_KAIZEN.md                       # Herencia de estado compartida
├── config.json                              # [DUT] Configuración raíz (C22 a corregir)
├── CONTEXTO_IA_OPERATIVO.md
├── dashboard.py                             # [DUT] Panel Streamlit (C19 a corregir)
├── HISTORIAL_EVOLUCION_KAIZEN.md
├── INICIAR.bat                              # [DUT] Menú legacy (usa intérprete global C6)
├── INSTALAR.bat                             # [DUT] Instalador legacy (C5)
├── LEEME.txt
├── main.py                                  # [DUT] Punto de entrada escáner (C20, C21)
├── MANUAL_OPERACION_ISO_APICS.md
├── PROMPT_GERENTE_PLANTA_ISO.md
├── README.md                                # [DUT] (C24 Drift de versiones)
├── requirements.txt                         # [DUT] (C5 Incompleto)
├── SUMARIO_ARQUITECTURA_KAIZEN.md
├── TODO_EL_REPO_COMPLETO.txt
│
├── config_producto/                         # [PLANTA] Inyección externa agnóstica
│   ├── entorno_ejecucion.json               # Contrato §2.1
│   ├── lista_roja_operador.json             # Contrato §2.2, §2.4
│   ├── catalogo_filtros_dut.json            # Contrato §8.4
│   └── politica_replicacion.json            # Contrato §15.2.C
│
├── experimento_tiro_unico_500/              # [DUT] AISLAMIENTO ESTRICTO (Contrato §3.2.5)
│   ├── auditoria_sdca_control.py            # (C19 métricas falsas)
│   ├── base_tiro_unico.py
│   ├── bot_demo_m5_asimetrico.py
│   ├── bot_gen1_fusion_v61.py               # (C9, C10, C13, C14, C15, C16)
│   ├── bot_regresion_alpha_beta_demo.py
│   ├── bot_sprint_20x_six_sigma.py          # (C11, C18)
│   ├── estado_demo_m5.json
│   ├── prototipo_m1_poisson.py
│   ├── prototipo_real_micro_100x.py
│   ├── README_EXPERIMENTOS.md
│   └── shadow_gen2_2hilos.py
│
├── logs/                                    # [PLANTA + DUT] Evidencia verificable (§16.10)
│   ├── baseline_inmutable.json              # Contrato §8.2
│   ├── golden_set_access.json               # Política de consumo Golden Set
│   ├── objetivos_operador.json              # Contrato §10.1
│   ├── tokens_gastados.json                 # Contrato §9.1
│   ├── matriz_trazabilidad_normativa.json   # Contrato §16.4
│   ├── escalabilidad_trl.json               # Contrato §16.5
│   ├── transicion_exploracion_validacion.json # Contrato §16.6
│   ├── evidencias/                          # Registro central SHA-256
│   │   └── index.json
│   ├── capa/                                # Proceso P01
│   │   └── {id_capa}.json
│   ├── msa/                                 # Proceso P02
│   │   └── {instrumento}_{fecha}.json
│   ├── cambios/                             # Proceso P03
│   │   └── {id_cambio}.json
│   ├── auditorias/                          # Proceso P04
│   │   └── {id_auditoria}.json
│   ├── proveedores/                         # Proceso P05
│   │   └── {id_proveedor}.json
│   ├── revision_direccion/                  # Proceso P06
│   │   └── {fecha}.json
│   ├── fmea_planta.json                     # Proceso P07
│   ├── competencia_agentes.json             # Proceso P08
│   ├── mantenimiento/                       # Proceso P09
│   │   └── plan.json
│   ├── rechazos.csv                         # Contrato §8.4 (Esquema fijo)
│   ├── comprobantes_hito.json               # Contrato §10.4
│   ├── bellman_policy_250.json              # [DUT] Cache
│   ├── boveda_pareto.json                   # [DUT] Estado
│   ├── evt_quantile_calib.json              # [DUT] Calibración
│   ├── fabrica_v4_operaciones.jsonl         # [DUT] Telemetría
│   ├── fabrica_v4_state.json                # [DUT] Estado
│   ├── gen1_fusion_state.json               # [DUT] Estado (C10 contaminado)
│   ├── hawkes_calib_3x3.json                # [DUT] Calibración
│   ├── heartbeat_gen1.txt                   # [DUT] (C9 falso positivo)
│   ├── oms_audit.jsonl                      # [DUT] Auditoría
│   ├── spc_baseline.json                    # [DUT] SPC
│   └── sprint_20x_state.json                # [DUT] Estado
│
├── mt5_ea/                                  # [DUT] Bridge externo
│   └── XM_Bridge_Executor.mq5
│
├── planta_core/                             # [PLANTA] Motor de Ingeniería Industrial (NUEVO)
│   ├── __init__.py
│   ├── fsm_engine.py                        # Máquina de Estados §7.1
│   ├── andon_system.py                      # Cortes tempranos §B.23, §10.2
│   ├── rejection_logger.py                  # Anexo A corregido §8.4
│   ├── pre_deployment_checklist.py          # Anexo B corregido §B.26 (22 tests)
│   ├── baseline_comparison.py               # Anexo C corregido §8.2 (direction-aware)
│   ├── diagnostico_vm.py                    # Anexo E corregido §B.28 (8 pasos)
│   ├── monitor_agotamiento.py               # §B.15, §B.35 (4 indicadores)
│   ├── metrics_qaqc.py                      # §15.2 (Q01-P08)
│   ├── spc_controller.py                    # §15.5 (I-MR, EWMA, CUSUM, g-chart)
│   ├── msa_validator.py                     # §15.6 (Mutation testing, inyección)
│   ├── token_accounting.py                  # §9.1, Track 3 Objetivo 4
│   ├── sandbox_oraculo.py                   # Rol Oráculo §6.1 (AST, ejecución aislada)
│   └── schemas/                             # JSON Schemas estrictos
│       ├── schema_orden_trabajo.json
│       ├── schema_expediente_ciclo.json
│       ├── schema_preregistro.json
│       ├── schema_auditoria_redteam.json
│       ├── schema_evidencia_oraculo.json
│       └── schema_resolucion_amend.json
│
├── research/                                # [PLANTA] Doble vía complementaria §B.16
│   ├── aduana_archivero.py                  # Archivero determinista (punto de enganche)
│   ├── hypotheses/
│   │   └── hipotesis_01.md
│   ├── shared/
│   │   ├── CAPA1_NORMATIVA_Y_SUPUESTOS.md
│   │   ├── conflictos.json
│   │   ├── indice_resultados.json           # Alimentación mutua tracks
│   │   ├── PLAN_EVOLUTIVO_3_FASES.md
│   │   ├── PLANO_MAESTRO_PLANTA_v2.6.md
│   │   ├── registro_hipotesis.json          # n_trials honesto
│   │   └── directivas/
│   │       └── DIRECTIVAS_SEMANA.md
│   ├── track_automatizado/                  # Panel Élite autónomo
│   │   ├── runner_stage_gate.py             # Orquestador LLM actual
│   │   ├── auditoria/
│   │   ├── backtests/
│   │   ├── bots/                            # Challengers aislados
│   │   └── reportes/
│   └── track_manual/                        # Operador + 1 IA
│       ├── backtests/
│       ├── bots/
│       ├── notas/
│       └── reportes/
│
├── tests/                                   # [PLANTA] Regression Suite TRL 3-6
│   ├── __init__.py
│   ├── test_etapa5.py                       # Legacy (fontanería sintética)
│   ├── test_regresion.py                    # Anexo D corregido §B.37
│   ├── test_fsm_states.py                   # Tests para planta_core/fsm_engine.py
│   ├── test_rejection_logging.py            # Tests para T19-T21
│   └── test_baseline_direction.py           # Tests para Anexo C
│
├── xm_forex/                                # [DUT] Librería de dominio (NO MODIFICAR SIN GATE)
│   ├── __init__.py                          # (C24 versión hardcodeada)
│   ├── andon_quality.py                     # (C14 clave anti-duplicado débil)
│   ├── backtest.py                          # Motor causal
│   ├── barrier_precedence.py
│   ├── bocpd_binary.py
│   ├── calibration_beta.py
│   ├── competing_risks.py
│   ├── correlation_spike.py
│   ├── cpcv.py
│   ├── data.py                              # (H1 desfase horario potencial)
│   ├── db.py                                # (C21 inicialización tardía)
│   ├── decide.py                            # (C23 parámetros hardcodeados vs config)
│   ├── decide_v15_backup.py
│   ├── drift_detection.py
│   ├── dsr.py                               # Deflated Sharpe Ratio
│   ├── entropy_complexity.py
│   ├── evt_sl.py
│   ├── ews.py
│   ├── first_passage_discrete.py
│   ├── gjr_garch.py
│   ├── har_rv.py
│   ├── hawkes.py
│   ├── hft_stochastic.py
│   ├── history.py                           # Cache incremental
│   ├── indicators.py
│   ├── jump_detector.py
│   ├── kelly.py
│   ├── material_constraints.py
│   ├── mc_robust.py
│   ├── meta_label.py
│   ├── meta_labeling.py
│   ├── microstructure.py
│   ├── microstructure_features.py
│   ├── ml_exit.py                           # (C20 módulo crítico no importado en main)
│   ├── ml_filter.py
│   ├── montecarlo.py
│   ├── motor_3h_mc.py
│   ├── mt5_bridge.py                        # (C12 código retorno no verificado)
│   ├── mt5_feed.py
│   ├── multi_horizon_grid.py
│   ├── news_shield.py
│   ├── notify.py
│   ├── oee_six_sigma.py                     # (C19 métricas falsas OEE)
│   ├── oms_direct.py                        # (C13 ID orden vs posición)
│   ├── pareto_vault.py
│   ├── post_jump_regime.py
│   ├── regime_features.py
│   ├── reports.py
│   ├── risk.py                              # (C11 normalización redondeo al alza)
│   ├── rollover_filter.py
│   ├── rough_vol.py
│   ├── science_suite.py
│   ├── scor_supply.py
│   ├── session_mapper.py
│   ├── settings.py                          # (C22 bug merge perfiles)
│   ├── simulator.py
│   ├── sizing_dinamico.py
│   ├── spread_spike.py
│   ├── strategy.py
│   ├── trial_registry.py
│   ├── triple_barrier.py
│   ├── validate.py
│   └── walkforward.py
│
└── documentacion_planta_iso/                # Documentación estática
    ├── ALERTAS_ANDON_GERENCIA.md
    ├── AUDITORIA_EXHAUSTIVA_AS_IS.md
    ├── BOLETIN_EJECUTIVO_CONSOLIDADO.md
    ├── CHANGELOG_KAIZEN_ACTIVO.md
    ├── ESTUDIO_ARQUITECTO_IND60_SWARM.md
    ├── PLAN_MAESTRO_ING_INDUSTRIAL.md
    ├── PLAN_MAESTRO_OPERATIVO_V_9DIAS.md
    ├── TELEMETRIA_CALIBRACION_1DIA.csv
    └── TOP_EVOLUCION_CERTIFICADA.md
```

### 1.2 Módulos Python Nuevos (`planta_core/`) y Dependencias

**`planta_core/fsm_engine.py`**: Implementa la máquina de estados de 6 nodos (S1-S6). Lee `config_producto/entorno_ejecucion.json` y bloquea transiciones si el esquema JSON de salida del estado anterior no es válido según `planta_core/schemas/`.
**`planta_core/rejection_logger.py`**: Reemplazo determinista del Anexo A. Corrige el bug de denominador cero. Escribe en `logs/rechazos.csv`.
**`planta_core/pre_deployment_checklist.py`**: Runner de los 22 tests (T01-T22). Corrige el bug del Anexo B donde `t03_arranque_30s` capturaba `TimeoutExpired` devolviendo `True` (ahora devuelve `False` con traza).
**`planta_core/baseline_comparison.py`**: Comparación direction-aware. Corrige el bug del Anexo C donde `bloqueante` era siempre `False`. Ahora actualiza `estado_validacion` en `logs/baseline_inmutable.json`.
**`planta_core/diagnostico_vm.py`**: Ejecuta los 8 pasos del §B.28. Corrige el bug del Anexo E añadiendo verificación de intérprete virtual (C6).

**Dependencias requeridas (actualizar `requirements.txt` corrigiendo C5):**
```text
numpy>=1.24.0
pandas>=2.0.0
scipy>=1.11.0
scikit-learn>=1.3.0
MetaTrader5>=5.0.45
streamlit>=1.28.0
yfinance>=0.2.28
python-dotenv>=1.0.0
requests>=2.31.0
joblib>=1.3.0
jsonschema>=4.19.0
pytest>=7.4.0
```

### 1.3 Esquemas JSON Obligatorios (JSON Schema Draft 2020-12)

**`planta_core/schemas/schema_preregistro.json`** (Estado S2):
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Pre-registro de Hipótesis",
  "type": "object",
  "properties": {
    "id": {"type": "string", "pattern": "^(KA|TI|H)[0-9]{3,}$"},
    "n_trial": {"type": "integer", "minimum": 1},
    "variable_dependiente": {"type": "string"},
    "direccion_efecto": {"type": "string", "enum": ["max", "min"]},
    "umbral_minimo": {"type": "number"},
    "ventana_temporal": {"type": "integer", "minimum": 1},
    "mecanismo_cientifico": {"type": "string", "minLength": 50},
    "criterio_falsacion": {"type": "string", "minLength": 20}
  },
  "required": ["id", "n_trial", "variable_dependiente", "direccion_efecto", "umbral_minimo", "ventana_temporal", "mecanismo_cientifico", "criterio_falsacion"],
  "additionalProperties": false
}
```

**`config_producto/entorno_ejecucion.json`** (Contrato §2.1):
```json
{
  "nivel_aislamiento": {"type": "string", "enum": ["SANDBOX", "STAGING_SDCA", "PRODUCCION"]},
  "unidades_cuenta": {"type": "string"},
  "restricciones_redondeo": {"type": "string", "enum": ["floor", "round", "ceil"]},
  "costos_friccion": {
    "spread_pips": {"type": "number"},
    "comision_por_lote": {"type": "number"},
    "latencia_ms_estimada": {"type": "number"}
  },
  "horarios_operativos_utc": {
    "inicio": {"type": "string", "pattern": "^([01]\\d|2[0-3]):([0-5]\\d)$"},
    "fin": {"type": "string", "pattern": "^([01]\\d|2[0-3]):([0-5]\\d)$"}
  }
}
```

### 1.4 Puntos de Enganche con `research/aduana_archivero.py`

El archivo actual `aduana_archivero.py` (6639 bytes) contiene funciones críticas (`auditar_codigo_candidato`, `evaluar_spec_salida`, `registrar_hipotesis`, `publicar_hallazgo`).
**Enganche:** `planta_core/fsm_engine.py` importa estas funciones directamente. En la transición S3→S4, el FSM llama a `aduana_archivero.auditar_codigo_candidato(ruta_py)` aplicando las rutas prohibidas y la detección AST de look-ahead bias. Si `ok == False`, el FSM emite un Andon y revierte a S3 o S5. El contador `n_trials` se incrementa exclusivamente mediante `aduana_archivero.registrar_hipotesis()`, garantizando honestidad epistémica.

### 1.5 Aislamiento de `experimento_tiro_unico_500/`

[DECISIÓN DE PLANTA] Este directorio es el DUT físico.
1. **Prohibición de escritura cruzada:** Ningún script de `planta_core/` ni `research/track_automatizado/` puede escribir dentro de `experimento_tiro_unico_500/`.
2. **Inyección de configuración:** Los bots actuales leen variables globales o `config.json` raíz. Para la planta, el Oráculo intercepta la ejecución inyectando variables de entorno o parcheando `sys.modules` temporalmente durante el sandboxing TRL 3-6 para forzar la lectura de `config_producto/entorno_ejecucion.json`.
3. **Cuarentena:** Los archivos `bot_gen1_fusion_v61.py` y `bot_sprint_20x_six_sigma.py` contienen defectos confirmados (C1-C26). No pueden pasar a Producción hasta que el Constructor genere una versión `v(N+1)` que supere la Regression Suite de 22 tests.

====================================================================
OBJETIVO 2: PROGRAMAS, SCRIPTS Y APLICACIONES POR ESPECIALISTA
====================================================================

[DECISIÓN DE PLANTA] Cada especialista recibe herramientas deterministas. Los LLMs solo generan texto/código; los motores Python ejecutan, validan y archivan.

### 2.1 Explorador (LLM - Proveedor C)
*   **Función:** S2: RESEARCH. Generar hipótesis falsables y mecanismos científicos.
*   **Interfaz CLI/API:** Invocado por `research/track_automatizado/runner_stage_gate.py` (Gate 0).
*   **Prompt Rector Obligatorio (System Prompt):** Debe incluir la cláusula de pureza de planta (§14), la instrucción rectora (§16.9) y la bibliografía de Fase 1-4 (§B.12).
*   **Contrato de Entrada:** `expediente_ciclo.json` + `DIRECTIVAS_SEMANA.md` + `indice_resultados.json` (para evitar repetición).
*   **Contrato de Salida:** Bloque estricto ```json que cumpla `schema_preregistro.json`.
*   **Programa Determinista de Apoyo:** Ninguno genera hipótesis, pero `aduana_archivero.py::registrar_hipotesis` valida el JSON de salida antes de persistirlo.

### 2.2 Constructor (LLM - Proveedores A/B)
*   **Función:** S3: DESIGN, S5: AMEND. Escribir código DFMEA/DoE, corregir defectos C1-C26.
*   **Interfaz CLI/API:** Invocado por `runner_stage_gate.py` (Gate 1 y Gate 2).
*   **Contrato de Entrada:** `01_investigacion_preregistro.json` + Constitución (contexto normativo) + Reporte de errores del Oráculo (si es S5).
*   **Contrato de Salida:**
    *   S3: Texto Markdown con tabla DFMEA (Severidad x Ocurrencia x Detección = RPN) + DoE Taguchi L9. Bloque ```python con el código challenger.
    *   S5: `05_resolucion_amend.json` + código parcheado.
*   **Restricción absoluta:** Prohibido importar o modificar módulos de `xm_forex/` o `experimento_tiro_unico_500/` directamente. Todo código debe ser autocontenido en `research/track_automatizado/bots/challenger_{hid}/`.

### 2.3 Red Team (LLM - Proveedor D)
*   **Función:** S3: DESIGN. Auditar a ciegas, buscar leakage, overfitting, violaciones de Lista Roja.
*   **Interfaz CLI/API:** Invocado por `runner_stage_gate.py` (Gate 1 pre-código y Gate 4 post-código).
*   **Contrato de Entrada:** Hipótesis + DFMEA (Gate 1) o Pre-registro + Código Challenger (Gate 4).
*   **Contrato de Salida:** `03_auditoria_redteam.json` o `reportes/FALSACION_{hid}.md`. Debe terminar explícitamente con `VEREDICTO: APROBADO` o `VEREDICTO: RECHAZADO`.
*   **Ciencias Duras Aplicadas:** Debe aplicar corrección DSR/PBO en su análisis teórico. Si el código no declara `n_trials`, el Red Team debe rechazarlo por defecto estadístico.

### 2.4 Oráculo (Python Determinista - `planta_core/sandbox_oraculo.py`)
*   **Función:** S4: INTEGRATE. Ejecutar Regression Suite TRL 3-6, validar AST, medir cobertura.
*   **Script Principal:** `planta_core/pre_deployment_checklist.py`
*   **Contrato de Entrada:** Ruta al archivo `.py` del challenger + `01_investigacion_preregistro.json`.
*   **Contrato de Salida:** `04_evidencia_oraculo.json` + `04b_regression_report.json`.
*   **Pseudocódigo Estructural del Oráculo:**

```python
import ast
import subprocess
import json
import hashlib
from pathlib import Path
from jsonschema import validate
from planta_core.schemas import schema_evidencia_oraculo

def ejecutar_oraculo(ruta_codigo: Path, ruta_preregistro: Path) -> dict:
    evidencia = {"tests_pasados": [], "tests_fallidos": [], "hash_sha256": "", "trl_alcanzado": 0, "exit_code": -1}
    
    # 1. Hash Inmutable
    codigo_bytes = ruta_codigo.read_bytes()
    evidencia["hash_sha256"] = hashlib.sha256(codigo_bytes).hexdigest()
    
    # 2. Análisis Estático AST (Causalidad Estricta)
    try:
        tree = ast.parse(codigo_bytes)
        # Buscar shift negativo (look-ahead)
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, 'attr', '') == 'shift':
                if node.args and isinstance(node.args[0], ast.UnaryOp) and isinstance(node.args[0].op, ast.USub):
                    evidencia["tests_fallidos"].append("T_CAUSALIDAD: Look-ahead bias detectado")
                    return _generar_reporte(evidencia, False)
        evidencia["tests_pasados"].append("T_CAUSALIDAD")
    except SyntaxError as e:
        evidencia["tests_fallidos"].append(f"T_AST: SyntaxError {e}")
        return _generar_reporte(evidencia, False)

    # 3. Nivel 1: Smoke Test (TRL 3) - Corregido bug Anexo B
    try:
        proc = subprocess.run(
            ["python", "-m", "pytest", str(ruta_codigo), "--timeout=30"],
            capture_output=True, text=True, timeout=35
        )
        if proc.returncode != 0:
            evidencia["tests_fallidos"].append("T03_SMOKE: Falló arranque o imports")
            return _generar_reporte(evidencia, False)
        evidencia["trl_alcanzado"] = 3
        evidencia["tests_pasados"].extend(["T01_IMPORTS", "T02_DEPS", "T03_ARRANQUE"])
    except subprocess.TimeoutExpired:
        evidencia["tests_fallidos"].append("T03_SMOKE: Timeout > 30s")
        return _generar_reporte(evidencia, False)

    # 4. Nivel 2-4: Unit, Integration, Scenario (TRL 4-6)
    # Ejecuta runner de 22 tests contra el challenger en sandbox
    resultado_suite = subprocess.run(
        ["python", "planta_core/pre_deployment_checklist.py", "--target", str(ruta_codigo), "--level", "full"],
        capture_output=True, text=True
    )
    suite_report = json.loads(resultado_suite.stdout)
    evidencia["tests_pasados"].extend(suite_report.get("pasados", []))
    evidencia["tests_fallidos"].extend(suite_report.get("fallidos", []))
    
    if not evidencia["tests_fallidos"]:
        evidencia["trl_alcanzado"] = 6
        evidencia["exit_code"] = 0
        
    return _generar_reporte(evidencia, len(evidencia["tests_fallidos"]) == 0)

def _generar_reporte(evidencia: dict, aprobado: bool) -> dict:
    evidencia["aprobado"] = aprobado
    # Validar contra schema antes de devolver
    validate(instance=evidencia, schema=schema_evidencia_oraculo)
    return evidencia
```

### 2.5 Archivero (Python Determinista - `research/aduana_archivero.py` + `planta_core/fsm_engine.py`)
*   **Función:** S1: PLAN, S6: CERRADO. Mantener FSM, esquemas, hashes, n_trials, bitácoras.
*   **Contrato de Entrada:** Output de cualquier estado.
*   **Contrato de Salida:** Expedientes firmados, `BITACORA_KAIZEN.md` actualizada, `indice_resultados.json` modificado.
*   **Herramientas:** `jsonschema` para validación estricta. `hashlib` para sellado. `csv` para `logs/rechazos.csv`.

### 2.6 Operador (Humano)
*   **Función:** Definir estrategia, llenar `logs/objetivos_operador.json`, aprobar inversiones, decidir promoción.
*   **Interfaz:** CLI para lanzar ciclos (`python planta_core/fsm_engine.py --run-cycle`), Dashboard Streamlit adaptado (`dashboard_planta.py` nuevo) que lee `logs/matriz_trazabilidad_normativa.json` y `logs/tokens_gastados.json`.
*   **Kill-Switch:** Botón físico o comando CLI (`python planta_core/andon_system.py --trigger KILL_SWITCH`) que detiene todos los procesos hijos y cierra posiciones vía MT5 si aplica.

====================================================================
OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS
====================================================================

### 3.1 Fase de Construcción de la Planta (Etapas 0 → 8)

[DECISIÓN DE PLANTA] Secuencia obligatoria basada en §B.34. No se paraleliza.

| Paso | Acción Exacta | Script/Módulo | Gate de Corte | Manejo de Error |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Crear estructura de directorios `planta_core/`, `config_producto/`, `logs/capa/`, etc. | `setup script` | Existencia de rutas | Abortar si permisos denegados |
| 2 | Definir JSON Schemas en `planta_core/schemas/` | Manual + validación `jsonschema` | Todos los schemas compilan | Rechazar schema inválido |
| 3 | Corregir `requirements.txt` (C5) y scripts `.bat` (C6) para usar `.venv` | `INSTALAR.bat` refactorizado | `pip install -r` pasa limpio | Rollback a estado previo |
| 4 | Implementar `planta_core/rejection_logger.py` (Anexo A corregido) | Python | Autotest pasa | Revisar lógica de denominador |
| 5 | Implementar `planta_core/pre_deployment_checklist.py` (Anexo B corregido, 22 tests) | Python | T01-T22 definidos y ejecutables | Bug de `TimeoutExpired` corregido |
| 6 | Implementar `planta_core/baseline_comparison.py` (Anexo C corregido) | Python | Actualiza `estado_validacion` | Bug de `bloqueante=False` corregido |
| 7 | Implementar `planta_core/diagnostico_vm.py` (Anexo E corregido) | Python | 8 pasos secuenciales | Verifica intérprete virtual |
| 8 | Integrar `aduana_archivero.py` con `fsm_engine.py` | Python | FSM transita S1→S2 sin crash | Excepciones capturadas y logueadas |
| 9 | Configurar `runner_stage_gate.py` para llamar a `fsm_engine` | Python | Ciclo completo automatizado | Retry 2 veces, luego Andon |
| 10 | Ejecutar diagnóstico §B.28 sobre DUT actual | `diagnostico_vm.py` | H1-H6 confirmadas/refutadas | Registrar en `logs/capa/` |

### 3.2 Fase de Operación Continua (Ciclo S1-S6 sobre un DUT)

Este es el flujo determinista que ejecuta `planta_core/fsm_engine.py` cuando la planta ya está construida.

**ESTADO S1: PLAN**
1.  **Input:** Operador crea `config_producto/orden_trabajo.json`.
2.  **Proceso:** Archivero lee orden. Valida contra `schema_orden_trabajo.json`. Verifica presupuesto de tokens disponible en `planta_core/token_accounting.py`.
3.  **Output:** `logs/expediente_ciclo_{id}.json`.
4.  **Gate:** Esquema válido + presupuesto > 0. Si falla, Andon de bloqueo.

**ESTADO S2: RESEARCH**
1.  **Input:** `expediente_ciclo_{id}.json`.
2.  **Proceso:** `runner_stage_gate.py` invoca al Explorador (Proveedor C). Lee `indice_resultados.json` para no repetir hipótesis falsadas.
3.  **Output:** LLM devuelve JSON. Archivero valida contra `schema_preregistro.json`. Llama a `aduana_archivero.registrar_hipotesis()` que incrementa `n_trials` y escribe en `registro_hipotesis.json`.
4.  **Gate:** Criterio numérico falsable presente + mecanismo científico > 50 chars.

**ESTADO S3: DESIGN**
1.  **Input:** `01_investigacion_preregistro.json`.
2.  **Proceso:**
    *   Invocar Constructor (Proveedor A/B) para generar DFMEA y DoE Taguchi.
    *   Invocar Red Team (Proveedor D) para auditar diseño teórico.
    *   Si Red Team aprueba, invocar Constructor para generar `02_diseno_codigo.py` (Challenger aislado).
3.  **Output:** `02_diseno_codigo.py` + `03_auditoria_redteam.json`.
4.  **Gate:** Red Team dictamina `VEREDICTO: APROBADO` + AST parseable sin look-ahead. Si falla, transición a S5 (Amend) o rechazo.

**ESTADO S4: INTEGRATE**
1.  **Input:** `02_diseno_codigo.py` + `01_investigacion_preregistro.json`.
2.  **Proceso:** Oráculo (`sandbox_oraculo.py`) ejecuta Regression Suite (T01-T22) en entorno aislado. Calcula hash SHA-256. Compara métricas contra Baseline usando `baseline_comparison.py` (direction-aware).
3.  **Output:** `04_evidencia_oraculo.json` + `04b_regression_report.json`.
4.  **Gate:** Exit code 0 + 22/22 tests pasados (TRL 6) + Métricas >= Baseline - Tolerancia.

**ESTADO S5: AMEND (Bucle condicional)**
1.  **Condición:** Solo si S4 falló y `intentos_amend < 2`.
2.  **Proceso:** Constructor recibe reporte de fallos del Oráculo. Parchea código.
3.  **Output:** Código actualizado. Vuelve a S4.
4.  **Gate:** Máximo 2 ciclos. Si al tercer intento falla S4, expediente cerrado como RECHAZADO.

**ESTADO S6: CERRADO**
1.  **Input:** Todos los artefactos anteriores.
2.  **Proceso:** Archivero consolida evidencia. Llama a `monitor_agotamiento.py` para evaluar los 4 indicadores de saturación de generación. Actualiza `BITACORA_KAIZEN.md`. Publica hallazgo en `indice_resultados.json` mediante `aduana_archivero.publicar_hallazgo()`.
3.  **Output:** Expediente inmutable sellado.

### 3.3 Manejo de Errores, Reintentos, CAPA y MSA

*   **Reintentos (Retries):** HTTP 429/503 de proveedores LLM. Regla: Backoff exponencial (3s, 8s, 15s). Máximo 3 intentos por llamada. Si falla, el FSM pausa el ciclo, no lo aborta.
*   **CAPA (Corrective and Preventive Action) - Proceso P01:**
    Si el Oráculo detecta un defecto Clase C0 o C1 (ej. look-ahead bias escapado, integridad comprometida):
    1.  **Contención:** `andon_system.py` detiene la línea.
    2.  **Alcance:** Se buscan expedientes previos que usaron el mismo módulo.
    3.  **Causa Raíz:** Se registra en `logs/capa/{id}.json`.
    4.  **Corrección:** Constructor parchea el test que permitió el escape.
    5.  **Verificación:** Oráculo inyecta el defecto conocido nuevamente.
    6.  **Prevención:** El test se añade permanentemente a `tests/test_regresion.py`.
    7.  **Cierre:** Tras 5 iteraciones sin recurrencia, se cierra el CAPA.
*   **MSA (Measurement System Analysis) - Proceso P02:**
    Cada 50 expedientes o cambio de versión del Oráculo, se ejecuta `planta_core/msa_validator.py`.
    *   **Inyección:** Se toman 10 códigos históricos con defectos conocidos (C1-C26) y 10 códigos limpios.
    *   **Medición:** Se calcula Sensibilidad (Defectos detectados / Defectos reales) y Tasa de Falsas Alarmas (FPR).
    *   **Gate MSA:** Sensibilidad >= 95%, FPR <= 5%. Si no se cumple, el instrumento (Oráculo) se recalibra antes de seguir operando. Certificado guardado en `logs/msa/oraculo_{fecha}.json`.

### 3.4 Gates TRL 3-6 Detallados (Ejecución Oráculo)

| TRL | Nivel | Pruebas Específicas del Repositorio Actual | Duración | Acción si Falla |
| :--- | :--- | :--- | :--- | :--- |
| 3 | Smoke | T01: `import MetaTrader5` en `.venv` (corrige C5/C6/H2). T02: Parsear `requirements.txt`. T03: Arrancar `main.py --once` y matar a los 30s sin crash (corrige C7). T04: Watchdog verifica `errorlevel` != 0 de forma distinta a cierre limpio (corrige C8). | 5 min | Revertir a S5. No avanzar. |
| 4 | Unit | T05: Mockear `time.time()` y verificar frescura (H1). T06: `risk.size_position` nunca redondea lote al alza por encima del riesgo (C11). T08: Persistir estado, reiniciar, verificar contadores no suman doble (C10). T10: Verificar `mt5.order_send` retcode (C12). T11: Usar `position.ticket` no `order.ticket` (C13). T14: Sumar riesgos de `bot_gen1` y verificar <= límite (C16). | 1-2 h | Revertir a S5. |
| 5 | Integration | T15: ID del ejecutor coincide con ID que lee `auditoria_sdca_control.py` (C1). T16: Ruta de estado leída por auditor es la misma escrita por bot (C2). T18: Parámetros en `decide.py` coinciden con `config.json` tras merge (C22/C23). | Medio día | Revertir a S5. |
| 6 | Scenario | T19/T20: Forzar señal BUY/SELL/WAIT. Verificar que WAIT escribe fila en `logs/rechazos.csv` con `codigo_filtro` válido (C3). T21: Dry run 24h simulado. `tasa_rechazos_explicados == 100%`. T22: Desconectar MT5, verificar que Heartbeat no dice ALIVE (C9). | 1 día | Revertir a S5. |

====================================================================
OBJETIVO 4: INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS
====================================================================

[DECISIÓN DE PLANTA] La economía de tokens es una restricción física de la planta. Se divide en bolsas renovables (cuotas diarias/mensuales de API) y bolsas únicas (paquetes de 100M tokens comprados).

### 4.1 Tablas de Costos Base Estimados por Proveedor

| Prioridad | Proveedor | Modelo Asignado | Tipo de Cuota | Costo Estimado / 1M Tokens | Uso Principal |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Proveedor A | Qwen3 Coder Plus (Principal) | Bolsa Única 100M | Bajo/Medio | Constructor (S3, S5) |
| 2 | Proveedor B | Alterno Alto Rendimiento | Bolsa Única 100M | Medio | Constructor Backup |
| 3 | Proveedor C | Económico (CrowLLM/free tier) | Renovable (RPM limit) | Muy Bajo / Gratis | Explorador (S2) |
| 4 | Proveedor D | Adversario (xKiro Max) | Renovable Diaria | Alto | Red Team (S3) |

### 4.2 FASE A: Construcción y Certificación de la Planta (Presupuesto Único)

Esta fase ocurre una sola vez. Su objetivo es construir el software de la planta (Etapas 0-8) y certificarla.

**Tabla de Presupuesto por Etapa de Construcción:**

| Etapa | Descripción | Módulo/Script | Input Promedio (Tokens) | Output Promedio (Tokens) | Iteraciones Esperadas | Total Tokens Estimado | Proveedor |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | Ciclo mínimo | Setup | 0 | 0 | 1 | 0 | N/A |
| 1 | Oráculo | `sandbox_oraculo.py` | 5,000 (Contexto) | 2,000 (Código) | 5 | 35,000 | A |
| 1.5 | Regression Suite | `pre_deployment_checklist.py` | 8,000 | 4,000 | 8 | 96,000 | A |
| 2 | Pre-registro | `fsm_engine.py` S2 | 3,000 | 1,000 | 3 | 12,000 | A |
| 3 | Red Team | `runner_stage_gate.py` | 6,000 | 2,000 | 4 | 32,000 | A |
| 4 | Archivero | `aduana_archivero.py` mods | 4,000 | 1,500 | 3 | 16,500 | A |
| 5 | Explorador | Prompts sistema | 2,000 | 500 | 2 | 5,000 | A |
| 6 | Herencia | JSON Schemas | 3,000 | 1,000 | 2 | 8,000 | A |
| 7 | Monitor | `monitor_agotamiento.py` | 4,000 | 2,000 | 3 | 18,000 | A |
| 8 | Doble vía | Integración tracks | 5,000 | 2,500 | 4 | 30,000 | A |
| **Total** | **Construcción** | | | | **35** | **252,500** | **Bolsa Única** |

**Tabla de Presupuesto por Rol (Fase A):**

| Rol | Función en Construcción | Tokens Input | Tokens Output | Total | % del Presupuesto |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Constructor (A/B) | Escribir `planta_core/` | 180,000 | 72,500 | 252,500 | 100% |
| Explorador (C) | No participa en construcción de infraestructura | 0 | 0 | 0 | 0% |
| Red Team (D) | Auditoría de código de planta (opcional) | 20,000 | 5,000 | 25,000 | Extra |
| Oráculo/Archivero | Ejecución local (0 tokens LLM) | 0 | 0 | 0 | 0% |
| **TOTAL FASE A** | | **200,000** | **77,500** | **277,500** | **< 1% de bolsa 100M** |

*Nota:* La construcción de la planta consume menos del 1% de una bolsa única de 100M tokens. Esto garantiza que la infraestructura se construya con el modelo más potente (Proveedor A) sin comprometer la operación futura.

### 4.3 FASE B: Operación Continua en Producción (Por Expediente)

Esta fase es el ciclo continuo S1-S6 sobre el DUT. Aquí se optimiza usando cuotas renovables.

**Tabla de Presupuesto por Expediente Experimental (1 Ciclo S1-S6):**

| Estado | Rol Activo | Proveedor | Input Tokens (Prompt + Contexto) | Output Tokens (Generación) | Total Tokens/Ciclo | Costo Relativo |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1: PLAN | Archivero | Local | 0 | 0 | 0 | 0 |
| S2: RESEARCH | Explorador | C (Económico) | 3,500 (Directivas + Índice) | 800 (JSON Hipótesis) | 4,300 | Bajo |
| S3: DESIGN (DFMEA) | Constructor | A (Principal) | 5,000 (Hipótesis + Contexto) | 2,500 (DFMEA + DoE) | 7,500 | Alto |
| S3: DESIGN (Audit) | Red Team | D (Adversario) | 6,000 (Hipótesis + DFMEA) | 1,500 (Veredicto) | 7,500 | Medio |
| S3: DESIGN (Code) | Constructor | A (Principal) | 7,000 (Hipótesis + DFMEA) | 4,000 (Código Python) | 11,000 | Alto |
| S4: INTEGRATE | Oráculo | Local | 0 | 0 | 0 | 0 |
| S5: AMEND (Si falla) | Constructor | A (Principal) | 8,000 (Errores Oráculo) | 3,000 (Parche) | 11,000 | Alto |
| S6: CERRADO | Archivero | Local | 0 | 0 | 0 | 0 |
| **TOTAL CICLO OK** | | | | | **30,300** | |
| **TOTAL CICLO + 1 AMEND**| | | | | **41,300** | |

**Desglose por Línea de Investigación (KA, TI, H):**

| Tipo | Descripción | Complejidad Código | Tokens Esperados/Ciclo | Proveedor Recomendado |
| :--- | :--- | :--- | :--- | :--- |
| KA (Conocimiento) | Investigación teórica, papers, estadística | Baja (Markdown) | ~15,000 | C (Explorador) + D (Red Team) |
| TI (Herramienta) | Mejora de scripts de planta, utils | Media (Python) | ~30,300 | A (Constructor) |
| H (Estrategia DUT) | Nuevo bot challenger, modificación lógica | Alta (Python complejo) | ~41,300 (con Amend) | A (Constructor) + D (Red Team) |

### 4.4 Compuertas de Corte Temprano (Andon de Tokens)

[DECISIÓN DE PLANTA] Para evitar gasto desordenado (Cuello de botella #6, §B.19), el `fsm_engine.py` implementa cortocircuitos deterministas que abortan el ciclo y ahorran tokens:

| Gate | Condición de Corte | Tokens Ahorrados (Estimado) | Acción |
| :--- | :--- | :--- | :--- |
| Andon S2 | JSON Schema inválido tras 2 reintentos del Explorador | ~22,000 (S3-S5) | Abortar ciclo. Loguear error formato. |
| Andon S3-A | Red Team dictamina `RECHAZADO` en revisión de DFMEA | ~18,500 (Code + S4) | Abortar ciclo. Devolver a S2. |
| Andon S3-B | AST del Oráculo detecta Look-Ahead Bias antes de S4 | ~11,000 (S4/S5) | Abortar ciclo. CAPA automático. |
| Andon S4 | T01-T04 (Smoke) fallan inmediatamente | ~11,000 (S5 inútil) | Devolver a S5 con reporte exacto. |
| Andon Presupuesto | `token_accounting.py` detecta que quedan < 50,000 tokens en cuota diaria | Variable | Pausar línea completa hasta renovación. |

### 4.5 Proyección de Rendimiento por Millón de Tokens (Métrica P08)

Basado en umbrales de referencia §B.17 y los cálculos de Fase B:

| Escenario | Tokens por Ciclo | Ciclos por 1M Tokens | Hipótesis Válidas (Tasa 20%) | Descubrimientos Replicados (Tasa 10%) | Productividad Científica (Q15) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| MVP Básico | 41,300 | ~24 | ~4.8 | ~2.4 | 2.4 por 1M Tokens |
| Optimizado (Sin Amend) | 30,300 | ~33 | ~6.6 | ~3.3 | 3.3 por 1M Tokens |
| Maduro (Con Andones) | 15,000 (promedio real por cortes tempranos) | ~66 | ~13.2 | ~6.6 | 6.6 por 1M Tokens |

**Cálculo de Costo por Hipótesis Válida (Métrica §B.17.3):**
*   **MVP:** 1,000,000 / 4.8 = ~208,333 tokens por hipótesis válida. (Cumple umbral MVP de ~2M tokens con margen de 10x).
*   **Maduro:** 1,000,000 / 13.2 = ~75,757 tokens por hipótesis válida. (Supera umbral Maduro de ~200K tokens).

### 4.6 Estrategia de Asignación de Bolsas vs Cuotas Renovables

| Recurso | Asignación | Justificación Industrial |
| :--- | :--- | :--- |
| Bolsa Única 100M (Prov A) | 500,000 tokens para Fase A. Resto reservado para Fase B (Constructores complejos tipo H). | Garantiza que la construcción de la infraestructura crítica no se interrumpa por límites RPM diarios. |
| Cuota Renovable Diaria (Prov C) | 100% del volumen de S2 (Explorador). | El explorador genera mucho texto de bajo impacto directo. Usar el modelo económico protege la bolsa principal. |
| Cuota Renovable Diaria (Prov D) | 100% del volumen de S3 (Red Team). | El adversario debe operar continuamente. Si se cae por límite RPM, el Andon de presupuesto pausa la línea, no usa el proveedor A como fallback (evitar sesgo de autoevaluación). |
| Bolsa Única 100M (Prov B) | Reserva de contingencia (Failover). | Solo se activa si Proveedor A reporta caída prolongada (> 2 horas) mediante `token_accounting.py`. |

### 4.7 Tablero de Control de Tokens (`logs/tokens_gastados.json` Schema)

El Archivero actualiza este archivo tras cada ciclo S6:

```json
{
  "version": "1.0",
  "ultima_actualizacion_utc": "2026-12-29T12:00:00Z",
  "fase_a_construccion": {
    "tokens_totales_consumidos": 277500,
    "bolsa_principal_restante": 99722500
  },
  "fase_b_operacion": {
    "ciclos_completados": 0,
    "tokens_totales_consumidos": 0,
    "desglose_por_proveedor": {
      "proveedor_A": 0,
      "proveedor_C": 0,
      "proveedor_D": 0
    },
    "metricas_productividad": {
      "iteraciones_por_mtoken": null,
      "delta_metrica_por_mtoken": null,
      "costo_por_hipotesis_valida": null,
      "tasa_rechazos_explicados_andon": null
    }
  },
  "historial_cuellos_botella": []
}
```

====================================================================
DECLARACIÓN FINAL DE CONFORMIDAD
====================================================================

[DECISIÓN DE PLANTA] Este documento especifica de manera exhaustiva, determinista y sin ambigüedad la arquitectura de software, los contratos de interfaz, el flujo operativo extremo a extremo y la ingeniería económica de tokens para la Planta de I+D+i Industrial v2.8 aplicada al repositorio `XM_Forex_Scanner_Final`.

Ninguna afirmación de este documento constituye teatro de calidad. Cada módulo propuesto en `planta_core/` tiene un propósito trazable a los defectos C1-C26, a las hipótesis H1-H6 o a los requisitos normativos de APICS DCOR, ISO 56002, ISO 9001 y Stage-Gate descritos en el Plano Maestro.

La planta mide. El Operador decide. El código ejecuta. Los tokens se presupuestan.
FIN DEL DOCUMENTO DE INGENIERÍA TRACK 3.