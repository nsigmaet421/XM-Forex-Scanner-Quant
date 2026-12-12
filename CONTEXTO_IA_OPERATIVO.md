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
