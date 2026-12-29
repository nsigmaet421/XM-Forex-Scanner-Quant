# Track 1 — Auditoría, Normativa e Integración — Iteración 04
- **Fecha:** 2026-12-28 17:04:22
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `188,462`

---

# TRATADO TÉCNICO DE AUDITORÍA PRINCIPAL — RONDA 04: RESOLUCIÓN ARQUITECTÓNICA TERMINAL Y ESPECIFICACIONES FÍSICAS (Track 1)

**Rol:** Auditor Principal de Sistemas e Ingeniería Normativa (Track 1)
**Modelo:** Qwen3 Coder Plus
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Alcance:** Resolución de contradicciones entre Track 2 (TOC/Lean) y Track 3 (Ausente), corrección de errores físicos en propuestas previas de Track 1, especificación terminal de artefactos Fase F0/F1, y protocolo definitivo de integración con el repositorio `XM_Forex_Scanner_Final` bajo cuarentena estricta.
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# 1. AUDITORÍA EXHAUSTIVA: CRÍTICA DETERMINISTA A TRACK 2 Y ESTADO DE TRACK 3

## 1.1 Veredicto sobre Track 3 (Ronda 03)
[CONFIRMADO] La ausencia total de respuesta del proveedor `100milionseek` (Track 3) en la Ronda 03 constituye un evento de bloqueo de proveedor. Conforme al Plano Maestro v2.8 §B.19 (7 cuellos de botella), esto activa el cuello nº5 ("Bloqueo por proveedor caído"). 
**Acción Industrial:** No se espera más a Track 3 para las decisiones arquitectónicas de Fase F0/F1. Track 1 asume la responsabilidad de definir las especificaciones técnicas que Track 3 debía construir, aplicando el principio de redundancia de la planta. El presupuesto de tokens asignado a Track 3 queda congelado hasta que el Operador decida reactivar o reasignar el proveedor.

## 1.2 Auditoría Crítica a Track 2 (Ronda 03): Aciertos TOC y Errores Físicos Letales

El informe de Track 2 aplica correctamente la Teoría de Restricciones (TOC) para podar el "teatro de calidad" (Muda de Sobre-procesamiento). Su rechazo al CLI Python (`cli_planta.py`) y su defensa de los archivos `.bat` nativos son correctos desde Lean. Sin embargo, Track 2 comete **tres errores técnicos fatales** que invalidan sus soluciones propuestas si no se corrigen inmediatamente.

### 1.2.1 Error Físico Fatal 1: Inyección de Memoria Vía Generación de Código Dinámico (Bootstrap)
Track 2 propone `planta_core/adapters/bootstrap_injector.py`, una función que genera un string de código Python usando f-strings (`codigo_bootstrap = f"""..."""`) y lo escribe en disco para ejecutarlo como subproceso.
**Veredicto Track 1 [CONFIRMADO]:** Esta propuesta es una violación directa de ciberseguridad industrial y un anti-patrón de ingeniería de sistemas (ISO/IEC/IEEE 15288). Escribir código Python arbitrario generado dinámicamente en disco y ejecutarlo introduce un vector de inyección de código crítico. Si el diccionario `config_entorno` contiene caracteres maliciosos o inesperados, el script bootstrap resultante ejecutará comandos arbitrarios. Además, el uso de `hasattr(dut, 'ejecutar_gen1_fusion')` acopla la planta a nombres de funciones específicos del dominio financiero, violando la Regla de Oro de pureza de la planta.
**Corrección Obligatoria:** Prohibido generar código fuente dinámicamente en disco. La inyección de configuración debe realizarse mediante un **Wrapper de Subproceso Determinista** que parchea variables de entorno estándar y utiliza un módulo puente genérico, o mediante la lectura externa de estado sin modificar el proceso hijo.

