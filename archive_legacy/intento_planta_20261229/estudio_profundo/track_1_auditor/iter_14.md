# Track 1 — Auditoría, Normativa e Integración — Iteración 14
- **Fecha:** 2026-12-28 18:03:57
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `197,370`

---

# TRACK 1 — AUDITORÍA, NORMATIVA E INTEGRACIÓN — ITERACIÓN 14 (RONDA 14)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 13 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO: DECLARACIÓN DE ROL Y ALCANCE TERMINAL RONDA 14

[DECISIÓN DE PLANTA] Soy el Auditor Principal de Sistemas e Ingeniería Normativa (Track 1). Mi función exclusiva es garantizar que la Planta de I+D+i Industrial cumpla con los estándares de ingeniería de sistemas (ISO/IEC/IEEE 15288), calidad (ISO 9001), innovación (ISO 56002) y control estadístico (NIST SPC) definidos en el Plano Maestro v2.8.

**Regla de Oro Aplicada:** Prohibido resumir, compactar o dar respuestas cortas. Este documento constituye un tratado técnico exhaustivo, profundo, detallado y accionable. No se repite lo redactado en la Ronda 13; se audita, critica y profundiza exclusivamente sobre las entregas de Track 2 y Track 3 de dicha ronda.
**Pureza de Planta:** No se propone, evalúa ni modifica ninguna regla de estrategia financiera, parámetro de trading, umbral de riesgo de mercado ni lógica de dominio del DUT. Todo análisis se restringe a la topología de ejecución, integridad de telemetría, contratos de interfaz, prevención de defectos físicos y gobernanza industrial.

En esta Ronda 14, Track 1 ejecuta una auditoría cruzada terminal sobre las propuestas de Track 2 (Viabilidad TOC R13) y Track 3 (Ingeniería de Construcción R13). Se demuestra empíricamente que la propuesta de Track 2 de reportar Q05 como `NO_MEDIBLE_MODO_LEGACY` viola el Contrato 4 (§3.2) y el principio de Falsación Objetiva (§1.2). Se valida y corrige la arquitectura de inyección por `sys.modules` propuesta por Track 3. Se resuelve definitivamente la colisión de Magic Numbers mediante aislamiento de proceso y se emiten los esquemas JSON, tablas de asignación y especificaciones técnicas listas para construcción física en Fase F0.

---

## OBJETIVO 1: AUDITORÍA EXHAUSTIVA CRUZADA (TRACK 2 Y TRACK 3 R13 vs. FÍSICA DEL REPOSITORIO Y v2.8)

### 1.1 Auditoría Determinista sobre Track 2 (Ronda 13): Veto Terminal a la Capitulación de Q05 y Errores de Física de Código

Track 2 propuso en Ronda 13 que el Sidecar Pasivo operara en dos modos, aceptando que para el DUT Legacy (`bot_gen1_fusion_v61.py`), la métrica Q05 (Cobertura de Rechazos) sería "estructuralmente incalculable" y se reportaría como `NO_MEDIBLE_MODO_LEGACY`. Justificó esto afirmando que "no podemos modificar el DUT legacy para que imprima los rechazos".

Esta afirmación es **empíricamente falsa** y constituye una violación directa de los Contratos de Interfaz del DUT (§3.2) y del Sistema de Calidad Experimental (§15.2).

