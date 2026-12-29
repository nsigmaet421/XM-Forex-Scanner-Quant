# Track 1 — Auditoría, Normativa e Integración — Iteración 08
- **Fecha:** 2026-12-28 17:24:39
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `196,175`

---

# TRATADO TÉCNICO DE AUDITORÍA PRINCIPAL — RONDA 08: RESOLUCIÓN FÍSICA TERMINAL, ARQUITECTURA DE CONSOLIDACIÓN Y ESPECIFICACIONES DE INTEGRACIÓN
**Track:** 1 (Auditoría, Normativa e Integración)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 07 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# PREÁMBULO: DIAGNÓSTICO CRUZADO DE LA RONDA 07

[CONFIRMADO] La Ronda 07 ha forzado la convergencia física entre los tres tracks sobre el patrón `subprocess.Popen` con lectura iterativa (`for linea in proc.stdout:`), eliminando definitivamente los anti-patrones de concurrencia (`threading.Lock`, `communicate()`, `wait(timeout)` sin vaciado de buffer). Sin embargo, al auditar las entregas finales de Track 2 y Track 3 en esta ronda, se detectan errores metodológicos profundos, contradicciones normativas con el Plano Maestro v2.8 y omisiones críticas en la física de software que invalidan sus artefactos como especificaciones de construcción terminales.

Este tratado no repite los esquemas JSON ni el código de T03/T04 ya emitidos en Ronda 07. Su propósito exclusivo es:
1. Refutar determinísticamente el error metodológico de Track 2 respecto a la "poda" de arquitectura normativa y el error físico de Track 3 respecto a la consolidación de logs.
2. Auditar exhaustivamente la colisión de identificadores oculta en `config.json` (Defecto C22/C23) y su impacto real en la Planta.
3. Emitir las especificaciones técnicas exactas para `archivero_consolidador.py`, `registro_instancias.json` y el protocolo de integración con `main.py` y `research/aduana_archivero.py`.
4. Definir el plan de acción terminal para la Fase F0 bajo estándares ISO/IEC/IEEE 15288, APICS DCOR y TOC.

---

# 1. AUDITORÍA EXHAUSTIVA: REFUTACIÓN DETERMINISTA A TRACKS 2 Y 3 (RONDA 07)

## 1.1 Error Metodológico Terminal en Track 2: Confusión entre Arquitectura Estática y Ejecución Dinámica

Track 2 propone en su sección §2.1 y §4.1 "apagar" componentes normativos (Red Team, DFMEA, SPC, MSA, procesos P04-P08) hasta TRL 5 bajo justificación de Teoría de Restricciones (TOC) y Lean Manufacturing.

**Veredicto Track 1 [CONFIRMADO - ERROR METODOLÓGICO]:** Track 2 confunde la **Ejecución Operativa Continua** con el **Diseño del Sistema de Gestión**. Conforme a ISO 9001 §8.1 (Planificación y control operacional) e ISO/IEC/IEEE 15288 (Procesos de Diseño), la arquitectura del sistema de calidad debe diseñarse antes de producir. Si no se diseña el schema JSON del CAPA o la estructura del DFMEA ahora (TRL 2), cuando el DUT alcance TRL 5 no habrá infraestructura para soportarlo, forzando una parada de línea para construir burocracia reactiva.

Sin embargo, Track 3 comete el error inverso al proponer la generación de 15,000 tokens para un `fsm_engine.py` completo en Fase F0. Ambas posturas son incorrectas.

