# QUANT LAB — Arquitectura Cuantitativa Institucional (Python/MT5 + IA)

## Los 4 Pilares Implementados y Calibrados (Kaizen)
1. **Memoria Fractal & Cointegración (`mesa_analisis.py`):** Exponente de Hurst DFA-1 calibrado en RAM, Drivers Inter-Mercado, RVOL horario, Regresión OLS + Half-Life de Kendall y bitácora automática (`historial_escaneos.csv`).
2. **Microestructura & Colas Pesadas (`microestructura_v2.py`):** Ratio de volatilidad de rango de Parkinson (`VR_Parkinson`), eficiencia de cuerpo intravela y curtosis/asimetría para ajustar distancias de Stop Loss.
3. **Gestión de Riesgo Sistémico (`riesgo_portafolio_var.py`):** Simulación histórica de Value at Risk (`VaR 95% / 99%`), Expected Shortfall (`CVaR`), apalancamiento nocional efectivo y beneficio de diversificación en USD.
4. **Integridad de Datos & Walk-Forward (`sincronizar_datos.py` + `backtest_rapido.py`):** Descarga forzada de historial MT5 (`copy_rates_range`) hacia `data_cache/` y validación histórica sin *look-ahead bias* sobre 2,600 velas H1 (~5 meses).
