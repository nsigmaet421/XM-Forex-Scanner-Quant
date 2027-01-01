# PROTOCOLO DE EXPERIMENTACIÓN ITERATIVA & GOBERNANZA QUANTAMENTAL (ISO 7.5 / SR 11-7 / SCOR)

## 1. Arquitectura Industrial del Desk (División del Trabajo)
Este sistema opera bajo el enfoque **Quantamental (Cuantitativo + Discrecional Auditado)** de Marcos López de Prado, mapeado al modelo de referencia **SCOR** y a la gestión de riesgo de modelos **SR 11-7**:

1. **Gerente de Planta y Auditor Ejecutivo (Humano — SCOR *Orchestrate*):**
   * Dueño del proceso y autoridad final (*Andon*).
   * Ejecuta las sondas solicitadas, retroalimenta la telemetría en vivo y audita que los cálculos deterministas estén calibrados (`Metrología RAM: PASS`) y que la IA respalde cada nivel propuesto con ecuaciones verificables.
   * Único autorizado para aprobar el disparo o cancelación de órdenes y autorizar la transición de Demo a Real (`PROTOCOLO_TRANSICION_REAL.md`).
2. **Línea de Producción y Sensores (Núcleo Determinista `quant_lab/` v3.1 — SCOR *Source, Make, Deliver*):**
   * Ejecuta toda la matemática pesada, simulaciones estocásticas y controles estadísticos sin sesgos cognitivos.
   * **Regla de Oro:** Nunca opina ni adivina; responde exclusivamente con datos medidos en JSON o tablas estructuradas.
3. **Director de Ingeniería Financiera y Estratega (IA Cuantitativa — Testing Vertical & Síntesis Macro):**
   * Formula las hipótesis científicas, detecta información faltante (*Gaps*), diseña nuevos experimentos en Python/RAM y sintetiza contexto macroeconómico con evidencia cuantitativa.
   * **Regla de Oro:** Nunca calcula mentalmente ni fija niveles de `Stop Loss` o `Take Profit` por intuición.

---

## 2. Los 3 Candados *Poka-Yoke* (A Prueba de Errores)

### Candado 1: Trazabilidad Determinista Obligatoria en `SL` y `TP` (Cero Intuición)
Para evitar cualquier falta de reproducibilidad, la IA **tiene prohibido** sugerir niveles de precio subjetivos. Toda propuesta de operación (`BUY` / `SELL` / `BUY_LIMIT` / `SELL_LIMIT`) debe citar explícitamente la herramienta y fórmula exacta que justifica cada coordenada:
* **Precio de Entrada:** Respaldado por `mapa_liquidez.py` (`PDH/PDL`, `PWH/PWL`, `POC 6h/24h`, `VWAP ±2σ`) y validado por `fill_probability.py` (`Probabilidad de Llenado 2h/4h/8h`).
* **Stop Loss (`SL`):** Respaldado por `optimizador_frontera.py` (`1.0x–2.0x ATR`), `vr_parkinson` y `kurtosis` (ampliación automática a `1.5x–2.0x ATR` en colas pesadas).
* **Take Profit (`TP1` / `TP2`):** Respaldado por Monte Carlo *First-Passage* (`ev_r` positivo descontando *spread* real) y `knn_analogos.py` (`MFE` mediano de los 30 gemelos históricos).

### Candado 2: Protocolo de Relevo de Turno sin Amnesia (ISO 7.5 — `estado_planta.json`)
Para eliminar la pérdida de contexto entre sesiones de chat:
* Al cerrar o abrir cualquier turno operativo, se ejecuta **`py quant_lab\parte_diario.py`**.
* Este script actualiza automáticamente **`estado_planta.json`** en la raíz del repositorio con: balance y equidad actual, posiciones abiertas, órdenes pendientes, progreso acumulado hacia las 50–80 etiquetas de *Machine Learning* (`bitacora_ia.csv`), setup vigente certificado y resumen del último radar multi-activo.
* La IA lee este archivo al iniciar turno para retomar la investigación exactamente donde quedó.

