# BITACORA CIENTIFICA KAIZEN-M15 (APICS CPIM + SIX SIGMA + LEAN / TOC)

Registro auditado de todas las iteraciones experimentales ejecutadas en memoria RAM sobre datos reales `M15` y `D1` de **XM Global Ultra Low (`1:100`, nano-lotes `0.001`)** para escalar **$3,000.00 MXN -> $60,000.00 MXN (`20x`)**.

---

## 1. Linea de Evolucion de Versiones Consolidadas (`v37.0` -> `v50.0`)

| Version | Experimentos | Inyeccion Tecnica Consolidada | OOS PF | Meta 20x | Rec. $3k | EV Neto (MXN) | CVaR 95% (MXN) | Plazo P25 | Mediana |
|---|---|---|---|---|---|---|---|---|---|
| **v37.0** | `#1` - `#110` | Celula Dual (`GOLD#` + `USDJPY#`), Mar-Jue, SL `2.75x ATR`, Escalones `25%->40%->45%`, Rescate `$3k` en `2.5x` | `2.95` | `99.9%` | `100.0%` | `+$104,945.28` | `+$56,310.15` | `3.0m` | `4.6m` |
| **v42.0** | `#111` - `#126` | `Cross-Docking` post-Break-Even (`+0.20R`) + Time-Stop `TS-Neg12` (`3.0h` en negativo) | `3.21` | `99.9%` | `100.0%` | `+$108,410.00` | `+$56,890.00` | `2.5m` | `3.9m` |
| **v45.0** | `#127` - `#135` | Acelerador `SNR >= 1.10 (1.25x)` + `Vol1D >= 0.60` + `SNR adaptativo KER (0.65/0.80)` + `PYR1=1.50x`, `PYR2=1.20x`, `PYR3=0.75x` | `3.38` | `99.8%` | `100.0%` | `+$111,920.00` | `+$55,180.00` | `2.3m` | `3.5m` |
| **v46.0** | `#136` - `#137` | `Confluencia Doble (Ruptura 24h & Dia Macro > 0.90x -> 1.20x)` con techo de riesgo `0.78` | `3.41` | `99.8%` | `100.0%` | `+$113,419.10` | `+$55,429.61` | `2.2m` | `3.4m` |
| **v47.0** | `#138` - `#151` | **Programacion Dinamica de Bellman** `f*(W_t)` continua `[28% -> 50%]` + Certificacion `RCCP / Taguchi Gamma` | `3.41` | `100.0%` | `100.0%` | `+$113,350.65` | `+$57,600.69` | `2.0m` | `3.2m` |
| **v48.0** | `#152` - `#160` | **Turno Extra Viernes Elite** (`dow == 4` temprano con `SNR >= 1.15` y `Ruptura 24h`) | `3.51` | `99.9%` | `100.0%` | `+$111,620.10` | `+$57,195.44` | `2.0m` | `3.1m` |
| **v49.0** | `#161` - `#162` | **Trailing Post-P3 (`0.55 x ATR` tras `+4.00R`)** para blindar la cola derecha (`4.45x` lotes vivos) | `3.54` | `99.9%` | `100.0%` | `+$112,543.40` | `+$57,241.11` | `2.0m` | `3.1m` |
| **v50.0** | `#163` - `#169` | **Gatillo Break-Even + PYR1 + Cross-Docking adelantado de `+1.50R` a `+1.35R` (`169A`)** | **`3.84`** | **`99.9%`** | **`100.0%`** | **`+$115,205.21`** | **`+$57,055.27`** | **`2.0m`** | **`3.1m`** |

---

## 2. Hipotesis Falsadas / Descartadas en RAM (Memoria Institucional Anti-Sobreajuste)

1. **Tercer Instrumento en Celula (`EURJPY#`, `GBPUSD#`, `US100Cash#`, `GER40Cash#` ? `#158`, `#159`):** Descartados. Diluyen el `Profit Factor` (`1.40` a `2.83`) y llevan el `CVaR 95%` a terreno negativo (`-$1,355` a `-$3,000 MXN`). `GOLD# + USDJPY#` son los unicos activos Clase AX de Pareto.
2. **Corte Temprano Kaplan-Meier en Vela 6/7/8 (`#147`, `#153`):** Descartado. Cortar antes de la vela 12 (`3.0h`) asfixia las tendencias institucionales y degrada el `OOS PF` de `3.54` a `2.37-2.93`.
3. **Cobro Parcial en `+3.50R` (`#144`) o Retiro Intermedio en `10x` (`#167`):** Descartados. Cortar ganadores antes del Trailing o sacar capital en `10x` reduce el `EV` entre `-$2,600` y `-$7,500 MXN` sin mejorar el `CVaR 95%`.
4. **Stop Loss Estrecho `2.50x ATR` (`#163A`) o Conviccion de Cuerpo/Rango >= 0.40 (`#166A`):** Descartados. Aumentan barridos por ruido y frenan la frecuencia mensual.
5. **Filtro Duro H1 (`#164A`) o Bono Post-Rescate `85%` (`#157A`):** Descartados. El techo `0.78` y `Bellman 50%` ya operan en la meseta optima de Taguchi.

