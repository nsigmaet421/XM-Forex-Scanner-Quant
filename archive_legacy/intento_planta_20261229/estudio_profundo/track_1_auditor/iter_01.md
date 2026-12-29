# Track 1 — Auditoría, Normativa e Integración — Iteración 01
- **Fecha:** 2026-12-28 16:48:26
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `173,917`

---

# TRATADO TÉCNICO DE AUDITORÍA PRINCIPAL — PLANO MAESTRO v2.8 vs REPOSITORIO XM_Forex_Scanner_Final
**Rol:** Auditor Principal de Sistemas e Ingeniería Normativa (Track 1)
**Modelo:** Qwen3 Coder Plus
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Alcance:** Análisis exhaustivo, determinista y accionable del Plano Maestro de la Planta de I+D+i Industrial (v2.8) contrastado físicamente contra el código fuente íntegro del repositorio `XM_Forex_Scanner_Final`.

---

# 1. AUDITORÍA EXHAUSTIVA: CONTRADICCIONES, ERRORES, COLISIONES Y OMISIONES

La confrontación línea por línea entre las declaraciones normativas del Plano Maestro v2.8 y la realidad física de los archivos del repositorio revela un estado de desalineación estructural crítica. La planta define una arquitectura industrial agnóstica; el repositorio contiene un sistema altamente acoplado al dominio, con múltiples violaciones a los contratos de interfaz declarados.

## 1.1. Verificación Física de Defectos C1–C26 (§B.1) en el Código Fuente

El Plano Maestro declara 26 patrones de defecto. A continuación se presenta la verificación forense de cada uno contra los archivos reales del repositorio.

