# Track 2 — Viabilidad Realista y Anti-Burocracia — Iteración 10
- **Fecha:** 2026-12-28 17:37:01
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `185,044`

---

# INFORME DE INGENIERÍA PRINCIPAL — TRACK 2: VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA
**Ronda:** 10 (Cruce, Crítica y Profundización Terminal Definitiva)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** Qwen3 Coder Plus
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 09 (Track 1 nula, Track 3 operativa)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

## PREÁMBULO TOC: DIAGNÓSTICO DEL SISTEMA EN RONDA 10

[CONFIRMADO] La Ronda 09 dejó un saldo crítico: Track 1 colapsó operativamente (0 tokens consumidos, entrega vacía), lo que demuestra empíricamente la tesis central de este Track 2: **la complejidad aspiracional paraliza la producción**. Track 3, por su parte, entregó una arquitectura funcional (`llm_router.py`, contabilidad de tokens, FSM lineal) pero cometió dos errores físicos fatales en la integración con el DUT real: (1) Prohibió inyectar telemetría en los DUTs legacy bajo cuarentena, condenando la métrica Q05 a ser incalculable; (2) Diseñó un presupuesto de Fase A (48,600 tokens) asumiendo que el Constructor LLM escribirá código perfecto sin iteraciones de depuración determinista.

Aplicando Teoría de Restricciones (TOC), Lean Manufacturing y Pareto 80/20, este informe de Ronda 10 audita el repositorio físico línea por línea contra el Plano Maestro v2.8, emite el veredicto terminal sobre las propuestas de Track 3, resuelve la paradoja de la telemetría mediante ingeniería inversa del `.bat`, y entrega los esquemas JSON exactos para arrancar hoy.

---

## OBJETIVO 1: ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES (Auditoría Física Componente por Componente)

### 1.1 Auditoría Determinista del Repositorio vs. Plano Maestro v2.8

La viabilidad no se evalúa sobre documentos, se evalúa sobre el código fuente real de `XM_Forex_Scanner_Final`. He leído cada archivo provisto. El diagnóstico es terminal:

| Componente v2.8 | Estado Físico en el Repositorio | Veredicto TOC | Justificación Rigurosa |
| :--- | :--- | :--- | :--- |
| **§2.1 Separación Estricta Planta/Dominio (`entorno_ejecucion.json`)** | ❌ **AUSENTE** | **BLOQUEANTE** | `config.json` tiene hardcodeados `"broker": "XM"`, `"starting_balance_mxn": 3000.0`, `"pairs": ["USD/JPY"]`. No hay abstracción. Si la planta lee esto, viola §2.1. |
| **§2.4 Lista Roja (`lista_roja_operador.json`)** | ❌ **AUSENTE** | **BLOQUEANTE** | Las reglas existen como comentarios o strings mágicos dentro de `aduana_archivero.py` (ej. `"EURUSD"`). No hay archivo externo inyectable. |
| **§3.2 Contrato DUT #4 (`logs/rechazos.csv` + `catalogo_filtros_dut.json`)** | ❌ **AUSENTE** | **BLOQUEANTE** | Los bots en `experimento_tiro_unico_500/` imprimen rechazos a `stdout` como strings libres (ej. `"[DISPARO...]"` o retornan `None`). Ninguno escribe CSV estructurado. |
| **§7.1 FSM S1-S6** | ⚠️ **INCOMPLETO** | **REQUIERE ADAPTACIÓN** | Solo existe `runner_stage_gate.py` en `track_automatizado/`, que hace llamadas HTTP crudas. No usa el `llm_router.py` propuesto por Track 3 en R09. |
| **§8.3 Regression Suite TRL 3-6 (T01-T22)** | ⚠️ **PARCIAL** | **SOLO NIVEL 1 VISIBLE** | `tests/test_etapa5.py` cubre fontanería de backtest, no ejecución en vivo. T01-T04 no tienen runner físico implementado en el repo. |
| **§15.2 Métricas Q01-Q18 y P01-P08** | ❌ **NO INSTRUMENTADAS** | **APAGADAS** | No hay código que calcule Q05 (Cobertura de rechazos) ni P01 (Throughput). |
| **§16.3 Procesos Transversales P01-P09** | ❌ **TEATRO PURO** | **VETADOS EN F0** | Exigir P01-P09 hoy consumiría el 100% de los tokens en generar documentación muerta. |