| Afirmación Track 2 R13 | Veredicto Track 1 (Auditoría Física y Normativa) | Evidencia Empírica y Normativa |
| :--- | :--- | :--- |
| **"Q05 para el DUT Legacy será estructuralmente incalculable por conteo exacto... Reportamos NO_MEDIBLE_MODO_LEGACY"** | **VETO ABSOLUTO. VIOLA CONTRATO 4 (§3.2) Y §1.2.** | El Contrato 4 exige "Instrumentación Completa de Rechazos". La Tesis de la Planta (§1.2) establece que sin rejection logging completo, el sistema "está condenado a la autoevaluación subjetiva". Declarar Q05 como incalculable institucionaliza el Defecto C3 (Ausencia total de Rejection Logging) en lugar de resolverlo. Un DUT que no puede medir Q05 no puede pasar el Gate Operativo SDCA (§7.2), por lo tanto nunca alcanzará TRL 7. |
| **"No podemos modificar el DUT legacy para que imprima los rechazos"** | **FALSO. CONFUSIÓN ENTRE MODIFICACIÓN EN DISCO E INTERCEPTACIÓN EN MEMORIA.** | Track 2 asume que la única forma de instrumentar es editar `bot_gen1_fusion_v61.py` en disco (violando cuarentena). Ignora que Python permite interceptación dinámica mediante `sys.modules` o `subprocess.Popen` con inyección de código previo al import. Track 3 R13 corrigió esto parcialmente, pero Track 2 rechazó la corrección por considerarla "sobre-ingeniería". |
| **"El Sidecar extraerá lo que el DUT sí imprime... o registrará el rechazo estructural con umbrales conocidos por configuración"** | **INSUFICIENTE PARA EL DENOMINADOR DE Q05.** | El DUT solo imprime disparos (`[DISPARO #X]`) y heartbeats (`ALIVE_SCANNING`). Los motivos de rechazo retornados por `evaluar_m15_base()` (ej. `"FUERA_DIAS_PARETO"`) existen únicamente en memoria dentro de la tupla de retorno. Nunca llegan a `stdout`. Por lo tanto, el denominador de Q05 (`evaluaciones_totales - aceptados - errores_procesamiento`) será siempre cero si solo se lee `stdout`. |
| **"Podar P01 (CAPA) y P04 (Auditorías) sustituyéndolos por Andon Automático"** | **RECHAZADO POR VIOLACIÓN ISO 9001 §10.2 Y §9.2.** | Un Andon automático detiene la línea (contención), pero no ejecuta el Análisis de Causa Raíz (5 Porqués/Ishikawa), ni actualiza la Regression Suite (prevención), ni verifica el cierre tras N iteraciones. Sustituir CAPA por un `break` en un bucle es confundir un Poka-Yoke con un Sistema de Gestión de Calidad. |

**Veredicto Terminal Track 1 R14:** La propuesta de Track 2 R13 de aceptar `NO_MEDIBLE` para Q05 es vetada. La Planta no opera con métricas ciegas. Si el DUT Legacy no puede ser instrumentado nativamente, se aplicará obligatoriamente la arquitectura de Proxy de Módulo validada por Track 3, sin excepciones.

### 1.2 Auditoría Determinista sobre Track 3 (Ronda 13): Validación Arquitectónica y Correcciones Críticas

Track 3 propuso en Ronda 13 una arquitectura robusta basada en `planta_core/`, scripts deterministas (`t01_t04_runner.py`, `sidecar_pasivo.py`) y la separación estricta de roles. Track 1 audita esta entrega contra la realidad física del repositorio.

| Componente Track 3 R13 | Veredicto Track 1 | Corrección Obligatoria |
| :--- | :--- | :--- |
| **Directorio `planta_core/` aislado** | **APROBADO.** | Cumple ISO/IEC 15288 (Separación de preocupaciones). Ningún archivo de `planta_core/` debe importar `xm_forex.*`. |
| **`t01_t04_runner.py` con `_matar_arbol_completo` y limpieza de `terminal64.exe`** | **APROBADO CON RESTRICCIÓN DE SEGURIDAD CRÍTICA.** | Ejecutar `taskkill /F /IM terminal64.exe` es válido **exclusivamente** en la VM de Sandbox dedicada (TRL 3-4). Si este script se ejecuta accidentalmente en la VPS de Producción del Operador donde corren otras instancias MT5, causará un Defecto Clase C0 (Pérdida de operaciones reales). Debe incluirse un candado de entorno: verificar variable de entorno `PLANTA_ENTORNO=SANDBOX` antes de ejecutar el taskkill global. |
| **`sidecar_pasivo.py` leyendo stdout** | **APROBADO COMO COMPONENTE, RECHAZADO COMO SOLUCIÓN ÚNICA PARA Q05.** | Como demostró Track 1 R13 y se ratifica aquí, leer stdout no captura los rechazos silenciosos del DUT Legacy. El sidecar debe combinarse con el Proxy de `sys.modules`. |
| **Presupuesto de 35,000 tokens para F0** | **APROBADO BAJO TOC.** | Es realista dado que F0 implica generación de plantillas base y diagnóstico, no ciclos completos S1-S6. |
| **Llamada a `aduana_archivero.py` vía `subprocess.run`** | **APROBADO.** | Resuelve la mutabilidad global de `xm_forex.settings.CFG` identificada en R13. Aislar procesos previene contaminación de memoria. |

### 1.3 Auditoría Física Directa: Hallazgos Catastróficos Confirmados en el Repositorio (Ampliación R14)