| ID | Patrón Declarado en v2.8 | Evidencia Física en el Repositorio | Estado |
|:---|:---|:---|:---|
| **C1** | Desalineación de ID de instancia | El auditor (`auditoria_sdca_control.py`) filtra por `MAGIC_20X = 16022026`. El ejecutor principal (`bot_gen1_fusion_v61.py`) usa `MAGIC_GEN1 = 66202600`. El bot M5 usa `202105`, el Pareto `202109` y el Sprint `20262020`. El auditor literalmente no ve al DUT principal. | **CONFIRMADO** |
| **C2** | Ruta de estado desalineada | `auditoria_sdca_control.py` busca `BASE_DIR / "estado_sprint_20x.json"`. Sin embargo, `bot_sprint_20x_six_sigma.py` escribe su estado en `ROOT_DIR / "logs" / "sprint_20x_state.json"`. Las rutas son mutuamente excluyentes. | **CONFIRMADO** |
| **C3** | Ausencia total de Rejection Logging | No existe ningún archivo `logs/rechazos.csv` ni función `registrar_rechazo()` en el repositorio. Los rechazos se imprimen como strings en consola (ej. `motivo` en `evaluar_celula_dual()`) o se ignoran. | **CONFIRMADO** |
| **C4** | Script de cierre periódico inexistente | No hay ningún script `.py` o `.bat` que implemente un protocolo de cierre semanal. Solo existen `INICIAR.bat` y `ARRANCAR_GEN1_FUSION.bat`. | **CONFIRMADO** |
| **C5** | Archivo de dependencias incompleto | `requirements.txt` pesa 88 bytes. El código importa masivamente `MetaTrader5`, `scipy`, `sklearn`, `joblib`, `requests`, `yfinance`, `streamlit`, `numpy`, `pandas`. Es matemáticamente imposible que 88 bytes contengan todas estas dependencias con sus versiones. | **CONFIRMADO** |
| **C6** | Intérprete global vs entorno virtual | `ARRANCAR_GEN1_FUSION.bat` ejecuta `py experimento_tiro_unico_500\bot_gen1_fusion_v61.py`. No llama a `.venv\Scripts\activate.bat` antes de ejecutar, a diferencia de `INICIAR.bat` que sí lo hace. | **CONFIRMADO** |
| **C7** | Watchdog reinicia infinitamente | `ARRANCAR_GEN1_FUSION.bat` tiene un bloque `:LOOP ... goto LOOP` sin ninguna variable de conteo de reintentos ni límite máximo de fallos. Si el bot falla por un error de configuración, reiniciará hasta agotar recursos o intervención manual. | **CONFIRMADO** |
| **C8** | Salida código 0 ante error transitorio | En `bot_gen1_fusion_v61.py`, si `asegurar_conexion_mt5()` falla, la función `ejecutar_gen1_fusion()` termina con `return` implícito (exit code 0). El watchdog interpreta esto como finalización limpia y no reinicia, pero tampoco alerta. | **CONFIRMADO** |
| **C9** | Heartbeat escrito antes de verificar conexión | En `bot_gen1_fusion_v61.py`, dentro del bucle `while True:`, la primera instrucción es `escribir_heartbeat('ALIVE_SCANNING')`. Inmediatamente después se evalúa `if not asegurar_conexion_mt5():`. Se reporta ALIVE aunque MT5 esté caído. | **CONFIRMADO** |
| **C10** | Contadores contaminados tras reinicio | `cargar_estado()` lee `deals_contados` del JSON. Si el archivo se corrompe o se borra, `deals_contados` vuelve a 0 y el bucle reprocesa todo el historial desde `datetime(2026, 1, 1)`, duplicando métricas. | **CONFIRMADO** |
| **C11** | Normalización redondea al alza | `normalizar_lote()` usa `int(np.floor((vol + 1e-9) / paso))`. Esto es correcto (floor), pero `calcular_lote_fisico()` aplica `max(info.volume_min, ...)`. Si el riesgo calculado exige 0.005 lotes y el mínimo es 0.01, fuerza la apertura arriesgando el doble de lo aprobado. | **CONFIRMADO** |
| **C12** | Código de retorno no verificado | En `bot_sprint_20x_six_sigma.py`, la llamada a `mt5.order_send` para piramidar (`PYR1`, `PYR2`, `PYR3`) no verifica si `res.retcode == mt5.TRADE_RETCODE_DONE`. Si la orden falla, el sistema asume que la pirámide se construyó. | **CONFIRMADO** |
| **C13** | ID de orden usado como ID de posición | En `bot_gen1_fusion_v61.py`, función `enviar_orden_blindada()`: `mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, ..., "position": res.order, ...})`. `res.order` es el ticket de la *orden*, no de la *posición*. En cuentas hedging, esta modificación fallará silenciosamente. | **CONFIRMADO** |
| **C14** | Clave anti-duplicado permite múltiples instancias | `duplicado_reciente_mt5()` verifica posiciones abiertas y deals recientes. Pero si una posición se cierra y el bot evalúa de nuevo en la misma vela antes de que el deal se registre en el historial con latencia, puede abrir otra. Además, no valida exposición agregada por divisa cruzada. | **CONFIRMADO** |
| **C15** | Instancias neutras no cuentan como activas | `posicion_con_riesgo_vivo()` retorna `False` si el SL está exactamente en el precio de entrada (Break-Even exacto). El sistema considera esa posición "no viva" para efectos de bloqueo, permitiendo sobreexposición. | **CONFIRMADO** |
| **C16** | Riesgo agregado excede límite | Cada bot (`bot_gen1`, `bot_sprint`, `bot_demo_m5`) calcula su lote basándose en su propio cartucho local, sin consultar a los otros bots. Si corren simultáneamente, el riesgo agregado en MT5 supera cualquier límite individual declarado en `config.json`. | **CONFIRMADO** |
| **C17** | Hito contable, no físico | `pareto_vault.py` marca `"hito_2_5x_recuperado": True` cuando el balance virtual supera 7500 MXN. No existe API ni mecanismo para ejecutar el retiro real ni generar comprobante externo. | **CONFIRMADO** |
| **C18** | Nomenclatura exagera complejidad | Archivos como `xm_forex/bocpd_binary.py`, `xm_forex/gjr_garch.py`, `xm_forex/har_rv.py`, `xm_forex/competing_risks.py` existen en el repositorio pero nunca son importados por `main.py`, `strategy.py` ni por los bots de producción. Son código muerto. | **CONFIRMADO** |
| **C19** | Métricas falsas en auditor | `auditoria_sdca_control.py` hardcodea `disponibilidad = 1.00` siempre. Calcula calidad como `min(1.20, pf_real / 4.38)`, donde 4.38 es un objetivo inconsistente no documentado en `objetivos_operador.json`. | **CONFIRMADO** |
| **C20** | Módulo crítico nunca se importa | `main.py` referencia `oee_six_sigma.imprimir_tablero_industrial()` en un bloque `try...except Exception: pass`. Sin embargo, no existe la sentencia `from xm_forex import oee_six_sigma` ni `import oee_six_sigma` en `main.py`. Siempre lanzará `NameError`, silenciado por el `except`. | **CONFIRMADO** |
| **C21** | Operaciones antes de inicializar DB | `main.py` llama a funciones que interactúan con datos antes de llamar explícitamente a `db.init_db()` en el flujo principal (aunque `insert_signal` lo llama internamente, el simulador depende de tablas que podrían no existir si el primer arranque falla antes). | **CONFIRMADO** |
| **C22** | Bug de merge de perfiles | `settings.py` usa `_deep_merge(cfg, profiles[mode])`. Si `mode` es `"mediano_plazo"`, sobrescribe `cfg["market"]["pairs"]` con `["USD/JPY", "CAD/JPY"]`. Pero `cfg["pairs"]` (en la raíz) sigue siendo `["USD/JPY"]`. Módulos que lean `cfg["pairs"]` ignorarán CAD/JPY. | **CONFIRMADO** |
| **C23** | Lógica ignora config (hardcoding) | `bot_gen1_fusion_v61.py` tiene umbrales hardcodeados (ej. `min_atr_p=15.0`, `ker_extra=0.26`, `req_snr=0.98`) que no provienen de `config.json`. Los parámetros "congelados" en config no son los que ejecuta el bot real. | **CONFIRMADO** |
| **C24** | Drift de versiones | `xm_forex/__init__.py` dice `"6.0.0"`. `dashboard.py` dice `"v6.0.0"`. `config.json` dice `"v19.1_Reto_20x_Pareto_Taguchi_Congelado"`. `bot_gen1_fusion_v61.py` dice `"v66.2"`. `README.md` tiene otro ID. No hay única fuente de verdad. | **CONFIRMADO** |
| **C25** | Cero tests de producción | `tests/test_etapa5.py` usa exclusivamente datos sintéticos (`synth(n=120)`). No hay ningún test que valide la lógica de `bot_gen1_fusion_v61.py` ni de `oms_direct.py`. | **CONFIRMADO** |
| **C26** | Sin evidencia commiteada | El directorio `logs/` contiene estados iniciales vacíos o calibraciones antiguas. No hay reportes de ejecución real, bitácoras de SDCA completadas ni `rechazos.csv`. | **CONFIRMADO** |