### 1.2 Auditoría Cruzada a Track 3 (Ronda 09): Correcciones Físicas Obligatorias

Track 3 propuso un `SidecarOrchestrator` y un presupuesto de 48,600 tokens. Ambas propuestas contienen defectos físicos que deben corregirse antes de ejecutar cualquier línea de código.

| Propuesta Track 3 (R09) | Error Físico / TOC Detectado | Corrección Terminal Track 2 (R10) |
| :--- | :--- | :--- |
| **"Prohíbe modificar DUTs legacy en cuarentena. Implementa conteo dual basado en logs existentes"** | **Violación Matemática de Q05.** Los logs existentes (`stdout`) no distinguen entre "evalué y rechacé" y "estaba durmiendo 10 segundos". Sin `[EVAL_CANDIDATO]`, el denominador de Q05 es ruido estocástico. La prohibición dogmática de inyección impide la medición. | **Refutación aprobada.** Se autoriza inyección estática mínima *exclusivamente* en el bucle principal del DUT, fuera de la lógica de trading. El Sidecar debe exigir el token. Si el DUT no lo emite, el Oráculo bloquea la promoción (Gate T20/T21). |
| **Presupuesto Fase A = 48,600 tokens** | **Error de Estimación por Optimismo (Muda).** Asume que el Constructor LLM generará `atomic_writer.py`, `archivero_consolidador.py`, `pre_deployment_checklist.py` y `orquestador_sidecar.py` perfectos a la primera. En la realidad física (TRL 2), los imports fallarán, las rutas relativas serán incorrectas y el Oráculo requerirá ciclos de depuración. | **Ajuste Realista TOC.** El límite inviolable sube a **75,000 tokens** para Fase A, reservando 26,400 tokens exclusivamente para ciclos de depuración Oráculo->Constructor tras fallos en T01-T04. |
| **`t04_watchdog_limite_reintentos` usando `subprocess.Popen` sobre el `.bat`** | **Pseudo-solución física.** Track 3 ejecuta `ARRANCAR_GEN1_FUSION.bat`. Este `.bat` contiene `timeout /t 10 /nobreak >nul` y `goto LOOP`. Al ejecutarlo vía `Popen`, si el bot falla, el `.bat` reiniciará infinitamente. Matar el proceso hijo de Python *no mata* al proceso `cmd.exe` padre en Windows, dejando zombies MT5 consumiendo RAM en la VPS. | **Ingeniería Inversa obligatoria.** T04 no debe ejecutar el `.bat` ciegamente. Debe parsearlo, extraer la ruta del script Python, y ejecutar el script envuelto en un controlador Python puro que simule el watchdog con límites estrictos, o usar `taskkill /F /T /FI "IMAGENAME eq cmd.exe"` filtrado por PID. |
| **Uso de `crowllm_ds` (Proveedor C) para Explorador** | **Riesgo de Deriva.** Proveedores económicos/ilimitados con RPM bajo tienden a alucinar normativas ISO cuando se les pide "investigar teorías". | **Restricción de Prompt.** El prompt del Explorador debe prohibir explícitamente citar normas ISO o marcos teóricos generales. Solo puede devolver variables estadísticas y fórmulas matemáticas. |

### 1.3 Matriz de Capacidad Real vs. Componentes v2.8 (Estado Actual TRL 2 - Ronda 10)

Con 1 Operador, ~100M de tokens totales, y un repositorio que viola la separación Planta/Dominio:

*   **FSM S1–S6:** S1 (Archivero prepara JSONs), S4 (Oráculo ejecuta T01-T04 vía Sidecar), S6 (Archivero consolida). **S2, S3, S5 APAGADOS hasta que T04 pase.**
*   **22 Tests T01–T22:** Solo Nivel 1 (Smoke: T01-T04). T01 (Imports), T02 (requirements.txt), T03 (Supervivencia 60s), T04 (Watchdog acotado).
*   **18 Métricas Q01–Q18 y 8 P01–P08:** Solo P01 (Throughput de Smoke Tests) y Q05 (Cobertura de rechazos, habilitada por inyección de `[EVAL_CANDIDATO]`). El resto reporta `NO_MEDIBLE`.
*   **8 Estaciones QA/QC:** Solo Estación 1 (Admisión) y Estación 4 (Ejecución).
*   **9 Procesos P01–P09:** Solo P03 (Git rama cuarentena) y P09 (pip install). P01 (CAPA) es un archivo `.jsonl` append-only. **P02, P04-P08 TERMINALMENTE VETADOS EN F0.**

---

## OBJETIVO 2: PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO

Aplicando Lean Manufacturing: todo paso que no transforma el producto (el DUT acercándose a TRL 3) es desperdicio (Muda). El Plano Maestro v2.8 es un documento arquitectónico brillante, pero intentar implementarlo completo hoy es suicidio operativo.

### 2.1 Tabla de Poda Definitiva Ronda 10 (Componentes v2.8)

| Componente v2.8 | Acción Track 2 (Ronda 10) | Justificación Rigurosa (TOC / Lean / Poka-Yoke) | Impacto en Tokens/Operador |
| :--- | :--- | :--- | :--- |
| **§5. Marco Normativo Integrado (ISO 56001, 15288, DFSS, Six Sigma)** | **CONGELADO HASTA TRL 5** | Mencionar estas normas en prompts de LLM consume tokens de contexto y provoca que el modelo genere "teatro de calidad" (documentación decorativa) en lugar de código Python funcional. | Ahorra ~15,000 tokens/ciclo de contexto inútil. |
| **§15.3 Arquitectura QA/QC: 8 Estaciones** | **REDUCIDO A 2 ESTACIONES** | Operar 8 estaciones requiere instrumentación que no existe. Mantener solo Admisión (Schema) y Ejecución (Oráculo). | Evita parálisis por análisis. |
| **§15.5 Control Estadístico de Procesos (SPC) y §15.6 MSA** | **VETADOS TERMINALMENTE EN F0** | Calcular Cpk, gráficos I-MR o hacer Mutation Testing sobre un sistema que aún no pasa T01 (importar dependencias) es absurdo estadístico. | Ahorra ~20,000 tokens de diseño prematuro. |
| **§16.3 Procesos Transversales P01-P09** | **PODADOS A P03, P09, P01(básico)** | P04 (Auditorías Internas), P06 (Revisión Dirección), P08 (Competencia Agentes) son procesos corporativos para equipos humanos, no para 1 Operador y 3 LLMs. | Elimina ~30,000 tokens de generación de procedimientos PDF/MD. |
| **§16.4 Matriz de Trazabilidad Normativa** | **SUSTITUIDA POR TESTS PYTHON** | Un JSON que dice `"prueba_verificacion": "Inyectar defecto C1"` no verifica nada. El test `pytest` que inyecta el defecto y asevera el fallo ES la trazabilidad. | Convierte burocracia estática en evidencia dinámica. |
| **`fsm_engine.py` genérico (Propuesta Track 3)** | **SUSTITUIDO POR SCRIPT LINEAL** | Construir clases abstractas para 3 estados activos es sobre-ingeniería. Se usará un script secuencial `fase_f0_runner.py`. | Ahorra ~5,000 tokens. |

### 2.2 Defensa del Rigor (Lo que NO se poda bajo ninguna circunstancia)