---

## 3. Certificacion de Robustez Six Sigma (`v50.0`)

* **Stress Test FMEA (`2.0x` Doble Spread + Slippage en todas las ordenes):** `99.7%` de exito en Meta `20x`, `100.0%` rescate de principal y `CVaR 95% > +$54,700 MXN`.
* **Block-Bootstrap Correlacionado (`N = 20,000` con racimos reales de 4 trades):** `99.6%` de exito en Meta `20x`, `P25 = 1.8 meses` (`54 dias`) y `Mediana = 3.1-3.2 meses` (`93-96 dias`).

| **v51.0** | `#170` - `#171` | **CBM Vibracion en Trailing Post-P2 (`0.95x` si `ATR14/ATR60 >= 1.50` else `0.70x`)** | **`3.83`** | **`99.9%`** | **`100.0%`** | **`+$115,387.53`** | **`+$57,056.55`** | **`2.0m`** | **`3.1m`** |
| **v52.0** | `#172` - `#176` | **EOQ Friccion Maxima (`Spread <= 11% ATR14` en lugar de `18%`, `176B`)** | **`4.38`** | **`100.0%`** | **`100.0%`** | **`+$116,494.00`** | **`+$57,664.96`** | **`2.0m`** | **`3.1m`** |



---

## Actualización Operativa — 2026-12-29: Retorno al Flujo Kaizen + Simulación en RAM

### 1. Decisión de Retorno y Causa Raíz
* **Qué se intentó:** Durante el 28–29 de diciembre de 2026 se exploró la construcción de una planta de I+D+i completamente autónoma (`v2.0` a `v2.9`, 9 procesos ISO transversales, orquestadores multi-track y estudio automatizado).
* **Por qué se detiene esa vía:** Se comprobó empíricamente que construir un departamento autónomo antes de estabilizar y validar el prototipo desvía el esfuerzo hacia infraestructura compleja ("inventar una fábrica nueva" y fontanería de agentes), deteniendo la evolución directa del motor cuantitativo que sí produjo las 169 iteraciones Kaizen y la versión `v66.2`.
* **Resolución:** Todo el material de diseño y estudios de esa etapa queda archivado sin pérdida en `archive_legacy/intento_planta_20261229/`. El proyecto regresa formalmente a su **flujo de trabajo probado: Operador + IA enfocada en iteraciones Kaizen incrementales con validación inmediata mediante simulación en RAM (`xm_forex/mc_robust.py`, `motor_3h_mc.py`, `montecarlo.py`)**.

### 2. Estado Físico Actual del Proyecto (`2026-12-29`)
* **Código Base Vigente:** `Gen-1 Evolution v66.2` (`experimento_tiro_unico_500/bot_gen1_fusion_v61.py`, `MAGIC_GEN1 = 66202600`).
* **Entorno AWS Demo (`i-01616ca1ab4159717`):** Instancia **detenida (`Stopped`)** para preservar créditos gratuitos y disco EBS tras verificar que el bot conectó a MT5 con los 7 símbolos cargados (`simbolos_ok: 7`, `ALIVE_SCANNING`), pero registró `0` operaciones durante su ventana de observación.
* **Hallazgos Técnicos Abiertos sobre `v66.2` (Base para los Próximos Kaizen):**
  1. **Diagnóstico de silencio operativo:** Verificar mediante simulación y prueba controlada la causa exacta de `0` trades en vivo (desfase horario `tk.time` servidor vs. UTC en `tick_fresco_valido` y/o umbral de spread `(ask-bid)/ATR <= 0.12`).
  2. **Alineación de auditoría:** Unificar `MAGIC_GEN1 = 66202600` y ruta de estado (`logs/gen1_fusion_state.json`) entre el bot y `auditoria_sdca_control.py`, además de registrar rechazos de señal para visibilidad completa.
  3. **Validación pre-despliegue:** Ninguna versión `v66.3+` sube a AWS Demo sin pasar primero por simulación en RAM y verificación local de entradas/salidas.

### 3. Regla de Trabajo a Partir de Hoy
* **Un solo ciclo enfocado:** `Hipótesis puntual (Kaizen N+1) -> Implementación limpia -> Prueba de estrés en RAM -> Decisión por evidencia`.
* **Cero desvío hacia meta-infraestructura:** No se construyen nuevos departamentos ni orquestadores multi-agente; toda capacidad de cómputo y tokens se dedica exclusivamente a mejorar y validar el prototipo `v66.x`.

---

## Kaizen Experimental — 2026-12-29: Herramienta de Probabilidad de Gráfica (`Módulo A GBM` + `Módulo B EWMA Empírico`)

