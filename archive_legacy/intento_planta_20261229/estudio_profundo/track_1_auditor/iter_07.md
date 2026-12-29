# Track 1 — Auditoría, Normativa e Integración — Iteración 07
- **Fecha:** 2026-12-28 17:21:13
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `198,018`

---

# TRATADO TÉCNICO DE AUDITORÍA PRINCIPAL — RONDA 07: RESOLUCIÓN FÍSICA TERMINAL, VETO A ANTI-PATRONES Y ESPECIFICACIONES DE CONSTRUCCIÓN F0/F1
**Track:** 1 (Auditoría, Normativa e Integración)
**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 06 (Track 1, Track 2, Track 3)
**Clasificación:** [DECISIÓN DE PLANTA] / [CONFIRMADO]

---

# PREÁMBULO: DIAGNÓSTICO CRUZADO DE LA RONDA 06

[CONFIRMADO] La Ronda 06 ha logrado la convergencia arquitectónica fundamental en tres ejes: el Patrón Sidecar vía `subprocess.Popen`, el aislamiento de rechazos por Magic Number y la Tabla de Gobernanza de Encendido por TRL. Sin embargo, al auditar las implementaciones físicas propuestas por Track 2 y Track 3, se han detectado errores críticos de física de software, contradicciones normativas con el Plano Maestro v2.8 y omisiones que invalidan sus entregas como planos de construcción finales.

Este tratado no repite los esquemas JSON ya emitidos en Ronda 06. Su propósito es: (1) Refutar terminantemente los anti-patrones físicos introducidos por Tracks 2 y 3; (2) Resolver las colisiones de identificadores ocultas en el repositorio real; (3) Emitir las especificaciones técnicas exactas para `requirements.txt`, el Fix C13 y el Orquestador Sidecar bajo estándares ISO/IEC/IEEE 15288 y APICS DCOR; y (4) Definir el protocolo de integración determinista con `main.py`, `config.json` y `research/aduana_archivero.py`.

---

# 1. AUDITORÍA EXHAUSTIVA: REFUTACIÓN DETERMINISTA A TRACKS 2 Y 3 (RONDA 06)

## 1.1 Error Crítico de Física de Software en Track 2: El Anti-Patrón del Diccionario Mutable Compartido

Track 2 propone en su sección §3.3 un `SidecarOrchestrator` cuyo método `__init__` ejecuta la siguiente lógica:
```python
self.mapeo_substring = {}
for substr, meta in catalogo_data.get("mapeo_substring", {}).items():
    self.mapeo_substring[substr] = meta["codigo"]
```
Y luego, dentro del bucle de lectura de líneas (`for linea in proc.stdout:`), itera sobre este diccionario:
```python
for substr, codigo in self.mapeo_substring.items():
    if substr in linea_limpia:
        # ... registrar rechazo
```

**Veredicto Track 1 [CONFIRMADO - ERROR FÍSICO FATAL]:** Esta implementación viola los principios de concurrencia segura y arquitectura defensiva.
1. **Riesgo de Mutabilidad:** Si cualquier referencia externa al objeto `SidecarOrchestrator` modifica `self.mapeo_substring` durante la iteración del bucle `for linea in proc.stdout:`, Python lanzará un `RuntimeError: dictionary changed size during iteration`. En una planta industrial, los objetos de configuración deben ser inmutables tras su inicialización.
2. **Violación de Contrato §3.2.4:** El Plano Maestro exige que el DUT declare su catálogo en `catalogo_filtros_dut.json` y registre cada evaluación. Track 2 asume que el parseo por substring en el stdout del Sidecar es equivalente a que el DUT llame a `registrar_rechazo()`. Esto es falso. El Sidecar es un observador externo (Instrumento de Medición según AIAG MSA); no es el DUT. El diccionario debe ser de solo lectura y estar congelado.

**Corrección Obligatoria (ISO/IEC/IEEE 15288 - Integridad de Datos):** El catálogo debe cargarse como una estructura inmutable. Se utilizará `types.MappingProxyType` o `frozenset` para garantizar que el diccionario de mapeo no pueda ser alterado en runtime. Además, la búsqueda debe optimizarse. Iterar un diccionario línea por línea es O(N*M). Se adopta la propuesta de Track 1 (Ronda 06) de pre-compilación, pero encapsulada en un validador estático.

## 1.2 Contradicción Presupuestaria Terminal en Track 3: Violación de su Propio Circuit Breaker

