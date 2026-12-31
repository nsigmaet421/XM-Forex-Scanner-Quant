# XM Forex, Indices & Crypto Quantitative Plant — Desk Híbrido (Python/MT5 + IA)

Planta cuantitativa de grado institucional construida bajo disciplina **Lean Six Sigma / Kaizen** y fundamentada en la literatura de **Marcos López de Prado** (*AFML*, *MLAM*, *Deflated Sharpe Ratio*). Combina un núcleo determinista calibrado en **Python + MetaTrader 5** con una capa cognitiva de **IA Econométrica (*Testing Vertical* / SR 11-7)**.

---

## 1. Arquitectura de la Planta (`quant_lab/` + Ejecución Autónoma)

| Módulo | Función Cuantitativa / Industrial | Calibración Kaizen en RAM |
| :--- | :--- | :--- |
| **`quant_lab/reporte_ia.py` (v2.3)** | **Sensor Maestro JSON:** Auto-sincroniza velas MT5, mide regímenes (`Hurst DFA-1`), memoria fraccionaria (`FFD d=0.40`), rupturas estructurales (`CUSUM Jidoka`), liquidez (`VWAP ±2σ`, `Order Flow`, `POC 6h`, `Absorción M5`) y probabilidades `Monte Carlo First-Passage` (`3,000` rutas). | `DFA_RW ≈ 0.50`, `Parkinson_GBM ≈ 1.00`, `VWAP`, `M5_Wick`, `CUSUM` |
| **`quant_lab/hrp_portafolio.py`** | **Hierarchical Risk Parity (HRP):** Clustering jerárquico de riesgo con filtro Six Sigma (`Peaje <= 7%`) para evitar exposición duplicada en el mismo clúster. | Validación sintética de clústeres y varianza inversa |
| **`quant_lab/lead_lag_granger.py`** | **Causalidad de Granger (`M15`):** Detecta qué activo lidera el movimiento global con 15 a 30 minutos de anticipación (`p < 0.025`). | Prueba F sintética con rezago conocido (`p < 0.01`) |
| **`quant_lab/estres_cisne_negro.py`** | **Teoría de Valores Extremos (EVT):** Simula 5,000 escenarios de crisis con colas pesadas (`t-Student df=2.5`) y deslizamiento de liquidez en Stop Loss. | Verificación de cuantiles extremos (`0.1% > 2.5x Normal`) |
| **`quant_lab/entropia_shannon.py`** | **Entropía de Permutación (Bandt & Pompe):** Mide el grado de orden algorítmico vs. ruido térmico (`[0, 1]`) por activo. | Contraste ruido blanco (`> 0.98`) vs. señal ordenada (`< 0.92`) |
| **`quant_lab/viabilidad_cuenta_real.py`** | **Filtro Poka-Yoke de Capital Real (`$3,000 MXN`):** Calcula el costo exacto en MXN de `1.2x ATR` al lote mínimo de XM en `M5`, `M15` y `H1`. | Verificación analítica de riesgo MXN y tipo de cambio en vivo |
| **`quant_lab/auditoria_six_sigma.py`** | **Control Estadístico de Procesos (SPC):** Audita capacidad de costos (`Cpk`), cobertura real de Conos EWMA y *Deflated Sharpe Ratio* (`DSR`). | Validación de cobertura nominal `68% / 95%` |
| **`quant_lab/test_overfitting.py`** | **Testing Vertical (*Walk-Forward* Ciego):** Separa muestra *In-Sample (60%)* vs. *Out-of-Sample (40%)* para rechazar reglas sobreajustadas. | Validación temporal estricta sin *look-ahead bias* |
| **`gestor_ordenes.py`** | **Ejecutor Universal en Nube XM:** Coloca, modifica o cancela órdenes divididas (`TP1` + `TP2`) directamente en el servidor XM con candado Demo. | Protección en servidor sin depender de PC encendida |
| **`post_mortem_edge.py`** | **Auditoría Forense en Vivo:** Monitorea posiciones abiertas, órdenes pendientes y métricas históricas cerradas (`PF`, `Win Rate`, `Payoff`). | Lectura directa de historial y libro de órdenes MT5 |

---

## 2. Flujo Operativo Dinámico (Bucle Cognitivo-Determinista)

1. **Capa No Determinista (IA + Búsqueda Web):** Escaneo de calendario macroeconómico, eventos de alto impacto y narrativa institucional del día.
2. **Sonda Determinista Maestra:** Ejecución de `py quant_lab\reporte_ia.py` (v2.3) para obtener la radiografía JSON completa y verificar alertas *Jidoka* (`CUSUM`).
3. **Investigación Dinámica Bajo Demanda:** Según las anomalías detectadas, la IA invoca herramientas especializadas (`auditor_profundo.py`, `hrp_portafolio.py`, `lead_lag_granger.py`, `entropia_shannon.py`, `estres_cisne_negro.py`) o sondas en RAM.
4. **Ejecución Autónoma & Post-Mortem:** Envío parametrizado mediante `py gestor_ordenes.py` y seguimiento continuo con `py post_mortem_edge.py`.

---

