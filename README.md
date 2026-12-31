# XM Forex & Crypto Quantitative Scanner — Arquitectura Híbrida (Python/MT5 + IA)

Sistema analítico y de ejecución bajo demanda que combina **motores econométricos calibrados en Python + MetaTrader 5 (MT5)** con la síntesis macroeconómica, interpretación matemática y gestión de riesgo institucional de un **LLM (IA)**.

---

## 1. Estructura Ordenada del Repositorio

```text
XM_Forex_Scanner_Final/
├── quant_lab/                      # LÍNEA DE I+D ECONOMÉTRICO Y ANÁLISIS (KAIZEN)
│   ├── mesa_analisis.py            # [ORQUESTADOR PRINCIPAL v2.0] Regímenes DFA-1, RVOL, Cointegración y Bitácora CSV
│   ├── microestructura_v2.py       # [PILAR 2] Volatilidad Parkinson, Eficiencia de Vela y Curtosis/Colas Pesadas
│   ├── riesgo_portafolio_var.py    # [PILAR 3] Value at Risk (VaR 95%/99%), CVaR y Exposición Nocional USD
│   ├── backtest_rapido.py          # [PILAR 4] Validador Walk-Forward Híbrido (2,600 velas H1 sin look-ahead bias)
│   ├── sincronizar_datos.py        # Auditor de integridad MT5 -> disco local (detecta velas congeladas)
│   ├── econometria_v1.py           # Módulo individual de régimen DFA-1 y drivers inter-mercado
│   ├── cointegracion_v1.py         # Módulo individual de pares hermanos (OLS Beta + Half-Life Kendall)
│   ├── ROADMAP_QUANT.md            # Bitácora técnica de calibraciones en RAM y hallazgos empíricos
│   └── data_cache/                 # Caché local verificado de historiales MT5 (ignorado en Git)
│
├── diagnostico_rayos_x.py          # Escáner rápido multi-activo + Matriz de correlación 48h
├── auditor_profundo.py             # Zoom estadístico: Conos Empíricos, Monte Carlo First-Passage y Lotaje USD
├── ejecutor_demo.py                # Ejecutor seguro con candado estricto de cuenta DEMO
├── dividir_orden_servidor.py       # División autónoma en servidor XM (TP1 parcial + TP2 final sin PC encendida)
└── post_mortem_edge.py             # Auditoría forense de historial cerrado (Win Rate, Profit Factor, Payoff)
```

---

## 2. Los 4 Pilares Cuantitativos (Calibrados bajo Disciplina Kaizen)

Todo módulo matemático ejecuta un **auto-test de calibración en RAM** sobre procesos estocásticos sintéticos antes de analizar cotizaciones reales:

1. **Memoria Fractal & Regímenes (`mesa_analisis.py`):** Exponente de Hurst mediante *Detrended Fluctuation Analysis* (`DFA-1`, calibrado en ruido blanco `Media_RW ≈ 0.50`), autocorrelación `AR(1)`, `RVOL` por hora exacta del día y cointegración Engle-Granger con corrección de sesgo de Kendall.
2. **Microestructura & Colas Pesadas (`microestructura_v2.py`):** Ratio de volatilidad de rango de Parkinson (`VR_Parkinson`), eficiencia de cuerpo intravela y curtosis/asimetría para adaptar el Stop Loss (`1.2x` vs `1.5x ATR`).
3. **Gestión de Riesgo Sistémico (`riesgo_portafolio_var.py`):** Simulación histórica de *Value at Risk* (`VaR 95% / 99%`), *Expected Shortfall* (`CVaR`) y exposición nocional real en USD.
4. **Validación Walk-Forward (`backtest_rapido.py`):** Pruebas históricas barra a barra sobre 5 meses (`2,600 velas H1`). Hallazgo empírico: **`GOLD#`** (`PF 1.18`, `WR 55.4%`) y **`BTCUSD#`** muestran ventaja estructural superior frente a pares Forex intradía.

---

## 3. Protocolo Operativo Diario (SOP Híbrido)

1. **Sincronización y Escaneo:** Ejecutar `py quant_lab\mesa_analisis.py` para obtener el contexto macro, regímenes DFA-1 y cointegración.
2. **Zoom Estadístico:** Si un activo activa alerta (`H > 0.58` o divergencia), correr `py auditor_profundo.py ACTIVO` y `py quant_lab\microestructura_v2.py`.
3. **Síntesis IA & Ejecución:** Cruzar métricas cuantitativas con contexto macroeconómico y enviar la orden estructurada (`SL`, `TP1`, `TP2` y lotaje ajustado al `1%–2%` de riesgo) mediante `ejecutor_demo.py` o `dividir_orden_servidor.py`.
4. **Auditoría:** Revisar desempeño real con `py post_mortem_edge.py`.
# NUEVA ETAPA: DESK CUANTITATIVO HÍBRIDO (PYTHON ECONOMÉTRICO + IA)