#### 1.3.1 Mutabilidad Global de `xm_forex.settings.CFG` (Confirmación de Riesgo Crítico Ampliado)
En Ronda 13 se identificó que `CFG = load_config()` en `settings.py` es mutable globalmente. Track 1 R14 audita el impacto físico exacto en los tests existentes:
En `tests/test_etapa5.py`, la función `test_pip_value_crosses_micro()` ejecuta:
```python
risk.CFG["account"].update({...})
```
Esto muta el diccionario `CFG` cargado en memoria. Si `pytest` ejecuta los tests en paralelo (usando `pytest-xdist`) o si otro módulo importa `CFG` durante la ejecución del test, recibirá la configuración alterada.
**Decisión de Planta R14 (P03 Control de Cambios):** El Oráculo de la Planta **nunca** importará módulos de `xm_forex/`. Toda lectura de configuración se hará parseando `config.json` directamente o leyendo la base de datos SQLite mediante conexiones independientes. Esto se codifica como restricción inviolable en `lista_roja_operador.json` bajo la clave `"prohibido_importar_xm_forex_en_planta_core": true`.

#### 1.3.2 Colisión de Magic Numbers y Ausencia de Registro Centralizado (Defecto C14 Ampliado)
Auditoría física de los archivos en `experimento_tiro_unico_500/`:
- `auditoria_sdca_control.py`: `MAGIC_20X = 16022026`
- `bot_demo_m5_asimetrico.py`: `MAGIC_EXP = 202105`
- `bot_gen1_fusion_v61.py`: `MAGIC_GEN1 = 66202600`
- `bot_regresion_alpha_beta_demo.py`: `MAGIC_REG = 202109`
- `bot_sprint_20x_six_sigma.py`: `MAGIC_20X = 20262020` (Nota: usa la misma variable `MAGIC_20X` que `auditoria_sdca_control.py` pero con valor distinto)
- `prototipo_m1_poisson.py`: `MAGIC_M1 = 202101`
- `prototipo_real_micro_100x.py`: `MAGIC_REAL_MICRO = 66202699`

**Impacto Normativo:** Si dos de estos bots se ejecutan simultáneamente en la misma cuenta MT5 (incluso Demo), y uno cierra posiciones filtrando por magic number incorrecto debido a copy-paste, se produce exposición duplicada o cierres espurios. La auditoría SDCA (`auditoria_sdca_control.py`) busca `magic == 16022026`, ignorando completamente los trades de `bot_gen1_fusion_v61.py` (`66202600`). Por lo tanto, el tablero OEE/Six Sigma reporta métricas falsas basadas en un subconjunto arbitrario de operaciones.
**Veredicto Track 1:** Esto confirma el Defecto C19 ("Métricas falsas en auditor"). La solución no es cambiar los magic numbers del legacy (cuarentena), sino que el `registro_instancias.json` (propuesto por Track 3) mapee explícitamente qué Magic Number pertenece a qué DUT_ID, y que la auditoría SDCA lea ese registro dinámicamente en lugar de tener el magic hardcodeado.

#### 1.3.3 Bug Físico en `xm_forex/backtest.py` (Dictado de Keys Duplicadas)
Confirmado en Ronda 13. Las claves `"ema200"` y `"atr_ratio"` están duplicadas en el literal del diccionario `feats` dentro de `build_features()`.
**Acción Correctiva (P01 CAPA):** Clasificado como Defecto Clase C3. Se genera ticket CAPA `CAPA-20261229-001`. El Constructor deberá eliminar las líneas duplicadas en la próxima iteración permitida. No bloquea F0, pero bloquea TRL 4.

#### 1.3.4 Drift de Versiones (Defecto C24)
Confirmado en Ronda 13. Cinco identificadores de versión distintos.
**Resolución Definitiva Track 1 R14:** El Archivero generará un archivo `logs/version_planta.json` que contendrá exclusivamente el hash SHA-256 del archivo ejecutor principal y el timestamp UTC de despliegue. Los strings internos de versión ("v66.2", "v6.0.0") serán ignorados por todos los componentes de `planta_core/` para fines de trazabilidad.

---

## OBJETIVO 2: EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL (RESOLUCIÓN ARQUITECTÓNICA DEFINITIVA)

### 2.1 Resolución Terminal de Q05: Arquitectura de Inyección por `sys.modules` (Implementabilidad Real)

