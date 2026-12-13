# CONTEXTO OPERATIVO PARA LLM (LEER PRIMERO EN CADA SESI?N)

## 1. Objetivo ?nico del Proyecto
- **Foco Central:** Investigaci?n y perfeccionamiento algor?tmico de **escalada r?pida de capital minorista peque?o (`$1,000.00 MXN` ? `$20,000.00 MXN`, `20x`, o su equivalente `20x` sobre `$3,000.00 MXN`) en corto plazo**, utilizando **Pareto 80/20**, **Six Sigma**, **Lean**, **TOC** y **APICS/SCOR**.
- **Problema T?cnico a Resolver:** En estrategias de rachas r?pidas (Poisson, Regresi?n Lineal, Soros / Inter?s Compuesto), el sistema logra llegar a `20x` en d?as con alta frecuencia, pero queda expuesto a liquidaci?n total en el `~20%` de eventos extremos si no existe extracci?n temprana de capital (`pareto_vault.py`) y filtrado de ruido (`KER`, `Killzone`, `Dos golpes y fuera`).

## 2. Reglas de Trabajo para la IA
1. **Mantener el Foco en el Reto 20x en Corto Plazo:** Toda simulaci?n en RAM debe medir expl?citamente: **% de ?xito hacia `20x`**, **% de recuperaci?n del capital inicial (`2.5x`)**, **% de liquidaci?n**, **Valor Esperado (`EV`)** y **tiempo mediano en D?AS**.
2. **Experimentar en RAM Primero:** No crear scripts basura en la ra?z; ejecutar pruebas en memoria RAM (`@' ... '@ | py`) y promover al c?digo ?nicamente lo que supere al `Blind Walk` bajo margen real XM (`1:100`).
3. **Actualizar `REPO_COMPLETO_LLM.txt`:** Cada vez que se promueva una mejora al c?digo, regenerar `REPO_COMPLETO_LLM.txt` para mantener sincronizado el snapshot p?blico.


---

## REGISTRO LEAN DE ESTANDARIZACION (`v19.1` CONGELADO PARA DEMO)
* **Estado del Producto:** `v19.1` (`35` iteraciones Kaizen auditadas en *Out-of-Sample* puro `2021?2026` bajo margen real XM `1:100`: Meta `20x` `93.4%`, Rec. Principal `99.8%`, Hito `$24k` banco `96.1%`, `EV = +$60,555.66 MXN`, `CVaR 95% = +$18,990.09 MXN`).
* **Regla Lean Activa:** Queda **estrictamente prohibido modificar par?metros, filtros o reglas durante las pr?ximas 4 semanas (o primeros 20 trades ejecutados en vivo en Demo)** para auditar la calidad real de ejecuci?n (*slippage* y *spread* de XM frente al modelo).


---

## PRODUCTO FINAL CONGELADO: `bot_sprint_20x_six_sigma.py` (`ARRANCAR_SPRINT_20X.bat`)
* **Activo ?nico Clase A (`Pareto`):** `USDJPY#` en **`M15`**, operado exclusivamente de **Lunes a Jueves, `13:00?15:59 UTC` (`07:00?09:59 AM` hora Puebla)**.
* **Filtros Six Sigma & Taguchi (`17` Iteraciones `Kaizen-M15`):** `KER >= 0.25` + Banda Muerta `|EMA20 - EMA50| >= 0.15 ATR` + `EMA 200` + Vela Direccional + Anti-Persecuci?n (`<= 0.85 ATR`) + `Spread <= 18% ATR` + Expansi?n `ATR14/ATR60 > 1.15` + Volatilidad Diaria `1D >= 0.75` + Circuit Breaker diario **`"Dos golpes y fuera"`**.
* **Escalera Pareto (`$1,000 -> $20,000 MXN`):** `SL = 2.5 ? ATR`, *Break-Even* + Refuerzo `1.00x` en `+1.75R`, *Trailing* `1.6 ? ATR` hasta `7.0R`, retiro de principal (`$1,000 MXN`) al cruzar **`$3,000 MXN` (`3.0x`)** pasando de `30%` a `40%` de riesgo con dinero ganado, retiro de beca (`$2,000 MXN`) en **`$5,000 MXN` (`5.0x`)** y cierre en **`$20,000 MXN` (`20x`)**.
* **M?tricas Auditadas (`XM 1:100`):** `PF = 1.92` | Meta `$20,000 MXN`: **`70.7%`** | Recuperaci?n `$1,000 MXN`: **`98.5%`** | Beca `5x`: **`94.0%`** | Valor Esperado Neto (`EV`): **`+$17,566.72 MXN`**.
* **REGLA LEAN DE ESTANDARIZACION ACTIVA:** Queda **estrictamente prohibido modificar par?metros durante las pr?ximas 4 semanas (o primeros 20 trades en vivo en Demo)** para auditar *slippage* y *spread* reales de XM frente al modelo.


