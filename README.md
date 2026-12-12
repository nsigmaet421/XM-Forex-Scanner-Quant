# XM Forex Scanner & Quantitative Execution Engine (v16.5 ? Filosof?a de Producci?n Pareto 80/20)

**Arquitectura cuantitativa, bit?cora experimental y sistema de producci?n** dise?ado para escalar una **cuenta minorista peque?a ($3,000.00 MXN)** sobre **MetaTrader 5 (XM Global Limited)** bajo la **Filosof?a Central de Calidad Pareto (80/20)**.

---

## 0. Pilar Principal: Filosof?a de Producci?n Pareto (80/20) para Cuenta Peque?a

Todo el dise?o, mantenimiento y evoluci?n futura de este sistema se rige por el **Principio de Pareto (80/20)** combinado con **Ingenier?a Industrial (Lean / Poka-Yoke / Teor?a de Restricciones)**:

1. **Concentraci?n en el 20% Vital de Activos (`USD/JPY 4H/1D`):** Tras someter 7 pares mayores a torneo *Out-of-Sample* (`2021?2026`), descartamos el 80% de pares laterales o con expectativa negativa (`EUR/USD`, `AUD/USD`, `USD/CAD`, `USD/CHF`) y concentramos el **100% del margen** en **`USD/JPY` (`PF OOS = 1.42`, `+42.10R` vs `-19.56R` del azar)**.
2. **Exprimir el 20% de Grandes Tendencias (`Piramidaci?n Antifr?gil en +1.75R`):** En lugar de cortar ganancias temprano en `2.5R`, `xm_forex/oms_direct.py` protege el bloque inicial en **`+0.20R`** al tocar **`+1.75R`**, abre un **segundo bloque de refuerzo (`0.75x`) con riesgo neto `$0 MXN`** y activa **Trailing Stop din?mico (`2.2 ? ATR`) hasta `7.5R`**, elevando la mejor racha *Out-of-Sample* a **`+6.85R`**.
3. **Extracciones Tempranas a B?veda (`xm_forex/pareto_vault.py` ? `MODO_BECA_PARETO`):** Para blindar el capital de una cuenta minorista frente a colas extremas, no se deja el 100% expuesto en el br?ker:
   * **Hito 1 (`2.5x` = `$7,500.00 MXN`):** Retira **`$3,000.00 MXN`** al banco (**Principal recuperado, riesgo de bolsillo = `$0`**; probabilidad comprobada en Bootstrap OOS: **`84.4%`**).
   * **Hito 2 (`$9,000.00 MXN`):** Retira **`$4,500.00 MXN`** limpios al banco (**Tramo 1 asegurado**; probabilidad comprobada: **`57.9%`**).
   * **Hito 3 (`8x` = `$24,000.00 MXN` acumulados):** Kill Switch de meta coronada.
4. **Regla de Mejora Continua (Kaizen Pareto):** Ning?n filtro, indicador o par nuevo entra a producci?n a menos que demuestre **vencer al Placebo (`Blind Walk`)** en *Out-of-Sample* puro (`30%` final) con muestra v?lida (`>= 40` trades) y mejorar el retorno neto sin degradar el `CVaR 95%`.

---

## 1. Estructura del Ecosistema (Dos Entornos Separados)

1. **M?dulo de Producci?n Institucional (`xm_forex/` + `main.py` + `auditoria_materialista.py`):**
   * **`xm_forex/oms_direct.py` (`v16.5`):** Ejecuci?n directa en MT5 (`magic = 16022026`), detecci?n nativa de `filling_mode`, Break-Even `+0.20R`, Piramidaci?n `0.75x` en `+1.75R` y Trailing Stop `2.2 ? ATR`.
   * **`xm_forex/pareto_vault.py`:** Gesti?n de extracciones tempranas (`2.5x` / `$9,000 MXN`), riesgo din?mico (`6.0%` acotado / `9.0%` agresivo) y alertas autom?ticas en consola y Escritorio (`ALERTA_RETIRO_PARETO.txt`).
   * **`xm_forex/material_constraints.py`:** *Poka-Yoke* f?sico contra *spread* excesivo, l?mites de margen real (`1:100`), escala de contrato (`1,000` Micro vs `100,000` Standard) y freno escalonado por *drawdown*.
2. **Laboratorio Aislado de Corto Plazo (`experimento_tiro_unico_500/`):**
   * Entorno independiente (bloqueado exclusivamente para cuenta Demo) con l?nea base inmutable (`base_tiro_unico.py`, `N = 10,000` Monte Carlo) y prototipos estad?sticos (`bot_regresion_alpha_beta_demo.py`, `bot_demo_m5_asimetrico.py`).

---

## 2. Gu?a R?pida de Ejecuci?n

### A) Escaneo y Reconciliaci?n Directa (`v16.5 Pareto`)
```powershell
py main.py --once
```

### B) Auditor?a Materialista (`Out-of-Sample` + `CVaR 95%`)
```powershell
py auditoria_materialista.py
```

### C) Monitoreo Continuo en Vivo (Demo MT5)
```powershell
3_AMBOS_PLAZOS.bat
```

---

## 3. Ciclo de Mejora Continua (Roadmap Pareto 80/20)

1. **Fase 1 ? Estandarizaci?n y Observaci?n en Vivo (4 Semanas en Demo MT5):** Congelar par?metros de `v16.5` y auditar la calidad de ejecuci?n real (*Andon*: *slippage* y latencia frente al precio te?rico).
2. **Fase 2 ? Autopsia Peri?dica de P?rdidas (Cada 30 Trades):** Aplicar an?lisis Pareto (80/20) sobre `logs/` para identificar si alg?n r?gimen espec?fico concentra el 80% de los *Stop Loss* y validarlo estrictamente fuera de muestra antes de tocar el c?digo.
3. **Fase 3 ? Telemetr?a M?vil y Paso a Real (`$3,000.00 MXN`):** Conectar alertas de retiro (`2.5x` / `$9,000`) y migrar a cuenta Real XM Ultra Low Micro tras completar la auditor?a en Demo.
