# PROTOCOLO DE TRANSICIÓN DEMO -> CUENTA REAL ($3,000 MXN)
**Estado Actual:** FASE 1 — Acumulación de Muestra Estadística en Cuenta Demo (`#346699306`)

Este documento establece las **5 Compuertas de Calidad (Stage-Gates)** obligatorias antes de liberar capital real (`$3,000.00 MXN`) en MetaTrader 5. Ningún parámetro ni activo pasará a producción real sin cumplir el 100% de estas métricas.

---

## 1. Compuerta de Muestra Estadística (Base para Meta-Labeling / Random Forest)
* **Requisito:** Acumular entre **50 y 80 operaciones cerradas** ejecutadas bajo el protocolo **Desk Híbrido v2.3** (`reporte_ia.py` + `gestor_ordenes.py`).
* **Objetivo:** Reunir suficientes filas en `quant_lab/bitacora_ia.csv` y `post_mortem_edge.py` para entrenar el modelo secundario de **Meta-Labeling (`RandomForestClassifier`, profundidad máxima 3)** sin caer en *overfitting*, permitiendo que el sistema aprenda en qué horarios, regímenes (`DFA-1`) y condiciones de flujo (`VWAP`/`Order Flow`) nuestra dupla obtiene mayor tasa de acierto.

## 2. Compuerta de Desempeño Neto en Demo
* **Profit Factor (PF):** `>= 1.35`
* **Payoff Ratio (Ganancia Media / Pérdida Media):** `>= 1.20`
* **Maximum Drawdown Cerrado:** `< 12.0%` del balance inicial.

## 3. Auditoría de Fricción de Mercado Real (TCA — Transaction Cost Analysis)
A diferencia de la cuenta Demo (donde las órdenes límite se ejecutan sin deslizamiento y la liquidez es infinita), en la cuenta Real de XM existen fricciones físicas:
1. **Slippage en Stop Loss y Noticias:** En momentos de alta volatilidad (`VR_Parkinson > 1.25`), el precio puede saltar el nivel de Stop Loss entre 1 y 5 pips/puntos.
2. **Ampliación de Spread en Rollover (`22:00 - 00:30 UTC`):** El peaje puede duplicarse temporalmente.
3. **Ejecución Parcial en Órdenes Límite:** El precio puede tocar el nivel de entrada (`Buy Limit`) sin llenar la orden si no hay contrapartida real en el libro.
* **Prueba de Estrés Obligatoria:** Antes de pasar a Real, se restará una penalización sintética de **`-0.12R` por cada operación** del historial de Demo; si el *Profit Factor* ajustado cae por debajo de **`1.20`**, el sistema permanece en Demo para refinar entradas.

## 4. Filtro Estricto de Viabilidad de Capital (`$3,000.00 MXN`)
Todo disparo en cuenta real debe ser validado previamente por `quant_lab/viabilidad_cuenta_real.py`:
* **Activos Óptimos (`Riesgo <= 2.5%` = `$75 MXN` al lote mínimo):**
  * `BTCUSD#` en marco `M15` (`0.01` lotes ≈ `$47 MXN` de riesgo).
  * `US500Cash#` en marco `H1` (`0.10` lotes ≈ `$42 MXN` de riesgo).
  * `OILCash#` en marco `H1` (`0.01` a `0.03` lotes ≈ `$14–$42 MXN`, permite división TP1/TP2).
* **Activos Condicionados (`2.5% - 4.0%`):** `GOLD#` **únicamente en marco `M5`** (`0.01` lotes ≈ `$92 MXN`).
* **Activos Prohibidos en Real (`$3,000 MXN`):** `GOLD#` en `H1` (`12.7%` riesgo) y `US100Cash#` en `H1` (`7.8%` riesgo).

## 5. Curva de Despliegue Gradual (*Ramp-Up* Industrial)
* **Lote Piloto Real (Trades #1 al #20):** Operar al **50% del presupuesto de riesgo** (`1.0% - 1.5%` = `$30 - $45 MXN` por tiro) para medir el *slippage* real del servidor Live de XM.
* **Producción Plena (Trade #21+):** Escalar al `2.0% - 2.5%` solo si la desviación entre el precio solicitado y el ejecutado (*Slippage TCA*) se mantiene dentro de tolerancia (`< 5%` del Stop Loss).