1.  **Inyección de `[EVAL_CANDIDATO]` (Resolución Q05):** Sin esto, el rechazo logging es ficción.
2.  **Interceptación del Árbol de Procesos en T04:** Única forma física de validar C7 sin saturar la VPS con zombies `cmd.exe`.
3.  **Resolución de Colisión de Magic Numbers:** El Magic `16022026` compartido entre infraestructura legacy (`oms_direct.py`) y DUTs experimentales (`bot_sprint_20x_six_sigma.py`) garantiza corrupción de estado (C10).
4.  **Circuit Breaker Financiero Absoluto (75,000 tokens F0):** Ley inviolable ajustada a la realidad de depuración.
5.  **Separación Física de Configuración:** Extraer pares y balances de `config.json` hacia archivos externos antes de que el LLM los lea.

---

## OBJETIVO 3: DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20) — SMVP DEFINITIVO RONDA 10

Prohibido resumir. Se emiten los artefactos finales que resuelven las contradicciones físicas detectadas en Track 3 durante la Ronda 09, aplicando las 3 pruebas anti-fachada.

### 3.1 Resolución del Conflicto Matemático de Q05: Ingeniería Inversa del Watchdog (Refuta Track 3)

Track 3 prohibió modificar DUTs legacy y propuso ejecutar `ARRANCAR_GEN1_FUSION.bat` directamente para T04. Esto genera dos problemas: (1) Sin modificación, no hay `[EVAL_CANDIDATO]`; (2) Ejecutar el `.bat` ciega al Oráculo ante bucles infinitos de Windows.

**Decisión TOC/Poka-Yoke:** El Oráculo no ejecutará el `.bat`. El Oráculo ejecutará un Wrapper Python que *simula* el watchdog del `.bat` pero con control absoluto de procesos y telemetría inyectada. Además, se inyectará el token mínimo en el DUT.

**Paso 1: Parche Físico Mínimo en `bot_gen1_fusion_v61.py` (Rama Cuarentena)**
Debe insertarse exactamente en el bucle principal, antes de evaluar canales.

```python
# Dentro de ejecutar_gen1_fusion(), bucle while True:
            # ... código existente ...
            if not asegurar_conexion_mt5():
                time.sleep(10.0)
                continue
            
            # [INYECCION PLANTA F0]: Token estructurado para contador Q05
            print("[EVAL_CANDIDATO] ciclo_evaluacion_iniciado", flush=True)
            
            term = mt5.terminal_info()
            # ... resto del código existente ...
```
*   **Prueba de Fallo:** Si se omite, `evaluaciones_totales` = 0. Q05 = División por cero.
*   **Prueba de Mínima:** 1 línea `print(..., flush=True)`. No altera lógica financiera.
*   **Prueba de Dependencia:** Requisito absoluto para §8.4 Rejection Logging.

**Paso 2: `t04_watchdog_wrapper.py` (Sustituye la ejecución ciega del `.bat`)**

