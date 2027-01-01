# RESUMEN MAESTRO: BENCHMARKS OUT-OF-SAMPLE, DOE SIX SIGMA Y MEDIDOR INSTITUCIONAL DE PIPS (CIERRE 2026)

## 1. Benchmark Definitivo: Protocolo Director + Medidor Institucional de Pips (`volatilidad_sigma.py`)
* **Reglas Físicas Evaluadas (10,000 Blind Walks OOS):** Rupturas tendenciales `H1` (`Hurst DFA-1 > 0.56`, `RVOL > 0.90x`, `Body Efficiency >= 0.45`, `|Z_FFD d=0.40| > 0.50`, segregación Pareto `Kontoyiannis LZ < 0.85`, **`Nivel Sigma >= 2.50σ`** y sizing `SL = 1.5x Vol_Híbrida [0.5*ATR + 0.3*HAR-RV + 0.2*Mediana]`, `TP = 2.0R` puro sin Breakeven prematuro).
* **Tasa de Acierto Real (`Win Rate`):** **`67.5%`** | **Suavizada (`EWMA-20` Mediana):** **`71.8%`** *(Banda `P25–P75: 64.2% – 77.2%`)*.
* **Profit Factor Neto Global:** **`2.86`** | **Esperanza Matemática (`EV`):** **`+0.510R` / trade**.
* **Proyección de Capital a 60 Trades (`1.5%` riesgo fijo = `$13.45 USD` sobre `$896.60 USD`):**
  * **Mediana (`P50`):** **`+$410.92 USD`** (`Cuenta Final: $1,307.52 USD` | **`+45.8%`**).
  * **Escenario Conservador (`P10`):** **`+$259.43 USD`**.
  * **Drawdown Máximo Mediano:** **`-3.9%`** | **Probabilidad de Ruina:** **`0.00%`**.

## 2. Motores Ganadores Certificados (`Nivel Sigma >= 2.50σ`)
1. **GOLD# (`SHORT` `07:00–17:00 UTC`):** `WinRate = 68.4%` | `PF = 4.25` | `EV = +0.690R`
2. **OILCash# (`LONG` / `SHORT`):** `WinRate = 67.6%` | `PF = 2.82` | `EV = +0.486R`
3. **US30Cash# (`LONG` / `SHORT`):** `WinRate = 66.7%` | `PF = 2.14` | `EV = +0.391R`