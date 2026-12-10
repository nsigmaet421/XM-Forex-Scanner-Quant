# XM Forex Scanner & Quantitative Execution Engine (`v13.0` — Candidata a Paper Trading)

> **Proposito de este documento:** Bitacora tecnica, cientifica y operativa de **reconstruccion total** (*Disaster Recovery*). Esta redactada para que, partiendo desde cero y sin contexto previo, sea posible entender toda la evolucion del proyecto, la fisica exacta de la cuenta **XM Global Ultra Low Micro (MXN)**, por que se tomaron cada una de las decisiones matematicas y como levantar el ecosistema completo en minutos.

---

## 1. Historia del Proyecto: De Idea Inicial a Sistema Cuantitativo Auditado

Este sistema nacio con el objetivo de construir un **motor algoritmico autonomo** capaz de analizar el mercado Forex en tiempo real, filtrar ruido estadistico, gestionar el riesgo de forma estricta sobre un capital inicial real de **$3,000.00 MXN** y ejecutar ordenes automaticamente en **MetaTrader 5 (XM Global Limited)** sin intervencion emocional.

### Evolucion Cronologica y Lecciones Aprendidas (Lo que funciono vs. Lo que se descarto)

1. **Version 1.0 – 3.0 (Base Tecnica y Conexion):**
   * Se construyo el escaner con medias moviles (`EMA 20/50/200`), `RSI 14`, `ATR 14`, `ADX 14` y `Z-Score`, conectado a Twelve Data y Yahoo Finance.
   * **Primer hallazgo critico:** Operar solo con indicadores tecnicos clasicos generaba demasiadas senales falsas en mercados laterales y no contemplaba el tipo de cambio real `USD/MXN` ni las restricciones de margen de una cuenta en pesos mexicanos.
2. **Version 4.0 – 6.0 (Gestion de Riesgo Institucional + Puente MT5 + Noticias):**
   * Se incorporo **Criterio de Kelly Fraccionario (`0.25x`)**, **Matriz de Correlacion en Tiempo Real (`r <= 0.75`)** para evitar duplicar riesgo en divisas hermanas, **Escudo de Calendario Economico (`news_shield.py`)** que bloquea entradas 60 minutos antes de noticias de alto impacto (Fed, BoJ, NFP) y el **Puente JSON bidireccional** hacia el Expert Advisor **`XM_Bridge_Executor.mq5`** en MetaTrader 5.
3. **Version 7.0 – 8.2 (Geometria Fractal, Teoria del Caos, Kalman y Ornstein-Uhlenbeck):**
   * **Problema detectado:** Los indicadores clasicos tienen retraso (*lag*) y fallan cuando el mercado entra en ruido aleatorio.
   * **Solucion matematica:**
     * **Exponente de Hurst (`R/S` de Mandelbrot):** Mide la memoria fractal de la serie. Si `0.47 <= H <= 0.53` (caminata aleatoria), el bot bloquea cualquier operacion. Si `H > 0.53` (persistencia), habilita seguimiento de tendencia; si `H < 0.47` (antipersistencia), habilita reversion elastica.
     * **Entropia de Permutacion (`perm_entropy`):** Bloquea el mercado cuando el desorden estructural supera `0.96`.
     * **Filtro de Kalman 1D (`kalman_filter`):** Estima la velocidad oculta de tendencia sin el retraso de las EMAs.
     * **Proceso de Ornstein-Uhlenbeck (`ou_halflife`):** En rangos, mide la velocidad de reversion a la media (*half-life*) y exige que este entre `2` y `48` velas antes de operar contra-tendencia.
     * **Ajuste de Ratio Riesgo/Beneficio (`RR = 2.50`):** Dejar correr las tendencias hasta `2.5x` el riesgo inicial elevo significativamente la esperanza matematica.
4. **Version 9.0 – 9.1 (Experimento Anti-Stop-Hunt — Descartado):**
   * Se probo entrar por mechas largas de barrido de liquidez (`Liquidity Sweep`) y desplazar el *Stop Loss* lejos de numeros redondos (`.00` y `.50`).
   * **Resultado cientifico:** Agrandar el *Stop Loss* aumento las perdidas cuando el precio continuaba cayendo y elevo la probabilidad de ruina a `7.20%`. **Se descarto y se restauro el nucleo `v8.2`.**