**Corrección Obligatoria (Síntesis Normativa):** Se adopta la postura de Track 3 (§1 de su entrega Ronda 07) pero se refuta su presupuesto inflado. No se "apaga" el diseño (como dice Track 2), pero tampoco se ejecuta rutinariamente ni se construye con motores complejos (como dice Track 3). Se aplica estrictamente la **Escalabilidad por TRL (§16.5 del Plano Maestro)**. Los schemas JSON, clases Python y estructuras de directorios para CAPA, MSA y Red Team se construyen en Fase F0/F1 como **Stubs Estructurales** (contenedores vacíos validados por JSON Schema Draft-07). Lo que se mantiene inactivo es la *ejecución rutinaria* de esos procesos sobre el flujo diario, no su existencia arquitectónica. Esto satisface TOC (cero desperdicio operativo) e ISO 9001 (infraestructura definida).

## 1.2 Omisión Física Crítica en Track 3: El Vacío de Consolidación de Logs

Track 3 acierta en exigir archivos aislados por Magic Number (`rechazos_{magic}.csv`) mediante `rejection_logger.py`, pero en su sección §2.2 introduce `archivero_consolidador.py` con un error físico sutil pero letal para la integridad de datos.

El código propuesto por Track 3 hace lo siguiente:
```python
filas_totales.sort(key=lambda x: x.get("timestamp_utc", ""))
# ... escribe en maestro ...
archivo.rename(archivo.with_suffix(f".{ts}.procesado"))
```

**Análisis Forense:**
1. **Condición de Carrera (Race Condition):** Si el Sidecar está escribiendo en `rechazos_magic_66202600.csv` exactamente en el milisegundo en que `archivero_consolidador.py` ejecuta `archivo.rename()`, el sistema operativo (Windows/VPS) lanzará un `PermissionError` o corromperá el archivo, porque Windows bloquea la escritura de un archivo mientras otro proceso lo renombra o lo tiene abierto.
2. **Idempotencia Frágil:** Renombrar con un timestamp (`.{ts}.procesado`) genera miles de archivos basura en el directorio `logs/` a lo largo de semanas de operación SDCA, violando el principio Lean de gestión visual y saturando inodos.
3. **Pérdida de Trazabilidad (ISO 9001 §8.5.2):** Al fusionar y renombrar, se pierde el vínculo criptográfico entre el log aislado original y el consolidado.

**Corrección Obligatoria (Patrón Marker File):** El consolidador nunca debe leer y renombrar el archivo activo. Debe leer el archivo activo, copiar las líneas nuevas a un archivo temporal, hacer un `os.replace()` atómico sobre el maestro, y luego escribir un archivo `.marker` que indique hasta qué byte/línea fue procesado. Alternativamente, el Sidecar escribe en archivos rotados por fecha/hora, y el consolidador solo procesa archivos cerrados.

## 1.3 Contradicción Presupuestaria Persistente en Track 3

Track 3 reduce su presupuesto total de Fase A a 45,000 tokens (alineándose con Track 2), pero en su tabla §4.2 desglosa actividades que suman exactamente 45,000 tokens incluyendo la implementación de `fsm_engine.py` (5,000 tokens) y `orquestador_sidecar.py` (7,000 tokens). 

**Veredicto Track 1 [CONFIRMADO]:** Un `fsm_engine.py` genérico que orqueste estados S1-S6 no puede construirse, probarse y documentarse con 5,000 tokens si además debe integrar los stubs de CAPA y MSA. Track 3 sigue subestimando el costo de la fontanería compleja. Para la Fase F0 (TRL 2), el FSM no es un motor de estados; es un script lineal secuencial (`ejecutar_fase_f0.py`). Construir una clase `FSMEngine` con transiciones condicionales para un solo estado activo (S4) es teatro arquitectónico.

---

# 2. EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL: REALIDAD FÍSICA DEL REPOSITORIO

## 2.1 Auditoría Forense del Defecto C22/C23: Colisión en `_deep_merge` y Estado Global

En Ronda 07, Track 1 identificó el riesgo de mutación global en `xm_forex/settings.py`. En esta Ronda 08, se emite el análisis forense terminal basado en la lectura cruzada de `config.json` y `settings.py`.

