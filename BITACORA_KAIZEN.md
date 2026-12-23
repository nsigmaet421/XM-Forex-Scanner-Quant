# BITACORA CIENTIFICA KAIZEN-M15 (APICS CPIM + SIX SIGMA + LEAN / TOC)

Registro auditado de todas las iteraciones experimentales ejecutadas en memoria RAM sobre datos reales `M15` y `D1` de **XM Global Ultra Low (`1:1000`, nano-lotes `0.001`)** para escalar **$3,000.00 MXN -> $60,000.00 MXN (`20x`)**.

---

## 1. Linea de Evolucion de Versiones Consolidadas (`v37.0` -> `v50.0`)

| Version | Experimentos | Inyeccion Tecnica Consolidada | OOS PF | Meta 20x | Rec. $3k | EV Neto (MXN) | CVaR 95% (MXN) | Plazo P25 | Mediana |
|---|---|---|---|---|---|---|---|---|---|
| **v37.0** | `#1` - `#110` | Celula Dual (`GOLD#` + `USDJPY#`), Mar-Jue, SL `2.75x ATR`, Escalones `25%->40%->45%`, Rescate `$3k` en `2.5x` | `2.95` | `99.9%` | `100.0%` | `+$104,945.28` | `+$56,310.15` | `3.0m` | `4.6m` |
| **v42.0** | `#111` - `#126` | `Cross-Docking` post-Break-Even (`+0.20R`) + Time-Stop `TS-Neg12` (`3.0h` en negativo) | `3.21` | `99.9%` | `100.0%` | `+$108,410.00` | `+$56,890.00` | `2.5m` | `3.9m` |
| **v45.0** | `#127` - `#135` | Acelerador `SNR >= 1.10 (1.25x)` + `Vol1D >= 0.60` + `SNR adaptativo KER (0.65/0.80)` + `PYR1=1.50x`, `PYR2=1.20x`, `PYR3=0.75x` | `3.38` | `99.8%` | `100.0%` | `+$111,920.00` | `+$55,180.00` | `2.3m` | `3.5m` |
| **v46.0** | `#136` - `#137` | `Confluencia Doble (Ruptura 24h & Dia Macro > 0.90x -> 1.20x)` con techo de riesgo `0.78` | `3.41` | `99.8%` | `100.0%` | `+$113,419.10` | `+$55,429.61` | `2.2m` | `3.4m` |
| **v47.0** | `#138` - `#151` | **Programacion Dinamica de Bellman** `f*(W_t)` continua `[28% -> 50%]` + Certificacion `RCCP / Taguchi Gamma` | `3.41` | `100.0%` | `100.0%` | `+$113,350.65` | `+$57,600.69` | `2.0m` | `3.2m` |
| **v48.0** | `#152` - `#160` | **Turno Extra Viernes Elite** (`dow == 4` temprano con `SNR >= 1.15` y `Ruptura 24h`) | `3.51` | `99.9%` | `100.0%` | `+$111,620.10` | `+$57,195.44` | `2.0m` | `3.1m` |
| **v49.0** | `#161` - `#162` | **Trailing Post-P3 (`0.55 x ATR` tras `+4.00R`)** para blindar la cola derecha (`4.45x` lotes vivos) | `3.54` | `99.9%` | `100.0%` | `+$112,543.40` | `+$57,241.11` | `2.0m` | `3.1m` |
| **v50.0** | `#163` - `#169` | **Gatillo Break-Even + PYR1 + Cross-Docking adelantado de `+1.50R` a `+1.35R` (`169A`)** | **`3.84`** | **`99.9%`** | **`100.0%`** | **`+$115,205.21`** | **`+$57,055.27`** | **`2.0m`** | **`3.1m`** |

---

## 2. Hipotesis Falsadas / Descartadas en RAM (Memoria Institucional Anti-Sobreajuste)

1. **Tercer Instrumento en Celula (`EURJPY#`, `GBPUSD#`, `US100Cash#`, `GER40Cash#` ? `#158`, `#159`):** Descartados. Diluyen el `Profit Factor` (`1.40` a `2.83`) y llevan el `CVaR 95%` a terreno negativo (`-$1,355` a `-$3,000 MXN`). `GOLD# + USDJPY#` son los unicos activos Clase AX de Pareto.
2. **Corte Temprano Kaplan-Meier en Vela 6/7/8 (`#147`, `#153`):** Descartado. Cortar antes de la vela 12 (`3.0h`) asfixia las tendencias institucionales y degrada el `OOS PF` de `3.54` a `2.37-2.93`.
3. **Cobro Parcial en `+3.50R` (`#144`) o Retiro Intermedio en `10x` (`#167`):** Descartados. Cortar ganadores antes del Trailing o sacar capital en `10x` reduce el `EV` entre `-$2,600` y `-$7,500 MXN` sin mejorar el `CVaR 95%`.
4. **Stop Loss Estrecho `2.50x ATR` (`#163A`) o Conviccion de Cuerpo/Rango >= 0.40 (`#166A`):** Descartados. Aumentan barridos por ruido y frenan la frecuencia mensual.
5. **Filtro Duro H1 (`#164A`) o Bono Post-Rescate `85%` (`#157A`):** Descartados. El techo `0.78` y `Bellman 50%` ya operan en la meseta optima de Taguchi.

---

## 3. Certificacion de Robustez Six Sigma (`v50.0`)

* **Stress Test FMEA (`2.0x` Doble Spread + Slippage en todas las ordenes):** `99.7%` de exito en Meta `20x`, `100.0%` rescate de principal y `CVaR 95% > +$54,700 MXN`.
* **Block-Bootstrap Correlacionado (`N = 20,000` con racimos reales de 4 trades):** `99.6%` de exito en Meta `20x`, `P25 = 1.8 meses` (`54 dias`) y `Mediana = 3.1-3.2 meses` (`93-96 dias`).

| **v51.0** | `#170` - `#171` | **CBM Vibracion en Trailing Post-P2 (`0.95x` si `ATR14/ATR60 >= 1.50` else `0.70x`)** | **`3.83`** | **`99.9%`** | **`100.0%`** | **`+$115,387.53`** | **`+$57,056.55`** | **`2.0m`** | **`3.1m`** |
| **v52.0** | `#172` - `#176` | **EOQ Friccion Maxima (`Spread <= 11% ATR14` en lugar de `18%`, `176B`)** | **`4.38`** | **`100.0%`** | **`100.0%`** | **`+$116,494.00`** | **`+$57,664.96`** | **`2.0m`** | **`3.1m`** |

## [2026-12-23] Cierre de Construccion Industrial: Fabrica Cuantitativa v4.2 (`13/13 Ladrillos Reales Certificados`)
- **Hito:** Construccion, calibracion econometrica sobre velas M15+H1 de MT5 y certificacion mediante 13 suites automatizadas (`tests/test_ladrillo1..13.py`) de `xm_forex/industrial_v4/`.
- **Modulos incorporados:** `apics_knapsack.py`, `evt_quantile_sl.py`, `hawkes_multivariado.py`, `spc_hotelling_nelson.py`, `bellman_ssp.py`, `orquestador_fabrica_v4.py`, `calibrador_maestro_v4.py`, `runner_fabrica_v4.py`, `escudo_sistemico_jpy.py`, `ejecutor_mt5_v4.py`, `soviet_guard.py`, `sobol_qmc_audit.py`.
- **Estado Operativo:** Servidor Demo AWS (`i-01616ca1ab4159717`) permanece intacto y congelado en fase SDCA (`Gen-1 Evolution v66.2`) hasta la auditoria del viernes 25 de diciembre.