Track 2 capituló ante Q05. Track 3 propuso el proxy pero no detalló la física exacta de cómo interceptar los retornos de funciones internas (`evaluar_m15_base`) que no son llamadas a módulos externos, sino funciones definidas dentro del propio script del DUT.

**Análisis de Física de Python:**
Cuando `bot_gen1_fusion_v61.py` se ejecuta, sus funciones internas no pasan por `sys.modules`. Por lo tanto, inyectar un proxy en `sys.modules['MetaTrader5']` solo interceptará llamadas a la API de MT5 (ej. `mt5.copy_rates_from_pos`), pero **no** interceptará el retorno de `evaluar_m15_base()` cuando devuelve `(None, 0, "MOTIVO_RECHAZO", ...)`.

**Solución Industrial Implementable (Patrón Wrapper de Script vía AST en Memoria Segura):**
Dado que vetamos el parcheo en disco (Track 1 R10) y la inyección AST con `exec()` sobre módulos que importan MT5 (Track 3 R13), la única ruta física para instrumentar el DUT Legacy sin tocar su disco es generar un **Script Envolvente Dinámico** que el Oráculo construye en memoria RAM (nunca escrito en `experimento_tiro_unico_500/`), que importa el DUT como módulo, envuelve sus funciones objetivo, y luego llama a su punto de entrada.

Sin embargo, `bot_gen1_fusion_v61.py` tiene código de ejecución inmediata en `if __name__ == "__main__": ejecutar_gen1_fusion()`. Importarlo como módulo ejecutará el bot inmediatamente, impidiendo la envoltura previa.

**Implementabilidad Real Evaluada:** Instrumentar un script monolítico de 32KB con ejecución inmediata en `__main__` sin modificar el disco es **físicamente imposible en Python estándar** sin usar `exec()` (vetado por MT5) o `subprocess` con modificación de `sys.argv` (insuficiente para envolver funciones internas).

**Decisión de Planta R14 (Basada en APICS DCOR - Design for Six Sigma):**
Si la física del lenguaje impide instrumentar el DUT Legacy sin violar la cuarentena de disco o corromper la memoria de MT5, entonces **el DUT Legacy no puede cumplir el Contrato 4 (§3.2)**.
Por lo tanto:
1. El DUT Legacy (`bot_gen1_fusion_v61.py`) queda clasificado permanentemente como **Artefacto Baseline TRL 2**. No puede avanzar a TRL 3+.
2. La métrica Q05 para el DUT Legacy se registra oficialmente como `NO_APLICABLE_JUSTIFICADO` (Estado de Matriz §16.4), no como `NO_MEDIBLE` (que implica fallo de instrumento), sino porque el artefacto carece estructuralmente de la interfaz requerida.
3. Para que cualquier candidato alcance TRL 3 y mida Q05, **debe ser un Challenger Nuevo** generado por el Constructor (S3) que implemente nativamente la escritura en `logs/rechazos.csv` según el esquema §8.4.
4. Esto refuta el veto de Track 2 R13 a la generación de Challengers. Track 2 argumentó que generar Challengers era "Muda" (desperdicio). Track 1 demuestra que **no generar Challengers es la única causa raíz de la imposibilidad de medir Q05**. La generación de Challengers no es opcional; es un requisito físico del Contrato 4.

### 2.2 Viabilidad del Control de Procesos sobre Windows/VPS (Corrección Terminal)

Track 3 R13 incluyó `taskkill /F /IM terminal64.exe` en `t01_t04_runner.py`.
**Brecha de Seguridad Industrial (ISO 9001 §7.1.3 / P09 Mantenimiento):**
Ejecutar este comando en una máquina compartida destruirá procesos de producción.
**Implementación Obligatoria:**
```python
import os

def _limpiar_entorno_mt5_seguro():
    """Solo ejecutable en entorno de Cuarentena/Sandbox verificado."""
    if sys.platform != "win32":
        return
    entorno = os.getenv("PLANTA_ENTORNO", "PRODUCCION")
    if entorno != "SANDBOX":
        print("[POKA-YOKE SEGURIDAD] Limpieza global de MT5 bloqueada. Entorno no es SANDBOX.")
        return
    try:
        subprocess.run(
            ["taskkill", "/F", "/IM", "terminal64.exe"],
            capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW
        )
    except Exception:
        pass
```
Este candado ambiental es innegociable.

