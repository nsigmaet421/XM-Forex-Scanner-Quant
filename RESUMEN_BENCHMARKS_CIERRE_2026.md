# RESUMEN MAESTRO: BENCHMARKS OUT-OF-SAMPLE, DOE SIX SIGMA Y PROTOCOLO DIRECTOR GEN-5 (CIERRE 2026)

## 1. Benchmark Definitivo: Protocolo Director (10,000 Blind Walks OOS + Suavizado EWMA-20)
* **Reglas Físicas Evaluadas:** Rupturas tendenciales `H1` (`Hurst DFA-1 > 0.56`, `RVOL > 0.90x`, `Kontoyiannis Lempel-Ziv < 0.85`, alineación `EMA200` y `EMA50`, `SL = 1.5x ATR`, `TP = 2.0R` puro sin Breakeven prematuro, fuera de Rollover `22:00–23:59 UTC`).
* **Tasa de Acierto Suavizada (`EWMA-20`):** **Mediana `63.1%`** (`Banda P25–P75: 59.2% – 66.9%`).
* **Profit Factor Neto Global:** **`2.26`** | **Esperanza Matemática (`EWMA`):** **`+0.462R` / trade**.
* **Proyección de Capital a 60 Trades (`1.5%` riesgo = `$13.45 USD` sobre `$896.60 USD`):**
  * **Mediana (`P50`):** **`+$315.51 USD`** (`Cuenta Final: $1,212.11 USD` | **`+35.2%`**).
  * **Escenario Conservador (`P10`):** **`+$163.74 USD`**.
  * **Escenario Optimista (`P90`):** **`+$468.70 USD`**.
  * **Drawdown Máximo Mediano:** **`-4.9%`** | **Probabilidad de Ruina:** **`0.00%`**.

## 2. Ranking de Activos Bajo Protocolo Director (`+ Kontoyiannis LZ < 0.85`)
1. **GOLD# (`SHORT` `07:00–17:00 UTC`):** `WinRate = 72.7%` | `PF = 5.86` | `EV = +0.909R`
2. **OILCash# (`LONG` / `SHORT`):** `WinRate = 67.4%` | `PF = 3.67` | `EV = +0.585R`
3. **GBPUSD# (`LONG` / `SHORT`):** `WinRate = 71.4%` | `PF = 3.01` | `EV = +0.465R`
4. **EURUSD# (`LONG` / `SHORT`):** `WinRate = 47.8%` | `PF = 1.72` | `EV = +0.262R`
*(Nota: `US30Cash#` opera rupturas sin exigir `LZ < 0.85` -> `WR = 62.5%`, `PF = 2.68`).*