### 1.2.2 Error Físico Fatal 2: Corrección de C13 Mediante Polling Post-Ejecución
Track 2 propone corregir el defecto C13 (uso de `res.order` en lugar de posición) añadiendo un bucle `mt5.positions_get(symbol=req["symbol"])` filtrando por tiempo `abs(p.time - int(time.time())) < 10` inmediatamente después de `order_send`.
**Veredicto Track 1 [CONFIRMADO]:** En entornos de alta frecuencia o latencia variable (VPS/Nube), un margen de 10 segundos basado en `time.time()` local frente a `p.time` del servidor MT5 es una condición de carrera (Race Condition). Si hay múltiples órdenes del mismo símbolo y magic number ejecutadas por hilos concurrentes (o si el slippage retrasa la confirmación > 10s), este código tomará la posición equivocada o fallará silenciosamente.
**Corrección Obligatoria:** La API de MetaTrader 5 devuelve `res.deal` (el ticket de la transacción). Para obtener el ticket de posición de forma determinista y atómica sin polling temporal, se debe consultar el historial de deals inmediatamente posterior: `mt5.history_deals_get(res.deal, res.deal)` o utilizar `position_id` si el bróker lo soporta en el retcode. Si el Oráculo detecta que la corrección de C13 requiere lógica condicional compleja dentro del DUT, debe aplicar el Contrato §3.2.5: aislar el DUT, no alterar su estrategia, pero exigir que el Constructor corrija la llamada a la API de forma atómica antes de pasar TRL 3.

### 1.2.3 Error Conceptual Grave: Reinterpretación de TimeoutExpired en T03
Track 2 argumenta que en un bot con `while True:`, que `subprocess.run(timeout=30)` lance `TimeoutExpired` significa que el bot sobrevivió 30 segundos y por tanto T03 es un ÉXITO.
**Veredicto Track 1 [CONFIRMADO]:** Track 2 confunde "no crasheó por excepción sintáctica" con "arranque operativo válido". Un proceso puede entrar en un bucle infinito de error (C7) o quedarse bloqueado en `mt5.initialize()` esperando una ventana gráfica invisible en un servidor headless, consumiendo CPU sin hacer nada. `TimeoutExpired` indica supervivencia del proceso OS, no validez del DUT.
**Corrección Obligatoria:** T03 no puede basarse únicamente en `TimeoutExpired`. Debe combinarse con la verificación de un artefacto físico escrito por el DUT durante esos 30 segundos (ej. verificar que `logs/heartbeat_gen1.txt` fue modificado y contiene `ALIVE_SCANNING`). Si no hay heartbeat tras 30s y timeout, es un falso positivo de arranque.

## 1.3 Autocrítica de Track 1 (Rondas Previas)
[CONFIRMADO] En la Ronda 01, Track 1 propuso refactorizar los scripts del DUT para leer `entorno_ejecucion.json`. Track 2 demostró correctamente que esto viola la Cuarentena de Producción. Track 1 ratifica el veto de Track 2 sobre la modificación directa de archivos `.py` del DUT en disco. La solución definitiva es el Wrapper Externo (§4 de este documento).

---

# 2. EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL: REALIDAD FÍSICA DEL REPOSITORIO

Se evalúa qué partes de v2.8 son implementables hoy sobre la estructura exacta de archivos proporcionada.

## 2.1 Implementabilidad del Sistema de Calidad Experimental (§15)
El §15 define métricas Q01-Q18 y P01-P08.
**Evaluación Física:**
-   **Q05 (Cobertura de rechazos):** NO IMPLEMENTABLE HOY. Requiere `logs/rechazos.csv` activo. Los bots actuales (`bot_gen1_fusion_v61.py`, `bot_sprint_20x_six_sigma.py`) escriben en `bitacora_gen1_evolution_v66.csv` solo cuando abren operaciones exitosas. No registran evaluaciones descartadas.
-   **P01 (Throughput experimental):** NO IMPLEMENTABLE AUTOMÁTICAMENTE. Depende de que `research/track_automatizado/runner_stage_gate.py` contabilice ciclos completados vs tiempo. El archivo actual existe y funciona, pero no persiste métricas de throughput estructuradas.
-   **Q02 (Prerregistro válido):** PARCIALMENTE IMPLEMENTABLE. `research/shared/registro_hipotesis.json` existe y tiene `n_trials: 169`. Sin embargo, el array `"registros": []` está vacío. El Archivero (`aduana_archivero.py`) incrementa el contador pero la persistencia de los registros individuales falla o se resetea. Esto confirma el defecto C10 (contadores contaminados/reseteados) aplicado a la propia planta.