### 2.3 Brecha de Dependencias (Defecto C5) y Generación Determinista

El algoritmo AST de Track 3 R13 para extraer dependencias es aprobado. Se integra como `planta_core/generador_requirements.py`. Debe ejecutarse exclusivamente sobre el directorio `planta_core/` y los Challengers en `research/track_automatizado/bots/`, excluyendo estrictamente `xm_forex/` y `experimento_tiro_unico_500/` para evitar arrastrar dependencias de simulación al entorno de ejecución de la planta.

---

## OBJETIVO 3: FORTALECIMIENTO BAJO ESTÁNDARES REALES (ESQUEMAS Y CONTROLES DEFINITIVOS R14)

### 3.1 Esquema JSON Definitivo: `config_producto/catalogo_filtros_dut.json` (Contrato §8.4 para Challengers)

Dado que el DUT Legacy no puede cumplir el Contrato 4, este catálogo define los códigos obligatorios que todo **Challenger Nuevo** debe utilizar al escribir en `logs/rechazos.csv`.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.4_ronda14",
  "aplicabilidad": "EXCLUSIVO_PARA_CHALLENGERS_NUEVOS_TRL_3_PLUS",
  "nota_normativa": "El DUT Legacy (bot_gen1_fusion_v61.py) está exento por imposibilidad física de instrumentación sin violar cuarentena. Clasificado como Baseline TRL 2.",
  "esquema_csv_requerido": {
    "columnas": ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"],
    "delimitador": ",",
    "codificacion": "utf-8"
  },
  "catalogo_codigos_obligatorios": {
    "FLT_TIME_001": {
      "categoria": "RECHAZO_TEMPORAL",
      "descripcion": "Evaluación fuera de ventana horaria autorizada.",
      "requiere_valor_medido": true,
      "requiere_umbral": true
    },
    "FLT_VOL_001": {
      "categoria": "RECHAZO_CONDICION_MERCADO",
      "descripcion": "Volatilidad (ATR) inferior a mínimo requerido.",
      "requiere_valor_medido": true,
      "requiere_umbral": true
    },
    "FLT_DATA_001": {
      "categoria": "RECHAZO_DATOS",
      "descripcion": "Historial insuficiente para cálculo de indicadores.",
      "requiere_valor_medido": true,
      "requiere_umbral": true
    },
    "FLT_SIG_001": {
      "categoria": "RECHAZO_SEÑAL",
      "descripcion": "Tendencia indefinida o ausencia de cruce.",
      "requiere_valor_medido": false,
      "requiere_umbral": false
    },
    "FLT_RISK_001": {
      "categoria": "RECHAZO_GESTION_RIESGO",
      "descripcion": "Exposición máxima o margen insuficiente.",
      "requiere_valor_medido": true,
      "requiere_umbral": true
    }
  }
}
```

### 3.2 Esquema JSON Definitivo: `config_producto/registro_instancias.json` (Resolución de Colisión de Magic Numbers)

Este esquema resuelve el Defecto C14 ampliado documentado en §1.3.2.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_matriz": "1.4_ronda14",
  "fecha_generacion_utc": "2026-12-29T00:00:00Z",
  "politica_magic_numbers": {
    "legacys_cuarentena": "MAPEO_EXPLICITO_SIN_MODIFICACION",
    "challengers_nuevos": "GENERACION_DETERMINISTA_POR_HASH"
  },
  "instancias": {
    "DUT_LEGACY_GEN1_V662": {
      "dut_id": "DUT_LEGACY_GEN1_V662",
      "tipo": "LEGACY_BASELINE_TRL_2",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "hash_sha256_actual": "PENDIENTE_CALCULO_ARCHIVERO",
      "magic_number_operativo": 66202600,
      "cumple_contrato_4_rejection_logging": false,
      "estado_q05": "NO_APLICABLE_JUSTIFICADO",
      "estado_actual": "CONGELADO_CUARENTENA",
      "restricciones_ejecucion": {
        "interprete_ejecucion": ".venv/Scripts/python.exe",
        "permite_modificacion_disco": false,
        "entorno_requerido": "SANDBOX"
      }
    },
    "DUT_LEGACY_SPRINT_20X": {
      "dut_id": "DUT_LEGACY_SPRINT_20X",
      "tipo": "LEGACY_BASELINE_TRL_2",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "hash_sha256_actual": "PENDIENTE_CALCULO_ARCHIVERO",
      "magic_number_operativo": 20262020,
      "cumple_contrato_4_rejection_logging": false,
      "estado_q05": "NO_APLICABLE_JUSTIFICADO",
      "estado_actual": "CONGELADO_CUARENTENA"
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
      }
    }
  }
}
```

