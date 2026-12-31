# QUANT LAB — Línea de Investigación y Desarrollo Econométrico (Python + IA)

## Objetivo
Herramienta analítica calibrada bajo disciplina Kaizen donde **Python/MT5** extrae estadísticos de memoria fractal, microestructura y cointegración, y la **IA** realiza la síntesis econométrica y macroeconómica para ejecutar operaciones de alta probabilidad sobre un único activo seleccionado.

## Herramientas en Producción (`quant_lab/`)
1. `mesa_analisis.py` **(Orquestador Maestro v2.0):** Ejecuta test de calibración en RAM, escanea 8 activos individuales (`DFA Hurst`, `RVOL`, `AR(1)`, `Z-Scores`) + 5 pares de cointegración (`OLS Beta`, `Half-Life Kendall`, `Hurst del Spread`) y guarda cada corte en `historial_escaneos.csv`.
2. `econometria_v1.py`: Módulo individual de análisis de régimen DFA-1 y drivers macro.
3. `cointegracion_v1.py`: Módulo individual de pares cointegrados con corrección de Kendall.
4. `historial_escaneos.csv`: Base de datos acumulada de lecturas calibradas.

## Changelog Kaizen
- **v1.0:** Creación de `quant_lab/` con estimador Hurst R/S y RVOL horario.
- **v1.2:** Sustitución de R/S por **DFA-1** tras detectar sesgo positivo en RAM (`Media_RW = 0.526`).
- **v1.3:** Incorporación de **Cointegración OLS + Half-Life con corrección de Kendall** (`HL_medio = 3.90v` vs teórico `4.27v`).
- **v2.0:** Creación del Orquestador Maestro `mesa_analisis.py` con bitácora automática CSV.