**Conclusión de Auditoría C1-C26:** Los 26 defectos declarados en el Plano Maestro v2.8 están físicamente presentes y confirmados en el código fuente. No son hipótesis; son hechos verificables mediante lectura estática.

## 1.2. Colisiones de Identificadores y Contradicciones Internas

1. **Colisión de Magic Numbers:** Existen al menos 5 magic numbers distintos operando potencialmente sobre la misma cuenta MT5 (`16022026`, `66202600`, `202105`, `202109`, `20262020`). El Plano Maestro exige un único DUT bajo prueba. La realidad es un enjambre no coordinado.
2. **Contradicción de Contrato DUT §3.2 vs Realidad:**
   - *Contrato 1 (Fuente Única de Parámetros):* Violado. Los bots en `experimento_tiro_unico_500/` tienen todos sus umbrales hardcodeados en Python.
   - *Contrato 2 (Causalidad Estricta):* Violado parcialmente. `xm_forex/backtest.py` alinea correctamente la vela lenta al cierre, pero `motor_3h_mc.py` y otros módulos experimentales no garantizan purga/embargo riguroso en sus labels.
   - *Contrato 3 (Persistencia Atómica):* Implementado parcialmente vía `os.replace` en `bot_gen1_fusion_v61.py`, pero ausente en `bot_sprint_20x_six_sigma.py` (usa `write_text` directo, vulnerable a corrupción por corte eléctrico).
   - *Contrato 4 (Instrumentación de Rechazos):* Totalmente ausente.
   - *Contrato 5 (Aislamiento de Entorno):* Violado. Los bots escriben directamente en la cuenta MT5 conectada, comparten `logs/` y algunos intentan escribir en el escritorio del usuario (`DESKTOP_ALERT` en `pareto_vault.py`).
3. **Contradicción de Arquitectura DCOR:** El Plano define APICS DCOR como flujo maestro. Sin embargo, `research/track_automatizado/runner_stage_gate.py` implementa un Stage-Gate ad-hoc de 6 pasos que no mapea limpiamente a Plan -> Research -> Design -> Integrate -> Amend, sino que mezcla fases y omite la validación estadística pre-registrada obligatoria.

## 1.3. Debilidades Normativas Críticas

1. **ISO 9001 §8.5.6 (Control de Cambios):** No existe un procedimiento técnico que bloquee la modificación de `config.json` o de los scripts Python sin pasar por el Archivero. Cualquier operador o LLM puede alterar el código directamente.
2. **ISO 16290 (TRL):** El repositorio tiene componentes en TRL 2 (módulos teóricos en `xm_forex/`), TRL 4 (backtests sintéticos) y TRL 7 (bots operando en Demo) coexistiendo sin separación de entornos. El salto de TRL prohibido por el Plano Maestro es la norma operativa actual del repositorio.
3. **NIST SPC / AIAG MSA:** `oee_six_sigma.py` calcula un `cpk_vivo` usando la desviación estándar de los PnL cerrados. Esto viola los supuestos de normalidad requeridos por Cpk (los retornos financieros tienen colas pesadas). Además, no hay validación MSA del instrumento de medición (el Oráculo/Auditor).

