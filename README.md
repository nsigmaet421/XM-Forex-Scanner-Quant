# XM Forex Scanner & Quantitative Execution Engine (v16.4 ? Enfoque Materialista & Laboratorio Experimental)

**Bit?cora t?cnica, cient?fica y operativa** del ecosistema cuantitativo dise?ado para operar sobre **MetaTrader 5 (XM Global Limited)** con capital base real de **$3,000.00 MXN**.

Este repositorio est? dividido en **dos m?dulos completamente aislados** para evitar mezclar estrategias institucionales de crecimiento sostenible con experimentos t?cticos de corto plazo:

1. **M?dulo Institucional (`xm_forex/` + `main.py` + `auditoria_materialista.py`):** Motor principal en horizonte **4H / 1D (`USD/JPY`)** bajo el **Enfoque Materialista** (l?mites f?sicos reales de margen, peaje de spread, placebos condicionados por r?gimen y colas emp?ricas `CVaR 95%`).
2. **Laboratorio Aislado de Corto Plazo (`experimento_tiro_unico_500/`):** Entorno experimental independiente (bloqueado exclusivamente para cuenta Demo) donde se investigan estrategias de **Tiro ?nico (`$3,000 -> $3,500 MXN` y retiro definitivo)** y **R?fagas Intrad?a `M1/M5` (`$1,000 -> $20,000 MXN` con Kill Switch)**.

---

## 1. M?dulo Principal: Enfoque Materialista (`v16.4 Quant Material Edition`)

A partir de la versi?n **v16.4**, el motor abandona los supuestos idealistas de mercados en equilibrio o shocks gaussianos independientes, incorporando **restricciones materiales reales**:

* **Peaje de Spread en Tiempo Real (`xm_forex/material_constraints.py`):** Eval?a `(ask - bid) / pip` antes de cada disparo y bloquea cualquier ejecuci?n si el spread supera el umbral m?ximo permitido.
* **Sizing Acotado por L?mites Materiales (`calcular_lote_material`):** Dimensiona cada orden como el m?nimo estricto entre el riesgo objetivo (`0.85%`), el l?mite f?sico de margen libre (`35%` m?ximo), la escala exacta del contrato XM (`1,000` Micro vs `100,000` Standard) y un freno escalonado por *drawdown* acumulado.
* **Ejecuci?n Directa OMS (`xm_forex/oms_direct.py`):** Detecci?n nativa de `filling_mode` (`FOK`/`IOC`) mediante `mt5.order_send()`, reconciliaci?n cada `5s` por `magic` y gesti?n autom?tica de **Break-Even en `+1.5R`**.
* **Auditor?a Materialista (`auditoria_materialista.py`):**
  * **Placebo por R?gimen (`Out-of-Sample` puro `2021?2026`):** `v16.4` vence al azar condicionado en los 3 reg?menes materiales (`1_CARRY_TENDENCIA`: `PF 1.15` vs `0.83`; `2_RANGO_LATERAL`: `PF 2.05` vs `0.41`; `3_CRISIS_UNWIND`: `PF 1.92` vs `1.35` incluso pagando spread `2.5x`).
  * **Monte Carlo Materialista (`N = 5,000` | Block Bootstrap + Saltos de Poisson + `CVaR 95%`):** `EV = +$354.22 MXN` por ciclo de 100 trades, `CVaR 95% = -$364.67 MXN`, `MaxDD P95 = 15.74%`, **Probabilidad de Ruina = `0.00%`**.

---

## 2. Laboratorio Aislado de Corto Plazo (`experimento_tiro_unico_500/`)

Carpeta dedicada exclusivamente a estudiar estrategias t?cticas de objetivo puntual y compararlas contra su **L?nea Base Inmutable (`Blind Walk` Placebo con `N = 10,000` trayectorias Monte Carlo)**:

| Archivo en `experimento_tiro_unico_500/` | Objetivo del Experimento | Hallazgo Emp?rico Comprobado (`N = 10,000`) |
|---|---|---|
| `base_tiro_unico.py` | **Tiro ?nico (`$3,000 -> $3,500 MXN` y retiro definitivo)** en `EUR/USD 4H` (3 escalones Dubins & Savage: `+$250` -> `+$150` -> `+$100`). | **?xito: `86.6%`** (`IC95: 86.0%?87.3%`) en `27.3` d?as medianos \| **Liquidaci?n: `9.5%`** (`1` cada `10.5` intentos) \| **EV: `+$169.10 MXN`**. V?lido ?nicamente como apuesta puntual con apagado inmediato al llegar a `$3,500 MXN`. |
| `bot_regresion_alpha_beta_demo.py` | **Canal de Regresi?n Lineal (`?, ?, ?`) + Spread en Vivo + Poisson (`M1`)** buscando escalar `$1,000 -> $20,000 MXN` con Kill Switch (`magic = 202109`). | Reproduce alta tasa de aciertos r?pidos (`~77%` WR por geometr?a asim?trica `TP 1 : SL 3`), con bloqueo exclusivo para cuenta Demo y Kill Switch en `$20,000` / `$200 MXN`. |
| `bot_demo_m5_asimetrico.py` | **Geometr?a Asim?trica `M5` (`TP 30%` / `SL 90%`)** con modo `TIRO_500` (`+$500 MXN`) y `RACHA_20K` (`magic = 202105`). | Prototipo aislado en Demo con disyuntor autom?tico de ganancia y p?rdida m?xima (`-$1,500 MXN`). |
| `prototipo_m1_poisson.py` | **R?fagas de Alta Velocidad `M1` (`Poisson + EMA 8`)** con inter?s compuesto (`magic = 202101`). | Prototipo experimental bloqueado exclusivamente para Demo MT5. |

---

## 3. Gu?a R?pida de Ejecuci?n

### A) Validar Auditor?a Materialista (`Out-of-Sample` + `CVaR 95%`)
```powershell
py auditoria_materialista.py
```

### B) Correr L?nea Base Inmutable del Experimento Tiro ?nico (`N = 10,000`)
```powershell
py experimento_tiro_unico_500/base_tiro_unico.py
```

### C) Ejecutar Bot Estad?stico (`?, ?, ?, Spread, Poisson`) en Cuenta Demo MT5
```powershell
py experimento_tiro_unico_500/bot_regresion_alpha_beta_demo.py
```

---

## 4. Roadmap Siguiente (Enfoque Materialista)
1. **Capa de Base Material (`macro_base.py` + `contradictions.py`):** Incorporar diferenciales de tasas reales (`US10Y - JP10Y`), `DXY`, `VIX` y `HY_OAS` como vector de estado macroecon?mico validado estrictamente fuera de muestra.
2. **Evaluaci?n en Vivo Demo (`4?8 semanas`):** Reconciliaci?n continua entre `v16.4` y MetaTrader 5 antes de escalar capital real.
