# QUANT LAB — Línea de Investigación y Desarrollo Econométrico (Python + IA)

## Objetivo
Herramienta analítica calibrada bajo disciplina Kaizen donde **Python/MT5** sincroniza historiales reales y extrae estadísticos de memoria fractal, microestructura y cointegración, y la **IA** realiza la síntesis econométrica y macroeconómica para ejecutar operaciones de alta probabilidad.

## Herramientas en Producción (`quant_lab/`)
1. `sincronizar_datos.py`: Auditor de integridad y descargador de historial MT5 (`copy_rates_range`) hacia `data_cache/` (detecta activos congelados).
2. `mesa_analisis.py` **(Orquestador Maestro v2.0):** Test Kaizen en RAM (`DFA-1` + `Kendall HL`), escaneo de regímenes, drivers macro, cointegración y bitácora CSV.
3. `microestructura_v2.py` **(v2.1):** Volatilidad de rango de Parkinson (`VR_Parkinson`), eficiencia de vela y curtosis/colas pesadas.
4. `backtest_rapido.py`: Validador histórico Walk-Forward (2,600 velas H1 ~ 5 meses).

## Hallazgos Empíricos (Walk-Forward 2,600 Velas H1 — 5 Meses)
- **Activos con Ventaja Estructural Base:** `GOLD#` (`+10.82R`, PF `1.15`), `CHFJPY#` (`+4.11R`, PF `1.15`) y `BTCUSD#` (`+2.59R`, PF `1.04`).
- **Conclusión Operativa:** El motor estadístico aporta ventaja positiva base (`EV > 0`), pero requiere el **filtro horario (sesión Londres/NY) y ejecución con orden límite (IA)** para evitar entradas climáticas y elevar el Profit Factor a niveles institucionales (`> 1.50`).