---

## CIERRE OFICIAL DE INVESTIGACION: v26.1 UNIVERSAL (77 EXPERIMENTOS KAIZEN-M15)

- **Producto Final Unico:** `experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py` (`ARRANCAR_SPRINT_20X.bat`), compatible automaticamente con **Demo XM Ultra Low Standard (`USD`/`MXN`)** y **Real XM Ultra Low Micro (`MXN`)** mediante calculo fisico en vivo (`order_calc_margin`, `trade_tick_value` y nano-lotes `0.001`).
- **Celula Dual Secuencial (Martes a Jueves, Hora Puebla):**
  1. `GOLD#` (M15): `00:00 - 04:59 AM` (`06:00-10:59 UTC`) | `ATR14 >= 15.0 pips` | `SNR >= 0.80`.
  2. `USDJPY#` (M15): `06:00 - 09:59 AM` (`12:00-15:59 UTC`) | `ATR14 >= 10.0 pips` | `SNR >= 0.80`.
- **Controles Six Sigma & Boveda ($3,000 -> $60,000 MXN | XM 1:1000):**
  - Arranque protegido (`15%` -> `25%` -> `45%` post-principal), aceleradores en Ruptura 24h (`1.35x`) y Dia Macro (`1.40x`), freno diario (`2 SL`), amortiguador *Western Electric* (`0.50x` tras `2 SL` seguidos), doble piramidacion (`+1.75R` y `+3.00R`) y 3 retiros bancarios (`3x`, `10x`, `15x`).
- **Metricas Auditadas (77 Iteraciones | Out-of-Sample PF 3.01):** Meta `20x`: **95.3%** | Recuperacion Principal: **99.9%** | EV Neto: **+$86,884.13 MXN** | CVaR 95%: **+$8,865.71 MXN** | Plazo Rapido (P25): **3.5 meses**.
- **REGLA LEAN ACTIVA:** Parametros congelados durante las proximas **4 semanas (o primeros 20 trades en Demo)** antes de habilitar `MODO_PERMITIDO = "REAL"`.


## CIERRE DEFINITIVO DE PRODUCCION: v29.0 UNIVERSAL (85 EXPERIMENTOS KAIZEN-M15)

- **Stop Loss Estandarizado Taguchi:** `2.75 * ATR14` (certificado contra barridos de liquidez y ataque de `+50%` friccion).
- **Metricas Auditadas (XM 1:1000 | $3,000 -> $60,000 MXN | Nano-lotes 0.001):**
  - **Condiciones Reales:** PF `3.67` (Mitad 1) / `2.82` (OOS Mitad 2) | Meta `20x`: **99.6%** | EV Neto: **+$89,955.91 MXN** | CVaR 95%: **+$53,913.27 MXN** | P25: **4.2 meses**.
  - **Stress Test (+50% Spread + Slippage):** OOS PF `2.76` | Meta `20x`: **99.5%** | EV Neto: **+$89,840.93 MXN** | CVaR 95%: **+$53,176.38 MXN**.
- **REGLA LEAN DE ESTANDARIZACION:** Sistema congelado sin cambios durante **4 semanas (o primeros 20 trades reales en Demo)** antes de pasar a Real.


## HITO CENTENARIO DE PRODUCCION: v34.0 UNIVERSAL (100 EXPERIMENTOS KAIZEN-M15 / PDCA)

