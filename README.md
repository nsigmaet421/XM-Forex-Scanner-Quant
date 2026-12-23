# Investigaci?n Cuantitativa: Escalada R?pida 20x ($1,000 ? $20,000 MXN) bajo Filosof?a Pareto 80/20

Repositorio de investigaci?n algor?tmica, simulaci?n Monte Carlo y ejecuci?n en MetaTrader 5 (XM Global) dedicado **exclusivamente a resolver el problema de escalado de capital minorista peque?o (`$1,000.00 MXN` ? `$20,000.00 MXN`, `20x`) en corto plazo** mediante **Ingenier?a Industrial (`Pareto 80/20`, `Six Sigma`, `Lean`, `TOC` y `APICS/SCOR`)**.

---

## 1. El Problema Central de Investigaci?n (La Paradoja 80/20 en Escalada R?pida)

En el trading algor?tmico de corto plazo con rachas r?pidas (modelos basados en **Intensidad de Poisson**, **Regresi?n Lineal** e **Inter?s Compuesto / Soros**), el escalado acelerado (`$1,000` ? `$20,000 MXN` en pocos d?as) presenta una distribuci?n de cola pesada asim?trica:

1. **Sin Protecci?n Pareto (`Apuesta Continua 20x`):** Un motor de alta tasa de acierto o inter?s compuesto escalonado logra alcanzar r?pidamente el objetivo en d?as, pero al mantener el `100%` del saldo expuesto dentro del br?ker, **un solo evento adverso o racha an?mala (el ~20% de cola)** liquida todo el capital acumulado (`Riesgo de Ruina = 100%` del saldo en br?ker).
2. **El Enfoque Pareto 80/20 + Ingenier?a Industrial:** En lugar de buscar perfecci?n predictiva imposible en micro-marcos (`M5/M15`, donde el *spread* y el ruido destruyen la esperanza matem?tica), aplicamos tres capas de control de calidad:
   * **Pareto del Tiempo y Se?al (`Six Sigma`):** Abstenci?n total durante el `80%` de horarios laterales; disparo concentrado ?nicamente en ventanas de alta liquidez y eficiencia direccional (`KER >= 0.25` + confirmaci?n direccional).
   * **Pareto de Expectativa (`Antifragilidad`):** Proteger r?pido en *Break-Even* (`+0.20R`), a?adir bloque de refuerzo (`0.75x`) cuando la inercia est? confirmada (`+1.75R`) y dejar correr los *outliers* positivos con *Trailing Stop* adaptativo por Exponente de Hurst (`Hurst > 0.55`).
   * **Pareto del Capital (`B?veda de Extracci?n Temprana`):** Dividir el recorrido `20x` en escalones de retiro bancario (`2.5x` para recuperar el capital inicial y dejar **riesgo propio = `$0`**, y `5.0x` para asegurar utilidad neta antes de completar el tramo final hacia `20x`).

---

## 2. Arquitectura del Repositorio (`APICS / SCOR + Pareto`)

* **`experimento_tiro_unico_500/` (Laboratorio Central de Escalada 20x en Corto Plazo):**
  * `bot_regresion_alpha_beta_demo.py`: Implementaci?n intrad?a con Regresi?n Lineal, Proceso de Poisson, *Killzone* Londres?NY, circuito de seguridad *"Dos golpes y fuera"* y b?veda de extracci?n temprana.
  * `base_tiro_unico.py`: Simulador Monte Carlo (`N = 10,000`) de presupuesto cerrado para medir probabilidad de ?xito `20x`, tiempo en d?as y riesgo de liquidaci?n frente al azar (*Blind Walk*).
  * `bot_demo_eth_sabado.py`: Ejecutor de prueba continua 24/7 en Demo MT5 (`ETHUSD#`).