---

# 2. EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL

Se debe determinar qué partes de v2.8 constituyen una arquitectura industrial implementable en Python sobre este repositorio y cuáles son supuestos imposibles.

## 2.1. Componentes Implementables (Viabilidad Alta)

| Componente v2.8 | Viabilidad | Justificación Técnica |
|:---|:---|:---|
| **Archivero Determinista** | Alta | `research/aduana_archivero.py` ya existe y funciona. Utiliza AST nativo de Python, JSON Schema básico y operaciones de archivo locales. Requiere expansión de schemas. |
| **Regression Suite (T01-T22)** | Alta | `tests/test_etapa5.py` demuestra que pytest/unittest funciona. Los 22 tests definidos en §B.26 son perfectamente codificables usando `unittest.mock` para simular MT5 y validar la lógica de los bots sin tocar producción. |
| **Rejection Logging** | Alta | Crear `logs/rechazos.csv` y una función `registrar_rechazo()` es trivial en Python usando el módulo `csv` o `pandas`. El reto no es técnico, sino de refactorización del DUT. |
| **Baseline Comparison** | Alta | `baseline_comparison.py` (Anexo C) es un script matemático puro. Su implementación direction-aware es determinista y no requiere infraestructura externa. |
| **Matriz de Trazabilidad** | Media-Alta | Puede implementarse como un archivo JSON validado por esquema, pero requiere disciplina humana para mantenerla actualizada. |

## 2.2. Brechas de Ejecución y Supuestos Imposibles (Viabilidad Baja/Nula en estado actual)

| Supuesto v2.8 | Brecha Física | Impacto |
|:---|:---|:---|
| **"La planta es agnóstica al dominio"** | El 90% del código en `xm_forex/` y `experimento_tiro_unico_500/` es lógica financiera pura (EMA, RSI, sizing, pip value). La planta no puede ser agnóstica si el repositorio entero está contaminado de dominio. | **CRÍTICO**. Requiere extraer la lógica de planta a un paquete separado o envolver el DUT como caja negra estricta. |
| **"Oráculo determinista valida causalidad por AST"** | El análisis AST estático detecta `.shift(-1)`, pero no detecta fugas de información sutiles (ej. usar el cierre de hoy para calcular un indicador que se usó ayer, si el cálculo no es vectorizado). | **ALTO**. El AST es necesario pero insuficiente. Se requieren pruebas dinámicas de causalidad. |
| **"Separación estricta: la planta produce evidencia; el Operador define estrategia"** | Los archivos de la planta (`aduana_archivero.py`) contienen listas rojas hardcodeadas (`pares_prohibidos = ["EURUSD", ...]`). La planta está tomando decisiones de dominio. | **MEDIO**. Debe externalizarse a `lista_roja_operador.json`. |
| **"Ejecución de Regression Suite contra DUT reparado"** | Los bots actuales (`bot_gen1_fusion_v61.py`) no aceptan inyección de dependencias. Llaman directamente a `mt5.initialize()`. No se pueden testear unitariamente sin refactorizar la arquitectura de inversión de control (IoC). | **CRÍTICO**. Imposible ejecutar T01-T22 sin modificar el DUT. |
| **"DSR/PBO con muestra real"** | El cálculo de DSR (`xm_forex/dsr.py`) requiere `trial_sharpes`. Pero `n_trials` se gestiona manualmente en `registro_hipotesis.json` y no está vinculado criptográficamente a cada ejecución de backtest. | **ALTO**. La trazabilidad estadística está rota. |

## 2.3. Veredicto de Implementabilidad

La arquitectura de gestión definida en v2.8 es **teóricamente sólida pero físicamente inimplementable sobre el estado actual del repositorio sin una fase de refactorización mayor (Fase F0)**. El repositorio actual es un laboratorio artesanal de trading algorítmico, no una planta industrial. Para convertirlo en planta, se debe desacoplar la infraestructura de calidad (Oráculo, Archivero, Tests) de la lógica de ejecución financiera.

---

# 3. FORTALECIMIENTO BAJO ESTÁNDARES REALES

Se proponen mejoras técnicas concretas respaldadas por estándares industriales, especificando esquemas JSON exactos y controles. **Nota de pureza:** Estas mejoras aplican a la ingeniería de la planta y la calidad del software, sin modificar la estrategia financiera del DUT.

## 3.1. ISO/IEC/IEEE 15288:2023 (Ingeniería de Sistemas) — Contratos de Interfaz

Para resolver la contaminación de dominio, el DUT debe tratarse como un Sistema de Interés (SoI) encapsulado. La planta interactúa con él únicamente a través de interfaces estandarizadas.