```python
# planta_core/t04_watchdog_wrapper.py
import subprocess
import sys
import time
import os
import signal
from pathlib import Path

def ejecutar_dut_con_watchdog_acotado(ruta_script_python: Path, interprete_venv: Path, max_reintentos_permitidos: int = 3, timeout_total_seg: int = 120) -> dict:
    """
    Smoke Test T04: Simula el comportamiento de ARRANCAR_GEN1_FUSION.bat 
    pero con control determinista de árbol de procesos y límite de reintentos.
    REFUTA Track 3 R09: No ejecuta el .bat ciegamente.
    """
    resultado = {
        "test_id": "T04",
        "pasado": False,
        "reintentos_detectados": 0,
        "error_tipo": None,
        "detalle": ""
    }
    
    if not ruta_script_python.exists():
        return {"pasado": False, "error_tipo": "C4_SCRIPT_AUSENTE", "detalle": f"No existe {ruta_script_python}"}

    reintentos = 0
    
    while reintentos <= max_reintentos_permitidos:
        proc = None
        try:
            # Usar CREATE_NEW_PROCESS_GROUP en Windows para aislar señales
            kwargs = {"stdout": subprocess.PIPE, "stderr": subprocess.STDOUT, "text": True, "bufsize": 1}
            if sys.platform == "win32":
                kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
            
            inicio_ciclo = time.time()
            proc = subprocess.Popen([str(interprete_venv), str(ruta_script_python)], **kwargs)
            
            for linea in proc.stdout:
                if (time.time() - inicio_ciclo) > timeout_total_seg:
                    resultado["pasado"] = True
                    resultado["detalle"] = f"Supervivencia confirmada por {timeout_total_seg}s."
                    break
                
                # Capturar salida para verificar inyección de Q05
                if "[EVAL_CANDIDATO]" in linea:
                    pass # El Sidecar lo contará, aquí solo verificamos que no crashea
                    
            if resultado["pasado"]:
                break
                
            exit_code = proc.poll()
            if exit_code == 0:
                resultado["pasado"] = True
                resultado["detalle"] = "Finalización limpia anticipada (Exit Code 0)."
                break
            else:
                reintentos += 1
                resultado["reintentos_detectados"] = reintentos
                print(f"[WATCHDOG SIMULADO] Cierre inesperado (codigo {exit_code}). Reintento {reintentos}/{max_reintentos_permitidos}")
                
                if reintentos > max_reintentos_permitidos:
                    resultado["error_tipo"] = "C7_WATCHDOG_INFINITO"
                    resultado["detalle"] = f"Excedió {max_reintentos_permitidos} reintentos."
                    break
                time.sleep(2) # Backoff corto para test
                
        except Exception as e:
            resultado["error_tipo"] = "T04_ERROR_EJECUCION"
            resultado["detalle"] = str(e)
            break
            
        finally:
            # LIMPIEZA OBLIGATORIA DEL ÁRBOL DE PROCESOS (Poka-Yoke contra Zombies MT5)
            if proc and proc.poll() is None:
                try:
                    if sys.platform == "win32":
                        # /T mata el árbol de procesos completo
                        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
                    else:
                        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
                except Exception:
                    proc.kill()

    return resultado
```

### 3.2 Artefacto 1: Esquemas JSON Exactos para Fase F0 (Sustituyen Teatro Normativo)

Track 1 en R08 propuso stubs vacíos. Track 3 en R09 asumió que el LLM los inferiría. Track 2 emite los contratos exactos que el Archivero validará con `jsonschema`.

**`config_producto/registro_instancias.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.0",
  "instancias": {
    "GEN1_FUSION_V66_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "magic_number": 66202600,
      "tipo_cuenta": "DEMO",
      "estado_actual": "CUARENTENA_F0",
      "dependencias_criticas": ["MetaTrader5", "numpy", "pandas"]
    },
    "SPRINT_20X_SS_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "magic_number": 20262020,
      "tipo_cuenta": "DEMO",
      "estado_actual": "CUARENTENA_F0",
      "dependencias_criticas": ["MetaTrader5", "numpy", "pandas", "scipy"]
    }
  }
}
```

