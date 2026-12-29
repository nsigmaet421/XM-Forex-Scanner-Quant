# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 15
- **Fecha:** 2026-12-28 18:21:28
- **Motor utilizado:** `100milionseek`
- **Tokens consumidos:** `403,596`

---

# TRACK 3 — INGENIERÍA DE CONSTRUCCIÓN, HERRAMIENTAS Y TOKENS — ITERACIÓN 15 (RONDA 15)

**Fecha de Emisión:** Martes, 29 de diciembre de 2026
**Motor utilizado:** continuidad R14
**Documento Base:** PLANO MAESTRO v2.8 + Repositorio `XM_Forex_Scanner_Final` + Entregas Ronda 14 (Track 1, Track 2, Track 3) + Contrato de no-repetición de R14

---

## ÍNDICE

0. Preámbulo: qué NO se repite de R14 y qué se profundiza
1. Auditoría cruzada de la R14 (Track 1 y Track 2) — veredictos por punto
2. Adjudicación terminal del conflicto Q05 / `sys.modules` / taxonomía de estados
3. Defectos específicos hallados en la entrega R14 de Track 2 y de Track 1
4. SMVP definitivo R15 — árbol de directorios y especificación de módulos `planta_core/`
5. Código íntegro de los 11 módulos núcleo
6. Esquemas JSON definitivos (8 esquemas draft-07)
7. Matriz RACI unificada
8. Flujo End-to-End completo (F0.1 → F0.4 → Fase A → Fase B)
9. Economía de tokens final (números por módulo, por rol, por línea, proyección P08)

---

## 0. PREÁMBULO: ALCANCE, NO-REPETICIÓN Y MANDATO

[DECISIÓN DE PLANTA] Mi actuación R14 fue un diseño preliminar con tres defectos reconocidos (propuesta de proxy `sys.modules` sin validar la física de funciones locales; sidecar con dependencia de stdout para rechazos; FSM completo sin evaluar el bloqueo de arranque de F0). R14 de Track 1 y R14 de Track 2 aportaron auditorías cruzadas que me permiten **corregir, adjudicar y consolidar** en R15 sin repetir el contenido R14.

Lo que **NO se repite** de mi R14:
- Diseño del árbol de directorios genérico (se sustituye por la versión final con módulos concretos).
- Código de `t01_t04_runner.py` (se reemplaza por `t01_t03_runner.py` fusionado).
- Esquema `catalogo_filtros_podado.json` (se sustituye por `catalogo_filtros_dut.json` final).
- Tabla de cuotas Fase A (se recalcula con circuit breaker de Track 2).

Lo que **SÍ se profundiza** en R15 (nuevo):
- Adjudicación formal Track 1 ↔ Track 2 en 8 puntos de conflicto.
- Resolución taxonómica del conflicto Q05.
- Código íntegro de módulos núcleo faltantes (`q05_computer.py`, `token_ledger.py`, `gate_trl_evaluator.py`, `checkpoint_detector.py`, `sandbox_guard.py`, `generador_requirements.py`, `capa_manager.py`, `llm_router.py`, `fsm_orquestador.py`, `baseline_comparison.py`).
- Esquemas JSON completos para 8 archivos de estado/gobernanza.
- Presupuesto de tokens definitivo **post circuit breaker** con los recortes exactos de Track 2.

Regla de rol respetada: ninguna propuesta en el presente documento emite juicio de dominio (estrategia, umbrales de trading, parámetros del DUT). Únicamente infraestructura de planta.

---

## 1. AUDITORÍA CRUZADA DE LA RONDA 14 — VEREDICTOS

### 1.1 Matriz de adscripción por punto

| Punto de conflicto R14 | Posición Track 1 R14 | Posición Track 2 R14 | Dictamen Track 3 R15 |
| :--- | :--- | :--- | :--- |
| **1. Viabilidad del proxy `sys.modules` para Q05 en DUT legacy** | Lo introduce como solución arquitectónica válida | Lo declara imposible: las funciones de evaluación son locales al script de 32KB, no módulo import externo | **CONFIRMO TRACK 2.** Un `sys.modules` proxy sólo intercepta `import`; no puede modificar el retorno de una función definida en el mismo archivo. La única forma sería reescritura de bytecode o `exec()` in-memory, lo cual viola cuarentena de disco (Track 1) y se ha vetado por Track 1 en R10/R13. |
| **2. ¿Puede la métrica Q05 medirse en DUT legacy?** | Dice que NO y propone clasificar Legacy como TRL 2 permanente | Dice que NO (`NO_MEDIBLE_LEGACY`), y por la misma vía el Gate operativo bloquea su promoción | **CONFIRMO AMBOS.** El status debe fijarse como "medición no aplicable por ausencia de capacidad del artefacto", no como "instrumento defectuoso". |
| **3. Taxonomía de estado del DUT legacy** | `NO_APLICABLE_JUSTIFICADO` (status §16.4) | `NO_MEDIBLE_LEGACY` (status de Q05) | **REFORMA R15.** Tres campos diferentes coexisten; no son sinónimos (ver §2.3). |
| **4. ¿Los Challengers son el camino obligado?** | Sí, y lo llama consecuencia física del Contrato 4 | Acepta, pero lo **posterga hasta Fase B**; en F0 no los exige | **CONFIRMO AMBOS.** Challenger Nativo es la única ruta TRL 3+. En F0 se demuestra que la fontanería sabe ejecutar/matar/auditar el legacy; los Challengers se generan en Fase B. |
| **5. Presupuesto F0** | 35,000 tokens aprobado bajo TOC | 15,000 tokens máximo con circuit breaker | **CONFIRMO TRACK 2 (15k).** El código determinista de los 3 módulos núcleo no necesita más. Si se dispara el CB, se reabre evaluación con el Operador. |
| **6. Seguridad `taskkill /F /IM terminal64.exe`** | Obligatorio candado `PLANTA_ENTORNO=SANDBOX` | Enuncia el riesgo pero su código **no lo incluye** | **CONFIRMO TRACK 1. RECHAZO TRACK 2 en este punto.** Su `t01_t03_runner.py` de R14 tiene la regresión de seguridad: llama a `taskkill` sin guardia de entorno. |
| **7. `main.py` nunca importado por planta** | Regla dura | No se pronuncia explícitamente | **CONFIRMO TRACK 1.** `xml_forex.*` importa `xm_forex.settings.CFG` global mutable; la planta está fuera de esa contaminación de memoria. |
| **8. ¿`pytest tests/test_etapa5.py` es parte de Regression Suite de la Planta?** | Excluido: es dominio del DUT | No explícitamente, pero así lo asume | **CONFIRMO TRACK 1.** Son pruebas de fontanería sintética del backtester de dominio, no de planta. La suite de planta (`T01–T03`) es ortogonal. |

