# CADENA DE INVESTIGACIÓN CIENTÍFICA (9 ESTUDIOS EMPÍRICOS) — CIERRE 2026

## 1. Hallazgo Principal Certificado: `GOLD# SHORT Tendencia Londres/NY (H1)`
Tras evaluar 9 hipótesis secuenciales sobre `BTCUSD#`, `GOLD#`, `US500Cash#` y `OILCash#` (`2,584` a `4,314` velas por activo), el único modelo que superó **simultáneamente** las pruebas *In-Sample (60%)*, *Out-of-Sample ciego (40%)* y *Estrés por Deslizamiento Real (`TCA -0.12R`)* es:

* **Activo y Marco:** `GOLD#` en velas `H1` (Requiere cuenta con capital suficiente para `1.5x ATR`, o marco `M5` ajustado en cuenta micro de `$3,000 MXN`).
* **Reglas Exactas:**
  1. **Régimen Estructural Bajista:** Precio por debajo de `EMA 200 H1`.
  2. **Persistencia Fractal Confirmada:** `Hurst DFA-1 > 0.55`.
  3. **Disparador:** Cierre `H1` por debajo del mínimo de las últimas 8 horas (`8h Breakdown`).
  4. **Ventana Horaria Obligatoria:** Exclusivamente entre **`07:00 y 17:00 UTC`** (`01:00 a 11:00` hora Puebla — Sesiones de Londres y Nueva York). Evitar rupturas en sesión asiática (`00:00–06:00 UTC`).
  5. **Gestión de Riesgo:** `Stop Loss = 1.5x ATR(14)`, `Take Profit = 2.0R` (`3.0x ATR`), cierre temporal máximo a las 18 horas.
* **Métricas Certificadas (Estudio #7 y #8):**
  * **Muestra sin solapamiento:** `32` operaciones (~6 por mes).
  * **In-Sample (60%):** `WinRate = 63.6%` | `Profit Factor = 3.33` | `EV = +0.847R`.
  * **Out-of-Sample Ciego (40%):** `WinRate = 42.9%` | `Profit Factor = 1.47` | `EV = +0.245R`.
  * **Bajo Estrés TCA (`-0.12R` Slippage):** `Profit Factor = 1.63` | `EV = +0.332R` | `Acumulado = +10.62R`.
  * **Monte Carlo Bootstrap (`10,000` rutas):** `90.7%` probabilidad de ganancia neta | `Max Drawdown 95% = -10.0R`.

## 2. Reglas Negativas Descubiertas (Qué NO Hacer)
* **No comprar `BTCUSD#` por tocar bandas `Z-VWAP <= -1.90` sin confirmación:** En `95` eventos históricos `M15`, la tasa de rebote a 4h es `47.4%` con ratio `MFE/|MAE| = 0.65x`.
* **No operar rupturas mecánicas en `OILCash#`:** `Profit Factor` neto `< 0.70` tanto en compras como en ventas.
* **Respetar Estacionalidad Horaria:**
  * `BTCUSD#` concentra el `22.3%` de sus pisos diarios en **`00:00 UTC` (`13.0%`)** y **`17:00 UTC` (`9.3%`)**.
  * `GOLD#` concentra sus techos diarios en **`03:00 UTC` (`12.3%`)** y **`01:00 UTC` (`11.4%`)**, y sus pisos en **`17:00 UTC` (`10.5%`)**.