5. **Version 10.0 – 12.0 (Piramidacion Antifragil + IA de Salidas Dinamicas + Doble Frecuencia):**
   * **Piramidacion Antifragil (*Zero-Risk Pyramiding*):** Cuando una posicion avanza `+1.5x` veces el riesgo inicial, el sistema mueve el `SL` a ganancia asegurada (`entry + 0.15 * init_risk`, dejando el riesgo neto en `$0 MXN`) y anade un **segundo bloque de refuerzo (`0.65x` del lote)** si `Kalman` y `Hurst > 0.53` confirman continuacion.
   * **Doble Frecuencia Sincronizada (`escaner_multi.py`):** Reloj lento de apertura (`1h` / `4h` al cierre de vela) combinado con reloj rapido de vigilancia dinamica cada **15 minutos (`900s`)** mientras haya posiciones abiertas.
6. **Version 13.0 Actual (Torneo de 15–19 Anos Reales de XM — `CANDIDATA A PAPER TRADING`):**
   * **El descubrimiento mas importante del proyecto:** Al exportar directamente desde MetaTrader 5 los historiales completos de **15 a 19 anos (2007–2026)** y auditar 13 activos distintos (Forex, Oro, Indices, Gas Natural y Criptomonedas) con sus contratos y spreads reales de XM:
     * Se descubrio que `AUD/USD`, `EUR/JPY`, `GBP/JPY`, `USD/CHF`, `ETH/USD`, `CHN50` y `NGAS` pierden dinero o empatan a largo plazo.
     * **Unicamente `USD/JPY` (`PF 1.28`, `OOS PF 1.39`) y `CAD/JPY` (`PF 1.03`, `OOS PF 1.09`) demostraron ventaja estructural sostenida durante 15 anos completos**, aprobando **las 6 puertas cientificas de la Etapa 5** al mismo tiempo (`OOS PF = 1.30`, `130 trades OOS`, `+$576.97 MXN OOS`, `PBO = 9.0%`, `0.00%` probabilidad de ruina).
7. **Auditorias Doctrinales Negativas (Experimentos 2A, 2B y 3A — Descartados por Rigor Cientifico):**
   * Siguiendo la doctrina de **Marcos Lopez de Prado (*AFML*)**, **James Hamilton** y **Lo & MacKinlay**, se sometio a `v13.0` a tres pruebas estrictas fuera de muestra:
     * *Triple Barrier corta (`72h`) + Meta-Labeling (`Purging + Embargo + Sample Uniqueness`)*: `AUC OOS = 0.532 < 0.55` y `Prob(B > A) = 51.1%` -> **Descartado.**
     * *Hurst por Variance-Ratio (Lo & MacKinlay)*: `Prob(B > A) = 28.9%` -> **Descartado (Hurst R/S actual es superior).**
     * *Filtro Causal Markov-Switching de Hamilton (3 estados)*: `Prob(B > A) = 51.8%` -> **Descartado.**

---

## 2. Especificaciones Exactas de la Cuenta y Mecanica Operativa

### Configuracion de Cuenta (XM Global Limited)
* **Tipo de cuenta:** `Ultra Low Micro` (Swap-Free = `True`, sin comisiones por lote, spreads desde `0.8 pips`).
* **Divisa base:** `MXN` (Pesos Mexicanos).
* **Capital base de diseno:** `$3,000.00 MXN` (escalable proporcionalmente a `$30,000.00 MXN+`).
* **Apalancamiento:** `1:100` *(Punto optimo institucional: congela solo ~$69 MXN de garantia por operacion de `0.35` Micro, dejando >93% de margen libre y manteniendo el nivel de margen >1,400%, lejos del Stop Out de 20%)*.
* **Tamano de contrato (`contract_size`):** `1,000` unidades por `1.00` lote Micro (`min_lot = 0.01`, `lot_step = 0.01`).

### Reglas de Gestion de Riesgo y Ejecucion
* **Riesgo por operacion:** `1.00%` del balance (`$30.00 MXN` en cuenta de `$3,000 MXN`).
* **Stop Loss Estructural:** `min(entry - 2.20 * ATR, swing_low_20 - 0.25 * ATR)` para compras (inverso en ventas).
* **Take Profit:** `2.50x` la distancia del riesgo (`RR = 2.50`).
* **Duracion maxima:** `336 horas` (14 dias) en perfil `mediano_plazo` (`4h / 1day`) y `48 horas` en `corto_plazo` (`1h / 4h`).
* **Frenos de seguridad:**
  * *Kill Switch Diario:* Bloquea nuevas entradas si la perdida del dia alcanza `-2.0%` (`-$60.00 MXN`).
  * *Escudo de Correlacion:* Bloquea abrir un segundo activo si su correlacion movil supera `0.75` con una posicion abierta.
  * *Escala Demo (`demo_scale`):* En `xm_forex/mt5_bridge.py`, `demo_scale=0.01` envia el lote minimo (`0.01`) durante pruebas en Demo; **cambiar a `demo_scale=1.0` al pasar a cuenta Real**.