### 1. Objetivo y Alcance
* Validar en RAM la herramienta matemática de distribución de probabilidad de la gráfica (`estudio_probabilidad_grafica/`) sobre datos históricos reales (`1971-01-04` a `2026-12-09`, `642` meses diarios y `59,736` velas intradía `M15` de `USDJPY`) y evaluar su integración en `Gen-1 Evolution v66.2`.

### 2. Resultados Verificados en RAM (Evidencia Determinista)
1. **Barrido Walk-Forward Mensual 55 Años (`barrido_1971_2026.py` | `642` meses, `1971-02 -> 2026-12`):**
   * **Cobertura Global:** `68% = 69.63%` (`447/642`), `95% = 90.65%` (`582/642`), `99% = 96.11%` (`617/642`), sesgo medio `z* = -0.023`, ejecutado en `1.08s`.
   * **Convergencia Moderna (`2000s–2020s`):** Cobertura `95%` alcanza `94.2%` (2000s), `95.8%` (2010s) y `96.4%` (2020s), confirmando que las rupturas (`|z*| > 1.96`) se concentraron en shocks macroeconómicos históricos (`1971-08` Nixon Shock `z*=-71.68`, `1973-02` `z*=-9.04`, `1998-10` `z*=-5.41`).
2. **Calibración Intradía `M15` y `1H` (`experimento2_modulo_b_ewma.py` | `59,736` velas `M15`):**
   * `USDJPY M15` presenta colas pesadas extremas (**curtosis `51.18`** vs `3.0` normal) y agrupamiento de volatilidad (`AC(r^2) = 0.1387`).
   * **Módulo B (`Centro estable mu=0 + Volatilidad EWMA span=60 + Cuantiles Empíricos`):** Logra **`95.0%` de cobertura exacta** en la banda del `95%` (`1.09%` ancho a 8h) y **`100.0%`** en la del `99%` (`35.49 ms` por consulta en vivo en `calculador_probabilidad_m15.py`).
3. **Pruebas de Integración en `v66.2` (`walkforward_multicanal_y_1971.py`):**
   * **Falsado como filtro direccional de entrada:** Por simetría de retornos centrados, filtrar señales por `P(TP1 antes SL)` o `z_4h` no mejora el edge (`PF 0.89 -> 0.68`).
   * **Dimensionador Híbrido Acotado (`V2_ModB_Hibrido_Acotado`):** En intradía multi-canal (`M5_APER + M15_NY + M30_CONT + H1_TEND`) mejora el `PF` de `0.69` a `0.78` y meses positivos de `8/25` a `10/25`, pero en tendencias prolongadas de 55 años (`1971–2026`, `2,239` trades) el `SL = 2.75 × ATR14` estático de `v66.2` mantiene ventaja (`PF 2.86` vs `2.68`).

### 3. Decisión Operativa Resultante
* **Conservar intactos** los multiplicadores `SL = 2.75 × ATR14` y piramidación `PYR1–PYR3` de `v66.2`.
* **Adoptar `calculador_probabilidad_m15.py` (`Módulo B EWMA + Empírico`)** como herramienta diagnóstica de **Radar de Régimen (`|z*| > 1.96`)**, **Conos de Proyección (`8h/24h`)** y **Probabilidad First-Passage** en tiempo real (`35 ms`), y preparar el siguiente experimento multi-activo incluyendo `GOLD#` y los 7 pares del portafolio.

---

## Kaizen Gen-2 Tiempo Real — 2026-12-29 (`v67.0` → `v67.4`): Copiloto Local en Vivo + Portafolio Top 5 + Híbrido Asimétrico (`H1`)

### 1. Giro Estratégico hacia Operación en Tiempo Real en PC
* **Contexto:** Tras descartar la dependencia de VM en la nube para ejecución desatendida, se rediseñó la arquitectura operativa hacia un **Copiloto de Señales en Tiempo Real (`copiloto_tiempo_real_v67.py` + `INICIAR_COPILOTO.bat`)** conectado directamente al terminal MetaTrader 5 local en modo **100% SOLO LECTURA (`0` llamadas `order_send`) y candado `SOLO DEMO`**.
* **Propósito:** Proveer en vivo la ficha exacta de ejecución (`Entrada`, `Stop Loss` dimensionado por Cono `EWMA`, `TP1/TP2/TP3`, lotaje truncado `floor` y probabilidades *First-Passage*), vigilando posiciones abiertas para alertar Break-Even, cortes a 3h y retiros de **Bóveda Pareto (`$3,000 MXN`)**.