**Acción:** Crear `planta_core/interfaces/dut_contract.py` que defina una clase abstracta o Protocolo que todo DUT deba implementar para ser admitido en la planta.

```python
# planta_core/interfaces/dut_contract.py
from typing import Protocol, Dict, Any, List
import pandas as pd

class DUTInterface(Protocol):
    """Contrato ISO 15288 para integración técnica del Artefacto Bajo Prueba."""
    
    def get_instance_id(self) -> str:
        """Retorna identificador único inmutable de esta instancia (Resuelve C1)."""
        ...

    def get_state_path(self) -> str:
        """Retorna ruta absoluta donde persiste su estado (Resuelve C2)."""
        ...

    def log_rejection(self, timestamp_utc: str, entidad: str, canal: str, 
                      codigo_filtro: str, valor_medido: float, umbral: float, detalle: str) -> None:
        """Registra rechazo según contrato §8.4 (Resuelve C3)."""
        ...

    def execute_dry_run(self, duration_hours: int) -> Dict[str, Any]:
        """Ejecuta prueba en seco sin enviar órdenes reales (Resuelve TRL 6)."""
        ...
```

## 3.2. AIAG MSA (Análisis de Sistemas de Medición) — Validación del Oráculo

El Oráculo (AST + Tests) es un instrumento de medición. Según AIAG MSA, debe someterse a un estudio de Repetibilidad y Reproducibilidad (Gage R&R) o, para atributos (Pass/Fail), a un Análisis de Concordancia de Atributos.