## 3. Gobernanza 2027: Dirección de Ingeniería Financiera IA & Bucle Científico Iterativo

A partir del cierre de 2026, la operación de la planta evoluciona de flujos lineales rígidos (de 4 pasos) hacia un **Sistema de Investigación Científica Iterativa Sin Límite de Pasos**, diseñado con rigor industrial para estructurar decisiones de trading robustas y verificables fuera de muestra (*Out-of-Sample*).

### 3.1 División Tripartita de Responsabilidades
1. **Director de Ingeniería Financiera (IA Cuantitativa — Cerebro Estratégico):**
   * Posee autonomía experimental total para formular hipótesis, seleccionar qué motores deterministas ejecutar y programar nuevas sondas matemáticas en RAM según las anomalías que emerjan en tiempo real.
   * No opera por intuición ni por un solo indicador: encadena tantas iteraciones como sean necesarias (estacionalidad horaria, `MFE/MAE` condicional, validación ciega `IS` vs `OOS`, estrés por *slippage* `TCA` y Monte Carlo *Bootstrap*) hasta aislar una ventaja genuina o decretar **Veto Matemático**.
   * Traduce cada hallazgo en parámetros ejecutables exactos: **Activo, Dirección (`BUY`/`SELL`), Precio de Entrada (límite o mercado), Stop Loss (`SL`), Take Profit (`TP1`/`TP2`) y Ventana de Expiración**.
2. **Núcleo Determinista (`quant_lab/` v3.0 — Artillería Matemática):**
   * Ejecuta cálculos pesados, simulaciones estocásticas y controles estadísticos sin emociones ni sesgos cognitivos.
3. **Operador / Ejecutor (Humano en MetaTrader 5 — Manos y Enlace):**
   * Ejecuta las sondas solicitadas, retroalimenta la telemetría en vivo y dispara, modifica o cancela las órdenes parametrizadas directamente en los servidores de XM.

### 3.2 Arsenal Completo Integrado (v3.0 + Trade Structuring)
* **`quant_lab/reporte_ia.py` (v3.0 — Full Deterministic Artillery):** Sensor maestro en paralelo que ejecuta auto-calibración en RAM, reloj institucional de liquidez horaria (con bloqueo *Poka-Yoke* en rollover bancario), *Volume Bars* (`AFML Cap. 2`), entropía de Shannon, `Hurst DFA-1`, diferenciación fraccionaria `FFD (d=0.40)`, filtro estructural `CUSUM Jidoka`, `VWAP ±2σ`, *Order Flow Delta*, `POC 6h`, horizonte macro `D1` (`60d/1Y` y `Z-SMA200`), *Blind Walk* condicional a 5 días, *Hierarchical Risk Parity* (`HRP`), causalidad de Granger (`M15`), estrés de Cisne Negro (`EVT df=2.5`) y Monte Carlo *First-Passage* dual (`8h` Intradía / `48h` Swing).
* **`quant_lab/optimizador_frontera.py`:** Evalúa 16 coordenadas de `SL` (`1.0x–2.0x ATR`) y `TP` (`1.2R–2.5R`) mediante 5,000 trayectorias Monte Carlo descontando el *spread* real para aislar la frontera óptima de Esperanza Matemática (`EV`) y Ratio Sharpe por operación.
* **`quant_lab/knn_analogos.py`:** Escanea el historial profundo (`data_cache/`) usando distancia Euclidiana en 5 dimensiones (`Z-EMA50`, `RVOL`, `Momentum 4h` y hora cíclica) para medir el `MFE` y `MAE` mediano de los 30 gemelos históricos más idénticos al minuto actual.
* **`quant_lab/mapa_liquidez.py`:** Identifica imanes institucionales (`PDH/PDL`, `PWH/PWL`, `POC 6h`, `POC 24h` y *Liquidity Pools* de barrido de stops) para fijar entradas límite de alta precisión.
* **`gestor_ordenes.py` (v2.0):** Ejecutor en nube XM con candado Demo para órdenes divididas (`65% TP1 + 35% TP2`), modificación, cancelación por ticket o símbolo, cierre y expiración horaria nativa.
* **`check_planta.py` & `quant_lab/sincronizar_bitacora_ml.py`:** Tablero Andon unificado (`AST + UTF-8 sin BOM + 13 pruebas unitarias`) y etiquetador automático e idempotente (`meta_label`) para entrenar el futuro *Meta-Labeler*.

### 3.3 Documentación Científica y Gobernanza Asociada
* `CONTEXTO_IA_OPERATIVO.md`: Constitución operativa y mandato de autonomía cuantitativa.
* `ESTUDIO_CADENA_9_PASOS_2026.md`: Cadena de 9 estudios empíricos (*Out-of-Sample* + estrés `TCA`) y setup certificado **`GOLD# SHORT Londres/NY (H1)`**.
* `PROTOCOLO_TRANSICION_REAL.md`: Compuertas estadísticas obligatorias para escalar a cuenta real (`$3,000 MXN`).
* PROTOCOLO_EXPERIMENTACION.md: Estándar formal de experimentación iterativa en 6 etapas, trazabilidad determinista de SL/TP y protocolo de relevo de turno (estado_planta.json).