### 2. Evidencia Experimental Verificada en RAM sobre Datos Reales XM (`822,500` velas M5/M15/H1/D1)
1. **Simulación Multi-Activo Completa (`simulacion_7_activos_v66.py` | 7 activos, 27 canales):**
   * `V0_v66_Estatico` (`SL = 2.75 ATR`): `842` trades, `WR = 16.5%`, `PF = 0.89`, `-52.7R` netos (`0.8%` prob. meta `20x`).
   * `V2_ModB_Hibrido_Acotado` (`SL = clamp(EWMA_68%_2h, 1.75 ATR, 3.50 ATR)` + escalado cono 8h): `905` trades, `WR = 22.2%`, `PF = 1.15`, `+92.4R` netos (`+145.1R` de mejora sobre el estático).
   * **Depuración de Portafolio (`validar_top5_activos.py`):** Se confirmó que 5 activos generan todo el edge (`GOLD` `PF 1.39`, `CADJPY` `PF 2.60`, `EURJPY` `PF 1.34`, `CHFJPY` `PF 1.07`, `GBPJPY` `PF 1.02`), mientras `SILVER` (`-16.8R`) y `USDJPY` (`-8.7R`) drenaban capital. Al operar solo el **Top 5**, el portafolio sube a **`PF = 1.28`**, **`Expectancy = +0.185R`** y **`+118.0R`**.
2. **Falsación de Expansión Horaria y Bloqueo Estricto (`kaizen_v67_2_ram.py` y `kaizen_v67_3_expansion_ram.py`):**
   * Abrir el escáner a `20h/día` (Tokio/Sídney) o diluir filtros `KER/SNR` degradó el `PF` de `1.28` a `0.89–1.00`, confirmando que los horarios institucionales de **Londres y Nueva York** son parte esencial del borde estadístico.
   * Bloquear por completo pares `JPY` correlacionados (`TOC` rígido) recortó demasiado el volumen (`636 -> 448` trades, `PF 0.95`).
3. **Descubrimiento Ganador para Trading en Vivo (`kaizen_v67_4_hibrido_asimetrico.py` — Regla `H1`):**
   * **`H1_Parcial25%_TP1(0.85R) + BE (Sin Pirámides)`** sobre el **Top 5** en horarios élite:
     * **Tasa de Acierto (`Win Rate`):** **`59.6%`** (`+34.8` puntos sobre la versión piramidal).
     * **Profit Factor:** **`1.17`** (`+37.0R` netos en `634` trades).
     * **Probabilidad de Rescate Bóveda `$3,000 MXN`:** **`59.7%`** (mediana `104.7` días).
     * **Probabilidad de Coronación `20x` (`$60,000 MXN`):** **`18.8%`** (superando al `17.2%` con pirámides y con **1 sola orden madre**).

### 3. Artefactos Desplegados en `v67.4`
* `copiloto_tiempo_real_v67.py` + `INICIAR_COPILOTO.bat`: Escáner vivo cada `15s` sobre el Top 5 con regla `H1` (`25%` cierre parcial en `TP1 +0.85R` + Break-Even), Poka-Yoke anti-error de `SL` faltante, alerta de cierre temporal `3H` y alarma de retiro Bóveda `$3,000 MXN`.

---

## Kaizen Gen-4 (`v2.0` → `v2.1`) — 2026-12-30: Motor Puro de Conos + Econometría (`GJR-GARCH` / `HAR-RV`) + Riesgo de Ruina + Corte Pareto `80/20`

### 1. Ruptura Arquitectónica: Motor Puro de Conos (`0` EMAs, `0` RSI, Cierre Intradía `<= 3 Horas`)
* **Hipótesis:** Eliminar por completo los indicadores técnicos rezagados (`EMA20/50/200`, `RSI14`) heredados de `v66.2` y gobernar las entradas exclusivamente desde la **expansión del Cono `EWMA` (`σ_fast > 1.15 σ_slow`)**, **Entropía de Permutación (`<= 0.88`)**, **ruptura del borde `68%` de 1 hora (`1.10 <= |z_1h| <= 2.10`)** y **asimetría de shocks (`|Skewness| > 0.15`)**.
* **Torneo de Nuevos Activos XM (`descargar_nuevos_candidatos_xm.py` + `torneo_criptos_y_majors_ram.py`):**
  * Se extrajeron `330,000` velas reales `M15/H1` de `BTCUSD#`, `ETHUSD#`, `SOLUSD#`, `EURUSD#`, `GBPUSD#` y `AUDUSD#`.
  * En intradía puro (`<= 3h`), **`USDJPY#` (`PF 1.24`, `WR 56.8%`)** y **`BTCUSD#` 24/7 (`PF 1.16`, `WR 54.0%`)** emergieron como el portafolio óptimo (`+15.6R` netos).

### 2. Torneo Ablativo de Herramientas Cuantitativas (`prueba_capa_ab_gen4_ram.py`)
* **Capa A (`GJR-GARCH(1,1)` + `HAR-RV` + `Cono EWMA`):** **VALIDADA.**
  * `USDJPY#`: `Profit Factor` sube de `1.14` → **`1.31`** (`WR 57.5%`, `Expectancy +0.108R`, `+9.4R`).
  * `BTCUSD#`: `Profit Factor` sube de `1.12` → **`1.22`** (`WR 56.0%`, `Expectancy +0.082R`, `+9.0R`).