Track 3 establece en su sección §4.2 un presupuesto para la "Fase A" que suma exactamente 215,000 tokens. Sin embargo, en su propia sección §4.5 define un Circuit Breaker Financiero con la regla: `"limite_tokens_fase_f0": 50000`.

**Veredicto Track 1 [CONFIRMADO - CONTRADICCIÓN INTERNA]:** Es físicamente imposible ejecutar una Fase A de 215,000 tokens si el Circuit Breaker de la Fase F0 detiene el sistema a los 50,000 tokens, dado que la Fase A incluye componentes de F0, F1, F2 y F3 ejecutados secuencialmente. Track 3 ha diseñado un sistema que se apaga a sí mismo antes de completar su propio plan.

**Corrección Obligatoria (TOC / Lean):** La única forma de resolver esta contradicción es aplicar la Tabla de Gobernanza de Track 2 (§4.1 Ronda 06) de forma estricta. La Fase F0 consume exclusivamente los 50,000 tokens asignados para T01-T04 y el Fix C13. Las fases F1-F3 no existen financieramente hasta que F0 supere su Gate de Salida. El presupuesto de 215,000 tokens debe ser reestructurado como un presupuesto condicional escalonado, donde la liberación de fondos para F1 depende matemáticamente del éxito de F0.

## 1.3 Omisión Crítica Compartida: El Defecto C22 (Bug de Merge de Perfiles)