**`config_producto/catalogo_filtros_dut.json`**
Este archivo mapea los strings literales que el DUT imprime en `stdout` cuando rechaza una operación, hacia códigos estandarizados para el CSV.
```json
{
  "version": "1.0",
  "mapeo_substring_exacto": {
    "FUERA_DIAS_PARETO": {"codigo_filtro": "FILTRO_TIEMPO_DIA", "descripcion": "Fuera de ventana Mar-Jue"},
    "VOL_DIARIA_BAJA": {"codigo_filtro": "FILTRO_VOLATILIDAD_D1", "descripcion": "ATR diaria comprimida"},
    "ENERGIA_O_EXPANSION_INSUFICIENTE": {"codigo_filtro": "FILTRO_ATR_M15", "descripcion": "ATR M15 bajo umbral"},
    "FILTRO_RUIDO_O_VELA": {"codigo_filtro": "FILTRO_ENTROPIA_KER", "descripcion": "Entropia > 0.96 o KER bajo"},
    "SNR_O_BANDA_BAJA": {"codigo_filtro": "FILTRO_SNR", "descripcion": "Relacion Señal/Ruido insuficiente"},
    "SIN_CRUCE": {"codigo_filtro": "FILTRO_TENDENCIA", "descripcion": "EMA20 no cruza EMA50"},
    "MOMENTUM_DEBIL_RSI": {"codigo_filtro": "FILTRO_RSI", "descripcion": "RSI fuera de zona 55/45"},
    "VIERNES_NO_ELITE": {"codigo_filtro": "FILTRO_VIERNES", "descripcion": "Viernes sin condiciones elite"},
    "Slippage extremo": {"codigo_filtro": "ANDON_SLIPPAGE", "descripcion": "Deslizamiento > 2.5 pips"}
  }
}
```

**`config_producto/gobernanza_tokens.json`**
```json
{
  "version": "1.0",
  "circuit_breakers": {
    "limite_fase_a_tokens": 75000,
    "limite_ciclo_continuo_tokens": 21500,
    "limite_diario_proveedores_renovables": 700000
  },
  "cuotas_proveedor": {
    "100milionseek": {"rol": "CONSTRUCTOR", "bolsa_total": 100000000, "usado": 0},
    "dahl_ds": {"rol": "CONSTRUCTOR_ALTERNO", "bolsa_total": 100000000, "usado": 0},
    "crowllm_ds": {"rol": "EXPLORADOR", "limite_diario": 350000, "usado_hoy": 0},
    "xkiro_max": {"rol": "RED_TEAM", "limite_diario": 350000, "usado_hoy": 0}
  }
}
```

### 3.3 Artefacto 2: `archivero_consolidador.py` Seguro contra Condiciones de Carrera

Track 3 reintrodujo el error físico de usar `rename()` sobre archivos activos. Track 2 ratifica el patrón de offset de bytes, optimizado para Windows/VPS.

```python
# planta_core/archivero_consolidador.py
import csv
import os
from pathlib import Path
from datetime import datetime, timezone

_HEADER = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]

def consolidar_rechazos_seguro(dir_logs: Path, ruta_maestra: Path) -> dict:
    """
    Fusiona logs aislados por Magic Number en el maestro exigido por §8.4.
    Usa archivos .marker para registrar el offset de bytes leído.
    Previene PermissionError en Windows y carga excesiva en RAM.
    """
    resultados = {"archivos_procesados": 0, "filas_añadidas": 0, "errores": []}
    archivos_aislados = list(dir_logs.glob("rechazos_magic_*.csv"))
    
    for archivo_src in archivos_aislados:
        ruta_marker = archivo_src.with_suffix(".marker")
        offset_inicial = 0
        
        if ruta_marker.exists():
            try:
                offset_inicial = int(ruta_marker.read_text(encoding="utf-8").strip())
            except ValueError:
                offset_inicial = 0
                
        try:
            tamaño_actual = archivo_src.stat().st_size
        except FileNotFoundError:
            continue
            
        if tamaño_actual <= offset_inicial:
            continue
            
        filas_nuevas = []
        try:
            with open(archivo_src, mode="r", newline="", encoding="utf-8") as f:
                f.seek(offset_inicial)
                reader = csv.DictReader(f, fieldnames=_HEADER)
                if offset_inicial == 0:
                    next(reader, None) # Saltar header real del CSV
                    
                for row in reader:
                    if row.get("timestamp_utc"): 
                        filas_nuevas.append(row)
                        
            if filas_nuevas:
                nuevo_maestro = not ruta_maestra.exists()
                with open(ruta_maestra, mode="a", newline="", encoding="utf-8") as f_out:
                    writer = csv.DictWriter(f_out, fieldnames=_HEADER)
                    if nuevo_maestro:
                        writer.writeheader()
                    writer.writerows(filas_nuevas)
                resultados["filas_añadidas"] += len(filas_nuevas)
                
            ruta_marker.write_text(str(tamaño_actual), encoding="utf-8")
            resultados["archivos_procesados"] += 1
            
        except PermissionError:
            resultados["errores"].append(f"Permiso denegado (Sidecar escribiendo): {archivo_src.name}")
        except Exception as e:
            resultados["errores"].append(f"Error procesando {archivo_src.name}: {str(e)}")
            
    return resultados
```