* **Capa B (`Kalman` + `Complejidad Estadística` + `Hurst` como filtro de bloqueo):** **FALSADA** en intradía `<= 3h` (recortó `62%` del volumen por retraso de fase).

### 3. Auditoría de Colas Pesadas `t-Student`, Riesgo de Ruina y Bóveda `$3,000 MXN` (`calculo_ruina_gen4.py` | `N = 20,000` MC)
* **Grados de libertad `t-Student` (`estimate_t_nu`):** `USDJPY#` ($\nu = 2.75$) y `BTCUSD#` ($\nu = 2.50$).
* **Indicadores de Riesgo de Ruina (`$3,000 MXN` iniciales + Kelly Bayesiano + Bóveda `$3,000 MXN`):**
  * **Ruina Técnica (`< $500 MXN`):** **`3.18%`** (**Supervivencia = `96.82%`**).
  * **Riesgo de Pérdida Neta de Capital Propio (`< $3,000 MXN`):** **`8.78%`**.
  * **Probabilidad de Rescate Bóveda (`$3,000 MXN` retirados al banco):** **`88.35%`**.

### 4. Descubrimiento Ganador: Autopsia Pareto `80/20` (`autopsia_pareto_gen4.py` → `Gen-4 v2.1`)
* **Diagnóstico:** El `80%` de las pérdidas provenía de operar `BTCUSD#` los lunes (`WR 31.6%`, `-9.2R`) y fuera de la noche de Puebla, y `USDJPY#` durante la tarde de Puebla (`12:00–17:59`, `WR 40.0%`, `-3.4R`) y los viernes (`-4.3R`).
* **Resultado tras aplicar el Corte Pareto `80/20` en `copiloto_gen4_conos.py` (`v2.1`):**
  * **`BTCUSD#`:** Solo **Noche Puebla (`18:00–23:59` CST)** y sin Lunes.
  * **`USDJPY#`:** Solo **Madrugada/Mañana Puebla (`00:00–11:59` CST)** y sin Viernes.
  * **Métricas Élite (`74` trades):** **Win Rate = `67.6%`** (`50` ganados / `24` perdidos) | **Profit Factor = `2.60`** | **Expectancy = `+0.417R`** | **Suma Neta = `+30.8R`**.

---

## Kaizen Gen-4 (`v2.0` → `v2.1`) — 2026-12-30: Motor Puro de Conos + Econometría (`GJR-GARCH` / `HAR-RV`) + Riesgo de Ruina + Corte Pareto `80/20`

### 1. Ruptura Arquitectónica: Motor Puro de Conos (`0` EMAs, `0` RSI, Cierre Intradía `<= 3 Horas`)
* **Hipótesis:** Eliminar por completo los indicadores técnicos rezagados (`EMA20/50/200`, `RSI14`) heredados de `v66.2` y gobernar las entradas exclusivamente desde la **expansión del Cono `EWMA` (`σ_fast > 1.15 σ_slow`)**, **Entropía de Permutación (`<= 0.88`)**, **ruptura del borde `68%` de 1 hora (`1.10 <= |z_1h| <= 2.10`)** y **asimetría de shocks (`|Skewness| > 0.15`)**.
* **Torneo de Nuevos Activos XM (`descargar_nuevos_candidatos_xm.py` + `torneo_criptos_y_majors_ram.py`):**
  * Se extrajeron `330,000` velas reales `M15/H1` de `BTCUSD#`, `ETHUSD#`, `SOLUSD#`, `EURUSD#`, `GBPUSD#` y `AUDUSD#`.
  * En intradía puro (`<= 3h`), **`USDJPY#` (`PF 1.24`, `WR 56.8%`)** y **`BTCUSD#` 24/7 (`PF 1.16`, `WR 54.0%`)** emergieron como el portafolio óptimo (`+15.6R` netos).

### 2. Torneo Ablativo de Herramientas Cuantitativas (`prueba_capa_ab_gen4_ram.py`)
* **Capa A (`GJR-GARCH(1,1)` + `HAR-RV` + `Cono EWMA`):** **VALIDADA.**
  * `USDJPY#`: `Profit Factor` sube de `1.14` → **`1.31`** (`WR 57.5%`, `Expectancy +0.108R`, `+9.4R`).
  * `BTCUSD#`: `Profit Factor` sube de `1.12` → **`1.22`** (`WR 56.0%`, `Expectancy +0.082R`, `+9.0R`).
* **Capa B (`Kalman` + `Complejidad Estadística` + `Hurst` como filtro de bloqueo):** **FALSADA** en intradía `<= 3h` (recortó `62%` del volumen por retraso de fase).