﻿# XM Forex Scanner & Quantitative Execution Engine (`v13.0` — Candidata a Paper Trading)

> **Propósito de este documento:** Bitácora técnica, científica y operativa de **reconstrucción total** (*Disaster Recovery*). Está redactada para que, partiendo desde cero y sin contexto previo, sea posible entender toda la evolución del proyecto, la física exacta de la cuenta **XM Global Ultra Low Micro (MXN)**, por qué se tomaron cada una de las decisiones matemáticas y cómo levantar el ecosistema completo en minutos.

---

## 1. Historia del Proyecto: De Idea Inicial a Sistema Cuantitativo Auditado

Este sistema nació con el objetivo de construir un **motor algorítmico autónomo** capaz de analizar el mercado Forex en tiempo real, filtrar ruido estadístico, gestionar el riesgo de forma estricta sobre un capital inicial real de **$3,000.00 MXN** y ejecutar órdenes automáticamente en **MetaTrader 5 (XM Global Limited)** sin intervención emocional.

### Evolución Cronológica y Lecciones Aprendidas (Lo que funcionó vs. Lo que se descartó)

1. **Versión 1.0 – 3.0 (Base Técnica y Conexión):**
   * Se construyó el escáner con medias móviles (`EMA 20/50/200`), `RSI 14`, `ATR 14`, `ADX 14` y `Z-Score`, conectado a Twelve Data y Yahoo Finance.
   * **Primer hallazgo crítico:** Operar solo con indicadores técnicos clásicos generaba demasiadas señales falsas en mercados laterales y no contemplaba el tipo de cambio real `USD/MXN` ni las restricciones de margen de una cuenta en pesos mexicanos.
2. **Versión 4.0 – 6.0 (Gestión de Riesgo Institucional + Puente MT5 + Noticias):**
   * Se incorporó **Criterio de Kelly Fraccionario (`0.25x`)**, **Matriz de Correlación en Tiempo Real (`r <= 0.75`)** para evitar duplicar riesgo en divisas hermanas, **Escudo de Calendario Económico (`news_shield.py`)** que bloquea entradas 60 minutos antes de noticias de alto impacto (Fed, BoJ, NFP) y el **Puente JSON bidireccional** hacia el Expert Advisor **`XM_Bridge_Executor.mq5`** en MetaTrader 5.
3. **Versión 7.0 – 8.2 (Geometría Fractal, Teoría del Caos, Kalman y Ornstein-Uhlenbeck):**
   * **Problema detectado:** Los indicadores clásicos tienen retraso (*lag*) y fallan cuando el mercado entra en ruido aleatorio.
   * **Solución matemática:**
     * **Exponente de Hurst (`R/S` de Mandelbrot):** Mide la memoria fractal de la serie. Si `0.47 <= H <= 0.53` (caminata aleatoria), el bot bloquea cualquier operación. Si `H > 0.53` (persistencia), habilita seguimiento de tendencia; si `H < 0.47` (antipersistencia), habilita reversión elástica.
     * **Entropía de Permutación (`perm_entropy`):** Bloquea el mercado cuando el desorden estructural supera `0.96`.
     * **Filtro de Kalman 1D (`kalman_filter`):** Estima la velocidad oculta de tendencia sin el retraso de las EMAs.
     * **Proceso de Ornstein-Uhlenbeck (`ou_halflife`):** En rangos, mide la velocidad de reversión a la media (*half-life*) y exige que esté entre `2` y `48` velas antes de operar contra-tendencia.
     * **Ajuste de Ratio Riesgo/Beneficio (`RR = 2.50`):** Dejar correr las tendencias hasta `2.5x` el riesgo inicial elevó significativamente la esperanza matemática.
4. **Versión 9.0 – 9.1 (Experimento Anti-Stop-Hunt — Descartado):**
   * Se probó entrar por mechas largas de barrido de liquidez (`Liquidity Sweep`) y desplazar el *Stop Loss* lejos de números redondos (`.00` y `.50`).
   * **Resultado científico:** Agrandar el *Stop Loss* aumentó las pérdidas cuando el precio continuaba cayendo y elevó la probabilidad de ruina a `7.20%`. **Se descartó y se restauró el núcleo `v8.2`.**
