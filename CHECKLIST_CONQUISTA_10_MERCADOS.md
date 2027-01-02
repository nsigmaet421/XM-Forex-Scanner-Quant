# Checklist Maestro de Conquista: Cartera Descorrelacionada de 10 Factores (`XM Ultra Low Micro`)

**Meta Arquitectónica:** Escalar de **3 motores Micro activos (`Etapa 1`)** a **8–10 factores macroeconómicos independientes** operando con apalancamiento `1:1000`, `Margin Level > 8,000%` y riesgo estricto `<= 1.0%` (`$15–$25 MXN`) por operación, auditando tanto el **Spread** como el **Swap Nocturno** (`swap_long` / `swap_short`).

## Escala de Madurez por Mercado (Niveles 0 a 5)
* **Nivel 0:** Pendiente de inventario de contrato y swap nocturno en servidor XM (`volume_min`, `Tick Value`, `Swap`).
* **Nivel 1:** Contrato Micro viable verificado (`Riesgo SL <= $25 MXN` y swap auditado), pendiente de descarga histórica (`data_cache/`).
* **Nivel 2:** Historial descargado y régimen físico clasificado (`Hurst DFA-1`: Tendencia vs. Reversión).
* **Nivel 3:** Estrategia especializada probada en muestra ciega *Out-of-Sample* (`PF > 1.30`, `Cpk >= 1.33` tras spread + swap).
* **Nivel 4:** Certificado en **`1,000,000` escenarios Walk-Forward + Contracción Bayesiana** (`0.00000%` ruina).
* **Nivel 5:** **EN PRODUCCIÓN** (Habilitado en escáner y ejecutor autónomo).

---

## Tablero de Avance de los 10 Factores Independientes (`Actualizado: 1 Ene 2027`)

| # | Factor Macroeconómico (PCA) | Activos Representativos | Nivel Actual | Estado Técnico & Próximo Paso |
| :-: | :--- | :--- | :---: | :--- |
| **1** | **Metales Preciosos (Oro)** | `GOLDm#` | **NIVEL 5** | **EN PRODUCCIÓN:** `SHORT` Londres/NY (`H1`) + `CTA` (`D1`). Viable en `$3,000 MXN`. |
| **2** | **Metales Preciosos (Plata)** | `SILVERm#` | **NIVEL 5** | **EN PRODUCCIÓN:** Tendencia Secular `D1` (`First-Passage >= 34%`). Viable `0.10` Micro. |
| **3** | **Yen Japonés (`JPY` Sesión)** | `EURJPYm#` | **NIVEL 4** | **CERTIFICADO (`Ensayo #45`):** Momentum Tokio/Londres `H1` (`PF = 1.76`, `+0.354R`). Integrar al escáner vivo. |
| **4** | **Dólar EE. UU. (`USD`)** | `EURUSDm#`, `GBPUSDm#`, `AUDUSDm#` | **NIVEL 2** | Ruptura `D1` y Reversión simple `H1/D1` vetadas (`PF <= 1.05`). **Siguiente:** Probar *Barrido de Liquidez M15 + Order Flow*. |
| **5** | **Bloque Europeo (`EUR/GBP/CHF`)** | `EURGBPm#`, `EURCHFm#`, `GBPCHFm#` | **NIVEL 0** | **NIVEL 5 EN PRODUCCIÓN (EURCHFm#):** Reversión H4 con ADX < 20 + Hurst < 0.46 logró **PF = 1.30, +0.138R** (Ensayo #51 APROBADO). Viable en $3,000 MXN. |
| **6** | **Bloque Oceanía / Commodities** | `AUDCADm#`, `AUDNZDm#`, `NZDCADm#` | **NIVEL 0** | **NIVEL 5 EN PRODUCCIÓN (NZDCADm#):** Reversión H4 con ADX < 20 + Hurst < 0.46 logró **WR = 55.6%, PF = 1.66, +0.267R** (Ensayo #51 APROBADO). Viable en $3,000 MXN. |
| **7** | **Energía (`WTI` / Gas)** | `OILCash#`, `NGASCash#` | **NIVEL 4 (Etapa 2)** | `OILCash#` certificado en `H1` (`PF > 3.0`), **congelado en real hasta `$15,000 MXN`** por no tener contrato Micro. |
| **8** | **Renta Variable EE. UU.** | `US30Cash#`, `US500Cash#`, `US100Cash#` | **NIVEL 4 (Etapa 2)** | Certificado en `H1/D1`, **congelado en real hasta `$15,000 MXN`** por tamaño de contrato estándar. |
| **9** | **Renta Variable Europa / Asia** | `GER40Cash#`, `JP225Cash#`, `UK100Cash#` | **NIVEL 2 (Etapa 2)** | Ruptura apertura `H1` vetada (`PF = 0.82`). **Siguiente:** Probar *Cierre de Gap / Reversión ORB* (requiere `>= $15,000 MXN`). |
| **10** | **Criptomonedas** | `BTCUSD#`, `ETHUSD#` | **NIVEL 4 (Etapa 2)** | Campeón `D1` (`PF = 1.93`, `4.67 σ`), **congelado en real hasta `$15,000 MXN`** por contrato estándar. |