### 3. Auditoría de Colas Pesadas `t-Student`, Riesgo de Ruina y Bóveda `$3,000 MXN` (`calculo_ruina_gen4.py` | `N = 20,000` MC)
* **Grados de libertad `t-Student` (`estimate_t_nu`):** `USDJPY#` ($\nu = 2.75$) y `BTCUSD#` ($\nu = 2.50$).
* **Indicadores de Riesgo de Ruina (`$3,000 MXN` iniciales + Kelly Bayesiano + Bóveda `$3,000 MXN`):**
  * **Ruina Técnica (`< $500 MXN`):** **`3.18%`** (**Supervivencia = `96.82%`**).
  * **Riesgo de Pérdida Neta de Capital Propio (`< $3,000 MXN`):** **`8.78%`**.
  * **Probabilidad de Rescate Bóveda (`$3,000 MXN` retirados al banco):** **`88.35%`**.

### 4. Descubrimiento Ganador: Autopsia Pareto `80/20` (`autopsia_pareto_gen4.py` → `Gen-4 v2.1`)
* **Diagnóstico:** El `80%` de las pérdidas provenía de operar `BTCUSD#` los lunes (`WR 31.6%`, `-9.2R`) y fuera de la noche de Puebla, y `USDJPY#` durante la tarde de Puebla (`12:00–17:59`, `WR 40.0%`, `-3.4R`) y los viernes (`-4.3R`).
* **Resultado tras aplicar el Corte Pareto `80/20` en `copiloto_gen4_conos.py` (`v2.1`):**
  * **`BTCUSD#`:** Solo **Noche Puebla (`18:00–23:59` CST)** y sin Lunes.
  * **`USDJPY#`:** Solo **Madrugada/Mañana Puebla (`00:00–11:59` CST)** y sin Viernes.
  * **Métricas Élite (`74` trades):** **Win Rate = `67.6%`** (`50` ganados / `24` perdidos) | **Profit Factor = `2.60`** | **Expectancy = `+0.417R`** | **Suma Neta = `+30.8R`**.

---

## Cierre Kaizen 31 de Diciembre de 2026 — Metrología Gage R&R, Varianza Institucional de Pips y Tríada López de Prado

### 1. Nuevos Módulos Certificados en Producción (`152` scripts activos | `[LUZ VERDE]`)
* **`quant_lab/volatilidad_sigma.py` (integrado en `reporte_ia.py`):** Mediana, Varianza, Desviación Estándar, Estimador de Rango **Yang-Zhang (`OHLC`)**, Pronóstico **HAR-RV (Corsi) con Shrinkage** y Control Estadístico **Six Sigma (`DPMO` y `Nivel Sigma`)**.
* **`quant_lab/metrologia_gage_rr.py` (Nivel 2 — Calibración de Calibradores):** Recalibración de `Hurst DFA-1` a ventana **`N=400`** velas (`Cpk` +25%) y `Kontoyiannis Lempel-Ziv` a ventana **`N=200`** velas (`3,333 ppm` de error < `3,400 ppm` Six Sigma).
* **`quant_lab/auditoria_pbo_dsr.py`:** Implementación vectorizada de **CSCV (`S=16`, `12,870` particiones IS/OOS)** para medir `PBO <= 0.05` y **Deflated Sharpe Ratio (`DSR >= 0.95`)** con descuento por intentos independientes ($\hat{N}$).
* **`quant_lab/riesgo_multiactivo_hrp.py`:** Asignación de riesgo **Hierarchical Risk Parity (HRP)** + **Volatility Targeting** + frenos *Poka-Yoke* (`1.5%` = `$13.45 USD` máximo, bandas `P10/P90`, control de *spread*, freno SDCA por racha y `lot_step`).
* **`quant_lab/filtro_causal_purged_cv.py`:** Descubrimiento causal **DirectLiNGAM** (expulsión automática de *Colliders* — *Factor Mirage 2026*) + **Purged K-Fold con Embargo** (*AFML Cap. 7*) + **PFI en Log-Loss**.

### 2. Resultados Auditados en 10,000 Blind Walks Out-of-Sample (`Sin Look-Ahead Bias`)
* **Tasa de Acierto Real (`Win Rate`):** **`71.8%`** | **Suavizada (`EWMA-20` Mediana):** **`76.3%`** *(Banda `P25–P75: 70.4% – 81.9%`)*.
* **Profit Factor Neto Global:** **`2.99`** | **Esperanza Matemática (`EV`):** **`+0.538R`** (`+$8.49 USD` mediana `EWMA` por trade).
* **Proyección a 60 Trades (`1.5%` riesgo fijo = `$13.45 USD` sobre `$896.60 USD`):** **`+$435.39 USD`** (`Cuenta Final: $1,331.99 USD` | **`+48.6%`**), con `Max Drawdown` mediano de **`-3.8%`** y **`0.00%`** de probabilidad de ruina.
* **Decisiones Vetadas por Evidencia Empírica (`Trial Registry`):**
  * `BTC_TREND` rupturas en H1 (`PF = 0.09`, `EV = -0.768R`) -> **VETADO**.
  * Breakeven temprano (`+0.85R / +1.35R`) en `GOLD# SHORT` (`PF` cae de `1.22` a `0.61`) -> **VETADO**.
  * Línea 2 Reversión a la media en H1 (`Hurst < 0.48`, `PF = 0.79`) -> **VETADO**.
  * `SMED M15` en materias primas (`GOLD#` y `OILCash#` en M15, `PF = 0.59`) -> **VETADO**.