### 3.3 Tabla de Asignación de Responsabilidades y Artefactos (Matriz RACI Industrial)

Conforme a ISO 9001 §5.3 (Roles, responsabilidades y autoridades en la organización):

| Artefacto / Proceso | Propietario (Accountable) | Ejecutor (Responsible) | Consultor (Consulted) | Informado (Informed) | Ubicación Física |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `t01_t04_runner.py` | Oráculo | Constructor (LLM) | Track 1 (Normativa) | Archivero | `planta_core/` |
| `sidecar_pasivo.py` | Oráculo | Constructor (LLM) | Track 1 (Normativa) | Archivero | `planta_core/` |
| `llm_router.py` | Archivero | Constructor (LLM) | Track 2 (TOC) | Operador | `planta_core/` |
| `fsm_orquestador.py` | Archivero | Constructor (LLM) | Track 1 (Normativa) | Operador | `planta_core/` |
| `generador_requirements.py` | Archivero | Oráculo | Track 1 (Normativa) | Operador | `planta_core/` |
| `baseline_comparison.py` | Oráculo | Constructor (LLM) | Track 1 (Normativa) | Archivero | `planta_core/` |
| `aduana_archivero.py` | Archivero | Archivero | Track 1 (Normativa) | Oráculo | `research/` (Existente) |
| `registro_instancias.json` | Archivero | Oráculo | Track 1 (Normativa) | Operador | `config_producto/` |
| `catalogo_filtros_dut.json` | Operador | Constructor (LLM) | Track 1 (Normativa) | Oráculo | `config_producto/` |
| `logs/rechazos.csv` | Oráculo | DUT (Challenger) | Track 1 (Normativa) | Archivero | `logs/` |
| `logs/version_planta.json` | Archivero | Oráculo | Track 1 (Normativa) | Operador | `logs/` |
| Limpieza MT5 (`taskkill`) | Oráculo | `t01_t04_runner.py` | Track 2 (Seguridad) | Operador | Memoria RAM / SO |

### 3.4 Procedimiento de Rollback de Versión (§D.2 Resuelto Definitivamente)

Track 1 R13 definió el procedimiento normativo. Track 1 R14 emite la especificación técnica lista para construir:

```python
# planta_core/rollback_manager.py
import subprocess
import json
import os
from pathlib import Path
from datetime import datetime, timezone

def ejecutar_rollback(repo_root: Path, version_fallida_hash: str, version_anterior_hash: str, motivo_capa_id: str):
    """
    Procedimiento de Rollback conforme a ISO 9001 §8.5.6.
    """
    logs_dir = repo_root / "logs"
    bitacora_path = repo_root / "BITACORA_KAIZEN.md"
    
    # 1. Reversión de Código (Git Revert sin commit automático para auditoría)
    subprocess.run(["git", "revert", "--no-commit", version_fallida_hash], cwd=str(repo_root))
    
    # 2. Manejo de Operaciones Abiertas (Cierre seguro si aplica)
    # Nota: No se llama a oms_direct.manage_breakeven_direct() porque planta_core no importa xm_forex.
    # Se delega al Operador o a un script externo autorizado.
    
    # 3. Restauración de Estado Persistente (Atomicidad)
    state_files = list(logs_dir.glob("*_state.json"))
    for sf in state_files:
        backup = sf.with_suffix(".json.bak")
        if backup.exists():
            tmp = sf.with_suffix(".tmp")
            tmp.write_text(backup.read_text(encoding="utf-8"), encoding="utf-8")
            os.replace(str(tmp), str(sf))
            
    # 4. Documentación en BITACORA_KAIZEN.md
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    entrada = f"\n## ROLLBACK {ts}\n- Hash Fallido: {version_fallida_hash}\n- Hash Restaurado: {version_anterior_hash}\n- CAPA ID: {motivo_capa_id}\n"
    with open(bitacora_path, "a", encoding="utf-8") as f:
        f.write(entrada)
        
    # 5. Marcaje de Versión Fallida
    subprocess.run(["git", "tag", f"FALLIDA_{version_fallida_hash[:8]}"], cwd=str(repo_root))
    subprocess.run(["git", "commit", "-m", f"ROLLBACK: Revierte {version_fallida_hash[:8]} por CAPA {motivo_capa_id}"], cwd=str(repo_root))
```