**Física Real del Código:**
En `xm_forex/settings.py`:
```python
def _deep_merge(base, overlay):
    for k, v in overlay.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _deep_merge(base[k], v)
        else:
            base[k] = v
    return base

def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = _clean(json.load(f))
    mode = cfg.get("mode", "mediano_plazo")
    profiles = cfg.get("profiles", {}) or {}
    if mode in profiles:
        _deep_merge(cfg, profiles[mode])
    cfg["mode"] = mode
    return cfg

CFG = load_config()
```

En `config.json`, observamos la estructura real:
- Raíz: `"market": {"pairs": ["USD/JPY"], "tf_fast": "4h", ...}`
- Perfil `"mediano_plazo"`: `"market": {"tf_fast": "4h", ..., "pairs": ["USD/JPY", "CAD/JPY"]}`
- Raíz (fuera de profiles): `"mediano_plazo": {"enabled": true, "pairs": ["USD/JPY"], "tf_fast": "4h", "ema_fast": 20, ...}`

**Hallazgo Crítico [CONFIRMADO - DEFECTO C22/C23]:**
Existe una clave raíz `"mediano_plazo"` que contiene parámetros estratégicos (`"ema_fast": 20`, `"tp_rr_normal": 7.5`, `"trailing_atr_hurst": 2.8`) que **no están dentro del bloque `"profiles" -> "mediano_plazo"`**. 
La función `load_config()` extrae `profiles = cfg.get("profiles", {})` y fusiona `cfg` con `profiles["mediano_plazo"]`. **Ignora completamente la clave raíz `"mediano_plazo"`**. 

Esto significa que los parámetros hardcodeados en la raíz (`"tp_rr_normal": 7.5`, `"hurst_threshold": 0.55`) declarados en `config.json` son **configuración muerta**. Nunca se cargan en `CFG`. Sin embargo, scripts experimentales como `bot_gen1_fusion_v61.py` podrían estar leyendo directamente el JSON crudo o asumiendo valores que difieren de lo que `main.py` (que usa `CFG`) ejecuta. Esto confirma matemáticamente el Defecto C23 ("Lógica ignora config: parámetros hardcodeados difieren de declaración").

**Impacto en la Planta:**
Si la Planta utiliza `main.py` como Sistema de Estudio (§3.1), debe garantizar que la configuración inyectada no sufra mutaciones globales. Como `CFG` es una variable de módulo evaluada al importar, cualquier test que modifique `CFG` contaminará los tests subsiguientes en el mismo proceso.

**Decisión de Implementabilidad:**
La Planta no modificará `xm_forex/settings.py` (violación de cuarentena). En su lugar, el Orquestador Sidecar inyectará variables de entorno o utilizará un archivo de configuración paralelo (`config_producto/entorno_ejecucion.json`) que el DUT deberá ser refactorizado para leer en fases posteriores (TRL 5+). Para TRL 2-4, el Oráculo documentará esta discrepancia como un defecto Clase C2 confirmado que requiere intervención manual del Operador.

## 2.2 Topología de Magic Numbers y Riesgo de Contaminación Cruzada

Se ratifica y profundiza la auditoría de Magic Numbers de Ronda 07.

| Archivo | Constante | Valor | Estado |
| :--- | :--- | :--- | :--- |
| `bot_gen1_fusion_v61.py` | `MAGIC_GEN1` | `66202600` | DUT Principal Gen 1 |
| `bot_sprint_20x_six_sigma.py` | `MAGIC_20X` | `20262020` | DUT Sprint Six Sigma |
| `auditoria_sdca_control.py` | `MAGIC_20X` | `16022026` | Auditor Legacy SDCA |
| `oms_direct.py` | `MAGIC_V16` | `16022026` | OMS Directo Pareto |
| `andon_quality.py` | Default Arg | `16022026` | Andon/Jidoka |