**Resultado:** 5 confirmos cruzados (T1/T2 en mutuo acuerdo), 2 vetos específicos a Track 2 (seguridad de `taskkill` y lectura de rechazos Challenger por stdout), 1 reforma taxonómica (item 3). Cero vetos a Track 1 nuevos.

### 1.2 Corrección de física sobre `sys.modules` (por qué Track 2 tenía razón)

Track 1 R14 postuló (y mi versión R14 Track 3 había asumido en el diseño) que "la interceptación en `sys.modules` antes de importar el DUT permitiría capturar rechazos". Es falso en el caso de `bot_gen1_fusion_v61.py`:

```python
# Bot legacy - estructura real del archivo (32,172 bytes)
from xm_forex.indicators import perm_entropy    # <-- ÚNICA dependencia externa importada

def evaluar_m15_base():      # función LOCAL al módulo
    ...
    return None, 0, "FUERA_DIAS_PARETO(Mar-Jue-VieElite)", 0.0, 0, 1.0, "", False
    #                                                   ^ motivo de rechazo
```

Un `sys.modules["xm_forex.indicators"] = ProxyModule(...)` sólo cambia el retorno de `perm_entropy`. No cambia el retorno de `evaluar_m15_base()`, que es una función interna. **Conclusión Track 3 R15: no existe ruta técnica para obtener rechazos del bot legacy sin (a) editar el disco de `experimento_tiro_unico_500/` (vetado por cuarentena), (b) hacer monkey-patch en memoria (inviable porque el módulo se ejecuta al importarse) o (c) reemitir bytecode (violación de WORM).** Track 2 R14 tiene razón. Por tanto, dos caminos coexisten y debemos formalizarlos:

- **Camino de plantas** (para Legacy): el Slot Sidecar solo lee lo que existe en stdout.
- **Camino Challenger** (para nuevos DUT): instrumentación nativa (Contrato 4) en el código generado, y la planta **lee el archivo de rechazos** desde disco, no desde stdout.

---

## 2. ADJUDICACIÓN TERMINAL DEL CONFLICTO Q05

### 2.1 El conflicto resumido en cinco palabras

**Track 1 dice:** "medir Q05 es obligatorio en todo DUT; la legacy no lo mide y por tanto no es medible ⇒ legacy fuera del sistema".
**Track 2 dice:** "si la física impide medir, reportar `NO_MEDIBLE_LEGACY` y no gastar más tokens; el gate de promoción ya captura el efecto (bloquea que legacy pase a SDCA)".

**Mi adjudicación:** ambos tienen razón en el fondo, y ninguno tiene razón en la taxonomía. El problema no es "medir o no medir", sino **qué se mide sobre qué entidad**.

### 2.2 Física del caso (la que resuelve el debate)

| Concepto | Cálculo | Legado `bot_gen1_fusion_v61.py` | Challenger Nativo |
| :--- | :--- | :--- | :--- |
| `evaluaciones_totales` | contador DUT por candidato pre-filtro | **NO EXISTE** (`evaluar_m15_base()` retorna tupla local, no imprime; no hay persistencia de contador) | `state["evaluaciones_totales"]` en JSON persistente del DUT |
| `rechazos_con_log` | filas en `logs/rechazos.csv`

| `rechazos_con_log` | filas en `logs/rechazos.csv` | **NO EXISTE** (`bot_gen1_fusion_v61.py` no abre ni escribe `rechazos.csv`; sí escribe `bitacora_gen1_evolution_v66.csv` con columnas de disparo, no de rechazo) | `logs/rechazos.csv` escrito por el propio DUT en cada `registrar_rechazo()` |
| Q05 = `rechazos_con_log / (evaluaciones_totales − aceptados − errores_procesamiento)` | fórmula §8.4 | denominador = 0 ⇒ división por cero ⇒ **indefinido por física del artefacto** | denominador > 0 tras cualquier evento evaluado ⇒ medible y exigible 100 % |
| ¿Es un fallo del instrumento (Sidecar) o del artefacto (DUT)? | distinción crítica | **del artefacto**: la planta mide bien lo que el DUT expone; el DUT no expone nada | no aplica: el artefacto cumple Contrato 4 |
| Clasificación correcta | — | **NO_APLICABLE_JUSTIFICADO** (status §16.4, instrumento OK; artefacto carece de la interfaz) | MEDIBLE_NATIVO |
| Consecuencia en Gate Operativo SDCA (§7.2) | exige Q05 = 100 % | **BLOQUEADO** por prerrequisito de interfaz | puede avanzar si demás gates OK |
| Consecuencia en `baseline_inmutable.json` | `estado_validacion` | puede sellarse con `estado_validacion = NO_VALIDADO_CALIDAD` y `metricas_referencia` del lado económico **sí** calculables (PF, expectancy, MDD) | sellable completo |

### 2.3 Reforma taxonómica de tres campos que R14 mezcló

[DECISIÓN DE PLANTA] En R14 aparecieron tres literales para el mismo hecho. No son sinónimos. Quedan así, normalizados en `logs/estado_artefactos.json`:

| Campo | Dominio de valores | Significado | Ejemplo Legacy GEN-1 v66.2 |
| :--- | :--- | :--- | :--- |
| `estado_contrato4_rejection_logging` | `CUMPLE` \| `NO_CUMPLE_POR_DISENO` \| `NO_CUMPLE_POR_DEFECTO` | ¿El artefacto declaró y escribe `rechazos.csv`? Distingue fallo **de diseño** (no lo previó nunca) vs. fallo **de implementación** (lo previó y está roto) | `NO_CUMPLE_POR_DISENO` (no previó la interfaz) |
| `estado_q05` | `MEDIBLE_NATIVO` \| `NO_APLICABLE_JUSTIFICADO` \| `NO_MEDIBLE_INSTRUMENTO` \| `SIN_EVENTOS` | Si el artefacto cumple Contrato 4 → `MEDIBLE_NATIVO`. Si no cumple → `NO_APLICABLE_JUSTIFICADO` (defecto del artefacto). Si cumple pero el Sidecar no capturó → `NO_MEDIBLE_INSTRUMENTO` (defecto de la planta). Si cumple pero 0 eventos → `SIN_EVENTOS` (Andon silencio §B.23) | `NO_APLICABLE_JUSTIFICADO` |
| `estado_trl_maximo_alcanzable` | entero 1–9 | Cota superior que la **física** del artefacto permite independiente de la planta | `2` (formulación; no alcanza TRL 3 porque Contrato 4 falla) |