### Candado 3: Control Estadístico de Procesos Automatizado (`check_planta.py`)
Antes de iniciar cualquier investigación de mercado, **`py check_planta.py`** audita en 3 segundos:
1. Integridad sintáctica (`AST`) y codificación (`UTF-8 sin BOM`) de los >140 scripts activos.
2. Certificación end-to-end del Gemelo Digital (`7/7 PASS`) y de la Relojería de 6 Núcleos (`6/6 PASS`).
3. Disponibilidad de los 64 archivos históricos CSV (`data_cache/`) y estado de `bitacora_ia.csv`.

---

## 3. Flujo Formal de Experimentación Iterativa (6 Etapas Sin Límite de Ciclos)

Cuando los datos base (`reporte_ia.py` v3.1) no son suficientes para tomar una decisión binaria clara, se ejecuta este ciclo tantas veces como sea necesario:

### Etapa 1: Diagnóstico Inicial y Relevo de Turno
* Lectura de `estado_planta.json`, calendario macroeconómico y barrido maestro `py quant_lab\reporte_ia.py` (v3.1).

### Etapa 2: Declaración Formal de *Gaps* (Información Faltante)
Si falta evidencia decisiva, la IA debe estructurar su solicitud en exactamente 4 puntos:
* **Gap identificado:** Qué fenómeno físico o estadístico falta medir (ej. toxicidad de flujo, arrastre inter-activo, frontera `SL/TP` en régimen específico).
* **Justificación cuantitativa:** Por qué esa variable altera la esperanza matemática (`EV`) en el contexto actual.
* **Experimento propuesto:** Comando exacto de `quant_lab/` o script autocontenido en RAM (`@' ... '@ | py -`) con validación `IS` vs `OOS` o Monte Carlo.
* **Criterio binario de decisión:** Umbral numérico exacto que autoriza la orden vs. umbral que decreta **Veto Matemático**.

### Etapa 3: Validación y Ejecución Determinista
* El Gerente de Planta (Operador) revisa, aprueba o ajusta los parámetros del experimento y ejecuta el cálculo en Python.

### Etapa 4: Síntesis e Integración Multi-Escala
* La IA cruza el resultado del nuevo experimento con los sensores previos (`MTF Alignment`, `Blind Walk 5d`, `KNN 30 Análogos`, `EVT Cisne Negro`). Si surge una nueva anomalía, regresa a la **Etapa 2** para profundizar.

### Etapa 5: Estructuración Parametrizada de la Orden (O Veto)
* Si todos los filtros se superan, la IA entrega el bloque exacto de ejecución con trazabilidad de fórmulas:
  * `Activo` | `Dirección` | `Entrada` (y curva `Fill Probability`) | `SL` (y multiplicador `ATR`) | `TP1 (65%)` | `TP2 (35%)` | `Expiración (horas)` | `Riesgo USD / Lote`.
* Si algún filtro falla, decreta **Veto Matemático** documentando la causa raíz.

### Etapa 6: Ejecución en Nube XM, Protección Dinámica y Cierre de Turno
* Envío mediante `py gestor_ordenes.py NUEVA ...` (con candado Demo).
* Seguimiento dinámico mediante `py gestor_ordenes.py PROTEGER` (`Breakeven` a `+0.85R` y *Trailing ATR* a `+1.50R`).
* Etiquetado automático de resultados cerrados con `py quant_lab\sincronizar_bitacora_ml.py` y actualización de relevo con `py quant_lab\parte_diario.py`.

---

## 7. Estándar Obligatorio de Evaluación Kaizen (`N = 1,000,000` MC + 6 KPIs Operativos en Vivo)

A partir del **1 de enero de 2027**, toda corrida de **Monte Carlo Walk-Forward con suavizado exponencial (`EWMA-20`)** y todo experimento Kaizen sobre el sistema determinista (`quant_lab/simulador_bucle_director_ia.py`) debe ejecutarse obligatoriamente con **`N = 1,000,000` de trayectorias *Out-of-Sample*** sobre la base secular (`1927–2027`) y reportar los **6 KPIs operativos** que conectan la estadística con la ejecución híbrida (`Núcleo Determinista + Director IA`):