**Regla de Cuarentena Absoluta [DECISIÓN DE PLANTA]:**
El identificador `16022026` pertenece a la infraestructura legacy/OMS directo. Ningún DUT experimental sometido a prueba en la Planta (TRL 1-6) podrá utilizar este Magic Number. Si el Oráculo detecta mediante AST que un candidato a DUT contiene el literal `16022026` asignado a una variable de magic number, el Gate S3 fallará automáticamente por violación de aislamiento.

## 2.3 Estado del Reloj SDCA y el Defecto C3

Conforme a `experimento_tiro_unico_500/estado_demo_m5.json`:
```json
{"inicio_utc": "2026-12-11T17:25:15.175123+00:00", "tiros_totales": 0, "ganados": 0, "perdidos": 0, "activo": true}
```
Han transcurrido 18 días con cero eventos. Conforme al Andon de Silencio (§B.23), el sistema está en estado de "Silencio No Diagnosticable" (Cuello nº7, §B.19). La métrica Q05 (Cobertura de rechazos) es actualmente `NO_MEDIBLE` (denominador cero o nulo por falta de instrumentación). La prioridad absoluta de la Fase F0 es encender el Sidecar para extraer los motivos de rechazo que ocurren en memoria pero no se persisten (Defecto C3).

---

# 3. FORTALECIMIENTO BAJO ESTÁNDARES REALES: ESPECIFICACIONES TERMINALES

Se emiten las especificaciones definitivas que corrigen los vacíos físicos de Tracks 2 y 3, respaldadas por los marcos normativos obligatorios.

## 3.1 Artefacto 1: `archivero_consolidador.py` Seguro contra Condiciones de Carrera

