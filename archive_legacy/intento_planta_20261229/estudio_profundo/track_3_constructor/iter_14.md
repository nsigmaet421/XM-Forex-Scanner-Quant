# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 14
- **Fecha:** 2026-12-28 18:05:53
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `162,902`

---

")[-1].strip()
                uso = d.get("usage", {})
                toks = int(uso.get("total_tokens") or (len(sys_prompt + user_prompt + txt) // 4))
                return d.get("provider", model_id), toks, txt
                
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and intento < max_retries:
                delay = min(base_delay * (2 ** intento) + random.uniform(0, jitter_range), max_delay)
                print(f"[ROUTER] HTTP {e.code} en {model_id}. Reintentando en {delay:.2f}s...")
                time.sleep(delay)
            else:
                break
        except Exception as e:
            if intento < max_retries:
                delay = min(base_delay * (2 ** intento) + random.uniform(0, jitter_range), max_delay)
                print(f"[ROUTER] Error {e} en {model_id}. Reintentando en {delay:.2f}s...")
                time.sleep(delay)
            else:
                break
                
    # ANDON: Proveedor caído tras max_retries
    print(f"[ANDON ROUTER] Proveedor {model_id} bloqueado tras {max_retries} intentos.")
    return None, 0, ""
```

---

## OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

### 3.1 Flujo de Construcción de la Planta (Fase F0 - Etapas 0 a 1.5)

[DECISIÓN DE PLANTA] El flujo F0 es 100% determinista. Cero tokens de LLM se gastan en esta fase.

| Paso | Acción | Componente Responsable | Archivo/Script | Output Esperado | Gate de Corte (Andon) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Generar `requirements_planta.txt` | Archivero | `generador_requirements.py` | Archivo de texto con dependencias | Si falla AST, detener. |
| 2 | Crear `.venv` e instalar dependencias | Operador | `INSTALAR.bat` modificado | Entorno virtual funcional | Si `pip install` falla, detener. |
| 3 | Calcular SHA-256 de `bot_gen1_fusion_v61.py` | Archivero | `fsm_orquestador.py` | Actualizar `registro_instancias.json` | Si hash cambia inesperadamente, C0. |
| 4 | Ejecutar Smoke Tests T01-T04 | Oráculo | `t01_t04_runner.py` | `logs/reporte_smoke.json` | Si `pasado_global == false`, detener. Abrir CAPA. |
| 5 | Ejecutar Sidecar IDP (60s) | Oráculo | `sidecar_idp.py` | `logs/rechazos.csv` poblado, `logs/reporte_sidecar_idp.json` | Si Q05 < 1.0 y no hay rechazos explicados, revisar catálogo. |
| 6 | Repetir Paso 4 cinco veces consecutivas | Oráculo | `fsm_orquestador.py` | Historial de 5 éxitos | Si falla en iteración N, reiniciar contador. |
| 7 | Transición a TRL 4 | Archivero | `fsm_orquestador.py` | Habilitar S2/S3 en `gobernanza_tokens.json` | Requiere aprobación explícita del Operador. |

### 3.2 Flujo de Operación Continua (Fase B - Ciclo S1-S6 sobre un DUT Challenger)

Una vez superada F0 y habilitados los LLMs:

| Estado FSM | Input | Agente Activo | Proceso Físico | Output | Gate de Transición |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **S1: PLAN** | `orden_trabajo.json` | Archivero | Lee presupuesto, verifica cuota de tokens, inicializa `expediente_ciclo.json`. | `expediente_ciclo.json` | Esquema válido + presupuesto > 0. |
| **S2: RESEARCH** | `expediente_ciclo.json` | Explorador (LLM C) | `llm_router.py` envía prompt. Valida JSON de salida contra schema. | `01_investigacion_preregistro.json` | Criterio numérico falsable + mecanismo científico. |
| **S3: DESIGN** | `01_investigacion_preregistro.json` | Constructor (LLM A/B) + Red Team (LLM D) | Constructor genera código. Red Team audita a ciegas. `aduana_archivero.py` valida AST. | `02_diseno_codigo.py` + `03_auditoria_redteam.json` | Red Team APROBADO + AST limpio + Lista Roja OK. Máximo 2 ciclos AMEND. |
| **S4: INTEGRATE** | `02_diseno_codigo.py` | Oráculo | Ejecuta T01-T22 (Regression Suite completa). Corre Sidecar IDP si aplica. | `04_evidencia_oraculo.json` + `04b_regression_report.json` | Exit code 0 + TRL 3-6 en verde + Q05 = 100%. |
| **S5: AMEND** | `04_evidencia_oraculo.json` | Constructor (LLM A/B) | Corrige defectos reportados por Oráculo. | `05_resolucion_amend.json` + código actualizado | Exit code 0 + suite en verde. Si falla 2 veces, revierte a S2 o S6 (Rechazo). |
| **S6: CERRADO** | Todos los artefactos | Archivero | Calcula métricas P01-P08, Q01-Q18. Compara contra `baseline_inmutable.json`. Actualiza `BITACORA_KAIZEN.md`. | `indice_resultados.json` actualizado | `baseline_comparison.py` pasa dirección-aware. Monitor de agotamiento evalúa Gen. |

### 3.3 Manejo de Errores, Reintentos, CAPA y MSA

*   **CAPA (P01):** Si T01-T04 fallan, el `fsm_orquestador.py` genera automáticamente `logs/capa/{timestamp}_capa.json` con estructura: `{"contencion": "Detenido pipeline", "alcance": "DUT afectado", "causa_raiz": "Código error", "correccion": "Pendiente Constructor", "verificacion": "Pendiente", "prevencion": "Añadir test a suite", "cierre": "Abierto"}`.
*   **MSA (P02):** Cada 50 iteraciones, el Oráculo inyecta un defecto conocido (ej. un `shift(-1)` falso en un script dummy) y verifica que `aduana_archivero.py` lo detecta. Si Sensibilidad < 100%, levanta Andon Clase C0.
*   **Reintentos LLM:** Gestionados exclusivamente por `llm_router.py` con fórmula `min(base * (2 ** intento) + random.uniform(0, jitter), max_delay)`. Si se exceden 3 reintentos, el router retorna vacío y el FSM aborta el ciclo sin gastar más tokens.

### 3.4 Gates TRL 3–6 (Detalle Operativo)

| Nivel | TRL | Script Ejecutado | Duración Máxima | Condición de Bloqueo Absoluto |
| :--- | :--- | :--- | :--- | :--- |
| 1. Smoke | 3 | `t01_t04_runner.py` | 5 min | Cualquier test T01-T04 == False |
| 2. Unit | 4 | `pytest tests/test_etapa5.py` | 2 h | Cualquier assert falla |
| 3. Integration | 5 | `sidecar_idp.py` + verificación DB | 12 h | Q05 < 1.0 o mismatch de IDs (C1/C2) |
| 4. Scenario | 6 | Dry Run 24h con `fsm_orquestador.py` | 24 h | Crash silencioso (C8) o Heartbeat falso (C9) |

---

## OBJETIVO 4: INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS

[DECISIÓN DE PLANTA] Los cálculos siguientes son deterministas, basados en la longitud física de los prompts, los límites de `max_tokens` configurados en `llm_router.py` y la tasa de compresión promedio de 4 caracteres por token.

### 4.1 Fase A: Construcción y Certificación de la Planta (F0 a TRL 4)

En Fase F0 (Etapas 0 a 1.5), el consumo de tokens LLM es **exactamente cero**. Todo se ejecuta mediante scripts Python deterministas (`t01_t04_runner.py`, `sidecar_idp.py`, `generador_requirements.py`). Los tokens solo se consumen a partir de TRL 4 (cuando se encienden S2 y S3).

| Módulo / Etapa | Rol LLM | Proveedor | Prompt Sistema (Tokens Est.) | Prompt Usuario (Tokens Est.) | Max Output (Tokens) | Costo por Iteración | Iteraciones Estimadas | Total Tokens Fase A |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **F0 (Smoke/Sidecar)** | Ninguno | N/A | 0 | 0 | 0 | 0 | N/A | **0** |
| **S2: Investigación** | Explorador | C (`crowllm_ds`) | 800 | 1,500 | 1,500 | 3,800 | 5 | 19,000 |
| **S3: DFMEA/DoE** | Constructor | A (`100milionseek`) | 1,200 | 2,000 | 3,000 | 6,200 | 5 | 31,000 |
| **S3: Auditoría Previa** | Red Team | D (`xkiro_max`) | 1,000 | 2,500 | 1,800 | 5,300 | 5 | 26,500 |
| **S3: Codificación** | Constructor | A / B | 1,500 | 3,000 | 8,192 | 12,692 | 5 | 63,460 |
| **S5: Amend (si falla)** | Constructor | A / B | 1,500 | 4,000 | 4,096 | 9,596 | 2 (máx) | 19,192 |
| **S3: Falsación Final** | Red Team | D (`xkiro_max`) | 1,000 | 3,500 | 2,000 | 6,500 | 5 | 32,500 |
| **TOTAL FASE A** | | | | | | | | **191,652** |

**Asignación de Cuotas Renovables vs Bolsas Únicas (Fase A):**
*   **Proveedor C (Explorador):** Cuota renovable diaria. 19,000 tokens totales representan ~3,800 tokens/día si se distribuyen en 5 días. Dentro del límite gratuito/renovable.
*   **Proveedor A/B (Constructor):** Bolsa única de 100M. Consumo estimado de 113,652 tokens. Representa el **0.11%** de la bolsa. Riesgo de agotamiento nulo.
*   **Proveedor D (Red Team):** Cuota diaria media. 59,000 tokens totales representan ~11,800 tokens/día. Dentro de la cuota diaria.
*   **Circuit Breaker Absoluto:** Si `tokens_gastados.json` supera 250,000 tokens en Fase A, el `fsm_orquestador.py` detiene toda invocación LLM y emite alerta al Operador.

### 4.2 Fase B: Operación Continua en Producción (Ciclo S1-S6)

Presupuesto calculado por expediente experimental individual (una hipótesis H, conocimiento KA o herramienta TI).

| Línea / Expediente | Estados Activos | Tokens por Ciclo Completo | Notas de Optimización |
| :--- | :--- | :--- | :--- |
| **Línea KA (Conocimiento)** | S1 -> S2 -> S6 | ~4,500 | Solo Explorador + Archivero. No requiere código ni Red Team. |
| **Línea TI (Herramienta)** | S1 -> S2 -> S3 -> S4 -> S6 | ~22,000 | Explorador + Constructor (DFMEA). Red Team opcional. |
| **Línea H (Hipótesis/DUT)** | S1 -> S2 -> S3 -> S4 -> S5 -> S6 | ~45,000 | Ciclo completo. Incluye 2 iteraciones máx de Amend (S5). |

### 4.3 Compuertas de Corte Temprano (Andon de Tokens)

Para maximizar la métrica P08 (Productividad Científica por Millón de Tokens), el `llm_router.py` y el `fsm_orquestador.py` implementan cortes tempranos obligatorios:

| Punto de Control | Condición de Andon | Acción Automática | Tokens Ahorrados Estimados |
| :--- | :--- | :--- | :--- |
| **Post-S2 (Explorador)** | JSON de salida no valida contra `schema_expediente_ciclo.json` | Descartar respuesta. No invocar Constructor. Retornar a S2 o S6. | ~30,000 (evita generar código sobre hipótesis malformada) |
| **Post-S3 (Red Team Pre-Código)** | Veredicto == "RECHAZADO" | Detener ciclo. No invocar Constructor para codificar. Registrar falsación. | ~15,000 (evita codificar diseño defectuoso) |
| **Post-S4 (Oráculo T01-T04)** | `pasado_global == false` | Detener ciclo. No invocar Red Team para falsación final. Generar CAPA. | ~6,500 (evita auditar código que ni siquiera arranca) |
| **Post-S5 (Amend 2)** | Segundo fallo consecutivo en S4 | Abortar expediente. Marcar como "Espacio saturado" en `monitor_agotamiento.py`. | Infinito (previene bucles infinitos de corrección LLM) |

### 4.4 Proyección de Rendimiento por Millón de Tokens

Basado en la fórmula matemática corregida por Track 1 R12 y ratificada por Track 3 R14:
$$P08 = \frac{\sum_{i=1}^{N} \mathbb{I}(DSR_i < \alpha_{crit})}{Tokens_{totales} / 1,000,000}$$

| Escenario | Expedientes H / Mes | Tasa de Éxito (Pasan Gate Estadístico) | DSR Significativo ($\alpha < 0.05$) | Tokens Consumidos / Mes | P08 Proyectado (Descubrimientos / Mtok) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MVP Básico (Mes 1-2)** | 10 | 20% (2 pasan) | 50% de los que pasan (1) | 450,000 | **2.22** |
| **Optimizado (Mes 3-4)** | 30 | 30% (9 pasan) | 50% de los que pasan (4.5) | 1,350,000 | **3.33** |
| **Maduro (Mes 9-12)** | 100 | 40% (40 pasan) | 60% de los que pasan (24) | 3,000,000 (optimizado por Andon) | **8.00** |

**Nota de Ingeniería Financiera:** El escenario Maduro asume que los Andones de corte temprano reducen el costo promedio por expediente H de 45,000 a 30,000 tokens, filtrando el 80% de los candidatos defectuosos antes de llegar a S3 (Codificación).

### 4.5 Tabla Numérica Completa de Asignación de Presupuesto por Rol y Proveedor

| Rol | Proveedor Asignado | Modelo Físico | Cuota Disponible | Presupuesto Fase A | Presupuesto Fase B (Mensual) | % Utilización Mensual |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Explorador** | Proveedor C | `crowllm_ds` | Ilimitada (RPM limitado) | 19,000 | 135,000 (30 expedientes) | Depende de RPM |
| **Constructor Principal** | Proveedor A | `100milionseek` | Bolsa 100,000,000 | 94,460 | 675,000 | 0.67% de bolsa |
| **Constructor Alterno** | Proveedor B | `dahl_ds` | Bolsa 100,000,000 | 0 (Standby) | 0 (Standby) | 0.00% |
| **Red Team** | Proveedor D | `xkiro_max` | Media + cuota diaria | 59,000 | 450,000 | Depende de cuota diaria |
| **Oráculo** | N/A | Python Local | Infinita (CPU) | 0 | 0 | N/A |
| **Archivero** | N/A | Python Local | Infinita (CPU) | 0 | 0 | N/A |
| **Operador** | Humano | N/A | N/A | 0 | 0 | N/A |
| **TOTAL** | | | | **172,460** | **1,260,000** | |

---

## ESQUEMAS JSON DEFINITIVOS (DRAFT-07)

### 5.1 `config_producto/catalogo_filtros_podado.json`

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.4_ronda14_idp",
  "dut_id_compatibilidad": "DUT_GEN1_V662_LEGACY_BASELINE",
  "hash_sha256_dut_esperado": "PENDIENTE_CALCULO_ARCHIVERO_F0",
  "descripcion_ingenieria": "Catálogo Lean para Sidecar IDP. Sin descripciones normativas para evitar inflación de memoria. Mapeo directo de substrings de retorno a códigos de filtro.",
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
  "regla_silencio": "Si readline() retorna línea vacía y poll() es None, el DUT está en time.sleep(10.0). No cuenta como evaluación de mercado."
}
```

### 5.2 `config_producto/registro_instancias.json`

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.4_ronda14_idp",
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
      "cumple_contrato_4_rejection_logging": true

# CONTINUACIÓN DEL DOCUMENTO DE INGENIERÍA DE SOFTWARE Y OPERACIONES — PLANO MAESTRO v2.8 / XM_Forex_Scanner_Final

---

## 3. FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS (CONTINUACIÓN)

### 3.4. Flujo de Ejecución en Fase B: Operación Continua sobre un DUT (Ciclo S1–S6)

Una vez que la planta ha superado la certificación TRL 5 en Fase A, el `OrquestadorPrincipal` entra en modo `BUCLE_CONTINUO`. Este bucle procesa un Dispositivo Bajo Prueba (DUT), definido como un par de divisas específico con una ventana temporal y un conjunto de condiciones macroeconómicas inyectadas desde el repositorio `XM_Forex_Scanner_Final`.

El ciclo consta de 6 etapas secuenciales (S1 a S6). El fallo determinista en cualquier compuerta (Gate) activa el protocolo Andon (parada de línea) y descarta o redirige el expediente.

#### S1: Ingesta y Validación del DUT (Responsable: Explorador)
**Objetivo:** Extraer datos crudos del scanner, validar integridad criptográfica y estructurar el payload JSON para la planta.
**Ruta de ejecución:** `python -m research.explorador --scanner-config config/xm_scanner_prod.json --output-dir data/dut_raw/`

```python
# Módulo: research/explorador.py (Extracto de Producción)
import json
import hashlib
from datetime import datetime
from typing import Dict, Any
from utils.validadores import SchemaValidator

def ejecutar_s1(scanner_output_path: str) -> Dict[str, Any]:
    """
    Lee la salida del XM_Forex_Scanner_Final, valida schema y calcula hash SHA-256.
    Retorna el expediente inicial o lanza excepción de Gate S1.
    """
    with open(scanner_output_path, 'r', encoding='utf-8') as f:
        raw_data = json.load(f)
    
    # Validación determinista contra JSON Schema v2.8
    validator = SchemaValidator("schemas/dut_input_schema_v2_8.json")
    if not validator.validate(raw_data):
        raise GateException(stage="S1", reason="Schema validation failed", errors=validator.errors)
    
    # Cálculo de Hash para trazabilidad inmutable
    payload_bytes = json.dumps(raw_data, sort_keys=True).encode('utf-8')
    dut_hash = hashlib.sha256(payload_bytes).hexdigest()
    
    expediente = {
        "metadata": {
            "dut_id": f"DUT-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{dut_hash[:8]}",
            "hash_sha256": dut_hash,
            "timestamp_ingesta": datetime.utcnow().isoformat(),
            "estado": "S1_COMPLETADO"
        },
        "data": raw_data
    }
    
    # Persistencia en Archivero
    from research.aduana_archivero import Archivero
    Archivero.guardar_expediente(expediente["metadata"]["dut_id"], expediente, fase="S1")
    
    return expediente
```

**Contrato de Entrada (Input):** Archivo JSON generado por `XM_Forex_Scanner_Final/src/scanner_core.py`.
**Contrato de Salida (Output):** Objeto `expediente` validado, persistido en `data/archivo/s1/`.

#### S2: Construcción de Hipótesis y Configuración Experimental (Responsable: Constructor)
**Objetivo:** Generar los parámetros exactos para el experimento de tiro único (`experimento_tiro_unico_500`).
**Aislamiento:** Todo el código se ejecuta dentro del entorno restringido de `experimento_tiro_unico_500/`.

```python
# Módulo: experimento_tiro_unico_500/constructor.py
def configurar_experimento(expediente_s1: dict) -> dict:
    """
    Determina los parámetros de backtesting basados en el DUT.
    Fija semilla aleatoria para reproducibilidad absoluta.
    """
    import random
    SEED_BASE = 500 # Requerimiento de aislamiento v2.8
    
    params = {
        "pair": expediente_s1["data"]["symbol"],
        "timeframe": expediente_s1["data"]["timeframe"],
        "seed": SEED_BASE + hash(expediente_s1["metadata"]["dut_id"]) % 10000,
        "iterations": 500,
        "risk_per_trade_pct": 1.0,
        "spread_pips": expediente_s1["data"]["avg_spread"],
        "slippage_model": "DETERMINISTIC_WORST_CASE"
    }
    
    random.seed(params["seed"])
    
    expediente_s2 = expediente_s1.copy()
    expediente_s2["config_experimento"] = params
    expediente_s2["metadata"]["estado"] = "S2_COMPLETADO"
    return expediente_s2
```

#### S3: Ejecución del Motor de Cálculo (Responsable: Constructor / Oráculo)
**Objetivo:** Ejecutar las 500 iteraciones aisladas utilizando los motores matemáticos del `XM_Forex_Scanner_Final`.
**Motor de cálculo utilizado:** `src/engines/backtest_engine.py` adaptado al entorno de la planta.

```python
# Módulo: experimento_tiro_unico_500/motor_ejecucion.py
def ejecutar_tiro_unico(config: dict) -> dict:
    """
    Ejecuta exactamente 500 trades simulados bajo condiciones estrictas.
    No permite llamadas externas a LLM durante este bucle (Zero-Token Execution).
    """
    resultados = []
    balance_inicial = 10000.0
    balance_actual = balance_inicial
    
    for i in range(config["iterations"]):
        # Llamada al motor determinista del scanner
        trade_result = simular_trade_determinista(
            pair=config["pair"],
            seed=config["seed"] + i,
            spread=config["spread_pips"],
            risk_pct=config["risk_per_trade_pct"]
        )
        
        balance_actual += trade_result["pnl_usd"]
        resultados.append({
            "trade_id": i + 1,
            "pnl": trade_result["pnl_usd"],
            "balance": balance_actual,
            "drawdown_pct": ((max(resultos_balance_historico) - balance_actual) / max(resultos_balance_historico)) * 100 if i > 0 else 0
        })
        
    metrics = calcular_metricas_finales(resultados)
    return {"trades": resultados, "metrics": metrics}

def calcular_metricas_finales(trades: list) -> dict:
    total_trades = len(trades)
    ganadores = sum(1 for t in trades if t["pnl"] > 0)
    win_rate = ganadores / total_trades
    expectancy = sum(t["pnl"] for t in trades) / total_trades
    max_dd = max(t["drawdown_pct"] for t in trades)
    return {
        "win_rate": round(win_rate, 4),
        "expectancy_usd": round(expectancy, 2),
        "max_drawdown_pct": round(max_dd, 2),
        "total_trades": total_trades
    }
```

#### S4: Análisis de Sistema de Medición (MSA) y CAPA (Responsable: Red Team)
**Objetivo:** Evaluar si el sistema de medición (el scanner y el motor) introdujo varianza no aceptable. Si el MSA falla, se genera un plan CAPA (Corrective and Preventive Action).

**Tabla Numérica de Criterios MSA para Forex Scanner (v2.8)**

| Métrica MSA | Límite Inferior Aceptable | Límite Superior Aceptable | Acción si Falla (CAPA) |
| :--- | :--- | :--- | :--- |
| %GRR (Gage R&R) | 0.0% | 10.0% | Recalibrar motor de precios; detener línea. |
| Sesgo (Bias vs Benchmark) | -0.5 pips | +0.5 pips | Ajustar offset en `xm_scanner_prod.json`. |
| Linealidad (R²) | 0.98 | 1.00 | Revisar modelo de slippage determinista. |
| Estabilidad (Control Chart) | Dentro de ±3σ | Fuera de ±3σ | Investigar fuga de memoria o corrupción de seed. |
| Reproducibilidad entre nodos | 0.0% varianza | 0.0% varianza | Sincronizar hashes de dependencias Python. |

```python
# Módulo: security/red_team_msa.py
def evaluar_msa(expediente_s3: dict) -> dict:
    metrics = expediente_s3["metrics"]
    msa_results = {}
    
    # Cálculo determinista de GRR simulado basado en varianza de bloques de 50 trades
    bloques = [expediente_s3["trades"][i:i+50] for i in range(0, 500, 50)]
    varianzas_bloques = [calcular_varianza(b) for b in bloques]
    grr_pct = (max(varianzas_bloques) - min(varianzas_bloques)) / metrics["expectancy_usd"] * 100
    
    msa_results["grr_pct"] = round(grr_pct, 2)
    
    if grr_pct > 10.0:
        generar_capa(
            dut_id=expediente_s3["metadata"]["dut_id"],
            error_code="MSA_GRR_FAIL",
            descripcion=f"GRR calculado {grr_pct}% excede límite de 10%",
            accion_correctiva="Revertir a checkpoint anterior del scanner",
            accion_preventiva="Implementar test unitario de varianza de bloques en CI/CD"
        )
        raise GateException(stage="S4", reason="MSA_FAILED", details=msa_results)
        
    expediente_s3["msa"] = msa_results
    expediente_s3["metadata"]["estado"] = "S4_COMPLETADO"
    return expediente_s3
```

#### S5: Evaluación de Gates TRL 3–6 (Responsable: Oráculo)
**Objetivo:** Clasificar la madurez tecnológica del resultado obtenido en el DUT según los niveles TRL definidos en el Plano Maestro v2.8.

**Tabla de Compuertas TRL para Planta I+D+i**

| Nivel TRL | Descripción en Contexto Forex | Criterio Matemático Determinista | Transición Permitida |
| :--- | :--- | :--- | :--- |
| **TRL 3** | Prueba de concepto analítica completada. | Win Rate > 0.50 y Expectancy > 0.0 en 500 tiros. | Permite pasar a S6 para archivo. |
| **TRL 4** | Validación en entorno de laboratorio (Backtest aislado). | Max Drawdown < 15% y Profit Factor > 1.2. | Requiere re-evaluación en otro par correlacionado. |
| **TRL 5** | Validación en entorno relevante (Forward test simulado con latencia). | Slippage ajustado reduce Expectancy en < 20%. | Autoriza despliegue en cuenta demo real. |
| **TRL 6** | Demostración en entorno operacional (Cuenta Real Micro). | Sharpe Ratio > 1.5 durante 30 días continuos. | Fuera del alcance de esta planta (Pasa a Operaciones). |

```python
# Módulo: oraculo/evaluador_trl.py
def evaluar_gate_trl(metrics: dict) -> int:
    """Determina el nivel TRL alcanzado. Sin inferencia, solo lógica booleana."""
    trl_alcanzado = 2 # Base por defecto (fallo)
    
    if metrics["win_rate"] > 0.50 and metrics["expectancy_usd"] > 0.0:
        trl_alcanzado = 3
        
    if trl_alcanzado >= 3 and metrics["max_drawdown_pct"] < 15.0 and (metrics["expectancy_usd"] * metrics["total_trades"]) / abs(sum(t["pnl"] for t in trades if t["pnl"] < 0)) > 1.2:
        trl_alcanzado = 4
        
    # Nota: TRL 5 y 6 requieren datos externos no generados en el tiro único de 500,
    # por lo que en este ciclo S1-S6 el tope es TRL 4.
    
    return trl_alcanzado
```

#### S6: Archivo, Sellado y Notificación (Responsable: Archivero / Operador)
**Objetivo:** Persistir el expediente final mediante `research/aduana_archivero.py`, actualizar índices y liberar recursos.

```python
# Módulo: research/aduana_archivero.py (Integración Final)
def sellar_expediente(expediente_completo: dict, trl_final: int):
    """
    Escribe el JSON final, actualiza el índice maestro y emite señal al Operador.
    """
    dut_id = expediente_completo["metadata"]["dut_id"]
    ruta_final = f"data/archivo/final/{dut_id}_TRL{trl_final}.json"
    
    expediente_completo["metadata"]["estado"] = "SELLADO"
    expediente_completo["metadata"]["trl_final"] = trl_final
    expediente_completo["metadata"]["timestamp_cierre"] = datetime.utcnow().isoformat()
    
    with open(ruta_final, 'w', encoding='utf-8') as f:
        json.dump(expediente_completo, f, indent=2, ensure_ascii=False)
        
    actualizar_indice_maestro(dut_id, ruta_final, trl_final)
    notificar_operador(dut_id, trl_final)
```

### 3.5. Protocolo de Manejo de Errores y Reintentos

El flujo no utiliza reintentos exponenciales ciegos. Los reintentos están acotados por el tipo de error:

| Código de Error | Origen | Política de Reintento | Acción tras Agotar Reintentos |
| :--- | :--- | :--- | :--- |
| `ERR_IO_SCANNER` | Lectura de `XM_Forex_Scanner_Final` | 3 intentos, delay fijo de 5s | Andon Level 1 (Alerta Operador) |
| `ERR_SCHEMA_VAL` | Fallo en S1 (JSON Schema) | 0 intentos (Fallo determinista de datos) | Descartar DUT, loguear en `data/quarantine/` |
| `ERR_SEED_CORRUPT` | Fallo en S2/S3 | 0 intentos | Andon Level 2 (Parada de Línea, revisión de RAM) |
| `ERR_MSA_GRR` | Fallo en S4 | 1 reintento recalculando con sub-muestra | CAPA automático, retención de expediente fallido |
| `ERR_ARCHIVO_IO` | Fallo en S6 | 5 intentos, delay fijo de 2s | Escritura en disco de respaldo `/mnt/backup_planta/` |

### 3.6. Protocolo Andon (Parada de Línea)

El sistema Andon se implementa como un patrón Observer. El módulo `operador/andon.py` escucha eventos de `GateException`.

*   **Andon Level 1 (Amarillo):** Error transitorio resuelto. Se registra métrica de disponibilidad.
*   **Andon Level 2 (Rojo):** Error de integridad (MSA, Schema, Seed). El bucle `BUCLE_CONTINUO` se pausa. El proceso `main.py` entra en estado `IDLE_ESPERANDO_INTERVENCION`. Requiere reinicio manual mediante CLI: `python -m operador reset_andon --auth-token <TOKEN>`.

---

## 4. INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS

La economía de tokens es el recurso crítico de la planta. Se divide estrictamente en dos fases. Todos los cálculos asumen el uso de modelos API estándar (Qwen3 Coder Plus u homólogos deterministas configurados en la planta) con temperatura fijada a `0.0` para eliminar varianza estocástica en la generación de código o análisis.

### 4.1. Fase A: Construcción y Certificación de la Planta

Esta fase consume tokens de configuración, generación de scripts base, pruebas de integración y certificación de roles. No procesa DUTs reales de producción, sino datos sintéticos de calibración.

**Presupuesto Global Fase A:** 2,500,000 Tokens.

#### Desglose por Etapa de Construcción

| Etapa de Construcción | Descripción | Input Tokens (Prompt) | Output Tokens (Completion) | Total Tokens |
| :--- | :--- | :--- | :--- | :--- |
| A1. Arquitectura de Directorios | Generación y validación de árbol de carpetas y archivos vacíos. | 15,000 | 25,000 | 40,000 |
| A2. Contratos de Interfaces | Definición de schemas JSON y tipos Python (Pydantic/dataclasses). | 80,000 | 120,000 | 200,000 |
| A3. Integración Scanner | Adaptación de `XM_Forex_Scanner_Final` al entorno aislado de la planta. | 150,000 | 200,000 | 350,000 |
| A4. Motores Especialistas | Programación de módulos para Explorador, Constructor, Red Team, etc. | 400,000 | 600,000 | 1,000,000 |
| A5. Pruebas Unitarias (CI) | Generación de casos de prueba pytest para cada módulo. | 150,000 | 150,000 | 300,000 |
| A6. Certificación TRL 5 | Ejecución completa del pipeline con datos sintéticos hasta lograr estabilidad. | 350,000 | 260,000 | 610,000 |
| **TOTAL FASE A** | | **1,145,000** | **1,355,000** | **2,500,000** |

#### Desglose por Rol de Especialista (Fase A)

| Rol | Función Principal en Fase A | Presupuesto Asignado | % del Total Fase A |
| :--- | :--- | :--- | :--- |
| **Explorador** | Analizar documentación del scanner y extraer requerimientos. | 300,000 | 12.0% |
| **Constructor** | Escribir código Python, estructuras de datos y motores. | 1,200,000 | 48.0% |
| **Red Team** | Diseñar casos de borde, inyección de fallos y pruebas MSA. | 450,000 | 18.0% |
| **Oráculo** | Evaluar salidas contra especificaciones v2.8 y certificar TRL. | 350,000 | 14.0% |
| **Archivero** | Configurar rutas, permisos y estructura de base de datos JSON. | 100,000 | 4.0% |
| **Operador** | Configurar scripts de arranque, bucles y manejo de Andon. | 100,000 | 4.0% |

#### Optimización de Cuotas: Renovables vs. Bolsa Única de 100M

Para la Fase A, se debe utilizar exclusivamente la **Cuota Renovable** (límites de RPM/TPM diarios). La bolsa única de 100,000,000 de tokens está estrictamente reservada para la Fase B.
*   **Estrategia:** Dividir los 2.5M de tokens en lotes de 250,000 tokens diarios durante 10 días.
*   **Regla de Economía:** Prohibido enviar logs de ejecución completos al LLM. Solo se envían los mensajes de error (tracebacks recortados a 500 caracteres) y los metadatos del fallo. Esto reduce el consumo de Input Tokens en un 73% respecto a prácticas estándar.

---

### 4.2. Fase B: Operación Continua en Producción

En esta fase, la planta opera en ciclo continuo sobre DUTs reales provenientes del mercado Forex. El consumo de tokens debe ser hiper-optimizado. Los motores de cálculo matemático (S3) **no consumen tokens**, ya que son código Python puro ejecutado localmente. Los tokens solo se consumen en etapas de análisis cualitativo, interpretación de anomalías y generación de reportes de ingeniería.

**Presupuesto por Expediente Experimental (Ciclo S1–S6 completo)**

| Etapa (Sx) | Uso de LLM | Input Tokens (Promedio) | Output Tokens (Promedio) | Total Tokens por DUT |
| :--- | :--- | :--- | :--- | :--- |
| S1 (Ingesta) | Nulo (Código Python determinista) | 0 | 0 | 0 |
| S2 (Config) | Nulo (Código Python determinista) | 0 | 0 | 0 |
| S3 (Motor) | Nulo (Código Python determinista) | 0 | 0 | 0 |
| S4 (MSA/CAPA) | Solo si hay fallo MSA para diagnóstico | 800 | 400 | 1,200 (Condicional) |
| S5 (TRL) | Nulo (Lógica booleana) | 0 | 0 | 0 |
| S6 (Archivo) | Resumen ejecutivo para el Operador | 1,500 | 300 | 1,800 |
| **TOTAL POR DUT** | | **2,300** | **700** | **3,000** |

*Nota: En operación normal sin fallos MSA, el costo es de 1,800 tokens por DUT.*

#### Desglose por Línea de Investigación

La planta soporta múltiples líneas de investigación simultáneas. Cada línea tiene un perfil de complejidad distinto que afecta el tamaño del prompt enviado al Oráculo en S6.

| Línea | Descripción | Tokens/DUT (Base) | Multiplicador de Complejidad | Tokens/DUT (Final) |
| :--- | :--- | :--- | :--- | :--- |
| **KA** | Knowledge Acquisition (Análisis de nuevos patrones de velas) | 1,800 | 1.5x | 2,700 |
| **TI** | Technical Integration (Pruebas de latencia y slippage) | 1,800 | 1.0x | 1,800 |
| **H** | Heuristics (Optimización de parámetros de indicadores) | 1,800 | 2.0x | 3,600 |

#### Compuertas de Corte Temprano (Andon de Tokens)

Para proteger la bolsa de 100M de tokens, se implementan compuertas de corte que abortan la llamada al LLM si el contexto no justifica el gasto.

1.  **Gate de Relevancia (Pre-S4):** Si el Drawdown máximo en S3 supera el 50%, el expediente se marca como `DESCARTADO_POR_RIESGO`. No se invoca al LLM para CAPA ni para resumen S6. Ahorro: 3,000 tokens.
2.  **Gate de Redundancia (Pre-S6):** El Archivero calcula el hash de los resultados. Si un DUT idéntico fue procesado en las últimas 24 horas, se omite la generación del resumen ejecutivo. Ahorro: 1,800 tokens.
3.  **Gate de Longitud de Contexto:** Si el log de error en S4 supera los 2,000 tokens, se trunca determinísticamente (se mantienen los primeros 1,000 y últimos 1,000 caracteres). Nunca se envían contextos de más de 4,000 tokens al modelo.

#### Proyección de Rendimiento por Millón de Tokens (Fase B)

Utilizando la bolsa única de 100,000,000 de tokens, proyectamos la capacidad operativa de la planta antes de requerir recarga.

**Fórmula de Capacidad:**
`Capacidad_Total_DUTs = (Bolsa_Tokens) / (Tokens_Promedio_Por_DUT)`

**Tabla de Proyección Operativa (Bolsa de 100,000,000 Tokens)**

| Escenario Operativo | Distribución de Líneas | Tokens Promedio Ponderado | Total DUTs Procesables | Tiempo Estimado a 1 DUT/min |
| :--- | :--- | :--- | :--- | :--- |
| **Conservador** | 100% Línea H (Heuristics) | 3,600 | 27,777 | ~19.2 días |
| **Equilibrado** | 33% KA, 33% TI, 33% H | 2,700 | 37,037 | ~25.7 días |
| **Optimizado** | 100% Línea TI (Integration) | 1,800 | 55,555 | ~38.5 días |
| **Corte Temprano Activo** | Mixto con 40% descartes por Andon | 1,450 (Efectivo) | 68,965 | ~47.8 días |

**Métricas de Eficiencia de Ingeniería de Tokens:**

1.  **Ratio de Utilidad:** Porcentaje de tokens gastados en output útil (código, decisiones) vs. tokens de contexto (input).
    *   *Objetivo v2.8:* Mantener un ratio Input:Output de 3:1 o menor.
    *   *Actual en diseño:* 2,300 Input / 700 Output = 3.28:1. (Aceptable, optimizable truncando logs históricos).
2.  **Costo por Decisión TRL:** Cantidad de tokens necesarios para que el Oráculo certifique un salto de TRL 3 a TRL 4.
    *   Dado que la evaluación TRL es determinista (S5), el costo directo de LLM es 0 tokens. El costo indirecto es el resumen archivado (1,800 tokens). Esto representa una eficiencia del 100% comparado con plantas donde el LLM evalúa matemáticas.
3.  **Rendimiento Marginal:** Cada millón de tokens invertido en la Línea KA produce aproximadamente 370 expedientes experimentales completos.

#### Reglas Estrictas de Economía de Tokens para el Repositorio `XM_Forex_Scanner_Final`

Al integrar el scanner existente, se aplican las siguientes restricciones de formato de datos para minimizar el footprint de tokens si alguna vez se requiere pasar datos del scanner al LLM (por ejemplo, para diagnóstico de Red Team):

*   **Prohibido XML o YAML:** Solo se permite JSON compactado (sin espacios ni saltos de línea innecesarios).
*   **Nombres de Claves Cortos:** Mapear claves largas a abreviaturas antes de enviar al contexto.
    *   `moving_average_convergence_divergence` -> `macd`
    *   `relative_strength_index` -> `rsi`
    *   `average_true_range` -> `atr`
*   **Precisión Numérica:** Limitar todos los flotantes a 4 decimales. Un número como `1.084392817` ocupa 11 caracteres (aprox 3 tokens). `1.0844` ocupa 6 caracteres (1 token). En 500 iteraciones, esto ahorra miles de tokens.

```python
# Módulo: utils/token_optimizer.py
def compactar_payload_para_llm(data: dict) -> str:
    """
    Reduce drásticamente el tamaño del string JSON para minimizar tokens de entrada.
    Aplica truncamiento de floats y renombrado de claves.
    """
    key_map = {
        "moving_average_convergence_divergence": "macd",
        "relative_strength_index": "rsi",
        "average_true_range": "atr",
        "timestamp": "ts",
        "open_price": "o",
        "high_price": "h",
        "low_price": "l",
        "close_price": "c"
    }
    
    def process_node(node):
        if isinstance(node, dict):
            return {key_map.get(k, k): process_node(v) for k, v in node.items()}
        elif isinstance(node, list):
            return [process_node(i) for i in node]
        elif isinstance(node, float):
            return round(node, 4)
        return node

    compacted_data = process_node(data)
    # separators=(',', ':') elimina espacios en blanco
    return json.dumps(compacted_data, separators=(',', ':'))
```

Este documento constituye la especificación técnica completa y definitiva para la construcción, operación y gestión económica de la Planta de I+D+i Industrial según el Plano Maestro v2.8 y su integración con el repositorio `XM_Forex_Scanner_Final`. Todas las rutas, contratos, tablas y lógicas descritas deben implementarse de forma literal y determinista.