| # | KPI Operativo Obligatorio | Qué Mide en el Simulador (`1M` MC) y en Vivo | Cómo Guía al Bucle `IA + Determinista` en Tiempo Real |
| :-: | :--- | :--- | :--- |
| **1** | **Tasa de Acierto Real & `EWMA-20`** | Porcentaje real de aciertos y su mediana suavizada exponencialmente (`alpha = 2/21`) con desviación estándar (`±DE`). | Activa alerta de cambio de régimen si `EWMA-20 < 48%` en vivo. |
| **2** | **`%` de Selectividad / Veto de Ruido** | Proporción de señales crudas rechazadas por los filtros físicos (`First-Passage >= 34%`, `EMA50`, `ATR <= P80`, `HRP`). | Valida que el motor filtra `~72%+` de ruido antes de pasar la señal a la IA. |
| **3** | **Eficiencia `MAE %` / `MFE %` & `%` Toque `TP`** | Retroceso mediano (`MAE % SL`), avance máximo (`MFE % SL`) y tasa de toque limpio de `TP` vs. cierre por horizonte. | Si `MAE >= 50% SL`, la IA fija **órdenes límite (`BUY/SELL LIMIT`)** en el retroceso y divide tomas (`65% TP1 + 35% TP2`). |
| **4** | **`%` Probabilidad *Sprint* (`+40%` en `<= 20T`)** | Porcentaje del millón de trayectorias que alcanzan la meta del `+40%` dentro de las primeras 20 operaciones. | Define el calendario esperado para activar el **Escudo Six Sigma (`1.25%`)**. |
| **5** | **Saldo Proyectado `P50` / Cola `P10` & `DD`** | Mediana (`P50`), percentil conservador (`P10`), `Drawdown` máximo mediano y cola `99.9%` con discretización real de lotes MT5. | Asegura que incluso en escenarios `P10` el capital termine positivo. |
| **6** | **`DPMO`, `Nivel Six Sigma` y `%` Ruina** | Defectos por millón de ciclos (`< Capital Inicial`), nivel sigma (`+1.5σ`) y probabilidad de caída `>= 50%`. | Regla de aprobación Kaizen: **solo se aprueba un cambio si reduce `DPMO`, eleva `Nivel Sigma` y mantiene `0.00000%` ruina**. |

---

## 8. Estándar de Estimación Poblacional Híbrida (`Inferencia Bayesiana Empírica / Contracción de James-Stein` + `Transferencia EWMA`)

Cada vez que ejecutemos una simulación **Monte Carlo Blind Walk-Forward (`N = 1,000,000` escenarios)** con suavizado exponencial sobre el núcleo determinista, es obligatorio calcular y reportar **ambas bandas de distribución** mediante `quant_lab/simulador_bucle_director_ia.py`:

1. **Banda 1 — Piso Mecánico Determinista (`Prior` Puro):** Evalúa el motor algorítmico operando de forma aislada (`tasa_inspeccion_ia = 0%`), estableciendo la línea base mínima garantizada sin intervención cognitiva.
2. **Banda 2 — Distribución Poblacional Real (`Inferencia Bayesiana Empírica / Contracción de James-Stein + Transferencia de Aprendizaje EWMA`):**
   * **Transferencia de Aprendizaje `EWMA` Cronológica:** Pondera exponencialmente las observaciones históricas (`exp(-1.5 -> 0.0)`) para otorgar mayor peso estadístico a la microestructura moderna (`2020–2027`) frente a décadas antiguas sin descartar las crisis seculares (`1927–2027`).
   * **Operador de Inspección Cognitiva (`AI-in-the-Loop`):** Incorpora la tasa empírica de filtrado cognitivo de la IA (`18%` de veto selectivo sobre trampas macro, noticias de alto impacto NFP/FOMC/CPI y divergencias de flujo `M5`), aplicando contracción bayesiana sobre la cola izquierda para proyectar el comportamiento real del sistema completo (`Determinista + IA Cognitiva`).

| Banda de Evaluación (`1,000,000` Escenarios OOS) | Rol en la Toma de Decisiones Kaizen | Métrica Sellada (`1 Ene 2027`) |
| :--- | :--- | :---: |
| **Banda 1: Piso Mecánico Solo** | Garantiza supervivencia matemática y `0.00000%` ruina incluso sin IA. | `WR = 57.46%` \| `EWMA = 57.63%` \| `3.30 σ` |
| **Banda 2: Población Real (`Determinista + IA`)** | Estima la distribución poblacional real esperada en vivo (`P50` y `DPMO`). | **`WR = 64.45%` \| `EWMA = 64.79%` \| `4.35 σ` (`2,171 DPMO`)** |
