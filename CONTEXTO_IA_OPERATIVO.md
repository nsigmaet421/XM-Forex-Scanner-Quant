# CONTEXTO OPERATIVO Y FILOSOF?A CENTRAL (LEER PRIMERO EN CADA SESI?N)

## 1. Pilar Rector: Filosof?a de Producci?n Pareto (80/20)
- **Objetivo del Sistema:** Escalar una cuenta minorista peque?a (**$3,000.00 MXN** en XM Global MT5) enfoc?ndose exclusivamente en el **20% vital** que genera el **80% de los retornos** y eliminando el 80% de ruido/desperdicio.
- **Regla de Oro para la IA:** Toda propuesta, experimento o mejora futura debe evaluarse bajo **Pareto 80/20 + Falsaci?n Emp?rica**:
  1. No a?adir indicadores complejos ni pares secundarios sin que venzan al **Placebo (`Blind Walk`)** en **Out-of-Sample puro (`30%` final)** con muestra `>= 40` trades.
  2. Proteger la asimetr?a positiva (**cortar p?rdidas en `1R`**, **piramidar `0.75x` en `+1.75R` con riesgo `$0`**, **dejar correr hasta `7.5R` con Trailing `2.2 ? ATR`**).
  3. Priorizar **Extracciones Tempranas a B?veda (`pareto_vault.py`)**: sacar el principal (`$3,000 MXN`) al tocar **`2.2x` (`$6,600 MXN`)** y asegurar **`$4,500 MXN`** al tocar **`$8,100 MXN`**.

## 2. Arquitectura Vigente (`v16.5 Pareto Edition`)
- **Activo ?nico Aprobado (`TOC` Out-of-Sample):** `USD/JPY` en horizonte `4H / 1D` (`PF OOS = 1.42`, `+42.10R` vs `-19.56R` azar). Todos los dem?s pares (`EUR/USD`, `AUD/USD`, `USD/CAD`, `USD/CHF`) fueron descartados por rendimiento inferior fuera de muestra.
- **M?dulos Clave:**
  - `xm_forex/oms_direct.py` (`v16.5`, `magic = 16022026`): Ejecuci?n directa MT5, Break-Even `+0.20R`, Piramidaci?n `0.75x` en `+1.75R` y Trailing Stop `2.2 ? ATR`.
  - `xm_forex/pareto_vault.py`: Control de hitos de retiro (`$6,600` y `$8,100 MXN`), riesgo Pareto (`6.0%` acotado / `9.0%` agresivo) y alerta en Escritorio (`ALERTA_RETIRO_PARETO.txt`).
  - `xm_forex/material_constraints.py`: L?mites f?sicos reales de spread, margen `1:100` y contrato (`1,000` Micro vs `100,000` Standard).
  - `experimento_tiro_unico_500/`: Laboratorio aislado de corto plazo (solo Demo).