> **Nota para Auditores y Desarrolladores:** Este documento define la arquitectura actual del proyecto (**Era v2.0+ — Desk Híbrido**). Los motores anteriores (`Gen-4`, `Copiloto Multi-Cono v68.2` y `Motor Estrella USDJPY`) se conservan intactos como legado histórico y laboratorio de señales automatizadas para cuentas pequeñas, pero la operativa analítica principal ha evolucionado hacia un modelo institucional supervisado por IA.

---

## 1. ¿Por qué Evolucionamos hacia un Desk Híbrido?

En las etapas previas (`v1.0` a `v68.2`), el sistema operaba bajo reglas mecánicas cerradas que disparaban señales automáticas basadas en volatilidad (`GJR-GARCH`, `HAR-RV`, `Conos Empíricos` y `Entropía`). Aunque matemáticamente sólidas, tenían tres limitaciones estructurales:
1. **Ceguera Macroeconómica:** Un modelo puro de precios no sabe si el mercado está en víspera de Año Nuevo, en hora de *rollover* bancario (23:45 UTC) o frente a un anuncio de tasas de la Fed/BoJ.
2. **Sesgos de Muestra Finita:** Estimadores clásicos (como el Exponente de Hurst *R/S* o el *Half-Life* OLS) inflan resultados en ventanas cortas si no se calibran contra ruido blanco sintético.
3. **Selección Adversa y Exposición Oculta:** Operar múltiples cruces del Yen simultáneamente duplicaba el riesgo real (`correlación > 0.80`), y perseguir rupturas climáticas reducía el *Payoff Ratio*.

### La Nueva División del Trabajo (Arquitectura Híbrida)
* **Motor Local (`Python + MetaTrader 5`) — *Los Ojos y la Calculadora*:**
  * Sincroniza historiales reales desde el servidor de XM (`copy_rates_range`), verificando integridad y bloqueando activos congelados.
  * Ejecuta **auto-tests de calibración Kaizen en RAM** antes de cada corrida.
  * Calcula estadísticos avanzados: **Hurst DFA-1**, **Cointegración OLS + Kendall Half-Life**, **Volatilidad de Rango de Parkinson**, **Curtosis/Colas Pesadas**, **RVOL por hora exacta** y **Value at Risk (`VaR` / `CVaR`)** de portafolio.
* **Inteligencia Artificial (`LLM`) — *El Econometrista y Gestor de Riesgo*:**
  * Sintetiza los datos econométricos del escáner con el **contexto inter-mercado y calendario macroeconómico**.
  * Filtra trampas de liquidez, rollovers y correlaciones ocultas para seleccionar **un único activo ganador por sesión**.
  * Diseña la ingeniería exacta de la operación: tipo de orden (*Mercado* vs. *Buy/Sell Limit*), **Stop Loss estructural** (ajustado por *VR Parkinson* y curtosis), cierres parciales (**TP1 + Breakeven**) y lotaje dinámico (`1%–2%` de riesgo real en USD).
* **Operador Humano — *El Director de Ejecución*:**
  * Supervisa el flujo, ejecuta los scripts bajo demanda y valida cada disparo en terminal MT5.

---

## 2. Mapa del Nuevo Ecosistema (`quant_lab/` + Herramientas Raíz)

```text
XM_Forex_Scanner_Final/
├── NUEVA_ETAPA_DESK_HIBRIDO_IA.md  # Este documento rector (Guía de Arquitectura Híbrida)
├── quant_lab/                      # LÍNEA DE I+D ECONOMÉTRICO CALIBRADO (KAIZEN)
│   ├── mesa_analisis.py            # [ORQUESTADOR MAESTRO v2.0] Regímenes DFA-1, RVOL, Cointegración y Bitácora CSV
│   ├── microestructura_v2.py       # [PILAR 2] Volatilidad Parkinson, Eficiencia de Vela y Curtosis/Colas Pesadas
│   ├── riesgo_portafolio_var.py    # [PILAR 3] Value at Risk (VaR 95%/99%), CVaR y Exposición Nocional USD
│   ├── backtest_rapido.py          # [PILAR 4] Validador Walk-Forward Híbrido (2,600 velas H1 sin look-ahead bias)
│   ├── sincronizar_datos.py        # Auditor de integridad MT5 -> disco local (detecta velas congeladas)
│   ├── econometria_v1.py           # Módulo individual de régimen DFA-1 y drivers inter-mercado
│   ├── cointegracion_v1.py         # Módulo individual de pares hermanos (OLS Beta + Half-Life Kendall)
│   ├── ROADMAP_QUANT.md            # Bitácora técnica de calibraciones en RAM y hallazgos empíricos
│   └── historial_escaneos.csv      # Base de datos histórica generada por cada corte de mesa_analisis.py
│
├── diagnostico_rayos_x.py          # Escáner rápido multi-activo + Matriz de correlación 48h
├── auditor_profundo.py             # Zoom estadístico: Conos Empíricos, Monte Carlo First-Passage y Lotaje USD
├── ejecutor_demo.py                # Ejecutor seguro con candado estricto de cuenta DEMO
├── dividir_orden_servidor.py       # División autónoma en servidor XM (TP1 parcial + TP2 final sin PC encendida)
└── post_mortem_edge.py             # Auditoría forense de historial cerrado (Win Rate, Profit Factor, Payoff)
```