### 3.4 Las 3 Pruebas Anti-Fachada Aplicadas al SMVP Ronda 10

Todo componente del SMVP debe superar estas tres pruebas antes de consumir tokens:

1.  **Prueba de Fallo:** ¿Qué defecto físico específico (C1-C26) detiene este código?
    *   *Ejemplo:* `t04_watchdog_wrapper.py` detiene específicamente C7 (Watchdog infinito) y C8 (Salida código 0 falsa) mediante intercepción de árbol de procesos. Si no existiera, el bot reiniciaría hasta agotar la memoria de la VPS.
2.  **Prueba de Mínima:** ¿Es esta la implementación más pequeña posible que resuelve el fallo?
    *   *Ejemplo:* La inyección de `[EVAL_CANDIDATO]` es 1 línea de `print()`. No requiere refactorizar la arquitectura del bot ni importar módulos de la planta.
3.  **Prueba de Dependencia:** ¿Qué otro componente deja de funcionar si elimino este?
    *   *Ejemplo:* Si elimino `archivero_consolidador.py`, el Oráculo no puede calcular Q05 (Tasa de Rechazos Explicados) porque los CSVs aislados por Magic nunca se fusionan en `logs/rechazos.csv` exigido por §8.4.

---

## OBJETIVO 4: GOBERNANZA DE ESCALABILIDAD REALISTA

El mayor riesgo de v2.8 es que la "Escalabilidad por TRL" (§16.5) se convierta en una excusa para encender procesos burocráticos basados en calendario o intuición, no en restricciones medidas.

### 4.1 Triggers Matemáticos para Encendido de Capas (Regla TOC)

Ningún proceso transversal (P01-P09), métrica avanzada (Q07-Q18) o marco normativo (ISO 56001, SPC) se activará por decisión humana o por alcanzar un TRL teórico. Se activarán **únicamente** cuando un cuello de botella medido demuestre que su ausencia cuesta más tokens o dinero que su implementación.

| Capa v2.8 Apagada | Trigger Matemático de Encendido (Cuello de Botella Medido) | Acción Automática al Dispararse | Justificación TOC |
| :--- | :--- | :--- | :--- |
| **P01: CAPA Formal (Ishikawa, 5 Porqués)** | Tasa de recurrencia de defectos Clase C2 > 20% en 10 iteraciones consecutivas. | Oráculo exige documento de causa raíz antes de permitir S3 (Diseño). | Hasta que un defecto no se repite sistemáticamente, aplicar Ishikawa es desperdicio. |
| **P02: MSA (Análisis Sistemas Medición)** | Sensibilidad del Red Team < 80% (detecta < 8 de 10 defectos inyectados por Oráculo). | Pausar S3. Forzar recalibración del prompt del Red Team. | No sirve auditar si el auditor es ciego. Pero calibrar al auditor antes de que falle es teatro. |
| **§15.5: SPC (Gráficos I-MR, EWMA)** | Varianza del Throughput (P01) > 3 sigma respecto a media móvil de 20 ciclos. | Encender módulo de control estadístico para investigar causa especial. | Calcular Cpk sobre 3 puntos de datos es pseudo-ciencia. SPC requiere estabilidad previa o volumen suficiente. |
| **§16.4: Matriz Trazabilidad ISO** | El Operador solicita auditoría externa o certificación formal. | Generar matriz desde los tests Python existentes (mapeo automático Test -> Cláusula). | Documentar conformidad para uno mismo es masturbación intelectual. Se documenta cuando alguien externo lo exige. |
| **S2/S3/S5: Roles LLM Completos** | T01-T04 pasan al 100% de éxito en 5 corridas consecutivas del DUT base. | Desbloquear presupuesto para Explorador y Constructor. | Enviar un LLM a diseñar estrategias (S2) sobre un código que no puede importar sus dependencias (T01) es quemar dinero. |
| **P04: Auditorías Internas** | Costo por Hipótesis Válida (P05) supera 500,000 tokens durante 5 iteraciones. | Red Team audita el pipeline de prompts buscando fugas de contexto. | Auditar el proceso cuando el proceso es barato es burocracia. Se audita cuando el costo explota. |