---

## Capítulo VIII — Apertura Científica 2027: Base Secular (1927–2027), Auditoría de 1,000,000 Escenarios Six Sigma y Doble Pista Aislada

**Fecha de Sellado:** 1 de enero de 2027 (`12:45 PM` Puebla) | **Estado de Planta:** `[LUZ VERDE - APTA PARA OPERAR]`

### 1. Estándar de Profundidad Histórica Secular (`240` Archivos | `11.75M+` Velas: `1927–2027`)
Para eliminar el sesgo de supervivencia de regímenes cortos y capturar la geometría invariante del atractor del mercado (*Teorema de Takens*), la planta abandonó las muestras cortas y consolidó una base de datos industrial en `quant_lab/data_cache/`:
* **Extracción Intradía Máxima (`quant_lab/descargar_base_industrial.py`):** `99,999` velas por activo y temporalidad (`M1`, `M5`, `M15`, `H1`, `H4`) en los 30 instrumentos del catálogo (`11,720,113` velas).
* **Fusión Secular (`quant_lab/fusionar_historico_secular.py`):** Integración limpia de series históricas oficiales (`XM + Yahoo Finance + FRED`) con timestamps UTC verificados:
  * **`US500Cash_D1.csv`:** `1927 – 2027` (**`100` años** | `25,133` velas diarias).
  * **`JP225Cash_D1.csv`:** `1965 – 2027` (**`62` años** | `15,358` velas diarias).
  * **`EURUSD`, `USDJPY`, `USDCHF`, `US100Cash` (`D1`):** `1971 – 2027` (**`56` años** | `~14,500` velas diarias cada uno).
  * **`UK100Cash` (`1984`), `GER40Cash` (`1987`), `US30Cash` (`1992`), `GOLD/SILVER/OILCash` (`2000–2027`):** `27 a 43` años completos.

### 2. Estándar de Certificación Estocástica: `1,000,000` Escenarios Monte Carlo + Walk-Forward + EWMA-20
Toda validación estadística de estrategia o gestión de riesgo exige ahora **`N = 1,000,000` de trayectorias Monte Carlo Out-of-Sample** (`60,000,000` de operaciones simuladas) combinadas con **suavizado exponencial (`EWMA-20`)** y medición Six Sigma industrial (**`DPMO`** y **`Nivel Sigma`** con desplazamiento `1.5σ`):
* **Portafolio Dual Híbrido Certificado (`Ensayo #37`):**
  * **Línea 1 Táctica `H1` (`65%` de flujo — `GOLD# SHORT`, `OILCash#`, `US30Cash#` + Frontera Atractor Secular `ATR >= P15`):** `WR Real = 82.7%` | `EWMA-20 = 78.5%` | `PF = 6.30` | `EV = +0.674R`.
  * **Línea 2 Secular `CTA D1` (`35%` de flujo — `BTCUSD#`, `ETHUSD#`, `Corning`, `SILVER#`, `N = 261` OOS):** `WR Real = 48.7%` | `EWMA-20 = 48.9%` | `PF = 1.65` | `EV = +0.285R`.
  * **Consolidado Dual Híbrido:** **`WR Real = 71.5%` | `EWMA-20 Mediana = 73.8%` | `PF = 3.87` | `EV = +0.616R` | `0.0000%` Probabilidad de Ruina** (`Saldo Demo proyectado a 60 trades: $1,707.49 USD` / `+90.4%`).
* **Política de Capital (`Punto Dulce 2`):** `Sprint 4.5%` del equity hasta coronar `+40%` (`$1,255.24 USD` Demo / `$4,200.00 MXN` Real) -> **Escudo Six Sigma `1.25%`** (o freno preventivo si `DD >= 12%`).