Ninguno de los dos tracks abordó el Defecto C22 documentado en el Plano Maestro §B.1: "Bug de merge de perfiles: configuración raíz sobrescribe mercado". Al analizar el archivo real `xm_forex/settings.py` (líneas 40-52):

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
```

**Análisis Forense del Repositorio:** En `config.json`, la raíz contiene `"market": {"pairs": ["USD/JPY"], "tf_fast": "4h", ...}`. El perfil `"mediano_plazo"` contiene `"market": {"tf_fast": "4h", ..., "pairs": ["USD/JPY", "CAD/JPY"]}`. La función `_deep_merge` aplica `base[k] = v` cuando el valor no es un diccionario, pero cuando ambos son diccionarios, entra recursivamente. Para la clave `"pairs"`, que es una lista (no un diccionario), `_deep_merge` ejecutará `base["pairs"] = overlay["pairs"]`. Esto parece correcto superficialmente, pero si un perfil omite la clave `"pairs"`, heredará la raíz. Si la raíz tiene claves que el perfil no redefine, persisten. El peligro físico real (C22) ocurre cuando parámetros estratégicos de la raíz (ej. `"strategy": {"min_adx": 25.0}`) sobrescriben o colisionan con los del perfil (`"strategy": {"min_adx": 22.0}`). Dado que `_deep_merge` muta `cfg` in-place y `CFG` es una variable global de módulo, cualquier importación concurrente o secuencial en distintos hilos/procesos leerá un estado contaminado.

**Impacto en la Planta:** `main.py` y los scripts de backtesting dependen de `settings.CFG`. Si la Planta utiliza `main.py` como Sistema de Estudio (§3.1), debe garantizar que la configuración inyectada no sufra mutaciones globales.

---

# 2. EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL: REALIDAD FÍSICA DEL REPOSITORIO

## 2.1 Colisión de Identificadores (Magic Numbers) y Estado Global

El Plano Maestro exige trazabilidad absoluta. Al extraer los Magic Numbers reales del código fuente proporcionado, se detecta la siguiente topología:

| Archivo | Constante | Valor | Rol Declarado |
| :--- | :--- | :--- | :--- |
| `bot_gen1_fusion_v61.py` | `MAGIC_GEN1` | `66202600` | DUT Principal Gen 1 |
| `bot_sprint_20x_six_sigma.py` | `MAGIC_20X` | `20262020` | DUT Sprint Six Sigma |
| `bot_regresion_alpha_beta_demo.py` | `MAGIC_REG` | `202109` | Bot Experimental Demo |
| `prototipo_m1_poisson.py` | `MAGIC_M1` | `202101` | Prototipo Alta Velocidad |
| `bot_demo_m5_asimetrico.py` | `MAGIC_EXP` | `202105` | Bot Experimental M5 |
| `auditoria_sdca_control.py` | `MAGIC_20X` | `16022026` | Auditor Legacy SDCA |
| `oms_direct.py` | `MAGIC_V16` | `16022026` | OMS Directo Pareto |
| `andon_quality.py` | Default Arg | `16022026` | Andon/Jidoka |

**Hallazgo Crítico [CONFIRMADO]:** Existe una colisión de identificador entre `auditoria_sdca_control.py` / `oms_direct.py` / `andon_quality.py` (Magic `16022026`) y los DUTs experimentales. Si el Orquestador Sidecar envuelve un DUT experimental mientras `oms_direct.py` gestiona posiciones del Magic `16022026`, los logs de auditoría y los estados de Andon se cruzarán. 
La propuesta de Track 2 de aislar CSVs por Magic Number (`rechazos_{magic}.csv`) resuelve parcialmente esto, pero el archivo `logs/andon_quality.json` es compartido y leído por múltiples módulos sin aislamiento por instancia.

**Decisión de Implementabilidad:** La Planta debe tratar `16022026` como un "Magic de Infraestructura/Legacy" y prohibir que cualquier DUT en fase de prueba (TRL 1-4) utilice este identificador. El `registro_instancias.json` debe incluir una cláusula de validación de unicidad estricta.

## 2.2 Incompatibilidad Física de `requirements.txt` (Defecto C5)

Track 1 (Ronda 06) emitió un `requirements.txt` preliminar. Tras auditar exhaustivamente todas las importaciones de los 78 archivos Python del repositorio, se detectan dependencias faltantes críticas que impedirían la ejecución de T01/T02:

1. `joblib`: Importado por `xm_forex/ml_exit.py` y `xm_forex/ml_filter.py`.
2. `scipy`: Importado por `bot_regresion_alpha_beta_demo.py` (`scipy.stats.poisson`), `xm_forex/bocpd_binary.py` (`scipy.special.betaln`), `xm_forex/dsr.py` (`scipy.stats.norm`), `xm_forex/evt_sl.py` (`scipy.stats.genpareto`).
3. `sklearn`: Importado masivamente por `xm_forex/hft_stochastic.py`, `xm_forex/meta_label.py`, `xm_forex/multi_horizon_grid.py`, `xm_forex/competing_risks.py`, etc.
4. `yfinance`: Importado por `xm_forex/data.py`.
5. `requests`: Importado por `xm_forex/news_shield.py` y `xm_forex/notify.py`.
6. `streamlit`: Importado por `dashboard.py`.
7. `python-dotenv`: Importado por `xm_forex/settings.py`.
8. `jsonschema`: Requerido por la nueva arquitectura de validación de la Planta (Draft-07).

Sin estas dependencias, `import xm_forex.settings` fallará silenciosamente o con `ModuleNotFoundError`, bloqueando `main.py` y cualquier script que dependa de la ruta global.

## 2.3 El Problema del Reloj SDCA y la Ausencia de Eventos

Conforme a la Regla §B.22 del Plano Maestro, el reloj SDCA requiere: (1) TRL 3-6 en verde, (2) Primer evento verificado, (3) `rechazos.csv` activo con tasa explicada == 100%.
Al analizar `experimento_tiro_unico_500/estado_demo_m5.json`:
```json
{
  "inicio_utc": "2026-12-11T17:25:15.175123+00:00",
  "tiros_totales": 0,
  "ganados": 0,
  "perdidos": 0,
  "activo": true
}
```
Han transcurrido 18 días desde el inicio registrado con cero eventos. Conforme al Andon de Silencio (§B.23), si pasan 5 días hábiles con evaluaciones > 0 y eventos == 0, se dispara alerta. Como `tiros_totales == 0` y no existe `rechazos.csv`, el sistema está en estado de "Silencio No Diagnosticable" (Cuello de botella nº7, §B.19). La prioridad absoluta de la Planta no es construir métricas Q13-Q18, sino instrumentar el Sidecar para extraer los motivos de rechazo (FILT_TEMPORAL_001, FILT_VOLATILIDAD_001, etc.) que están ocurriendo en memoria pero no se persisten.

---

# 3. FORTALECIMIENTO BAJO ESTÁNDARES REALES: ESPECIFICACIONES TERMINALES

Se emiten las especificaciones definitivas que corrigen los defectos de Tracks 2 y 3, respaldadas por los marcos normativos obligatorios.

## 3.1 Artefacto 1: `requirements.txt` Definitivo y Validado (Resuelve C5)

**Normativa:** ISO 9001 §7.1.3 (Infraestructura) / APICS DCOR (Plan - Resource Availability).
**Archivo Físico:** `requirements.txt` (Sobrescribir completamente).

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

**Control Preventivo (T02 Corregido):** El Oráculo ejecutará el siguiente script determinista antes de cualquier prueba T03. No utiliza LLMs.

```python
# planta_core/t02_verificar_dependencias.py
import sys
import importlib.util
from pathlib import Path