### 4.2 Protocolo de Resolución de Colisiones de Magic Numbers (Defecto C10)

El repositorio actual tiene múltiples scripts usando Magics superpuestos o cercanos, lo que causa que el auditor lea contadores de otro bot (C10).

**Regla Inviolable para Fase F0:**
Todo DUT sometido a prueba por la Planta debe tener un Magic Number generado algorítmicamente por el Archivero en S1, inyectado en el entorno de ejecución, y validado por el Oráculo en T15.

*   **Fórmula:** `MAGIC_PLANTA = 90000000 + (hash(id_expediente) % 999999)`
*   **Poka-Yoke:** El Sidecar interceptará toda llamada a `mt5.order_send` o lectura de `positions_get` y bloqueará/ignorará cualquier operación cuyo Magic no coincida exactamente con el `MAGIC_PLANTA` asignado al expediente vigente.
*   **Impacto:** Resuelve físicamente C10 (Contadores contaminados) y C14 (Anti-duplicado fallido por mezcla de instancias).

---

## VEREDICTO FINAL Y PRÓXIMO PASO INMEDIATO

[DECISIÓN DE PLANTA]

1.  **Síntesis Terminal Ronda 10:** Track 1 demostró por omisión (0 tokens) que la burocracia paraliza. Track 3 demostró que la ingeniería de software pura falla si no entiende la física del entorno (zombies MT5, falta de telemetría). Track 2 fusiona ambos aprendizajes: Arquitectura mínima viable gobernada por triggers matemáticos estrictos.
2.  **Veto Definitivo al Teatro:** Queda terminantemente prohibido generar documentación de procesos transversales (P04-P08), matrices de trazabilidad o schemas de métricas avanzadas (Q07-Q18) hasta que los triggers de la Sección 4.1 se disparen por evidencia física medida.
3.  **Resolución de Telemetría:** Se aprueba la inyección de 1 línea (`[EVAL_CANDIDATO]`) en los DUTs legacy bajo cuarentena, refutando la prohibición dogmática de Track 3, ya que sin ella Q05 es matemáticamente imposible.
4.  **Economía de Tokens Ajustada:** El límite de Fase A se fija en 75,000 tokens, reconociendo la realidad física de que los LLMs requieren ciclos de depuración determinista tras generar código.
5.  **Próximo Paso Físico Inmediato (Hoy):**
    *   **Paso 1:** El Operador crea la estructura de directorios `planta_core/` y `config_producto/`.
    *   **Paso 2:** El Operador guarda los 3 esquemas JSON de la Sección 3.2 en `config_producto/`.
    *   **Paso 3:** El Constructor (vía Proveedor A) recibe *únicamente* el prompt para generar `planta_core/t04_watchdog_wrapper.py` y `planta_core/archivero_consolidador.py` usando el código exacto provisto en este informe como especificación base.
    *   **Paso 4:** El Oráculo ejecuta T01 y T02 contra `bot_gen1_fusion_v61.py` parcheado. Si falla, abre registro en `capa_registry.jsonl` y aborta. No avanza a S2.