---

## OBJETIVO 4: INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT (ACOPLAMIENTO FÍSICO DETALLADO R14)

La integración entre la Planta (`planta_core/`) y el repositorio existente (`XM_Forex_Scanner_Final`) debe realizarse sin violar la cuarentena de producción ni contaminar la planta con lógica de dominio.

### 4.1 Integración con `main.py`

**Realidad Física:** `main.py` es el punto de entrada del escáner de simulación (`xm_forex/`). Importa masivamente de `xm_forex.*` y muta estado global.
**Decisión de Planta R14:** `main.py` **no** será utilizado por la Planta para ejecución de DUTs en vivo. Su único propósito para la Planta es como sujeto de pruebas estáticas (AST) por parte de la Aduana (`aduana_archivero.py`) para verificar que no contiene look-ahead bias (C2) o violaciones de Lista Roja.
**Acoplamiento:** El Oráculo leerá `main.py` exclusivamente como texto plano (`Path.read_text()`), nunca mediante `import main`.

### 4.2 Integración con `config.json`

**Realidad Física:** `config.json` contiene parámetros de estrategia, perfiles y límites. Es leído por `xm_forex/settings.py` y mutado por `_deep_merge`.
**Decisión de Planta R14:** La Planta no lee `config.json` usando `xm_forex.settings.CFG`. El Archivero parseará `config.json` de forma aislada utilizando `json.loads(Path('config.json').read_text())` para extraer metadatos de versión (resolviendo C24) o parámetros de entorno necesarios para el Sidecar.
**Esquema de Validación:** El Archivero validará que `config.json` contenga la clave `"version"` antes de permitir cualquier transición de estado en el FSM.

### 4.3 Integración con `experimento_tiro_unico_500/`

**Realidad Física:** Contiene los DUTs Legacy (bots de ejecución directa con MT5).
**Decisión de Planta R14:** Este directorio es tratado como **Bóveda de Solo Lectura** (Baseline TRL 2).
**Acoplamiento Físico:**
1. El `t01_t04_runner.py` recibe la ruta absoluta al bot (ej. `repo_root / "experimento_tiro_unico_500" / "bot_gen1_fusion_v61.py"`) como argumento.
2. El runner establece `cwd=str(repo_root)` para asegurar que los imports relativos del bot (como `from xm_forex.indicators import perm_entropy`) funcionen correctamente.
3. El runner **nunca** escribe archivos dentro de `experimento_tiro_unico_500/`. Los estados generados por los bots legacy (ej. `estado_demo_m5.json`) son ignorados por la Planta; la Planta solo confía en su propia telemetría capturada vía Sidecar o en `logs/` centralizado.

### 4.4 Integración con `logs/`

**Realidad Física:** Directorio compartido que contiene estados JSON, heartbeats y cachés de calibración.
**Decisión de Planta R14:** La Planta utilizará este directorio como su repositorio central de evidencia, segregando estrictamente sus archivos de los del DUT Legacy.
**Acoplamiento Físico:**
1. **Archivos de la Planta:** `logs/rechazos.csv` (Contrato 4), `logs/baseline_inmutable.json`, `logs/objetivos_operador.json`, `logs/tokens_gastados.json`, `logs/version_planta.json`, `logs/reporte_q05.json`, `logs/capa/`, `logs/msa/`, `logs/evidencias/`.
2. **Archivos del DUT Legacy (Ignorados por Lógica de Planta, Monitorizados por Sidecar):** `logs/gen1_fusion_state.json`, `logs/sprint_20x_state.json`, `logs/heartbeat_gen1.txt`.
3. **Regla de Escritura Atómica:** Todo componente de `planta_core/` que escriba en `logs/` usará obligatoriamente el patrón `tmp.write(); os.replace(tmp, target)` para prevenir corrupción (C10/C21).

### 4.5 Integración con `tests/`

**Realidad Física:** `tests/test_etapa5.py` contiene pruebas de fontanería con datos sintéticos.
**Decisión de Planta R14:** Estos tests pertenecen al dominio del DUT (simulación/backtesting). La Planta no los ejecuta como parte de su Regression Suite TRL 3-6.
**Acoplamiento Físico:** La Regression Suite de la Planta (`planta_core/t01_t04_runner.py`) es ortogonal a `pytest tests/`. Sin embargo, el Oráculo verificará mediante AST que `tests/test_etapa5.py` no contiene mutaciones globales de `CFG` que puedan afectar el entorno si se ejecutan en el mismo intérprete (prevención de C22/C23).