---

## 3. Hallazgos Empíricos Validados (Walk-Forward 2,600 Velas H1)

Tras auditar 5 meses de historial verificado de XM (`quant_lab/backtest_rapido.py`), el sistema demostró:
* **Activos Core con Ventaja Estructural:** **`GOLD#`** (`PF 1.18`, `Win Rate 55.4%` con gestión híbrida) y **`BTCUSD#`** ofrecen la mejor relación volatilidad/costo (`Peaje < 2.5%`) y continuidad direccional.
* **Pares Forex como Sensores Macro:** Los cruces intradía (`EURJPY#`, `GBPJPY#`, `USDJPY#`, `EURUSD#`) presentan alta reversión intradía y fricción de spread (`10%–20%`), por lo que se utilizan principalmente como **drivers inter-mercado** o para extremos estadísticos validados por IA.

---

## 4. Protocolo Operativo Estándar (SOP Diario)

1. **Apertura de Mesa:** Ejecutar `py quant_lab\mesa_analisis.py` y compartir el reporte con la IA.
2. **Diagnóstico Profundo:** Si un activo destaca (`Hurst DFA > 0.58` o extremo de reversión), ejecutar `py auditor_profundo.py ACTIVO` y `py quant_lab\microestructura_v2.py`.
3. **Verificación de Riesgo Sistémico:** Si ya existe una posición abierta, validar el impacto marginal con `py quant_lab\riesgo_portafolio_var.py`.
4. **Ejecución Autónoma:** Disparar la orden estructurada mediante `py ejecutor_demo.py` o `py dividir_orden_servidor.py` (dejando SL, TP1 y TP2 protegidos directamente en el servidor de XM).
5. **Post-Mortem Continuo:** Auditar métricas reales de la cuenta con `py post_mortem_edge.py`.
'@ | Set-Content -Path "NUEVA_ETAPA_DESK_HIBRIDO_IA.md" -Encoding UTF8
## 🚀 Actualización Estratégica (Dic 2026): Nueva Era Desk Híbrido (Python Econométrico + IA)

Sin borrar la evolución histórica ni los motores autónomos documentados arriba (`Gen-4`, `Multi-Cono` y `Motor Estrella`), el proyecto incorpora ahora una **línea institucional de análisis econométrico y ejecución asistida por IA**:

* **Documentación Rectora de la Nueva Etapa:** Consulta [`NUEVA_ETAPA_DESK_HIBRIDO_IA.md`](./NUEVA_ETAPA_DESK_HIBRIDO_IA.md) para ver la arquitectura completa, la división de responsabilidades (Python como motor de cálculo calibrado + IA como econometrista y gestor de riesgo) y el protocolo operativo diario.
* **Laboratorio Cuantitativo (`quant_lab/`):** Incluye 4 pilares calibrados bajo disciplina Kaizen (auto-tests en RAM):
  1. `mesa_analisis.py`: Exponente de Hurst (`DFA-1`), Drivers Macro, `RVOL` horario, Cointegración (`OLS + Kendall Half-Life`) y bitácora CSV.
  2. `microestructura_v2.py`: Volatilidad de rango de Parkinson, eficiencia intravela y curtosis/colas pesadas.
  3. `riesgo_portafolio_var.py`: Cálculo de *Value at Risk* (`VaR 95%/99%`), `CVaR` y exposición nocional real en USD.
  4. `backtest_rapido.py` y `sincronizar_datos.py`: Descarga verificada de historiales MT5 y validación Walk-Forward sin *look-ahead bias*.
'@ | Add-Content -Path "README.md" -Encoding UTF8