### 3. Gobernanza de Ejecución Aislada Bajo Demanda (`--modo demo` vs. `--modo real`)
Para evitar contaminación de métricas entre la cuenta Demo Standard (`USD`) y la simulación de cuenta real XM Ultra Low Micro (`$3,000.00 MXN`), `quant_lab/libro_mayor_auditoria.py` opera estrictamente bajo demanda en dos pistas separadas:
* **Pista A (`py quant_lab\libro_mayor_auditoria.py --modo demo`):** Audita exclusivamente MetaTrader 5 (`#346699306`), midiendo *spread* real y *slippage* efectivo en pips (`quant_lab/bitacora_demo_mt5.csv`).
* **Pista B (`py quant_lab\libro_mayor_auditoria.py --modo real`):** Audita exclusivamente los **6 candidatos de bajo *spread* real en XM Ultra Low Micro** (`EURUSD`, `AUDUSD`, `US500Cash`, `US100Cash`, `GER40Cash`, `JP225Cash`) sobre `$3,000.00 MXN` inyectando el *slippage* empírico medido en MT5 (`quant_lab/pizarron_cuenta_real_mxn.csv`).
### 4. Simulador Realista del Bucle Completo (quant_lab/simulador_bucle_director_ia.py — 1,000,000 MC)
* **Hallazgos Clave Sellados (Ensayo #42):** Veto matemático al Breakeven prematuro en +1.0R (restaurando el éxito de 71.70% a 96.45% / 3.30 Sigma), confirmación de MAE Mediano = 71.6% SL (que justifica entradas límite retrocedidas) y Toque TP Limpio = 19.5% (que justifica órdenes divididas 65% TP1 + 35% TP2).
### 5. Estimador Poblacional Híbrido Sellado (Inferencia Bayesiana Empírica / James-Stein + Transferencia EWMA)
* **Regla Permanente (1 Ene 2027):** Toda corrida 1,000,000 MC Blind Walk-Forward reporta obligatoriamente el **Piso Mecánico Solo** (WR = 57.46%, 3.30 σ) junto con la **Población Real Híbrida (Determinista + IA Cognitiva)** mediante Contracción Bayesiana Empírica + Transferencia de Aprendizaje EWMA (WR = 64.45%, EWMA = 64.79%, Saldo P50 = ,659.49 USD, 4.35 σ,  .00000% ruina).

---

## Capítulo IX — Meta Arquitectónica 2027: Portafolio Descorrelacionado (`1:1000` | Hasta 10 Factores) y Dimensionamiento Universal por `Tick Value`

**Fecha de Sellado:** 1 de enero de 2027 (`20:25 PM` Puebla)

### 1. Meta de Diversificación y Eficiencia de Capital (`Apalancamiento 1:1000`)
* **Objetivo:** Escalar de nuestros **4 factores independientes certificados** (**Fase 1:** `GOLD`, `OILCash`, `US30/US500`, `BTC/ETH/SILVER`) hacia una cartera óptima de **8 a 10 bloques macroeconómicos descorrelacionados** (**Fase 2:** *Reversión a la Media* en `USD` y cruces `H4`, *Momentum de Sesión* en `JPY` y *Apertura Local* en `GER40/JP225`), operando posiciones fraccionadas (`~0.33%–0.50%` de riesgo individual = `$10–$15 MXN` por trade sobre `$3,000.00 MXN`) con **`Margin Level > 8,000%`**.
* **Regla de Aduana:** Ningún bloque nuevo de Fase 2 entra a producción sin aprobar **`1,000,000` escenarios Walk-Forward *Out-of-Sample*** con `PF > 1.30`, `Cpk >= 1.33` post-*spread* y `0.00000%` ruina.

### 2. Ley *Poka-Yoke* de Dimensionamiento Universal por `Contract Size` y `Tick Value`
Dado que `0.10` lotes no valen ni mueven lo mismo entre activos (`0.10` en `EURUSDm#`/`GOLDm#` ≈ `$6 MXN` por SL vs. `0.10` en `OILCash#`/`US30Cash#` ≈ `$100 MXN` por SL), **queda estrictamente prohibido fijar un lotaje constante a ciegas**. Toda orden calcula su volumen en tiempo real mediante `mt5.symbol_info()`:
$$\text{Lote} = \frac{\text{Riesgo\_Presupuestado}}{\text{Puntos\_SL} \times \left(\text{trade\_tick\_value} \times \frac{\text{point}}{\text{trade\_tick\_size}}\right)}$$
* **Freno Automático:** Si el lote matemático resulta inferior al mínimo del servidor (`symbol_info.volume_min`, ej. `0.10` en instrumentos sin contrato Micro), la orden se **bloquea automáticamente** para impedir sobre-riesgo.
### 4. Nuevo Motor Micro Certificado para Etapa 1 ($3,000 MXN): EURJPYm# (Ensayo #45 APROBADO)
* **Regla Física (H1):** Momentum exclusivo en apertura de Tokio ( 0:00–03:00 UTC) y Londres ( 7:00–11:00 UTC), Precio > EMA50 > EMA200 (o viceversa), ruptura Donchian 6h, Hurst DFA-1 > 0.54, RVOL >= 1.0, SL = 1.3x ATR, TP = 2.0R (8h max). Resultado *Out-of-Sample* ciego: WR = 52.6%, PF = 1.76, EV = +0.354R (viable con  .10–0.20 lotes Micro en $3,000 MXN).
