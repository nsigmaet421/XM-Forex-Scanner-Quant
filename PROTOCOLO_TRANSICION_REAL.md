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

---

## Capítulo IX — Meta Arquitectónica 2027: Portafolio Descorrelacionado (`1:1000` | Hasta 10 Factores) y Dimensionamiento Universal por `Tick Value`

**Fecha de Sellado:** 1 de enero de 2027 (`20:50 PM` Puebla)

### 1. Meta de Diversificación y Eficiencia de Capital (`Apalancamiento 1:1000`)
* **Objetivo:** Escalar de nuestros **4 factores independientes certificados** (**Fase 1:** `GOLD`, `OILCash`, `US30/US500`, `BTC/ETH/SILVER`) hacia una cartera óptima de **8 a 10 bloques macroeconómicos descorrelacionados** (**Fase 2:** *Reversión a la Media* en `USD` y cruces `H4`, *Momentum de Sesión* en `JPY` y *Apertura Local* en `GER40/JP225`), operando posiciones fraccionadas (`~0.33%–0.50%` de riesgo individual = `$10–$15 MXN` por trade sobre `$3,000.00 MXN`) con **`Margin Level > 8,000%`**.
* **Regla de Aduana:** Ningún bloque nuevo de Fase 2 entra a producción sin aprobar **`1,000,000` escenarios Walk-Forward *Out-of-Sample*** con `PF > 1.30`, `Cpk >= 1.33` post-*spread* y `0.00000%` ruina.

### 2. Ley *Poka-Yoke* de Dimensionamiento Universal por `Contract Size` y `Tick Value`
Dado que `0.10` lotes no valen ni mueven lo mismo entre activos (`0.10` en `EURUSDm#`/`GOLDm#` ≈ `$6 MXN` por SL vs. `0.10` en `OILCash#`/`US30Cash#` ≈ `$100 MXN` por SL), **queda estrictamente prohibido fijar un lotaje constante a ciegas**. Toda orden calcula su volumen en tiempo real mediante `mt5.symbol_info()`:
$$\text{Lote} = \frac{\text{Riesgo\_Presupuestado}}{\text{Puntos\_SL} \times \left(\text{trade\_tick\_value} \times \frac{\text{point}}{\text{trade\_tick\_size}}\right)}$$
* **Freno Automático:** Si el lote matemático resulta inferior al mínimo del servidor (`symbol_info.volume_min`, ej. `0.10` en instrumentos sin contrato Micro), la orden se **bloquea automáticamente** para impedir sobre-riesgo.

### 3. Tabla Real de Viabilidad por Contrato en XM Ultra Low Micro (`$3,000.00 MXN`)
* **Activos Viables HOY (`$3,000 MXN` | Riesgo `<= $15–$30 MXN` con `volume_min = 0.10`):** Únicamente instrumentos con contrato Micro real (`GOLDm#`, `SILVERm#` y `EURJPYm#` certificado en Ensayo #45).
* **Activos Congelados en Real (`< $15,000 MXN`):** `OILCash#`, `US30Cash#`, `US500Cash#` y `BTCUSD#` **NO tienen contrato Micro en XM** (`volume_min = 0.10` estándar mueve `~$100–$250 MXN` por Stop Loss). Quedan estrictamente bloqueados en cuenta real hasta superar `$15,000–$20,000 MXN` (operando solo en Cuenta Demo USD o Pizarrón Shadow).