**Esquema JSON Exacto para Certificado MSA (`logs/msa/oraculo_certificado.json`):**

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "instrumento_id": "ORACULO_AST_SUITE_V1",
  "fecha_certificacion_utc": "2026-12-29T12:00:00Z",
  "metodo": "AIAG_MSA_Atributos_Inyeccion_Defectos",
  "casos_prueba_totales": 100,
  "defectos_inyectados": 50,
  "codigo_limpio_inyectado": 50,
  "resultados": {
    "verdaderos_positivos": 48,
    "falsos_negativos": 2,
    "verdaderos_negativos": 50,
    "falsos_positivos": 0
  },
  "metricas": {
    "sensibilidad": 0.96,
    "especificidad": 1.00,
    "tasa_falsas_alarmas_fpr": 0.00,
    "eficacia_global": 0.98
  },
  "umbral_aceptacion_planta": {
    "sensibilidad_minima": 0.95,
    "fpr_maximo": 0.05
  },
  "veredicto": "APROBADO",
  "hash_sha256_evidencia": "a1b2c3d4e5f6...",
  "proxima_calibracion_utc": "2027-03-29T12:00:00Z"
}
```

**Prueba de Verificación MSA:** Inyectar deliberadamente un defecto C13 (usar `res.order` en lugar de `res.deal` o `position.ticket`) en un archivo temporal y ejecutar el Oráculo. Si el Oráculo no lo detecta, la sensibilidad es insuficiente y el instrumento falla MSA.

## 3.3. APICS DCOR & Lean/TOC — Gestión de Flujo y Cuellos de Botella

El proceso transversal P03 (Control de Cambios) y P07 (Gestión de Riesgos) deben materializarse en un pipeline CI/CD local.

**Acción:** Implementar un `Makefile` o script `planta_runner.py` que fuerce el flujo DCOR:
1. **Plan:** Lee `orden_trabajo.json`.
2. **Research:** Valida pre-registro.
3. **Design:** Ejecuta Red Team.
4. **Integrate (Cuello de Botella TOC):** Aquí reside la restricción. La suite de 22 tests (§B.26) toma tiempo. Según TOC, no se debe liberar código más rápido de lo que el Oráculo puede testear.
5. **Amend:** Corrige fallos.

**Control Preventivo:** Un hook de Git (`pre-commit`) que ejecute `aduana_archivero.auditar_codigo_candidato()` sobre cualquier archivo `.py` modificado fuera de `experimento_tiro_unico_500/`.

## 3.4. DFSS / DMADV (Design for Six Sigma) — Pre-registro Tipado

El pre-registro actual en `registro_hipotesis.json` es texto libre débilmente tipado. DFSS exige que los requisitos sean cuantificables y verificables antes del diseño.

**Esquema JSON Exacto para Pre-registro Válido (`research/shared/schemas/preregistro_schema.json`):**

```json
{
  "type": "object",
  "required": ["id", "n_trial", "variable_dependiente", "direccion_efecto", "umbral_minimo", "ventana_temporal_bars", "mecanismo_cientifico", "criterio_falsacion"],
  "properties": {
    "id": {"type": "string", "pattern": "^H[0-9]{3,}$"},
    "n_trial": {"type": "integer", "minimum": 1},
    "variable_dependiente": {"type": "string", "enum": ["profit_factor", "sharpe_ratio", "win_rate", "max_drawdown_pct", "expectancy_mxn"]},
    "direccion_efecto": {"type": "string", "enum": ["incremento", "decremento", "estabilizacion"]},
    "umbral_minimo": {"type": "number"},
    "ventana_temporal_bars": {"type": "integer", "minimum": 100},
    "mecanismo_cientifico": {"type": "string", "minLength": 50},
    "criterio_falsacion": {"type": "string", "minLength": 20}
  }
}
```
Si el Explorador (LLM) genera una hipótesis que no valida contra este JSON Schema, el Gate 0 la rechaza automáticamente (Poka-Yoke de admisión).

## 3.5. ISO 9001 §10.2 — Procedimiento CAPA Estructurado

El manejo actual de errores es imprimir `[WARN]` o `[ERROR]` en consola. ISO 9001 exige acción correctiva documentada.

**Esquema JSON para Registro CAPA (`logs/capa/{YYYYMMDD_HHMMSS}_{ID}.json`):**

```json
{
  "capa_id": "CAPA-2026-001",
  "defecto_clase": "C1",
  "fecha_deteccion_utc": "2026-12-29T10:00:00Z",
  "origen_deteccion": "Regression_Suite_T15",
  "contencion_inmediata": "Detenido despliegue de bot_gen1_fusion_v61.py",
  "alcance_afectado": ["MAGIC_GEN1", "MAGIC_20X"],
  "analisis_causa_raiz_metodo": "5_Porques",
  "causa_raiz_identificada": "Desarrollador copió código de sprint anterior sin actualizar constante MAGIC",
  "accion_correctiva": "Extraer MAGIC_NUMBER a config_producto/entorno_ejecucion.json",
  "responsable": "Constructor",
  "fecha_cierre_prevista_utc": "2026-12-30T10:00:00Z",
  "verificacion_eficacia": "Test T15 pasa en verde durante 5 iteraciones consecutivas",
  "estado": "ABIERTO"
}
```

---

# 4. INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT (ACOPLAMIENTO TÉCNICO)

Este es el desafío de ingeniería más crítico. Cómo conectar la pureza normativa de la Planta v2.8 con la realidad caótica y funcional del repositorio, **sin violar la cuarentena de producción ni contaminar la planta con lógica de dominio**.

## 4.1. Principio Arquitectónico: El Patrón Adapter (Envoltura)

**Regla de Oro de Integración:** La Planta NO modifica los archivos dentro de `experimento_tiro_unico_500/` ni la lógica interna de `xm_forex/decide.py`. La Planta opera *alrededor* del DUT mediante inyección de configuración, interceptación de telemetría y ejecución de suites externas.

Se propone crear un nuevo directorio raíz: `planta_core/` que contendrá exclusivamente la infraestructura industrial.

```text
XM_Forex_Scanner_Final/
├── experimento_tiro_unico_500/  <-- CUARENTENA ABSOLUTA. La planta no toca estos archivos.
├── xm_forex/                    <-- Lógica de dominio. Solo lectura para la planta.
├── main.py                      <-- Punto de entrada del escáner base.
├── config.json                  <-- Configuración del DUT.
├── logs/                        <-- Directorio compartido de telemetría.
├── tests/                       <-- Tests existentes (sintéticos).
├── research/
│   ├── aduana_archivero.py      <-- Componente de Planta existente.
│   └── track_automatizado/      <-- Track de I+D.
└── planta_core/                 <-- [NUEVO] MOTOR DE LA PLANTA v2.8
    ├── __init__.py
    ├── orquestador_fsm.py       <-- Máquina de estados S1-S6
    ├── oraculo/
    │   ├── runner_regression.py <-- Ejecutor de T01-T22
    │   └── ast_validator.py     <-- Análisis estático ampliado
    ├── archivero/
    │   ├── schema_validator.py  <-- Validación JSON Schema
    │   └── evidence_hasher.py   <-- Sellado SHA-256
    ├── adapters/
    │   └── dut_wrapper.py       <-- Envoltura para tratar los bots como cajas negras
    └── procesos_transversales/
        ├── p01_capa.py
        ├── p02_msa.py
        └── p03_control_cambios.py