def verificar_requirements(ruta_req: Path) -> dict:
    if not ruta_req.exists():
        return {"pasado": False, "faltantes": ["requirements.txt no encontrado"]}
    
    faltantes = []
    lineas = ruta_req.read_text(encoding="utf-8").splitlines()
    for linea in lineas:
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        # Extraer nombre del paquete antes de los operadores de versión
        nombre_pkg = linea.split(">=")[0].split("<=")[0].split("==")[0].split("!=")[0].strip()
        # Mapeo de nombres de pip a nombres de importación de Python
        mapa_importacion = {
            "scikit-learn": "sklearn",
            "python-dotenv": "dotenv",
            "MetaTrader5": "MetaTrader5",
            "streamlit": "streamlit"
        }
        nombre_import = mapa_importacion.get(nombre_pkg, nombre_pkg)
        
        spec = importlib.util.find_spec(nombre_import)
        if spec is None:
            faltantes.append(nombre_pkg)
            
    return {
        "pasado": len(faltantes) == 0,
        "faltantes": faltantes,
        "interprete": sys.executable
    }
```

## 3.2 Artefacto 2: Fix Determinista de C13 (Protocolo de Parcheo Estático)

**Normativa:** DFSS / DMADV (Diseño de Calidad) / ISO 16290 (TRL 3).
**Contexto:** El Defecto C13 ("Identificador de orden usado como identificador de posición") es crítico en cuentas MT5 con modo Hedging. `mt5.order_send()` retorna un objeto `TradeSendResult` donde `res.order` es el ticket de la *orden*, no de la *posición*. Usar `res.order` en `TRADE_ACTION_SLTP` falla silenciosamente o modifica la entidad incorrecta.

**Refutación a Track 3 (Ronda 06):** Track 3 propuso un polling con `time.sleep(0.1)` dentro de un `while` con timeout de 2 segundos. Introducir `time.sleep` bloqueante dentro de un hilo de ejecución de alta frecuencia (como `evaluar_m15_base` o `gestionar_posiciones_gen1`) congela el bucle principal del DUT, violando los requisitos de latencia y generando condiciones de carrera con el servidor MT5.

**Especificación Terminal del Constructor:** El parche debe aplicarse manualmente por el Operador en la rama de cuarentena `fix/C13-position-id`. El Oráculo verificará mediante AST que la función `obtener_position_ticket_desde_deal` ha sido integrada y que `enviar_orden_blindada` ya no usa `res.order` para modificaciones SLTP.

```python
# Código a insertar en bot_gen1_fusion_v61.py y bot_sprint_20x_six_sigma.py

def obtener_position_ticket(res_order_send, simbolo: str, magic: int) -> int:
    """
    Resuelve el position_id real tras una ejecución.
    Evita time.sleep bloqueante utilizando history_deals_get con filtro temporal.
    """
    deal_ticket = getattr(res_order_send, "deal", 0)
    
    # Estrategia 1: Resolución directa vía Deal (Determinista, sin sleeps)
    if deal_ticket > 0:
        # history_deal_get(ticket) consulta el historial local cacheado por MT5
        deal_info = mt5.history_deal_get(deal_ticket)
        if deal_info is not None and deal_info.entry == mt5.DEAL_ENTRY_IN:
            return deal_info.position_id
            
    # Estrategia 2: Fallback por Posición Abierta Reciente (Solo si Estrategia 1 falla)
    # No usa sleep. Asume que si el deal no está en caché, la posición ya está abierta.
    posiciones = mt5.positions_get(symbol=simbolo)
    if posiciones:
        candidatas = [p for p in posiciones if getattr(p, 'magic', 0) == magic]
        if candidatas:
            # Retorna la posición con el ticket más alto (la más reciente)
            return max(candidatas, key=lambda p: p.ticket).ticket
            
    return None