- **Parametros Estandarizados (Trabajo Estandar Toyota / APICS CPIM):**
  - **Celula Dual (Martes a Jueves, Hora Puebla):** `GOLD#` (`00:00?04:59 AM`, `ATR >= 15p`) y `USDJPY#` (`06:00?09:59 AM`, `ATR >= 10p`).
  - **Filtros Six Sigma:** `KER >= 0.25`, `Entropia <= 0.96`, `SNR >= 0.80`, `RSI14 >= 55/45`, `Vol1D >= 0.75`, `ATR14/ATR60 > 1.15`, `Spread <= 18% ATR`.
  - **Gestion Dinamica:** `SL = 2.75 * ATR`, `Time-Stop TS-Neg16` (`4h` en negativo), `Break-Even +0.20R` + `P1 (1.25x)` en `+1.50R`, `P2 (1.00x)` en `+2.75R`, `Trailing Stop` `1.60 * ATR` -> `0.80 * ATR` post-P2.
  - **Kelly & Boveda ($3,000 -> $60,000 MXN | XM 1:1000 | Nano-lotes 0.001):** Riesgo base `15% -> 25% -> 45%`, aceleradores `Ruptura 24h (1.35x)` y `Dia Macro (1.60x)`, freno `2 SL/dia`, amortiguador *Western Electric* (`0.50x` tras `2 SL`), y retiros en `3x`, `10x`, `15x`.
- **Metricas Auditadas (100 Iteraciones | Walk-Forward OOS PF 2.95 | Block-Bootstrap N=20,000):**
  - **Meta 20x ($60,000 MXN):** **99.8%** | **Rec. Principal ($3,000 MXN):** **100.0%** | **EV Neto:** **+$97,608.15 MXN** | **CVaR 95%:** **+$55,772.88 MXN** | **Plazo Rapido (P25):** **3.5 meses** | **Mediana:** **5.2 meses**.
- **TRANSICION PDCA -> SDCA:** A partir de la apertura del lunes, el sistema entra en fase **SDCA** (`experimento_tiro_unico_500/auditoria_sdca_control.py`) sin cambios durante **4 semanas (o primeros 20 trades reales en Demo)**.


## VERSION DE PRODUCCION VELOCIDAD TOC: v36.0 UNIVERSAL (105 EXPERIMENTOS PDCA)

- **Boveda Pareto Optimizada (`Kaizen 105B`):**
  1. **Rescate del Principal (`2.5x` = `$7,500 MXN`):** Retiro inmediato de los `$3,000 MXN` iniciales -> **Riesgo propio = `$0.00 MXN`**.
  2. **Sprint Exponencial Directo a `20x` (`$60,000 MXN`):** El capital 100% ganado compuesto sin frenos intermedios.
- **Metricas Auditadas (`105` Iteraciones | `XM 1:1000` | Nano-lotes `0.001` | `OOS PF = 2.95`):**
  - **Meta `20x` (`$60,000 MXN`):** **99.8%** | **Rec. Principal:** **100.0%** | **EV Neto:** **+$104,768.79 MXN** | **CVaR 95%:** **+$55,527.91 MXN** | **Plazo Rapido (`P25`):** **3.0 meses** | **Mediana:** **4.8 meses**.


## CIERRE DEFINITIVO DE FASE PDCA: v37.0 UNIVERSAL (110 EXPERIMENTOS KAIZEN-M15)

- **Escalones Kelly & Boveda ($3,000 -> $60,000 MXN | XM 1:1000 | Nano-lotes 0.001):**
  - Arranque directo `25%` -> Escal?n intermedio `40%` al cruzar `1.5x` (`$4,500 MXN`) -> Rescate sagrado del principal (`$3,000 MXN`) en `2.5x` (`$7,500 MXN`) -> Modo Turbo `45%` sobre dinero 100% ganado hasta coronar `20x` (`$60,000 MXN`).
- **Radiografia Oficial de Percentiles (N = 20,000 simulaciones):**
  - **Recuperacion Principal ($3,000 MXN al banco):** **100.0%** (`P10: 0.4m` | `P25: 0.9m` | `Mediana: 1.5m`).
  - **Meta 20x ($60,000 MXN):** **99.9%** (`P10: 2.0m` | `P25: 3.0m` | `Mediana: 4.6m` | `P75: 6.8m`).
  - **Ganancia Neta Final:** `P5: +$58,539.85 MXN` | `Mediana: +$82,149.78 MXN` | `EV: +$104,945.28 MXN`.
- **INICIO DE FASE SDCA (APERTURA DEL LUNES):** Sistema congelado en `v37.0` durante **4 semanas (o primeros 20 trades reales en Demo)** bajo vigilancia de `experimento_tiro_unico_500/auditoria_sdca_control.py`.