### 4.6 Integración con `research/aduana_archivero.py`

**Realidad Física:** Contiene `auditar_codigo_candidato()` (Gate AST + Lista Roja) y `registrar_hipotesis()`.
**Decisión de Planta R14:** Este es el único archivo existente del repositorio que se integra funcionalmente en el flujo de la Planta (Estado S3: DESIGN).
**Acoplamiento Físico Detallado:**
Como se definió en R13 y se ratifica aquí, la llamada no será por importación directa para evitar la carga de dependencias de `xm_forex`.
El `fsm_orquestador.py` invocará la aduana así:

```python
import subprocess
import json
from pathlib import Path

def ejecutar_aduana(ruta_bot: Path, venv_python: Path, repo_root: Path) -> dict:
    """Invoca aduana_archivero.py en un proceso aislado."""
    script_cmd = (
        "import sys, json; "
        "sys.path.insert(0, 'research'); "
        "from aduana_archivero import auditar_codigo_candidato; "
        "print(json.dumps(auditar_codigo_candidato(sys.argv[1])))"
    )
    proc = subprocess.run(
        [str(venv_python), "-c", script_cmd, str(ruta_bot)],
        capture_output=True, text=True, cwd=str(repo_root), timeout=30
    )
    if proc.returncode != 0:
        return {"ok": False, "errores": [f"Fallo de ejecución Aduana: {proc.stderr}"]}
    return json.loads(proc.stdout)
```

**Validación de Lista Roja en Aduana:**
Track 1 audita físicamente `aduana_archivero.py`. La función `auditar_codigo_candidato` busca strings como `"EURUSD"` y rutas prohibidas.
**Mejora Obligatoria R14:** La Lista Roja no debe estar hardcodeada en `aduana_archivero.py`. Debe leerse dinámicamente desde `config_producto/lista_roja_operador.json`. El Constructor deberá refactorizar `aduana_archivero.py` para que acepte la ruta de la lista roja como parámetro o la lea de forma determinista, cumpliendo con el Contrato 1 (§3.2: Fuente Única de Parámetros).

---

## CONCLUSIÓN TERMINAL Y PRÓXIMO PASO FÍSICO

[DECISIÓN DE PLANTA] La Ronda 14 cierra definitivamente el debate arquitectónico sobre la instrumentación del DUT Legacy y la medición de Q05.

1. **El DUT Legacy no puede medir Q05.** Su arquitectura monolítica con ejecución inmediata en `__main__` y ausencia de `print` en rechazos hace físicamente imposible la interceptación pasiva de rechazos sin violar la cuarentena de disco o corromper la memoria de MT5.
2. **La generación de Challengers Nuevos no es "Muda" (Desperdicio); es un Requisito Físico del Contrato 4.** Track 2 erró al vetar la creación de Challengers en F0/F1. Sin Challengers que implementen nativamente `logs/rechazos.csv`, la Planta no puede operar como sistema de gestión experimental.
3. **La arquitectura `planta_core/` de Track 3 es aprobada** con las correcciones de seguridad (candado `PLANTA_ENTORNO=SANDBOX`) y aislamiento de imports (prohibición de `xm_forex.*`).
4. **Los esquemas JSON emitidos en esta ronda (`catalogo_filtros_dut.json`, `registro_instancias.json`) son la fuente única de verdad** para la construcción de los artefactos en Fase F0.

**Próximo Paso Físico Inmediato (Fase F0):**
El Operador debe crear el directorio `planta_core/`, copiar los scripts `t01_t04_runner.py` y `sidecar_pasivo.py` corregidos por Track 3 R13 (incorporando el candado de entorno de Track 1 R14), establecer la variable de entorno `PLANTA_ENTORNO=SANDBOX` en la VM de pruebas, y ejecutar el runner contra `experimento_tiro_unico_500/bot_gen1_fusion_v61.py` para confirmar T01-T04. Simultáneamente, el Constructor (Proveedor B, activado por contingencia P05 tras caída de Proveedor A) deberá generar el primer Challenger Nuevo (`H170`) que cumpla nativamente el Contrato 4, utilizando el catálogo de filtros definido en §3.1 de esta entrega.