5. **Versión 10.0 – 12.0 (Piramidación Antifrágil + IA de Salidas Dinámicas + Doble Frecuencia):**
   * **Piramidación Antifrágil (*Zero-Risk Pyramiding*):** Cuando una posición avanza `+1.5x` veces el riesgo inicial, el sistema mueve el `SL` a ganancia asegurada (`entry + 0.15 * init_risk`, dejando el riesgo neto en `$0 MXN`) y añade un **segundo bloque de refuerzo (`0.65x` del lote)** si `Kalman` y `Hurst > 0.53` confirman continuación.
   * **Doble Frecuencia Sincronizada (`escaner_multi.py`):** Reloj lento de apertura (`1h` / `4h` al cierre de vela) combinado con reloj rápido de vigilancia dinámica cada **15 minutos (`900s`)** mientras haya posiciones abiertas.
6. **Versión 13.0 Actual (Torneo de 15–19 Años Reales de XM — `CANDIDATA A PAPER TRADING`):**
   * **El descubrimiento más importante del proyecto:** Al exportar directamente desde MetaTrader 5 los historiales completos de **15 a 19 años (2007–2026)** y auditar 13 activos distintos (Forex, Oro, Índices, Gas Natural y Criptomonedas) con sus contratos y spreads reales de XM:
     * Se descubrió que `AUD/USD`, `EUR/JPY`, `GBP/JPY`, `USD/CHF`, `ETH/USD`, `CHN50` y `NGAS` pierden dinero o empatan a largo plazo.
     * **Únicamente `USD/JPY` (`PF 1.28`, `OOS PF 1.39`) y `CAD/JPY` (`PF 1.03`, `OOS PF 1.09`) demostraron ventaja estructural sostenida durante 15 años completos**, aprobando **las 6 puertas científicas de la Etapa 5** al mismo tiempo (`OOS PF = 1.30`, `130 trades OOS`, `+$576.97 MXN OOS`, `PBO = 9.0%`, `0.00%` probabilidad de ruina).
7. **Auditorías Doctrinales Negativas (Experimentos 2A, 2B y 3A — Descartados por Rigor Científico):**
   * Siguiendo la doctrina de **Marcos López de Prado (*AFML*)**, **James Hamilton** y **Lo & MacKinlay**, se sometió a `v13.0` a tres pruebas estrictas fuera de muestra:
     * *Triple Barrier corta (`72h`) + Meta-Labeling (`Purging + Embargo + Sample Uniqueness`)*: `AUC OOS = 0.532 < 0.55` y `Prob(B > A) = 51.1%` -> **Descartado.**
     * *Hurst por Variance-Ratio (Lo & MacKinlay)*: `Prob(B > A) = 28.9%` -> **Descartado (Hurst R/S actual es superior).**
     * *Filtro Causal Markov-Switching de Hamilton (3 estados)*: `Prob(B > A) = 51.8%` -> **Descartado.**

---

## 2. Especificaciones Exactas de la Cuenta y Mecánica Operativa

### Configuración de Cuenta (XM Global Limited)
* **Tipo de cuenta:** `Ultra Low Micro` (Swap-Free = `True`, sin comisiones por lote, spreads desde `0.8 pips`).
* **Divisa base:** `MXN` (Pesos Mexicanos).
* **Capital base de diseño:** `$3,000.00 MXN` (escalable proporcionalmente a `$30,000.00 MXN+`).
* **Apalancamiento:** `1:100` *(Punto óptimo institucional: congela solo ~$69 MXN de garantía por operación de `0.35` Micro, dejando >93% de margen libre y manteniendo el nivel de margen >1,400%, lejos del Stop Out de 20%)*.
* **Tamaño de contrato (`contract_size`):** `1,000` unidades por `1.00` lote Micro (`min_lot = 0.01`, `lot_step = 0.01`).

### Reglas de Gestión de Riesgo y Ejecución
* **Riesgo por operación:** `1.00%` del balance (`$30.00 MXN` en cuenta de `$3,000 MXN`).
* **Stop Loss Estructural:** `min(entry - 2.20 * ATR, swing_low_20 - 0.25 * ATR)` para compras (inverso en ventas).
* **Take Profit:** `2.50x` la distancia del riesgo (`RR = 2.50`).
* **Duración máxima:** `336 horas` (14 días) en perfil `mediano_plazo` (`4h / 1day`) y `48 horas` en `corto_plazo` (`1h / 4h`).
* **Frenos de seguridad:**
  * *Kill Switch Diario:* Bloquea nuevas entradas si la pérdida del día alcanza `-2.0%` (`-$60.00 MXN`).
  * *Escudo de Correlación:* Bloquea abrir un segundo activo si su correlación móvil supera `0.75` con una posición abierta.
  * *Escala Demo (`demo_scale`):* En `xm_forex/mt5_bridge.py`, `demo_scale=0.01` envía el lote mínimo (`0.01`) durante pruebas en Demo; **cambiar a `demo_scale=1.0` al pasar a cuenta Real**.

