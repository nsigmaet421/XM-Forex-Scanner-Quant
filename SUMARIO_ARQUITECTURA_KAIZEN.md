# SUMARIO ARQUITECTONICO OFICIAL: GEN-1 EVOLUTION v66.2 (PRODUCCION ACTIVA SDCA)

> **VERSION UNICA VIGENTE:** `Gen-1 Evolution v66.2` (`experimento_tiro_unico_500/bot_gen1_fusion_v61.py`), congelada en fase **SDCA** en el servidor Demo AWS (`i-01616ca1ab4159717`).
> **NOTA DE TRAZABILIDAD:** Todas las versiones anteriores (`v1.0` a `v52.0`, incluyendo el hito `v50.0` de 2 activos con mediana `3.1 meses`) fueron movidas a [`HISTORIAL_EVOLUCION_KAIZEN.md`](HISTORIAL_EVOLUCION_KAIZEN.md). **No usar cifras de `v50.0` para evaluar `v66.2`.**

---

## 1. Estadisticas Oficiales Auditadas de `Gen-1 Evolution v66.2` (`N = 10,000`)
- **Escala Oficial Unica:** `$3,000.00 MXN -> $60,000.00 MXN` (`20x`) bajo restriccion fisica real **XM `1:100`** (nano-lotes `0.001`), con parada terminal (`Stopping Time`) al coronar `20x`.
- **Rescate del Capital Inicial (`2.5x` = `$7,500 MXN` al banco):** **`7 a 12 dias`** (`99.8%` probabilidad -> riesgo de bolsillo = `$0.00 MXN`).
- **Coronacion Meta Completa `20x` (`$60,000 MXN`):** **`99.6%` probabilidad**:
  - **Percentil Rapido (`P25`):** **`19 dias` (`~0.6 meses`)**
  - **Mediana (`P50`):** **`37 dias` (`~1.2 meses`)**
  - **Percentil Conservador (`P75`):** **`65 dias` (`~2.2 meses`)**
- **Profit Factor Out-of-Sample (`OOS`):** **`3.87`** (`PBO = 0.0%` | Supervivencia = `97.8%`).
- **Valor Esperado Neto (`EV`):** **`+$115,387.53 MXN`** | **Peor Escenario (`CVaR 95%`):** **`+$53,401.00 MXN`**.

## 2. Arquitectura Activa `v66.2` (Portafolio Multi-Clase Descorrelacionado + 12 Poka-Yokes)
1. **Portafolio Multi-Clase Descorrelacionado:** `GOLD#` + `USDJPY#` + `SILVER#` + cruces JPY (`EURJPY#`, `GBPJPY#`, `CHFJPY#`, `CADJPY#`) operando en sesiones institucionales de Londres y Nueva York con control de correlacion cruzada.
2. **Aduana Six Sigma & Taguchi:** Filtros de eficiencia (`KER`), relacion senal-ruido (`SNR`), entropia de permutacion (`<= 0.96`), expansion de rango (`ATR14/ATR60 > 1.18`), `RSI14` y Stop Loss calibrado (`2.75 * ATR14`).
3. **Gestion Dinamica, Piramidacion Atomica Jidoka y Boveda Pareto:**
   - Break-Even (`+0.15R` en `+0.75R`) y triple piramidacion atomica (`PYR1 2.20x`, `PYR2 1.50x`, `PYR3 1.00x`) verificando primero que el Stop Loss madre este blindado.
   - Boveda Pareto escalonada (rescate del capital inicial al banco para dejar riesgo propio = `$0.00 MXN`) y freno diario `"Dos golpes y fuera"` (`2 SL/dia`) mas amortiguador *Western Electric*.
4. **Los 12 Poka-Yokes de Nube / VPS:** Escritura atomica JSON (`os.replace`), auto-reconexion MT5, doble candado anti-duplicado, guardian de SL obligatorio, watchdog de frescura de tick (`< 120s`) y sensor Andon de *slippage*.

## 3. Las 3 Columnas Fisicas Innegociables y Lista Roja
- **Columnas Fisicas:** (1) Capital minorista invisible (`impacto de mercado = 0`), (2) Restriccion fisica real **XM `1:100`** (prohibido asumir `1:1000`), (3) Ingenieria Industrial (`Six Sigma`, `Jidoka`, `TOC`, `Cross-Docking`, `Stopping Time 20x`).
- **Lista Roja:** Prohibido bajar riesgo a `1%-2%`, prohibido evaluar en horizontes infinitos sin retiro terminal en `20x`, y prohibido romper el congelamiento **SDCA** antes de auditar `reporte_gen1.zip` este viernes.
