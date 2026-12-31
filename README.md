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