---

## 3. Arquitectura del Proyecto (Mapa de Archivos)

```text
XM_Forex_Scanner_Final/
├── config.json                  # Parámetros maestros (pares USD/JPY, CAD/JPY, perfiles 1h/4h y 4h/1day)
├── main.py                      # Motor principal de escaneo, tamaño de lote, correlación y puente MT5
├── escaner_multi.py             # Orquestador v12.0 de Doble Frecuencia (Apertura 1h/4h + Vigilancia 15m)
├── run_etapa5.py                # Validador científico completo (Walk-Forward OOS + Costos x2 + Monte Carlo)
├── auditoria_cientifica.py      # Métricas institucionales (Sharpe, Sortino, Calmar, VaR/CVaR, PBO, Heatmap)
├── importar_mt5.py              # Importador de barras históricas CSV desde MetaTrader 5 a UTC
├── dashboard.py                 # Tablero visual interactivo en Streamlit
├── 1_SOLO_CORTO_PLAZO.bat       # Ejecutable directo horizonte 1h / 4h
├── 2_SOLO_MEDIANO_PLAZO.bat     # Ejecutable directo horizonte 4h / 1day
├── 3_AMBOS_PLAZOS.bat           # Ejecutable dual recomendado (opera ambos horizontes sincronizados)
├── mt5_ea/
│   └── XM_Bridge_Executor.mq5   # Robot Expert Advisor v5.0 en MQL5 para MetaTrader 5
└── xm_forex/
    ├── indicators.py            # Hurst R/S, Entropía de Permutación, Kalman 1D, Ornstein-Uhlenbeck, ATR, ADX
    ├── decide.py                # Motor de decisión dual (Tendencia Fractal vs. Reversión OU)
    ├── strategy.py              # Orquestación de features, régimen y reglas de entrada
    ├── risk.py                  # Cálculo exacto de valor de pip en MXN, margen, lote y correlación
    ├── simulator.py             # Gestión de posiciones virtuales, Break-Even, Trailing ATR y Kill Switch
    ├── backtest.py              # Simulador histórico de cartera compartida con Piramidación Antifrágil
    ├── ml_filter.py             # Filtro probabilístico de entrada (Regresión Logística regularizada)
    ├── ml_exit.py               # Clasificador ML de salidas dinámicas (CLOSE_EARLY ante agotamiento)
    ├── news_shield.py           # Escudo de calendario económico de alto impacto
    ├── mt5_bridge.py            # Exportador de órdenes JSON hacia Common\Files\xm_ordenes.json
    ├── science_suite.py         # Suite de riesgo institucional y cálculo de Overfitting (PBO)
    ├── triple_barrier.py        # Etiquetador Triple Barrera (Marcos López de Prado)
    ├── meta_labeling.py         # Purging, Embargo y Sample Uniqueness
    ├── microstructure.py        # Perfil de spread medido por hora UTC
    ├── history.py               # Gestión y validación de integridad de caché histórico
    └── db.py                    # Base de datos SQLite de señales y operaciones
```

---

## 4. Guía Rápida de Reconstrucción desde Cero (Disaster Recovery)

Si alguna vez pierdes tu computadora o reinstalas Windows, sigue estos 5 pasos para levantar todo el sistema en menos de 15 minutos:

1. **Clonar repositorio y crear entorno:**
   ```powershell
   git clone <URL_DE_TU_REPO_GITHUB>
   cd XM_Forex_Scanner_Final
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Configurar credenciales:** Copia `.env.example` a `.env` y coloca tu clave gratuita de `TWELVEDATA_API_KEY`.
3. **Instalar el Robot Ejecutor en MetaTrader 5 (XM Global):**
   * Abre **XM Global MT5** > presiona **`F4`** (MetaEditor).
   * Copia `mt5_ea/XM_Bridge_Executor.mq5` dentro de `MQL5\Experts\Advisors\` y presiona **`F7`** para compilar (`0 errors`).
   * En MT5, activa el botón superior **Algo Trading** en verde, abre gráficos de **`USDJPY#`** y **`CADJPY#`**, y arrastra `XM_Bridge_Executor` a un gráfico (marcando *Allow Algo Trading*).
4. **Descargar/Importar historial largo de XM MT5:**
   * En MT5 (`Herramientas > Opciones > Gráficos`), fija *Máx. barras en el gráfico* en `Unlimited`.
   * Exporta `USDJPY#` y `CADJPY#` en `H4` y `D1` e impórtalos con:
     ```powershell
     py importar_mt5.py USDJPY_4h.csv USDJPY_1day.csv CADJPY_4h.csv CADJPY_1day.csv --utc-offset 2
     ```