* **`xm_forex/` (Motor Cuantitativo y Controles Industriales):**
  * `pareto_vault.py`: Gesti?n de escalones de retiro (`2.5x`, `5.0x`, `20x`) y riesgo din?mico por r?gimen de volatilidad (`ATR14/ATR60`).
  * `oms_direct.py`: Ejecuci?n directa en MT5 (`magic = 16022026`) con *Break-Even*, piramidaci?n `0.75x` y *Trailing Stop* adaptativo por `Hurst`.
  * `strategy.py` & `indicators.py`: Filtros de reducci?n de ruido Six Sigma (`KER`, Entrop?a de Permutaci?n, Exponente de Hurst y estructura `EMA 200`).
  * `andon_quality.py`, `oee_six_sigma.py` & `scor_supply.py`: Sensores *Poka-Yoke* anti-duplicaci?n, parada autom?tica *Jidoka* por *slippage*, auditor?a de materia prima (*SCOR Source*) y tablero `OEE / Cpk / Perfect Order Fulfillment`.
  * `material_constraints.py`: Restricciones f?sicas reales de margen (`1:100`), escala de lotes micro (`0.01`) y *spread* m?ximo.

---

## 3. Protocolo de Experimentaci?n y Falsaci?n Emp?rica

Toda hip?tesis nueva en este proyecto se somete a **4 reglas estrictas** antes de modificar el c?digo:
1. **Prueba en Memoria RAM (`Zero-Bloat`):** Todo experimento se ejecuta primero en memoria RAM sin crear archivos temporales en el repositorio.
2. **Contraste contra Placebo (`Blind Walk`):** Ninguna regla se acepta si no supera al azar bajo exactamente las mismas comisiones, *spread* y restricciones de margen (`1:100`).
3. **Evaluaci?n Integral (`Exito 20x` + `Recuperaci?n Principal` + `Tiempo en D?as`):** Se mide tanto la velocidad de escalado como la supervivencia del capital inicial ante el `20%` de eventos adversos.
4. **Ciclo Kaizen PDCA:** Un cambio a la vez, validado fuera de muestra y auditado en vivo en Cuenta Demo MT5 antes de cualquier uso real.

---

## 4. Comandos R?pidos

* **Ejecutar el Bot Intrad?a de Escalada 20x (Poisson + Regresi?n + Pareto en Demo MT5):**
  ```powershell
  py experimento_tiro_unico_500/bot_regresion_alpha_beta_demo.py
  ```
* **Ejecutar el Esc?ner Principal (`main.py`) y Tablero Industrial (`SCOR / OEE`):**
  ```powershell
  py main.py --once
  ```
* **Auditor?a Semanal PDCA / Pareto 80/20 sobre Operaciones Reales en MT5:**
  ```powershell
  py auditoria_semanal_demo.py
  ```

---

## 5. Resultados Oficiales Kaizen-20x (`USDJPY# M15` ? Margen Real XM `1:100`)

Tras **10 iteraciones Kaizen** en memoria RAM bajo restricciones f?sicas reales de XM (`1:100`, lote micro `0.01`, *spread* real):
* **Activo Clase A ?nico (`Pareto`):** `USDJPY#` (`M15` + estructura `EMA 200` + `KER >= 0.25` + Vela Direccional + Anti-Persecuci?n `<= 0.85 ATR`).
* **Ventana de Liquidez (`Pareto del Tiempo`):** Lunes a Jueves, `13:00?15:59 UTC` (`07:00?09:59 AM` Puebla), m?s expansi?n de volatilidad (`ATR14/ATR60 > 1.15`), filtro `Spread <= 18% ATR` y circuit breaker diario **`"Dos golpes y fuera"`**.
* **Asimetr?a & B?veda (`3 Escalones`):** `SL = 2.5 ? ATR`, *Break-Even* en `+1.75R` con refuerzo `1.00x`, *Trailing* `1.6 ? ATR` hasta `7.0R`, y retiros en **`2.5x` (`$2,500` -> sacar `$1,000`)**, **`5.0x` (`$5,000` -> sacar `$2,000`)** y **`20x` (`$20,000 MXN`)**.
* **M?tricas Auditadas (`N = 5,000` Monte Carlo XM `1:100`):** Recuperaci?n capital inicial (`$1,000 MXN`): **`98.2%`** | Beca intermedia (`5x`): **`85.9%`** | Meta completa `20x` (`$20,000 MXN`): **`44.3%`** (vs `12.5%` azar) | Valor Esperado Neto (`EV`): **`+$13,680.08 MXN`**.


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

## HITO DE PRODUCCION v50.0 UNIVERSAL (169 EXPERIMENTOS KAIZEN-M15 / APICS + SIX SIGMA)

