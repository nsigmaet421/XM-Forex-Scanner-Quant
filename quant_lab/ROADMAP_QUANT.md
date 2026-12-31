# QUANT LAB — Línea de Investigación y Desarrollo Econométrico (Python + IA)

## Objetivo
Herramienta analítica calibrada bajo disciplina Kaizen donde **Python/MT5** extrae estadísticos de memoria fractal, microestructura y cointegración, y la **IA** realiza la síntesis econométrica y macroeconómica para ejecutar operaciones de alta probabilidad sobre activos con ventaja comprobada.

## Herramientas en Producción (`quant_lab/`)
1. `mesa_analisis.py` **(Orquestador Maestro v2.0):** Test Kaizen en RAM (`DFA-1` + `Kendall HL`), escaneo de regímenes, drivers macro, cointegración de pares y bitácora CSV.
2. `microestructura_v2.py` **(v2.1):** Volatilidad de rango de Parkinson (`VR_Parkinson`), eficiencia de vela y curtosis/colas pesadas para dimensionamiento dinámico de Stop Loss.
3. `backtest_rapido.py`: Validador histórico Walk-Forward sin *look-ahead bias* (1,500 velas H1).
4. `historial_escaneos.csv`: Base de datos acumulada de lecturas calibradas.

## Hallazgos Empíricos (Walk-Forward 1,500 Velas H1 — Dic 2026)
- **Activos con Ventaja Estructural (Core Operativo):** `GOLD#` (`PF 1.34`, `EV +0.200R`, `+13.42R`) y `BTCUSD#` (`PF 1.22`, `EV +0.141R`, `+8.01R`).
- **Activos Descartados para Tendencia H1 (Sensores Macro):** Pares Forex (`EURJPY#`, `GBPUSD#`, `USDJPY#`, `EURUSD#`) presentan esperanza negativa en seguimiento de tendencia pura (`PF 0.69 - 0.99`) por reversión intradía y fricción de spread.