5. **Validar y Arrancar el Monitor en Vivo:**
   ```powershell
   py run_etapa5.py
   # Luego haz doble clic en 3_AMBOS_PLAZOS.bat -> Opcion 2 (Monitor continuo)
   ```

---

## 5. Path Consolidado de I+D+i y Escalamiento Futuro

### Estado Actual vs. Siguientes Fases
* **Fase 1 — Robustez Operativa (`✅ COMPLETADA`):** Integridad de datos, costos x2.0, Kill Switch `-2%`, correlación rolling y 15 años oficiales de XM.
* **Fase 2 — Régimen Probabilístico (`✅ AUDITADA`):** Evaluados Lo & MacKinlay VR y Hamilton Markov-Switching; se conserva el núcleo fractal `v13.0` por superioridad en *Out-of-Sample* (`OOS PF 1.30`).
* **Fase 3 — Triple Barrier + Meta-Labeling (`✅ AUDITADA`):** Implementados `triple_barrier.py` y `meta_labeling.py` (*Purging + Embargo + Uniqueness*). Se mantiene `v13.0` como baseline ganador.
* **Fase 4 — Validación en Vivo Demo & Transición a Real (`🔄 EN CURSO`):**
  1. Acumular **4 a 8 semanas** de ejecución en cuenta Demo verificando sincronía exacta entre Python y XM MT5.
  2. Cambiar `demo_scale=1.0` en `xm_forex/mt5_bridge.py` y arrancar en cuenta **Real Ultra Low Micro (`$3,000 MXN`)** con riesgo `1.0%` (`$30 MXN`/trade).
* **Fase 5 — Escalamiento Multi-Activo (`$30,000 MXN+` — Largo Plazo):**
  * Al escalar el capital a `$30,000 MXN` (manteniendo apalancamiento `1:100` y subiendo gradualmente riesgo hacia el óptimo de Kelly `2.0% – 2.5%`), se habilitan contratos de **Oro (`GOLD#`, `0.01` lot = `~$300 MXN` riesgo)** y **Solana (`SOLUSD#`)** mediante modelos especialistas dedicados por activo en un laboratorio aislado.

---

## 3. Arquitectura del Proyecto (Mapa de Archivos)

```text
XM_Forex_Scanner_Final/
├── config.json                  # Parametros maestros (pares USD/JPY, CAD/JPY, perfiles 1h/4h y 4h/1day)
├── main.py                      # Motor principal de escaneo, tamano de lote, correlacion y puente MT5
├── escaner_multi.py             # Orquestador v12.0 de Doble Frecuencia (Apertura 1h/4h + Vigilancia 15m)
├── run_etapa5.py                # Validador cientifico completo (Walk-Forward OOS + Costos x2 + Monte Carlo)
├── auditoria_cientifica.py      # Metricas institucionales (Sharpe, Sortino, Calmar, VaR/CVaR, PBO, Heatmap)
├── importar_mt5.py              # Importador de barras historicas CSV desde MetaTrader 5 a UTC
├── dashboard.py                 # Tablero visual interactivo en Streamlit
├── 1_SOLO_CORTO_PLAZO.bat       # Ejecutable directo horizonte 1h / 4h
├── 2_SOLO_MEDIANO_PLAZO.bat     # Ejecutable directo horizonte 4h / 1day
├── 3_AMBOS_PLAZOS.bat           # Ejecutable dual recomendado (opera ambos horizontes sincronizados)
├── mt5_ea/
│   └── XM_Bridge_Executor.mq5   # Robot Expert Advisor v5.0 en MQL5 para MetaTrader 5
└── xm_forex/
    ├── indicators.py            # Hurst R/S, Entropia de Permutacion, Kalman 1D, Ornstein-Uhlenbeck, ATR, ADX
    ├── decide.py                # Motor de decision dual (Tendencia Fractal vs. Reversion OU)
    ├── strategy.py              # Orquestacion de features, regimen y reglas de entrada
    ├── risk.py                  # Calculo exacto de valor de pip en MXN, margen, lote y correlacion
    ├── simulator.py             # Gestion de posiciones virtuales, Break-Even, Trailing ATR y Kill Switch
    ├── backtest.py              # Simulador historico de cartera compartida con Piramidacion Antifragil
    ├── ml_filter.py             # Filtro probabilistico de entrada (Regresion Logistica regularizada)
    ├── ml_exit.py               # Clasificador ML de salidas dinamicas (CLOSE_EARLY ante agotamiento)
    ├── news_shield.py           # Escudo de calendario economico de alto impacto
    ├── mt5_bridge.py            # Exportador de ordenes JSON hacia Common\Files\xm_ordenes.json
    ├── science_suite.py         # Suite de riesgo institucional y calculo de Overfitting (PBO)
    ├── triple_barrier.py        # Etiquetador Triple Barrera (Marcos Lopez de Prado)
    ├── meta_labeling.py         # Purging, Embargo y Sample Uniqueness
    ├── microstructure.py        # Perfil de spread medido por hora UTC
    ├── history.py               # Gestion y validacion de integridad de cache historico
    └── db.py                    # Base de datos SQLite de senales y operaciones
```

