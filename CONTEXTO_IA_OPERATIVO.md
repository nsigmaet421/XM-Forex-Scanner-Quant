# CONTEXTO OPERATIVO PARA LLM (LEER PRIMERO EN CADA SESI?N)

## 1. Objetivo ?nico del Proyecto
- **Foco Central:** Investigaci?n y perfeccionamiento algor?tmico de **escalada r?pida de capital minorista peque?o (`$1,000.00 MXN` ? `$20,000.00 MXN`, `20x`, o su equivalente `20x` sobre `$3,000.00 MXN`) en corto plazo**, utilizando **Pareto 80/20**, **Six Sigma**, **Lean**, **TOC** y **APICS/SCOR**.
- **Problema T?cnico a Resolver:** En estrategias de rachas r?pidas (Poisson, Regresi?n Lineal, Soros / Inter?s Compuesto), el sistema logra llegar a `20x` en d?as con alta frecuencia, pero queda expuesto a liquidaci?n total en el `~20%` de eventos extremos si no existe extracci?n temprana de capital (`pareto_vault.py`) y filtrado de ruido (`KER`, `Killzone`, `Dos golpes y fuera`).

## 2. Reglas de Trabajo para la IA
1. **Mantener el Foco en el Reto 20x en Corto Plazo:** Toda simulaci?n en RAM debe medir expl?citamente: **% de ?xito hacia `20x`**, **% de recuperaci?n del capital inicial (`2.5x`)**, **% de liquidaci?n**, **Valor Esperado (`EV`)** y **tiempo mediano en D?AS**.
2. **Experimentar en RAM Primero:** No crear scripts basura en la ra?z; ejecutar pruebas en memoria RAM (`@' ... '@ | py`) y promover al c?digo ?nicamente lo que supere al `Blind Walk` bajo margen real XM (`1:100`).
3. **Actualizar `REPO_COMPLETO_LLM.txt`:** Cada vez que se promueva una mejora al c?digo, regenerar `REPO_COMPLETO_LLM.txt` para mantener sincronizado el snapshot p?blico.
