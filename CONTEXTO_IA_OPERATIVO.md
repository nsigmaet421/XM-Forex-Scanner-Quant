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