---

## 4. Guia Rapida de Reconstruccion desde Cero (Disaster Recovery)

1. Clonar repositorio y crear entorno virtual (`py -m venv .venv` + `pip install -r requirements.txt`).
2. Copiar `.env.example` a `.env` y colocar tu clave gratuita de `TWELVEDATA_API_KEY`.
3. Abrir XM Global MT5 -> `F4` (MetaEditor) -> copiar `mt5_ea/XM_Bridge_Executor.mq5` a `MQL5\Experts\Advisors\` -> compilar con `F7` (`0 errors`) y activar el boton superior **Algo Trading** en verde.
4. En MT5 (`Herramientas > Opciones > Graficos`), fijar *Max. barras en el grafico* en `Unlimited`, exportar `USDJPY#` y `CADJPY#` (`H4` y `D1`) e importar con `py importar_mt5.py ... --utc-offset 2`.
5. Validar con `py run_etapa5.py` y ejecutar `3_AMBOS_PLAZOS.bat` -> Opcion `2`.

---

## 5. Path Consolidado de I+D+i y Escalamiento Futuro

* **Fase 1 — Robustez Operativa (COMPLETADA):** Integridad de datos, costos x2.0, Kill Switch `-2%`, correlacion rolling y 15 anos oficiales de XM.
* **Fase 2 — Regimen Probabilistico (AUDITADA):** Evaluados Lo & MacKinlay VR y Hamilton Markov-Switching; se conserva el nucleo fractal `v13.0` (`OOS PF 1.30`).
* **Fase 3 — Triple Barrier + Meta-Labeling (AUDITADA):** Implementados `triple_barrier.py` y `meta_labeling.py` (*Purging + Embargo + Uniqueness*). Se mantiene `v13.0` como baseline ganador.
* **Fase 4 — Validacion en Vivo Demo & Transicion a Real (EN CURSO):** Acumular 4 a 8 semanas en Demo y luego cambiar `demo_scale=1.0` en `xm_forex/mt5_bridge.py` para operar en cuenta Real Ultra Low Micro (`$3,000 MXN`).
* **Fase 5 — Escalamiento Multi-Activo (`$30,000 MXN+`):** Al escalar capital a `$30,000 MXN` (manteniendo apalancamiento `1:100` y subiendo riesgo gradualmente hacia Kelly `2.0% - 2.5%`), habilitar contratos de Oro (`GOLD#`) y Solana (`SOLUSD#`) mediante modelos especialistas dedicados.

---

## 6. Inteligencia Artificial (Machine Learning) y Mecanica Operativa en Vivo

### Rol Exacto del Machine Learning (Regresion Logistica Regularizada)
En este sistema, el **Machine Learning NO intenta predecir la direccion del precio por si solo** (lo cual genera sobreajuste), sino que funciona como un **auditor probabilistico de doble filtro** entrenado estrictamente sin mirar el futuro (*Walk-Forward*):

1. **Filtro Probabilistico de Entrada (`xm_forex/ml_filter.py`):**
   * **Cuando actua:** Antes de ejecutar cualquier senal aprobada por los filtros fractales (`Hurst R/S`, `Entropia`, `Kalman` y `OU`) en horizonte de mediano plazo (`4h / 1day`).
   * **Como decide:** Evalua un vector de estado (`ADX`, `RSI`, `Z-Score`, `ATR_ratio`, distancia normalizada a `EMA20` y `EMA200`, hora UTC y direccion) mediante una **Regresion Logistica con escalado estandar (`StandardScaler` + penalizacion `L2`)**. Si la probabilidad estimada de exito es menor a `0.48` (`ml_min_prob`), descarta la operacion.
