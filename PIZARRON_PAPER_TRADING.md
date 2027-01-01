# Protocolo del Pizarrón Paper Trading & Libro Mayor de Auditoría (`Demo + Shadow Ultra Low Micro`)

Este documento establece la gobernanza de medición unificada para auditar simultáneamente **las operaciones ejecutadas en Cuenta Demo (`#346699306`)** y **las señales en sombra (`Shadow Tracking`) de los 23 activos restantes** bajo las tarifas reales de **XM Ultra Low Micro**, incorporando medición empírica de **Spread** y **Slippage (deslizamiento)** antes de escalar a capital real (`$3,000.00 MXN`).

---

## 1. Arquitectura de Doble Carril (`quant_lab/libro_mayor_auditoria.py`)

| Carril de Auditoría | Origen en Libro Mayor | Qué Mide y Registra | Regla de Capital |
| :--- | :--- | :--- | :--- |
| **Carril 1: Producción Activa**<br>*(Línea Táctica H1 + Línea Secular CTA D1)* | `CUENTA_DEMO_MT5` | Extrae de MetaTrader 5 ticket, fecha, día de la semana, hora exacta UTC, activo, dirección (`BUY`/`SELL`), lotaje, precio solicitado vs. precio ejecutado (**`slippage_pips` real**), **`spread_pips`**, pips netos, PnL en USD y múltiplo `R`. | Ejecución en servidor XM (`Sprint 4.5%` -> `Escudo 1.25%`). |
| **Carril 2: Pizarrón *Shadow* Ultra Low**<br>*(23 activos en observación)* | `PIZARRON_SHADOW_ULTRALOW` | Registra señales generadas en `quant_lab/pizarron_shadow_ultralow.csv` aplicando el peaje real de XM Ultra Low Micro (`0.80` pips spread + `0.25` pips slippage simulado) para detectar activos que se gradúen sin arriesgar capital. | **`$0.00` de riesgo** hasta superar `N >= 15` trades y `PF >= 1.60`. |

---

## 2. Calibración Empírica de Slippage (TCA Pre-Real)

Antes de migrar a la cuenta real **XM Ultra Low Micro (`$3,000.00 MXN`)**, el script calcula el deslizamiento efectivo en cada ejecución real de MetaTrader 5:

$$\text{Slippage}_{\text{pips}} = \begin{cases} \dfrac{P_{\text{ejecutado}} - P_{\text{solicitado}}}{\text{PointSize}} & \text{si es } \mathbf{BUY} \\[8pt] \dfrac{P_{\text{solicitado}} - P_{\text{ejecutado}}}{\text{PointSize}} & \text{si es } \mathbf{SELL} \end{cases}$$

* **Umbral de Calidad de Ejecución:** Si el `Slippage` mediano supera el **`5%` de la distancia del `Stop Loss`**, el activo o horario queda marcado para operar exclusivamente mediante **órdenes límite (`BUY LIMIT` / `SELL LIMIT`)** en lugar de órdenes a mercado.

---

## 3. Comandos de Ejecución Diaria

1. **Actualizar señales y resultados del Pizarrón *Shadow* (23 activos):**
   ```powershell
   py quant_lab\pizarron_shadow_ultralow.py
   ```
2. **Consolidar el Libro Mayor Unificado (`Demo MT5 + Pizarrón Shadow + Slippage`):**
   ```powershell
   py quant_lab\libro_mayor_auditoria.py
   ```