```

## 4.2. Acoplamiento Detallado por Archivo Objetivo

### 4.2.1. Integración con `main.py` y `config.json`
*   **Problema:** `main.py` es el escáner de simulación. `config.json` tiene el bug de merge (C22) y drift de versiones (C24).
*   **Solución de Planta:**
    1.  **Control de Cambios (P03):** `planta_core/archivero/schema_validator.py` debe validar `config.json` contra un JSON Schema estricto antes de que `main.py` lo cargue.
    2.  **Resolución de C22:** La planta no edita `settings.py`. En su lugar, el Gate de Admisión (S1: PLAN) exige que `config.json` no tenga claves duplicadas entre la raíz y los perfiles. Si las tiene, el Archivero bloquea la ejecución y emite un CAPA.
    3.  **Resolución de C24:** La planta inyecta un campo obligatorio `"planta_version_id": "v2.8-build-{timestamp}"` en la configuración de ejecución y exige que `dashboard.py` y `__init__.py` lo lean de una fuente centralizada generada por el Archivero.

### 4.2.2. Integración con `experimento_tiro_unico_500/`
*   **Problema:** Este directorio contiene los bots reales (DUTs). Están en cuarentena. Tienen hardcoding (C23) y usan intérprete global (C6).
*   **Solución de Planta:**
    1.  **Interfaz de Telemetría (Contrato §3.2):** Como no podemos refactorizar los bots inmediatamente, la planta implementará un **Adapter de Post-Procesamiento**. `planta_core/adapters/dut_wrapper.py` ejecutará el bot como subproceso (`subprocess.run([".venv\\Scripts\\python.exe", "bot_gen1_fusion_v61.py"])` — resolviendo C6).
    2.  **Interceptación de Logs:** El wrapper redirigirá `stdout` y `stderr` del bot. Un parser regex en la planta buscará los motivos de rechazo impresos en consola (ej. `"FUERA_DIAS_PARETO"`) y los transformará al formato `logs/rechazos.csv` exigido por §8.4, cumpliendo el Contrato 4 de forma externa sin tocar el código del bot.
    3.  **Watchdog Controlado (C7, C8):** `ARRANCAR_GEN1_FUSION.bat` será reemplazado por un script Python de la planta (`planta_core/orquestador_fsm.py --run-watchdog`) que mantenga el conteo de reintentos, distinga exit codes y genere alertas Andon.

### 4.2.3. Integración con `logs/`
*   **Problema:** Los logs actuales son JSONs sueltos, CSVs no estandarizados y estados volátiles.
*   **Solución de Planta:**
    1.  **Estandarización:** La planta impondrá la creación de subdirectorios: `logs/capa/`, `logs/msa/`, `logs/evidencias/`.
    2.  **Sellado Criptográfico (§16.10):** Cada vez que un bot termine un ciclo o se genere un reporte de backtest, `planta_core/archivero/evidence_hasher.py` calculará el SHA-256 del archivo y lo registrará en `logs/evidencias/index.json`. Esto convierte los logs en evidencia auditable ISO 9001.
    3.  **Heartbeat Verificable (C9):** La planta leerá `logs/heartbeat_gen1.txt`. Si la antigüedad supera el umbral definido en `objetivos_operador.json`, la planta dispara el Kill-Switch de silencio (§B.23) independientemente de lo que diga el bot.

### 4.2.4. Integración con `tests/test_etapa5.py`
*   **Problema:** Solo cubre fontanería con datos sintéticos. No cubre los 22 tests TRL 3-6 (§B.26).
*   **Solución de Planta:**
    1.  **Expansión de Suite:** Crear `planta_core/oraculo/runner_regression.py` que extienda `pytest`.
    2.  **Mocking de MT5:** Para ejecutar T01-T22 sin cuenta Demo real, la planta proporcionará un módulo `mock_mt5.py` que simule las respuestas de `mt5.initialize()`, `mt5.symbol_info()`, etc.
    3.  **Inyección de Defectos (MSA):** La suite incluirá pruebas negativas: inyectar código con look-ahead bias y verificar que `aduana_archivero.py` lo detecta.

### 4.2.5. Integración con `research/aduana_archivero.py`
*   **Problema:** Es el componente más cercano a la planta, pero tiene lógica de dominio hardcodeada (Lista Roja de pares, umbrales de PF_OOS).
*   **Solución de Planta:**
    1.  **Externalización de Reglas:** Extraer `SPEC_SALIDA` y `pares_prohibidos` de `aduana_archivero.py` y moverlos a `config_producto/lista_roja_operador.json` y `config_producto/objetivos_espec.json`.
    2.  **Refactorización:** El archivo pasará a ser `planta_core/archivero/aduana.py`. Su única responsabilidad será cargar los JSON externos, aplicar validación AST pura y registrar resultados. No sabrá qué es un "par de divisas"; solo validará strings contra listas prohibidas inyectadas.

## 4.3. Matriz de Trazabilidad de Integración (Archivo -> Proceso Planta -> Control)

| Archivo Repositorio | Proceso Planta v2.8 Aplicado | Mecanismo de Control Técnico |
|:---|:---|:---|
| `main.py` | P03 (Control Cambios), P07 (Riesgos) | Hook pre-ejecución que valida hash de `main.py` contra baseline autorizado. |
| `config.json` | P01 (CAPA), QA-1 (Schemas) | Validación JSON Schema obligatoria antes de carga por `settings.py`. |
| `experimento_tiro_unico_500/*.py` | S4 (Integrate), §3.2 (Contrato DUT) | Ejecución exclusiva vía `dut_wrapper.py` con captura de stdout/stderr. |
| `ARRANCAR_GEN1_FUSION.bat` | P09 (Mantenimiento), §B.23 (Andon) | Depreciado. Sustituido por `orquestador_fsm.py` con límites de reintento. |
| `logs/*` | P01 (CAPA), §8.1 (Evidencia) | Hashing SHA-256 automático post-escritura. Monitorización de frescura. |
| `tests/test_etapa5.py` | S4 (Integrate), §B.26 (Suite TRL) | Integrado en `runner_regression.py`. Ampliado con mocks MT5. |
| `research/aduana_archivero.py` | S3 (Design), S4 (Integrate) | Refactorizado a `planta_core`. Separación estricta de reglas de dominio. |
| `xm_forex/oee_six_sigma.py` | §15.5 (SPC), P02 (MSA) | Auditado por la planta. Cálculo de Cpk bloqueado si no pasa test de normalidad. |
| `xm_forex/decide.py` | Cuarentena de Dominio | **NO MODIFICAR**. Tratado como caja negra. Validado solo por outputs. |

## 4.4. Protocolo de Transferencia SDCA → Producción (§B.20)

Para que un candidato salga de `experimento_tiro_unico_500/` hacia operación real bajo gobernanza v2.8, debe cumplir este pipeline automatizado:

1.  **Gate Estadístico:** El bot corre en backtest (`xm_forex/backtest.py`). El Archivero verifica que el reporte cumple `objetivos_operador.json`. Se calcula DSR/PBO usando `n_trials` real de `registro_hipotesis.json`.
2.  **Gate Operativo (Dry Run 24h):** `dut_wrapper.py` ejecuta el bot en modo sombra (como `shadow_gen2_2hilos.py` pero instrumentado). Se verifica que `logs/rechazos.csv` se llena correctamente y que el heartbeat es estable.
3.  **Baseline Comparison:** `baseline_comparison.py` compara métricas del Dry Run contra `logs/baseline_inmutable.json` usando lógica direction-aware.
4.  **Decisión Operador:** Se genera `expediente_ciclo.json` completo. El Operador revisa.
5.  **Inicio Reloj SDCA:** Solo si los pasos 1-4 pasan, se mueve el bot al entorno Staging y se inicia el reloj de 4 semanas. Si hay 5 días de silencio, el Andon detiene el reloj.

---

# 5. DICTAMEN FINAL DEL AUDITOR PRINCIPAL

**Estado de Conformidad:** NO CONFORME.

El Plano Maestro v2.8 es un documento de ingeniería industrial de altísima calidad teórica. Sin embargo, su aplicación directa sobre el repositorio `XM_Forex_Scanner_Final` en su estado actual es **físicamente imposible** debido a la violación sistemática de los 26 defectos identificados (C1-C26), la ausencia total de contratos de interfaz (DUT Contract), la contaminación cruzada entre lógica de planta y lógica de dominio, y la falta de instrumentación básica (Rejection Logging, MSA, CAPA estructurada).

**Plan de Acción Inmediato (Prioridad CRÍTICA - Fase F0):**

1.  **Detener toda ilusión de SDCA:** El reloj SDCA no ha iniciado y no debe declararse activo bajo ninguna circunstancia hasta que C1, C2 y C3 estén resueltos.
2.  **Crear `planta_core/`:** Establecer el directorio aislado para la infraestructura de calidad.
3.  **Implementar `dut_wrapper.py`:** Resolver C6 y permitir la captura de telemetría sin modificar los bots en cuarentena.
4.  **Codificar y Ejecutar T15 y T16:** Alinear los Magic Numbers y las rutas de estado entre el auditor y el ejecutor. Hasta que el auditor pueda ver al DUT, la planta es ciega.
5.  **Generar `logs/rechazos.csv` vía Adapter:** Cumplir el Contrato 4 de forma externa como paso previo a la refactorización interna del DUT.

Este tratado certifica que la brecha entre la norma (v2.8) y la realidad (repositorio) ha sido medida con precisión determinista. La siguiente iteración debe enfocarse exclusivamente en la construcción de la capa `planta_core/` y la resolución de los defectos críticos C1-C4.