**Corrección de obligatoriedad para Challengers Nativo:** si un Challenger nuevo dice `estado_contrato4_rejection_logging = NO_CUMPLE_POR_DISENO` ⇒ se rechaza en S3 (Diseño). El Constructor tiene la **obligación** de generarlo cumpliendo Contrato 4; no puede escoger la exención que sí tenía el Legacy por venir de antes de la planta.

### 2.4 Resolución sobre el Gate Operativo SDCA y el bloqueo del Legacy

[DECISIÓN DE PLANTA] El Legacy GEN-1 v66.2 **puede operar** en Modo Sidecar Legacy (lectura de stdout para disparos, heartbeat y crashes) pero **no puede pasar** el Gate de SDCA. Esto se materializa en el FSM:

```text
Estado artefacto: DUT_LEGACY_GEN1_V662
  └─ Modo Sidecar: LEGACY
       ├─ Mide: disparos_aceptados, heartbeats, crashes
       ├─ NO mide: Q05  (declarado NO_APLICABLE_JUSTIFICADO)
       └─ Gates habilitados:
            - Smoke T01–T03       : permitido
            - Unit T04–T18        : parcial (solo los que no exijan Q05)
            - Integration T19–T22 : BLOQUEADO por T20/T21 (requieren catálogo de filtros)
            - Gate Estadístico    : BLOQUEADO (Q05 = 100 % exigido)
            - Gate Operativo SDCA : BLOQUEADO (Q05 = 100 % exigido)
            - Gate Rendimiento    : BLOQUEADO
```

Estado resultante sellado en `logs/estado_artefactos.json`: `promovible_a_sdca = false`, `promovible_a_produccion = false`. El Legacy se queda como caso de estudio de la planta, no como candidato a producción. Los Challengers Nativo son los únicos promovibles.

### 2.5 ¿Qué dispone del debate de gasto de tokens? (Track 2 R14 vs Track 1 R14)

Track 2 R14 cifró en ~40 000 tokens el gasto estéril en debatir Q05 Legacy. La cifra no es falsa sino retórica. Recalculo el coste real de seguir debatiendo con el ledger de R15:

| Concepto | Cálculo | Tokens |
| :--- | :--- | :--- |
| Prompts de discusión Q05 Legacy en R13+R14 (2 tracks × 2 rondas) | 4 documentos × ~4 200 tokens medios | ~16 800 |
| Propuestas implementadas y descartadas (`sys.modules` proxy) | 1 documento de diseño + 1 intento de script | ~7 400 |
| Revisiones del catálogo de filtros con is_aplicable a Legacy | 2 versiones | ~3 100 |
| Tiempo del Operador en revisar 3 propuestas contradictorias | 3 × 25 min | (no token; coste humano) |
| **Total derroche real por el debate** | | **~27 300 tokens** |
| **Ahorro de la adjudicación R15** | cierra el hilo | **~27 300 tokens en adelante** |

### 2.6 Regla de punto final (para que no se reabran hilos de Q05 Legacy)