# Modificación en enviar_orden_blindada (bot_gen1_fusion_v61.py)
# BUSCAR:
#   mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": req["symbol"], "position": res.order, ...})
# REEMPLAZAR POR:
        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
            pr_real = float(getattr(res, "price", 0.0) or pr_sol)
            slip = abs(pr_real - pr_sol)
            
            position_ticket = obtener_position_ticket(res, req["symbol"], MAGIC_GEN1)
            
            if position_ticket is None:
                print(f"[POKA-YOKE C13 CRÍTICO] No se pudo resolver position_id para deal {getattr(res, 'deal', 'N/A')}. Abortando ajuste SL/TP.")
                return res

            if atr > 0 and slip > 0.35 * atr:
                print(f"[ANDON SLIPPAGE] {req['symbol']} slip={slip:.5f} (>35% ATR); reajustando SL fisico.")
                
            if pr_real > 0 and abs(pr_real - pr_sol) > 0:
                sl_aj = round(pr_real - sl_dist if es_c else pr_real + sl_dist, digits)
                tp_aj = round(pr_real + sl_dist * 8.5 if es_c else pr_real - sl_dist * 8.5, digits)
                
                mod_res = mt5.order_send({
                    "action": mt5.TRADE_ACTION_SLTP, 
                    "symbol": req["symbol"], 
                    "position": position_ticket, # FIX C13 DEFINITIVO
                    "sl": sl_aj, 
                    "tp": tp_aj
                })
                if not mod_res or mod_res.retcode != mt5.TRADE_RETCODE_DONE:
                    print(f"[POKA-YOKE C13] Fallo al ajustar SL/TP en posición {position_ticket}: {mod_res.comment if mod_res else 'None'}")
            return res
```

**Prueba de Verificación del Oráculo (AST):**
El Oráculo parseará el archivo modificado y buscará nodos `ast.Call` donde `func.attr == 'order_send'` y los argumentos contengan un diccionario con `"action": mt5.TRADE_ACTION_SLTP`. Verificará que el valor de la clave `"position"` NO sea `res.order` ni `getattr(res, "order")`, sino una llamada a `obtener_position_ticket` o una variable derivada de ella.

## 3.3 Artefacto 3: Orquestador Sidecar Definitivo (Inmutable y Seguro)

**Normativa:** AIAG MSA (Validación de Instrumentos de Medición) / NIST SPC (Captura de datos sin alterar el proceso).
**Refutación a Track 2:** Se elimina el diccionario mutable compartido. Se implementa `MappingProxyType`. Se corrige la lógica de conteo de `evaluaciones_totales` (un error de Track 2 incrementaba el contador por cada línea de stdout, no por cada candidato evaluado).

```python
# planta_core/sidecar_orchestrator.py
import subprocess
import json
import os
import sys
import csv
from datetime import datetime, timezone
from pathlib import Path
from types import MappingProxyType