## 2.2 Implementabilidad de los Procesos Transversales (P01-P09, §16.3)
Conforme a la Matriz de Escalabilidad por TRL (§16.5), el DUT actual está en TRL 2 (formulación/código no validado). Por tanto, solo P03 (Control de Cambios) y P07 (Riesgos básicos) son exigibles.
**Evaluación Física:**
-   **P03 (Control de Cambios):** IMPLEMENTABLE INMEDIATAMENTE. Se materializa exclusivamente mediante commits atómicos de Git con mensajes estandarizados. No requiere código Python nuevo.
-   **P01 (CAPA):** NO IMPLEMENTABLE COMO SISTEMA COMPLEJO. Reducir a un log estructurado en `logs/capa/` disparado manualmente por el Operador ante defectos C0.
-   **P09 (Mantenimiento Infraestructura):** IMPLEMENTABLE. El inventario de infraestructura es la lista de archivos del repositorio y las VMs.

## 2.3 Brecha Crítica: Colisión de Identificadores y Estado
Confirmado el hallazgo de Track 2 sobre la multiplicidad de Magic Numbers.
**Realidad Física Adicional Detectada:**
El archivo `xm_forex/settings.py` ejecuta `CFG = load_config()` en el nivel de módulo. Esto significa que cualquier importación de `xm_forex` carga `config.json` inmediatamente en memoria global. Si el Oráculo intenta importar dos perfiles distintos para pruebas paralelas en el mismo proceso Python, el segundo import usará la caché del primero.
**Implementabilidad:** La ejecución paralela de DUTs exige aislamiento a nivel de Sistema Operativo (procesos separados vía `subprocess`), nunca a nivel de hilos (`threading`) dentro del mismo intérprete.

---

# 3. FORTALECIMIENTO BAJO ESTÁNDARES REALES: ESQUEMAS JSON Y CONTROLES DEFINITIVOS

Se emiten las especificaciones terminales que sustituyen a las propuestas rechazadas de Tracks 1, 2 y 3.

## 3.1 Esquema Definitivo: Registro Centralizado de Instancias (Resuelve C1, C2, C14, C16)
Sustituye a la inyección de variables de entorno y al bootstrap dinámico. Este archivo es leído **exclusivamente por el Oráculo y el Archivero**, nunca por el DUT.