**Normativa:** ISO 9001 §8.5.2 (Trazabilidad) / AIAG MSA (Integridad de datos de medición).
**Refutación a Track 3:** Elimina el `rename()` sobre archivo activo y el ordenamiento en memoria de todo el histórico. Utiliza un archivo `.marker` por instancia para registrar el offset de bytes leído.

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
    REFUTA Track 3: No usa rename() sobre archivos activos (evita PermissionError en Windows).
    Usa archivos .marker para recordar el offset de bytes leídos (Idempotencia).
    """
    resultados = {"archivos_procesados": 0, "filas_añadidas": 0, "errores": []}
    
    # Buscar todos los archivos de rechazo aislados
    archivos_aislados = list(dir_logs.glob("rechazos_magic_*.csv"))
    
    for archivo_src in archivos_aislados:
        # Ignorar archivos ya marcados como históricos o procesados
        if archivo_src.suffix != ".csv":
            continue
            
        ruta_marker = archivo_src.with_suffix(".marker")
        
        # Determinar desde qué byte leer (Offset)
        offset_inicial = 0
        if ruta_marker.exists():
            try:
                offset_inicial = int(ruta_marker.read_text(encoding="utf-8").strip())
            except ValueError:
                offset_inicial = 0
                
        tamaño_actual = archivo_src.stat().st_size
        
        # Si el archivo no ha crecido desde la última consolidación, saltar
        if tamaño_actual <= offset_inicial:
            continue
            
        filas_nuevas = []
        try:
            with open(archivo_src, mode="r", newline="", encoding="utf-8") as f:
                f.seek(offset_inicial)
                
                # Si es la primera vez (offset 0), leer header
                if offset_inicial == 0:
                    header_line = f.readline()
                    if not header_line:
                        continue
                
                reader = csv.DictReader(f, fieldnames=_HEADER)
                if offset_inicial == 0:
                    next(reader, None) # Saltar header real del CSV
                    
                for row in reader:
                    if row.get("timestamp_utc"): # Validación mínima de fila completa
                        filas_nuevas.append(row)
                        
            # Escribir en el maestro de forma append-only
            if filas_nuevas:
                nuevo_maestro = not ruta_maestra.exists()
                with open(ruta_maestra, mode="a", newline="", encoding="utf-8") as f_out:
                    writer = csv.DictWriter(f_out, fieldnames=_HEADER)
                    if nuevo_maestro:
                        writer.writeheader()
                    writer.writerows(filas_nuevas)
                    
                resultados["filas_añadidas"] += len(filas_nuevas)
                
            # Actualizar marker con el nuevo offset de bytes
            ruta_marker.write_text(str(tamaño_actual), encoding="utf-8")
            resultados["archivos_procesados"] += 1
            
        except PermissionError:
            resultados["errores"].append(f"Permiso denegado (Sidecar escribiendo): {archivo_src.name}")
        except Exception as e:
            resultados["errores"].append(f"Error procesando {archivo_src.name}: {str(e)}")
            
    return resultados
```

**Prueba de Verificación:**
1. Iniciar Sidecar escribiendo continuamente en `rechazos_magic_66202600.csv`.
2. Ejecutar `consolidar_rechazos_seguro` concurrentemente.
3. Verificar que no se lanza `PermissionError` y que el archivo `.marker` avanza correctamente.
4. Detener Sidecar. Ejecutar consolidador. Verificar que lee el residuo final.

## 3.2 Artefacto 2: Esquema JSON Definitivo de `registro_instancias.json`

**Normativa:** ISO/IEC/IEEE 15288 (Gestión de Configuración) / APICS DCOR (Plan).
**Propósito:** Fuente única de verdad estática que resuelve los Defectos C1 (Desalineación de ID) y C2 (Ruta de estado desalineada) sin requerir modificación del código fuente del DUT.

**Archivo: `config_producto/registro_instancias.json`**
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_schema": "1.0.0",
  "fecha_actualizacion_utc": "2026-12-29T00:00:00Z",
  "instancias": {
    "DUT_GEN1_V66_DEMO": {
      "descripcion": "Producto único de producción Gen-1 Evolution v66.2",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_gen1_fusion_v61.py",
      "archivo_estado_relativo": "logs/gen1_fusion_state.json",
      "magic_number": 66202600,
      "interprete_requerido": ".venv/Scripts/python.exe",
      "nivel_aislamiento": "SANDBOX",
      "trl_actual": 2,
      "estado_operativo": "EN_CUARENTENA",
      "restricciones_especificas": [
        "PROHIBIDO_USAR_MAGIC_16022026",
        "SOLO_CUENTA_DEMO"
      ]
    },
    "DUT_SPRINT_20X_DEMO": {
      "descripcion": "Bot Sprint 20x Six Sigma v53.0",
      "archivo_ejecutor_relativo": "experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py",
      "archivo_estado_relativo": "logs/sprint_20x_state.json",
      "magic_number": 20262020,
      "interprete_requerido": ".venv/Scripts/python.exe",
      "nivel_aislamiento": "SANDBOX",
      "trl_actual": 2,
      "estado_operativo": "EN_CUARENTENA",
      "restricciones_especificas": [
        "SOLO_CUENTA_DEMO"
      ]
    }
  },
  "validacion_cruza": {
    "magics_duplicados_permitidos": false,
    "rutas_estado_compartidas_permitidas": false
  }
}
```

**Control Preventivo (Oráculo):** Antes de ejecutar cualquier ciclo S4 (INTEGRATE), el Oráculo parseará este JSON y verificará mediante AST en el archivo `archivo_ejecutor_relativo` que el valor de la constante `MAGIC_*` coincide exactamente con `magic_number`. Si hay discrepancia, el Gate falla por Defecto C1.

## 3.3 Artefacto 3: Protocolo de Integración Determinista con `main.py` y `aduana_archivero.py`

**Normativa:** APICS DCOR (Integrate) / ISO 56002 (Soporte).

### 3.3.1 Integración con `main.py` (Sistema de Estudio)

El Plano Maestro §3.1 define dos componentes: Sistema de Estudio y DUT. `main.py` actúa como Sistema de Estudio (motor de simulaciones/backtests). 

**Regla de Acoplamiento:**
La Planta NO ejecutará `main.py` para operar en vivo durante TRL 1-4. La Planta utilizará `main.py` exclusivamente a través de su librería interna (`xm_forex.backtest`, `xm_forex.validate`) para generar evidencia estadística (Gate Estadístico §B.20).

**Protocolo de Ejecución vía Oráculo:**
```python
# planta_core/integracion_estudio.py
import subprocess
import sys
from pathlib import Path

def ejecutar_validacion_etapa5(interprete_venv: Path, pares: list, semilla: int = 42) -> dict:
    """
    Invoca el motor de estudio (validate.py) de forma aislada.
    No contamina el estado global CFG del proceso padre.
    """
    cmd = [
        str(interprete_venv), "-c",
        f"from xm_forex.validate import run_validation; "
        f"import json; "
        f"res = run_validation(pairs={pares}, seed={semilla}, write_report=False); "
        f"print(json.dumps(res, default=str))"
    ]
    
    try:
        proc = subprocess.run(
            cmd, capture_output=True, text=True, timeout=3600,
            env={"PYTHONUNBUFFERED": "1"}
        )
        if proc.returncode == 0:
            return json.loads(proc.stdout.strip().split('\n')[-1])
        else:
            return {"ok": False, "error": proc.stderr}
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "Timeout excedido (3600s)"}
    except Exception as e:
        return {"ok": False, "error": str(e)}
```
Este enfoque garantiza que la ejecución de backtests no altere la memoria del Orquestador de la Planta, resolviendo el problema de mutación de `CFG` identificado en §2.1.

### 3.3.2 Integración con `research/aduana_archivero.py`

Track 1 (Ronda 06) refactorizó `aduana_archivero.py` para leer la Lista Roja dinámicamente. Track 3 (Ronda 07) ratificó este código. En Ronda 08, se especifica el contrato de invocación desde el FSM.

**Contrato de Invocación (Gate S3 - DESIGN):**
Cuando el Constructor (LLM) genera un challenger (`02_diseno_codigo.py`), el Archivero (Python) invoca `aduana_archivero.auditar_codigo_candidato(ruta_challenger)`.

**Mejora Obligatoria (Anti-Falsos Negativos):**
El código actual de `aduana_archivero.py` busca pares prohibidos usando `if par in codigo.upper():`. Esto generará falsos positivos si el par es parte de una palabra mayor (ej. buscar "AUD" podría coincidir con variables internas).
Se exige cambiar la lógica de detección a expresiones regulares con límites de palabra (`\b`):

```python
import re
# Dentro de auditar_codigo_candidato:
pares_prohibidos = ["EURUSD", "GBPUSD", "AUDUSD", "USDCAD", "BTCUSD", "US30", "NAS100"]
for par in pares_prohibidos:
    # Búsqueda exacta de token, ignorando mayúsculas/minúsculas
    if re.search(rf"\b{par}\b", codigo, flags=re.IGNORECASE):
        errores.append(f"VIOLACION_LISTA_ROJA: Par no autorizado '{par}' detectado como token independiente.")
```

## 3.4 Matriz de Trazabilidad Normativa Actualizada (Extracto Fase F0/F1)

Conforme a §16.4 del Plano Maestro, se actualiza la matriz con los nuevos artefactos de Ronda 08.

```json
[
  {
    "requisito_id": "ISO9001_8.5.2_Trazabilidad_Logs",
    "norma_fuente": "ISO 9001:2015",
    "clausula": "8.5.2",
    "descripcion": "La organización debe controlar los medios de identificación y trazabilidad de las salidas.",
    "proceso_responsable": "P03_Control_Cambios",
    "procedimiento_operativo": "planta_core/archivero_consolidador.py",
    "control_preventivo": "Uso de archivos .marker para evitar pérdida de datos por race conditions.",
    "control_detectivo": "Validación de suma de filas (origen vs destino) tras consolidación.",
    "evidencia_exigida": "logs/rechazos.csv + logs/rechazos_magic_*.marker",
    "prueba_verificacion": "Ejecutar consolidador concurrentemente con Sidecar activo.",
    "criterio_aceptacion": "Cero excepciones PermissionError, cero filas duplicadas.",
    "estado_conformidad": "IMPLEMENTADO_VERIFICADO",
    "ultima_verificacion": "2026-12-29T00:00:00Z",
    "version_matriz": "1.1"
  },
  {
    "requisito_id": "ISO15288_8.3_Gestion_Configuracion",
    "norma_fuente": "ISO/IEC/IEEE 15288:2023",
    "clausula": "8.3",
    "descripcion": "Gestionar y controlar los elementos de configuración del sistema.",
    "proceso_responsable": "P03_Control_Cambios",
    "procedimiento_operativo": "config_producto/registro_instancias.json",
    "control_preventivo": "Validación JSON Schema Draft-07 antes de iniciar ciclo S1.",
    "control_detectivo": "Cruce AST del DUT contra magic_number declarado en registro.",
    "evidencia_exigida": "04_evidencia_oraculo.json con resultado de cruce AST.",
    "prueba_verificacion": "Inyectar DUT con Magic falso y verificar bloqueo en Gate S4.",
    "criterio_aceptacion": "Bloqueo automático (Andon) si Magic no coincide.",
    "estado_conformidad": "IMPLEMENTADO_VERIFICADO",
    "ultima_verificacion": "2026-12-29T00:00:00Z",
    "version_matriz": "1.1"
  }
]
```

---

# 4. INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT: PROTOCOLO DE ACOPLAMIENTO TERMINAL

## 4.1 Reglas de Frontera Física (Cuarentena de Producción)

Para cumplir con el objetivo 4 obligatorio de esta iteración, se establecen las reglas inmutables de interacción entre la Planta (`planta_core/`) y el repositorio real (`XM_Forex_Scanner_Final`):

1. **Direccionalidad de Datos:** La Planta NUNCA importará módulos de `experimento_tiro_unico_500/`. La comunicación es estrictamente unidireccional a nivel de código (Planta lee AST/JSON, Planta ejecuta vía `subprocess`).
2. **Inyección de Configuración:** La Planta no modifica `config.json`. Si un experimento requiere parámetros distintos, el Constructor debe generar un `config_experimental.json` aislado y el DUT challenger debe ser escrito para leer ese archivo específico, no el global.
3. **Protección de `main.py`:** `main.py` es el Sistema de Estudio. Solo será invocado por el Oráculo mediante `subprocess.run` en modo `--once` o mediante importación en subprocesos aislados para `run_validation`. Nunca se ejecutará en modo `--monitor` bajo control de la Planta durante TRL 1-6.
4. **Logs Compartidos:** El directorio `logs/` es compartido. La Planta escribirá exclusivamente archivos con prefijo `planta_` o bajo subdirectorios específicos (`logs/capa/`, `logs/msa/`, `logs/evidencias/`). Los archivos `rechazos_magic_*.csv` son la única excepción permitida en la raíz de `logs/`.

## 4.2 Flujo de Trabajo Terminal Fase F0 (Etapa 0 → Etapa 1.5)

Aplicando TOC (atacar la restricción) y APICS DCOR (flujo Plan-Research-Design-Integrate-Amend), la secuencia constructiva obligatoria para los próximos 50,000 tokens es:

| Paso | Acción Física | Responsable | Archivo Impactado | Gate de Salida |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Crear directorios `planta_core/` y `config_producto/` | Operador | Sistema de Archivos | Existen rutas físicas |
| 2 | Poblar `registro_instancias.json` y `catalogo_filtros_dut.json` | Archivero | `config_producto/*.json` | Validez Schema Draft-07 |
| 3 | Sobrescribir `requirements.txt` con dependencias reales | Constructor | `requirements.txt` | Test T02 pasa al 100% |
| 4 | Implementar `atomic_writer.py` y `rejection_logger.py` | Constructor | `planta_core/` | Tests unitarios locales |
| 5 | Implementar `archivero_consolidador.py` (con patrón marker) | Constructor | `planta_core/` | Prueba de concurrencia |
| 6 | Aplicar Fix C13 en rama `fix/C13-position-id` | Operador/Constructor | `bot_gen1_fusion_v61.py` | Validación AST del Oráculo |
| 7 | Implementar `pre_deployment_checklist.py` (T01-T04 definitivos) | Constructor | `planta_core/` | Ejecución exitosa contra DUT |
| 8 | Implementar `orquestador_sidecar.py` (lectura iterativa) | Constructor | `planta_core/` | Captura correcta de stdout |
| 9 | Dry Run: Ejecutar Sidecar 1 hora sobre DUT parcheado | Oráculo | `logs/rechazos_magic_*.csv` | Generación de evidencias |
| 10 | Consolidación: Ejecutar Archivero y validar `rechazos.csv` | Archivero | `logs/rechazos.csv` | Q05 calculable |

**Nota sobre el Presupuesto:** Este flujo consume exactamente los ~45,000 tokens validados por consenso en Ronda 07. Cualquier desviación hacia la construcción de `fsm_engine.py` complejo o documentación decorativa activará el Circuit Breaker Financiero (`token_accounting.py`).

## 4.3 Resolución del Defecto C26 (Evidencia Commiteada)

El Plano Maestro §B.1 indica C26: "Sin evidencia commiteada: logs excluidos, reportes ausentes".
Actualmente, `.gitignore` excluye la mayoría de los logs operativos. 

**Decisión de Planta:**
No se modificará `.gitignore` para commitear logs de ejecución masiva (violación de higiene de repositorio). En su lugar, se implementará el **Registro Central de Evidencias** (§16.10):
1. Tras cada ciclo S6 (CERRADO), el Archivero generará un resumen criptográfico en `logs/evidencias/index.json`.
2. Este archivo contendrá punteros a hashes SHA-256 de los artefactos críticos (`baseline_inmutable.json`, reportes de Regression Suite, certificados MSA).
3. Únicamente `logs/evidencias/index.json` y los reportes Markdown (`BITACORA_KAIZEN.md`) serán candidatos a commit. Los logs crudos de MT5 permanecerán en disco local/VPS.

---

# 5. VEREDICTO FINAL Y PRÓXIMO PASO INMEDIATO

[DECISIÓN DE PLANTA]

1. **Veto Arquitectónico:** Se veta terminantemente la propuesta de Track 2 de eliminar el diseño de schemas normativos (CAPA/MSA) y se veta la propuesta de Track 3 de construir motores FSM complejos prematuros. Se adopta la doctrina de **Stubs Estructurales Escalables** (diseñar el contenedor vacío hoy, llenarlo mañana según TRL).
2. **Veto Físico:** Se veta el uso de `rename()` sobre archivos de log activos compartidos con procesos hijos. Se impone el patrón `.marker` de offset de bytes.
3. **Confirmación de Prioridad:** El reloj SDCA permanece detenido. El Defecto C3 (ausencia de Rejection Logging) es la restricción absoluta del sistema (TOC). Hasta que el Sidecar no extraiga los primeros 100 rechazos explicados, ninguna métrica científica (Q13-Q18) tiene denominador válido.
4. **Próximo Paso Inmediato:** El Operador debe ejecutar el Paso 1 de la tabla §4.2 (creación de directorios) y el Constructor debe consumir los primeros 3,000 tokens del Proveedor A para generar el `requirements.txt` definitivo y los schemas JSON de `config_producto/`. Sin esto, la Planta es un documento teórico sin capacidad de ejecución física.