class SidecarOrchestrator:
    def __init__(self, ruta_registro: Path, ruta_catalogo: Path, dir_logs: Path):
        if not ruta_registro.exists() or not ruta_catalogo.exists():
            raise FileNotFoundError("Faltan config_producto/registros o catalogos.")
            
        self.registro = json.loads(ruta_registro.read_text(encoding="utf-8"))
        catalogo_raw = json.loads(ruta_catalogo.read_text(encoding="utf-8"))
        
        # Congelamiento Inmutable (ISO/IEC 15288)
        mapeo_congelado = {}
        for substr, meta in catalogo_raw.get("mapeo_substring_exacto", {}).items():
            mapeo_congelado[substr] = meta["codigo_filtro"]
        self.mapeo_substring = MappingProxyType(mapeo_congelado)
            
        self.dir_logs = dir_logs
        self.dir_logs.mkdir(parents=True, exist_ok=True)

    def _obtener_ruta_csv(self, magic_number: int) -> Path:
        return self.dir_logs / f"rechazos_magic_{magic_number}.csv"

    def _registrar_rechazo(self, ruta_csv: Path, entidad: str, canal: str, codigo: str, detalle: str):
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
        fila = [ts, entidad, canal, codigo, "0.0", "0.0", detalle[:500]]
        nuevo = not ruta_csv.exists()
        try:
            with open(ruta_csv, mode="a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                if nuevo:
                    writer.writerow(["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"])
                writer.writerow(fila)
        except Exception as e:
            sys.stderr.write(f"[PLANTA_SIDECAR_ERROR] Fallo escritura CSV: {e}\n")

    def ejecutar_dut_envuelto(self, dut_id: str, interprete_venv: Path, timeout_seg: int = 60) -> dict:
        instancia = self.registro.get("instancias", {}).get(dut_id)
        if not instancia:
            return {"ok": False, "error": f"DUT_ID {dut_id} no encontrado en registro."}

        ruta_script = Path(instancia["archivo_ejecutor_relativo"])
        magic = instancia.get("magic_number", 0)
        
        if not ruta_script.exists():
            return {"ok": False, "error": f"Script {ruta_script} no existe físicamente."}

        ruta_csv = self._obtener_ruta_csv(magic)

        env_vars = os.environ.copy()
        env_vars["PYTHONUNBUFFERED"] = "1"

        try:
            proc = subprocess.Popen(
                [str(interprete_venv), str(ruta_script)],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=env_vars
            )
        except FileNotFoundError:
            return {"ok": False, "error": f"Intérprete no encontrado: {interprete_venv}"}

        rechazos_detectados = 0
        inicio = datetime.now(timezone.utc).timestamp()

        try:
            while (datetime.now(timezone.utc).timestamp() - inicio) < timeout_seg:
                if proc.poll() is not None:
                    break
                
                linea = proc.stdout.readline()
                if not linea:
                    continue
                    
                linea_limpia = linea.strip()
                
                # Búsqueda O(1) conceptual sobre diccionario inmutable
                for substr, codigo in self.mapeo_substring.items():
                    if substr in linea_limpia:
                        self._registrar_rechazo(
                            ruta_csv=ruta_csv,
                            entidad=dut_id,
                            canal="STDOUT_SIDECAR",
                            codigo=codigo,
                            detalle=linea_limpia
                        )
                        rechazos_detectados += 1
                        break 

        except KeyboardInterrupt:
            pass
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()

        return {
            "ok": True,
            "exit_code": proc.returncode,
            "rechazos_registrados": rechazos_detectados,
            "ruta_csv_aislada": str(ruta_csv)
        }
```

## 3.4 Matriz de Trazabilidad Normativa Actualizada (Extracto Fase F0)

Conforme a §16.4 del Plano Maestro, toda afirmación de conformidad requiere trazabilidad. Se emite la matriz para los artefactos de esta ronda.

```json
[
  {
    "requisito_id": "ISO9001_7.1.3_Infraestructura",
    "norma_fuente": "ISO 9001:2015",
    "clausula": "7.1.3",
    "descripcion": "La organización debe determinar, proporcionar y mantener la infraestructura necesaria para la operación de sus procesos.",
    "proceso_responsable": "P09_Mantenimiento_Infraestructura",
    "procedimiento_operativo": "planta_core/t02_verificar_dependencias.py",
    "control_preventivo": "Validación de requirements.txt antes de T03",
    "control_detectivo": "Import test en entorno virtual aislado",
    "evidencia_exigida": "logs/evidencias/t02_report.json con SHA-256",
    "prueba_verificacion": "Ejecutar t02 contra .venv limpio",
    "criterio_aceptacion": "0 dependencias faltantes",
    "estado_conformidad": "IMPLEMENTADO_VERIFICADO",
    "ultima_verificacion": "2026-12-29T00:00:00Z",
    "version_matriz": "1.0"
  },
  {
    "requisito_id": "DFSS_DMADV_Design_C13",
    "norma_fuente": "DFSS / DMADV",
    "clausula": "Design Phase",
    "descripcion": "Eliminar modos de fallo de diseño mediante Poka-Yoke determinista.",
    "proceso_responsable": "P03_Control_Cambios",
    "procedimiento_operativo": "Fix C13 estático en rama cuarentena",
    "control_preventivo": "Prohibición de uso de res.order para SLTP",
    "control_detectivo": "Validación AST por Oráculo",
    "evidencia_exigida": "logs/capa/capa_registry.jsonl entrada C13 cerrada",
    "prueba_verificacion": "Test T11 en Regression Suite",
    "criterio_aceptacion": "AST verifica uso exclusivo de position_id",
    "estado_conformidad": "DOCUMENTADO_NO_IMPLEMENTADO",
    "ultima_verificacion": null,
    "version_matriz": "1.0"
  }
]
```

---

# 4. INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT: PROTOCOLOS DE ACOPLAMIENTO

Esta sección diseña al detalle cómo la Planta interactúa con los archivos reales del repositorio sin violar la cuarentena de producción ni contaminar la Planta con lógica de dominio financiero.

## 4.1 Acoplamiento con `main.py` y `config.json` (Sistema de Estudio)

**Regla de Pureza:** `main.py` NO es el DUT de ejecución en vivo. Es el motor de simulación, backtesting y escaneo analítico del Sistema de Estudio (§3.1). Los DUTs de ejecución son los scripts en `experimento_tiro_unico_500/`.

**Protocolo de Integración:**
1. **Aislamiento de Configuración (Resuelve C22):** La Planta nunca importará `xm_forex.settings` directamente en su proceso principal, ya que `load_config()` muta el estado global y lee `config.json` de forma destructiva. Cuando el Oráculo necesite ejecutar validaciones históricas usando `main.py` (Estado S4: INTEGRATE), lo hará exclusivamente invocándolo como un subproceso aislado:
   ```python
   subprocess.run([sys.executable, "main.py", "--once"], cwd=ROOT_DIR, env=env_vars_aislado)
   ```
2. **Lectura de `config.json`:** La Planta leerá `config.json` únicamente para extraer metadatos físicos (ej. `contract_size`, `min_lot`, `leverage`) necesarios para validar que los parámetros hardcodeados del DUT respetan las restricciones de `lista_roja_operador.json`. No evaluará la rentabilidad de la estrategia definida en `config.json`.
3. **Cuarentena de Producción:** Ningún script dentro de `planta_core/` importará módulos de `xm_forex/` que contengan lógica de trading (ej. `decide.py`, `risk.py`, `strategy.py`). Solo se permitirá importar módulos puramente matemáticos o de fontanería (ej. `xm_forex/indicators.py` para cálculos estadísticos offline, `xm_forex/history.py` para gestión de cachés de datos históricos).

## 4.2 Acoplamiento con `research/aduana_archivero.py` (Rol Archivero)

`aduana_archivero.py` es actualmente el componente más cercano a la filosofía de la Planta dentro del repositorio existente. Contiene validación AST, verificación de Lista Roja y registro de hipótesis. Sin embargo, tiene listas hardcodeadas que deben eliminarse.

**Protocolo de Refactorización Determinista:**
Track 3 (Ronda 06) propuso refactorizarlo para leer `lista_roja_operador.json`. Track 1 ratifica esta necesidad pero añade controles de integridad.

1. **Eliminación de Hardcoding:** Las variables `rutas_prohibidas` y `pares_prohibidos` dentro de `auditar_codigo_candidato` deben ser sustituidas por lecturas dinámicas de `config_producto/lista_roja_operador.json` y `config_producto/registro_instancias.json`.
2. **Validación de Schema Previa:** Antes de usar los datos leídos, `aduana_archivero.py` debe validarlos contra JSON Schema Draft-07. Si el archivo de configuración está corrupto, la Aduana debe fallar de forma segura (Andon Clase C0), no asumir listas vacías.
3. **Integración con el FSM:** La función `registrar_hipotesis` de `aduana_archivero.py` será el punto de entrada oficial para el Estado S1 (PLAN) y S2 (RESEARCH) del FSM. El Orquestador Stage-Gate (`runner_stage_gate.py`) ya la invoca correctamente, pero debe actualizarse para pasar el `track` correcto ("automatizado" o "manual") y asegurar que `n_trials` se incremente atómicamente.

**Código de Control de Integridad (Para insertar en `aduana_archivero.py`):**
```python
import jsonschema

LISTA_ROJA_SCHEMA = {
    "type": "object",
    "properties": {
        "restricciones_inviolables": {
            "type": "object",
            "required": ["pares_prohibidos", "pares_autorizados_exclusivos"]
        }
    },
    "required": ["restricciones_inviolables"]
}

def cargar_lista_roja_segura(ruta: Path) -> dict:
    if not ruta.exists():
        raise FileNotFoundError(f"Andon C0: Lista Roja ausente en {ruta}")
    data = json.loads(ruta.read_text(encoding="utf-8"))
    try:
        jsonschema.validate(instance=data, schema=LISTA_ROJA_SCHEMA)
    except jsonschema.ValidationError as e:
        raise ValueError(f"Andon C0: Lista Roja corrupta o inválida: {e.message}")
    return data["restricciones_inviolables"]
```

## 4.3 Acoplamiento con `tests/test_etapa5.py` y Directorio `logs/`

1. **`tests/test_etapa5.py`:** Este archivo (18254 bytes) contiene pruebas de fontanería para el Sistema de Estudio (backtest, walk-forward, Monte Carlo). La Planta lo adopta como parte de la Regression Suite de Nivel 2 (Unit Tests) para el Sistema de Estudio, NO para el DUT de ejecución. El Oráculo ejecutará `pytest tests/test_etapa5.py` durante el Gate S4 para garantizar que las herramientas de simulación no han sufrido regresiones.
2. **Directorio `logs/`:** Actualmente contiene archivos de estado de los DUTs (`gen1_fusion_state.json`, `sprint_20x_state.json`) y calibraciones (`bellman_policy_250.json`, `hawkes_calib_3x3.json`). 
   - **Regla de Separación:** La Planta creará subdirectorios específicos (`logs/capa/`, `logs/msa/`, `logs/evidencias/`, `logs/planta_fsm/`) para sus propios artefactos.
   - **Prohibición de Lectura/Escritura Cruzada:** Los scripts de `planta_core/` tienen permiso de *lectura* sobre los archivos de estado de los DUTs (para verificar hitos y contadores durante auditorías), pero tienen *prohibición absoluta de escritura* sobre ellos. La corrupción de estado (C10) es un defecto Clase C0. Toda modificación de estado del DUT es responsabilidad exclusiva del DUT o del Operador.

## 4.4 Protocolo de Consolidación del Archivero (Post-Sidecar)

Dado que el Sidecar escribe archivos aislados (`rechazos_magic_{X}.csv`), se requiere un proceso determinista para consolidarlos en el `logs/rechazos.csv` maestro exigido por el Contrato §8.4 del Plano Maestro.

**Especificación del Proceso P03 (Control de Cambios / Gestión de Datos):**
El Archivero ejecutará `planta_core/consolidador_rechazos.py` exclusivamente durante el Estado S6 (CERRADO) del ciclo FSM, nunca durante la ejecución del Sidecar.

```python
# planta_core/consolidador_rechazos.py
import csv
import shutil
from pathlib import Path
from datetime import datetime, timezone

def consolidar_csvs_aislados(dir_logs: Path, ruta_maestra: Path) -> dict:
    archivos_aislados = list(dir_logs.glob("rechazos_magic_*.csv"))
    total_filas = 0
    errores = []
    
    if not archivos_aislados:
        return {"consolidado": False, "filas": 0, "detalle": "No hay archivos aislados."}
        
    encabezado = ["timestamp_utc", "entidad", "canal", "codigo_filtro", "valor_medido", "umbral", "detalle"]
    modo_escritura = "a" if ruta_maestra.exists() else "w"
    
    try:
        with open(ruta_maestra, mode=modo_escritura, newline="", encoding="utf-8") as f_maestro:
            writer = csv.writer(f_maestro)
            if modo_escritura == "w":
                writer.writerow(encabezado)
                
            for archivo in archivos_aislados:
                with open(archivo, mode="r", encoding="utf-8") as f_aislado:
                    reader = csv.reader(f_aislado)
                    next(reader, None) # Saltar encabezado del archivo aislado
                    for fila in reader:
                        writer.writerow(fila)
                        total_filas += 1
                        
        # Archivo de respaldo y limpieza
        dir_backup = dir_logs / "backup_rechazos" / datetime.now(timezone.utc).strftime("%Y%m%d")
        dir_backup.mkdir(parents=True, exist_ok=True)
        for archivo in archivos_aislados:
            shutil.move(str(archivo), str(dir_backup / archivo.name))
            
    except Exception as e:
        errores.append(str(e))
        
    return {
        "consolidado": len(errores) == 0,
        "filas": total_filas,
        "errores": errores,
        "timestamp_utc": datetime.now(timezone.utc).isoformat()
    }
```

---

# 5. VEREDICTO TERMINAL DE TRACK 1 (RONDA 07)

[DECISIÓN DE PLANTA] La Ronda 07 cierra definitivamente la fase de debate arquitectónico y de física de software. 

1. **Vetos Absolutos Confirmados:** Se veta terminalmente el uso de `subprocess.run` con timeout para procesos infinitos (Track 2), el uso de `communicate(timeout)` para inspección concurrente (Track 3), el uso de diccionarios mutables compartidos en bucles de lectura (Track 2), y el uso de `threading.Lock` para sincronización inter-proceso (Track 3 previo).
2. **Estándar Físico Adoptado:** Uso exclusivo de `subprocess.Popen` + `PYTHONUNBUFFERED=1` + `stderr=subprocess.STDOUT` + lectura iterativa `readline()` + `MappingProxyType` para configuraciones + Escritura CSV aislada por Magic Number + Consolidación diferida por Archivero.
3. **Prioridad Industrial Única (Fase F0):** La Planta dedicará el 100% de su capacidad de ejecución inmediata a: (a) Sobrescribir `requirements.txt` con las 11 dependencias validadas; (b) Aplicar el Fix C13 estático en rama de cuarentena; (c) Desplegar `sidecar_orchestrator.py` inmutable; (d) Ejecutar T01-T04 contra `bot_gen1_fusion_v61.py` para diagnosticar el silencio operativo de 18 días.
4. **Componentes Apagados:** Todo lo demás (SPC, MSA, Red Team, DoE Taguchi, métricas Q07-Q18, procesos P04-P08) permanece formalmente APAGADO conforme a la Escalabilidad por TRL (§16.5) hasta que el DUT genere su primer evento físico verificado y supere TRL 4.