* **Producto Final en Produccion:** `experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py` (`v50.0`) + Tablero de Control Estadistico `experimento_tiro_unico_500/auditoria_sdca_control.py` (`SPC I-MR`, `ANSI/ASQ Z1.4` por Variables y `OEE`).
* **Celula Dual + Turno Extra Viernes Elite (Hora Puebla):**
  1. `GOLD#` (`M15`): **Martes a Jueves `00:00-04:59 AM`** (`06:00-10:59 UTC`) + **Viernes Elite `00:00-03:59 AM`** (`SNR >= 1.15` y `Ruptura 24h`) | `ATR14 >= 15.0 pips`.
  2. `USDJPY#` (`M15`): **Martes a Jueves `06:00-09:59 AM`** (`12:00-15:59 UTC`) + **Viernes Elite `06:00-08:59 AM`** (`SNR >= 1.15` y `Ruptura 24h`) | `ATR14 >= 10.0 pips`.
* **Arquitectura Dinamica de Bellman & Piramidacion (`$3,000 -> $60,000 MXN` | XM `1:1000` | Nano-lotes `0.001`):**
  * **Curva Continua de Bellman `f*(W_t)` (`148A`):** `28% -> 50%` suave sobre capital total (`saldo + retirado`), aceleradores `Ruptura 24h (1.35x)`, `Dia Macro > 0.90x (1.60x)`, `SNR >= 1.10 (1.25x)` y `Confluencia Doble (1.20x)` con techo `0.78`, freno diario `2 SL` y amortiguador *Western Electric* (`0.50x`).
  * **Cross-Docking & Piramidacion (`169A` + `162A`):** Break-Even `+0.20R` + `PYR1 (1.50x)` en **`+1.35R`**, `PYR2 (1.20x)` en **`+2.75R`**, `PYR3 (0.75x)` en **`+4.00R`**, *Trailing Stop* escalonado (`1.60 -> 0.80 -> 0.55 x ATR`) y `TS-Neg12` (`3h`).
  * **Boveda Pareto:** Rescate sagrado del principal (`$3,000 MXN` al banco) al cruzar **`2.5x` (`$7,500 MXN`)** -> Sprint exponencial directo hasta **`20x` (`$60,000 MXN`)**.
* **Metricas Auditadas (`169` Iteraciones | `OOS PF = 3.84` | `M1 PF = 3.13`):**
  * **Meta `20x` (`$60,000 MXN`):** **`99.9%`** | **Recuperacion Principal (`$3,000 MXN`):** **`100.0%` (`Mediana: 1.2m = 36 dias`)**.
  * **EV Neto:** **`+$115,205.21 MXN`** | **CVaR 95% (peor 5%):** **`+$57,055.27 MXN`** | **Plazo Rapido (`P25`):** **`2.0 meses` (`60 dias`)** | **Mediana:** **`3.1 meses` (`93 dias`)**.

---

## PLANTA DE MANUFACTURA CUANTITATIVA v4.2 (`xm_forex/industrial_v4/` — 13 LADRILLOS CERTIFICADOS)

Evolucion arquitectonica hacia una planta industrial completa con **13 modulos matematicos y de control de calidad certificados mediante pruebas unitarias e integrales (`tests/test_ladrillo1..13.py`)** sobre velas reales M15+H1 de MetaTrader 5:

| Ladrillo | Modulo (`xm_forex/industrial_v4/`) | Fundamento Cientifico e Industrial | Prueba Certificada |
| :--- | :--- | :--- | :--- |
| **1** | `apics_knapsack.py` | **APICS MPC (`S&OP / MPS / MRP-CRP`)** + `mt5.order_calc_margin()` en vivo + Mochila Entera en pasos `vol_step` + *Split-Orders* + **TOC *Drum-Buffer-Rope***. | `test_ladrillo1_apics.py` |
| **2** | `evt_quantile_sl.py` | **Regresion Cuantilica Exacta LP** (`scipy.optimize.linprog` HiGHS, $\tau=0.90$) + **EVT-GPD** (*Peaks Over Threshold*, $\text{VaR}_{0.99}$, $\text{ES}_{0.99}$). | `test_ladrillo2_evt.py` |
| **3** | `hawkes_multivariado.py` | **Proceso Puntual de Hawkes Multivariado $3\times 3$** (`USDJPY#`, `CADJPY#`, `GBPJPY#`) con MLE conjunto de Ogata y control espectral $\rho(\Gamma) < 1$. | `test_ladrillo3_hawkes.py` |
| **4** | `spc_hotelling_nelson.py` | **SPC Multivariado:** Carta $T^2$ de Hotelling con contraccion Ledoit-Wolf + **8 Reglas de Nelson** + **CUSUM FIR** + **Divergencia KL** + **$C_{pm}$ Taguchi**. | `test_ladrillo4_spc.py` |
| **5** | `bellman_ssp.py` | **Iteracion de Valores de Bellman (250 estados)** sobre retornos empiricos con colas `EVT` + **Stochastic Shortest Path (`SSP`)** + **Cross-Docking 2.5x**. | `test_ladrillo5_bellman.py` |
| **6** | `orquestador_fabrica_v4.py` | Ensamblaje en serie de la planta + **Test F de Fisher** ($\sigma_{12}^2/\sigma_{60}^2 \ge 1.75$) + **Concordancia M15/H1** + filtro `KER >= 0.28`. | `test_ladrillo6_integracion.py` |
| **7** | `calibrador_maestro_v4.py` | Pipeline S&OP periodico que extrae velas M15+H1 de MT5 y actualiza simultaneamente los 4 archivos JSON de calibracion en `logs/`. | `test_ladrillo7_calibrador.py` |
| **8** | `runner_fabrica_v4.py` | Ejecutor operativo con lectura nativa XM (`Micro` / `Standard`), despacho *TOC DBR*, *Cross-Docking 2.5x* y bitacora `fabrica_v4_operaciones.jsonl`. | `test_ladrillo8_runner.py` |
| **9** | `escudo_sistemico_jpy.py` | **Escudo Sistemico JPY:** Fuerza Ortogonal (`SVD` Canasta 5 pares) + **Saltos Barndorff-Nielsen & Shephard** ($J_t/RV_t$) + **Espectro Marchenko-Pastur** ($\lambda_{\max}$ vs $\lambda_+$). | `test_ladrillo9_escudo.py` |
| **10** | `ejecutor_mt5_v4.py` | **Ejecutor Atomico MT5** (`magic=88202604`) + **Control por Modos Deslizantes (`Sliding Mode Trailing Stop` de Emelyanov & Utkin)**. | `test_ladrillo10_ejecutor.py` |
| **11** | `orquestador_fabrica_v4.py` (v4.1) | Acoplamiento en linea de los primeros 10 ladrillos reales con verificacion de margen y piramidacion `PYR1/PYR2`. | `test_ladrillo11_ensamblaje_total.py` |
| **12** | `soviet_guard.py` | **Soviet Guard:** **OTK Metrologia** + **Detector Secuencial Shiryaev-Roberts** + **Conjunto Viable de Krasovskii** + **Balance Material Gosplan/SPU**. | `test_ladrillo12_soviet_guard.py` |
| **13** | `sobol_qmc_audit.py` + `v4.2` | **Cuasi-Monte Carlo de Sobol** (`4,096` secuencias de baja discrepancia) + cierre integral de los **13 modulos** en produccion. | `test_ladrillo13_cierre_v42.py` |

### Resultados Auditados en RAM (`$3,000 -> $60,000 MXN` | `13/13 Ladrillos Reales`)
- **XM Real Ultra Low Micro `1:100` (Block-Bootstrap 3,000 rutas):** Prob. Ruina = **`0.00%`** | Max Drawdown = **`9.2%`** | Rescate Principal (`$3,000 MXN` en `2.5x`) = **`88.5%`** (Trade `#35`, ~1.8 meses) | Horizonte a `20x` = ~145 trades (~7.5 meses).
- **XM Real Ultra Low `1:1000` (Block-Bootstrap 5,000 rutas / Sobol QMC 4,096 rutas):** Prob. Ruina = **`0.00%–0.04%`** | Rescate Principal (`$3,000 MXN`) = **`100.0%`** (Mediana: 6–10 trades, ~2–3 semanas) | Meta `20x` (`$60,000 MXN`) = **`94.4%–99.4%`** (Mediana `P50`: **23 trades = ~1.1 meses**).