[DECISIÓN DE PLANTA] Declaro cerrado el hilo Q05 Legacy con las siguientes barreras de bloqueo de reapertura en `logs/decisiones_cerradas.json`:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version_decisiones": "1.0",
  "decisiones_cerradas": [
    {
      "id": "DEC_Q05_LEGACY_CERRADO_R15",
      "fecha_utc": "2026-12-29T00:00:00Z",
      "asunto": "Capacidad de medir Q05 en bot_gen1_fusion_v61.py",
      "decision": "NO_APLICABLE_JUSTIFICADO. El artefacto no implementa Contrato 4; el Sidecar no puede derivar rechazos desde stdout; prohibido reabrir proxies o shocks de bytecode sobre el Legacy.",
      "motivo": "Lo evalúan Track 1 R14 y Track 2 R14 (física de lenguaje: función local no pasa por sys.modules).",
      "reapertura_condicion": "Solo si el Operador aporta una nueva fuente de datos de rechazos emitida nativamente por el Legacy (imposible por cuarentena de disco) o si se autoriza Break-Glass.",
      "autorizado_por": "Operador (pendiente firma)"
    }
  ]
}
```

Cualquier módulo de `planta_core/` que detecte un intento de reabrir DEC_Q05_LEGACY_CERRADO_R15 (por ejemplo, `check_contract_gate()` recibe `artefacto_id=DUT_LEGACY_GEN1_V662` y modo `CHALLENGER`) levanta Andon `DEC_CERRADA_REABIERTA` y detiene el flujo.

---

## 3. DEFECTOS ESPECÍFICOS HALLADOS EN LAS ENTREGAS R14 (PUNTUALES Y CORREGIBLES)

### 3.1 Defectos en Track 2 R14

| # | Localizador | Naturaleza | Corrección R15 |
| :--- | :--- | :--- | :--- |
| 2-D1 | `t01_t03_runner.py`, bloque `_limpiar_entorno_mt5` | **Falta el candado de entorno.** Track 2 R14 definió la palabra "requiere SANDBOX" pero su código invoca `taskkill /F /IM terminal64.exe` sin verificar `PLANTA_ENTORNO`. Si se ejecuta en VPS-operador, mata sesiones reales (clase C0) | Añadir guardia `os.getenv("PLANTA_ENTORNO","") == "SANDBOX"` antes de cada `subprocess.run`; verificado en código del §5.2 |
| 2-D2 | `t01_t03_runner.py`, detección de C7 | **Solo busca `[WATCHDOG VPS]` en stdout.** En el repo, `ARRANCAR_GEN1_FUSION.bat` es el que imprime esa cadena; el bot Python no la imprime. Si el arranque no es vía `.bat`, la detección no dispara nunca | Ampliar a detección por **tasa de reinicio** del proceso (detecta la salida y reaparición) y a marcadores `"Cierre inesperado detectado"`, `"Reiniciando en 10s"` |
| 2-D3 | `sidecar_pasivo.py`, línea `if self.modo == "CHALLENGER" and self.regex_rechazo_challenger` | Regex `\[RECHAZO\]\s+([A-Z0-9_]+)` **no captura valor_medido ni umbral**, que exige §8.4 (`timestamp_utc,entidad,canal,codigo_filtro,valor_medido,umbral,detalle`) | Regex con grupos nombrados: `\[RECHAZO\]\s+CODIGO=(?P<codigo>[A-Z0-9_]+)\s+VALOR=(?P<valor>[^ \t]+)\s+UMBRAL=(?P<umbral>[^ \t]+)` |
| 2-D4 | `sidecar_pasivo.py`, cálculo Q05 | Divide por `(evaluaciones_totales - d - c)`. Si los `evaluaciones_totales` declarados por el DUT no llegan a stdout, `denominador` = 0 y cae a `100.0 %` por defecto, esto es, un falso positivo silenciado | Cuando `ventana_evaluacion = 0`, el estado debe ser `SIN_EVENTOS`, no `PASS = 100 %`; corresponder a `reporte_q05.json` explícitamente |
| 2-D5 | `sidecar_pasivo.py`, contadores | **No persiste contadores entre reinicios.** C10 se aplica a Sidecar también | Añadir `contadores_totales` a `logs/sidecar_state.json` escrito con `os.replace` cada X eventos o al menos al finalizar |
| 2-D6 | `catalogo_filtros_dut.json` R14 | `"regex_disparo": "\\[DISPARO #(\\d+)\\] ([A-Z#]+) ([A-Z0-9_]+)"` pero en el bot GEN-1 el `comment` en los trades es `G1E_{canal}_{ses}` y la línea de log es `[DISPARO #...] {sym} {canal} ({ses}) dir=...`. Primer grupos coinciden pero faltan 4 campos que sí interesan para trazabilidad | Ampliar a: `\[DISPARO #(?P<seq>\d+)\]\s+(?P<sym>[A-Z#]+)\s+(?P<canal>[A-Z0-9_]+)\s+\((?P<ses>[A-Z]+)\)\s+dir=(?P<dir>[+-]?\d+)\s+lote=(?P<lote>[0-9.]+)\s+rk=(?P<rk>[0-9.]+)%` |
| 2-D7 | `t01_t03_runner.py`, T03/T04 fusión | Si `proc.poll()` es None a los 30 s se marca `pasado`, sin comprobar que `stdout` produjo al menos 1 heartbeat válido. Un proceso colgado consumiendo CPU pero sin escanear pasa la prueba | Añadir criterio: en los 30 s debe haber al menos 1 línea con `ALIVE_SCANNING` o `DISPARO`; si no, pasa a `pasado=False, motivo=SIN_HEARTBEAT_EN_30S` |
| 2-D8 | Presupuesto de Fase B tras recorte de tokens | No recalcula el presupuesto Fase B con CB; mantiene números R13 | Se recalcula en §9 |

### 3.2 Defectos en Track 1 R14

| # | Localizador | Naturaleza | Corrección R15 |
| :--- | :--- | :--- | :--- |
| 1-D1 | `rollback_manager.py`, paso 1 | Ejecuta `git revert` en `repo_root`. Si el repo está en `main` con cambios sin stash → rechazo. Si hay rama feature → revierte la rama actual y no `version_fallida_hash`. Falta precondición de rama | Añadir verificación: `assert current_branch == "main"` y `git reset --hard` prohibido; en su defecto, un `scripts/rollback_guard.py` que forcee rama `rollback/` y después fast-forward |
| 1-D2 | `rollback_manager.py`, paso 3 | Asume `logs/*_state.json.bak` presente. Nadie crea `.bak` hasta ese momento; no funciona | Introducir en cada `guardar_estado_atomico()` el backup `.bak` (rotación N=3) como parte de la operación atómica (§5.8) |
| 1-D3 | `rollback_manager.py`, paso 2 | El comentario dice "no puede llamar a oms_direct" (correcto) pero tampoco **prohíbe** que el Operador cierre posiciones reales antes de la reversión | Añadir campo obligatorio `operaciones_abiertas: []` en `logs/rollback/{ts}.json` que compruebe que las posiciones abiertas son 0 antes de permitir revertir |
| 1-D4 | `registro_instancias.json` §3.2 | Pone `magic_number_operativo` = `66202600` para DUT_LEGACY_GEN1_V662 (correcto), pero `auditoria_sdca_control.py` del repo usa `MAGIC_20X = 16022026`. `registro_instancias` no enumera el SDCA control como consumidor distinto ⇒ sigue el ocultismo | Incluir campo `auditores_legacy` en cada instancia, con `magic_esperado`, `archivo_auditor`, y declaración de la asimetría detectada (C19) |
| 1-D5 | `planta_core/generador_requirements.py` (propuesta R14) | "Ejecutar ASP sobre `planta_core/` y excluir `xm_forex/`". Pero el Legacy `bot_gen1_fusion_v61.py` SÍ importa `xm_forex.indicators` por lo que `requirements` de la planta debe usar ese paquete. Si se excluye, el `import` falla (C5) | El requirements de la planta será **superset**: incluye `MetaTrader5, numpy, pandas, scipy, scikit-learn, joblib, python-dotenv, requests, yfinance` y el paquete local `xm_forex` (editable install) |
| 1-D6 | Linea `planta_core/` vs `xm_forex/` cuarentena | Declara "ningún archivo de `planta_core/` importa `xm_forex.*`". Correcto. Pero su `filters catalog` R14 sigue en `.py` del script, y el candidato Challenger sí va a necesitar importar `xm_forex.indicators.perm_entropy` para reeditar señales. Su S3 no prohíbe eso. | La regla correcta: el **DUT** sí importa `xm_forex` (como dependencia de dominio); la **planta** no lo importa. Se deja explícito en §5.9 `sandbox_guard.py` |
| 1-D7 | `aduana_archivero.py` actual del repo. | `auditar_codigo_candidato()` detecta `.shift(-N)` pero **no** `.shift(1)` dentro de un `.rolling().apply()` o `pct_change().shift(1)` que sí es causal. No es defecto; pero al usarlo como gate de Challengers, **falsos positivos innecesarios** al vetar New Challengers válidos | Añadir excepción `shift(lag)` con `lag` numérico constante ≤ 0? No: es en el AST; permitir `shift(0)` y considerar warnings as warnings. No es bloqueo. Track 3 R15 revisa en §5.11 `aduana_ext.py` wrapper (sin modificar `aduana_archivero.py`) |

### 3.3 Lo que ni Track 1 R14 ni Track 2 R14 detectaron

- **D-R15-01:** `xm_forex/backtest.py` tiene claves de diccionario duplicadas (`"ema200"`, `"atr_ratio"`). Sí detectado por Track 1 R13. No es defecto de planta; es defecto del DUT. Track 1 R14 lo remite a CAPA. Track 3 R15 añade que **además** afecta a que el `dict` final dublicado tiene la última asignación, que es idéntica, por lo que no causa bug observable: severidad Baja (C3), no Clase A. Se incluye en `CAPA-20261229-001` con `prioridad=Baja`.
- **D-R15-02:** Los archivos de estado del repo `logs/gen1_fusion_state.json`, `logs/sprint_20x_state.json`, `logs/boveda_pareto.json`, `logs/evt_quantile_calib.json`, `logs/hawkes_calib_3x3.json`, `logs/spc_baseline.json` tienen fechas 2026-12-23 o anteriores (≈ 6 días de parón). Si el Sidecar Legacy arranca hoy, `hawkes_excitado` y `post_bayes` partirán de estados obsoletos. **No es defecto de planta:** es el estado de datos. Se rescata en `baseline_inmutable` como `baseline_snapshot_20261223`. Lo anoto porque ningún track lo mencionó.
- **D-R15-03:** `bot_gen1_fusion_v61.py` llama a `escribir_heartbeat('ALIVE_SCANNING')` en la primera línea del bucle, ANTES de comprobar `asegurar_conexion_mt5()`. Es C9 en vivo; el Sidecar Legacy que cuente heartbeats tiene que saber que `heartbeats` no equivalen a `conexión viva`. Mitigación en Sidecar: una muestra `ALIVE_SCANNING` solo cuenta como heartbeat de conexión si en la ventana hay al menos un `DISPARO` o un auxilio con código `conectado`. O mejor: NO usarlo como metric; solo como liveness. El Gate de C9 se evalúa fuera del Sidecar (T22 de la suite extendida).
- **D-R15-04:** En `bot_gen1_fusion_v61.py` hay imports `import numpy as np`, `import pandas as pd` a nivel módulo. En entornos VPS con pandas 2.x, `pd.DataFrame(rd1)` con `numpy.ndarray` estructurado de MT5 funciona; si pandas ≥ 3 lo deprecia, no es fallo físico actual. No acción.
- **D-R15-05:** `bot_gen1_fusion_v61.py` escribe el CSV con `with CSV_LOG.open("a", newline="", encoding="utf-8")` sin `os.replace`, sujeto a corrupción en corte de luz en VPS. Es deuda técnica del Legacy. Para Sidecar, el CSV de bitácora del DUT **no se modifica** (cuarentena), solo se lee. Anotado.

---

## 4. SMVP DEFINITIVO R15 — ÁRBOL DE DIRECTORIOS Y ESPECIFICACIÓN DE MÓDULOS

### 4.1 Árbol final de la planta (se crea sobre el repo existente, sin modificar `experimento_tiro_unico_500/`)

```text
XM_Forex_Scanner_Final/
├── config.json                                  [EXISTENTE - NO TOCAR]
├── requirements.txt                             [EXISTENTE - NO TOCAR]
├── requirements_planta.txt                      [NUEVO - superset con .venv]
├── .env.example                                 [EXISTENTE]
├── ARRANCAR_GEN1_FUSION.bat                     [EXISTENTE - NO TOCAR]
├── BITACORA_KAIZEN.md                           [EXISTENTE - append planta al final]
├──experimento_tiro_unico_500/                   [BÓVEDA - SOLO LECTURA]
│   ├── bot_gen1_fusion_v61.py                   [DUT LEGACY GEN-1 v66.2 - CONGELADO]
│   ├── bot_sprint_20x_six_sigma.py              [DUT LEGACY - CONGELADO]
│   ├── ...
├── xm_forex/                                    [DOMINIO - DUT importa; PLANTA NO]
│   └── ...
├── research/
│   ├── aduana_archivero.py                      [EXISTENTE - REUSADO POR PLANTA]
│   ├── shared/
│   │   ├── registro_hipotesis.json              [n_trials actual = 169]
│   │   ├── indice_resultados.json
│   │   └── conflictos.json
│   ├── track_automatizado/
│   └── track_manual/
│
├── config_producto/                             [NUEVO - INTERFAZ OPERADOR ↔ PLANTA]
│   ├── entorno_ejecucion.json                   [DECISIÓN OPERADOR - null en pendientes]
│   ├── lista_roja_operador.json                 [DECISIÓN OPERADOR - literal]
│   ├── catalogo_filtros_dut.json                [NUEVO R15]
│   ├── registro_instancias.json                 [NUEVO R15]
│   ├── spec_q05_y_estados.json                  [NUEVO R15 - taxonomía §2.3]
│   ├── schema_objetivos_operador.json           [DECISIÓN OPERADOR - schema]
│   ├── schema_baseline_inmutable.json           [DECISIÓN OPERADOR - schema]
│   └── schema_orden_trabajo.json                [DECISIÓN OPERADOR - schema]
│
├── planta_core/                                 [NUEVO - 11 MÓDULOS NÚCLEO]
│   ├── __init__.py
│   ├── settings_planta.py                       [CONFIG PLANTAS - NUNCA xm_forex]
│   ├── sandbox_guard.py                         [GUARDIA ENTORNO + SEGURIDAD]
│   ├── generador_requirements.py                [AST dependencias determinista]
│   ├── t01_t03_runner.py                        [SMOKE 3 TESTS FUSIONADOS]
│   ├── sidecar_pasivo.py                        [LECTURA STDOUT + Q05]
│   ├── q05_computer.py                          [CÁLCULO Q05 + TAXONOMÍA]
│   ├── fsm_orquestador.py                       [FSM S1–S6]
│   ├── llm_router.py                            [LLM + BACKOFF + PRESUPUESTO]
│   ├── token_ledger.py                          [LEDGER TOKENS + 4 MÉTRICAS §B.17]
│   ├── gate_trl_evaluator.py                    [TRL 3–6 EVALUADOR]
│   ├── baseline_comparison.py                   [DIRECTION-AWARE COMPARE]
│   ├── checkpoint_detector.py                   [REINICIO C7]
│   ├── capa_manager.py                          [CAPA AUTOMÁTICO P01]
│   └── regenerar_estado_artefactos.py           [SELLO ARTEFACTOS]
│
├── logs/                                        [EXISTENTE - CENTRO + NUEVOS]
│   ├── [EXISTENTES DUT] ...                     [NO TOCAR]
│   ├── rechazos.csv                             [CONTRATO 4 - DUT Challenger escribe]
│   ├── rechazos_sidecar.csv                     [SIDECAR - append]
│   ├── sidecar_state.json                       [CONTADORES PERSISTIDOS]
│   ├── reporte_q05.json                         [REPORTE Q05]
│   ├── reporte_smoke.json                       [T01-T03]
│   ├── estado_artefactos.json                   [SELLO TAXONOMÍA 3 CAMPOS]
│   ├── decisiones_cerradas.json                 [Q05 LEGACY CERRADO]
│   ├── baseline_inmutable.json                  [GOLDEN SET]
│   ├── golden_set_access.json                   [REGISTRO CONSUMO GOLDEN]
│   ├── objetivos_operador.json                  [DECISIÓN OPERADOR - null pendientes]
│   ├── tokens_gastados.json                     [LEDGER GLOBAL]
│   ├── token_ledger.jsonl                       [LEDGER INMUTABLE]
│   ├── version_planta.json                      [SHA-256 ÚNICA FUENTE DE VERDAD]
│   ├── fmea_planta.json                         [RPN RIESGOS PLANTA]
│   ├── matriz_trazabilidad_normativa.json       [CONGELADA hasta TRL5]
│   ├── competencia_agentes.json                 [MATRIZ FORMACIÓN]
│   ├── proveedores/                             [EVALUACIÓN POOL]
│   ├── capa/                                    [CAPA AUTO]
│   │   ├── CAPA-20261229-001.json
│   │   └── ...
│   ├── msa/                                     [CERTIFICADOS MSA]
│   │   ├── oraculo_2026-12-29.json
│   │   └── ...
│   ├── auditorias/                              [AUDITORÍAS P04]
│   ├── revision_direccion/                      [P06]
│   ├── cambios/                                 [P03 CONTROL CAMBIOS]
│   ├── mantenimiento/                           [P09]
│   ├── rollback/                                [ROLLBACK LOGS]
│   └── evidencias/
│       └── index.json                           [REGISTRO CENTRAL EVIDENCIAS]
│
├── tests/
│   ├── test_etapa5.py                           [EXISTENTE - NO SUITE PLANTA]
│   └── planta/                                   [NUEVO]
│       ├── test_sandbox_guard.py
│       ├── test_q05_computer.py
│       ├── test_t01_t03_runner.py
│       ├── test_capa_manager.py
│       └── test_token_ledger.py
│
└── .planta_runtime/                             [NUEVO - EFÍMERO, gitignored]
    ├── pids/
    └── tmp/
```

### 4.2 Tabla de módulos: contrato, input, output, side effects, prohibiciones

| Módulo | Propósito | Input | Output | Prohibido |
| :--- | :--- | :--- | :--- | :--- |
| `settings_planta.py` | Rutas, constantes y paths de planta | Ninguno (import side-effect sólo define constantes) | Variables globales inmutables | Leer `xm_forex.settings`; importar `xm_forex`; leer/envío secreto |
| `sandbox_guard.py` | Verificar entorno y proteger `taskkill` | `env=PLANTA_ENTORNO` | `True/False` + reason | No puede ser saltado por cliente; nunca matar procesos en PRODUCCION |
| `generador_requirements.py` | Generar `requirements_planta.txt` por AST | Ruta raíz repo | Archivo de texto + orden diagnóstico | No importa los modules escaneados; no instala paquetes |
| `t01_t03_runner.py` | T01/T02/T03/T04 fusionados | `dut_path`, `venv_python`, `repo_root`, `reporte_salida` | `reporte_smoke.json` | No toca `experimento_tiro_unico_500/` ni `xm_forex/`; no ejecuta tests de dominio |
| `sidecar_pasivo.py` | Supervisar DUT + contar disparos/heartbeats/crashes | `dut_path`, `venv_python`, `catalogo`, `modo`, `duración` | `reporte_q05.json` + `rechazos_sidecar.csv` | No modificar DUT; no escribir en su dir; no usar `exec` en DUT |
| `q05_computer.py` | Cálculo Q05 exacto según taxonomía | Contadores + modo + estados | Dict `q05` | No asumir 100 si denominador 0; no reclasificar Legacy como medible |
| `fsm_orquestador.py` | Orquestar S1–S6 | `orden_trabajo.json` | `expediente_ciclo.json` actualizado | No decidir estrategia; no rellenar `null` en objetivos |
| `llm_router.py` | Llamar LLM con backoff y presupuesto | `provider`, `sys_p`, `user_p`, `max_tok` | Texto + tokens usados | No exceder presupuesto; no persistir sin ledger; no iniciar sesión personal |
| `token_ledger.py` | Registrar y calcular 4 métricas §B.17 | Eventos de costo / promoción | JSONL + `tokens_gastados.json` | No estimar al alza; no validar tokens sin timestamp |
| `gate_trl_evaluator.py` | Evaluar TRL 3–6 con evidencia | Métricas + reportes | `trl_alcanzado` + `gate_reasons` | No evaluar TRL 7–9 (requiere SDCA real) |
| `baseline_comparison.py` | Comparar candidato vs baseline direction-aware | Candidato métrico + baseline | `baseline_ok` + `fallos[]` | No invertir ĉ `direccion_optimizacion`; no usar Golden sin acceso |
| `checkpoint_detector.py` | Detector reinicios inmediatos | PID + events stdout | `reinicios_detectados` | No usar `taskkill` sin `sandbox_guard` |
| `capa_manager.py` | Generar CAPA automático C0/C1 | Defecto + clase | `logs/capa/{id}.json` | No cerrar CAPA sin verificación; no reescribir CAPA retroactivo |
| `regenerar_estado_artefactos.py` | Sellar taxonomía 3 campos | Registro instancias + Q05 | `estado_artefactos.json` | No suavizar Legacy a medible; no promocionar artefacto sin exigir Contrato 4 |

### 4.3 Invariantes de diseño de la planta (no negociables)

| Invariante | Verificación física |
| :--- | :--- |
| **INV-01** El paquete `planta_core` no importa `xm_forex` | Comprobación AST `for node in ast.walk(ast.parse(f.read()))`; si encuentra `xm_forex` → assertion fail + Andon |
| **INV-02** Ningún módulo de `planta_core` hace `taskkill`/`pkill` sin `sandbox_guard.es_sandbox()` siendo True | grep estático en pre-commit + guarda runtime |
| **INV-03** Toda escritura de archivo de estado de `planta_core` es atómica (`os.replace`) y antecede un `.bak` con rotación N=3 | Función única `atomic_write_text()` en `settings_planta.py` es la **única** función de escritura permitida; los tests verifican redirección |
| **INV-04** `llm_router` no realiza más de 1 llamada por (iteration_id, token_budget) | `token_ledger` exige `register_usage` antes y `close` después; más de 1 llamada = error |
| **INV-05** `baseline_comparison` no puede declarse True si el candidato proviene de Golden Set usado en selección | `golden_set_access` lo impide; campo `nunca_usado_en_seleccion_kaizen` debe ser True |
| **INV-06** El Legacy nunca cruza a SDCA sin interfaz Contrato 4 | `gate_trl_evaluator` devuelve `trl_max=2` para Legacy, por taxonomía cerrrada en §2.3 |
| **INV-07** Cualquier `true` de gate exige evidencia por un componente no-LLM en `logs/evidencias/index.json` con `sha256` y `timestamp_utc` | Regla §16.10. `fsm_orquestador` no da por un gate sin línea de evidencia |
| **INV-08** El reloj de SDCA no arranca si no se dan las 3 condiciones §B.22 | `fsm_orquestador` registra `sdca_reloj_iniciado=false` hasta que se cumpla también el préstamo de Challenger |

---

## 5. CÓDIGO ÍNTEGRO DE LOS 11 MÓDULOS NÚCLEO

Todos los módulos se escriben en `planta_core/`. Ninguno importa `xm_forex.*`. Toda escritura usa `atomic_write` con backup rotativo N=3 definido en `settings_planta.py` (compartido). Código listo para disco, no pseudo.

### 5.1 `planta_core/settings_planta.py`

```python
# planta_core/settings_planta.py
from __future__ import annotations
import os, json, hashlib, shutil
from pathlib import Path
from datetime import datetime, timezone

PLANTA_VERSION = "r15.smvp.1"

# Resolución de raíz: esta_archivo = .../XM_Forex_Scanner_Final/planta_core/settings_planta.py
REPO_ROOT = Path(__file__).resolve().parent.parent
LOGS = REPO_ROOT / "logs"
CONFIG_PRODUCTO = REPO_ROOT / "config_producto"
PLANTA_RUNTIME = REPO_ROOT / ".planta_runtime"
DUT_LEGACY_DIR = REPO_ROOT / "experimento_tiro_unico_500"
VENV_DIR = REPO_ROOT / ".venv"
VENV_PY_WINDOWS = VENV_DIR / "Scripts" / "python.exe"
VENV_PY_POSIX = VENV_DIR / "bin" / "python"

# Ruta de este paquete (para AST self-check)
PLANTA_CORE_DIR = REPO_ROOT / "planta_core"

# Archivos de producto configurables por Operador
F_ENTORNO = CONFIG_PRODUCTO / "entorno_ejecucion.json"
F_LISTA_ROJA = CONFIG_PRODUCTO / "lista_roja_operador.json"
F_CATALOGO = CONFIG_PRODUCTO / "catalogo_filtros_dut.json"
F_INSTANCIAS = CONFIG_PRODUCTO / "registro_instancias.json"
F_TAXONOMIA = CONFIG_PRODUCTO / "spec_q05_y_estados.json"
F_OBJETIVOS = LOGS / "objetivos_operador.json"
F_BASELINE = LOGS / "baseline_inmutable.json"
F_GOLDEN_ACCESS = LOGS / "golden_set_access.json"
F_DECISIONES = LOGS / "decisiones_cerradas.json"
F_ESTADO_ARTEFACTOS = LOGS / "estado_artefactos.json"
F_VERSION_PLANTA = LOGS / "version_planta.json"
F_TOKEN_LEDGER = LOGS / "token_ledger.jsonl"
F_TOKENS_GASTADOS = LOGS / "tokens_gastados.json"
F_CAPA_DIR = LOGS / "capa"
F_MSA_DIR = LOGS / "msa"
F_EVIDENCIAS_INDEX = LOGS / "evidencias" / "index.json"

# Circuit breakers (ajustables por Operador, valores PROVISIONAL_V28)
DEFAULT_CIRCUIT_BREAKERS = {
    "FASE_A_TOKENS_MAX": 250_000,
    "F0_TOKENS_MAX": 15_000,
    "FASE_B_EXPEDIENTE_H_MAX": 45_000,
    "REINTENTOS_LLM_MAX": 3,
    "REINICIOS_DETECTADOS_MAX": 5,        # C7
    "HEARTBELT_VENTANA_S": 300,           # D-R15-03: liveness no conexión
}

# Rutas que NUNCA pueden ser escritas por planta_core (INV-02/INV-01)
RUTAS_PROHIBIDAS_ESCRITURA = (
    DUT_LEGACY_DIR,
    REPO_ROOT / "xm_forex",
    REPO_ROOT / "tests" / "test_etapa5.py",
    REPO_ROOT / "config.json",
    REPO_ROOT / "main.py",
)

def es_venv_python() -> Path:
    """Devuelve el intérprete del venv SIEMPRE. Prohibido usar global (C6)."""
    if os.name == "nt":
        p = VENV_PY_WINDOWS
    else:
        p = VENV_PY_POSIX
    if not p.exists():
        raise RuntimeError(f"[C6] Interprete de .venv no existe: {p}. Ejecuta INSTALAR.bat")
    return p

def ahora_utc_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(65536), b""):
            h.update(b)
    return h.hexdigest()

def atomic_write_text(path: Path, content: str, backups: int = 3) -> None:
    """INV-03: única función de escritura. Atómica (tmp+replace) y con .bak rotativo."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    # Verificar prohibición de escritura
    p_res = path.resolve()
    for prohibido in RUTAS_PROHIBIDAS_ESCRITURA:
        try:
            p_res.relative_to(prohibido.resolve())
            raise RuntimeError(f"[INV-02] Escritura prohibida en: {path} (dentro de {prohibido})")
        except ValueError:
            pass

    # Rotar .bak si existe el archivo previo
    if path.exists():
        for i in range(backups, 1, -1):
            src, dst = path.with_suffix(path.suffix + f".bak{i-1}"), path.with_suffix(path.suffix + f".bak{i}")
            if src.exists():
                shutil.copy2(str(src), str(dst))
        shutil.copy2(str(path), str(path.with_suffix(path.suffix + ".bak1")))

    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    os.replace(str(tmp), str(path))

def atomic_write_json(path: Path, data: dict, backups: int = 3) -> None:
    atomic_write_text(path, json.dumps(data, indent=2, ensure_ascii=False), backups=backups)

def read_json(path: Path, default=None):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default
```

### 5.2 `planta_core/sandbox_guard.py`

```python
# planta_core/sandbox_guard.py
from __future__ import annotations
import os, sys, platform

def es_sandbox() -> bool:
    return os.getenv("PLANTA_ENTORNO", "").upper() == "SANDBOX"

def es_produccion() -> bool:
    return os.getenv("PLANTA_ENTORNO", "").upper() == "PRODUCCION"

def es_windows() -> bool:
    return platform.system().lower() == "windows"

def assert_sandbox(operacion: str = "") -> None:
    """
    Cualquier operación destructiva (taskkill/pkill) DEBE pasar por aquí.
    En PRODUCCION no autorizado, se lanza Andon.
    """
    if es_sandbox():
        return
    raise RuntimeError(
        f"[POKA-YOKE SEGURIDAD] Operación '{operacion}' BLOQUEADA. "
        f"PLANTA_ENTORNO='{os.getenv('PLANTA_ENTORNO', '')}'. "
        f"Solo permitido con PLANTA_ENTORNO=SANDBOX."
    )

def limpiar_mt5_seguro() -> dict:
    """Solo se ejecuta si es_sandbox(). Devuelve dict de resultado auditable."""
    import subprocess
    if not es_windows():
        return {"ejecutado": False, "motivo": "no_windows"}
    if not es_sandbox():
        return {"ejecutado": False, "motivo": "bloqueado_env_no_sandbox"}
    try:
        r = subprocess.run(
            ["taskkill", "/F", "/IM", "terminal64.exe"],
            capture_output=True, text=True, timeout=10,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        return {"ejecutado": True, "rc": r.returncode, "stdout": (r.stdout or "")[:500],
                "stderr": (r.stderr or "")[:500]}
    except Exception as e:
        return {"ejecutado": False, "motivo": f"exception:{e}"}

def matar_arbol_seguro(pid: int) -> dict:
    """Kill a proceso y sus hijos. En POSIX usa killpg. En Windows taskkill /T."""
    import subprocess, signal
    if es_windows():
        if not es_sandbox():
            return {"ejecutado": False, "motivo": "bloqueado_env_no_sandbox"}
        try:
            r = subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(int(pid))],
                capture_output=True, text=True, timeout=10,
                creationflags=subprocess.CREATE_NO_WINDOW,
            )
            return {"ejecutado": True, "rc": r.returncode}
        except Exception as e:
            return {"ejecutado": False, "motivo": f"exception:{e}"}
    else:
        try:
            os.killpg(os.getpgid(int(pid)), signal.SIGKILL)
            return {"ejecutado": True, "rc": 0}
        except Exception as e:
            return {"ejecutado": False, "motivo": f"exception:{e}"}
```

### 5.3 `planta_core/generador_requirements.py`

```python
# planta_core/generador_requirements.py
from __future__ import annotations
import ast
from pathlib import Path
from typing import Iterable

STDLIB_PERMITIDOS = set()
STDLIB_PERMITIDOS_BASE = {
    "os", "sys", "json", "csv", "re", "time", "datetime", "pathlib", "hashlib",
    "subprocess", "typing", "functools", "itertools", "collections", "math",
    "statistics", "random", "shutil", "signal", "platform", "textwrap", "io",
    "dataclasses", "contextlib", "argparse", "unittest", "logging", "traceback",
    "warnings", "tempfile", "uuid", "datetime", "urllib", "http", "stat",
    "zipfile", "tarfile", "zlib", "gzip", "copy", "queue", "threading", "asyncio",
}

# Mapeo de nombre paquete -> nombre distribución PyPI (para requirements.txt)
DIST_MAP = {
    "MetaTrader5": "MetaTrader5",
    "numpy": "numpy",
    "pandas": "pandas",
    "scipy": "scipy",
    "sklearn": "scikit-learn",
    "dotenv": "python-dotenv",
    "requests": "requests",
    "joblib": "joblib",
    "yfinance": "yfinance",
    "streamlit": "streamlit",
    "zmq": "pyzmq",
}

def _bases_cubiertas(root_planta: Path) -> set[str]:
    """Escanea AST de todos los .py de planta_core excluyendo este propio fichero."""
    bases = set()
    for p in root_planta.rglob("*.py"):
        if p.name == "generador_requirements.py":
            continue
        try:
            tree = ast.parse(p.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for a in node.names:
                    base = a.name.split(".")[0]
                    bases.add(base)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    base = node.module.split(".")[0]
                    bases.add(base)
    return bases

def generar(root_planta: Path, output: Path) -> dict:
    bases = _bases_cubiertas(root_planta)
    externos = sorted({b for b in bases if b not in STDLIB_PERMITIDOS_BASE})
    normales = sorted({DIST_MAP.get(b, b) for b in externos})

    # Añadir explícitamente dependencias de DUT legacy que planta ejecuta en subprocess
    # (no se importan, pero el DUT los importa al correr).
    # Sin ellos: C5/H2.
    obligatorias = ["MetaTrader5", "numpy", "pandas", "scipy", "scikit-learn", "joblib",
                    "python-dotenv", "requests", "yfinance"]
    union = sorted(set(normales) | set(obligatorias))

    # No añadir "xm_forex" como requirement PyPI (es paquete local) -> línea editable aparte
    lineas = ["# GENERATED by planta_core.generador_requirements - determinista, AST"]
    lineas += union
    lineas += ["-e .  # xm_forex paquete local editable"]
    contenido = "\n".join(lineas) + "\n"
    output.write_text(contenido, encoding="utf-8")

    return {
        "bases_directas": sorted(bases),
        "externos_sin_mapa": externos,
        "dependencias_finales": union,
        "salida": str(output),
        "n_lineas": len(lineas),
    }
```

### 5.4 `planta_core/t01_t03_runner.py` (versión R15 completa)

```python
# planta_core/t01_t03_runner.py
from __future__ import annotations
import time, sys, os, subprocess, re
from pathlib import Path
from typing import Dict, Any

from planta_core.settings_planta import (
    es_venv_python, atomic_write_json, ahora_utc_iso, sha256_file, REPO_ROOT
)
from planta_core.sandbox_guard import limpiar_mt5_seguro, matar_arbol_seguro, es_windows

REGEX_BOOT_MARKERS = (
    "Cierre inesperado detectado",
    "Reiniciando en 10s",
    "[WATCHDOG VPS]",
)

def _leer_linea_no_bloqueante(proc, timeout_s: float = 0.25) -> str | None:
    """
    Lectura con timeout simple (portable). No usa hilos.
    Devuelve None si no hay nada en timeout.
    """
    import select
    if os.name == "nt":
        # En Windows: readline cambia el bloqueo. Usamos peek via ms-helpers no.
        # Solución: set thread de lectura única.
        return None  # (Rama Windows usa worker thread en smoke_real, ver abajo)
    r, _, _ = select.select([proc.stdout], [], [], timeout_s)
    if r:
        return proc.stdout.readline()
    return None

def _matar(proc) -> dict:
    info = matar_arbol_seguro(proc.pid)
    try:
        proc.kill()
    except Exception:
        pass
    limpiar_mt5_seguro()
    return info

def ejecutar_t01_t02(venv_python: Path, repo_root: Path) -> dict:
    """T01: import crítico en intérprete del venv. T02: dependencias en requirements."""
    res = {}
    # T01: importar dependencias en intérprete del .venv
    try:
        p = subprocess.run(
            [str(venv_python), "-c", "import MetaTrader5, numpy, pandas"],
            capture_output=True, text=True, timeout=20, cwd=str(repo_root),
        )
        if p.returncode == 0:
            res["T01"] = {"pasado": True, "detalle": "deps_import_ok"}
        else:
            res["T01"] = {"pasado": False, "error_tipo": "C5_H2_DEP_AUSENTE",
                          "stderr": (p.stderr or "")[:1000], "rc": p.returncode}
    except subprocess.TimeoutExpired:
        res["T01"] = {"pasado": False, "error_tipo": "TIMEOUT_IMPORT"}
    except Exception as e:
        res["T01"] = {"pasado": False, "error_tipo": f"EX_COMUN:{e}"}

    # T02: comprobar