2. **Clasificador de Salidas Dinamicas (`xm_forex/ml_exit.py`):**
   * **Cuando actua:** Cada **15 minutos** durante el ciclo de vigilancia rapida, unicamente sobre operaciones abiertas que ya acumulan una ganancia flotante igual o superior a **`+0.85R`**.
   * **Como decide:** Analiza si el impulso de Kalman se esta agotando y si sube la entropia. Si la probabilidad de continuacion cae por debajo de **`0.36`**, emite la instruccion **`CLOSE_EARLY`** hacia MetaTrader 5 para asegurar la ganancia flotante antes de un retroceso.

### Mecanica Completa del Ciclo de Vida de una Operacion (Lazo Cerrado)
1. **Descubrimiento (Python — Reloj Lento `1h` / `4h`):** `escaner_multi.py` actualiza velas, verifica el **Escudo de Noticias** (`news_shield.py`), revisa el **Kill Switch Diario (`-2.0%`)** y valida que la correlacion entre `USD/JPY` y `CAD/JPY` sea `<= 0.75`.
2. **Dimensionamiento Exacto (`xm_forex/risk.py`):** Consulta el tipo de cambio `USD/MXN` en vivo desde MT5 y calcula el lote Micro exacto para que la distancia al `Stop Loss` equivalga al **`1.00%` del balance (`$30.00 MXN` en cuenta de `$3,000 MXN`)**.
3. **Transmision por Puente JSON (`xm_forex/mt5_bridge.py`):** Escribe la orden con un `id` unico en `MetaQuotes\Terminal\Common\Files\xm_ordenes.json`.
4. **Ejecucion y Defensa Tick-a-Tick (`mt5_ea/XM_Bridge_Executor.mq5`):**
   * Cada 5 segundos lee el archivo JSON y ejecuta la orden en `USDJPY#` o `CADJPY#`.
   * **Break-Even + Trailing Stop ATR:** Al avanzar `+1.5R`, sube el `Stop Loss` por encima del precio de entrada (`entry + 0.15 * init_risk`, eliminando el riesgo de perdida) y lo arrastra detras del precio a `2.0 * ATR(4H)`.
   * **Piramidacion Antifragil (`_PYR`):** En ese mismo punto (`+1.5R`, ya con riesgo neto `$0 MXN`), abre automaticamente un segundo bloque de refuerzo del **`65%`** del lote inicial para multiplicar la ganancia si la tendencia continua.


## Cierre de la fase de investigación del sizing (motor 3H)

Fecha: 2026-12-11
Dataset: XM MT5, 90,000 velas M1, 3 meses (sep-dic 2026), 487 ventanas de 180m.

### Comparación de 3 métodos para predecir toque de SL de 30 pips en 180m

| Dirección | Método | Err (pp) | Brier | LogLoss | AUC | Veredicto |
|---|---|---|---|---|---|---|
| LONG | Poisson Condicional (m=5) | 1.33 | 0.1132 | 0.3853 | 0.5569 | Calibración precisa, AUC débil |
| LONG | safety_10m (9 features) | 3.96 | 0.1019 | 0.3514 | **0.7155** | **Mejor en LONG** |
| LONG | mc_robust (corregido) | 4.79 | 0.1909 | 0.7127 | 0.5310 | Descalibrado |
| SHORT | Poisson Condicional (m=5) | 6.40 | 0.0710 | 0.2672 | **0.7089** | **Mejor en SHORT** |
| SHORT | safety_10m (9 features) | 7.75 | 0.0762 | 0.2940 | 0.4840 | Azar en SHORT |
| SHORT | mc_robust (corregido) | 10.23 | 0.1611 | 0.6124 | 0.3700 | Peor que azar |

### Regla operativa final

- **LONG**: usar `safety_10m` (9 features) como filtro de entrada y sizing base.
- **SHORT**: usar `Poisson Condicional` (m=5) como sizing base.
- **`mc_robust`**: descartado del sizing. No usar sus probabilidades crudas para clasificación binaria.
- **No promover el motor 3H a producción** con N=147. Mantener en demo con sizing conservador.

### Limitaciones

- N=147 ventanas de test. IC95% del AUC es amplio (~0.60-0.80). No es concluyente al 95%.
- La asimetría LONG/SHORT es consistente con Dukascopy, pero requiere más datos (6-12 meses de XM MT5) para confirmar.
- El spread de XM MT5 (1.0-1.4 pips) degrada la calibración vs. Dukascopy (sin spread real).

### Conclusión

La fase de investigación del sizing para el motor 3H está cerrada. Ningún método tiene edge concluyente con N=147. La compuerta de producción sigue cerrada. El motor 3H se queda en demo con la regla asimétrica (safety para LONG, Poisson para SHORT) y sizing conservador, mientras se acumulan más datos.