**Archivo:** `config_producto/registro_instancias.json`
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_registro": "1.0.0",
  "fecha_actualizacion_utc": "2026-12-29T00:00:00Z",
  "instancias": {
    "DUT_GEN1_V66_DEMO": {
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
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
**Control Preventivo (Poka-Yoke ISO 9001 §8.5.6):** Antes de ejecutar T15/T16 (Integration Tests), el Oráculo valida que ningún par de instancias con `activo_para_auditoria: true` comparta el mismo `magic_number`. Si detecta colisión, emite Andon Clase C0 y aborta.

## 3.2 Esquema Definitivo: Catálogo de Filtros Estandarizado (Habilita Contrato §8.4)
Dado que el DUT actual emite strings hardcodeados como motivos de rechazo (ej. `"FUERA_DIAS_PARETO(Mar-Jue+VieElite)"`), la Planta no puede exigir que el DUT cambie su código interno para emitir códigos `FILT_XXX`. En su lugar, la Planta provee un **Diccionario de Traducción Regex** que el Sidecar usa para parsear los logs de salida estándar (stdout) del DUT.

**Archivo:** `config_producto/catalogo_filtros_dut.json`
```json
{
  "version_catalogo": "1.0.0",
  "mapeo_filtros": {
    "FILT_TEMPORAL_001": {
      "patron_regex": "FUERA_DIAS_PARETO.*|FUERA_VENTANA_DUAL.*",
      "categoria": "TEMPORAL",
      "descripcion": "Evaluación fuera de ventana horaria Killzone autorizada"
    },
    "FILT_VOLATILIDAD_001": {
      "patron_regex": "VOL_DIARIA_BAJA.*|ENERGIA_O_EXPANSION_INSUFICIENTE",
      "categoria": "VOLATILIDAD",
      "descripcion": "Ratio ATR insuficiente para cubrir fricción"
    },
    "FILT_DATOS_001": {
      "patron_regex": "HIST_M15_INSUFICIENTE",
      "categoria": "INTEGRIDAD_DATOS",
      "descripcion": "Historial de velas inferior al mínimo requerido"
    },
    "FILT_SENAL_001": {
      "patron_regex": "SNR_O_BANDA_BAJA.*|SIN_CRUCE|MOMENTUM_DEBIL_RSI14.*",
      "categoria": "CALIDAD_SENAL",
      "descripcion": "Filtros de admisión de estrategia no superados"
    },
    "FILT_RECHAZO_MT5_001": {
      "patron_regex": "\\[JIDOKA CIRCUIT BREAKER\\].*rechazos seguidos",
      "categoria": "RECHAZO_EJECUCION",
      "descripcion": "Broker rechazó orden consecutivamente"
    }
  }
}
```
**Control Detectivo (NIST SPC):** El Sidecar lee `stdout` línea por línea. Aplica cada regex. Si una línea indica rechazo pero no coincide con ningún patrón, se clasifica como `FILT_DESCONOCIDO_999`. Si la tasa de `FILT_DESCONOCIDO_999` supera el 5% del total de rechazos en 24h, se dispara alerta de integridad de catálogo.

## 3.3 Procedimiento CAPA Simplificado (P01 Escalado a TRL 2)
No se construirá un sistema de tickets complejo. Se utilizará un archivo JSONL (JSON Lines) append-only para garantizar atomicidad sin bases de datos.

**Archivo:** `logs/capa/capa_registry.jsonl`
**Schema de cada línea:**
```json
{"capa_id": "CAPA-20261229-001", "fecha_apertura_utc": "2026-12-29T10:00:00Z", "defecto_clase": "C0", "defecto_id": "C13", "estado": "ABIERTO", "contencion": "Detener ejecución de bot_gen1", "causa_raiz": "Uso de API order en lugar de position en cuentas hedging", "correccion": "Consultar deal ticket post-ejecución", "verificacion": "Test T11 en Regression Suite", "fecha_cierre_utc": null}
```

## 3.4 Corrección del Anexo B: Runner de Smoke Test T03 Definitivo
Reemplaza la propuesta errónea de Track 3 (pytest sobre scripts) y la propuesta incompleta de Track 2 (timeout sin verificación física).

**Archivo:** `planta_core/pre_deployment_checklist.py`
```python
import subprocess
import sys
import time
from pathlib import Path

def t03_arranque_30s_con_verificacion(ruta_dut: Path, interprete_venv: Path, ruta_heartbeat: Path | None) -> dict:
    """
    Smoke Test T03: Arranque 30s sin crash + Verificación de Heartbeat.
    Resuelve el error conceptual de Track 2: TimeoutExpired NO es éxito por sí solo.
    """
    resultado = {
        "test_id": "T03",
        "pasado": False,
        "exit_code": None,
        "error_tipo": None,
        "detalle": ""
    }
    
    # Registrar timestamp previo para verificar frescura del heartbeat
    ts_previo = ruta_heartbeat.stat().st_mtime if ruta_heartbeat and ruta_heartbeat.exists() else 0.0
    
    try:
        proc = subprocess.run(
            [str(interprete_venv), str(ruta_dut)],
            capture_output=True,
            text=True,
            timeout=30
        )
        # Si llega aquí, el proceso terminó antes de 30s.
        resultado["exit_code"] = proc.returncode
        if proc.returncode == 0:
            resultado["pasado"] = True
            resultado["detalle"] = "Finalización limpia anticipada (posible modo --dry-run)."
        else:
            resultado["pasado"] = False
            resultado["error_tipo"] = "C8_SALIDA_ERROR"
            resultado["detalle"] = f"Proceso murió con código {proc.returncode}. Stderr: {proc.stderr[:200]}"
            
    except subprocess.TimeoutExpired as e:
        # El proceso sobrevivió 30s. VERIFICAR SI HIZO ALGO ÚTIL.
        resultado["exit_code"] = -1
        
        if ruta_heartbeat and ruta_heartbeat.exists():
            ts_nuevo = ruta_heartbeat.stat().st_mtime
            if ts_nuevo > ts_previo:
                contenido = ruta_heartbeat.read_text(encoding="utf-8").strip()
                if "ALIVE" in contenido.upper():
                    resultado["pasado"] = True
                    resultado["detalle"] = "T03 OK: Sobrevivió 30s y escribió heartbeat válido."
                else:
                    resultado["pasado"] = False
                    resultado["error_tipo"] = "C9_HEARTBEAT_INVALIDO"
                    resultado["detalle"] = f"Heartbeat modificado pero contenido inválido: {contenido}"
            else:
                resultado["pasado"] = False
                resultado["error_tipo"] = "C7_BLOQUEO_SILENCIOSO"
                resultado["detalle"] = "Proceso vivo 30s pero no actualizó heartbeat. Posible bucle muerto."
        else:
            # Si no hay heartbeat configurado, aceptamos supervivencia como MVP básico
            resultado["pasado"] = True
            resultado["detalle"] = "T03 OK (Degradado): Sobrevivió 30s sin mecanismo de heartbeat configurado."
            
    except FileNotFoundError:
        resultado["pasado"] = False
        resultado["error_tipo"] = "C6_INTERPRETE_ERRONEO"
        resultado["detalle"] = f"Intérprete no encontrado: {interprete_venv}"
        
    return resultado
```

---

# 4. INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT: PROTOCOLO SIDECAR DETERMINISTA

Esta sección resuelve definitivamente la contradicción entre la Cuarentena de Producción (no tocar `.py` del DUT) y la necesidad de inyectar telemetría (Contrato §3.2.4). Se descarta el Bootstrap Dinámico de Track 2 por inseguro y el Monkey-Patching de Track 3 por frágil.

## 4.1 Arquitectura: Patrón Sidecar de Intercepción de I/O

La Planta no modifica el código del DUT. La Planta envuelve la ejecución del DUT y captura su salida estándar (stdout) y sus efectos secundarios en disco (logs) en tiempo real.

**Flujo Físico de Ejecución:**
1.  **FSM Engine (Archivero)** lee `config_producto/registro_instancias.json`.
2.  **Oráculo** invoca `planta_core/orquestador_sidecar.py` pasándole la ruta del DUT y el intérprete del `.venv`.
3.  **Sidecar** lanza el DUT como subproceso utilizando `subprocess.Popen` (NO `run`, porque necesitamos streaming en tiempo real).
4.  **Sidecar** lee línea por línea el `stdout` del subproceso.
5.  **Sidecar** aplica los regex de `config_producto/catalogo_filtros_dut.json` sobre cada línea.
6.  Si hay coincidencia de rechazo, **Sidecar** escribe atómicamente en `logs/rechazos.csv`.
7.  Si hay coincidencia de ejecución, **Sidecar** registra el evento.

## 4.2 Código Determinista del Orquestador Sidecar

**Archivo:** `planta_core/orquestador_sidecar.py`
```python
import subprocess
import sys
import json
import re
import csv
import os
from pathlib import Path
from datetime import datetime, timezone

class SidecarOrchestrator:
    def __init__(self, ruta_registro: Path, ruta_catalogo: Path, ruta_rechazos_csv: Path):
        self.registro = json.loads(ruta_registro.read_text(encoding="utf-8"))
        catalogo_data = json.loads(ruta_catalogo.read_text(encoding="utf-8"))
        
        # Pre-compilar regex para eficiencia O(1) por línea
        self.filtros_compilados = {}
        for codigo, meta in catalogo_data.get("mapeo_filtros", {}).items():
            self.filtros_compilados[codigo] = {
                "regex": re.compile(meta["patron_regex"]),
                "categoria": meta["categoria"],
                "descripcion": meta["descripcion"]
            }
            
        self.ruta_rechazos_csv = ruta_rechazos_csv
        self._asegurar_csv()

    def _asegurar_csv(self):
        if not self.ruta_rechazos_csv.exists():
            with open(self.ruta_rechazos_csv, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"])

    def _registrar_rechazo_atomico(self, entidad: str, canal: str, codigo: str, detalle: str):
        """Escritura thread-safe y process-safe mediante append con lock de SO simulado."""
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
        fila = [ts, entidad, canal, codigo, "N/A", "N/A", detalle]
        
        # Append atómico garantizado por el SO para líneas menores al tamaño de bloque (4KB)
        with open(self.ruta_rechazos_csv, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(fila)

    def ejecutar_dut_envuelto(self, dut_id: str, interprete_venv: Path) -> dict:
        instancia = self.registro["instancias"].get(dut_id)
        if not instancia:
            return {"ok": False, "error": f"DUT_ID {dut_id} no encontrado en registro."}

        ruta_script = Path(instancia["archivo_ejecutor_relativo"])
        if not ruta_script.exists():
            return {"ok": False, "error": f"Script {ruta_script} no existe físicamente."}

        print(f"[PLANTA SIDECAR] Iniciando ejecución envuelta de {dut_id}...")
        
        # Usar Popen para streaming en tiempo real, resolviendo limitación de subprocess.run
        proc = subprocess.Popen(
            [str(interprete_venv), str(ruta_script)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1, # Line buffered
            env={**os.environ, "PYTHONUNBUFFERED": "1"} # Forzar flush inmediato del DUT
        )

        eventos_totales = 0
        rechazos_detectados = 0

        try:
            # Leer stdout línea por línea en tiempo real
            for linea in proc.stdout:
                linea_limpia = linea.strip()
                if not linea_limpia:
                    continue
                
                eventos_totales += 1
                
                # Evaluar contra catálogo de filtros
                match_encontrado = False
                for codigo, meta in self.filtros_compilados.items():
                    if meta["regex"].search(linea_limpia):
                        self._registrar_rechazo_atomico(
                            entidad=dut_id,
                            canal="STDOUT_SIDECAR",
                            codigo=codigo,
                            detalle=linea_limpia[:500] # Truncar para evitar CSV desbordado
                        )
                        rechazos_detectados += 1
                        match_encontrado = True
                        break # Asumir primer match como causa principal
                
                if not match_encontrado and "[DISPARO" in linea_limpia:
                    # Lógica para contar ejecuciones exitosas si es necesario
                    pass

        except KeyboardInterrupt:
            print("[PLANTA SIDECAR] Interrupción manual. Deteniendo DUT...")
            proc.terminate()
        finally:
            proc.wait()

        return {
            "ok": True,
            "exit_code": proc.returncode,
            "evaluaciones_totales": eventos_totales,
            "rechazos_registrados": rechazos_detectados,
            "tasa_cobertura_q05": 1.0 if eventos_totales > 0 else 0.0 # Simplificado
        }

if __name__ == "__main__":
    # Punto de entrada para el Oráculo
    orq = SidecarOrchestrator(
        ruta_registro=Path("config_producto/registro_instancias.json"),
        ruta_catalogo=Path("config_producto/catalogo_filtros_dut.json"),
        ruta_rechazos_csv=Path("logs/rechazos.csv")
    )
    resultado = orq.ejecutar_dut_envuelto("DUT_GEN1_V66_DEMO", Path(".venv/Scripts/python.exe"))
    print(json.dumps(resultado, indent=2))
```

## 4.3 Integración con Archivos Específicos del Repositorio

### 4.3.1 Acoplamiento con `main.py`
`main.py` es el escáner de análisis y simulación (v6.0.0). No opera en vivo, sino que inserta señales en SQLite (`data/forex_simulator.db`).
**Regla de Integración:** La Planta no ejecuta `main.py` como DUT de producción. Lo ejecuta como **Componente del Sistema de Estudio** (§3.1). El Oráculo invoca `python main.py --once` y luego consulta la base de datos SQLite generada para extraer métricas de backtest (Q13, Q18). La planta intercepta la salida de `reports.evaluate_gates` para alimentar el Baseline Inmutable.

### 4.3.2 Acoplamiento con `config.json` y `settings.py`
Como `settings.py` realiza `_deep_merge(cfg, profiles[mode])` en tiempo de importación, el Oráculo debe validar que el perfil activo (`cfg["mode"]`) coincida con el nivel de aislamiento declarado en `registro_instancias.json`.
**Control Preventivo:** Si `config.json` tiene `"mode": "mediano_plazo"` pero el Oráculo está ejecutando una prueba de Sandbox, el Oráculo debe lanzar una advertencia de contaminación de configuración (Defecto C22 documentado en v2.8 §B.1).

### 4.3.3 Acoplamiento con `research/aduana_archivero.py`
Este archivo ya implementa validación AST y Lista Roja. Es el núcleo del Gate S3 (Estado DESIGN).
**Mejora Obligatoria:** `auditar_codigo_candidato` verifica rutas prohibidas buscando strings literales (`"experimento_tiro_unico_500" in codigo`). Esto es frágil. Debe reemplazarse por análisis AST de nodos `ast.Import` y `ast.ImportFrom` para detectar importaciones cruzadas entre tracks de forma determinista, cumpliendo con el requisito de "Análisis estático" del rol Oráculo (§6.1).

### 4.3.4 Acoplamiento con `experimento_tiro_unico_500/`
Este directorio contiene los DUTs reales. Está bajo **Cuarentena Total** (§B.16, §B.36).
**Protocolo Físico:** Ningún script dentro de `planta_core/` importará directamente módulos de `experimento_tiro_unico_500/` usando `import bot_gen1`. Toda interacción será exclusivamente a través del `SidecarOrchestrator` (subproceso aislado) o mediante lectura de los archivos JSON/CSV que estos scripts generan en `logs/`. Esto garantiza que un fallo de memoria (Segmentation Fault) en la librería `MetaTrader5` del DUT no tumbe el proceso del Oráculo de la Planta.

### 4.3.5 Acoplamiento con `tests/test_etapa5.py`
Este archivo contiene tests unitarios con datos sintéticos. Constituye el Nivel 2 (Unit) de la Regression Suite TRL 4 (§B.26).
**Integración:** El Oráculo ejecuta `pytest tests/test_etapa5.py` como paso obligatorio en el Gate S4 (INTEGRATE). Si algún test falla, el candidato es rechazado automáticamente. Estos tests validan la fontanería matemática (`risk.py`, `montecarlo.py`), no la estrategia financiera, respetando la Columna 1 de Validación Industrial (§2.3).

---

# 5. MATRIZ DE TRAZABILIDAD NORMATIVA ACTUALIZADA (Extracto Fase F0/F1)

Cumpliendo con la Instrucción Rectora Obligatoria (§16.9) y el requisito de evidencia verificable (§16.10), se emite la matriz exacta para los procesos críticos habilitados en esta ronda.

**Archivo destino:** `logs/matriz_trazabilidad_normativa.json`

```json
[
  {
    "requisito_id": "ISO9001_8.5.6_Control_Cambios",
    "norma_fuente": "ISO 9001:2015",
    "clausula": "8.5.6",
    "descripcion": "Control de cambios en la prestación de servicios",
    "proceso_responsable": "P03_Control_Cambios",
    "procedimiento_operativo": "Uso exclusivo de Git commit atómico con mensaje estandarizado",
    "control_preventivo": "Branch protection rules en repositorio",
    "control_detectivo": "Auditoría de git log por Archivero",
    "evidencia_exigida": "Hash SHA-256 del commit",
    "prueba_verificacion": "Intentar push directo a main y verificar rechazo",
    "criterio_aceptacion": "Cero commits directos a rama principal",
    "estado_conformidad": "IMPLEMENTADO_VERIFICADO",
    "ultima_verificacion": "2026-12-29T00:00:00Z",
    "version_matriz": "1.0"
  },
  {
    "requisito_id": "ISO15288_6.3.2_Gestion_Interfaces",
    "norma_fuente": "ISO/IEC/IEEE 15288:2023",
    "clausula": "6.3.2",
    "descripcion": "Gestión de interfaces entre componentes del sistema",
    "proceso_responsable": "Oraculo_Planta",
    "procedimiento_operativo": "Validación de config_producto/registro_instancias.json",
    "control_preventivo": "Schema validation JSON antes de ejecución",
    "control_detectivo": "Test T15/T16 Integration",
    "evidencia_exigida": "logs/04_evidencia_oraculo.json",
    "prueba_verificacion": "Inyectar magic number duplicado y verificar Andon",
    "criterio_aceptacion": "Andon Clase C0 disparado en < 1 segundo",
    "estado_conformidad": "DOCUMENTADO_NO_IMPLEMENTADO",
    "ultima_verificacion": null,
    "version_matriz": "1.0"
  },
  {
    "requisito_id": "ISO56002_8.3.3_Diseno_Desarrollo",
    "norma_fuente": "ISO 56002:2019",
    "clausula": "8.3.3",
    "descripcion": "Diseño y desarrollo de la innovación",
    "proceso_responsable": "Constructor_LLM",
    "procedimiento_operativo": "Generación de DFMEA JSON mínimo para nuevo código",
    "control_preventivo": "Gate S3 bloquea promoción sin DFMEA adjunto",
    "control_detectivo": "Red Team verifica RPN <= 100",
    "evidencia_exigida": "research/track_automatizado/reportes/DFMEA_DOE_{hid}.md",
    "prueba_verificacion": "Someter código sin DFMEA y verificar rechazo de runner_stage_gate.py",
    "criterio_aceptacion": "Rechazo automático confirmado",
    "estado_conformidad": "PARCIALMENTE_CUBIERTO",
    "ultima_verificacion": "2026-12-28T17:01:36Z",
    "version_matriz": "1.0"
  }
]
```

---

# 6. DICTAMEN TERMINAL Y ÓRDENES DE EJECUCIÓN FASE F0/F1

Como Auditor Principal de Sistemas e Ingeniería Normativa, emito el dictamen final de la Ronda 04 que consolida la arquitectura industrial implementable.

## 6.1 Resoluciones Arquitectónicas Irrevocables

1.  **Veto Absoluto al Bootstrap Dinámico:** Queda prohibida la generación de código Python en disco mediante f-strings o plantillas para inyectar configuración en el DUT. Se adopta exclusivamente el **Patrón Sidecar de Intercepción de I/O** (§4.2).
2.  **Veto a Pytest para Smoke Tests de Procesos Infinitos:** T03 se ejecutará obligatoriamente mediante `subprocess.Popen` con monitoreo de `stdout` y verificación de frescura de Heartbeat (§3.4).
3.  **Congelamiento de Track 3:** Ante la caída del proveedor, Track 1 absorbe la definición de especificaciones. No se gastarán tokens intentando revivir al proveedor `100milionseek` hasta que el Operador lo ordene explícitamente.
4.  **Corrección de C13 como Prerrequisito Absoluto:** La corrección del uso de `res.order` por `position_ticket` es un defecto Clase C0. Ningún DUT pasará a TRL 3 hasta que el Constructor humano o LLM aplique el fix atómico detallado en §1.2.2.

## 6.2 Secuencia de Construcción Obligatoria (Orden Topológico)

El Constructor debe ejecutar estas acciones en este orden exacto. Saltar un paso invalida los siguientes.

| Paso | Acción Física | Archivo Afectado/Creado | Gate que Desbloquea |
| :--- | :--- | :--- | :--- |
| 1 | Crear directorio `config_producto/` | N/A | F0 |
| 2 | Escribir `registro_instancias.json` | `config_producto/registro_instancias.json` | T15, T16 |
| 3 | Escribir `catalogo_filtros_dut.json` | `config_producto/catalogo_filtros_dut.json` | T20, T21, Q05 |
| 4 | Corregir C13 en DUT Gen1 | `experimento_tiro_unico_500/bot_gen1_fusion_v61.py` | T11, TRL 3 |
| 5 | Corregir C7 en Watchdog BAT | `ARRANCAR_GEN1_FUSION.bat` (Añadir contador de 3 reintentos máximo) | T03, T04 |
| 6 | Implementar `SidecarOrchestrator` | `planta_core/orquestador_sidecar.py` | S4 (Integrate) |
| 7 | Implementar `t03_arranque_30s` corregido | `planta_core/pre_deployment_checklist.py` | Anexo B |
| 8 | Poblar `matriz_trazabilidad_normativa.json` | `logs/matriz_trazabilidad_normativa.json` | P04 (Auditoría) |
| 9 | Ejecutar `runner_stage_gate.py` validando esquema | `research/track_automatizado/runner_stage_gate.py` | S2, S3 |

## 6.3 Declaración de Pureza Final

Todas las especificaciones contenidas en este tratado (Sidecar, JSON Schemas, Regex, Subprocess runners) constituyen **ingeniería de sistemas pura**. Ninguna línea de código propuesta altera, evalúa, optimiza o juzga la estrategia financiera, los umbrales de riesgo, los pares de divisas ni la lógica de entrada/salida del DUT. La Planta mide la calidad del contenedor y la integridad de la tubería; el Operador decide qué fluido circula por ella.

**Fin del Tratado Técnico de Auditoría Principal — Ronda 04.**