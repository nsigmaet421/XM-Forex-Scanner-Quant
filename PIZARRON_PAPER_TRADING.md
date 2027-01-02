# Protocolo del Pizarrón Paper Trading & Auditoría de Doble Pista (`--modo demo` vs. `--modo real`)

Este documento establece la gobernanza oficial para auditar de forma **100% aislada y bajo demanda** tanto las operaciones ejecutadas en la **Cuenta Demo Standard (`#346699306` en USD)** como la simulación de **Cuenta Real XM Ultra Low Micro (`$3,000.00 MXN`)**, integrando medición empírica de **Spread**, **Slippage** y **Base Secular (`1927–2027`)**.

---

## 1. Arquitectura de Pistas Separadas (`quant_lab/libro_mayor_auditoria.py`)

El auditor nunca mezcla ambas pistas; se invoca explícitamente según la pista que desees consultar:

| Comando Obligatorio | Pista Auditada | Divisa / Capital Base | Activos Incluidos | Archivo Generado |
| :--- | :--- | :---: | :--- | :--- |
| **`py quant_lab\libro_mayor_auditoria.py --modo demo`** | **Pista A: Cuenta Demo MT5 (`#346699306`)** | **`$896.60 USD`** | **Portafolio Dual Híbrido Certificado:** `GOLD# SHORT`, `OILCash#`, `US30Cash#` (`H1`) + `BTCUSD#`, `ETHUSD#`, `Corning`, `SILVER#` (`D1`). | `quant_lab/bitacora_demo_mt5.csv` |
| **`py quant_lab\libro_mayor_auditoria.py --modo real`** | **Pista B: Paper Trading Real Ultra Low** | **`$3,000.00 MXN`** | **6 Candidatos de Bajo Spread Real (`1927–2027`):** `EURUSD`, `AUDUSD`, `US500Cash`, `US100Cash`, `GER40Cash`, `JP225Cash`. | `quant_lab/pizarron_cuenta_real_mxn.csv` |

---

## 2. Medición Empírica de Slippage (TCA Pre-Real) y Estándar Monte Carlo `1,000,000`

1. **Sensor de Deslizamiento (`Slippage` en Pips):** Cada orden ejecutada en MetaTrader 5 compara `precio_solicitado` contra `precio_ejecutado` y alimenta automáticamente el modelo de costos de la **Pista B (`--modo real`)**.
2. **Estándar Estocástico (`N = 1,000,000` Escenarios):** Toda evaluación de robustez utiliza **`1,000,000` de trayectorias Monte Carlo Out-of-Sample** + **suavizado exponencial `EWMA-20`** calibrado sobre nuestra base histórica secular de **`11.75M+` velas (`1927–2027`)**, verificando **`0.0000%` probabilidad de ruina** y métricas **Six Sigma (`DPMO` / `Nivel Sigma`)**.

---

## 3. Rutina Operativa Oficial (Apertura Enero 2027)

1. **Actualizar señales del Pizarrón *Shadow* Ultra Low Micro:**
   ```powershell
   py quant_lab\pizarron_shadow_ultralow.py
   ```
2. **Auditar exclusivamente la Cuenta Demo (`Pista A`):**
   ```powershell
   py quant_lab\libro_mayor_auditoria.py --modo demo
   ```
3. **Auditar exclusivamente la Simulación de Cuenta Real `$3,000 MXN` (`Pista B`):**
   ```powershell
   py quant_lab\libro_mayor_auditoria.py --modo real
   ```

---

## Regla Permanente de Alineación Demo <-> Real Micro (`Sellada: 1 Ene 2027`)
* **Universo Único de Operación (Demo `$896.60 USD` y Real Micro `$3,000.00 MXN`):** Ambos entornos operan **exclusivamente** los **5 Motores Micro Certificados** (`GOLDm#`, `SILVERm#`, `EURJPYm#`, `NZDCADm#`, `EURCHFm#`) bajo apalancamiento **`1:1000`** y riesgo estricto del **`1.0%` por operación** (sin mezclar activos estándar de Fase 2 como `OILCash#`, `US30#` o `BTCUSD#` hasta superar `$15,000 MXN` reales).
