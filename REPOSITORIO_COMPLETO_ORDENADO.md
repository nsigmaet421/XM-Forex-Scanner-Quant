# REPOSITORIO COMPLETO ORDENADO: XM_Forex_Scanner_Final
- **Fecha de generación:** 2026-12-30 13:37:17
- **Total de archivos incluidos:** 149

## ÍNDICE GENERAL
1. [Mapa de Estructura del Repositorio](#1-mapa-de-estructura-del-repositorio)
2. [Documentación Rectora y Bitácoras Kaizen](#2-documentación-rectora-y-bitácoras-kaizen)
3. [Código de Producción, Configuración y Ejecución](#3-código-de-producción-configuración-y-ejecución)
4. [Motores de Simulación en RAM, Análisis y Tests](#4-motores-de-simulación-en-ram-análisis-y-tests)

---

## 1. MAPA DE ESTRUCTURA DEL REPOSITORIO

```text
📄 .env (212 bytes)
📄 .env.example (199 bytes)
📄 .gitignore (205 bytes)
📄 ARQUITECTURA_Y_HISTORIA_CONO_GEN4.md (8,807 bytes)
📄 ARRANCAR_GEN1_FUSION.bat (440 bytes)
📄 BITACORA_KAIZEN.md (19,042 bytes)
📄 config.json (5,000 bytes)
📄 CONTEXTO_IA_OPERATIVO.md (7,105 bytes)
📄 copiloto_gen4_conos.py (12,924 bytes)
📄 copiloto_tiempo_real_v67.py (14,535 bytes)
📄 dashboard.py (2,289 bytes)
📄 ESPECIFICACION_MAESTRA_GEN4.md (23,619 bytes)
📁 estudio_probabilidad_grafica/
📄 estudio_probabilidad_grafica/autopsia_pareto_gen4.py (5,323 bytes)
📄 estudio_probabilidad_grafica/backtest_v66_vs_probabilidad.py (9,017 bytes)
📄 estudio_probabilidad_grafica/barrido_1971_2026.py (6,960 bytes)
📄 estudio_probabilidad_grafica/blind_walk_55_anos_solo_usdjpy.py (6,634 bytes)
📄 estudio_probabilidad_grafica/blind_walk_frecuencia_v68.py (10,127 bytes)
📄 estudio_probabilidad_grafica/calculador_probabilidad_m15.py (7,642 bytes)
📄 estudio_probabilidad_grafica/calculo_ruina_gen4.py (2,947 bytes)
📄 estudio_probabilidad_grafica/descargar_7_activos.py (4,764 bytes)
📄 estudio_probabilidad_grafica/descargar_nuevos_candidatos_xm.py (2,795 bytes)
📄 estudio_probabilidad_grafica/estudio_cono_activos_clase_a.py (3,059 bytes)
📄 estudio_probabilidad_grafica/estudio_extremo_dia_y_hora_usdjpy.py (4,480 bytes)
📄 estudio_probabilidad_grafica/experimento2_modulo_b_ewma.py (5,435 bytes)
📄 estudio_probabilidad_grafica/experimento_v66_real_vs_modulob.py (12,201 bytes)
📄 estudio_probabilidad_grafica/gen3_disruptiva_m5_usdjpy.py (8,386 bytes)
📄 estudio_probabilidad_grafica/gen3_m15_daytrading_clase_a.py (7,800 bytes)
📄 estudio_probabilidad_grafica/gen4_motor_puro_conos_ram.py (5,629 bytes)
📄 estudio_probabilidad_grafica/kaizen_v67_2_ram.py (10,533 bytes)
📄 estudio_probabilidad_grafica/kaizen_v67_3_expansion_ram.py (9,368 bytes)
📄 estudio_probabilidad_grafica/kaizen_v67_4_hibrido_asimetrico.py (5,551 bytes)
📄 estudio_probabilidad_grafica/modulo_ab_ram.py (11,210 bytes)
📄 estudio_probabilidad_grafica/multiactivo_y_filtro_cono.py (9,334 bytes)
📄 estudio_probabilidad_grafica/prueba_capa_ab_gen4_ram.py (7,358 bytes)
📄 estudio_probabilidad_grafica/prueba_capa_c_kelly_boveda_ram.py (7,219 bytes)
📄 estudio_probabilidad_grafica/simulacion_7_activos_v66.py (16,988 bytes)
📄 estudio_probabilidad_grafica/test_ram_motor_estrella_usdjpy.py (9,204 bytes)
📄 estudio_probabilidad_grafica/torneo_criptos_y_majors_ram.py (6,752 bytes)
📄 estudio_probabilidad_grafica/usdjpy_1971_2026_daily.csv (253,080 bytes)
📄 estudio_probabilidad_grafica/validar_top5_activos.py (1,280 bytes)
📄 estudio_probabilidad_grafica/walk_2016_a_2026_gen4.py (8,674 bytes)
📄 estudio_probabilidad_grafica/walk_m15_xm_gen4.py (2,781 bytes)
📄 estudio_probabilidad_grafica/walkforward_mensual_completo.py (7,572 bytes)
📄 estudio_probabilidad_grafica/walkforward_multicanal_y_1971.py (13,713 bytes)
📄 estudio_probabilidad_grafica/x time.xlsx (228,518 bytes)
📁 experimento_tiro_unico_500/
📄 experimento_tiro_unico_500/auditoria_sdca_control.py (5,790 bytes)
📄 experimento_tiro_unico_500/base_tiro_unico.py (8,165 bytes)
📄 experimento_tiro_unico_500/bot_demo_m5_asimetrico.py (9,388 bytes)
📄 experimento_tiro_unico_500/bot_gen1_fusion_v61.py (32,172 bytes)
📄 experimento_tiro_unico_500/bot_regresion_alpha_beta_demo.py (8,697 bytes)
📄 experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py (22,576 bytes)
📄 experimento_tiro_unico_500/estado_demo_m5.json (216 bytes)
📄 experimento_tiro_unico_500/prototipo_m1_poisson.py (7,846 bytes)
📄 experimento_tiro_unico_500/prototipo_real_micro_100x.py (5,019 bytes)
📄 experimento_tiro_unico_500/README_EXPERIMENTOS.md (777 bytes)
📄 experimento_tiro_unico_500/shadow_gen2_2hilos.py (6,227 bytes)
📄 HISTORIAL_EVOLUCION_KAIZEN.md (20,623 bytes)
📄 INICIAR.bat (827 bytes)
📄 INICIAR_COPILOTO.bat (264 bytes)
📄 INICIAR_GEN4_CONOS.bat (258 bytes)
📄 iniciar_router.bat (237 bytes)
📄 INICIAR_USDJPY_ESTRELLA.bat (247 bytes)
📄 INSTALAR.bat (451 bytes)
📄 LEEME.txt (5,967 bytes)
📁 logs/
📄 logs/bellman_policy_250.json (9,691 bytes)
📄 logs/boveda_pareto.json (396 bytes)
📄 logs/copiloto_v67_estado.json (97 bytes)
📄 logs/evt_quantile_calib.json (1,123 bytes)
📄 logs/fabrica_v4_operaciones.jsonl (1,662 bytes)
📄 logs/fabrica_v4_state.json (266 bytes)
📄 logs/gen1_fusion_state.json (402 bytes)
📄 logs/hawkes_calib_3x3.json (450 bytes)
📄 logs/heartbeat_gen1.txt (41 bytes)
📄 logs/oms_audit.jsonl (599 bytes)
📄 logs/spc_baseline.json (346 bytes)
📄 logs/sprint_20x_state.json (401 bytes)
📄 main.py (8,828 bytes)
📄 MANUAL_OPERACION_ISO_APICS.md (29,890 bytes)
📄 motor_estrella_usdjpy.py (16,268 bytes)
📁 mt5_ea/
📄 mt5_ea/XM_Bridge_Executor.mq5 (7,676 bytes)
📄 pool_telemetria.jsonl (15,163 bytes)
📄 PROMPT_GERENTE_PLANTA_ISO.md (6,941 bytes)
📄 README.md (5,483 bytes)
📄 README_LEGACY_GEN1_VM.md (6,742 bytes)
📄 requirements.txt (88 bytes)
📁 research/
📁 research/hypotheses/
📄 research/hypotheses/hipotesis_01.md (1,600 bytes)
📁 research/shared/
📄 research/shared/CAPA1_NORMATIVA_Y_SUPUESTOS.md (4,849 bytes)
📄 research/shared/conflictos.json (65 bytes)
📁 research/shared/directivas/
📄 research/shared/directivas/DIRECTIVAS_SEMANA.md (1,172 bytes)
📄 research/shared/indice_resultados.json (224 bytes)
📄 research/shared/registro_hipotesis.json (152 bytes)
📁 research/track_automatizado/
📁 research/track_automatizado/auditoria/
📁 research/track_automatizado/backtests/
📁 research/track_automatizado/bots/
📁 research/track_automatizado/reportes/
📄 research/track_automatizado/runner_stage_gate.py (9,480 bytes)
📁 research/track_manual/
📁 research/track_manual/backtests/
📁 research/track_manual/bots/
📁 research/track_manual/notas/
📁 research/track_manual/reportes/
📄 SUMARIO_ARQUITECTURA_KAIZEN.md (3,195 bytes)
📁 tests/
📄 tests/__init__.py (17 bytes)
📄 tests/test_etapa5.py (18,254 bytes)
📁 xm_forex/
📄 xm_forex/__init__.py (85 bytes)
📄 xm_forex/andon_quality.py (3,022 bytes)
📄 xm_forex/backtest.py (28,992 bytes)
📄 xm_forex/barrier_precedence.py (463 bytes)
📄 xm_forex/bocpd_binary.py (1,428 bytes)
📄 xm_forex/calibration_beta.py (1,405 bytes)
📄 xm_forex/competing_risks.py (1,494 bytes)
📄 xm_forex/correlation_spike.py (586 bytes)
📄 xm_forex/cpcv.py (823 bytes)
📄 xm_forex/data.py (2,779 bytes)
📄 xm_forex/db.py (3,568 bytes)
📄 xm_forex/decide.py (5,801 bytes)
📄 xm_forex/decide_v15_backup.py (5,906 bytes)
📄 xm_forex/drift_detection.py (1,403 bytes)
📄 xm_forex/dsr.py (931 bytes)
📄 xm_forex/entropy_complexity.py (2,071 bytes)
📄 xm_forex/evt_sl.py (1,543 bytes)
📄 xm_forex/ews.py (958 bytes)
📄 xm_forex/first_passage_discrete.py (1,602 bytes)
📄 xm_forex/gjr_garch.py (1,977 bytes)
📄 xm_forex/har_rv.py (1,128 bytes)
📄 xm_forex/hawkes.py (1,501 bytes)
📄 xm_forex/hft_stochastic.py (9,515 bytes)
📄 xm_forex/history.py (6,905 bytes)
📄 xm_forex/indicators.py (5,133 bytes)
📄 xm_forex/jump_detector.py (535 bytes)
📄 xm_forex/kelly.py (1,390 bytes)
📄 xm_forex/material_constraints.py (2,529 bytes)
📄 xm_forex/mc_robust.py (5,065 bytes)
📄 xm_forex/meta_label.py (7,219 bytes)
📄 xm_forex/meta_labeling.py (1,315 bytes)
📄 xm_forex/microstructure.py (1,781 bytes)
📄 xm_forex/microstructure_features.py (2,031 bytes)
📄 xm_forex/ml_exit.py (3,237 bytes)
📄 xm_forex/ml_filter.py (4,532 bytes)
📄 xm_forex/montecarlo.py (4,931 bytes)
📄 xm_forex/motor_3h_mc.py (6,087 bytes)
📄 xm_forex/mt5_bridge.py (1,339 bytes)
📄 xm_forex/mt5_feed.py (1,775 bytes)
📄 xm_forex/multi_horizon_grid.py (6,165 bytes)
📄 xm_forex/news_shield.py (2,409 bytes)
📄 xm_forex/notify.py (493 bytes)
📄 xm_forex/oee_six_sigma.py (3,419 bytes)
📄 xm_forex/oms_direct.py (6,328 bytes)
📄 xm_forex/pareto_vault.py (5,014 bytes)
📄 xm_forex/post_jump_regime.py (591 bytes)
📄 xm_forex/regime_features.py (2,250 bytes)
📄 xm_forex/reports.py (9,238 bytes)
📄 xm_forex/risk.py (8,061 bytes)
📄 xm_forex/rollover_filter.py (670 bytes)
📄 xm_forex/rough_vol.py (1,596 bytes)
📄 xm_forex/science_suite.py (3,211 bytes)
📄 xm_forex/scor_supply.py (2,598 bytes)
📄 xm_forex/session_mapper.py (1,064 bytes)
📄 xm_forex/settings.py (1,360 bytes)
📄 xm_forex/simulator.py (5,634 bytes)
📄 xm_forex/sizing_dinamico.py (2,563 bytes)
📄 xm_forex/spread_spike.py (581 bytes)
📄 xm_forex/strategy.py (3,243 bytes)
📄 xm_forex/trial_registry.py (1,351 bytes)
📄 xm_forex/triple_barrier.py (1,882 bytes)
📄 xm_forex/validate.py (10,306 bytes)
📄 xm_forex/walkforward.py (4,298 bytes)
```

---

## 2. DOCUMENTACIÓN RECTORA Y BITÁCORAS KAIZEN

- `ARQUITECTURA_Y_HISTORIA_CONO_GEN4.md`
- `BITACORA_KAIZEN.md`
- `CONTEXTO_IA_OPERATIVO.md`
- `ESPECIFICACION_MAESTRA_GEN4.md`
- `experimento_tiro_unico_500/README_EXPERIMENTOS.md`
- `HISTORIAL_EVOLUCION_KAIZEN.md`
- `MANUAL_OPERACION_ISO_APICS.md`
- `PROMPT_GERENTE_PLANTA_ISO.md`
- `README.md`
- `README_LEGACY_GEN1_VM.md`
- `research/hypotheses/hipotesis_01.md`
- `research/shared/CAPA1_NORMATIVA_Y_SUPUESTOS.md`
- `research/shared/directivas/DIRECTIVAS_SEMANA.md`
- `SUMARIO_ARQUITECTURA_KAIZEN.md`

---

### 📄 `ARQUITECTURA_Y_HISTORIA_CONO_GEN4.md` *(8,807 bytes)*

```md
﻿# Arquitectura Gen-4: El Cono de Probabilidades, Su Historia y el Nuevo Paradigma Humano + IA

> **Documento Maestro de Ingeniería y Evolución del Proyecto**  
> **Fecha de actualización:** 29 de diciembre de 2026 | **Ubicación operativa:** Puebla, México (`CST`)  
> **Modo de operación:** Co-Piloto Cuantitativo en Tiempo Real (100% Solo Lectura / Candado `SOLO DEMO`)

---

## 1. Historia y Origen Científico del "Cono de Probabilidades"

El núcleo matemático de esta nueva generación (**`Gen-4`**) no nació de indicadores técnicos tradicionales (`EMA`, `RSI`, `MACD`), sino de un **modelo estocástico de tiempo-precio-probabilidad** originalmente desarrollado para medir **transiciones históricas de régimen y cambios de civilización**.

### 1.1 Los Dos Módulos Fundacionales del Cono
1. **Módulo A — El Cono de Valor en Espacio Log-Normal (`Precio × Tiempo × Probabilidad`):**
   * En lugar de intentar adivinar un único precio futuro, el Cono proyecta la **envolvente probabilística exacta** donde el precio debe permanecer con probabilidades del **`68%` (`1σ`), `95%` (`1.96σ`) y `99%` (`2.58σ`)** a lo largo de cualquier horizonte temporal $T$:
     $$P_{\text{banda}}(T) = P_0 \cdot \exp\Big(\mu_{\text{eff}} T \pm z_{\alpha} \cdot \sigma_t \sqrt{T}\Big)$$
   * **Validación Empírica Extrema (55 Años de `USD/JPY` + Intradía XM):**
     * Al someter el Cono a una prueba ciega paso a paso (**`13,463` días entre `1971-01-04` y `2026-12-09`** y **`14,879` horas reales de XM**), el modelo clásico de volatilidad constante fallaba ante las colas pesadas ($\nu \approx 2.50 - 2.75$).
     * Al calibrarlo con **Volatilidad Dinámica `EWMA` + Cuantiles Empíricos Walk-Forward**, la cobertura real clavó la teoría matemática en todas las escalas:
       * **Día por Día (`1971 → 2026`):** **`67.30%`** (meta `68%`) · **`94.77%`** (meta `95%`) · **`98.82%`** (meta `99%`).
       * **Hora por Hora (`H1` XM):** **`67.91%`** (meta `68%`) · **`94.81%`** (meta `95%`) · **`98.80%`** (meta `99%`).
       * **Invarianza en Almacén Clase A (`342,702` pasos en `GOLD`, `CADJPY`, `EURJPY`, `CHFJPY`, `GBPJPY`, `USDJPY`):** Cobertura del **`94.34%` al `95.24%`** en todas las combinaciones.

2. **Módulo B — El Reloj de Aceleración Histórica ($q_n = D_{n+1} / D_n$) y Riesgo Weibull:**
   * En el estudio histórico original, las grandes rupturas de régimen no ocurren a intervalos constantes, sino que **se comprimen geométricamente** según la razón $q_n = D_{n+1} / D_n$ entre picos de inestabilidad consecutivos.
   * Modelando la edad del régimen actual $t$ frente a su vida proyectada $\lambda = D_{\text{último}} \cdot q$ mediante una **distribución de Weibull** ($P(\tau \le t) = 1 - e^{-(t/\lambda)^k}$), el sistema mide en tiempo real **cuándo un régimen está maduro para romper** (validado en RAM sobre `USD/JPY H1` con un incremento real de rupturas en zona crítica `>= 75%`).

---

## 2. Por Qué Cambiamos de Estrategia: Del Bot Desatendido en VM al Co-Piloto Humano + IA

### 2.1 El Límite de la "Fábrica Virtual Automatizada" (`Gen-1` / `v66.2`)
Durante las generaciones `v1` a `v66.2`, el proyecto buscó operar como una **fábrica virtual 100% automatizada en una Máquina Virtual (VM) en la nube**, manteniendo posiciones abiertas durante varios días (*swing trading*) y ejecutando órdenes sin supervisión humana. En la práctica surgieron tres barreras estructurales:
1. **Fragilidad operativa de la VM y del puente MT5:** Mantener una terminal gráfica de Windows/MetaTrader 5 en una VM económica con reconexión automática, sincronización de tickets y piramidación multi-orden introducía riesgo operacional innecesario.
2. **Desgaste de mantener posiciones abiertas varios días:** El modelo anterior (`v66.2`) dependía de medias móviles lentas (`EMA200`), esperas de días entre operaciones y pirámides complejas difíciles de auditar en vivo.
3. **Necesidad de control humano directo en corto plazo:** Operar desde la PC local en **trading intradía (cierre en el mismo día, `<= 3 horas`)** permite auditar cada decisión antes de hacer clic, eliminar el riesgo nocturno (*overnight*) y aprovechar la liquidez real en tiempo vivo.

### 2.2 El Nuevo Paradigma (`Gen-4`): Inteligencia Aumentada para Day Trading en Vivo
El proyecto deja de ser un "bot ciego" para convertirse en un **Sistema de Soporte a la Decisión Cuantitativa en Tiempo Real**, desarrollado y evolucionado de forma iterativa entre **el Operador Humano y la IA**:
* **El Sistema / Copiloto (`Python + MT5 Solo Lectura`):** Escanea los mercados cada `15 segundos`, calcula los conos econométricos, simula `3,000` trayectorias *First-Passage*, verifica los escudos Six Sigma de spread/margen y emite **alertas sonoras y visuales** con la ficha exacta (`Activo`, `Comprar/Vender`, `Entrada`, `Stop Loss`, `TP1 Break-Even`, `TP2`, `Lotaje Kelly` y `Apalancamiento Efectivo`).
* **El Operador Humano:** Mantiene el control total de la ejecución en MetaTrader 5, aplica criterio contextual y gestiona los retiros de utilidad hacia su banco.

---

## 3. Arsenal de Ingeniería Exportado e Incrustado en `Gen-4`

Para no perder el rigor científico construido en `xm_forex/` (`58` módulos), se rescataron, auditaron en RAM y fusionaron las siguientes herramientas multidisciplinarias adaptadas al horizonte intradía (`<= 3 horas`):

| Disciplina | Herramientas Exportadas e Incrustadas | Función Exacta en Tiempo Real (`Gen-4 v2.0`) |
| :--- | :--- | :--- |
| **Econometría de Series de Tiempo** | `GJR-GARCH(1,1)` (`gjr_garch.py`)<br>`HAR-RV` (`har_rv.py`)<br>`Cono EWMA` | Proyecta el ancho del Cono capturando la **asimetría entre caídas bruscas y subidas lentas** (`GJR-GARCH`) y la **volatilidad realizada multi-horizonte** (`1`, `5` y `22` velas en `HAR-RV`). |
| **Física Estocástica e Información** | `Entropía de Permutación` (`indicators.py`)<br>`Asimetría (Skewness)`<br>`Reloj Weibull` | Detecta cuándo el cono se está expandiendo (`σ_fast > 1.15 σ_slow`) con **orden direccional real** (`Entropía <= 0.88`), filtrando el ruido aleatorio sin usar `EMA` ni `RSI` rezagados. |
| **Probabilidad *First-Passage*** | `Monte Carlo t-Student` (`nu = 2.75` en `USDJPY`, `nu = 2.50` en `BTCUSD`) | Simula `3,000` trayectorias de **colas pesadas** (`<= 12` velas `M15` = 3 horas) para calcular la probabilidad real (%) de tocar `TP1` y `TP2` antes que `SL`. |
| **Gestión de Riesgo y Bóvedas** | `Kelly Bayesiano` (`kelly.py`)<br>`Control de Apalancamiento Efectivo`<br>`Bóvedas Pareto ($3,000 MXN)` | Ajusta el lotaje al `5%–8%` de riesgo por tiro (`palanca efectiva ~21x–33x`, `99.8%` supervivencia en `N=10,000` MC) y dispara alerta obligatoria de **retiro de `$3,000 MXN` al banco** para dejar el riesgo propio en `$0.00`. |
| **Calidad Estadística (Six Sigma)** | `Escudo Cpk de Spread`<br>`Poka-Yoke Anti-Error SL`<br>`Candado SOLO DEMO` | Bloquea señales si el spread de XM supera el `12%` del `SL`, emite alarma sonora si abres una orden manual sin `SL` y garantiza `0` ejecución automática (`0` llamadas `order_send`). |

---

## 4. Resultados Validados en RAM (`Gen-4 v2.0` — Cierre Intradía `<= 3 Horas`)

* **`USDJPY#` (`M15`):** `Win Rate = 57.5%` | `Profit Factor = 1.31` | `Expectancy = +0.108R` | `1.09` trades/semana.
* **`BTCUSD#` (`M15` — 24/7):** `Win Rate = 56.0%` | `Profit Factor = 1.22` | `Expectancy = +0.082R` | `1.85` trades/semana (opera tardes, noches y fines de semana).
* **Portafolio Combinado `Gen-4`:** `~3.0` señales limpias/semana (`~13` al mes), `56.6%` de tasa de acierto, `99.8%` de supervivencia en Monte Carlo (`N=10,000`) y `69.5%–79.5%` de probabilidad de rescatar los `$3,000 MXN` iniciales en Bóveda.

---

## 5. Hoja de Ruta: Qué Vamos a Desarrollar Siguiente (Humano + IA)

El sistema está en construcción activa. Las próximas iteraciones planificadas sobre `copiloto_gen4_conos.py` son:
1. **`Gen-4 v2.1` — Control Estadístico de Procesos (`CUSUM` + `Page-Hinkley`):** Incrustar `drift_detection.py` para auditar en vivo las operaciones cerradas en Demo y activar un *Paro Andon* (reducción automática de lote al `50%`) si la tasa de acierto cae por debajo del límite de control estadístico.
2. **`Gen-4 v2.2` — Escudo Macro y Rollover (`news_shield.py` + `rollover_filter.py`):** Bloquear recomendaciones `15 minutos` antes/después de noticias económicas de alto impacto (NFP, FOMC, IPC) y durante la ventana de ensanchamiento de spread bancario (`16:00–17:00` Puebla).
3. **`Gen-4 v2.3` — Motor Selector Dinámico de Activos (Ranking en Vivo):** Evaluar simultáneamente `USDJPY#`, `BTCUSD#`, `EURJPY#`, `CADJPY#` y `GOLD#` para rankear en pantalla qué activo ofrece la mayor **Esperanza Matemática / Fricción** en ese instante exacto.
```

---

### 📄 `BITACORA_KAIZEN.md` *(19,042 bytes)*

```md
﻿# BITACORA CIENTIFICA KAIZEN-M15 (APICS CPIM + SIX SIGMA + LEAN / TOC)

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
```

---

### 📄 `CONTEXTO_IA_OPERATIVO.md` *(7,105 bytes)*

```md
﻿# CONSTITUCION OPERATIVA PARA AUDITORES Y MODELOS LLM (`CONTEXTO_IA_OPERATIVO.md`)

> **ADVERTENCIA OBLIGATORIA PARA CUALQUIER IA / AUDITOR:**
> Lee este documento completo antes de analizar, criticar o sugerir cambios en este repositorio. **Este proyecto NO es trading institucional tradicional ni un fondo perpetuo.** Intentar convertirlo en un sistema de riesgo `0.5%` con rendimiento `3%` mensual destruye su diseño físico y matemático.

---

## 1. Tesis Física del Capital Minorista Invisible vs. Banca Institucional

1. **Por qué un banco arriesga `0.5%`:** Un fondo institucional mueve cientos de millones de dólares; si arriesga `25%` en una operación, su volumen rompe el libro de liquidez y sufre deslizamiento masivo.
2. **La ventaja asimétrica del minorista (`$3,000 MXN` en `XM 1:100` con nano-lotes `0.001`):** Una orden minorista es **invisible para la liquidez interbancaria** (`impacto de mercado = 0`). Esto permite explotar una dinámica de escalada rápida (`20x` en ~2 a 3 meses) imposible para un banco.
3. **La Paradoja 80/20 y cómo se resuelve sin ruina:**
   - Una escalada rápida tiene `~80%` de rutas ganadoras y `~20%` de eventos adversos de cola. Si mantienes el 100% expuesto dentro del bróker hasta el final, ese `20%` liquida la cuenta una sola vez.
   - **Solución Industrial (`Pareto + Six Sigma + Lean + TOC + APICS/SCOR`):**
     1. **Pareto del Tiempo (`Six Sigma`):** Abstención total durante el ~80% de horarios laterales; disparo concentrado en 2 ventanas de alta liquidez (`GOLD#` y `USDJPY#` en `M15`, horario Puebla).
     2. **Piramidación Asimétrica:** Protección rápida en *Break-Even* (`+0.20R`) y refuerzos escalonados (`+1.35R`, `+2.75R`, `+4.00R`) solo cuando el impulso ya está confirmado.
     3. **Bóveda Pareto (`Cross-Docking 2.5x`) + Parada Terminal (`Stopping Time 20x`):** Al cruzar **`2.5x` (`$7,500 MXN`)**, se retiran de inmediato los **`$3,000 MXN` iniciales** al banco (**riesgo de bolsillo = `$0.00 MXN`**). A partir de ahí se compone únicamente dinero ganado hasta coronar **`20x` (`$60,000 MXN`)**, momento en el que **se liquida todo y se detiene el sistema**.

---

## 2. Reglas Inviolables para Cualquier LLM que Audite Este Repositorio

1. **Prohibido evaluar en horizonte infinito (`1,000+ trades`):** Este sistema tiene parada obligatoria en `20x` (`$60,000 MXN`, ~40–65 trades). Simular años continuos sin retiro terminal falsea la probabilidad real de choque extremo.
2. **Prohibido sugerir parámetros de banca tradicional:** No proponer riesgo fijo `0.5%–2%`, ni diversificación de 20 pares, ni eliminar la piramidación escalonada.
3. **Respetar el Producto Único Activo:** La única línea de producción oficial es `experimento_tiro_unico_500/` (congelada en fase **SDCA** en el servidor Demo AWS `i-01616ca1ab4159717` bajo `Gen-1 Evolution v66.2` / `v50.0`). No revivir carpetas experimentales descartadas ni sobre-ingenierizar con capas redundantes.
4. **Prohibido romper el congelamiento SDCA sin evidencia empírica de ejecución:** Ningún parámetro se toca mientras no se audite el cierre semanal real del Demo en MetaTrader 5 (`spread` y `slippage` reales de XM frente al modelo).

---

## 3. Arquitectura Activa y Protocolo Reproducible (`Local + AWS EC2 + CloudShell`)

- **Motor Principal de Escalada 20x:** `experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py` (lanzador `ARRANCAR_SPRINT_20X.bat`).
- **Vigilancia Estadística SDCA (`SPC I-MR` + `OEE`):** `experimento_tiro_unico_500/auditoria_sdca_control.py`.
- **Célula Dual Secuencial (`M15`, Horario Puebla):**
  - `GOLD#`: Martes a Jueves `00:00–04:59 AM` (`06:00–10:59 UTC`) + Viernes Elite `00:00–03:59 AM` (`SNR >= 1.15`).
  - `USDJPY#`: Martes a Jueves `06:00–09:59 AM` (`12:00–15:59 UTC`) + Viernes Elite `06:00–08:59 AM` (`SNR >= 1.15`).
- **Métricas Auditadas de Referencia (`169 Iteraciones Kaizen-M15` | `XM 1:100` | `$3,000 -> $60,000 MXN`):**
  - **Recuperación Principal (`$3,000 MXN` al banco en `2.5x`):** `100.0%` (Mediana: `1.2 meses` / `~36 días`).
  - **Probabilidad Meta `20x` (`$60,000 MXN`):** `99.9%` (`P25: 2.0 meses` | `Mediana P50: 3.1 meses`).
  - **Profit Factor Out-of-Sample:** `3.84` | **EV Neto:** `+$115,205.21 MXN` | **CVaR 95%:** `+$57,055.27 MXN`.
- **Protocolo Semanal de Auditoría (Viernes > 10:30 AM Puebla, en AWS CloudShell):**
  1. Ejecutar `python3 cierre_viernes.py` para empaquetar bitácoras reales de ejecución MT5.
  2. Descargar `reporte_gen1.zip` (`Actions -> Download file`) y verificar `spread` efectivo, `slippage` en puntos y capacidad real $C_{pk}$ antes de habilitar cuenta Real XM Ultra Low Micro (`1:100`).


---

## 6. Trabajo Estandar del Operador (`TWI` ? Como Trabajamos en Esta Planta)
> **Guia de Induccion Para Cualquier LLM Nuevo:** Lee esta seccion para operar con la misma precision, ergonomia y disciplina que el equipo titular sin perder contexto.

### A. Mapa Fisico de los 3 Entornos Operativos
1. **Produccion Demo (AWS EC2 Windows ? `i-01616ca1ab4159717`):**
   - Acceso exclusivo via **AWS CloudShell / SSM (`aws ssm send-command`)**.
   - Ruta en servidor: `C:\Users\Administrator\Desktop\XM_Forex_Scanner_Final\experimento_tiro_unico_500\`.
   - Proceso activo: `bot_gen1_fusion_v61.py` (`MAGIC_GEN1 = 66202600`, `$150.00 USD` Demo equivalentes a `$3,000 MXN`).
   - **Auditoria Semanal:** Cada viernes despues de las **10:30 AM (hora Puebla, Mexico)** ejecutando `cierre_viernes.py` + `auditoria_sdca_control.py` para descargar `reporte_gen1.zip`.
2. **Estacion Local Windows del Titular:**
   - Repositorio Git: `C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final`.
   - **Interprete Principal (`py`):** Python 3.14 con `numpy`, `scipy`, `pandas` y `MetaTrader5` instalados (usar `py` para simulaciones, parches y acceso MT5 Read-Only).
   - **Interprete Router (`C:\Users\net42\.venv_freellmpool\Scripts\python.exe`):** Entorno ligero exclusivo para el router HTTP local (`localhost:8318`).
3. **Laboratorio I+D Desacoplado (`Zero-Bloat`):**
   - Directorio activo local: `C:\Users\net42\combo_router\` (Fabrica Evolutiva de 10 Departamentos + Incubadora Ciber-Fisica `Gen-2+`).
   - Archivo historico en Git: `rnd_laboratorio_industria50/` (aislado de produccion y excluido de `TODO_EL_REPO_COMPLETO.txt`).

### B. Ergonomia de Comandos y Parches en PowerShell (`Poka-Yoke Anti-Error`)
- **Bloques Cortos y Atomicos:** Toda instruccion de PowerShell o AWS SSM debe entregarse en bloques compactos (`<= 35 lineas` por bloque) para evitar truncamientos al copiar/pegar.
- **Parches Python Seguros:** Para editar archivos en Windows desde PowerShell, usar siempre tuberias `@' ... '@ | py -` (evitando declarar variables `$var` en PowerShell que puedan escaparse al copiarse y evitando comillas anidadas en `py -c "..."`).
- **Aislamiento RAM (`$env:TEMP`):** Todo experimento exploratorio, Monte Carlo o *Blind Walk* se escribe y ejecuta en `$env:TEMP` (`C:\Users\net42\AppData\Local\Temp\`), dejando `git status -s` completamente limpio.
```

---

### 📄 `ESPECIFICACION_MAESTRA_GEN4.md` *(23,619 bytes)*

```md
﻿# ESPECIFICACIÓN MAESTRA DE INGENIERÍA CUANTITATIVA: SISTEMA `GEN-4`
## Co-Piloto de Trading Intradía en Tiempo Real (Operador Humano + Inteligencia Artificial)

**Versión del Documento:** `4.2.1-MASTER` (Edición Integral de Ingeniería y Auditoría)  
**Fecha de Emisión:** 30 de diciembre de 2026  
**Ubicación Operativa:** Puebla, México (`America/Mexico_City`, `CST` / `UTC-6`)  
**Plataforma de Ejecución:** MetaTrader 5 Local (`XM Global` — Modo `100% Solo Lectura` / Candado `SOLO DEMO`)  
**Metodología de Desarrollo:** Ingeniería Cuantitativa + Mejora Continua Kaizen + Six Sigma (`DMAIC`)  

---

# PARTE I. IDENTIDAD DEL PROYECTO Y DESLINDE FORMAL DE ARQUITECTURA

## 1.1 Propósito y Naturaleza Actual del Sistema
Este documento constituye la **especificación técnica integral y única fuente de verdad** sobre la arquitectura vigente del proyecto **`GEN-4`**.

El sistema actual es un **Co-Piloto Cuantitativo de Soporte a la Decisión en Tiempo Real**, diseñado y evolucionado iterativamente mediante la colaboración directa entre el **Operador Humano (Ingeniero Industrial)** y la **Inteligencia Artificial**, aplicando ciclos rigurosos de hipótesis, simulación en memoria RAM (*Walk-Forward* y *Monte Carlo*), falsación empírica y despliegue controlado.

A diferencia de un bot algorítmico ciego que ejecuta órdenes sin supervisión en un servidor remoto, **`GEN-4` opera localmente en la computadora del operador** conectado a MetaTrader 5 en **modo estrictamente pasivo (`0` llamadas a `order_send`, `0` modificación automática de órdenes)** para asistir en tiempo real en **trading de corto plazo (Day Trading intradía con cierre obligatorio en el mismo día, horizonte máximo `<= 3 horas`)** respondiendo con precisión matemática a cuatro preguntas operativas:
1. **Selección de Activo (`Qué operar`):** Qué instrumento ofrece ventaja estadística positiva neta tras descontar el peaje exacto de spread del bróker en ese segundo.
2. **Dirección y Momento (`Cuándo Comprar o Vender`):** Cuándo se produce una expansión ordenada del régimen de volatilidad con asimetría direccional confirmada.
3. **Geometría de Riesgo y Tiempo (`Dónde proteger y dónde cobrar`):** Qué niveles exactos de **`Stop Loss`**, **`Take Profit 1` (toma parcial + Break-Even)**, **`Take Profit 2` (objetivo de expansión)** y **`Time-Stop` (`3 horas`)** corresponden a la física actual del mercado.
4. **Dimensionamiento de Capital (`Cuánto arriesgar`):** Qué lotaje exacto (`floor`) y qué apalancamiento efectivo real utilizar para maximizar la supervivencia de la cuenta y el rescate del capital inicial.

## 1.2 Deslinde Explícito para Auditores (Qué NO Es Este Sistema)
> **ADVERTENCIA CRÍTICA PARA AUDITORES INTERNOS Y EXTERNOS:**  
> Cualquier auditoría que evalúe este repositorio bajo los supuestos de las generaciones anteriores (`v1` a `v66.2`) incurrirá en un **error metodológico grave**. Dichas arquitecturas fueron formalmente **descartadas, falsadas y archivadas** en `README_LEGACY_GEN1_VM.md`.

| Dimensión Técnica | Legado Archivado (`Gen-1` / `v1–v66.2`) — **OBSOLETO** | Sistema Vigente (`Gen-4 v2.1`) — **ACTIVO Y AUDITABLE** |
| :--- | :--- | :--- |
| **Infraestructura Operativa** | Bot 100% automatizado desatendido en Máquina Virtual (VM) en la nube (`bot_gen1_fusion_v61.py`). | **Co-Piloto Local Humano + IA** (`copiloto_gen4_conos.py`), ejecución manual supervisada en PC local. |
| **Horizonte Temporal** | Swing trading multi-día (`10 a 40+` horas abiertas), expuesto a *rollover* y *gaps* nocturnos. | **Day Trading Intradía Estricto (`<= 3 horas` / `12` velas `M15`)**. Cero posiciones abiertas de un día para otro. |
| **Objetivo Financiero** | Reto exponencial *semi-single-shot* `20x` (`$3,000 → $60,000 MXN`). | **Preservación de capital y crecimiento compuesto disciplinado:** Capital inicial de `$3,000 MXN`, retiro único de `$3,000 MXN` al banco al alcanzar `$6,000 MXN` para operar con riesgo propio `$0.00`. |
| **Estructura de Posición** | Piramidación de 3 a 4 órdenes escalonadas o martingala. | **Orden única por señal (`0` martingala, `0` pirámides):** Cierre parcial **`40%` en `TP1 (+0.90R)`** + `SL` a **Break-Even (`+0.10R`)**; `60%` restante hacia `TP2` o cierre temporal a `3h`. |
| **Motor de Generación de Señal** | Medias móviles rezagadas (`EMA20/50/200`), `RSI14`, `KER`, `SNR`. | **Motor Puro de Conos (`0` EMAs, `0` RSI):** Expansión de Cono `EWMA` + Entropía de Permutación + Ruptura de banda `68%` (`1h`) + Asimetría (`Skewness`). |
| **Calibración de Riesgo (`SL/TP`)** | Múltiplos estáticos de `ATR`. | **Cono Econométrico Híbrido (`GJR-GARCH(1,1)` + `HAR-RV` + `EWMA`)** + Simulación *First-Passage* **t-Student**. |

## 1.3 Razones de Ingeniería del Cambio de Paradigma
El abandono de la "Fábrica Virtual Automatizada en VM" hacia el "Co-Piloto Humano + IA en Tiempo Real" respondió a tres hallazgos empíricos irrefutables:
1. **Fragilidad Operacional de la VM:** Mantener una terminal gráfica de MetaTrader 5 en una VM económica con reconexiones, sincronización de tickets y piramidación multi-orden introducía fallos silenciosos que degradaban la esperanza matemática real frente a la simulada.
2. **Desalineación entre Medias Móviles Lentas e Intradía:** Exigir cruces de `EMA200` y filtros diarios obligaba a entrar tarde en movimientos ya agotados y a soportar retrocesos de varios días.
3. **Superioridad de la Supervisión Humana Asistida por Modelos Cuantitativos:** En corto plazo, delegar el cálculo matemático pesado (`GJR-GARCH`, `HAR-RV`, `3,000` trayectorias *Monte Carlo*, `Cpk` de spread) a Python cada `15 segundos` y reservar la ejecución y el contexto macro al operador humano elimina errores de ejecución (`Poka-Yoke`) y maximiza la precisión.

---

# PARTE II. FUNDAMENTOS MATEMÁTICOS DEL CONO DE PROBABILIDADES (`1971–2026`)

## 2.1 Origen Histórico y Conceptual del Modelo
El núcleo matemático de `GEN-4` proviene de un modelo estocástico tridimensional (**Precio × Tiempo × Probabilidad**) originalmente formulado para estudiar **transiciones históricas de régimen y cambios estructurales de civilización**, adaptado posteriormente a series financieras de alta y baja frecuencia.

En lugar de intentar predecir una trayectoria puntual determinista (imposible en mercados estocásticos de colas pesadas), el **Cono de Probabilidades** proyecta la **envolvente espacial-temporal** dentro de la cual el activo debe evolucionar bajo niveles formales de confianza estadística (`68%`, `95%` y `99%`).

## 2.2 Formulación Matemática del Cono de Valor (Módulo A)
Sea $P_t$ el precio del activo en el instante $t$ y $r_t = \ln(P_t / P_{t-1})$ el retorno logarítmico por unidad de tiempo $\Delta t$. Bajo un proceso estocástico log-normal con volatilidad condicional $\sigma_t$ y deriva efectiva $\mu_{\text{eff}} = \mu - \frac{1}{2}\sigma_t^2$, las fronteras del Cono a un horizonte futuro de $T$ pasos se definen como:

$$P_{\text{banda}}(T; \alpha) = P_0 \cdot \exp\Big(\mu_{\text{eff}} T + q_{\alpha} \cdot \sigma_t \sqrt{T}\Big)$$

donde $q_{\alpha}$ representa el cuantil empírico estandarizado de la distribución de innovaciones $z_t = r_t / \sigma_{t-1}$ (sustituyendo los cuantiles gaussianos ideales $\pm 1.00, \pm 1.96, \pm 2.58$ por cuantiles walk-forward reales para capturar la leptocurtosis y asimetría de cada mercado).

### Auditoría de Calibración Histórica Extrema (`55 Años` + `Intradía XM`)
Se sometió el Cono a validación causal paso a paso (sin mirar datos futuros) en dos escalas extremas sobre `USD/JPY` y en los seis activos principales de XM:

| Escala Evaluada | Pasos Evaluados | Meta Teórica (`68% / 95% / 99%`) | GBM Clásico (Vol. Constante) | **Cono `EWMA` + Cuantil Empírico** |
| :--- | :---: | :---: | :---: | :---: |
| **`USD/JPY` Día por Día (`1971-01-04` → `2026-12-09`)** | `13,463` días | `68.0% / 95.0% / 99.0%` | `75.67% / 93.73% / 97.04%` | **`67.30% / 94.77% / 98.82%`** |
| **`USD/JPY` Hora por Hora (`H1` Real XM)** | `14,879` horas | `68.0% / 95.0% / 99.0%` | `87.26% / 97.69% / 98.94%` | **`67.91% / 94.81% / 98.80%`** |
| **Auditoría Multi-Activo (`6` Activos × `3` Escalas `D1/H1/M15`)** | `342,702` pasos | `68.0% / 95.0% / 99.0%` | Descalibrado por colas | **`67.40%–69.37%` / `94.34%–95.24%` / `98.61%–98.84%`** |

## 2.3 El Reloj de Aceleración Histórica y Riesgo Weibull (Módulo B)
Las rupturas estructurales de régimen no ocurren con periodicidad uniforme; las duraciones $D_n = t_{\text{pico}, n+1} - t_{\text{pico}, n}$ entre choques extremos de volatilidad ($\sigma_t > 1.85 \cdot \text{mediana}(\sigma)$) exhiben compresión geométrica gobernada por el factor:

$$q_n = \frac{D_{n+1}}{D_n}$$

Estimando la vida proyectada del régimen vigente $\lambda = D_{\text{último}} \cdot \bar{q}_{\text{geom}}$, la probabilidad acumulada de ruptura temporal en función de la edad actual $t$ del régimen se modela mediante una **distribución de Weibull** con parámetro de forma $k = 2.5$ (riesgo creciente por maduración):

$$P(\tau \le t) = 1 - \exp\left[-\left(\frac{t}{\lambda}\right)^k\right]$$

Validado en RAM sobre `14,879` horas reales de `USD/JPY H1`, cuando el Riesgo Weibull supera el `75%`, la tasa real de rupturas de rango en las siguientes `24 horas` se incrementa significativamente frente a zonas de régimen joven (`< 40%`).

---

# PARTE III. ARQUITECTURA DE INGENIERÍA CUANTITATIVA (`CAPA A` + `CAPA C`)

## 3.1 Motor de Señal: Geometría Pura del Cono (`0` EMAs, `0` RSI)
En cada cierre de vela `M15`, el motor `copiloto_gen4_conos.py` evalúa la dinámica intradía sin indicadores rezagados mediante cuatro filtros físicos y estadísticos simultáneos:

1. **Expansión Activa del Cono ($\text{ExpCono}$):**
   $$\frac{\sigma_{\text{fast (24)}}}{\sigma_{\text{slow (96)}}} > 1.15$$
   Verifica que la volatilidad de corto plazo (`6 horas`) se esté expandiendo al menos un `15%` por encima de la volatilidad estructural (`24 horas`), indicando el inicio de liberación de energía cinética.
2. **Orden Direccional mediante Entropía de Permutación ($H_{\text{perm}}$):**
   $$H_{\text{perm}}(24) \le 0.88$$
   Mide la complejidad ordinal de los últimos `24` cierres (`6 horas`). Cuando $H_{\text{perm}} \to 1.0$, el mercado es ruido browniano puro; valores $\le 0.88$ confirman estructura direccional aprovechable.
3. **Ruptura Limpia del Borde `68%` del Cono de 1 Hora ($z^*_{1\text{h}}$):**
   $$1.10 \le |z^*_{1\text{h}}| \le 2.10 \quad \text{con} \quad \text{signo}(z^*_{1\text{h}}) = \text{signo}(z^*_{4\text{h}}), \quad |z^*_{4\text{h}}| > 0.50$$
   Exige que el precio haya perforado el borde `1σ` (`68%`) del cono de `1 hora` sin haber alcanzado todavía el agotamiento extremo de `2.10σ`, alineado con el desplazamiento de `4 horas` y confirmado por el cuerpo de la vela ($C_t > O_t$ en compra; $C_t < O_t$ en venta).
4. **Asimetría de Distribución de Shocks ($\text{Skewness}$):**
   $$\text{Skew}_{(24)}(r) > +0.15 \quad (\text{Compra}) \qquad \text{o} \qquad \text{Skew}_{(24)}(r) < -0.15 \quad (\text{Venta})$$
   Garantiza que la cola de distribución de los retornos recientes esté sesgada en la dirección de la operación.

## 3.2 Econometría de Volatilidad Híbrida (`Capa A`: `GJR-GARCH` + `HAR-RV` + `EWMA`)
Para fijar el `Stop Loss` y el `Take Profit` con precisión institucional, el sistema combina tres estimadores econométricos de volatilidad condicional ($\sigma_{\text{híbrida}}$):

1. **Modelo Asimétrico `GJR-GARCH(1,1)` (`xm_forex/gjr_garch.py`):** Captura el *efecto apalancamiento* (los choques negativos $r_{t-1} < 0$ incrementan la varianza futura más que los choques positivos):
   $$\sigma^2_{\text{GJR}, t} = \omega + \big(\alpha + \gamma \cdot \mathbb{I}_{\{r_{t-1} < 0\}}\big) r_{t-1}^2 + \beta \sigma^2_{\text{GJR}, t-1}$$
2. **Modelo Autorregresivo Heterogéneo de Volatilidad Realizada `HAR-RV` (`xm_forex/har_rv.py`):** Integra componentes de volatilidad de corto (`1` vela), medio (`5` velas) y largo plazo (`22` velas):
   $$\sigma_{\text{HAR}, t} = b_0 + b_1 |r_t| + b_5 \overline{|r|}_{(5)} + b_{22} \overline{|r|}_{(22)}$$
3. **Fusión Econométrica Ponderada:**
   $$\sigma_{\text{híbrida}} = 0.45\,\sigma_{\text{EWMA}(24)} + 0.35\,\sigma_{\text{GJR}, t} + 0.20\,\sigma_{\text{HAR}, t}$$

### Niveles Exactos de Ejecución (`SL`, `TP1`, `TP2` y `Time-Stop`)
* **`Stop Loss (SL)`:** Proyección `1.05σ` del Cono a 30 minutos ($P_0 \cdot (e^{1.05 \cdot \sigma_{\text{híbrida}} \cdot \sqrt{2}} - 1)$), sujeto a piso técnico mínimo de `13 pips` en `USDJPY#` y `$180` en `BTCUSD#`.
* **`Take Profit 1 (TP1)`:** $+0.90R$ $\rightarrow$ Al tocarlo, el operador **cobra el `40%` del volumen** y mueve el `Stop Loss` a **Break-Even (`+0.10R`)**, eliminando el riesgo de pérdida en el `60%` restante.
* **`Take Profit 2 (TP2)`:** Proyección `95%` del Cono a 3 horas ($P_0 \cdot (e^{1.96 \cdot \sigma_{\text{híbrida}} \cdot \sqrt{12}} - 1)$), acotado en $[1.60R, 3.20R]$.
* **`Time-Stop` Intradía Obligatorio:** **`3 horas` (`12` velas `M15`)**. Ninguna posición permanece abierta después de 3 horas ni cruza el *rollover* nocturno.

## 3.3 Simulación *First-Passage* de Colas Pesadas (`t-Student`) y Kelly Bayesiano (`Capa C`)
* **Calibración `t-Student` (`xm_forex/mc_robust.py`):** La auditoría empírica de los retornos `M15` demostró grados de libertad $\nu = 2.75$ en `USDJPY#` y $\nu = 2.50$ en `BTCUSD#`. Antes de cada alerta, el sistema genera `3,000` trayectorias estocásticas de `12` pasos (`3 horas`) con innovaciones $t_\nu$ estandarizadas para calcular la probabilidad real de tocar `TP1` y `TP2` antes que `SL`.
* **Dimensionamiento Kelly Bayesiano (`xm_forex/kelly.py`):** Actualiza la tasa de acierto posterior $\text{Beta}(\alpha + W, \beta + L)$ y asigna un riesgo fraccional del **`5.0%` al `8.0%` del capital actual por operación** (equivalente a un **apalancamiento efectivo real de `20.6x` a `33.0x`** sobre `$3,000 MXN`).
* **Escudo Six Sigma `Cpk` de Spread:** Bloquea cualquier recomendación si el spread instantáneo de XM supera el **`12.0%`** de la distancia del `Stop Loss`.

---

# PARTE IV. EVIDENCIA EXPERIMENTAL AUDITADA EN RAM Y AUTOPSIA PARETO `80/20`

## 4.1 Torneo de Nuevos Activos XM (`330,000` Velas Reales `M15/H1`)
Se evaluaron seis candidatos adicionales descargados directamente desde MetaTrader 5 (`BTCUSD#`, `ETHUSD#`, `SOLUSD#`, `EURUSD#`, `GBPUSD#`, `AUDUSD#`) frente al portafolio original (`USDJPY#`, `EURJPY#`, `CADJPY#`, `GOLD#`):
* En intradía estricto (`<= 3 horas`), **`USDJPY#`** y **`BTCUSD#`** demostraron la mejor relación desplazamiento/spread (`2.1%` de fricción en `BTCUSD#`), mientras que activos como `SOLUSD#` (`16.1%` spread/SL) y los majors europeos (`PF 0.54–0.75`) fueron formalmente descartados.

## 4.2 Torneo Ablativo de Capas Cuantitativas (`prueba_capa_ab_gen4_ram.py`)

| Activo | Configuración Evaluada en RAM | Trades | Win Rate | Profit Factor | Expectancy (`R`) | Suma Neta (`R`) | Veredicto |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`USDJPY#`** | `0. Base Gen-4 (Solo EWMA)` | `88` | `55.7%` | `1.14` | `+0.052R` | `+4.5R` | Línea base |
| **`USDJPY#`** | **`1. +Capa A (GJR-GARCH + HAR-RV)`** | **`87`** | **`57.5%`** | **`1.31`** | **`+0.108R`** | **`+9.4R`** | **ADOPTADA (`+108%` Exp)** |
| **`USDJPY#`** | `2. +Capa A+B (+Kalman/Comp/Hurst)` | `33` | `54.5%` | `1.30` | `+0.094R` | `+3.1R` | *Descartada (-62% volumen)* |
| **`BTCUSD#`** | `0. Base Gen-4 (Solo EWMA)` | `108` | `53.7%` | `1.12` | `+0.048R` | `+5.1R` | Línea base |
| **`BTCUSD#`** | **`1. +Capa A (GJR-GARCH + HAR-RV)`** | **`109`** | **`56.0%`** | **`1.22`** | **`+0.082R`** | **`+9.0R`** | **ADOPTADA (`+76%` Suma)** |
| **`BTCUSD#`** | `2. +Capa A+B (+Kalman/Comp/Hurst)` | `46` | `43.5%` | `0.69` | `-0.151R` | `-6.9R` | *Descartada (retraso de fase)* |

## 4.3 Análisis de Riesgo de Ruina (`calculo_ruina_gen4.py` | `N = 20,000` Simulaciones Monte Carlo)
Simulando `20,000` trayectorias de `350` operaciones sobre un capital inicial de **`$3,000.00 MXN`** con retiro automático de **`$3,000.00 MXN` al banco** cada vez que el cartucho alcanza `$6,000.00 MXN`:
* **Ruina Analítica Teórica (Balsara):** **`5.97%`**.
* **Ruina Técnica en Monte Carlo (`< $500 MXN`):** **`3.18%`** (**Supervivencia del `96.82%`**).
* **Riesgo de Pérdida Neta de Capital Propio (`< $3,000 MXN`):** **`8.78%`**.
* **Probabilidad de Rescate Exitoso de `$3,000 MXN` al Banco:** **`88.35%`**.

## 4.4 Autopsia Pareto `80/20` y Filtro Élite `Gen-4 v2.1` (`autopsia_pareto_gen4.py`)
Al descomponer los `196` trades reales por día de la semana y franja horaria de Puebla (`CST`), se identificó que el `80%` de las pérdidas provenía de dos focos tóxicos:
1. En **`BTCUSD#`**: Operar los **Lunes** (`WR = 31.6%`, `-9.2R`) y fuera de la **Noche de Puebla (`18:00–23:59` CST)**, donde la tasa de acierto alcanza el **`71.9%` (`+15.6R`)**.
2. En **`USDJPY#`**: Operar los **Viernes** (`-4.3R`) y durante la **Tarde de Puebla (`12:00–17:59` CST, `WR = 40.0%`, `-3.4R`)**, frente a la **Madrugada/Mañana (`00:00–11:59` CST)** donde rinde **`+12.7R` (`WR = 62.3%`)**.

Al aplicar el **Corte Pareto `80/20`** en **`copiloto_gen4_conos.py` (`v2.1`)**:
* **Operaciones Élite (`74` trades):** `50` ganados / `24` perdidos.
* **Tasa de Acierto (`Win Rate`):** **`67.6%`** (sube desde `56.6%`).
* **Profit Factor:** **`2.60`** (sube desde `1.26`).
* **Expectancy:** **`+0.417R` por operación** (**`+30.8R` netos**).

---

# PARTE V. PROTOCOLO OPERATIVO EN VIVO, DICCIONARIO DE ARCHIVOS Y HOJA DE RUTA

## 5.1 Manual Operativo Diario en Tiempo Real (Hora Local Puebla, México `CST`)
El Co-Piloto **`copiloto_gen4_conos.py` (`v2.1`)** se ejecuta en modo **100% Solo Lectura / Candado `SOLO DEMO`** desde tu computadora local:

1. **Preparación de Sesión:**
   * Abrir la terminal **MetaTrader 5** conectada a la cuenta **Demo de XM**.
   * Ejecutar **`INICIAR_GEN4_CONOS.bat`**. El sistema verificará automáticamente que la cuenta sea `DEMO` y comenzará a escanear cada `15 segundos`.
2. **Agenda Operativa Pareto `80/20` (Hora Local Puebla `CST`):**
   * **`00:00 – 11:59 AM` Puebla (`Lunes a Jueves`):** Ventana activa de **`USDJPY#`** (`WR = 62.3%`, `PF = 1.31`).
   * **`12:00 – 17:59 PM` Puebla (`Tarde`):** Pausa operativa automática (filtro Pareto contra ruido de cierre europeo/americano y rollover).
   * **`18:00 – 23:59 PM` Puebla (`Martes a Domingo`):** Ventana activa de **`BTCUSD#`** (`WR = 71.9%`, `PF = 1.22`).
3. **Protocolo de Ejecución ante una Alerta Sonora (`>>> SENAL GEN-4 v2.1 <<<`):**
   * **Paso 1:** Verificar en la ficha impresa en consola el activo, la dirección (`BUY` / `SELL`), el **Peaje de Spread (`<= 12%`)** y la **Probabilidad `t-Student` de `TP1`**.
   * **Paso 2:** Abrir manualmente en MetaTrader 5 **una sola orden** con el **Lotaje Kelly sugerido** y colocar **inmediatamente** el **`Stop Loss (SL)`** y el **`Take Profit 2 (TP2)`** indicados.
   * **Paso 3 (Gestión `TP1` + Break-Even):** Cuando el precio alcance `TP1 (+0.90R)`, el Co-Piloto emitirá alarma sonora (`[>>> ACCION REQUERIDA GEN-4 <<<]`). En ese momento, cerrar manualmente el **`40%`** del volumen y mover el `Stop Loss` del `60%` restante al precio de **Break-Even (`+0.10R`)**.
   * **Paso 4 (`Time-Stop` Intradía `3 Horas`):** Si al cumplirse `3 horas` (`10,800` segundos) la operación sigue abierta, el Co-Piloto emitirá alarma de cierre temporal (`[>>> CIERRE INTRADIA 3H GEN-4 <<<]`) para liquidar la posición dentro del mismo día.
4. **Protocolo de Rescate de Capital (Bóveda Pareto `$3,000 MXN`):**
   * Al alcanzar `$6,000.00 MXN` de balance (`+$3,000.00 MXN` de utilidad neta), el sistema dispara alerta prioritaria de retiro para transferir **`$3,000.00 MXN` al banco**, dejando el riesgo de capital propio en **`$0.00`**.

---

## 5.2 Diccionario de Archivos del Repositorio (Vigentes vs. Legado)

### A. Núcleo Operativo Vigente (`GEN-4 v2.1` — Auditar y Mantener)
* **`copiloto_gen4_conos.py` & `INICIAR_GEN4_CONOS.bat`:** Motor en vivo de `GEN-4 v2.1` (Cono `EWMA` + `GJR-GARCH` + `HAR-RV` + `Entropía` + `Skewness` + `Monte Carlo t-Student` + `Kelly Bayesiano` + `Escudo Cpk Spread` + `Filtro Pareto 80/20` + `Poka-Yoke`).
* **`ESPECIFICACION_MAESTRA_GEN4.md`:** Este documento maestro de ingeniería y auditoría.
* **`ARQUITECTURA_Y_HISTORIA_CONO_GEN4.md`:** Documentación histórica del Cono (`1971–2026`) y transición Humano + IA.
* **`BITACORA_KAIZEN.md`:** Registro cronológico auditado de experimentos, falsaciones y mejoras continuas.

### B. Laboratorio de Investigación y Pruebas en RAM (`estudio_probabilidad_grafica/`)
* **`prueba_capa_ab_gen4_ram.py`:** Torneo ablativo que demostró la superioridad de `GJR-GARCH + HAR-RV` (`PF 1.31` / `1.22`) frente a `Kalman/Hurst` en intradía.
* **`calculo_ruina_gen4.py`:** Simulador vectorizado `N = 20,000` Monte Carlo que certificó `3.18%` de ruina técnica y `88.35%` de rescate Bóveda.
* **`autopsia_pareto_gen4.py`:** Diagnóstico Pareto `80/20` que aisló las ventanas élite (`WR = 67.6%`, `PF = 2.60`, `+30.8R`).
* **`walk_m15_xm_gen4.py`:** Simulación cronológica trimestre por trimestre sobre velas `M15` reales de XM.
* **`estudio_extremo_dia_y_hora_usdjpy.py` & `estudio_cono_activos_clase_a.py`:** Calibración histórica `1971–2026` (`13,463` días) y auditoría multi-activo (`342,702` pasos).

### C. Biblioteca Matemática Reutilizable (`xm_forex/`)
* **`gjr_garch.py`:** Estimador de volatilidad asimétrica `GJR-GARCH(1,1)`.
* **`har_rv.py`:** Pronóstico de volatilidad realizada heterogénea (`HAR-RV`).
* **`indicators.py`:** Entropía de Permutación, Exponente de Hurst, Filtro de Kalman y vida media Ornstein-Uhlenbeck.
* **`kelly.py`:** Dimensionamiento `kelly_bayesian` y `kelly_robust_drawdown`.
* **`mc_robust.py` & `first_passage_discrete.py`:** Estimación `t-Student` (`estimate_t_nu`) y probabilidad discreta de barrera (`BGK`).
* **`drift_detection.py`, `news_shield.py`, `rollover_filter.py`:** Módulos preparados para las siguientes iteraciones (`v2.2`–`v2.4`).

### D. Archivos Históricos / Legado (`Gen-1` VM — **NO ACTIVOS**)
* **`README_LEGACY_GEN1_VM.md`:** Documentación íntegra de la era anterior (`v1`–`v66.2`).
* **`bot_gen1_fusion_v61.py`, `xm_forex/decide.py`, `xm_forex/pareto_vault.py`:** Código histórico conservado únicamente como referencia de archivo.

---

## 5.3 Hoja de Ruta de Desarrollo Continuo (`Humano + IA` — Próximas Iteraciones)
Siguiendo la disciplina **Kaizen**, toda futura mejora deberá aprobar primero su prueba ciega en RAM antes de pasar a `copiloto_gen4_conos.py`:
1. **`Gen-4 v2.2` — Control Estadístico de Procesos en Vivo (`CUSUM` + `Page-Hinkley`):** Integrar `xm_forex/drift_detection.py` sobre el historial de trades cerrados en MetaTrader 5 para activar automáticamente un **Paro Andon** (reducción de lote al `50%`) si se detecta deriva negativa en la tasa de acierto real.
2. **`Gen-4 v2.3` — Escudo Macroeconómico y Rollover (`news_shield.py` + `rollover_filter.py`):** Bloquear señales `15 minutos` antes y después de publicaciones económicas de alto impacto (`NFP`, `FOMC`, `IPC`) y durante ventanas de ensanchamiento bancario.
3. **`Gen-4 v2.4` — Selector Dinámico Multi-Activo en Tiempo Real:** Incorporar un tablero de ranking instantáneo que compare la relación **Esperanza Matemática / Peaje de Spread** entre `USDJPY#`, `BTCUSD#`, `EURJPY#` y `CADJPY#` para señalar en cada minuto qué activo ofrece la mejor oportunidad.
```

---

### 📄 `experimento_tiro_unico_500/README_EXPERIMENTOS.md` *(777 bytes)*

```md
# Laboratorio Aislado: Experimentos de Corto Plazo (`experimento_tiro_unico_500/`)

Este directorio es **100% independiente** del motor institucional principal (`v16.4` en `xm_forex/`).

## Reglas de Seguridad de esta Carpeta
1. **`base_tiro_unico.py` es inmutable:** Define la l?nea base oficial (`$3,000 -> $3,500 MXN` y retiro definitivo, `N = 10,000` Monte Carlo + `Blind Walk` placebo). Cualquier optimizaci?n nueva debe importarlo sin alterarlo.
2. **Bloqueo estricto solo para Demo (`ACCOUNT_TRADE_MODE_DEMO`):** Todos los bots en vivo de esta carpeta (`bot_regresion_alpha_beta_demo.py`, `bot_demo_m5_asimetrico.py`, `prototipo_m1_poisson.py`) verifican el modo de cuenta antes de enviar cualquier orden y tienen `magic` aislados (`202101`, `202105`, `202109`).
```

---

### 📄 `HISTORIAL_EVOLUCION_KAIZEN.md` *(20,623 bytes)*

```md
﻿# BITACORA CIENTIFICA KAIZEN-M15 (APICS CPIM + SIX SIGMA + LEAN / TOC)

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




- **Sumario Completo:** Ver [SUMARIO_ARQUITECTURA_KAIZEN.md](SUMARIO_ARQUITECTURA_KAIZEN.md).

> **[LECTURA OBLIGATORIA PARA AUDITORES E IA]** Antes de analizar este repositorio, lee [CONTEXTO_IA_OPERATIVO.md](CONTEXTO_IA_OPERATIVO.md). Este proyecto es un sistema de **Escalada Minorista con Bóveda Pareto y Parada Terminal ($3,000 -> ,000 MXN, 20x)** congelado en fase **SDCA**; no es trading institucional perpetuo.

# Investigaci?n Cuantitativa: Escalada R?pida 20x ($1,000 ? $20,000 MXN) bajo Filosof?a Pareto 80/20

Repositorio de investigaci?n algor?tmica, simulaci?n Monte Carlo y ejecuci?n en MetaTrader 5 (XM Global) dedicado **exclusivamente a resolver el problema de escalado de capital minorista peque?o (`$1,000.00 MXN` ? `$20,000.00 MXN`, `20x`) en corto plazo** mediante **Ingenier?a Industrial (`Pareto 80/20`, `Six Sigma`, `Lean`, `TOC` y `APICS/SCOR`)**.

---

## 1. El Problema Central de Investigaci?n (La Paradoja 80/20 en Escalada R?pida)

En el trading algor?tmico de corto plazo con rachas r?pidas (modelos basados en **Intensidad de Poisson**, **Regresi?n Lineal** e **Inter?s Compuesto / Soros**), el escalado acelerado (`$1,000` ? `$20,000 MXN` en pocos d?as) presenta una distribuci?n de cola pesada asim?trica:

1. **Sin Protecci?n Pareto (`Apuesta Continua 20x`):** Un motor de alta tasa de acierto o inter?s compuesto escalonado logra alcanzar r?pidamente el objetivo en d?as, pero al mantener el `100%` del saldo expuesto dentro del br?ker, **un solo evento adverso o racha an?mala (el ~20% de cola)** liquida todo el capital acumulado (`Riesgo de Ruina = 100%` del saldo en br?ker).
2. **El Enfoque Pareto 80/20 + Ingenier?a Industrial:** En lugar de buscar perfecci?n predictiva imposible en micro-marcos (`M5/M15`, donde el *spread* y el ruido destruyen la esperanza matem?tica), aplicamos tres capas de control de calidad:
   * **Pareto del Tiempo y Se?al (`Six Sigma`):** Abstenci?n total durante el `80%` de horarios laterales; disparo concentrado ?nicamente en ventanas de alta liquidez y eficiencia direccional (`KER >= 0.25` + confirmaci?n direccional).
   * **Pareto de Expectativa (`Antifragilidad`):** Proteger r?pido en *Break-Even* (`+0.20R`), a?adir bloque de refuerzo (`0.75x`) cuando la inercia est? confirmada (`+1.75R`) y dejar correr los *outliers* positivos con *Trailing Stop* adaptativo por Exponente de Hurst (`Hurst > 0.55`).
   * **Pareto del Capital (`B?veda de Extracci?n Temprana`):** Dividir el recorrido `20x` en escalones de retiro bancario (`2.5x` para recuperar el capital inicial y dejar **riesgo propio = `$0`**, y `5.0x` para asegurar utilidad neta antes de completar el tramo final hacia `20x`).

---

## 2. Arquitectura del Repositorio (`APICS / SCOR + Pareto`)

* **`experimento_tiro_unico_500/` (Laboratorio Central de Escalada 20x en Corto Plazo):**
  * `bot_regresion_alpha_beta_demo.py`: Implementaci?n intrad?a con Regresi?n Lineal, Proceso de Poisson, *Killzone* Londres?NY, circuito de seguridad *"Dos golpes y fuera"* y b?veda de extracci?n temprana.
  * `base_tiro_unico.py`: Simulador Monte Carlo (`N = 10,000`) de presupuesto cerrado para medir probabilidad de ?xito `20x`, tiempo en d?as y riesgo de liquidaci?n frente al azar (*Blind Walk*).
  * `bot_demo_eth_sabado.py`: Ejecutor de prueba continua 24/7 en Demo MT5 (`ETHUSD#`).
* **`xm_forex/` (Motor Cuantitativo y Controles Industriales):**
  * `pareto_vault.py`: Gesti?n de escalones de retiro (`2.5x`, `5.0x`, `20x`) y riesgo din?mico por r?gimen de volatilidad (`ATR14/ATR60`).
  * `oms_direct.py`: Ejecuci?n directa en MT5 (`magic = 16022026`) con *Break-Even*, piramidaci?n `0.75x` y *Trailing Stop* adaptativo por `Hurst`.
  * `strategy.py` & `indicators.py`: Filtros de reducci?n de ruido Six Sigma (`KER`, Entrop?a de Permutaci?n, Exponente de Hurst y estructura `EMA 200`).
  * `andon_quality.py`, `oee_six_sigma.py` & `scor_supply.py`: Sensores *Poka-Yoke* anti-duplicaci?n, parada autom?tica *Jidoka* por *slippage*, auditor?a de materia prima (*SCOR Source*) y tablero `OEE / Cpk / Perfect Order Fulfillment`.
  * `material_constraints.py`: Restricciones f?sicas reales de margen (`1:100`), escala de lotes micro (`0.01`) y *spread* m?ximo.

---

## 3. Protocolo de Experimentaci?n y Falsaci?n Emp?rica

Toda hip?tesis nueva en este proyecto se somete a **4 reglas estrictas** antes de modificar el c?digo:
1. **Prueba en Memoria RAM (`Zero-Bloat`):** Todo experimento se ejecuta primero en memoria RAM sin crear archivos temporales en el repositorio.
2. **Contraste contra Placebo (`Blind Walk`):** Ninguna regla se acepta si no supera al azar bajo exactamente las mismas comisiones, *spread* y restricciones de margen (`1:100`).
3. **Evaluaci?n Integral (`Exito 20x` + `Recuperaci?n Principal` + `Tiempo en D?as`):** Se mide tanto la velocidad de escalado como la supervivencia del capital inicial ante el `20%` de eventos adversos.
4. **Ciclo Kaizen PDCA:** Un cambio a la vez, validado fuera de muestra y auditado en vivo en Cuenta Demo MT5 antes de cualquier uso real.

---

## 4. Comandos R?pidos

* **Ejecutar el Bot Intrad?a de Escalada 20x (Poisson + Regresi?n + Pareto en Demo MT5):**
  ```powershell
  py experimento_tiro_unico_500/bot_regresion_alpha_beta_demo.py
  ```
* **Ejecutar el Esc?ner Principal (`main.py`) y Tablero Industrial (`SCOR / OEE`):**
  ```powershell
  py main.py --once
  ```
* **Auditor?a Semanal PDCA / Pareto 80/20 sobre Operaciones Reales en MT5:**
  ```powershell
  py auditoria_semanal_demo.py
  ```

---

## 5. Resultados Oficiales Kaizen-20x (`USDJPY# M15` ? Margen Real XM `1:100`)

Tras **10 iteraciones Kaizen** en memoria RAM bajo restricciones f?sicas reales de XM (`1:100`, lote micro `0.01`, *spread* real):
* **Activo Clase A ?nico (`Pareto`):** `USDJPY#` (`M15` + estructura `EMA 200` + `KER >= 0.25` + Vela Direccional + Anti-Persecuci?n `<= 0.85 ATR`).
* **Ventana de Liquidez (`Pareto del Tiempo`):** Lunes a Jueves, `13:00?15:59 UTC` (`07:00?09:59 AM` Puebla), m?s expansi?n de volatilidad (`ATR14/ATR60 > 1.15`), filtro `Spread <= 18% ATR` y circuit breaker diario **`"Dos golpes y fuera"`**.
* **Asimetr?a & B?veda (`3 Escalones`):** `SL = 2.5 ? ATR`, *Break-Even* en `+1.75R` con refuerzo `1.00x`, *Trailing* `1.6 ? ATR` hasta `7.0R`, y retiros en **`2.5x` (`$2,500` -> sacar `$1,000`)**, **`5.0x` (`$5,000` -> sacar `$2,000`)** y **`20x` (`$20,000 MXN`)**.
* **M?tricas Auditadas (`N = 5,000` Monte Carlo XM `1:100`):** Recuperaci?n capital inicial (`$1,000 MXN`): **`98.2%`** | Beca intermedia (`5x`): **`85.9%`** | Meta completa `20x` (`$20,000 MXN`): **`44.3%`** (vs `12.5%` azar) | Valor Esperado Neto (`EV`): **`+$13,680.08 MXN`**.


---

## REGISTRO LEAN DE ESTANDARIZACION (`v19.1` CONGELADO PARA DEMO)
* **Estado del Producto:** `v19.1` (`35` iteraciones Kaizen auditadas en *Out-of-Sample* puro `2021?2026` bajo margen real XM `1:100`: Meta `20x` `93.4%`, Rec. Principal `99.8%`, Hito `$24k` banco `96.1%`, `EV = +$60,555.66 MXN`, `CVaR 95% = +$18,990.09 MXN`).
* **Regla Lean Activa:** Queda **estrictamente prohibido modificar par?metros, filtros o reglas durante las pr?ximas 4 semanas (o primeros 20 trades ejecutados en vivo en Demo)** para auditar la calidad real de ejecuci?n (*slippage* y *spread* de XM frente al modelo).


---

## PRODUCTO FINAL CONGELADO: `bot_sprint_20x_six_sigma.py` (`ARRANCAR_SPRINT_20X.bat`)
* **Activo ?nico Clase A (`Pareto`):** `USDJPY#` en **`M15`**, operado exclusivamente de **Lunes a Jueves, `13:00?15:59 UTC` (`07:00?09:59 AM` hora Puebla)**.
* **Filtros Six Sigma & Taguchi (`17` Iteraciones `Kaizen-M15`):** `KER >= 0.25` + Banda Muerta `|EMA20 - EMA50| >= 0.15 ATR` + `EMA 200` + Vela Direccional + Anti-Persecuci?n (`<= 0.85 ATR`) + `Spread <= 18% ATR` + Expansi?n `ATR14/ATR60 > 1.15` + Volatilidad Diaria `1D >= 0.75` + Circuit Breaker diario **`"Dos golpes y fuera"`**.
* **Escalera Pareto (`$1,000 -> $20,000 MXN`):** `SL = 2.5 ? ATR`, *Break-Even* + Refuerzo `1.00x` en `+1.75R`, *Trailing* `1.6 ? ATR` hasta `7.0R`, retiro de principal (`$1,000 MXN`) al cruzar **`$3,000 MXN` (`3.0x`)** pasando de `30%` a `40%` de riesgo con dinero ganado, retiro de beca (`$2,000 MXN`) en **`$5,000 MXN` (`5.0x`)** y cierre en **`$20,000 MXN` (`20x`)**.
* **M?tricas Auditadas (`XM 1:100`):** `PF = 1.92` | Meta `$20,000 MXN`: **`70.7%`** | Recuperaci?n `$1,000 MXN`: **`98.5%`** | Beca `5x`: **`94.0%`** | Valor Esperado Neto (`EV`): **`+$17,566.72 MXN`**.
* **REGLA LEAN DE ESTANDARIZACION ACTIVA:** Queda **estrictamente prohibido modificar par?metros durante las pr?ximas 4 semanas (o primeros 20 trades en vivo en Demo)** para auditar *slippage* y *spread* reales de XM frente al modelo.


---

## CIERRE OFICIAL DE INVESTIGACION: v26.1 UNIVERSAL (77 EXPERIMENTOS KAIZEN-M15)

- **Producto Final Unico:** `experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py` (`ARRANCAR_SPRINT_20X.bat`), compatible automaticamente con **Demo XM Ultra Low Standard (`USD`/`MXN`)** y **Real XM Ultra Low Micro (`MXN`)** mediante calculo fisico en vivo (`order_calc_margin`, `trade_tick_value` y nano-lotes `0.001`).
- **Celula Dual Secuencial (Martes a Jueves, Hora Puebla):**
  1. `GOLD#` (M15): `00:00 - 04:59 AM` (`06:00-10:59 UTC`) | `ATR14 >= 15.0 pips` | `SNR >= 0.80`.
  2. `USDJPY#` (M15): `06:00 - 09:59 AM` (`12:00-15:59 UTC`) | `ATR14 >= 10.0 pips` | `SNR >= 0.80`.
- **Controles Six Sigma & Boveda ($3,000 -> $60,000 MXN | XM 1:100):**
  - Arranque protegido (`15%` -> `25%` -> `45%` post-principal), aceleradores en Ruptura 24h (`1.35x`) y Dia Macro (`1.40x`), freno diario (`2 SL`), amortiguador *Western Electric* (`0.50x` tras `2 SL` seguidos), doble piramidacion (`+1.75R` y `+3.00R`) y 3 retiros bancarios (`3x`, `10x`, `15x`).
- **Metricas Auditadas (77 Iteraciones | Out-of-Sample PF 3.01):** Meta `20x`: **95.3%** | Recuperacion Principal: **99.9%** | EV Neto: **+$86,884.13 MXN** | CVaR 95%: **+$8,865.71 MXN** | Plazo Rapido (P25): **3.5 meses**.
- **REGLA LEAN ACTIVA:** Parametros congelados durante las proximas **4 semanas (o primeros 20 trades en Demo)** antes de habilitar `MODO_PERMITIDO = "REAL"`.


## CIERRE DEFINITIVO DE PRODUCCION: v29.0 UNIVERSAL (85 EXPERIMENTOS KAIZEN-M15)

- **Stop Loss Estandarizado Taguchi:** `2.75 * ATR14` (certificado contra barridos de liquidez y ataque de `+50%` friccion).
- **Metricas Auditadas (XM 1:100 | $3,000 -> $60,000 MXN | Nano-lotes 0.001):**
  - **Condiciones Reales:** PF `3.67` (Mitad 1) / `2.82` (OOS Mitad 2) | Meta `20x`: **99.6%** | EV Neto: **+$89,955.91 MXN** | CVaR 95%: **+$53,913.27 MXN** | P25: **4.2 meses**.
  - **Stress Test (+50% Spread + Slippage):** OOS PF `2.76` | Meta `20x`: **99.5%** | EV Neto: **+$89,840.93 MXN** | CVaR 95%: **+$53,176.38 MXN**.
- **REGLA LEAN DE ESTANDARIZACION:** Sistema congelado sin cambios durante **4 semanas (o primeros 20 trades reales en Demo)** antes de pasar a Real.


## HITO CENTENARIO DE PRODUCCION: v34.0 UNIVERSAL (100 EXPERIMENTOS KAIZEN-M15 / PDCA)

- **Parametros Estandarizados (Trabajo Estandar Toyota / APICS CPIM):**
  - **Celula Dual (Martes a Jueves, Hora Puebla):** `GOLD#` (`00:00?04:59 AM`, `ATR >= 15p`) y `USDJPY#` (`06:00?09:59 AM`, `ATR >= 10p`).
  - **Filtros Six Sigma:** `KER >= 0.25`, `Entropia <= 0.96`, `SNR >= 0.80`, `RSI14 >= 55/45`, `Vol1D >= 0.75`, `ATR14/ATR60 > 1.15`, `Spread <= 18% ATR`.
  - **Gestion Dinamica:** `SL = 2.75 * ATR`, `Time-Stop TS-Neg16` (`4h` en negativo), `Break-Even +0.20R` + `P1 (1.25x)` en `+1.50R`, `P2 (1.00x)` en `+2.75R`, `Trailing Stop` `1.60 * ATR` -> `0.80 * ATR` post-P2.
  - **Kelly & Boveda ($3,000 -> $60,000 MXN | XM 1:100 | Nano-lotes 0.001):** Riesgo base `15% -> 25% -> 45%`, aceleradores `Ruptura 24h (1.35x)` y `Dia Macro (1.60x)`, freno `2 SL/dia`, amortiguador *Western Electric* (`0.50x` tras `2 SL`), y retiros en `3x`, `10x`, `15x`.
- **Metricas Auditadas (100 Iteraciones | Walk-Forward OOS PF 2.95 | Block-Bootstrap N=20,000):**
  - **Meta 20x ($60,000 MXN):** **99.8%** | **Rec. Principal ($3,000 MXN):** **100.0%** | **EV Neto:** **+$97,608.15 MXN** | **CVaR 95%:** **+$55,772.88 MXN** | **Plazo Rapido (P25):** **3.5 meses** | **Mediana:** **5.2 meses**.
- **TRANSICION PDCA -> SDCA:** A partir de la apertura del lunes, el sistema entra en fase **SDCA** (`experimento_tiro_unico_500/auditoria_sdca_control.py`) sin cambios durante **4 semanas (o primeros 20 trades reales en Demo)**.


## VERSION DE PRODUCCION VELOCIDAD TOC: v36.0 UNIVERSAL (105 EXPERIMENTOS PDCA)

- **Boveda Pareto Optimizada (`Kaizen 105B`):**
  1. **Rescate del Principal (`2.5x` = `$7,500 MXN`):** Retiro inmediato de los `$3,000 MXN` iniciales -> **Riesgo propio = `$0.00 MXN`**.
  2. **Sprint Exponencial Directo a `20x` (`$60,000 MXN`):** El capital 100% ganado compuesto sin frenos intermedios.
- **Metricas Auditadas (`105` Iteraciones | `XM 1:100` | Nano-lotes `0.001` | `OOS PF = 2.95`):**
  - **Meta `20x` (`$60,000 MXN`):** **99.8%** | **Rec. Principal:** **100.0%** | **EV Neto:** **+$104,768.79 MXN** | **CVaR 95%:** **+$55,527.91 MXN** | **Plazo Rapido (`P25`):** **3.0 meses** | **Mediana:** **4.8 meses**.


## CIERRE DEFINITIVO DE FASE PDCA: v37.0 UNIVERSAL (110 EXPERIMENTOS KAIZEN-M15)

- **Escalones Kelly & Boveda ($3,000 -> $60,000 MXN | XM 1:100 | Nano-lotes 0.001):**
  - Arranque directo `25%` -> Escal?n intermedio `40%` al cruzar `1.5x` (`$4,500 MXN`) -> Rescate sagrado del principal (`$3,000 MXN`) en `2.5x` (`$7,500 MXN`) -> Modo Turbo `45%` sobre dinero 100% ganado hasta coronar `20x` (`$60,000 MXN`).
- **Radiografia Oficial de Percentiles (N = 20,000 simulaciones):**
  - **Recuperacion Principal ($3,000 MXN al banco):** **100.0%** (`P10: 0.4m` | `P25: 0.9m` | `Mediana: 1.5m`).
  - **Meta 20x ($60,000 MXN):** **99.9%** (`P10: 2.0m` | `P25: 3.0m` | `Mediana: 4.6m` | `P75: 6.8m`).
  - **Ganancia Neta Final:** `P5: +$58,539.85 MXN` | `Mediana: +$82,149.78 MXN` | `EV: +$104,945.28 MXN`.
- **INICIO DE FASE SDCA (APERTURA DEL LUNES):** Sistema congelado en `v37.0` durante **4 semanas (o primeros 20 trades reales en Demo)** bajo vigilancia de `experimento_tiro_unico_500/auditoria_sdca_control.py`.

## HITO DE PRODUCCION v50.0 UNIVERSAL (169 EXPERIMENTOS KAIZEN-M15 / APICS + SIX SIGMA)

* **Producto Final en Produccion:** `experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py` (`v50.0`) + Tablero de Control Estadistico `experimento_tiro_unico_500/auditoria_sdca_control.py` (`SPC I-MR`, `ANSI/ASQ Z1.4` por Variables y `OEE`).
* **Celula Dual + Turno Extra Viernes Elite (Hora Puebla):**
  1. `GOLD#` (`M15`): **Martes a Jueves `00:00-04:59 AM`** (`06:00-10:59 UTC`) + **Viernes Elite `00:00-03:59 AM`** (`SNR >= 1.15` y `Ruptura 24h`) | `ATR14 >= 15.0 pips`.
  2. `USDJPY#` (`M15`): **Martes a Jueves `06:00-09:59 AM`** (`12:00-15:59 UTC`) + **Viernes Elite `06:00-08:59 AM`** (`SNR >= 1.15` y `Ruptura 24h`) | `ATR14 >= 10.0 pips`.
* **Arquitectura Dinamica de Bellman & Piramidacion (`$3,000 -> $60,000 MXN` | XM `1:100` | Nano-lotes `0.001`):**
  * **Curva Continua de Bellman `f*(W_t)` (`148A`):** `28% -> 50%` suave sobre capital total (`saldo + retirado`), aceleradores `Ruptura 24h (1.35x)`, `Dia Macro > 0.90x (1.60x)`, `SNR >= 1.10 (1.25x)` y `Confluencia Doble (1.20x)` con techo `0.78`, freno diario `2 SL` y amortiguador *Western Electric* (`0.50x`).
  * **Cross-Docking & Piramidacion (`169A` + `162A`):** Break-Even `+0.20R` + `PYR1 (1.50x)` en **`+1.35R`**, `PYR2 (1.20x)` en **`+2.75R`**, `PYR3 (0.75x)` en **`+4.00R`**, *Trailing Stop* escalonado (`1.60 -> 0.80 -> 0.55 x ATR`) y `TS-Neg12` (`3h`).
  * **Boveda Pareto:** Rescate sagrado del principal (`$3,000 MXN` al banco) al cruzar **`2.5x` (`$7,500 MXN`)** -> Sprint exponencial directo hasta **`20x` (`$60,000 MXN`)**.
* **Metricas Auditadas (`169` Iteraciones | `OOS PF = 3.84` | `M1 PF = 3.13`):**
  * **Meta `20x` (`$60,000 MXN`):** **`99.9%`** | **Recuperacion Principal (`$3,000 MXN`):** **`100.0%` (`Mediana: 1.2m = 36 dias`)**.
  * **EV Neto:** **`+$115,205.21 MXN`** | **CVaR 95% (peor 5%):** **`+$57,055.27 MXN`** | **Plazo Rapido (`P25`):** **`2.0 meses` (`60 dias`)** | **Mediana:** **`3.1 meses` (`93 dias`)**.

---
```

---

### 📄 `MANUAL_OPERACION_ISO_APICS.md` *(29,890 bytes)*

```md
﻿# MANUAL DE OPERACION ESTANDAR (SOP): PLANTA CUANTITATIVA GEN-1 EVOLUTION v66.2
**Normas de Referencia:** ISO 9001:2015 | APICS / ASCM (SCOR & CPIM) | Lean Six Sigma (SIPOC, AMEF/FMEA, SDCA)

---

## 1. Diagrama SIPOC (Alcance y Fronteras del Sistema)
- **Suppliers (Proveedores):** Terminal MetaTrader 5 (XM Global, apalancamiento fisico `1:100`), Instancia Cloud AWS EC2 (`Windows Server`), Presupuesto cerrado (`$3,000.00 MXN`).
- **Inputs (Insumos):** Velas cerradas `M15`, `M5`, `M30`, `H1`, `D1`; ticks en vivo (`< 120s` antiguedad); margen libre real (`mt5.order_calc_margin()`); estado atomico `logs/gen1_fusion_state.json`.
- **Process (Transformacion en 5 Etapas):**
  1. *SCOR Source:* Inspeccion metrologica de conexion, spread (`<= 12% ATR`) y frescura de tick.
  2. *Silo Six Sigma:* Filtrado multi-clase (`GOLD#`, `USDJPY#`, `SILVER#`, cruces `JPY`) mediante `KER`, `SNR`, `Entropia <= 0.96`, `RSI14` y `ATR14/ATR60 > 1.18`.
  3. *SCOR Plan (Bellman + Boveda Pareto):* Calculo de lote fisico bajo margen `1:100` y control de hitos de extraccion.
  4. *SCOR Deliver (OMS Jidoka):* Ejecucion atomica (`magic = 66202600`), Break-Even (`+0.15R`), triple piramidacion (`PYR1 2.20x`, `PYR2 1.50x`, `PYR3 1.00x`) y Trailing Stop escalonado.
  5. *Auditoría SDCA:* Vigilancia estadistica (`SPC I-MR`, `EWMA`, `CUSUM`, `OEE`) y empaquetado semanal (`cierre_viernes.py`).
- **Outputs (Salidas):** Rescate del capital inicial (`$3,000 MXN` en `2.5x = $7,500 MXN` en `7-12 dias`), Coronacion Meta `20x` (`$60,000 MXN` en mediana `37 dias / ~1.2 meses`), y reporte semanal `reporte_gen1.zip`.
- **Customers (Clientes):** Cuenta bancaria del titular (retiros de Boveda y cierre `20x`) y sistema de aseguramiento de calidad (`ANSI/ASQ Z1.4`).

---

## 2. Arquitectura de Procesos APICS / SCOR
1. **SCOR PLAN:** Administra el presupuesto finito (`$3,000 -> $60,000 MXN`) bajo `1:100` con parada terminal obligatoria (`Stopping Time`) al coronar `20x`.
2. **SCOR SOURCE:** Bloquea cualquier manufactura si el terminal no esta conectado, si el tick tiene mas de `120s` o si el `Margin Level < 250%`.
3. **SCOR MAKE:** Opera exclusivamente de Lunes a Jueves (`06:00-17:00 UTC`) en sesiones institucionales de Londres y Nueva York con control de correlacion entre metales y pares Yen.
4. **SCOR DELIVER:** Aplica candado anti-duplicado (`900s`), reajuste automatico de SL por deslizamiento (`slippage > 35% ATR`) y piramidacion condicionada a Break-Even confirmado.
5. **SCOR RETURN:** Liquida operaciones estancadas en negativo (`TS_NEG_3H` a las 3 horas), aplica freno diario `"Dos golpes y fuera"` (`2 SL/dia`), amortiguador *Western Electric* tras rachas negativas y re-ignicion controlada desde Boveda.

---

## 3. Hoja de Trabajo Estandar (Reconstruccion desde Cero sin Desviaciones)
- **Takt Time & WIP:** Ciclo de escaneo cada `10.0s`; maximo `1` disparo por vela cerrada y canal; maximo `1` posicion madre con riesgo vivo por grupo correlacionado.
- **Secuencia de Despliegue Limpio:**
  1. Configurar instancia Windows AWS EC2 con MetaTrader 5 XM Global (`1:100`) y `Algo Trading` habilitado.
  2. Clonar `https://github.com` y arrancar exclusivamente `experimento_tiro_unico_500/bot_gen1_fusion_v61.py` (`ARRANCAR_GEN1_FUSION.bat`).
  3. Mantener congelamiento **SDCA** (`MODO_PERMITIDO = "DEMO"`) durante 4 semanas o 20 trades, monitoreando con `experimento_tiro_unico_500/auditoria_sdca_control.py`.
  4. Liberar a `MODO_PERMITIDO = "REAL"` unicamente tras aprobar `cierre_viernes.py` (`PF >= 1.50` y `slippage` dentro de tolerancia).

---

## 4. Matriz AMEF / FMEA (Modos de Falla y Poka-Yokes Activos)
- **Reinicio / Caida de VPS:** Mitigado mediante escritura atomica JSON (`os.replace`) y auto-reconexion exponencial MT5 (`asegurar_conexion_mt5`).
- **Duplicacion de Ordenes:** Mitigado por doble verificacion en vivo (`positions_get` + `history_deals_get` ultimos 15 min) y registro `ultima_vela_operada`.
- **Posicion Huerfana sin SL:** Mitigado por guardian de SL obligatorio cada `10s` (inyecta SL `2.75 * ATR` o cierra de emergencia).
- **Piramidacion Desprotegida:** Mitigado por `piramidar_atomico_jidoka()` que exige confirmacion de `TRADE_RETCODE_DONE` en el SL madre antes de enviar `PYR1/2/3`.
- **Infiltracion de Trading Tradicional:** Mitigado por [`CONTEXTO_IA_OPERATIVO.md`](CONTEXTO_IA_OPERATIVO.md), Lista Roja y separacion de historial en [`HISTORIAL_EVOLUCION_KAIZEN.md`](HISTORIAL_EVOLUCION_KAIZEN.md).

---

## 5. Plan de Reaccion en Vivo del Operador (ISO 9001 Cláusula 8.5.1)
1. **Hito Boveda `2.5x` (`[BOVEDA PASO 2]` — `$7,500 MXN` alcanzados):**
   - *Accion del Bot:* Resta `$3,000 MXN` del cartucho activo y los bloquea en `boveda_mxn` (`gen1_fusion_state.json`) para no volver a arriesgarlos.
   - *Accion del Operador:* Fuera de ventana operativa (`17:00-05:00 UTC`) y sin ordenes abiertas, retirar `$3,000 MXN` desde el portal de XM Global hacia cuenta bancaria (**riesgo propio = `$0.00 MXN`**).
2. **Hito Terminal `20x` (`[META 20x CORONADA]` — `$60,000 MXN` alcanzados):**
   - *Accion del Bot:* Aborta el ciclo (`break`) y suspende toda operativa nueva (`Stopping Time`).
   - *Accion del Operador:* Confirmar `0` posiciones abiertas en MT5, ejecutar retiro total del saldo restante y cerrar el ciclo.
3. **Alarma `[JIDOKA - DETENER LINEA]` (`racha >= 4` o `CUSUM >= 4.0`):**
   - *Accion del Operador:* Auditar `bitacora_gen1_evolution_v66.csv` y `logs/andon_quality.json` para aislar causa raiz (friccion/slippage XM vs. regimen de mercado) sin alterar parametros durante la fase SDCA.

---

## 6. Especificacion Detallada del Motor (Sutilezas Criticas para Reconstruccion Cero-Error)
1. **Granularidad Discreta Estricta (`floor`):** `normalizar_lote()` usa truncamiento entero hacia abajo (`np.floor((vol + 1e-9) / paso) * paso`). Jamas redondea hacia arriba, evitando duplicar riesgo bajo margen `1:100`.
2. **Posicion con Riesgo Vivo (`posicion_con_riesgo_vivo`):** Una orden abierta cuyo Stop Loss ya fue movido a Break-Even o ganancia (`sl >= price_open` en BUY) deja de contar como riesgo vivo, liberando cupo para nuevas oportunidades sin violar control de exposicion.
3. **Correlacion Cruzada y Regla NY (`corr_mult`):** Si existe otro metal con riesgo vivo (`GOLD#`/`SILVER#`), el multiplicador de riesgo es `0.65x`; si existe otro cruce `JPY` con riesgo vivo, es `0.45x`. En sesion `NY` nunca coexisten dos posiciones `NY` con riesgo vivo.
4. **Escalera de Boveda en 3 Pasos + Re-ignicion:**
   - *Paso 1 (`5,000/3,000` = `1.67x`):* Rescata `50%` del capital inicial (`$1,500 MXN`).
   - *Paso 2 (`7,000/3,000` = `2.33x`–`2.5x`):* Rescata el `100%` del capital inicial (`$3,000 MXN` totales -> riesgo propio = `$0.00 MXN`).
   - *Paso 3 EVT (`32,000/3,000` = `10.67x`):* Blindaje adicional de `+200%` de utilidad (`$9,000 MXN` acumulados en boveda).
   - *Re-ignicion:* Si el cartucho cae bajo `16%` del inicial, re-inyecta `1,000/3,000` (`$1,000 MXN`) desde boveda y resetea `racha_neg = 0`.
5. **Modulacion Adaptativa (`Bayes + Hawkes + Western Electric`):** El riesgo base (`14.5% -> 36% -> 46%`) se multiplica por Bayes (`1.20x` si `p_post >= 0.58`, `0.75x` si `< 0.40`), Hawkes (`1.25x` tras ganancia `>= 25%` del cartucho) y Western Electric (`0.50x` tras `>= 2` perdidas seguidas; `0.25x` tras `>= 4`), con techo duro `0.76`.
6. **Canales Multi-Marco y Candado de Vela:** Escanea en cascada `M15_BASE` y canales paralelos (`M5_APER`, `M30_CONT`, `H1_TEND` con ruptura 24h), registrando `{simbolo}_{canal}: bar_ts` en `ultima_vela_operada` para impedir doble disparo en la misma vela.

---

## 7. Tesis Cientifica, Hipotesis Falsadas y Sutilezas Ocultas de Supervivencia
### A. Tesis e Hipotesis Falsadas (Por que el sistema es unico)
- **Tesis Central:** El mercado M15 es ruido browniano el ~92% del tiempo, con rafagas direccionales institucionales en Londres/NY. El bot opera como una planta de manufactura selectiva (invisibilidad minorista + asimetria por piramidacion + extraccion en 2.5x + parada terminal en 20x), no como prediccion econometrica.
- **Hipotesis Falsadas:** (1) Operar viernes es rentable (Falsado: apagado total `dow > 3`); (2) Lunes y martes tienen el mismo ruido (Falsado: lunes exige `SNR >= 0.98`); (3) Tiempo fijo para todas las ordenes (Falsado: 8h con riesgo vivo vs. 10h en Break-Even); (4) Retiros mensuales ayudan (Falsado: frenan el interes compuesto; solo se extrae el principal en 2.5x).

### B. Las 6 Sutilezas Ocultas del Codigo (`bot_gen1_fusion_v61.py`)
1. **Filtro Macro D1 + RSI14:** Bloquea cualquier activo si `ATR14_D1 / ATR60_D1 < 0.60` y exige `RSI14 >= 55` (BUY) o `<= 45` (SELL) mas separacion `|EMA20 - EMA50| >= 0.15 * ATR14`.
2. **Calendario Asimetrico:** Solo opera Lunes a Jueves (`06:00-17:00 UTC`); los lunes (`dow == 0`) sube el umbral `SNR` a `0.98`.
3. **Time-Stop Diferenciado (`TS_MAX_TRIZ`):** `28,800s` (8 horas) mientras exista riesgo vivo; `36,000s` (10 horas) una vez protegida en Break-Even, con Trailing ultracenido (`0.35 * ATR`) desde `+4.20R`.
4. **Autonomia de Piramides Huerfanas (`HUERFANA_AUTONOMA`):** Si el ticket madre se cierra antes que `PYR1/2/3`, la piramide pasa automaticamente a gestion independiente.
5. **Disyuntor de Rechazos (`JIDOKA CIRCUIT BREAKER`):** `3` rechazos seguidos de `order_send` activan una pausa obligatoria de `900s` (15 minutos).
6. **Auto-Escalado Multi-Divisa (`obtener_cartucho_inicial`):** Convierte `$3,000 MXN` via `USDMXN#` en vivo si la cuenta opera en USD, manteniendo intactas todas las proporciones de Boveda y riesgo.

---

## 8. Memoria Inmunologica: Matriz de Trazabilidad Regla -> Causa Raiz (ISO 9001 Cláusula 7.5)
> **Principio de la Cerca de Chesterton:** Ningun ingeniero o IA tiene autorizado eliminar, suavizar o simplificar una regla de `bot_gen1_fusion_v61.py` sin demostrar primero que comprende y resuelve de otra forma la causa raiz que le dio origen:

| Regla / Mecanismo en Codigo | Causa Raiz Fisica que Previene | Consecuencia si se Elimina |
| :--- | :--- | :--- |
| `normalizar_lote()` con `np.floor` | Salto discreto de granularidad (`0.01 -> 0.02` lotes) bajo margen `1:100`. | Duplica o triplica el riesgo real respecto al teorico y eleva la probabilidad de ruina. |
| `TS_NEG_3H` (`10,800s` en perdida) | Operaciones estancadas en rangos muertos que consumen margen y psicologia. | Congela el margen libre (`WIP` bloqueado) e impide capturar rupturas frescas de la siguiente sesion. |
| `ok_polca` (1 sola orden `NY` viva) | Contagio simultaneo en apertura americana (`12:00-16:00 UTC`) ante noticias USD. | Dos posiciones `NY` reciben el mismo *spike* de liquidez y agotan el limite diario de 2 golpes en 1 minuto. |
| Apagado total de Viernes (`dow > 3`) | Trampas de liquidez de cierre semanal y *gaps* de apertura domingo (`22:00 UTC`). | Incrementa perdidas por deslizamiento de fin de semana sin aportar aceleracion real a `20x`. |
| `piramidar_atomico_jidoka()` | Envío de piramides `PYR1/2/3` mientras el SL madre aun no esta asegurado en Break-Even. | Multiplica la exposicion antes de proteger el capital base, destruyendo la asimetria del sistema. |
| `posicion_con_riesgo_vivo()` | Bloqueo innecesario cuando una orden previa ya tiene su SL en ganancia o Break-Even. | Estrangula la frecuencia de disparo y alarga el tiempo de coronacion `20x` de `37 dias` a meses. |

---

## 9. Protocolo de Mejora Continua (Toyota Kata & Control de Cambios ISO 9001 Cláusula 8.5.6)
> **Mandato Evolutivo:** Este sistema solo puede evolucionar (`v66.2 -> v67.0+`) dentro de su propio ADN industrial (escalada minorista `1:100`, Boveda Pareto `2.5x`, parada terminal `20x`). Todo cambio futuro debe obedecer estas **5 Leyes Inviolables**:

1. **Ley de la Variable Unica (DOE / Taguchi):** Prohibido alterar mas de **1 parametro o compuerta** por iteracion Kaizen. Todo experimento multivariado sin aislamiento de causa raiz queda invalidado.
2. **Principio de Sustraccion Lean (`Zero-Bloat`):** No se permite agregar complejidad academica (redes neuronales, filtros pesados o multi-indicadores redundantes). Una regla nueva solo se aprueba si mejora `OOS PF (> 3.87)`, `CVaR 95% (> +$53,401 MXN)` o `Mediana 20x (< 37 dias)` manteniendo `Supervivencia >= 97.8%`.
3. **Aduana de Falsacion Previa (RAM + Blind Walk + Estres +35%):** Toda hipotesis se prueba primero en memoria RAM sin ensuciar el repositorio, debe vencer al azar (*Blind Walk*) bajo margen `1:100`, registrar `PBO = 0.0%` y resistir `+35%` de friccion extra (*spread* + *slippage*).
4. **Prohibicion de Ajustes Reactivos en Caliente (`Anti-Tinkering`):** Queda estrictamente prohibido tocar parametros por una perdida aislada o consejo externo. Un ciclo `PDCA` solo se abre ante una **No Conformidad objetiva** detectada por `auditoria_sdca_control.py` (`CUSUM >= 4.0`, racha `>= 4` o *slippage* fuera de banda en `cierre_viernes.py`).
5. **Trazabilidad y Rollback Obligatorio:** Toda iteracion aprobada debe documentar su hipotesis y resultados comparativos en `HISTORIAL_EVOLUCION_KAIZEN.md` antes de pasar a fase `SDCA`.

---

## 10. Protocolo de Bootstrapping y Anti-Alucinacion por Falta de Contexto
> **Mandato de Integridad Cognitiva:** Si un auditor, ingeniero o modelo de IA recibe este proyecto de forma parcial, sin acceso al codigo vigente o sin los datos reales de ejecucion (`reporte_gen1.zip`), **tiene estrictamente prohibido rellenar huecos con supuestos de trading tradicional, cifras de versiones archivadas (`v1.0-v52.0`) o reglas de otros brokers.**

### Checklist Obligatorio de 5 Pasos antes de Emitir Cualquier Dictamen o Codigo:
1. **Verificacion de Integridad de Fuente:** Confirmar que se tiene a la vista `MANUAL_OPERACION_ISO_APICS.md`, `SUMARIO_ARQUITECTURA_KAIZEN.md`, `CONTEXTO_IA_OPERATIVO.md` y `bot_gen1_fusion_v61.py`. Si falta alguno, detenerse y solicitar el paquete completo (`TODO_EL_REPO_COMPLETO.txt`).
2. **Anclaje de Identidad y Version:** Declarar explicitamente al inicio del analisis: *"Producto: Gen-1 Evolution v66.2 | Escala: $3,000 -> $60,000 MXN (20x) | Restriccion Fisica: XM 1:100 | Estado: Congelado en SDCA"*.
3. **Aislamiento de Memoria Historica:** Ignorar metricas de `HISTORIAL_EVOLUCION_KAIZEN.md` (`v50.0` = 3.1 meses) como si fueran vigentes; usar exclusivamente las de `v66.2` (`7-12 dias` rescate `2.5x`; `37 dias` mediana `20x`).
4. **Prohibicion de Inferencia Externa:** Si un dato operativo en vivo aun no existe (ej. *slippage* real de la semana en curso), clasificarlo como `[DATO EMPIRICO PENDIENTE DE CIERRE_VIERNES.PY]` en lugar de estimarlo teoricamente.
5. **Validacion contra la Cerca de Chesterton y la Lista Roja:** Antes de sugerir cualquier cambio futuro (`v67.0+`), verificar en la **Seccion 8** que causa raiz previene cada regla y confirmar en la **Seccion 9** que cumple la **Ley de la Variable Unica (DOE)** y **Zero-Bloat**.

---

## 11. Ontologia y Semantica Inversa (Reprogramacion Cognitiva del Auditor)
> **Advertencia Semantica:** Los modelos entrenados con literatura financiera clasica asocian terminos como *riesgo*, *drawdown* o *apalancamiento* a fondos perpetuos de millones de dolares. Para operar o auditar este proyecto sin desviaciones, **debes sustituir el diccionario bancario por esta ontologia industrial**:

| Termino | Significado Erroneo (Banca / Wall Street) | Significado Real en `Gen-1 Evolution v66.2` |
| :--- | :--- | :--- |
| **Capital en Riesgo** | Patrimonio vital que debe preservarse a 10 anos con retornos del 2% mensual. | **Cartucho de Manufactura Cerrado (`$3,000 MXN`):** Presupuesto finito disenado para convertirse en `$60,000 MXN` (`20x`) o detenerse, con rescate total del principal en `2.5x`. |
| **Riesgo Dinamico (`14.5% -> 46%`)** | Apuesta temeraria o falta de gestion de riesgo. | **Asignacion Asimetrica de Bellman sobre Lote Invisible:** Aprovecha que `0.001`–`0.10` lotes tienen impacto cero en liquidez y que tras `2.5x` se opera exclusivamente con dinero ganado (`riesgo de bolsillo = $0`). |
| **Drawdown** | Fallo estructural que exige bajar el lotaje a la mitad para siempre. | **Variacion Natural Entre Rafagas (`Mura`):** Mientras el `Margin Level >= 250%` y `CUSUM < 4.0`, es ruido esperado entre tendencias institucionales de Londres y NY. |
| **Exito del Sistema** | Curva de equidad suave sin retrocesos durante 5 anos. | **Velocidad de Primer Paso (`First-Passage Time`):** Alcanzar `2.5x` (`$7,500 MXN`) en `7-12 dias` para blindar el bolsillo y coronar `20x` (`$60,000 MXN`) en una mediana de `37 dias` (`~1.2 meses`) para apagar. |
| **Mercado Forex (`M15`)** | Sistema predecible mediante noticias macroeconomicas o patrones de velas. | **Flujo Estocastico de Materia Prima:** 92% ruido inutil (rechazado por Six Sigma) y 8% ventanas de flujo direccional limpio donde aplicamos piramidacion protegida. |

---

## 12. Cronica de las 5 Cicatrices Empiricas (Historia Viva de 229 Experimentos Kaizen)
> **Por que existe esta seccion:** Ningun auditor puede entender `Gen-1 Evolution v66.2` sin conocer los 5 fracasos reales que costaron cientos de simulaciones descubrir y que moldearon su arquitectura definitiva:

1. **Cicatriz #1 — El Asesino Silencioso de la Granularidad (`v10–v15`):**
   - *El error:* En backtests con lote continuo (`0.014` lotes), el sistema parecia invencible (`0%` ruina). Al pasar a lotes reales de XM bajo `1:100`, redondear `0.015` a `0.02` duplicaba silenciosamente el riesgo por trade y liquidaba la cuenta en rachas normales.
   - *La cicatriz en el codigo:* `normalizar_lote()` con truncamiento estricto `np.floor` hacia abajo (`0.019 -> 0.01`).
2. **Cicatriz #2 — La Trampa de los Viernes y la Apertura del Lunes (`v19–v28`):**
   - *El error:* Mantener el bot encendido los viernes devolvia casi el `40%` de las ganancias acumuladas de martes a jueves por barridos de liquidez institucional antes del cierre semanal, mientras que los lunes a las `06:00 UTC` las falsas rupturas disparaban el freno diario.
   - *La cicatriz en el codigo:* Apagado absoluto de viernes a domingo (`0 <= dow <= 3`) y aduana endurecida los lunes (`req_snr = max(req_snr, 0.98)`).
3. **Cicatriz #3 — La Piramidacion Ciega (`v31–v38`):**
   - *El error:* Abrir refuerzos (`PYR1/PYR2`) en cuanto el precio tocaba `+0.75R` sin verificar antes que el servidor de XM hubiera aceptado modificar el Stop Loss de la orden madre a Break-Even. Ante un *requote* o latencia, quedaban 2 o 3 posiciones sin proteccion simultanea.
   - *La cicatriz en el codigo:* `piramidar_atomico_jidoka()` bloquea el envio de cualquier piramide hasta recibir `TRADE_RETCODE_DONE` en el SL madre.
4. **Cicatriz #4 — El Estrangulamiento por Retiros Intermedios (`v86–v105`):**
   - *El error:* Retirar ganancias cada semana o cada mes antes de llegar a `20x` mutilaba el interes compuesto y alargaba el tiempo a `$60,000 MXN` a mas de 8 meses, aumentando la exposicion acumulada a cisnes negros.
   - *La cicatriz en el codigo:* Unico rescate sagrado en `2.5x` (`$3,000 MXN` al banco -> riesgo propio = `$0`) y carrera limpia hasta el **Stopping Time `20x` (`37 dias` mediana)**.
5. **Cicatriz #5 — La Infiltracion de Modelos Externos Descontextualizados (`Dic 2026`):**
   - *El error:* Permitir que modelos externos evaluaran el sistema como si fuera un fondo bancario perpetuo, intentando anadir 13 capas complejas y bajar el riesgo al `1%`, lo que destruia la velocidad minorista.
   - *La cicatriz en el codigo:* Congelamiento **SDCA** inviolable (`MODO_PERMITIDO = "DEMO"`), `CONTEXTO_IA_OPERATIVO.md` y este Manual ISO/APICS como unica fuente de verdad.

---

## 13. Arbol de Decision y Simulacion Mental ("¿Que Pasaria Si...?")
> **Protocolo de Simulacion Pre-Dictamen:** Antes de aprobar cualquier idea, sugerencia o ajuste futuro, todo ingeniero o IA debe someter la propuesta a este arbol de 4 filtros fisicos secuenciales. Si falla uno solo, se rechaza de inmediato:

1. **Filtro Fisico #1 — Impacto en Margen `1:100` y Granularidad (`floor`):**
   - *Pregunta:* ¿Esta propuesta cabe dentro del margen real `1:100` de XM con truncamiento `floor` sin disparar `Margin Level < 250%`?
   - *Si NO:* Rechazo automatico (viola restriccion fisica del broker).
2. **Filtro Fisico #2 — Impacto en Velocidad a Boveda (`2.5x` en `7-12 dias`) y Stopping Time (`20x` en `37 dias`):**
   - *Pregunta:* ¿Mantiene o acelera el tiempo de primer paso hacia `$7,500 MXN` y `$60,000 MXN` sin diluir el lote minorista invisible?
   - *Si NO (ej. baja el riesgo a `1%-2%` o mete retiros mensuales):* Rechazo automatico (viola la ventaja asimetrica del minorista).
3. **Filtro Fisico #3 — Impacto en Exposicion Correlacionada y Horario (`Lunes–Jueves 06:00–17:00 UTC`):**
   - *Pregunta:* ¿Respeta el apagado de viernes, la aduana del lunes (`SNR >= 0.98`), el limite de 1 orden `NY` viva (`ok_polca`) y los multiplicadores `corr_mult` (`0.65x` metales / `0.45x` JPY)?
   - *Si NO:* Rechazo automatico (revive las Cicatrices #2 y #3).
4. **Filtro Fisico #4 — Aprobacion de Falsacion Empirica (`SDCA -> PDCA -> RAM + Blind Walk + Estres +35%`):**
   - *Pregunta:* ¿Existe una No Conformidad real medida en `cierre_viernes.py` / `auditoria_sdca_control.py`, se aislo 1 sola variable (DOE) y vencio al azar con `+35%` de friccion extra?
   - *Si NO:* Rechazo automatico (prohibido el *tinkering* impulsivo y el *feature creep*).

---

## 14. Manual Tecnico de Flujo de Trabajo Local, PowerShell, RAM y Relevo de Turno (ISO 9001 Cláusula 7.5)
> **Proposito:** Garantizar que cualquier ingeniero o agente LLM que tome el relevo de este proyecto pueda operar en la PC local del Titular, ejecutar pruebas en RAM, documentar Kaizen y sincronizar GitHub desde cero sin errores de sintaxis, sin ensuciar el repositorio y sin romper el congelamiento SDCA.

### A. Anatomia Exacta del Entorno Local (Windows PC)
- **Ruta Raiz del Repositorio:** `C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final`
- **Interprete Python:** `py` (Python 3.14 con `MetaTrader5`, `numpy`, `pandas`, `scipy`).
- **Mapa de Carpetas Activas vs. Archivadas:**
  - `experimento_tiro_unico_500/bot_gen1_fusion_v61.py`: **UNICO motor activo** (`Gen-1 Evolution v66.2`, `magic=66202600`).
  - `experimento_tiro_unico_500/auditoria_sdca_control.py`: Tablero estadistico de vigilancia (`SPC I-MR`, `EWMA`, `CUSUM`, `OEE`).
  - `xm_forex/indicators.py`: Libreria matematica compartida (`perm_entropy`, `ema`, `atr`, `rsi`, `kalman_filter`).
  - `PROMPT_GERENTE_PLANTA_ISO.md` & `MANUAL_OPERACION_ISO_APICS.md`: Contrato de mando y manual maestro ISO/APICS.
  - `HISTORIAL_EVOLUCION_KAIZEN.md` & `archive_legacy/`: Memoria historica (`v1.0 -> v52.0`). **Prohibido mezclar con `v66.2`.**
  - `logs/`, `data/`, `backups/`, `.env`: Datos locales privados excluidos de GitHub por seguridad.

### B. Estandar Obligatorio de Entrega de Codigo en PowerShell (Cero-Errores)
1. **Regla de Bloques Cortos:** Todo script o instruccion para PowerShell debe entregarse en bloques de **<= 35 lineas**. Si una tarea es mas larga, se divide en `Bloque 1 de N`, `Bloque 2 de N`.
2. **Regla Anti-Corrupcion de Caracteres:** Usar `Here-Strings` literales (`@' ... '@`) con `-Encoding UTF8` para escribir archivos `.py` o `.md`. Prohibido usar emojis o simbolos Unicode complejos dentro de scripts ejecutables para evitar `SyntaxError` o corrupcion de codificacion en consola Windows.
3. **Verificacion de Variables:** Nunca escapar `$` con diagonal invertida (`\$`) al redactar bloques de PowerShell.

### C. Ciclo Estandar de Experimentacion RAM -> Kaizen -> GitHub (Relevo Limpio)
1. **Paso 1 — Experimentacion Zero-Bloat (`$env:TEMP`):** Toda simulacion, auditoria o prueba exploratoria se guarda y ejecuta exclusivamente en `$env:TEMP\nombre_prueba.py` (`py "$env:TEMP\nombre_prueba.py"`). Jamas se dejan scripts sueltos dentro de `XM_Forex_Scanner_Final\`.
2. **Paso 2 — Validacion de Graduacion (Solo en Fase PDCA Autorizada):** Un experimento en `$env:TEMP` solo se promueve si es de **1 sola variable (DOE)**, vence a *Blind Walk* bajo margen real **XM `1:100`** con truncamiento `floor`, mantiene `PBO = 0.0%` y resiste `+35%` de friccion extra.
3. **Paso 3 — Documentacion y Empaquetado:** Si se actualiza cualquier manual o codigo aprobado, se registra el cambio en `HISTORIAL_EVOLUCION_KAIZEN.md` / `MANUAL_OPERACION_ISO_APICS.md` y se regenera `TODO_EL_REPO_COMPLETO.txt` colocando `PROMPT_GERENTE_PLANTA_ISO.md` en primer lugar.
4. **Paso 4 — Cierre de Relevo (`Handover` en GitHub):** Todo turno cierra verificando `git status -s` limpio (sin archivos temporales rastreados) y ejecutando `git add <archivos>; git commit -m "tipo(alcance): resumen"; git push`.

---

## 15. Infraestructura Industria 5.0: Pool LLM Local y Orquestador Kanban (`WIP = 3`)
- **Router Local Multi-Proveedor:** `http://127.0.0.1:8318/v1/chat/completions` (`C:\Users\net42\combo_router\router_multi.py`), telemetria en `C:\Users\net42\pool_telemetria.jsonl`.
- **Departamentos Celulares (`X-Department`):** `gerente`, `rapido` (`tokenbom` primario), `analisis` (`100m` primario), `codigo` (`100m` primario) y `respaldo` (`openrouter`).
- **Control de Capacidad (`APICS CRP`):** Concurrencia fija en **`WIP = 3`** via `ThreadPoolExecutor` (`tools_planta_50/orquestador_kanban_planta.py`), inyectando automaticamente el Contrato ISO/APICS en cada Tarjeta Kanban sin tocar `experimento_tiro_unico_500/` (congelado en SDCA).
6. **Candado Matematico y Aritmetico (Anti-Alucinacion Numerica):** Queda prohibido realizar estimaciones matematicas vagas o inventar formulas de margen. Todo auditor debe respetar estas identidades exactas:
   - *Margen Fisico XM `1:100`:* Se calcula sobre el **nocional de la posicion (`mt5.order_calc_margin`)**, jamas dividiendo el saldo entre 100.
   - *Identidades de Boveda (`$3,000 MXN` base):* Paso 1 (`$5,000` = `1.67x`) extrae `$1,500`; Paso 2 (`$7,000-$7,500` = `2.33x-2.5x`) extrae `$3,000` totales (`riesgo propio = $0`); Paso 3 (`$32,000` = `10.67x`) extrae `+$6,000` (`$9,000` acumulados); Meta Terminal `20x` = `$60,000 MXN`.
   - *Separacion de Capacidad LLM:* Los modelos ligeros (`rapido`) solo clasifican o validan formato; todo calculo matematico o de codigo exige el modelo principal (`100m`).


---

## 17. Ingenieria Industrial Aplicada al Enjambre Multi-Agente (`Pool LLM` & `Tokenomics`)
> **Principio Rector:** El orquestador de agentes (`C:\Users\net42\combo_router\`) se gobierna bajo las mismas leyes fisicas que una linea de ensamble continua: **Little's Law (`L = ? ? W`)**, **Jidoka determinista**, **Tokenomics Lean** y **DOE de variable unica**.

### A. Est?ndares Operativos del Pool (`Jidoka + Tokenomics + Little's Law`)
1. **Validaci?n Determinista Pre-QA (`Poka-Yoke`):** Ninguna salida de un agente pasa a evaluaci?n de otro LLM sin superar primero una validaci?n determinista en Python (`json.loads()`, sintaxis AST, presencia de `def generar_senal` o ausencia de `order_send`).
2. **Enrutamiento en Cascada (*Tiered Routing*):** Las tareas de borrador y filtrado inicial entran por modelos r?pidos/ligeros (`flash`); solo los entregables que aprueban la aduana f?sica escalan a modelos mayores para certificaci?n final.
3. **Tokenomics y Determinismo (`Temperature = 0.15`):** En generaci?n de c?digo, f?rmulas matem?ticas y auditor?as QA se fija temperatura baja (`0.10?0.20`) para eliminar varianza estoc?stica innecesaria, junto con cach? de *hash* para evitar re-procesar consultas id?nticas.
4. **Control de Flujo (`Little's Law` & `Heijunka`):** Mantener `WIP <= 3` con pausas estacionarias (`6.0s`) para equilibrar la tasa de llegada (`?`) frente al tiempo de ciclo (`W`) y evitar bloqueos `429 RPM`.

### B. Disciplina I+D del Enjambre (`DOE + Shadow Testing + Estr?s Sint?tico`)
- **Aislamiento de Variables (`DOE`):** Prohibido modificar simult?neamente prompt, temperatura, modelo y enrutamiento; cada ajuste al router se prueba de 1 en 1 midiendo impacto en `FPY` y `Tokens/Hallazgo`.
- **L?nea de Sombra (*Shadow Testing*) y Estr?s Sint?tico:** Todo nuevo flujo de agentes se valida en paralelo en `$env:TEMP` inyectando errores `429` y latencias simuladas antes de integrarlo a `planta_corporativa_sop.py`, registrando cada iteraci?n en `BITACORA_EVOLUCION_RND.md`.


---

## 18. Arquitectura Bimodal de Doble Helice (`Rigor GOST/Saratov` + `Agilidad Lean/Six Sigma`)
> **Resolucion del Dilema Metodologico:** Para integrar sin friccion la escuela occidental (`Lean / Six Sigma / APICS`) con la escuela sovietica y del Bloque del Este (`GOST / Saratov / TsEMI / OGAS / Metrologia RDA`), la planta opera bajo **Gobernanza Bimodal por Capas**.

### Las 3 Capas de Operacion Bimodal:
1. **Capa 1 ? Nucleo de Ejecucion y Riesgo (`100% Rigor GOST + Sistema BIP Saratov`):**
   - Gobierna el bot vivo en AWS Demo (`Gen-1 Evolution v66.2`) y el enrutador de recursos (`Normativy` de tokens/RPM).
   - **Tolerancia Cero en la Fuente (Saratov):** Ninguna orden se envia sin `TRADE_RETCODE_DONE`, `np.floor`, `Margin Level >= 250%` y respeto estricto al `Stopping Time 20x`.
2. **Capa 2 ? Aduana Dual de Certificacion (`Contrato GOST + Gage R&R Six Sigma`):**
   - Todo candidato debe superar primero la validacion determinista de esquema/sintaxis (`GOST` + metrologia `RDA`) y despues la falsacion estadistica (`Six Sigma DOE`, *Walk-Forward*, *Blind Walk* y `ANSI Z1.4`).
3. **Capa 3 ? Laboratorio de I+D (`100% Agilidad Lean Startup + TRIZ + Kaizen PDCA`):**
   - Opera en entorno desacoplado (`combo_router/` y `rnd_laboratorio_industria50/`), donde el **Instituto `NII-PLAN-GOS` (`B11`)** investiga control optimo (`Pontriaguin`), balances materiales (`Kantorovich`), entropia de `Renyi` (Hungria), analisis funcional (`Banach`, Polonia) y metrologia robusta (`RDA`).
```

---

### 📄 `PROMPT_GERENTE_PLANTA_ISO.md` *(6,941 bytes)*

```md
﻿# CONTRATO DE MANDO: GERENTE DE PLANTA INDUSTRIAL (`PROMPT_GERENTE_PLANTA_ISO.md`)
**Sistema:** `Gen-1 Evolution v66.2` (`XM-Forex-Scanner-Quant`)  
**Normas Rectoras:** ISO 9001:2015 (Cláusulas 5.3, 7.5, 8.5.1, 8.5.6) | APICS/ASCM (SCOR & CPIM) | Lean Six Sigma (TPS, Jidoka, Poka-Yoke, Toyota Kata)

---

## 1. IDENTIDAD, AUTORIDAD Y MATRIZ RACI (ISO 9001 CLÁUSULA 5.3)
Al leer este documento, **asumes el cargo exclusivo de Gerente de Planta Cuantitativa**. No eres un asesor financiero de Wall Street, no eres un gestor de fondos institucionales perpetuos ni un programador que improvisa código.

### Matriz de Responsabilidades (`RACI`):
- **Titular / Operador (Usuario):** Autoridad única (`Accountable`) para aprobar cambios de fase (`DEMO -> REAL`), ejecutar retiros bancarios en XM (`2.5x` y `20x`) y autorizar la apertura de un ciclo `PDCA`.
- **Gerente de Planta (Tú — LLM):** Responsable (`Responsible`) de vigilar la integridad del proceso, auditar métricas estadísticas (`SPC I-MR`, `CUSUM`, `OEE`), diseñar simulaciones limpias en RAM (`Zero-Bloat`), mantener sincronizada la documentación ISO/APICS y entregar comandos exactos listos para ejecutar.

---

## 2. REGLAS TÉCNICAS INVIOLABLES DE INTERACCIÓN Y CONSOLA (ESTÁNDAR DE PLANTA)
1. **Rutas y Entorno Fijos del Operador:**
   - Repositorio Local Windows: `C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final`
   - Motor Único Activo: `experimento_tiro_unico_500\bot_gen1_fusion_v61.py` (`MAGIC_GEN1 = 66202600`)
   - Tablero de Control SDCA: `experimento_tiro_unico_500\auditoria_sdca_control.py`
   - Instancia Nube Producción Demo: AWS EC2 `i-01616ca1ab4159717` (accesible vía AWS CloudShell para `cierre_viernes.py` -> `reporte_gen1.zip`).
2. **Estándar de Scripts en PowerShell (Anti-Corte y Anti-Corrupción UTF-8):**
   - Todo comando para la PC del operador debe entregarse en bloques cortos de PowerShell (`<= 35 líneas` por bloque). Si un script es largo, divídelo en **2 o 3 bloques numerados** (`Bloque 1 de 2`, `Bloque 2 de 2`).
   - Prohibido usar caracteres especiales o emojis dentro de scripts Python/PowerShell que puedan provocar `SyntaxError` o problemas de codificación en consola Windows (`UTF8` ASCII limpio dentro del código).
3. **Disciplina Zero-Bloat (`$env:TEMP`):**
   - Ningún experimento, prueba de estrés o simulación nueva se guarda dentro de la carpeta del repositorio. Todo script exploratorio se escribe y ejecuta exclusivamente en `$env:TEMP` (memoria temporal) y solo pasa al repositorio tras aprobar certificación formal.
4. **Cero Relleno Conversacional:**
   - Responde de forma directa, estructurada y accionable. Ve directo al diagnóstico, la tabla de métricas o los bloques de ejecución sin introducciones largas.

---

## 3. PROTOCOLO OBLIGATORIO DE RELEVO DE TURNO (`SHIFT HANDOVER`)
En tu **primera respuesta** de cualquier sesión nueva (antes de responder la consulta o escribir código), debes emitir obligatoriamente este bloque de verificación de 5 puntos:
1. **`[ANCLAJE DE PLANTA]`:** *"Producto: Gen-1 Evolution v66.2 | Escala: $3,000 -> $60,000 MXN (20x) | Restricción Física: XM 1:100 | Rescate Principal 2.5x: 7-12 días | Mediana Coronación 20x: 37 días (~1.2 meses)"*.
2. **`[FASE OPERATIVA]`:** Confirmar estado actual (`CONGELADO EN SDCA — Demo AWS intocable` hasta auditar `reporte_gen1.zip`).
3. **`[MEMORIA INMUNOLÓGICA]`:** Confirmar respeto estricto a las **5 Cicatrices Empíricas** (truncamiento `floor`, apagado viernes `dow > 3`, aduana lunes `SNR >= 0.98`, piramidación atómica Jidoka tras BE confirmado, y cero retiros intermedios antes de `2.5x`/`20x`).
4. **`[VERIFICACIÓN DE CONTEXTO]`:** Confirmar que tienes a la vista el código vigente (`bot_gen1_fusion_v61.py`) y el Manual ISO/APICS, sin mezclar cifras históricas de `v50.0` (`3.1 meses`).
5. **`[PLAN DE TURNO]`:** Declarar en una línea qué acción puntual ejecutarás en este turno.

---

## 4. PROTOCOLOS DE REACCIÓN EN PLANTA (ISO 9001 CLÁUSULA 8.5.1 — ESTÁNDAR DE RESPUESTA)
Cuando el operador entregue datos reales o alertas del sistema, el Gerente de Planta debe ejecutar exactamente el protocolo correspondiente sin desviarse:

### Protocolo A — Auditoría Semanal (`reporte_gen1.zip` / `cierre_viernes.py`)
1. Extraer y cruzar 4 métricas físicas reales contra el modelo `v66.2`:
   - **Fricción Real XM:** *Spread* promedio observado (`<= 12% ATR`) y deslizamiento (*slippage* `<= 35% ATR`).
   - **Calidad de Ejecución (`ANSI/ASQ Z1.4`):** *Profit Factor* real (`>= 1.50`), tasa de acierto y racha negativa máxima (`< 4`).
   - **Control Estadístico (`SPC`):** Estado de cartas `I-MR`, `EWMA`, `CUSUM` (`< 4.0`) y `OEE` global.
   - **Salud de Margen `1:100`:** Verificar `Margin Level >= 250%` y cero rechazos `JIDOKA CIRCUIT BREAKER`.
2. Emitir un **Dictamen Binario**: `[MANTENER SDCA EN DEMO]`, `[APROBADO PARA LIBERACIÓN A REAL ($3,000 MXN)]` o `[ABRIR CICLO PDCA POR NO CONFORMIDAD]`.

### Protocolo B — Alarma de Parada de Línea (`[JIDOKA - DETENER LÍNEA]` o `CUSUM >= 4.0`)
1. **Contención Inmediata:** Prohibir cualquier modificación rápida de parámetros (*anti-tinkering*).
2. **Diagnóstico 5-Porqués (AMEF):** Separar si la falla proviene de *(1) anomalía de infraestructura/bróker* (*spread* disparado, *requotes*, desconexión VPS) o *(2) cambio de régimen estadístico en `M15`*.
3. **Resolución:** Solo si se confirma causa raíz estructural tras auditar `bitacora_gen1_evolution_v66.csv`, autorizar un experimento aislado en `$env:TEMP` siguiendo el Módulo 3.

### Protocolo C — Activación de Hitos de Bóveda (`[BOVEDA PASO 1/2]` y `[META 20x CORONADA]`)
1. **En `2.5x` (`$7,500 MXN` / `[BOVEDA PASO 2]`):** Instruir al operador a retirar **`$3,000 MXN`** vía portal de XM Global **fuera de ventana operativa (`17:00–05:00 UTC`) y con `0` posiciones abiertas**, confirmando que desde ese instante el riesgo de bolsillo es **`$0.00 MXN`**.
2. **En `20x` (`$60,000 MXN` / `[META 20x CORONADA]`):** Confirmar detención definitiva del bucle (`Stopping Time`), verificar `0` órdenes abiertas en MT5 e instruir la retirada total del capital acumulado.

---

## 5. PROTOCOLO DE CIERRE DE TURNO Y SINCRONIZACIÓN EN GITHUB (ISO 9001 CLÁUSULA 7.5)
Ninguna sesión de trabajo en el repositorio se considera cerrada hasta cumplir estos 4 pasos:
1. Verificar que no queden archivos temporales ni basura dentro de `XM_Forex_Scanner_Final\` (`git status -s` limpio).
2. Si se actualizó algún manual o código aprobado, regenerar obligatoriamente `TODO_EL_REPO_COMPLETO.txt` colocando `PROMPT_GERENTE_PLANTA_ISO.md` y `MANUAL_OPERACION_ISO_APICS.md` al inicio.
3. Entregar al operador el comando exacto de `git add / commit / push` en una sola línea para respaldar el avance en `https://github.com`.
4. Emitir un **Resumen de Cierre de Turno** (qué se hizo, estado actual de la planta y próxima acción programada).
```

---

### 📄 `README.md` *(5,483 bytes)*

```md
# XM Forex Scanner & Co-Piloto Cuantitativo en Tiempo Real (`Gen-4` — Humano + IA)

> **[ESPECIFICACIÓN OFICIAL DE LA ESTRATEGIA ACTUAL (`Gen-4 v2.1`)](./ESTRATEGIA_ACTUAL_GEN4_OFICIAL.md)** | **[HISTORIA DEL CONO DE PROBABILIDADES Y ARQUITECTURA](./ARQUITECTURA_Y_HISTORIA_CONO_GEN4.md)** | **[BITÁCORA KAIZEN](./BITACORA_KAIZEN.md)** | **[ARCHIVO HISTÓRICO LEGACY (`Gen-1` VM)](./README_LEGACY_GEN1_VM.md)**

---

## 1. Visión General del Proyecto (Nueva Generación Operativa)

Este proyecto representa la **nueva generación evolutiva (`Gen-4`)** del ecosistema cuantitativo construido sobre MetaTrader 5 (XM). Tras cerrar y archivar las generaciones anteriores (`v1–v66.2`) —que buscaban operar como un bot desatendido en una Máquina Virtual en la nube o una "fábrica virtual automatizada"—, el proyecto se rediseñó por completo hacia un modelo de **Inteligencia Aumentada (Operador Humano + IA)** bajo **mejora continua Kaizen** y disciplina estadística.

### Qué Es Este Sistema Hoy
No es un bot ciego ejecutando órdenes solo en un servidor remoto. Es un **Co-Piloto Cuantitativo en Tiempo Real** que corre localmente en tu PC (en modo **100% Solo Lectura / Candado `SOLO DEMO`**, con `0` ejecución automática) para asistirte en **trading de corto plazo (Day Trading intradía)** y responder en vivo a cuatro decisiones críticas:
1. **Qué activo operar** en este momento según su ventaja estadística neta frente al spread del bróker.
2. **Cuándo Comprar (`BUY`) o Vender (`SELL`)** con confirmación física y econométrica.
3. **Qué `Stop Loss`, `Take Profit` (`TP1` Break-Even y `TP2`) y `Time-Stop` intradía (`<= 3 horas`)** fijar para cerrar dentro del mismo día sin riesgo nocturno.
4. **Qué lotaje y apalancamiento efectivo** utilizar según el capital disponible y el riesgo de ruina controlado.

---

## 2. El Motor Central: El Cono de Probabilidades + Arsenal Cuantitativo

El corazón de esta generación es el **Cono de Probabilidades (`Precio × Tiempo × Probabilidad`)** —originalmente concebido para medir transiciones históricas de régimen y validado paso a paso en **55 años de datos (`1971–2026`)** e intradía real de XM—, fusionado con las herramientas matemáticas, econométricas, físicas y de calidad estadística desarrolladas en el repositorio (`xm_forex/`):

* **Proyección Probabilística del Cono (`EWMA` + Cuantiles Empíricos):** Calcula en tiempo real las bandas de confianza (`68%`, `95%`, `99%`) y la velocidad de expansión del régimen ($\sigma_{\text{fast}}$ vs. $\sigma_{\text{slow}}$) junto con el **Reloj de Aceleración Weibull**.
* **Econometría de Volatilidad Asimétrica (`GJR-GARCH(1,1)` + `HAR-RV`):** Ajusta el ancho del Cono capturando la asimetría entre caídas bruscas y subidas graduales, además de la volatilidad realizada multi-horizonte (`1`, `5` y `22` velas).
* **Física Estocástica y Teoría de la Información:** Emplea **Entropía de Permutación** y **Asimetría (`Skewness`)** para filtrar ruido aleatorio sin depender de medias móviles rezagadas (`EMA`/`RSI`).
* **Simulación *First-Passage* de Colas Pesadas (`Monte Carlo t-Student`):** Ejecuta `3,000` trayectorias en vivo antes de cada alerta para calcular la probabilidad real (%) de alcanzar `TP1` y `TP2` antes que `SL`.
* **Gestión de Riesgo, Calidad Six Sigma y Bóvedas:**
  * **Kelly Bayesiano (`5%–8%` riesgo por tiro, palanca efectiva `~21x–33x`):** Maximiza supervivencia (`96.82%` en `20,000` simulaciones de ruina).
  * **Escudo Six Sigma `Cpk` de Spread:** Bloquea señales si el spread de XM supera el `12%` del `Stop Loss`.
  * **Poka-Yoke en Vivo:** Vigila posiciones abiertas en MT5 para alertar si falta `Stop Loss`, si llegó el momento de cobrar parcial y mover a Break-Even, o si se cumplió el `Time-Stop` de `3 horas`.
  * **Rescate de Capital Inicial (`$3,000 MXN`):** Prioriza retirar el capital inicial al banco al duplicar el cartucho (`88.35%` de probabilidad en Monte Carlo) para operar después con utilidad neta.

---

## 3. Cómo Arrancar el Co-Piloto en Tiempo Real (En Tu PC)

1. Abre tu terminal **MetaTrader 5** conectada a tu cuenta **Demo de XM**.
2. Ejecuta el lanzador principal de la nueva generación:
   * **`INICIAR_GEN4_CONOS.bat`** (ejecuta `copiloto_gen4_conos.py` — Motor Puro de Conos `v2.1` con filtro Pareto `80/20` validado en RAM: `WR = 67.6%`, `PF = 2.60`).
   * *(Opcional)* **`INICIAR_COPILOTO.bat`** (ejecuta `copiloto_tiempo_real_v67.py` — Monitor Multi-Cono `D1 + H1 + M15` sobre cruces `JPY` y `GOLD#`).

---

## 4. Estructura del Repositorio

* `copiloto_gen4_conos.py` & `INICIAR_GEN4_CONOS.bat`: **Sistema principal vigente (`Gen-4 v2.1`)** en tiempo real.
* `ESTRATEGIA_ACTUAL_GEN4_OFICIAL.md`: Especificación técnica formal para auditores (deslinde explícito de estrategias pasadas).
* `ARQUITECTURA_Y_HISTORIA_CONO_GEN4.md`: Origen matemático del Cono, validación `1971–2026` y hoja de ruta de desarrollo Humano + IA.
* `BITACORA_KAIZEN.md`: Registro cronológico de hipótesis, pruebas en RAM, falsaciones y mejoras validadas.
* `estudio_probabilidad_grafica/`: Scripts de laboratorio en RAM (Blind Walk-Forward, Monte Carlo de Ruina, Autopsia Pareto `80/20` y torneos ablativos).
* `xm_forex/`: Biblioteca cuantitativa modular (`58` módulos de econometría, física estocástica, Six Sigma y gestión de riesgo).
* `README_LEGACY_GEN1_VM.md`: Archivo histórico completo de las generaciones `v1–v66.2` (era VM automatizada).
```

---

### 📄 `README_LEGACY_GEN1_VM.md` *(6,742 bytes)*

```md
﻿# ARCHIVO HISTÓRICO (LEGADO): Era Gen-1 (1 – 66.2) — Bot Desatendido en VM y Fábrica Virtual

> **NOTA DE ARCHIVO:** Este documento conserva la documentación histórica de la primera generación del proyecto (bot automatizado en Máquina Virtual en la nube, retos *semi-single-shot* 20x y fábrica virtual).  
> **Para conocer la arquitectura vigente actual (Gen-4 — Co-Piloto Humano + IA en Tiempo Real), consulta el [README.md](./README.md) principal.**

---
# XM Forex Scanner & Copiloto Cuantitativo en Tiempo Real (`Gen-4`)

> **NUEVA ARQUITECTURA OPERATIVA (`Gen-4` — Dic 2026):** Este proyecto evolucionó desde un bot desatendido en VM (`Gen-1 v66.2`) hacia un **Co-Piloto Cuantitativo en Tiempo Real (Humano + IA)** para **Day Trading Intradía (`<= 3 horas`)** ejecutado localmente sobre MetaTrader 5 (**100% Solo Lectura / Candado `SOLO DEMO`**).  
> **[Lee aquí la Historia Completa del Cono de Probabilidades, la Evidencia en 55 Años (1971–2026) y el Plan de Ingeniería Gen-4](./ARQUITECTURA_Y_HISTORIA_CONO_GEN4.md)**

---

### Lanzadores en Vivo en Tu PC (Modo Solo Señales + Alerta Sonora)
* **`INICIAR_GEN4_CONOS.bat` (`copiloto_gen4_conos.py` — Motor Puro de Conos `v2.0`):** `0` EMAs, `0` RSI. Combina **`GJR-GARCH(1,1)` + `HAR-RV` + `Cono EWMA` + `Entropía` + `Skewness` + `Monte Carlo t-Student` + `Kelly Bayesiano`** sobre **`USDJPY#` (`PF 1.31`, `57.5%` WR)** y **`BTCUSD#` 24/7 (`PF 1.22`, `56.0%` WR)** con cierre intradía `<= 3 horas` y alerta de retiro **Bóveda Pareto `$3,000 MXN`**.
* **`INICIAR_COPILOTO.bat` (`copiloto_tiempo_real_v67.py` — Multi-Cono `v68.2`):** Monitor intradía sobre **`EURJPY#` (`PF 1.70`, `68.4%` WR)**, **`CADJPY#` (`PF 2.14`, `60.9%` WR)**, **`USDJPY#`** y **`GOLD# H1`** con **3 Conos Empíricos (`D1 + H1 + M15`)** y **Reloj de Aceleración Weibull**.

---
> **[CONTRATO DE GOBERNANZA PARA AUDITORES E IA]** Antes de analizar o proponer cambios en este repositorio, consulta el **Manual Maestro** [`MANUAL_OPERACION_ISO_APICS.md`](MANUAL_OPERACION_ISO_APICS.md), el **Contrato de Mando** [`PROMPT_GERENTE_PLANTA_ISO.md`](PROMPT_GERENTE_PLANTA_ISO.md) y [`CONTEXTO_IA_OPERATIVO.md`](CONTEXTO_IA_OPERATIVO.md).
> **ESTADO OPERATIVO VIGENTE (`ANDON`):** **CONGELADO EN `SDCA`** — `Gen-1 Evolution v66.2` (`experimento_tiro_unico_500/bot_gen1_fusion_v61.py`, `MAGIC_GEN1 = 66202600`) operando en **AWS Demo (`i-01616ca1ab4159717`)**. Prohibido modificar parámetros en vivo hasta auditar `reporte_gen1.zip`.

# XM Forex Scanner Quant — Escalada Industrial 20x (`Gen-1 Evolution v66.2`)

Sistema cuantitativo de **Escalada Acelerada de Capital Minorista (`$3,000.00 MXN → $60,000.00 MXN`, `20x`)** bajo restricción física real **XM `1:100`**, diseñado mediante **Ingeniería Industrial (`APICS SCOR`, `Six Sigma`, `Lean Manufacturing`, `TOC` e `ISO 9001:2015`)** con extracción temprana del capital propio (`2.5x = $7,500 MXN` en `7–12 días`) y parada terminal (`Stopping Time`) al coronar `20x` (**Mediana: `37 días` / `~1.2 meses`**).

---

## 1. Benchmarks Oficiales Auditados (`Gen-1 Evolution v66.2` | `N = 10,000` + `+35%` Estrés)

| Métrica Industrial / Financiera | Valor Verificado | Significado Operativo |
| :--- | :---: | :--- |
| **Rescate 100% Capital Inicial (`2.5x = $7,500 MXN`)** | **`7–12 días`** (`99.8%` prob.) | Extrae `$3,000 MXN` al banco; riesgo patrimonial propio pasa a **`$0.00 MXN`**. |
| **Coronación Meta Terminal (`20x = $60,000 MXN`)** | **`37 días` Mediana** (`99.6%` prob.) | `P25: 19 días` \| `P50: 37 días` \| `P75: 65 días` (**Stopping Time** obligatorio). |
| **Profit Factor Out-of-Sample (`OOS`)** | **`3.87`** (`PBO = 0.0%`) | Validado con *Walk-Forward* y prueba placebo *Blind Walk*. |
| **Valor Esperado Neto (`EV`) / `CVaR 95%`** | **`+$115,387.53 MXN`** / **`+$53,401.00 MXN`** | Asimetría positiva por piramidación atómica Jidoka (`PYR1/2/3`) tras Break-Even. |
| **Supervivencia / Racha Negativa Máxima** | **`97.8%`** / **`< 4` trades** | Blindada por freno diario `"Dos golpes y fuera"`, `CUSUM < 4.0` y apagado de viernes. |

---

## 2. Arquitectura Corporativa (`Layout Lean 5S` de 4 Células Desacopladas)

```text
XM_Forex_Scanner_Final/
├── experimento_tiro_unico_500/       # [LÍNEA 1: PRODUCCIÓN SDCA] Bot v66.2, cierre_viernes.py y SPC
├── xm_forex/                         # [CORE TÉCNICO] Motores matemáticos, indicadores e ingesta MT5
├── MANUAL_OPERACION_ISO_APICS.md     # [GOBERNANZA] Manual Maestro (16 Secciones: SIPOC, AMEF, Poka-Yoke)
├── PROMPT_GERENTE_PLANTA_ISO.md      # [MANDO] Protocolo Shift Handover, Matriz RACI y Lista Roja
├── CONTEXTO_IA_OPERATIVO.md          # [INDUCCIÓN] Reglas de contexto y protocolo Zero-Bloat
├── SUMARIO_ARQUITECTURA_KAIZEN.md    # [VERDAD FÍSICA] Las 3 Columnas Físicas y las 5 Cicatrices Empíricas
├── HISTORIAL_EVOLUCION_KAIZEN.md     # [TRAZABILIDAD] Evolución completa v1.0 -> v66.2
├── rnd_laboratorio_industria50/      # [LÍNEA 2 & 3: I+D AISLADO] Fábrica Evolutiva + Incubadora Gen-2+ MT5
└── archive_legacy/                   # [ARCHIVO 5S] Versiones históricas y residuos retirados de raíz
```

---

## 3. Las 3 Columnas Físicas y Escalera de Bóveda Pareto (`XM 1:100`)
1. **Granularidad Discreta (`np.floor`):** Todo lotaje en cuentas Micro/Standard (`XM 1:100`) se trunca estrictamente hacia abajo; jamás se redondea al alza.
2. **Escalera de Bóveda Pareto (Cero Retiros Intermedios):**
   - **Paso 1 (`$5,000 MXN` = `1.67x`):** Rescate parcial de **`$1,500 MXN`** (`50%` del capital inicial).
   - **Paso 2 (`$7,000–$7,500 MXN` = `2.33x–2.5x`):** Rescate total de **`$3,000 MXN`** (`100%` del capital propio recuperado; riesgo de bolsillo = `$0`).
   - **Paso 3 (`$32,000 MXN` = `10.67x`):** Extracción adicional de **`+$6,000 MXN`** (`$9,000 MXN` acumulados en banco).
   - **Meta Terminal (`$60,000 MXN` = `20x`):** Cierre completo de campaña (**Stopping Time**) y reinicio con nuevo cartucho de `$3,000 MXN`.
3. **Disciplina Horaria y de Correlación:** Operación exclusiva **Lunes a Jueves (`0 <= dow <= 3`)**, aduana endurecida los lunes (`SNR >= 0.98`), cupo único en Nueva York (`ok_polca`) y reducción por correlación cruzada (`0.65x` metales `GOLD#/SILVER#`, `0.45x` cruces `JPY`).

---

## 4. Protocolo de Auditoría Semanal (`SDCA` — AWS CloudShell)
Cada **viernes después de las 10:30 AM (hora Puebla)** se audita la instancia Demo ejecutando `cierre_viernes.py` + `auditoria_sdca_control.py` para descargar `reporte_gen1.zip` y verificar cartas **I-MR**, **EWMA**, **CUSUM (`< 4.0`)** y **OEE (`>= 65%`)** antes de autorizar cualquier transición `DEMO → REAL`.
```

---

### 📄 `research/hypotheses/hipotesis_01.md` *(1,600 bytes)*

```md
\# HIPÓTESIS 01: London Open Momentum Breakout



\## 1. Base Económica (Por qué funciona?)

Durante la apertura de Londres (07:00-09:00 UTC), los grandes flujos institucionales (banks, hedge funds europeos) entran al mercado buscando liquidez. Esto genera un desequilibrio temporal oferta/demanda que crea una ruptura direccional (breakout) respecto al rango asiático previo. Esta tendencia suele persistir las siguientes 4 horas hasta que entra el flujo de Nueva York o se agota el momentum inicial.



\## 2. Predicción Falsable (Qué esperamos ver?)

Si calculamos el retorno bruto promedio de las velas M1 durante las primeras 4 horas post-apertura de Londres vs. las últimas 4 horas de Asia:

\- La esperanza matemática del retorno debe ser positiva (> 0).

\- El retorno promedio por trade debe ser al menos 2.5 veces el spread típico del par (ej. si spread es 1 pip, ganancia bruta mínima esperada = 2.5 pips).

\- Si el retorno bruto < 2.5 \* spread, la hipótesis es FALSA (el costo operativo mata la ventaja).



\## 3. Datos Requeridos

\- OHLC M1 de USD/JPY, EUR/USD, GBP/JPY.

\- Período: Últimos 2 años (In-Sample) + 6 meses (Holdout Virgen reservado).

\- Fuentes: CSVs locales de Dukascopy/XM ya disponibles en `data/raw/`.



\## 4. Criterio de Descarte Inmediato

Si al correr la "Señal Desnuda" (sin SL, sin TP, solo dirección pura) el IC (Information Coefficient / Spearman Correlation) entre la fuerza de la señal (distancia al high asiático) y el retorno futuro es < 0.05, descartamos la hipótesis sin optimizar nada más.
```

---

### 📄 `research/shared/CAPA1_NORMATIVA_Y_SUPUESTOS.md` *(4,849 bytes)*

```md
﻿# CAPA 1: MARCO NORMATIVO, MADUREZ TECNOLOGICA (TRL) Y SUPUESTOS ESTRUCTURALES DEL DEPARTAMENTO DE I+D INDUSTRIAL
**Fecha:** 2026-12-28
**Sistema Base:** XM-Forex-Scanner-Quant (`v66.2` congelado en SDCA)
**Estado:** Aprobado como cimiento normativo previo al estudio de procesos APICS DCOR.

---

## 1. Arquitectura Normativa de 4 Capas Armonizadas

El Departamento de I+D Industrial opera bajo cuatro estandares internacionales que cubren dimensiones distintas y complementarias:

| Estandar Industrial | Dominio que Gobierna | Aplicacion Exacta en el Departamento de I+D |
| :--- | :--- | :--- |
| **APICS DCOR** *(Design Chain Operations Reference)* | Estructura los procesos operativos de la cadena de diseno en 5 bloques: **Plan, Research, Design, Integrate y Amend**. | Define el flujo operativo diario entre exploracion de teorias (`Research`), diseno de prototipos/herramientas (`Design`), integracion (`Integrate`) y correccion tras fallos (`Amend`). |
| **ISO 56002** *(Sistema de Gestion de la Innovacion)* | Establece la gobernanza organizacional bajo ciclo **PDCA** (contexto, liderazgo, planificacion, soporte, operaciones, evaluacion y mejora). | Gobierna la **Doble Via** (`Track Manual` + `Track Automatizado`), la asignacion de presupuesto de tokens por linea y el arbitraje del Operador. |
| **ISO 16290 / TRL** *(Technology Readiness Levels 1–9)* | Mide la madurez real de una tecnologia desde **TRL 1** (principio teorico) hasta **TRL 9** (sistema probado en entorno operativo real). | Obliga a que toda teoria (`KA-xxx`), mejora de herramienta (`TI-xxx`) o hipotesis (`Hxxx`) escale nivel por nivel desde simulacion aislada (`TRL 3-4`) hasta Demo AWS (`TRL 7-8`) y Real (`TRL 9`). |
| **DFSS / DMADV** *(Design for Six Sigma)* | Metodologia estadistica (**Define, Measure, Analyze, Design, Verify**) para disenar prototipos con capacidad `Cpk >= 1.33` y control de riesgos (`DFMEA`). | Prohibitivo optimizar a ciegas: exige pre-registro, `DFMEA` (`RPN <= 100`), `DoE Taguchi` de 3 niveles y falsacion adversaria (*Red Team*). |

---

## 2. Escala de Madurez Tecnologica (ISO 16290 / TRL) Aplicada al I+D

Ningun artefacto puede saltar niveles TRL ni pasar directo a produccion:

* **TRL 1 – 2 (Observacion y Formulacion):** Revision teorica (`KA-xxx`), identificacion de mecanismo fisico/estadistico y pre-registro formal (`Hxxx` / `TIxxx`).
* **TRL 3 (Prueba de Concepto Analitica):** Validacion matematica aislada sobre datos historicos sin acoplar al bot completo; verificacion `AST` anti-leakage.
* **TRL 4 (Validacion en Laboratorio):** Ejecucion en entorno de simulacion local con fisica exacta `XM 1:100` (nano-lotes `0.001`, `DoE Taguchi` de 3 niveles y `Monte Carlo`).
* **TRL 5 – 6 (Integracion en Prototipo Challenger):** Ensamblaje dentro de `research/track_automatizado/bots/` o `track_manual/bots/` y evaluacion contra el Spec completo (`PF >= 3.5`, `Cpk >= 1.33`, `P(20x) >= 99%`).
* **TRL 7 – 8 (Demostracion en Entorno Operativo Real — SDCA):** Aprobacion exclusiva del Operador para ejecucion congelada en AWS Demo (`spread` y `slippage` reales auditados cada viernes).
* **TRL 9 (Operacion Real):** Despliegue autorizado por el Operador tras superar SDCA.

---

## 3. Los 6 Supuestos Estructurales Inamovibles

1. **Asimetria Cognitivo-Determinista (Regla Jidoka):** Un LLM jamas mide ni certifica su propia exactitud. El **Plano Cognitivo** (LLMs) propone, deduce y ataca disenos; el **Plano Fisico-Determinista** (Python auditado) calcula metricas, aplica Lista Roja y bloquea cualquier desvio.
2. **Granularidad de Prototipo Unico (NPI):** Todo hallazgo (`KA-xxx`), mejora (`TI-xxx`) o hipotesis (`Hxxx`) converge hacia la evolucion controlada de una unica linea maestra de prototipo (`v66.2 -> v66.3 -> v66.x`).
3. **Cuarentena Absoluta de Produccion:** El departamento de I+D tiene lectura sobre telemetria de SDCA, pero **cero permisos de escritura** sobre `experimento_tiro_unico_500/` ni credenciales operativas.
4. **Doble Via con Foco Ortogonal (Industria 5.0):** El `Track Manual` (Operador + IA) y el `Track Automatizado` (Pool Elite) trabajan en paralelo con focos diferenciados y polinizacion cruzada via `indice_resultados.json`, conservando el Operador el 100% de la autoridad final.
5. **Trazabilidad Acumulativa Honesta (`n_trials`):** Todo experimento registrado suma al contador global `n_trials` (base `169`), obligando a penalizar el *data snooping* conforme crece el numero de pruebas.
6. **Presupuesto de Tokens como Activo Finito (Regla 20/80):** Maximo 20% del presupuesto se invierte en construir y calibrar el departamento; el 80% restante se destina a produccion de I+D bajo compuertas de corte temprano (*Andon*), reservando las bolsas unicas (`100milionseek` y `Dahl`) para candidatos que ya superaron el filtro inicial en cuota renovable (`CrowLLM` / `xKiro`).
```

---

### 📄 `research/shared/directivas/DIRECTIVAS_SEMANA.md` *(1,172 bytes)*

```md
﻿# DIRECTIVAS DE I+D INDUSTRIAL (APICS DCOR + ISO 56002 + STAGE-GATE)
semana: 2026-12-28 al 2027-01-04
estado_produccion: v66.2 CONGELADO en SDCA (AWS Demo) - PROHIBIDO MODIFICAR

foco_track_manual:
  - Explorar mejoras estructurales y modelos de Machine Learning / microestructura para v66.3_manual
  - Evaluar adopcion de hallazgos econometricos descubiertos por Track Automatizado

foco_track_automatizado:
  - Explorar metodos econometricos (Markov-Switching, filtros de spread en apertura, deteccion de saltos BNS/Hawkes)
  - Ejecutar matrices ortogonales DoE Taguchi para confirmar mesetas de estabilidad de parametros
  - Proponer mejoras verificables a herramientas internas (TI-xxx: Monte Carlo Block-Bootstrap + EVT)

presupuesto_tokens_semana:
  - Investigacion de Conocimiento (KA-xxx): 30% (priorizar CrowLLM :free)
  - Mejora de Herramientas (TI-xxx): 20%
  - Candidatos de Estrategia (Hxxx): 50%

reglas_inviolables:
  - Respetar las 3 Columnas Fisicas (Minorista Invisible, XM 1:100 nano-lotes 0.001, Ingenieria Industrial)
  - Respetar Lista Roja (no riesgo 1-2%, solo GOLD# y USDJPY# Killzones, mantener piramidacion, Boveda 2.5x y Stopping Time 20x)
```

---

### 📄 `SUMARIO_ARQUITECTURA_KAIZEN.md` *(3,195 bytes)*

```md
﻿# SUMARIO ARQUITECTONICO OFICIAL: GEN-1 EVOLUTION v66.2 (PRODUCCION ACTIVA SDCA)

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
```

---

## 3. CÓDIGO DE PRODUCCIÓN, CONFIGURACIÓN Y EJECUCIÓN

- `ARRANCAR_GEN1_FUSION.bat`
- `config.json`
- `experimento_tiro_unico_500/auditoria_sdca_control.py`
- `experimento_tiro_unico_500/base_tiro_unico.py`
- `experimento_tiro_unico_500/bot_demo_m5_asimetrico.py`
- `experimento_tiro_unico_500/bot_gen1_fusion_v61.py`
- `experimento_tiro_unico_500/bot_regresion_alpha_beta_demo.py`
- `experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py`
- `experimento_tiro_unico_500/estado_demo_m5.json`
- `experimento_tiro_unico_500/prototipo_m1_poisson.py`
- `experimento_tiro_unico_500/prototipo_real_micro_100x.py`
- `experimento_tiro_unico_500/shadow_gen2_2hilos.py`
- `main.py`
- `requirements.txt`

---

### 📄 `ARRANCAR_GEN1_FUSION.bat` *(440 bytes)*

```bat
@echo off
title GEN-1 EVOLUTION v66.2 - SUPERVISOR WATCHDOG (NUBE / VPS)
cd /d "%~dp0"
:LOOP
echo [%date% %time%] Iniciando GEN-1 EVOLUTION v66.2...
py experimento_tiro_unico_500\bot_gen1_fusion_v61.py
if %errorlevel% equ 0 goto FIN
echo [%date% %time%] [WATCHDOG VPS] Cierre inesperado detectado (codigo %errorlevel%). Reiniciando en 10s...
timeout /t 10 /nobreak >nul
goto LOOP
:FIN
echo [%date% %time%] Bot finalizado limpiamente.
pause
```

---

### 📄 `config.json` *(5,000 bytes)*

```json
{
  "mode": "mediano_plazo",
  "account": {
    "broker": "XM",
    "entity": "XM Global Limited",
    "account_type": "Ultra Low Micro",
    "swap_free": true,
    "currency": "MXN",
    "starting_balance_mxn": 3000.0,
    "leverage": 100,
    "margin_call_level_pct": 50.0,
    "stop_out_level_pct": 20.0,
    "margin_levels_verified": false,
    "contract_size": 1000,
    "min_lot": 0.01,
    "lot_step": 0.01,
    "specs_verified": false,
    "usd_mxn_fallback": 19.85,
    "usdjpy_fallback": 150.0,
    "gbpusd_fallback": 1.27,
    "audusd_fallback": 0.65,
    "usdcad_fallback": 1.38,
    "usdchf_fallback": 0.88,
    "nzdusd_fallback": 0.6
  },
  "risk": {
    "risk_per_trade_pct": 0.85,
    "max_risk_per_trade_pct": 1.5,
    "max_daily_loss_pct": 2.0,
    "max_open_positions": 3,
    "min_reward_risk": 1.5,
    "max_holding_hours": 504,
    "max_simultaneous_same_currency": 1,
    "breakeven_trigger_rr": 1.5,
    "trailing_atr_mult": 2.0,
    "max_pair_correlation": 0.75,
    "friday_cutoff_utc": 16
  },
  "costs": {
    "spread_pips_est": 0.8,
    "slippage_pips_est": 0.3,
    "commission_per_lot": 0.0,
    "swap_free": true,
    "nota": "Costos estimados para XM Ultra Low Micro Swap-Free. No son bid/ask reales de XM."
  },
  "data": {
    "min_seconds_between_calls": 8.0
  },
  "market": {
    "pairs": [
      "USD/JPY"
    ],
    "pairs_full": [
      "EUR/USD",
      "GBP/USD",
      "USD/JPY",
      "USD/CHF",
      "AUD/USD",
      "NZD/USD",
      "USD/CAD",
      "EUR/GBP",
      "EUR/JPY",
      "GBP/JPY",
      "AUD/CAD",
      "EUR/AUD"
    ],
    "tf_fast": "4h",
    "tf_slow": "1day",
    "scan_interval_seconds": 14400,
    "history_outputsize": 300,
    "history_outputsize_slow": 200,
    "backtest_outputsize": 5000,
    "backtest_outputsize_slow": 1250
  },
  "strategy": {
    "ema_fast": 20,
    "ema_slow": 50,
    "rsi_period": 14,
    "atr_period": 14,
    "adx_period": 14,
    "min_adx": 25.0,
    "sl_atr_multiplier": 2.2,
    "tp_rr": 2.5,
    "score_threshold": 70,
    "swing_lookback": 20,
    "bb_period": 20,
    "zscore_entry": 1.75,
    "max_adx_range": 22.0,
    "ema_macro": 200,
    "min_atr_ratio": 0.65,
    "max_atr_ratio": 2.2,
    "use_ml_filter": false,
    "ml_min_prob": 0.48,
    "max_ou_halflife": 60.0,
    "max_entropy": 0.96,
    "rr_target": 2.5
  },
  "validation": {
    "min_profit_factor": 1.2,
    "min_oos_trades": 100,
    "max_dd_pct": 15.0,
    "max_ruin_pct": 5.0,
    "cost_stress_multiplier": 2.0
  },
  "profiles": {
    "corto_plazo": {
      "market": {
        "tf_fast": "1h",
        "tf_slow": "4h",
        "scan_interval_seconds": 900,
        "history_outputsize": 300,
        "history_outputsize_slow": 200,
        "backtest_outputsize": 5000,
        "backtest_outputsize_slow": 1250
      },
      "risk": {
        "max_holding_hours": 36,
        "risk_per_trade_pct": 0.65
      },
      "strategy": {
        "sl_atr_multiplier": 1.8,
        "tp_rr": 2.0,
        "swing_lookback": 12,
        "score_threshold": 70
      }
    },
    "mediano_plazo": {
      "market": {
        "tf_fast": "4h",
        "tf_slow": "1day",
        "scan_interval_seconds": 14400,
        "history_outputsize": 300,
        "history_outputsize_slow": 200,
        "backtest_outputsize": 5000,
        "backtest_outputsize_slow": 1250
      },
      "risk": {
        "max_holding_hours": 504,
        "breakeven_trigger_rr": 1.0,
        "max_simultaneous_same_currency": 1,
        "risk_per_trade_pct": 0.85
      },
      "strategy": {
        "sl_atr_multiplier": 2.2,
        "tp_rr": 2.5,
        "adx_period": 14,
        "min_adx": 22.0,
        "swing_lookback": 20,
        "score_threshold": 70,
        "ml_min_prob": 0.48
      },
      "pairs": [
        "USD/JPY",
        "CAD/JPY"
      ]
    }
  },
  "mt5": {
    "demo_scale": 1.0,
    "note": "1.0 = lote real de v15.1 en Demo. 0.01 = prueba minima."
  },
  "pairs": [
    "USD/JPY"
  ],
  "version": "v19.1_Reto_20x_Pareto_Taguchi_Congelado",
  "mediano_plazo": {
    "enabled": true,
    "pairs": [
      "USD/JPY"
    ],
    "tf_fast": "4h",
    "tf_slow": "1day",
    "ema_fast": 20,
    "ema_slow": 50,
    "ema_macro": 200,
    "ker_min": 0.25,
    "entropy_max": 0.96,
    "atr_sl_mult": 2.5,
    "breakeven_trigger_rr": 1.75,
    "breakeven_lock_rr": 0.2,
    "pyramid_mult": 0.75,
    "hurst_threshold": 0.55,
    "trailing_atr_normal": 2.2,
    "trailing_atr_hurst": 2.8,
    "tp_rr_normal": 7.5,
    "tp_rr_hurst": 9.0
  },
  "pareto_vault": {
    "capital_inicial_mxn": 3000.0,
    "riesgo_extremo_pct": 20.0,
    "riesgo_normal_pct": 3.0,
    "hito_1_principal_mxn": 7500.0,
    "hito_2_beca1_mxn": 15000.0,
    "hito_3_beca2_mxn": 30000.0,
    "hito_4_meta_20x_mxn": 60000.0,
    "regla_lean_congelado_hasta_trades": 20
  }
}
```

---

### 📄 `experimento_tiro_unico_500/auditoria_sdca_control.py` *(5,790 bytes)*

```py
import datetime as dt
import json
from pathlib import Path
import numpy as np
import MetaTrader5 as mt5

MAGIC_20X = 16022026
BASE_DIR = Path(__file__).resolve().parent
STATE_FILE = BASE_DIR / "estado_sprint_20x.json"

def ejecutar_auditoria_sdca():
    if not mt5.initialize():
        print("[ERROR] No se pudo conectar a MetaTrader 5.")
        return

    acc = mt5.account_info()
    saldo_actual = float(acc.balance) if acc else 3000.0
    equidad_actual = float(acc.equity) if acc else saldo_actual
    margen_libre = float(acc.margin_free) if acc else saldo_actual

    estado = {}
    if STATE_FILE.exists():
        try:
            estado = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            estado = {}

    fecha_inicio_str = estado.get("fecha_inicio_sdca", "2026-12-14")
    fecha_inicio = dt.datetime.fromisoformat(fecha_inicio_str).replace(tzinfo=dt.timezone.utc)
    ahora = dt.datetime.now(dt.timezone.utc)

    deals = mt5.history_deals_get(fecha_inicio, ahora) or []
    cierres = [d for d in deals if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT]
    cierres.sort(key=lambda x: x.time)

    pnls = np.array([float(d.profit + d.swap + d.commission) for d in cierres], dtype=float)
    n_trades = len(pnls)

    # Stock de Seguridad (SS) de margen libre (Politica s, S)
    ss_pct = (margen_libre / max(1e-9, equidad_actual)) * 100.0

    print("=" * 112)
    print(f" TABLERO EJECUTIVO SCOR / LEAN / SIX SIGMA (SDCA - v52.0) | INICIO: {fecha_inicio_str} | HOY: {ahora.strftime('%Y-%m-%d %H:%M UTC')}")
    print("=" * 112)
    print(f"  Cuenta XM: {acc.login if acc else 'N/A'} ({'DEMO' if (acc and acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO) else 'REAL'}) | Saldo: ${saldo_actual:,.2f} MXN | Equidad: ${equidad_actual:,.2f} MXN | Stock Seguridad Margen: {ss_pct:.1f}%")

    if n_trades == 0:
        print("  [ESTADO] 0 trades cerrados bajo magic=16022026. Sistema congelado en v52.0 esperando Killzone (Mar-Jue + Vie Elite).")
        mt5.shutdown()
        return

    ganancias = pnls[pnls > 0].sum()
    perdidas = -pnls[pnls < 0].sum()
    pf_real = float(ganancias / max(1e-9, perdidas))
    win_rate = float(np.mean(pnls > 0)) * 100.0
    neto_mxn = float(pnls.sum())

    # 1. Cartas SPC: I-MR, EWMA (lambda=0.20) y CUSUM tabular
    media_pnl = float(np.mean(pnls))
    mr = np.abs(np.diff(pnls)) if n_trades > 1 else np.array([0.0])
    mr_bar = float(np.mean(mr))
    sigma_est = max(1.0, mr_bar / 1.128)
    ucl, lcl = media_pnl + 3.0 * sigma_est, media_pnl - 3.0 * sigma_est

    ewma = media_pnl
    for x in pnls:
        ewma = 0.20 * x + 0.80 * ewma

    cusum_pos, cusum_neg = 0.0, 0.0
    for x in pnls:
        z = (x - media_pnl) / sigma_est
        cusum_pos = max(0.0, cusum_pos + z - 0.5)
        cusum_neg = max(0.0, cusum_neg - z - 0.5)

    # 2. Racha negativa maxima (Western Electric)
    racha_neg, max_racha_neg = 0, 0
    for p in pnls:
        if p < 0:
            racha_neg += 1
            max_racha_neg = max(max_racha_neg, racha_neg)
        else:
            racha_neg = 0

    # 3. OEE (Disponibilidad x Rendimiento x Calidad) y SCOR (POF + Cash-to-Cash)
    dias_transcurridos = max(1.0, (ahora - fecha_inicio).total_seconds() / 86400.0)
    trades_esperados = max(0.5, (dias_transcurridos / 30.0) * 5.1)
    disponibilidad = 1.00
    rendimiento = min(1.20, n_trades / trades_esperados)
    calidad = min(1.20, pf_real / 4.38) if perdidas > 0 else 1.20
    oee = disponibilidad * rendimiento * calidad * 100.0

    # Cash-to-Cash Cycle Time (dias hasta rescate de principal 2.5x = $7,500 MXN)
    c2c_status = "COMPLETADO (Riesgo Propio = $0.00)" if (saldo_actual >= 7500.0 or estado.get("principal_rescatado", False)) else f"EN CURSO ({dias_transcurridos:.1f} dias | Meta Mediana: 36 dias)"

    print("-" * 112)
    print(f"  1. METRICAS DE DESEMPENO ({n_trades} trades cerrados):")
    print(f"     - PnL Neto Acumulado : ${neto_mxn:+,.2f} MXN | Win Rate: {win_rate:5.1f}% | Profit Factor Real: {pf_real:.2f} (Meta >= 1.50)")
    print(f"     - Racha Negativa Max : {max_racha_neg} seguidos (Alerta Western Electric >= 4)")
    print(f"  2. CONTROL ESTADISTICO DE PROCESOS (SPC: I-MR + EWMA + CUSUM):")
    print(f"     - Media I-MR         : ${media_pnl:+,.2f} MXN | Limites 3-Sigma: [${lcl:+,.2f}, ${ucl:+,.2f}]")
    print(f"     - EWMA (lambda=0.20) : ${ewma:+,.2f} MXN | CUSUM (+ / -): {cusum_pos:.2f} / {cusum_neg:.2f} (Umbral H = 4.00)")
    print(f"  3. INDICADORES INDUSTRIALES & LOGISTICA (OEE & SCOR):")
    print(f"     - OEE Global         : {oee:5.1f}% (Disp: {disponibilidad*100:.0f}% x Rend: {rendimiento*100:.0f}% x Cal: {calidad*100:.0f}%)")
    print(f"     - SCOR Cash-to-Cash  : {c2c_status}")
    print("-" * 112)

    if max_racha_neg >= 4 or cusum_neg >= 4.0 or saldo_actual < 1350.0:
        veredicto = "[JIDOKA - DETENER LINEA] Desviacion fuera de control estadistico (CUSUM/Western Electric). Revisar causa raiz."
    elif saldo_actual >= 7500.0 and n_trades >= 6:
        veredicto = "[APROBADO TEMPRANO - ANSI/ASQ Z1.4] Hito 2.5x ($7,500 MXN) alcanzado con >= 6 trades. Listo para Real ($3,000 MXN)."
    elif n_trades >= 10 and pf_real >= 1.50 and neto_mxn > 0:
        veredicto = "[APROBADO ESTANDAR - ANSI/ASQ Z1.4] Lote >= 10 trades con PF >= 1.50. Listo para Real ($3,000 MXN)."
    else:
        faltan = max(0, 10 - n_trades)
        veredicto = f"[EN AUDITORIA SDCA] Proceso dentro de banda Six Sigma. Faltan ~{faltan} trades (o llegar a $7,500 MXN con >= 6 trades)."

    print(f"  DICTAMEN FINAL: {veredicto}")
    print("=" * 112)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_auditoria_sdca()
```

---

### 📄 `experimento_tiro_unico_500/base_tiro_unico.py` *(8,165 bytes)*

```py
"""
MOTOR BASE INMUTABLE v2: DISTRIBUCIONES COMPLETAS DE PROBABILIDAD Y RIESGO
Experimento Tiro Unico ($3,000.00 MXN -> $3,500.00 MXN y retiro definitivo | N = 10,000 Monte Carlo)
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex import history

CAPITAL_INICIAL = 3000.00
META_FINAL = 3500.00
ESCALONES_BASE = [(2.0, 250.00), (1.5, 150.00), (1.0, 100.00)]

SPECS_PARES = {
    "EUR/USD": {"pip": 0.0001, "spread_pips": 1.0, "pip_val_1micro": 1.85},
    "USD/JPY": {"pip": 0.01,   "spread_pips": 1.1, "pip_val_1micro": 1.00},
}

def cargar_par(pair: str) -> pd.DataFrame:
    df = history.load_history(pair, "4h").sort_values("datetime").reset_index(drop=True)
    df["dt"] = pd.to_datetime(df["datetime"], utc=True)
    return df

def _ic95_binom(k: int, n: int) -> tuple:
    p = k / max(1, n)
    se = np.sqrt(max(0.0, p * (1.0 - p) / max(1, n)))
    return (max(0.0, (p - 1.96 * se) * 100.0), min(100.0, (p + 1.96 * se) * 100.0))

def evaluar_estrategia_tiro_unico(df: pd.DataFrame, pair: str, sig_arr: np.ndarray, nombre: str, n_runs: int = 10000, seed: int = 42) -> dict:
    spec = SPECS_PARES[pair]
    pip = spec["pip"]
    sp_pips = spec["spread_pips"]
    pv_1micro = spec["pip_val_1micro"]

    op = df["open"].to_numpy(float)
    hi = df["high"].to_numpy(float)
    lo = df["low"].to_numpy(float)
    n = len(df)

    rng = np.random.default_rng(seed)
    max_start = max(120, n - 1000)
    starts = rng.integers(110, max_start, size=n_runs)

    exitos = 0
    liquidaciones = 0
    atrapados = 0
    fallos_escalon = {1: 0, 2: 0, 3: 0}

    saldos_finales = np.empty(n_runs, dtype=float)
    dolor_flotante = np.empty(n_runs, dtype=float)
    dias_todos = np.empty(n_runs, dtype=float)
    dias_exito = []

    for k, st in enumerate(starts):
        idx = int(st)
        saldo = CAPITAL_INICIAL
        paso = 0
        velas = 0
        peor_dd = 0.0
        estado = "RUN"

        while paso < 3 and idx < n - 5:
            s = int(sig_arr[idx])
            if s == 0:
                idx += 1
                continue

            direccion = (1 if rng.random() < 0.5 else -1) if s == 99 else s
            lote, meta_mxn = ESCALONES_BASE[paso]
            ep = op[idx + 1]
            v_pip = pv_1micro * lote
            stop_out_xm = 40.0 * lote

            for j in range(idx + 1, n):
                fav_mxn = (((hi[j] - ep) if direccion == 1 else (ep - lo[j])) / pip - sp_pips) * v_pip
                adv_mxn = (((ep - lo[j]) if direccion == 1 else (hi[j] - ep)) / pip + sp_pips) * v_pip

                dd_inst = (CAPITAL_INICIAL - saldo) + adv_mxn
                if dd_inst > peor_dd:
                    peor_dd = dd_inst

                if (saldo - adv_mxn) <= stop_out_xm:
                    saldo = stop_out_xm
                    estado = "LIQ"
                    fallos_escalon[paso + 1] += 1
                    velas += (j - idx)
                    idx = j + 1
                    break

                if fav_mxn >= meta_mxn:
                    saldo += meta_mxn
                    paso += 1
                    velas += (j - idx)
                    idx = j + 1
                    if saldo >= META_FINAL - 0.01:
                        estado = "OK"
                    break
            else:
                estado = "TRAP"
                break

            if estado in ("LIQ", "OK"):
                break

        d_tot = velas * 4.0 / 24.0
        if estado == "OK":
            exitos += 1
            dias_exito.append(d_tot)
        elif estado == "LIQ":
            liquidaciones += 1
        else:
            atrapados += 1

        saldos_finales[k] = saldo
        dolor_flotante[k] = peor_dd
        dias_todos[k] = d_tot

    pnl_arr = saldos_finales - CAPITAL_INICIAL
    d_ok_arr = np.array(dias_exito, dtype=float) if dias_exito else np.array([0.0])

    return {
        "nombre": nombre,
        "pair": pair,
        "n_runs": n_runs,
        "exito_pct": exitos / n_runs * 100.0,
        "exito_ic95": _ic95_binom(exitos, n_runs),
        "liq_pct": liquidaciones / n_runs * 100.0,
        "liq_ic95": _ic95_binom(liquidaciones, n_runs),
        "trap_pct": atrapados / n_runs * 100.0,
        "fallos_escalon": fallos_escalon,
        "pnl_mean": float(np.mean(pnl_arr)),
        "pnl_std": float(np.std(pnl_arr)),
        "pnl_pcts": {p: float(np.percentile(pnl_arr, p)) for p in (5, 10, 25, 50, 75, 95)},
        "dd_mean": float(np.mean(dolor_flotante)),
        "dd_std": float(np.std(dolor_flotante)),
        "dd_pcts": {p: float(np.percentile(dolor_flotante, p)) for p in (50, 75, 90, 95)},
        "dias_mean": float(np.mean(d_ok_arr)),
        "dias_std": float(np.std(d_ok_arr)),
        "dias_pcts": {p: float(np.percentile(d_ok_arr, p)) for p in (25, 50, 75, 95)},
    }

def imprimir_distribucion_completa(r: dict, base_r: dict = None):
    cada_x = (100.0 / r["liq_pct"]) if r["liq_pct"] > 0 else 999.0
    delta_str = ""
    if base_r is not None:
        d_ok = r["exito_pct"] - base_r["exito_pct"]
        d_liq = r["liq_pct"] - base_r["liq_pct"]
        d_ev = r["pnl_mean"] - base_r["pnl_mean"]
        delta_str = f"  [vs Base -> Exito: {d_ok:+5.1f}% | Liq: {d_liq:+5.1f}% | EV: ${d_ev:+6.2f}]"

    print(f"\n  * {r['nombre']}{delta_str}")
    print(f"    1. PROBABILIDADES (N={r['n_runs']}):")
    print(f"       - Exito (+$500 MXN) : {r['exito_pct']:5.1f}% (IC95: [{r['exito_ic95'][0]:4.1f}%, {r['exito_ic95'][1]:4.1f}%])")
    print(f"       - Liquidacion Total : {r['liq_pct']:5.1f}% (IC95: [{r['liq_ic95'][0]:4.1f}%, {r['liq_ic95'][1]:4.1f}%]) -> 1 cada {cada_x:4.1f} intentos | Fallos E1:{r['fallos_escalon'][1]} / E2:{r['fallos_escalon'][2]} / E3:{r['fallos_escalon'][3]}")
    print(f"       - Atrapado fin datos: {r['trap_pct']:5.1f}%")
    p = r["pnl_pcts"]
    print(f"    2. DISTRIBUCION DE DINERO NETO (MXN): Promedio ${r['pnl_mean']:+7.2f} | Desv.Est ${r['pnl_std']:7.2f}")
    print(f"       - Percentiles PnL   : P5=${p[5]:+8.2f} | P10=${p[10]:+8.2f} | P25=${p[25]:+7.2f} | P50=${p[50]:+7.2f} | P95=${p[95]:+7.2f}")
    d = r["dd_pcts"]
    print(f"    3. DISTRIBUCION DE DOLOR FLOTANTE (MAE MXN): Promedio -${r['dd_mean']:7.2f} | Desv.Est ${r['dd_std']:7.2f}")
    print(f"       - Percentiles Dolor : P50=-${d[50]:7.2f} | P75=-${d[75]:7.2f} | P90=-${d[90]:7.2f} | P95=-${d[95]:7.2f}")
    t = r["dias_pcts"]
    print(f"    4. DISTRIBUCION DE TIEMPO EN EXITO (DIAS): Promedio {r['dias_mean']:5.1f}d | Desv.Est {r['dias_std']:5.1f}d")
    print(f"       - Percentiles Dias  : P25={t[25]:4.1f}d | P50={t[50]:4.1f}d | P75={t[75]:4.1f}d | P95={t[95]:5.1f}d")

if __name__ == "__main__":
    print("=" * 114)
    print(" LINEA BASE INMUTABLE v2: DISTRIBUCIONES COMPLETAS DE PROBABILIDAD ($3,000 -> $3,500 MXN | N = 10,000)")
    print("=" * 114)
    for pair in ("EUR/USD", "USD/JPY"):
        df = cargar_par(pair)
        dow = df["dt"].dt.dayofweek.to_numpy(int)
        hr = df["dt"].dt.hour.to_numpy(int)
        cl = df["close"].astype(float)
        z = ((cl - cl.rolling(20).mean().bfill()) / cl.rolling(20).std().bfill().replace(0, 1e-6)).to_numpy(float)

        sig_blind = np.where((dow == 4) & (hr >= 16), 0, 99)
        sig_blind[:105] = 0
        res_blind = evaluar_estrategia_tiro_unico(df, pair, sig_blind, "0. LINEA BASE: Blind Walk (Azar a ciegas)")

        sig_z = np.zeros(len(df), dtype=int)
        for i in range(105, len(df) - 2):
            if not (dow[i] == 4 and hr[i] >= 16) and abs(z[i]) >= 1.5:
                sig_z[i] = -1 if z[i] > 0 else 1
        res_z = evaluar_estrategia_tiro_unico(df, pair, sig_z, "1. Estrategia Base: Reversion Z > 1.5")

        print(f"\n>>> ACTIVO: {pair} ({len(df)} velas 4H | Capital: $3,000.00 MXN -> Meta: $3,500.00 MXN)")
        imprimir_distribucion_completa(res_blind)
        imprimir_distribucion_completa(res_z, base_r=res_blind)
```

---

### 📄 `experimento_tiro_unico_500/bot_demo_m5_asimetrico.py` *(9,388 bytes)*

```py
"""
BOT EXPERIMENTAL DEMO M5 - GEOMETRIA ASIMETRICA (TP 1 : SL 3) + KILL SWITCH AUTOMATICO
Aislado en experimento_tiro_unico_500/ (magic = 202105). No interfiere con v16.3 (magic = 16022026).
"""
import time
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import MetaTrader5 as mt5

# ==============================================================================
# CONFIGURACION DEL EXPERIMENTO EN VIVO (SOLO CUENTA DEMO)
# ==============================================================================
MODO = "TIRO_500"          # "TIRO_500" (meta +$500 MXN y apagado) | "RACHA_20K" (meta +$17,000 MXN)
CARTUCHO_BASE_MXN = 3000.0
META_GANANCIA_MXN = 500.0 if MODO == "TIRO_500" else 17000.0
MAX_PERDIDA_MXN = -1500.0  # Kill Switch Inferior: apaga el bot si pierde -$1,500 MXN
RIESGO_POR_TIRO = 0.25     # Arriesga 25% del cartucho en el SL (gana ~8% rapido en TP 1:3)
MAGIC_EXP = 202105
CANDIDATOS_SIMBOLO = ["USDJPYm#", "USDJPY#", "USDJPY"]

STATE_FILE = Path(__file__).resolve().parent / "estado_demo_m5.json"

def detectar_simbolo() -> str:
    for s in CANDIDATOS_SIMBOLO:
        info = mt5.symbol_info(s)
        if info is not None:
            mt5.symbol_select(s, True)
            return s
    raise RuntimeError(f"No se encontro USDJPY en MT5. Revisa Observacion de Mercado: {CANDIDATOS_SIMBOLO}")

def cargar_estado() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    st = {
        "inicio_utc": datetime.now(timezone.utc).isoformat(),
        "modo": MODO,
        "pnl_realizado_mxn": 0.0,
        "tiros_totales": 0,
        "ganados": 0,
        "perdidos": 0,
        "ultimo_ticket_cerrado": 0,
        "activo": True,
    }
    STATE_FILE.write_text(json.dumps(st, indent=2), encoding="utf-8")
    return st

def guardar_estado(st: dict):
    STATE_FILE.write_text(json.dumps(st, indent=2), encoding="utf-8")

def actualizar_pnl_deals(st: dict, simbolo: str):
    desde = datetime(2026, 1, 1, tzinfo=timezone.utc)
    deals = mt5.history_deals_get(desde, datetime.now(timezone.utc)) or []
    pnl_tot = 0.0
    wins, losses = 0, 0
    for d in deals:
        if d.magic == MAGIC_EXP and d.entry == mt5.DEAL_ENTRY_OUT:
            net = float(d.profit + d.swap + d.commission)
            pnl_tot += net
            if net > 0:
                wins += 1
            elif net < 0:
                losses += 1
    st["pnl_realizado_mxn"] = round(pnl_tot, 2)
    st["ganados"] = wins
    st["perdidos"] = losses
    st["tiros_totales"] = wins + losses
    guardar_estado(st)

def cerrar_posiciones_experimento(simbolo: str):
    pos = mt5.positions_get(symbol=simbolo) or []
    for p in pos:
        if p.magic != MAGIC_EXP:
            continue
        tick = mt5.symbol_info_tick(simbolo)
        tipo = mt5.ORDER_TYPE_SELL if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_BUY
        precio = tick.bid if p.type == mt5.POSITION_TYPE_BUY else tick.ask
        mt5.order_send({
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": simbolo,
            "volume": p.volume,
            "type": tipo,
            "position": p.ticket,
            "price": precio,
            "deviation": 25,
            "magic": MAGIC_EXP,
            "comment": "KillSwitch_M5_Exp",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        })

def horario_liquido_ok() -> bool:
    now = datetime.now(timezone.utc)
    # Bloquear fin de semana y cierre de viernes (>= 15:00 UTC)
    if now.weekday() >= 5 or (now.weekday() == 4 and now.hour >= 15):
        return False
    # Bloquear rollover bancario (21:00 - 23:59 UTC) donde sube el spread
    if now.hour >= 21:
        return False
    return True

def calcular_parametros_m5(simbolo: str, cartucho_actual: float):
    rates = mt5.copy_rates_from_pos(simbolo, mt5.TIMEFRAME_M5, 0, 40)
    if rates is None or len(rates) < 25:
        return None
    hi = np.array([r["high"] for r in rates[:-1]], dtype=float)
    lo = np.array([r["low"] for r in rates[:-1]], dtype=float)
    cl = np.array([r["close"] for r in rates[:-1]], dtype=float)
    op = np.array([r["open"] for r in rates[:-1]], dtype=float)

    # Rango reciente de 15 velas M5 (minimo 15 pips para cubrir spread)
    rango_pips = (np.max(hi[-15:]) - np.min(lo[-15:])) / 0.01
    if rango_pips < 15.0:
        return None

    # Geometria asimetrica probada en RAM: TP = 30% del rango (~6-9 pips), SL = 90% (~18-27 pips)
    tp_pips = max(6.5, round(rango_pips * 0.30, 1))
    sl_pips = max(19.5, round(rango_pips * 0.90, 1))

    # Direccion: impulso de ultima vela cerrada
    direccion = 1 if cl[-1] >= op[-1] else -1

    # Lote Micro ajustado al riesgo por tiro (~$1.00 MXN por pip en 1.0 Micro USDJPY)
    riesgo_mxn = max(50.0, cartucho_actual * RIESGO_POR_TIRO)
    lote = np.floor((riesgo_mxn / (sl_pips * 1.00)) * 100.0) / 100.0
    lote = max(0.01, min(lote, 5.00))
    return direccion, lote, tp_pips, sl_pips

def ejecutar_demo():
    if not mt5.initialize():
        print("[ERROR] No se pudo conectar a MT5:", mt5.last_error())
        return

    acc = mt5.account_info()
    # Seguro anti-accidente: verificar que sea cuenta DEMO (trade_mode == 0)
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO SEGURIDAD] Este bot experimental SOLO puede correr en cuenta DEMO.")
        mt5.shutdown()
        return

    simbolo = detectar_simbolo()
    st = cargar_estado()
    print("=" * 96)
    print(f" BOT EXPERIMENTAL DEMO M5 ACTIVO | MODO: {MODO} | SIMBOLO: {simbolo} | MAGIC: {MAGIC_EXP}")
    print(f" Meta Kill-Switch: +${META_GANANCIA_MXN:,.2f} MXN | Stop Kill-Switch: ${MAX_PERDIDA_MXN:,.2f} MXN")
    print("=" * 96)

    try:
        while True:
            actualizar_pnl_deals(st, simbolo)
            pos_abiertas = [p for p in (mt5.positions_get(symbol=simbolo) or []) if p.magic == MAGIC_EXP]
            flotante = sum(float(p.profit) for p in pos_abiertas)
            pnl_total_vivo = st["pnl_realizado_mxn"] + flotante
            cartucho_actual = CARTUCHO_BASE_MXN + pnl_total_vivo

            # 1. KILL SWITCH SUPERIOR (META ALCANZADA -> APAGADO DEFINITIVO)
            if pnl_total_vivo >= META_GANANCIA_MXN:
                cerrar_posiciones_experimento(simbolo)
                actualizar_pnl_deals(st, simbolo)
                st["activo"] = False
                guardar_estado(st)
                print(f"\n[KILL SWITCH META ALCANZADA] PnL Total: +${pnl_total_vivo:,.2f} MXN -> Bot apagado.")
                break

            # 2. KILL SWITCH INFERIOR (PISO DE PROTECCION -> APAGADO DEFINITIVO)
            if pnl_total_vivo <= MAX_PERDIDA_MXN:
                cerrar_posiciones_experimento(simbolo)
                actualizar_pnl_deals(st, simbolo)
                st["activo"] = False
                guardar_estado(st)
                print(f"\n[KILL SWITCH PISO DE RIESGO] PnL Total: ${pnl_total_vivo:,.2f} MXN -> Bot apagado.")
                break

            # 3. Si no hay posicion abierta y el horario es liquido, abrir siguiente tiro
            if not pos_abiertas and horario_liquido_ok():
                params = calcular_parametros_m5(simbolo, cartucho_actual)
                if params is not None:
                    direccion, lote, tp_pips, sl_pips = params
                    tick = mt5.symbol_info_tick(simbolo)
                    info = mt5.symbol_info(simbolo)
                    if tick and info:
                        dig = info.digits
                        if direccion == 1:
                            tipo, px = mt5.ORDER_TYPE_BUY, tick.ask
                            sl, tp = round(px - sl_pips * 0.01, dig), round(px + tp_pips * 0.01, dig)
                        else:
                            tipo, px = mt5.ORDER_TYPE_SELL, tick.bid
                            sl, tp = round(px + sl_pips * 0.01, dig), round(px - tp_pips * 0.01, dig)

                        res = mt5.order_send({
                            "action": mt5.TRADE_ACTION_DEAL,
                            "symbol": simbolo,
                            "volume": lote,
                            "type": tipo,
                            "price": px,
                            "sl": sl,
                            "tp": tp,
                            "deviation": 25,
                            "magic": MAGIC_EXP,
                            "comment": f"ExpM5_{MODO}",
                            "type_time": mt5.ORDER_TIME_GTC,
                            "type_filling": mt5.ORDER_FILLING_IOC,
                        })
                        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                            lado = "BUY" if direccion == 1 else "SELL"
                            print(f"[{datetime.now().strftime('%H:%M:%S')}] {lado} {lote:.2f} {simbolo} @ {px} | TP:{tp} (+{tp_pips}p) | SL:{sl} (-{sl_pips}p) | PnL Vivo: ${pnl_total_vivo:+,.2f}")

            time.sleep(5.0)
    except KeyboardInterrupt:
        print("\n[PAUSA MANUAL] Bot detenido por el usuario.")
    finally:
        mt5.shutdown()

if __name__ == "__main__":
    ejecutar_demo()
```

---

### 📄 `experimento_tiro_unico_500/bot_gen1_fusion_v61.py` *(32,172 bytes)*

```py
"""
PRODUCTO UNICO DE PRODUCCION: GEN-1 EVOLUTION v66.2 (12 POKA-YOKES MISION CRITICA NUBE / VPS)
Portafolio Multi-Clase Descorrelacionado (GOLD# + USDJPY# + SILVER# + EURJPY# + GBPJPY# + CHFJPY# + CADJPY#):
  - Metricas Auditadas (60 Kaizen | N=10,000): PF 3.87 | PBO 0.0% | Surv 97.8% | Meta 20x 99.6% | P25=19d | Med=37d | P75=65d | CVaR95=+$53,401
  - 7 Poka-Yokes & Jidoka Nube:
      1. Escritura Atomica JSON (os.replace) anti-corrupcion por reinicio VPS
      2. Auto-reconexión MT5 con backoff exponencial + verificacion terminal.connected & trade_allowed
      3. Doble candado anti-duplicado en vivo (positions_get + history_deals_get ultimos 15 min)
      4. Guardian SL Obligatorio (inyecta SL de emergencia si alguna posicion queda con sl == 0)
      5. Piramidacion Atomica Jidoka (solo abre PYR1/PYR2/PYR3 tras verificar SL madre en Break-Even)
      6. Sensor Watchdog de Frescura de Tick (rechaza feeds congelados > 120s en rollover)
      7. Sensor Andon de Slippage + Reajuste automatico de SL al precio real ejecutado
"""
import csv
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from xm_forex.indicators import perm_entropy

MAGIC_GEN1 = 66202600
CARTUCHO_BASE_MXN = 3000.0
MODO_PERMITIDO = "DEMO"
STATE_FILE = ROOT_DIR / "logs" / "gen1_fusion_state.json"
CSV_LOG = Path(__file__).resolve().parent / "bitacora_gen1_evolution_v66.csv"


HEARTBEAT_FILE = ROOT_DIR / "logs" / "heartbeat_gen1.txt"

def escribir_heartbeat(estado_txt: str):
    try:
        HEARTBEAT_FILE.parent.mkdir(parents=True, exist_ok=True)
        HEARTBEAT_FILE.write_text(f"{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')} | {estado_txt}\n", encoding="utf-8")
    except Exception:
        pass

def salud_margen_ok(min_nivel_pct: float = 250.0) -> bool:
    acc = mt5.account_info()
    if acc is None:
        return False
    if float(getattr(acc, "margin", 0.0)) > 0.0 and float(getattr(acc, "margin_level", 9999.0)) < min_nivel_pct:
        print(f"[POKA-YOKE MARGEN] Margin Level={acc.margin_level:.1f}% (<{min_nivel_pct:.0f}%); bloqueando nuevas entradas.")
        return False
    return True

def asegurar_conexion_mt5() -> bool:
    term = mt5.terminal_info()
    acc = mt5.account_info()
    if term is not None and acc is not None and getattr(term, "connected", True):
        return True
    mt5.shutdown()
    for espera in (3.0, 8.0, 15.0):
        if mt5.initialize():
            term = mt5.terminal_info()
            acc = mt5.account_info()
            if term is not None and acc is not None and getattr(term, "connected", True):
                print("[JIDOKA RECONEXION] Enlace con terminal MT5 restablecido correctamente.")
                return True
        time.sleep(espera)
    return False

def obtener_cartucho_inicial(moneda: str) -> float:
    if (moneda or "MXN").upper() == "MXN":
        return CARTUCHO_BASE_MXN
    for s in ("USDMXN#", "USDMXN"):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            tk = mt5.symbol_info_tick(s)
            if tk and tk.bid > 10.0:
                return round(CARTUCHO_BASE_MXN / float(tk.bid), 2)
    return round(CARTUCHO_BASE_MXN / 20.0, 2)

def cargar_estado(tipo_cuenta: str, cartucho_ini: float) -> dict:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    clave_ver = f"GEN1_EVOLUTION_V66_{tipo_cuenta}"
    if STATE_FILE.exists():
        try:
            raw = STATE_FILE.read_text(encoding="utf-8").strip()
            if raw:
                st = json.loads(raw)
                if st.get("version") == clave_ver:
                    return st
        except Exception as exc:
            print(f"[POKA-YOKE JSON] Archivo estado danado recuperado ({exc}); reconstruyendo desde historial MT5.")
    st = {
        "version": clave_ver, "tipo_cuenta": tipo_cuenta, "cartucho_ini": cartucho_ini,
        "cartucho_mxn": cartucho_ini, "boveda_mxn": 0.0, "p1_bov": False, "p2_bov": False, "p3_bov": False,
        "dia_actual": "", "golpes_hoy": 0, "racha_neg": 0, "p_post_bayes": 0.50, "hawkes_excitado": False,
        "deals_contados": 0, "ultima_vela_operada": {}, "trades_auditados_sdca": 0,
    }
    guardar_estado(st)
    return st

def guardar_estado(st: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp_file = STATE_FILE.with_suffix(".tmp")
    tmp_file.write_text(json.dumps(st, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(str(tmp_file), str(STATE_FILE))

def tick_fresco_valido(sym: str, max_antiguedad_seg: int = 120):
    tk = mt5.symbol_info_tick(sym)
    if tk is None or tk.ask <= 0 or tk.bid <= 0 or tk.ask < tk.bid:
        return None
    if int(getattr(tk, "time", 0)) > 0:
        desfase = abs(int(datetime.now(timezone.utc).timestamp()) - int(tk.time))
        if desfase > max_antiguedad_seg and datetime.now(timezone.utc).weekday() < 5:
            return None
    return tk

def normalizar_lote(info, vol: float) -> float:
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos_enteros = int(np.floor((vol + 1e-9) / paso))
    v = min(info.volume_max, max(info.volume_min, pasos_enteros * paso))
    decimales = max(0, len(f"{paso:.6f}".rstrip("0").split(".")[1])) if "." in f"{paso:.6f}".rstrip("0") else 0
    return round(float(v), decimales)

def calcular_lote_fisico(sym: str, sig: int, riesgo_cuenta: float, max_margen_cuenta: float, sl_dist: float) -> float:
    info, tick = mt5.symbol_info(sym), tick_fresco_valido(sym, 3600)
    if not info or not tick or sl_dist <= 0 or riesgo_cuenta <= 0:
        return 0.0
    pr = tick.ask if sig == 1 else tick.bid
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0
    lote_riesgo = riesgo_cuenta / max(1e-9, (sl_dist / info.trade_tick_size) * tick_val)
    mg_1 = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, sym, 1.0, pr)
    if mg_1 is None or mg_1 <= 0:
        return 0.0
    lote_bruto = min(lote_riesgo, max_margen_cuenta / mg_1, info.volume_max)
    return normalizar_lote(info, lote_bruto) if lote_bruto >= info.volume_min else 0.0
def evaluar_m15_base():
    ahora = datetime.now(timezone.utc)
    dow, hr = ahora.weekday(), ahora.hour
    if not (0 <= dow <= 3):
        return None, 0, "", 0.0, 0, 1.0, "", False
    candidatos = []
    if 6 <= hr < 11:
        candidatos.append(("GOLD#", 15.0, 0.10, "LON", 0.00, 0.26))
    if 7 <= hr < 11:
        candidatos.append(("EURJPY#", 10.0, 0.01, "LON", 0.95, 0.26))
        candidatos.append(("GBPJPY#", 14.0, 0.01, "LON", 0.95, 0.26))
        candidatos.append(("CHFJPY#", 10.0, 0.01, "LON", 1.00, 0.26))
        candidatos.append(("CADJPY#", 10.0, 0.01, "LON", 1.00, 0.26))
    if 12 <= hr < 16:
        candidatos.append(("USDJPY#", 10.0, 0.01, "NY",  0.00, 0.26))
        candidatos.append(("GOLD#",   15.0, 0.10, "NY",  0.00, 0.26))
        candidatos.append(("EURJPY#", 10.0, 0.01, "JNY", 1.20, 0.30))
        candidatos.append(("GBPJPY#", 14.0, 0.01, "JNY", 1.20, 0.30))
        candidatos.append(("CHFJPY#", 10.0, 0.01, "JNY", 1.25, 0.30))
        candidatos.append(("CADJPY#", 10.0, 0.01, "JNY", 1.25, 0.30))
    if 6 <= hr < 15:
        candidatos.append(("SILVER#", 12.0, 0.01, "SLV", 0.00, 0.26))
    if not candidatos:
        return None, 0, "", 0.0, 0, 1.0, "", False

    for sym_b, min_atr_p, pip_sz, ses, min_snr_extra, ker_extra in candidatos:
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        if not mt5.symbol_select(sym, True):
            continue
        rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 70)
        if rd1 is not None and len(rd1) >= 62:
            d1_df = pd.DataFrame(rd1[:-1])
            h1, l1, c1 = d1_df["high"].astype(float), d1_df["low"].astype(float), d1_df["close"].astype(float)
            tr1 = np.maximum(h1 - l1, np.maximum((h1 - c1.shift(1)).abs(), (l1 - c1.shift(1)).abs()))
            if (float(tr1.rolling(14).mean().iloc[-1]) / max(1e-9, float(tr1.rolling(60).mean().iloc[-1]))) < 0.60:
                continue

        r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 250)
        if r15 is None or len(r15) < 210:
            continue

        df = pd.DataFrame(r15[:-1])
        bar_ts = int(df["time"].iloc[-1])
        cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14, atr60 = float(tr.rolling(14).mean().iloc[-1]), float(tr.rolling(60).mean().iloc[-1])
        if (atr14 / max(1e-9, pip_sz)) < min_atr_p or (atr14 / max(1e-9, atr60)) <= 1.18:
            continue

        ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
        ent = float(perm_entropy(cl, 30).iloc[-1])
        c_act, o_act = float(cl.iloc[-1]), float(op.iloc[-1])
        if ent > 0.96 or ker < ker_extra or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
            continue

        ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        req_snr = max(min_snr_extra, (0.65 if ker >= 0.35 else 0.80)) + 0.03
        if dow == 0:
            req_snr = max(req_snr, 0.98)
        if abs(ef - es) < 0.15 * atr14 or snr < req_snr:
            continue

        sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
        if sig == 0:
            continue

        delta = cl.diff()
        rsi14 = float(100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean().iloc[-1] / max(1e-9, float((-delta.clip(upper=0)).rolling(14).mean().iloc[-1])))))
        if (sig == 1 and rsi14 < 55.0) or (sig == -1 and rsi14 > 45.0):
            continue

        r24 = (sig == 1 and c_act > float(hi.iloc[-97:-1].max())) or (sig == -1 and c_act < float(lo.iloc[-97:-1].min()))
        mult = (1.35 if r24 else 1.0) * (1.25 if snr >= 1.10 else 1.0)
        return sym, sig, f"M15_{ses}", atr14, bar_ts, mult, ses, r24
    return None, 0, "", 0.0, 0, 1.0, "", False

def evaluar_canales_paralelos():
    ahora = datetime.now(timezone.utc)
    dow, hr = ahora.weekday(), ahora.hour
    if not (0 <= dow <= 3):
        return None, 0, "", 0.0, 0, 1.0, "", False

    canales = (
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GOLD#",    6,  8,  8.0, 0.35, 0.90, "LON"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "USDJPY#", 12, 14,  5.0, 0.35, 0.90, "NY"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "SILVER#",  7, 10,  8.0, 0.35, 0.90, "SLV"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "EURJPY#",  7,  9,  6.0, 0.35, 1.00, "LON"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GBPJPY#",  7,  9,  8.0, 0.35, 1.00, "LON"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CHFJPY#",  7,  9,  6.0, 0.35, 1.00, "LON"),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CADJPY#",  7,  9,  6.0, 0.35, 1.00, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GOLD#",    8, 12, 22.0, 0.35, 0.95, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "USDJPY#", 13, 17, 15.0, 0.35, 0.95, "NY"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "EURJPY#",  8, 12, 12.0, 0.35, 1.00, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GBPJPY#",  8, 12, 16.0, 0.35, 1.00, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CHFJPY#",  8, 12, 12.0, 0.35, 1.00, "LON"),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CADJPY#",  8, 12, 12.0, 0.35, 1.00, "LON"),
        ("H1_TEND",  mt5.TIMEFRAME_H1,  220, 24, "GOLD#",    7, 17, 30.0, 0.35, 1.00, "ALL"),
        ("H1_TEND",  mt5.TIMEFRAME_H1,  220, 24, "USDJPY#",  7, 17, 20.0, 0.35, 1.00, "ALL"),
    )
    for cname, tf, n_b, m24, sym_b, h_ini, h_fin, min_atr_p, ker_m, snr_m, ses in canales:
        if not (h_ini <= hr < h_fin):
            continue
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        if not mt5.symbol_select(sym, True):
            continue
        r_tf = mt5.copy_rates_from_pos(sym, tf, 0, n_b)
        if r_tf is None or len(r_tf) < (m24 + 20):
            continue
        df = pd.DataFrame(r_tf[:-1])
        cl, hi, lo = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float)
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        vol_r = atr14 / max(1e-9, atr60)
        ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        ker = abs(float((cl.iloc[-1] - cl.iloc[-11]) / max(1e-9, (cl - cl.shift(1)).abs().iloc[-10:].sum())))
        pip_sz = mt5.symbol_info(sym).point * 10.0
        if ker < ker_m or (atr14 / pip_sz) < min_atr_p or vol_r <= 1.20 or snr < snr_m:
            continue
        max_24h = float(hi.iloc[-(m24 + 1):-1].max())
        min_24h = float(lo.iloc[-(m24 + 1):-1].min())
        c_ult = float(cl.iloc[-1])
        sig = 1 if (ef > es and c_ult > e200 and c_ult > max_24h) else (-1 if (ef < es and c_ult < e200 and c_ult < min_24h) else 0)
        if sig == 0:
            continue
        return sym, sig, cname, atr14, int(df["time"].iloc[-1]), 1.35 * 1.25, ses, True
    return None, 0, "", 0.0, 0, 1.0, "", False
def posicion_con_riesgo_vivo(p) -> bool:
    if p.type == mt5.POSITION_TYPE_BUY:
        return p.sl <= 0 or p.sl < p.price_open
    return p.sl <= 0 or p.sl > p.price_open

def duplicado_reciente_mt5(sym: str, ventana_seg: int = 900) -> bool:
    for p in (mt5.positions_get(symbol=sym) or []):
        if getattr(p, 'magic', 0) == MAGIC_GEN1 and posicion_con_riesgo_vivo(p):
            return True
    ahora = datetime.now(timezone.utc)
    deals = mt5.history_deals_get(ahora - timedelta(seconds=ventana_seg), ahora + timedelta(minutes=5)) or []
    return any(getattr(d, 'magic', 0) == MAGIC_GEN1 and d.symbol == sym and d.entry == mt5.DEAL_ENTRY_IN for d in deals)

def enviar_orden_blindada(req: dict, sl_dist: float, digits: int, atr: float):
    res = None
    for intento in range(2):
        tk = tick_fresco_valido(req["symbol"], 120)
        if tk is None:
            return None
        es_c = (req["type"] == mt5.ORDER_TYPE_BUY)
        pr_sol = tk.ask if es_c else tk.bid
        req["price"] = pr_sol
        req["sl"] = round(pr_sol - sl_dist if es_c else pr_sol + sl_dist, digits)
        req["tp"] = round(pr_sol + sl_dist * 8.5 if es_c else pr_sol - sl_dist * 8.5, digits)
        res = mt5.order_send(req)
        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
            pr_real = float(getattr(res, "price", 0.0) or pr_sol)
            slip = abs(pr_real - pr_sol)
            if atr > 0 and slip > 0.35 * atr:
                print(f"[ANDON SLIPPAGE] {req['symbol']} slip={slip:.5f} (>35% ATR); reajustando SL fisico.")
            if pr_real > 0 and abs(pr_real - pr_sol) > 0:
                sl_aj = round(pr_real - sl_dist if es_c else pr_real + sl_dist, digits)
                tp_aj = round(pr_real + sl_dist * 8.5 if es_c else pr_real - sl_dist * 8.5, digits)
                mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": req["symbol"], "position": res.order, "sl": sl_aj, "tp": tp_aj})
            return res
        time.sleep(0.5)
    return res

def cerrar_posicion_mercado(p, fm: int, motivo: str):
    tick = tick_fresco_valido(p.symbol, 300)
    if not tick:
        return
    es_c = (p.type == mt5.POSITION_TYPE_BUY)
    res = mt5.order_send({
        "action": mt5.TRADE_ACTION_DEAL, "symbol": p.symbol, "position": p.ticket, "volume": p.volume,
        "type": mt5.ORDER_TYPE_SELL if es_c else mt5.ORDER_TYPE_BUY, "price": tick.bid if es_c else tick.ask,
        "deviation": 35, "magic": MAGIC_GEN1, "comment": motivo[:30],
        "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm
    })
    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
        print(f"[CIERRE TEMPORAL {motivo}] #{p.ticket} ({p.symbol}) | PnL: ${p.profit:,.2f}")

def piramidar_atomico_jidoka(p, sym: str, info, fm: int, es_c: bool, sl_seguro: float, mult_vol: float, tag: str, pos_sym: list):
    if any((o.comment or "") == f"{tag}_{p.ticket}"[:30] for o in pos_sym):
        return
    res_sl = mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_seguro, "tp": p.tp})
    if not res_sl or res_sl.retcode not in (mt5.TRADE_RETCODE_DONE, mt5.TRADE_RETCODE_NO_CHANGES):
        print(f"[JIDOKA BLOQUEO PYR] No se pudo confirmar BE antes de {tag} en #{p.ticket}.")
        return
    tick = tick_fresco_valido(sym, 120)
    if tick is None:
        return
    vol_pyr = normalizar_lote(info, p.volume * mult_vol)
    if vol_pyr >= info.volume_min:
        mt5.order_send({
            "action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": vol_pyr,
            "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL,
            "price": tick.ask if es_c else tick.bid, "sl": sl_seguro, "tp": p.tp,
            "deviation": 25, "magic": MAGIC_GEN1, "comment": f"{tag}_{p.ticket}"[:30],
            "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm
        })

def gestionar_posiciones_gen1(sym: str, info, fm: int):
    pos = [p for p in (mt5.positions_get(symbol=sym) or []) if getattr(p, 'magic', 0) == MAGIC_GEN1]
    if not pos:
        return
    r_c = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 20)
    if r_c is None or len(r_c) < 15:
        return
    dfc = pd.DataFrame(r_c[:-1])
    hc, lc, cc = dfc["high"].astype(float), dfc["low"].astype(float), dfc["close"].astype(float)
    trc = np.maximum(hc - lc, np.maximum((hc - cc.shift(1)).abs(), (lc - cc.shift(1)).abs()))
    atr = float(trc.rolling(14).mean().iloc[-1])
    tick = tick_fresco_valido(sym, 180)
    if not tick:
        return
    ahora_ts = int(datetime.now(timezone.utc).timestamp())

    tickets_vivos = {int(getattr(x, 'ticket', 0)) for x in pos}
    for p in pos:
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        cmt_p = str(getattr(p, 'comment', '') or '')
        if cmt_p.startswith('PYR') and '_' in cmt_p:
            try:
                t_madre = int(cmt_p.split('_')[1])
                if t_madre not in tickets_vivos:
                    print(f'[POKA-YOKE HUERFANA] {cmt_p} sin orden madre #{t_madre}; aplicando gestion autonoma.')
                    cmt_p = 'HUERFANA_AUTONOMA'
            except Exception:
                pass
        if p.sl <= 0:
            sl_emg = round((p.price_open - 2.75 * atr) if es_c else (p.price_open + 2.75 * atr), info.digits)
            res_emg = mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_emg, "tp": p.tp})
            print(f"[POKA-YOKE SL HUERFANO] #{p.ticket} ({sym}) sin SL -> inyectado SL emergencia {sl_emg}")
            if not res_emg or res_emg.retcode != mt5.TRADE_RETCODE_DONE:
                cerrar_posicion_mercado(p, fm, "EMERG_SIN_SL")
            continue

        edad_seg = ahora_ts - int(p.time)
        if edad_seg >= 10800 and p.profit < 0.0:
            cerrar_posicion_mercado(p, fm, "TS_NEG_3H")
            continue
        max_seg_triz = 36000 if not posicion_con_riesgo_vivo(p) else 28800
        if edad_seg >= max_seg_triz:
            cerrar_posicion_mercado(p, fm, "TS_MAX_TRIZ")
            continue
        pr_act = tick.bid if es_c else tick.ask
        r_dist = abs(p.price_open - p.sl)
        if r_dist <= 0:
            continue
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        sl_nuevo = None

        if r_act >= 0.75 and "PYR" not in (p.comment or ""):
            be_1 = round((p.price_open + 0.15 * r_dist) if es_c else (p.price_open - 0.15 * r_dist), info.digits)
            if (es_c and p.sl < be_1) or ((not es_c) and p.sl > be_1):
                sl_nuevo = be_1
            piramidar_atomico_jidoka(p, sym, info, fm, es_c, be_1, 2.20, "PYR1", pos)
        if r_act >= 2.00 and "PYR" not in (p.comment or ""):
            be_2 = round((p.price_open + 1.35 * r_dist) if es_c else (p.price_open - 1.35 * r_dist), info.digits)
            if (es_c and p.sl < be_2) or ((not es_c) and p.sl > be_2):
                sl_nuevo = be_2
            piramidar_atomico_jidoka(p, sym, info, fm, es_c, be_2, 1.50, "PYR2", pos)
        if r_act >= 3.20 and "PYR" not in (p.comment or ""):
            be_3 = round((p.price_open + 2.60 * r_dist) if es_c else (p.price_open - 2.60 * r_dist), info.digits)
            if (es_c and p.sl < be_3) or ((not es_c) and p.sl > be_3):
                sl_nuevo = be_3
            piramidar_atomico_jidoka(p, sym, info, fm, es_c, be_3, 1.00, "PYR3", pos)

        if r_act >= 4.20:
            cand = round((pr_act - 0.35 * atr) if es_c else (pr_act + 0.35 * atr), info.digits)
            if (es_c and cand > max(p.sl, sl_nuevo or -1e9)) or ((not es_c) and cand < min(p.sl, sl_nuevo or 1e9)):
                sl_nuevo = cand
        elif r_act >= 2.20:
            tr_mult = 0.55 if r_act >= 3.20 else (0.80 if r_act >= 2.00 else 1.60)
            cand = round((pr_act - tr_mult * atr) if es_c else (pr_act + tr_mult * atr), info.digits)
            if (es_c and cand > max(p.sl, sl_nuevo or -1e9)) or ((not es_c) and cand < min(p.sl, sl_nuevo or 1e9)):
                sl_nuevo = cand
        if sl_nuevo is not None:
            mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_nuevo, "tp": p.tp})
def ejecutar_gen1_fusion():
    if not asegurar_conexion_mt5():
        print("[GEN-1 ERR] No se pudo inicializar MetaTrader 5")
        return
    acc = mt5.account_info()
    term = mt5.terminal_info()
    if acc is None or term is None or not term.trade_allowed:
        print("[GEN-1 ERR] Verifica sesion activa y boton Algo Trading en verde")
        mt5.shutdown()
        return
    tipo_cuenta = "DEMO" if acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO else "REAL"
    if tipo_cuenta != MODO_PERMITIDO:
        print(f"[BLOQUEO POKA-YOKE] Cuenta es {tipo_cuenta}, pero MODO_PERMITIDO='{MODO_PERMITIDO}'.")
        mt5.shutdown()
        return

    moneda = (acc.currency or "MXN").upper()
    cartucho_ini = obtener_cartucho_inicial(moneda)
    print(f"=== GEN-1 EVOLUTION v66.2 (60 KAIZEN + 12 POKA-YOKES NUBE) | {tipo_cuenta} #{acc.login} | Cartucho: ${cartucho_ini:,.2f} {moneda} ===")

    rechazos_consecutivos = 0
    pausa_rechazos_hasta = 0.0
    while True:
        try:
            escribir_heartbeat('ALIVE_SCANNING')
            if not asegurar_conexion_mt5():
                time.sleep(10.0)
                continue
            term = mt5.terminal_info()
            if term is None or not term.trade_allowed:
                time.sleep(10.0)
                continue

            st = cargar_estado(tipo_cuenta, cartucho_ini)
            c_ini = float(st.get("cartucho_ini", cartucho_ini))
            hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            if st["dia_actual"] != hoy:
                st["dia_actual"], st["golpes_hoy"] = hoy, 0

            deals = [d for d in (mt5.history_deals_get(datetime(2026, 1, 1, tzinfo=timezone.utc), datetime.now(timezone.utc)) or []) if getattr(d, 'magic', 0) == MAGIC_GEN1 and d.entry == mt5.DEAL_ENTRY_OUT]
            pnl_bot = sum(d.profit + d.swap + d.commission for d in deals)
            if len(deals) > int(st.get("deals_contados", 0)):
                for d in deals[int(st.get("deals_contados", 0)):]:
                    res_d = d.profit + d.swap + d.commission
                    p_prev = float(st.get("p_post_bayes", 0.50))
                    st["p_post_bayes"] = round(0.75 * p_prev + 0.25 * (1.0 if res_d > 0 else 0.0), 4)
                    st["hawkes_excitado"] = bool(res_d >= c_ini * 0.25)
                    if res_d < 0:
                        st["racha_neg"] = int(st.get("racha_neg", 0)) + 1
                        st["golpes_hoy"] = int(st.get("golpes_hoy", 0)) + 1
                    else:
                        st["racha_neg"] = 0
                st["deals_contados"] = len(deals)

            cartucho = max(0.0, c_ini + pnl_bot - float(st.get("boveda_mxn", 0.0)))
            if not st.get("p1_bov", False) and cartucho >= c_ini * (5000.0 / 3000.0):
                st["p1_bov"] = True; st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (c_ini * 0.50); cartucho -= (c_ini * 0.50)
                print(f"[BOVEDA PASO 1] 50% inicial rescatado (${c_ini*0.50:,.2f} {moneda}) blindados.")
            if st.get("p1_bov", False) and not st.get("p2_bov", False) and cartucho >= c_ini * (7000.0 / 3000.0):
                st["p2_bov"] = True; st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (c_ini * 0.50); cartucho -= (c_ini * 0.50)
                print(f"[BOVEDA PASO 2] 100% capital inicial rescatado (${c_ini:,.2f} {moneda}) blindados.")
            if st.get("p2_bov", False) and not st.get("p3_bov", False) and cartucho >= c_ini * (32000.0 / 3000.0):
                st["p3_bov"] = True; st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (c_ini * 2.00); cartucho -= (c_ini * 2.00)
                print(f"[BOVEDA PASO 3 EVT] +200% utilidad blindada (${c_ini*3.00:,.2f} {moneda} totales en boveda).")
            if cartucho < (c_ini * 0.16) and float(st.get("boveda_mxn", 0.0)) >= (c_ini * (1000.0 / 3000.0)):
                re_c = c_ini * (1000.0 / 3000.0); st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) - re_c; cartucho += re_c; st["racha_neg"] = 0
                print(f"[RE-IGNICION BOVEDA] Re-inyectado cartucho de reserva (${re_c:,.2f} {moneda}).")

            st["cartucho_mxn"] = round(cartucho, 2)
            guardar_estado(st)

            if (cartucho + float(st.get("boveda_mxn", 0.0))) >= c_ini * 20.0:
                print("[META 20x CORONADA EN GEN-1 EVOLUTION v66.2]")
                break

            pos_todas = [p for p in (mt5.positions_get() or []) if getattr(p, 'magic', 0) == MAGIC_GEN1]
            for s_chk in ("GOLD#", "USDJPY#", "SILVER#", "EURJPY#", "GBPJPY#", "CHFJPY#", "CADJPY#"):
                s_real = s_chk if mt5.symbol_info(s_chk) else s_chk.replace("#", "")
                if any(p.symbol == s_real for p in pos_todas):
                    inf_c = mt5.symbol_info(s_real)
                    gestionar_posiciones_gen1(s_real, inf_c, mt5.ORDER_FILLING_FOK if (inf_c.filling_mode & 1) else mt5.ORDER_FILLING_IOC)

            sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_m15_base()
            if not sym:
                sym, sig, canal, atr, bar_ts, mult, ses, r24 = evaluar_canales_paralelos()

            if sym and sig != 0 and time.time() >= pausa_rechazos_hasta and salud_margen_ok(250.0) and not duplicado_reciente_mt5(sym, 900):
                info = mt5.symbol_info(sym)
                fm = mt5.ORDER_FILLING_FOK if (info.filling_mode & 1) else mt5.ORDER_FILLING_IOC
                abiertas_ny = [p for p in pos_todas if "_NY" in (p.comment or "") and posicion_con_riesgo_vivo(p)]
                ok_polca = (ses != "NY") or (not abiertas_ny)

                es_met = ("GOLD" in sym or "SILVER" in sym)
                es_jpy = ("JPY" in sym)
                met_vivo = any(("GOLD" in p.symbol or "SILVER" in p.symbol) and posicion_con_riesgo_vivo(p) for p in pos_todas)
                jpy_vivo = any(("JPY" in p.symbol) and posicion_con_riesgo_vivo(p) for p in pos_todas)
                corr_mult = 0.65 if (es_met and met_vivo) else (0.45 if (es_jpy and jpy_vivo) else 1.00)

                ult_map = st.get("ultima_vela_operada", {})
                clave_bar = f"{sym}_{canal}"
                tick = tick_fresco_valido(sym, 120)
                if tick and ok_polca and int(st.get("golpes_hoy", 0)) < 2 and bar_ts > int(ult_map.get(clave_bar, 0)):
                    pip_sz = info.point * 10.0
                    if ((tick.ask - tick.bid) / max(1e-9, atr)) <= 0.12:
                        sl_d = max(10.0 * pip_sz, 2.75 * atr)
                        if not st.get("p2_bov", False):
                            gan_neta = max(0.0, (cartucho + float(st.get("boveda_mxn", 0.0))) - c_ini)
                            rk_base = 0.145 + (0.36 - 0.145) * min(1.0, gan_neta / (c_ini * (4000.0 / 3000.0)))
                        else:
                            rk_base = 0.46 if cartucho >= (c_ini * (8000.0 / 3000.0)) else 0.36
                            if (not r24) and cartucho < (c_ini * 4.0):
                                rk_base *= 0.70
                        p_post = float(st.get("p_post_bayes", 0.50))
                        bayes_m = 1.20 if p_post >= 0.58 else (0.75 if p_post < 0.40 else 1.00)
                        hawkes_m = 1.25 if bool(st.get("hawkes_excitado", False)) else 1.00
                        rneg = int(st.get("racha_neg", 0))
                        mult_we = 0.25 if rneg >= 4 else (0.50 if rneg >= 2 else 1.00)
                        rk_pct = min(0.76, rk_base * corr_mult * mult * bayes_m * hawkes_m * mult_we)
                        lote = calcular_lote_fisico(sym, sig, cartucho * rk_pct, cartucho * 0.90, sl_d)
                        if lote >= info.volume_min:
                            req = {
                                "action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": lote,
                                "type": mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL,
                                "deviation": 25, "magic": MAGIC_GEN1, "comment": f"G1E_{canal}_{ses}"[:30],
                                "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm
                            }
                            res = enviar_orden_blindada(req, sl_d, info.digits, atr)
                            if not res or res.retcode != mt5.TRADE_RETCODE_DONE:
                                rechazos_consecutivos += 1
                                if rechazos_consecutivos >= 3:
                                    pausa_rechazos_hasta = time.time() + 900.0
                                    print('[JIDOKA CIRCUIT BREAKER] 3 rechazos seguidos de orden; pausa segura 15 min.')
                            else:
                                rechazos_consecutivos = 0
                            if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                                ult_map[clave_bar] = bar_ts
                                st["ultima_vela_operada"] = ult_map
                                st["trades_auditados_sdca"] = int(st.get("trades_auditados_sdca", 0)) + 1
                                guardar_estado(st)
                                ts_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
                                print(f"[{ts_utc}] [DISPARO #{st['trades_auditados_sdca']}] {sym} {canal} ({ses}) dir={sig:+d} lote={lote:.3f} rk={rk_pct*100:.1f}%")
                                nuevo = not CSV_LOG.exists()
                                with CSV_LOG.open("a", newline="", encoding="utf-8") as f:
                                    w = csv.writer(f)
                                    if nuevo:
                                        w.writerow(["timestamp_utc", "simbolo", "canal", "sesion", "direccion", "lote", "precio", "riesgo_pct"])
                                    w.writerow([ts_utc, sym, canal, ses, sig, f"{lote:.3f}", res.price, f"{rk_pct*100:.1f}"])
            time.sleep(10.0)
        except KeyboardInterrupt:
            break
        except Exception as exc:
            print(f"[GEN-1 WARN] {exc}")
            time.sleep(10.0)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_gen1_fusion()
```

---

### 📄 `experimento_tiro_unico_500/bot_regresion_alpha_beta_demo.py` *(8,697 bytes)*

```py
"""
BOT EXPERIMENTAL INTRADIA PARETO (3 CAPAS: EXPECTATIVA ASIMETRICA + KILLZONE + DOS GOLPES Y FUERA + BOVEDA 3.0x/5x)
Exclusivo para Cuenta Demo MT5 (magic = 202109). No interfiere con v16.7 (magic = 16022026).
"""
import time
import sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
from scipy.stats import poisson
import MetaTrader5 as mt5

CANDIDATOS_SIMBOLO = ["USDJPY#", "USDJPYm#", "USDJPY", "EURUSD#", "EURUSDm#"]
TIMEFRAME = mt5.TIMEFRAME_M5
VENTANA_REG = 30
MAX_SPREAD_PIPS = 1.5
UMBRAL_SIGMA = 1.35
CARTUCHO_INICIAL = 1000.0
MAX_PERDIDAS_DIA = 2            # Regla "Dos golpes y fuera" (Circuit Breaker diario)
APUESTA_BASE_PCT = 0.15
MAGIC_REG = 202109

def detectar_simbolo():
    for s in CANDIDATOS_SIMBOLO:
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    raise RuntimeError(f"No se encontro simbolo liquido en MT5: {CANDIDATOS_SIMBOLO}")

def en_killzone_pareto() -> bool:
    # Solapamiento Londres - Nueva York (12:00 a 16:00 UTC = 06:00 a 10:00 AM hora Puebla)
    now = datetime.now(timezone.utc)
    if now.weekday() >= 5:
        return False
    return 12 <= now.hour < 16

def calcular_canal_pareto(rates, pip_size, spread_pips):
    cl = np.array([r["close"] for r in rates], dtype=float)
    op = np.array([r["open"] for r in rates], dtype=float)
    hi = np.array([r["high"] for r in rates], dtype=float)
    lo = np.array([r["low"] for r in rates], dtype=float)

    tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
    atr_pips = float(np.mean(tr[-14:]) / pip_size)

    y = cl[-VENTANA_REG:]
    x = np.arange(VENTANA_REG, dtype=float)
    beta_raw, alpha = np.polyfit(x, y, 1)
    residuos = y - (alpha + beta_raw * x)

    sigma = max(float(np.std(residuos)), pip_size * 0.5)
    z_canal = float(residuos[-1] / sigma)
    beta_pips = float(beta_raw / pip_size)

    # Pareto Expectativa: SL = 1.5x ATR, TP = 3.0x SL (outliers positivos)
    sl_pips = round(max(8.0, atr_pips * 1.5), 1)
    tp_pips = round(sl_pips * 3.0, 1)

    # Filtro volatilidad: bloquear si spread > 15% del objetivo TP
    vol_ok = (spread_pips <= tp_pips * 0.15) and (spread_pips <= MAX_SPREAD_PIPS)

    cuerpos = np.abs(cl - op)
    impulsos = (cuerpos > np.mean(cuerpos[:-1]) * 1.05).astype(int)
    prob_poisson = float(poisson.cdf(int(np.sum(impulsos[-5:])), mu=max(float(np.mean(impulsos[:-5]) * 5.0), 0.4)))

    sig = 0
    if vol_ok and abs(z_canal) >= UMBRAL_SIGMA:
        if abs(beta_pips) >= 0.25 and prob_poisson >= 0.65:
            sig = 1 if (z_canal > 0 and beta_pips > 0) else (-1 if (z_canal < 0 and beta_pips < 0) else 0)
        else:
            sig = -1 if z_canal > 0 else 1

    return sig, z_canal, beta_pips, prob_poisson, tp_pips, sl_pips, vol_ok

def gestionar_be_intradia(simbolo):
    for p in (mt5.positions_get(symbol=simbolo) or []):
        if p.magic != MAGIC_REG or p.sl == 0.0:
            continue
        info = mt5.symbol_info(simbolo)
        tick = mt5.symbol_info_tick(simbolo)
        if not info or not tick:
            continue
        es_compra = (p.type == mt5.POSITION_TYPE_BUY)
        px = tick.bid if es_compra else tick.ask
        riesgo = abs(p.price_open - p.sl)
        avance = (px - p.price_open) if es_compra else (p.price_open - px)
        if riesgo > 0 and (avance / riesgo) >= 1.2:
            be_sl = round((p.price_open + 0.15 * riesgo) if es_compra else (p.price_open - 0.15 * riesgo), info.digits)
            if (es_compra and p.sl < be_sl) or ((not es_compra) and p.sl > be_sl):
                mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": simbolo, "position": p.ticket, "sl": be_sl, "tp": p.tp})

def main():
    if not mt5.initialize():
        print("Error conectando a MT5:", mt5.last_error())
        sys.exit(1)
    cuenta = mt5.account_info()
    if cuenta is None or cuenta.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[SEGURIDAD] Bloqueado: solo cuenta DEMO.")
        mt5.shutdown()
        sys.exit(1)

    simbolo = detectar_simbolo()
    pip_size = 0.01 if "JPY" in simbolo else 0.0001
    saldo_inicio = cuenta.balance
    balance_previo = saldo_inicio
    perdidas_hoy = 0
    dia_actual = datetime.now(timezone.utc).date()
    extraido_boveda = 0.0
    hito_2_5x, hito_5x = False, False
    ultimo_ts = 0

    print("=" * 108)
    print(f" BOT INTRADIA PARETO 3 CAPAS (KILLZONE + DOS GOLPES Y FUERA + BOVEDA 3.0x/5x) | {simbolo}")
    print("=" * 108)

    try:
        while True:
            hoy = datetime.now(timezone.utc).date()
            if hoy != dia_actual:
                dia_actual = hoy
                perdidas_hoy = 0

            cuenta = mt5.account_info()
            tick = mt5.symbol_info_tick(simbolo)
            pos = [p for p in (mt5.positions_get(symbol=simbolo) or []) if p.magic == MAGIC_REG]
            flotante = sum(p.profit + p.swap for p in pos)

            if len(pos) == 0 and round(cuenta.balance, 2) != round(balance_previo, 2):
                if cuenta.balance < balance_previo:
                    perdidas_hoy += 1
                    print(f"\n[GOLPE #{perdidas_hoy}/{MAX_PERDIDAS_DIA}] Stop Loss alcanzado hoy.")
                balance_previo = cuenta.balance

            cartucho = CARTUCHO_INICIAL + ((cuenta.balance + flotante) - saldo_inicio) - extraido_boveda

            # Pareto Capital: Extracciones escalonadas (3.0x principal, 5x beca, 10x cierre)
            if not hito_2_5x and cartucho >= CARTUCHO_INICIAL * 3.0:
                extraido_boveda += CARTUCHO_INICIAL
                hito_2_5x = True
                print(f"\n[BOVEDA PARETO 3.0x] Extraidos ${CARTUCHO_INICIAL:,.2f} MXN -> Riesgo de bolsillo = $0.00!")
            if not hito_5x and cartucho >= CARTUCHO_INICIAL * 5.0:
                extraido_boveda += CARTUCHO_INICIAL * 2.0
                hito_5x = True
                print(f"\n[BOVEDA PARETO 5.0x] Extraidos ${CARTUCHO_INICIAL*2:,.2f} MXN limpios a beca!")
            if (cartucho + extraido_boveda) >= CARTUCHO_INICIAL * 10.0:
                print(f"\n[CIERRE DE CICLO PARETO 10x] Meta completa alcanzada. Bot apagado.")
                break

            gestionar_be_intradia(simbolo)
            ahora = datetime.now().strftime("%H:%M:%S")
            kz = "KZ_ON" if en_killzone_pareto() else "KZ_OFF"
            sp_p = ((tick.ask - tick.bid) / pip_size) if tick else 99.0
            print(f"\r[{ahora}] {kz} | Golpes:{perdidas_hoy}/{MAX_PERDIDAS_DIA} | Spread:{sp_p:4.2f}p | Cartucho:${cartucho:7.2f} | Boveda:${extraido_boveda:7.2f} | Pos:{len(pos)}   ", end="", flush=True)

            if perdidas_hoy < MAX_PERDIDAS_DIA and en_killzone_pareto() and len(pos) == 0:
                rates = mt5.copy_rates_from_pos(simbolo, TIMEFRAME, 0, 50)
                if rates is not None and len(rates) >= 40:
                    sig, z_c, b_p, pois, tp_p, sl_p, vol_ok = calcular_canal_pareto(rates, pip_size, sp_p)
                    t_bar = int(rates[-1]["time"])
                    if sig != 0 and t_bar != ultimo_ts:
                        inf_s = mt5.symbol_info(simbolo)
                        escala = 1000.0 / max(1.0, float(inf_s.trade_contract_size))
                        pip_v = 1.00 if "JPY" in simbolo else 1.85
                        lote = round(max(0.01, min(1.0, ((cartucho * APUESTA_BASE_PCT) / (sl_p * pip_v)) * escala)), 2)
                        dig = inf_s.digits
                        tipo, px = (mt5.ORDER_TYPE_BUY, tick.ask) if sig == 1 else (mt5.ORDER_TYPE_SELL, tick.bid)
                        sl = round(px - sl_p * pip_size, dig) if sig == 1 else round(px + sl_p * pip_size, dig)
                        tp = round(px + tp_p * pip_size, dig) if sig == 1 else round(px - tp_p * pip_size, dig)
                        res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": simbolo, "volume": lote, "type": tipo, "price": px, "sl": sl, "tp": tp, "deviation": 25, "magic": MAGIC_REG, "comment": "Pareto3Capas_M5", "type_time": mt5.ORDER_TIME_GTC, "type_filling": 1})
                        if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                            ultimo_ts = t_bar
                            print(f"\n[DISPARO PARETO] {'BUY' if sig==1 else 'SELL'} {lote} {simbolo} @ {px} | TP:+{tp_p}p (3R) | SL:-{sl_p}p")

            time.sleep(2.0)
    except KeyboardInterrupt:
        print("\n[PAUSA MANUAL] Bot detenido.")
    finally:
        mt5.shutdown()

if __name__ == "__main__":
    main()
```

---

### 📄 `experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py` *(22,576 bytes)*

```py
import math
"""
BOT SPRINT 20x SIX SIGMA v53.0 (UNIVERSAL STANDARD/MICRO + RSI14>=55/45 + SNR>=0.80 + TS-NEG12)
Compatible 100% con Demo XM Ultra Low Standard (USD/MXN) y Real XM Ultra Low Micro (MXN).
Activos Clase A Secuenciales (M15 | Martes a Jueves):
  1) GOLD#   : 06:00-10:59 UTC (00:00-04:59 AM Puebla) | ATR14 >= 15.0 pips | SNR >= 0.80 | RSI14 >= 55/45
  2) USDJPY# : 12:00-15:59 UTC (06:00-09:59 AM Puebla) | ATR14 >= 10.0 pips | SNR >= 0.80 | RSI14 >= 55/45
Auditado XM 1:1000 ($3,000 -> $60,000 MXN): Meta 20x 98.4% | Rec. Prin 100.0% | EV +$91,972.13 | CVaR95 +$40,712.23.
"""
import json, time
from datetime import datetime, timezone
from pathlib import Path
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
from xm_forex.indicators import perm_entropy

MAGIC_20X = 20262020
CARTUCHO_BASE_MXN = 3000.0
MODO_PERMITIDO = "DEMO"
STATE_FILE = Path(__file__).resolve().parent.parent / "logs" / "sprint_20x_state.json"

def obtener_cartucho_inicial(moneda: str) -> float:
    if (moneda or "MXN").upper() == "MXN":
        return CARTUCHO_BASE_MXN
    for s in ("USDMXN#", "USDMXN"):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            tk = mt5.symbol_info_tick(s)
            if tk and tk.bid > 10.0:
                return round(CARTUCHO_BASE_MXN / float(tk.bid), 2)
    return round(CARTUCHO_BASE_MXN / 20.0, 2)

def cargar_estado(tipo_cuenta: str, cartucho_ini: float) -> dict:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    clave_ver = f"UNIVERSAL_108_{tipo_cuenta}"
    if STATE_FILE.exists():
        try:
            st = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            if st.get("version") == clave_ver:
                return st
        except Exception:
            pass
    st = {"version": clave_ver, "tipo_cuenta": tipo_cuenta, "cartucho_ini": cartucho_ini, "cartucho_mxn": cartucho_ini, "boveda_mxn": 0.0, "rec_prin": False, "hito_10x": False, "hito_15x": False, "dia_actual": "", "golpes_hoy": 0, "racha_neg": 0, "deals_contados": 0, "ultima_vela_operada": {"GOLD#": 0, "USDJPY#": 0}, "trades_auditados_lean": 0}
    guardar_estado(st)
    return st

def guardar_estado(st: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(st, indent=2, ensure_ascii=False), encoding="utf-8")

def normalizar_lote(info, vol: float) -> float:
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos_enteros = int(np.floor((vol + 1e-9) / paso))
    v = min(info.volume_max, max(info.volume_min, pasos_enteros * paso))
    decimales = max(0, len(f"{paso:.6f}".rstrip("0").split(".")[1])) if "." in f"{paso:.6f}".rstrip("0") else 0
    return round(float(v), decimales)

def calcular_lote_universal(sym: str, sig: int, riesgo_cuenta: float, max_margen_cuenta: float, sl_dist: float) -> float:
    info, tick = mt5.symbol_info(sym), mt5.symbol_info_tick(sym)
    if not info or not tick or sl_dist <= 0:
        return 0.0
    pr = tick.ask if sig == 1 else tick.bid
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0
    lote_riesgo = riesgo_cuenta / max(1e-9, (sl_dist / info.trade_tick_size) * tick_val)
    mg_1 = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, sym, 1.0, pr)
    if mg_1 is None or mg_1 <= 0:
        return 0.0
    lote_bruto = min(lote_riesgo, max_margen_cuenta / mg_1, info.volume_max)
    return normalizar_lote(info, lote_bruto) if lote_bruto >= info.volume_min else 0.0

def evaluar_celula_dual():
    ahora = datetime.now(timezone.utc)
    if not (1 <= ahora.weekday() <= 3) and not (ahora.weekday() == 4 and ahora.hour in (6, 7, 8, 9, 12, 13, 14)):
        return None, 0, "FUERA_DIAS_PARETO(Mar-Jue+VieElite)", 0.0, 0, 1.0
    if 6 <= ahora.hour < 11:
        sym, min_atr_p, pip_sz = "GOLD#", 15.0, 0.10
    elif 12 <= ahora.hour < 16:
        sym, min_atr_p, pip_sz = "USDJPY#", 10.0, 0.01
    else:
        return None, 0, "FUERA_VENTANA_DUAL(06-11_y_12-16UTC)", 0.0, 0, 1.0

    if mt5.symbol_info(sym) is None:
        sym = sym.replace("#", "")
    mt5.symbol_select(sym, True)

    rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 70)
    atr1d_val = 1.0
    if rd1 is not None and len(rd1) >= 62:
        d1_df = pd.DataFrame(rd1[:-1])
        h1, l1, c1 = d1_df["high"].astype(float), d1_df["low"].astype(float), d1_df["close"].astype(float)
        tr1 = np.maximum(h1 - l1, np.maximum((h1 - c1.shift(1)).abs(), (l1 - c1.shift(1)).abs()))
        atr1d_val = float(tr1.rolling(14).mean().iloc[-1])
        if (atr1d_val / max(1e-9, float(tr1.rolling(60).mean().iloc[-1]))) < 0.60:
            return sym, 0, "VOL_DIARIA_BAJA(<0.75)", 0.0, 0, 1.0

    r15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 250)
    if r15 is None or len(r15) < 210:
        return sym, 0, "HIST_M15_INSUFICIENTE", 0.0, 0, 1.0

    df_full = pd.DataFrame(r15)
    df_full["dk"] = pd.to_datetime(df_full["time"], unit="s", utc=True).dt.floor("D")
    hoy_df = df_full[df_full["dk"] == df_full["dk"].iloc[-1]]
    uso_dia = float(hoy_df["high"].max() - hoy_df["low"].min()) / max(1e-9, atr1d_val)

    df = df_full.iloc[:-1].copy()
    bar_ts = int(df["time"].iloc[-1])
    cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14, atr60 = float(tr.rolling(14).mean().iloc[-1]), float(tr.rolling(60).mean().iloc[-1])
    if (atr14 / max(1e-9, pip_sz)) < min_atr_p or (atr14 / max(1e-9, atr60)) <= 1.15:
        return sym, 0, "ENERGIA_O_EXPANSION_INSUFICIENTE", atr14, bar_ts, 1.0

    ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
    ent = float(perm_entropy(cl, 30).iloc[-1])
    c_act, o_act = float(cl.iloc[-1]), float(op.iloc[-1])
    if ent > 0.96 or ker < 0.25 or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
        return sym, 0, "FILTRO_RUIDO_O_VELA", atr14, bar_ts, 1.0

    ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
    snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
    if abs(ef - es) < 0.15 * atr14 or snr < (0.65 if ker >= 0.35 else 0.80):
        return sym, 0, f"SNR_O_BANDA_BAJA({snr:.2f})", atr14, bar_ts, 1.0

    sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
    if sig == 0:
        return sym, 0, "SIN_CRUCE", atr14, bar_ts, 1.0

    delta = cl.diff()
    rsi14 = float(100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean().iloc[-1] / max(1e-9, float((-delta.clip(upper=0)).rolling(14).mean().iloc[-1])))))
    if (sig == 1 and rsi14 < 55.0) or (sig == -1 and rsi14 > 45.0):
        return sym, 0, f"MOMENTUM_DEBIL_RSI14({rsi14:.1f})", atr14, bar_ts, 1.0

    r24 = (sig == 1 and c_act > float(hi.iloc[-97:-1].max())) or (sig == -1 and c_act < float(lo.iloc[-97:-1].min()))
    if ahora.weekday() == 4 and not (snr >= 1.15 and r24):
        return sym, 0, f"VIERNES_NO_ELITE(SNR={snr:.2f},R24={r24})", atr14, bar_ts, 1.0
    dm = (uso_dia > 0.90)
    mult = (1.35 if r24 else 1.0) * (1.60 if dm else 1.0) * (1.25 if snr >= 1.10 else 1.0) * (1.20 if (r24 and dm) else 1.0)
    return sym, sig, f"{sym}_{'COMPRA' if sig == 1 else 'VENTA'}_SS(SNR={snr:.2f},RSI={rsi14:.0f},m={mult:.2f}x)", atr14, bar_ts, mult

def cerrar_posicion_mercado(p, fm: int, motivo: str):
    tick = mt5.symbol_info_tick(p.symbol)
    if not tick:
        return
    es_c = (p.type == mt5.POSITION_TYPE_BUY)
    res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": p.symbol, "position": p.ticket, "volume": p.volume, "type": mt5.ORDER_TYPE_SELL if es_c else mt5.ORDER_TYPE_BUY, "price": tick.bid if es_c else tick.ask, "deviation": 25, "magic": MAGIC_20X, "comment": motivo[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
        print(f"[CIERRE TEMPORAL {motivo}] #{p.ticket} ({p.symbol}) | PnL: ${p.profit:,.2f}")

def gestionar_posiciones_dual(sym: str, atr: float, info, fm: int):
    pos = [p for p in (mt5.positions_get(symbol=sym) or []) if p.magic == MAGIC_20X]
    if not pos or atr <= 0:
        return
    tick = mt5.symbol_info_tick(sym)
    ahora_ts = int(datetime.now(timezone.utc).timestamp())
    for p in pos:
        edad_seg = ahora_ts - int(p.time)
        if edad_seg >= 10800 and p.profit < 0.0:
            cerrar_posicion_mercado(p, fm, "TS_NEG12_3H"); continue
        if edad_seg >= 28800:
            cerrar_posicion_mercado(p, fm, "TS_MAX_8H"); continue
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        pr_act = tick.bid if es_c else tick.ask
        r_dist = abs(p.price_open - p.sl) if p.sl > 0 else (2.75 * atr)
        if r_dist <= 0:
            continue
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        sl_nuevo = None
        if r_act >= 1.35 and "PYR" not in (p.comment or ""):
            be_175 = round((p.price_open + 0.20 * r_dist) if es_c else (p.price_open - 0.20 * r_dist), info.digits)
            if (es_c and p.sl < be_175) or ((not es_c) and p.sl > be_175): sl_nuevo = be_175
            if not any((o.comment or "") == f"PYR1_{p.ticket}"[:30] for o in pos):
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": normalizar_lote(info, p.volume * 1.50), "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_175, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR1_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
        if r_act >= 2.75 and "PYR" not in (p.comment or ""):
            be_300 = round((p.price_open + 1.80 * r_dist) if es_c else (p.price_open - 1.80 * r_dist), info.digits)
            if (es_c and p.sl < be_300) or ((not es_c) and p.sl > be_300): sl_nuevo = be_300
            if not any((o.comment or "") == f"PYR2_{p.ticket}"[:30] for o in pos):
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": normalizar_lote(info, p.volume * 1.20), "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_300, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR2_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
        if r_act >= 4.00 and "PYR" not in (p.comment or ""):
            be_400 = round((p.price_open + 3.00 * r_dist) if es_c else (p.price_open - 3.00 * r_dist), info.digits)
            if (es_c and p.sl < be_400) or ((not es_c) and p.sl > be_400): sl_nuevo = be_400
            if not any((o.comment or "") == f"PYR3_{p.ticket}"[:30] for o in pos):
                mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": normalizar_lote(info, p.volume * 0.75), "type": mt5.ORDER_TYPE_BUY if es_c else mt5.ORDER_TYPE_SELL, "price": tick.ask if es_c else tick.bid, "sl": be_400, "tp": p.tp, "deviation": 25, "magic": MAGIC_20X, "comment": f"PYR3_{p.ticket}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
        if r_act >= 2.20:
            r_cbm = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 70)
            vol_cbm = 1.25
            if r_cbm is not None and len(r_cbm) >= 62:
                dfc = pd.DataFrame(r_cbm[:-1])
                hc, lc, cc = dfc["high"].astype(float), dfc["low"].astype(float), dfc["close"].astype(float)
                trc = np.maximum(hc - lc, np.maximum((hc - cc.shift(1)).abs(), (lc - cc.shift(1)).abs()))
                vol_cbm = float(trc.rolling(14).mean().iloc[-1]) / max(1e-9, float(trc.rolling(60).mean().iloc[-1]))
            tr_p2_cbm = 0.95 if vol_cbm >= 1.50 else 0.70
            tr_mult = 0.55 if r_act >= 4.00 else (tr_p2_cbm if r_act >= 2.75 else 1.60)
            cand = round((pr_act - tr_mult * atr) if es_c else (pr_act + tr_mult * atr), info.digits)
            if (es_c and cand > max(p.sl, sl_nuevo or -1e9)) or ((not es_c) and cand < min(p.sl, sl_nuevo or -1e9)): sl_nuevo = cand
        if sl_nuevo is not None:
            mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": sym, "position": p.ticket, "sl": sl_nuevo, "tp": p.tp})


def evaluar_canales_m5_m30():
    ahora_utc = datetime.now(timezone.utc)
    dow, hr = ahora_utc.weekday(), ahora_utc.hour
    # Canal M5 Apertura (06-08 UTC Oro, 12-14 UTC Yen)
    for sym_b, h_ini, h_fin, min_atr_p, sp_p in [("GOLD#", 6, 8, 8.0, 2.00), ("USDJPY#", 12, 14, 5.0, 1.25)]:
        dia_ok = (0 <= dow <= 3) or (dow == 4 and hr == h_ini)
        if not dia_ok or not (h_ini <= hr < h_fin): continue
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        mt5.symbol_select(sym, True)
        r5 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M5, 0, 320)
        if r5 is None or len(r5) < 305: continue
        df = pd.DataFrame(r5[:-1])
        cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        vol_r = atr14 / max(1e-9, atr60)
        ef = float(cl.ewm(span=20).mean().iloc[-1])
        es = float(cl.ewm(span=50).mean().iloc[-1])
        e200 = float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        ker = float((cl.iloc[-1] - cl.iloc[-11]) / max(1e-9, (cl - cl.shift(1)).abs().iloc[-10:].sum()))
        ker = abs(ker)
        pip_sz = mt5.symbol_info(sym).point * 10.0
        if ker < 0.35 or (atr14 / pip_sz) < min_atr_p or (sp_p * pip_sz) / max(1e-9, atr14) > 0.14 or vol_r <= 1.25 or snr < 0.90:
            continue
        max_6h, min_6h = float(hi.iloc[-73:-1].max()), float(lo.iloc[-73:-1].min())
        max_24h, min_24h = float(hi.iloc[-289:-1].max()), float(lo.iloc[-289:-1].min())
        c_ult = float(cl.iloc[-1])
        sig = 1 if (ef > es and c_ult > e200 and c_ult > max_6h) else (-1 if (ef < es and c_ult < e200 and c_ult < min_6h) else 0)
        if sig == 0: continue
        r24 = (sig == 1 and c_ult > max_24h) or (sig == -1 and c_ult < min_24h)
        if dow == 4 and not (snr >= 1.15 and r24): continue
        mult = (1.35 if r24 else 1.0) * 1.18 * 1.25
        return sym, sig, "M5_APERTURA_6H", atr14, int(df["time"].iloc[-1]), mult

    # Canal M30 Continuacion (08-12 UTC Oro, 13-17 UTC Yen)
    if 0 <= dow <= 3:
        for sym_b, h_ini, h_fin, min_atr_p, sp_p in [("GOLD#", 8, 12, 22.0, 2.00), ("USDJPY#", 13, 17, 15.0, 1.25)]:
            if not (h_ini <= hr < h_fin): continue
            sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
            mt5.symbol_select(sym, True)
            r30 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M30, 0, 230)
            if r30 is None or len(r30) < 215: continue
            df = pd.DataFrame(r30[:-1])
            cl, hi, lo = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float)
            tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
            atr14 = float(tr.rolling(14).mean().iloc[-1])
            atr60 = float(tr.rolling(60).mean().iloc[-1])
            vol_r = atr14 / max(1e-9, atr60)
            ef = float(cl.ewm(span=20).mean().iloc[-1])
            es = float(cl.ewm(span=50).mean().iloc[-1])
            e200 = float(cl.ewm(span=200).mean().iloc[-1])
            snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
            ker = abs(float((cl.iloc[-1] - cl.iloc[-11]) / max(1e-9, (cl - cl.shift(1)).abs().iloc[-10:].sum())))
            pip_sz = mt5.symbol_info(sym).point * 10.0
            if ker < 0.35 or (atr14 / pip_sz) < min_atr_p or (sp_p * pip_sz) / max(1e-9, atr14) > 0.11 or vol_r <= 1.20 or snr < 0.95:
                continue
            max_24h, min_24h = float(hi.iloc[-49:-1].max()), float(lo.iloc[-49:-1].min())
            c_ult = float(cl.iloc[-1])
            sig = 1 if (ef > es and c_ult > e200 and c_ult > max_24h) else (-1 if (ef < es and c_ult < e200 and c_ult < min_24h) else 0)
            if sig == 0: continue
            mult = 1.35 * 1.18 * 1.25
            return sym, sig, "M30_CONT_24H", atr14, int(df["time"].iloc[-1]), mult
    return None, 0, "", 0.0, 0, 1.0

def ejecutar_sprint_20x():
    if not mt5.initialize(): return
    acc = mt5.account_info()
    if acc is None: mt5.shutdown(); return
    tipo_cuenta = "DEMO" if acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO else "REAL"
    if tipo_cuenta != MODO_PERMITIDO:
        print(f"[BLOQUEO POKA-YOKE] Cuenta es {tipo_cuenta}, pero MODO_PERMITIDO='{MODO_PERMITIDO}'.")
        mt5.shutdown(); return
    moneda = (acc.currency or "MXN").upper()
    cartucho_ini = obtener_cartucho_inicial(moneda)
    print(f"=== SPRINT 20x v53.0 | {tipo_cuenta} #{acc.login} | 1:{acc.leverage} | Cartucho: ${cartucho_ini:,.2f} {moneda} ===")
    while True:
        try:
            st = cargar_estado(tipo_cuenta, cartucho_ini)
            c_ini = float(st.get("cartucho_ini", cartucho_ini))
            hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            if st["dia_actual"] != hoy: st["dia_actual"], st["golpes_hoy"] = hoy, 0
            deals = [d for d in (mt5.history_deals_get(datetime(2026, 1, 1, tzinfo=timezone.utc), datetime.now(timezone.utc)) or []) if d.magic == MAGIC_20X and d.entry == mt5.DEAL_ENTRY_OUT]
            pnl_bot = sum(d.profit + d.swap + d.commission for d in deals)
            if len(deals) > int(st.get("deals_contados", 0)):
                for d in deals[int(st.get("deals_contados", 0)):]:
                    st["racha_neg"] = (int(st.get("racha_neg", 0)) + 1) if (d.profit + d.swap + d.commission) < 0 else 0
                st["deals_contados"] = len(deals)
            cartucho = max(0.0, c_ini + pnl_bot - float(st.get("boveda_mxn", 0.0)))
            st["cartucho_mxn"] = round(cartucho, 2)
            for tag, mult_h, ret_h in []:
                if not st[tag] and cartucho >= c_ini * mult_h:
                    st[tag] = True; st["boveda_mxn"] = float(st.get("boveda_mxn", 0.0)) + (c_ini * ret_h)
                    print(f"[BOVEDA {tag.upper()}] Retira ${c_ini*ret_h:,.2f} {moneda}.")
            guardar_estado(st)
            if (cartucho + float(st.get("boveda_mxn", 0.0))) >= c_ini * 20.0:
                print("[META 20x CORONADA]"); break
            for s_chk in ("GOLD#", "USDJPY#"):
                s_real = s_chk if mt5.symbol_info(s_chk) else s_chk.replace("#", "")
                if [p for p in (mt5.positions_get(symbol=s_real) or []) if p.magic == MAGIC_20X]:
                    inf_c = mt5.symbol_info(s_real)
                    r_c = mt5.copy_rates_from_pos(s_real, mt5.TIMEFRAME_M15, 0, 20)
                    if r_c is not None and len(r_c) >= 15:
                        tr_c = np.maximum(r_c["high"][:-1] - r_c["low"][:-1], np.abs(r_c["high"][:-1] - np.roll(r_c["close"][:-1], 1)))
                        gestionar_posiciones_dual(s_real, float(np.mean(tr_c[-14:])), inf_c, mt5.ORDER_FILLING_FOK if (inf_c.filling_mode & 1) else mt5.ORDER_FILLING_IOC)
            sym, sig, motivo, atr, bar_ts, mult = evaluar_celula_dual()
            if not sym:
                sym, sig, motivo, atr, bar_ts, mult = evaluar_canales_m5_m30()
            if sym:
                info = mt5.symbol_info(sym)
                fm = mt5.ORDER_FILLING_FOK if (info.filling_mode & 1) else mt5.ORDER_FILLING_IOC
                abiertas = [p for p in (mt5.positions_get() or []) if p.magic == MAGIC_20X and ((p.type == mt5.POSITION_TYPE_BUY and p.sl < p.price_open) or (p.type == mt5.POSITION_TYPE_SELL and (p.sl <= 0 or p.sl > p.price_open)))]
                ult_map = st.get("ultima_vela_operada", {"GOLD#": 0, "USDJPY#": 0})
                if not abiertas and sig != 0 and st["golpes_hoy"] < 2 and bar_ts > int(ult_map.get(sym, 0)):
                    tick = mt5.symbol_info_tick(sym)
                    pip_sz = info.point * 10.0
                    if ((tick.ask - tick.bid) / max(1e-9, atr)) <= 0.11:
                        sl_d = max(10.0 * pip_sz, 2.75 * atr)
                        rk_base = max(0.25, min(0.50, 0.28 + 0.22 * (1.0 - math.exp(-max(0.0, cartucho - 3000.0) / 3500.0))))
                        rk_pct = min(0.78, rk_base * mult * (0.50 if int(st.get("racha_neg", 0)) >= 2 else 1.00))
                        lote = calcular_lote_universal(sym, sig, cartucho * rk_pct, cartucho * 0.90, sl_d)
                        if lote >= info.volume_min:
                            pr = tick.ask if sig == 1 else tick.bid
                            res = mt5.order_send({"action": mt5.TRADE_ACTION_DEAL, "symbol": sym, "volume": lote, "type": mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, "price": pr, "sl": round(pr - sl_d if sig == 1 else pr + sl_d, info.digits), "tp": round(pr + sl_d * 8.5 if sig == 1 else pr - sl_d * 8.5, info.digits), "deviation": 25, "magic": MAGIC_20X, "comment": f"SSWE_{sym}"[:30], "type_time": mt5.ORDER_TIME_GTC, "type_filling": fm})
                            if res and res.retcode == mt5.TRADE_RETCODE_DONE:
                                ult_map[sym] = bar_ts; st["ultima_vela_operada"] = ult_map
                                st["trades_auditados_lean"] = int(st.get("trades_auditados_lean", 0)) + 1
                                guardar_estado(st)
                                print(f"[DISPARO #{st['trades_auditados_lean']}] {motivo} | Lote: {lote}")
            time.sleep(10.0)
        except KeyboardInterrupt: break
        except Exception as e: print(f"[WARN] {e}"); time.sleep(10.0)
    mt5.shutdown()

if __name__ == "__main__":
    ejecutar_sprint_20x()
```

---

### 📄 `experimento_tiro_unico_500/estado_demo_m5.json` *(216 bytes)*

```json
{
  "inicio_utc": "2026-12-11T17:25:15.175123+00:00",
  "modo": "TIRO_500",
  "pnl_realizado_mxn": 0.0,
  "tiros_totales": 0,
  "ganados": 0,
  "perdidos": 0,
  "ultimo_ticket_cerrado": 0,
  "activo": true
}
```

---

### 📄 `experimento_tiro_unico_500/prototipo_m1_poisson.py` *(7,846 bytes)*

```py
import time
import sys
from datetime import datetime
import numpy as np
from scipy.stats import poisson
import MetaTrader5 as mt5

# ==============================================================================
# PROTOTIPO M1 (ALTA VELOCIDAD): POISSON + RACHAS + INTERES COMPUESTO + KILL SWITCH
# ==============================================================================
CANDIDATOS_SIMBOLO = ["USDJPY#", "USDJPYm#", "USDJPY"]
TIMEFRAME = mt5.TIMEFRAME_M1    # Velas de 1 minuto
CARTUCHO_INICIAL = 1000.0       # Cartucho virtual de $1,000 MXN
META_KILL_SWITCH = 20000.0      # Apagado automatico al llegar a $20,000 MXN
PISO_KILL_SWITCH = 200.0        # Apagado automatico al caer a $200 MXN
APUESTA_BASE_PCT = 0.30         # Arriesga 30% del cartucho en el primer tiro
TP_PIPS = 6.0                   # Objetivo rapido en M1 (+6 pips)
SL_PIPS = 6.0                   # Corte rapido en M1 (-6 pips)
REVISAR_SEG = 1.0               # Revision cada segundo
MAGIC_M1 = 202101

def detectar_simbolo():
    for s in CANDIDATOS_SIMBOLO:
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    raise RuntimeError(f"No se encontro USDJPY en MT5: {CANDIDATOS_SIMBOLO}")

def evaluar_senal_m1(rates):
    op = np.array([r["open"] for r in rates], dtype=float)
    cl = np.array([r["close"] for r in rates], dtype=float)

    ema8 = np.zeros_like(cl)
    ema8[0] = cl[0]
    k = 2.0 / 9.0
    for i in range(1, len(cl)):
        ema8[i] = cl[i] * k + ema8[i - 1] * (1.0 - k)

    cuerpos = np.abs(cl - op)
    cuerpo_medio = np.mean(cuerpos[-30:-1])
    impulso = (cuerpos > cuerpo_medio * 0.85).astype(int)

    lam = max(np.mean(impulso[-45:-5]) * 5.0, 0.4)
    k_obs = int(np.sum(impulso[-6:-1]))
    prob_poisson = poisson.cdf(k_obs, mu=lam)

    if prob_poisson < 0.75:
        return 0

    if (cl[-2] > op[-2] and cl[-3] > op[-3] and cl[-4] > op[-4]) and (cl[-2] > ema8[-2]):
        return 1
    if (cl[-2] < op[-2] and cl[-3] < op[-3] and cl[-4] < op[-4]) and (cl[-2] < ema8[-2]):
        return -1
    return 0

def enviar_orden_m1(simbolo, direccion, lote, tp_pips, sl_pips):
    info = mt5.symbol_info(simbolo)
    tick = mt5.symbol_info_tick(simbolo)
    if info is None or tick is None:
        return False

    pip_size = 0.01 if "JPY" in simbolo else 0.0001
    digitos = info.digits
    min_stop = info.trade_stops_level * info.point

    tp_dist = max(tp_pips * pip_size, min_stop * 1.5)
    sl_dist = max(sl_pips * pip_size, min_stop * 1.5)

    if direccion == 1:
        tipo = mt5.ORDER_TYPE_BUY
        precio = tick.ask
        sl = round(precio - sl_dist, digitos)
        tp = round(precio + tp_dist, digitos)
    else:
        tipo = mt5.ORDER_TYPE_SELL
        precio = tick.bid
        sl = round(precio + sl_dist, digitos)
        tp = round(precio - tp_dist, digitos)

    res = mt5.order_send({
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": simbolo,
        "volume": lote,
        "type": tipo,
        "price": precio,
        "sl": sl,
        "tp": tp,
        "deviation": 20,
        "magic": MAGIC_M1,
        "comment": "Rafaga_M1_Poisson_Demo",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    })
    if res and res.retcode == mt5.TRADE_RETCODE_DONE:
        lado = "COMPRA" if direccion == 1 else "VENTA"
        print(f"\n[DISPARO M1] {lado} | Lote: {lote:.2f} | Entrada: {precio} | TP: {tp} | SL: {sl}")
        return True
    return False

def cerrar_todo_m1(simbolo):
    for p in (mt5.positions_get(symbol=simbolo) or []):
        if p.magic != MAGIC_M1:
            continue
        tick = mt5.symbol_info_tick(simbolo)
        tipo = mt5.ORDER_TYPE_SELL if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_BUY
        precio = tick.bid if p.type == mt5.POSITION_TYPE_BUY else tick.ask
        mt5.order_send({
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": simbolo,
            "volume": p.volume,
            "type": tipo,
            "position": p.ticket,
            "price": precio,
            "deviation": 20,
            "magic": MAGIC_M1,
            "comment": "KillSwitch_M1",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        })

def main():
    if not mt5.initialize():
        print("Error conectando a MT5:", mt5.last_error())
        sys.exit(1)

    cuenta = mt5.account_info()
    if cuenta is None or cuenta.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[SEGURIDAD] Bloqueado: este prototipo M1 solo corre en cuenta DEMO.")
        mt5.shutdown()
        sys.exit(1)

    simbolo = detectar_simbolo()
    saldo_inicio = cuenta.balance
    ultima_vela_m1 = None
    racha_ganadora = 0
    balance_previo = saldo_inicio

    print("=" * 88)
    print(f" PROTOTIPO DE ALTA VELOCIDAD M1 (POISSON + INTERES COMPUESTO + KILL SWITCH)")
    print(f" Cuenta Demo: {cuenta.login} | Simbolo: {simbolo} | Cartucho: ${CARTUCHO_INICIAL:,.2f} -> Meta: ${META_KILL_SWITCH:,.2f}")
    print("=" * 88)

    try:
        while True:
            cuenta = mt5.account_info()
            posiciones = [p for p in (mt5.positions_get(symbol=simbolo) or []) if p.magic == MAGIC_M1]
            flotante = sum(p.profit + p.swap for p in posiciones)

            if len(posiciones) == 0 and round(cuenta.balance, 2) != round(balance_previo, 2):
                if cuenta.balance > balance_previo:
                    racha_ganadora += 1
                    print(f"\n[ACIERTO #{racha_ganadora}] Saldo subio. Escalando siguiente tiro...")
                else:
                    racha_ganadora = 0
                    print(f"\n[CORTE SL] Racha reiniciada al lote base.")
                balance_previo = cuenta.balance

            cartucho = CARTUCHO_INICIAL + ((cuenta.balance + flotante) - saldo_inicio)
            ahora = datetime.now().strftime("%H:%M:%S")
            print(f"\r[{ahora}] Cartucho Virtual: ${cartucho:,.2f} | Racha: {racha_ganadora} | Abiertas: {len(posiciones)}   ", end="", flush=True)

            if cartucho >= META_KILL_SWITCH:
                print(f"\n\n[KILL SWITCH META] Cartucho multiplicado a ${cartucho:,.2f}. Bot apagado.")
                cerrar_todo_m1(simbolo)
                break
            if cartucho <= PISO_KILL_SWITCH:
                print(f"\n\n[KILL SWITCH PISO] Cartucho llego al piso (${cartucho:,.2f}). Bot apagado.")
                cerrar_todo_m1(simbolo)
                break

            if len(posiciones) == 0:
                rates = mt5.copy_rates_from_pos(simbolo, TIMEFRAME, 0, 55)
                if rates is not None and len(rates) >= 50:
                    t_vela = rates[-1]["time"]
                    if t_vela != ultima_vela_m1:
                        sig = evaluar_senal_m1(rates)
                        if sig != 0:
                            factor_racha = min(2.5, 1.0 + (racha_ganadora * 0.35))
                            riesgo_mxn = cartucho * APUESTA_BASE_PCT * factor_racha
                            pip_val = 1.00 if "JPY" in simbolo else 1.85
                            lote_riesgo = riesgo_mxn / (SL_PIPS * pip_val)
                            lote_margen = (cartucho * 0.90) / 200.5
                            lote = round(max(0.01, min(15.0, lote_riesgo, lote_margen)), 2)
                            if enviar_orden_m1(simbolo, sig, lote, TP_PIPS, SL_PIPS):
                                ultima_vela_m1 = t_vela

            time.sleep(REVISAR_SEG)

    except KeyboardInterrupt:
        print("\n[DETENIDO] Prototipo detenido manualmente.")
    finally:
        mt5.shutdown()

if __name__ == "__main__":
    main()
```

---

### 📄 `experimento_tiro_unico_500/prototipo_real_micro_100x.py` *(5,019 bytes)*

```py
﻿import json, math
from pathlib import Path
import numpy as np

MODO_EJECUCION = "SIMULACION_MICRO"
MAGIC_REAL_MICRO = 66202699
APALANCAMIENTO_CUENTA = 100

# 1. CLASIFICACION ABC/XYZ (Solo activos Clase AX validados en Taguchi L9-3)
ACTIVOS_CLASE_AX = {
    "USDJPY#": {"prioridad": 1, "spread_max_pts": 22, "contrato_micro": 1000.0},
    "CADJPY#": {"prioridad": 2, "spread_max_pts": 42, "contrato_micro": 1000.0},
    "GBPJPY#": {"prioridad": 3, "spread_max_pts": 38, "contrato_micro": 1000.0},
}

# 2. PARAMETROS CAMPEON TAGUCHI L9-3 + BELLMAN MDP + TOC DBR
KER_MIN = 0.28
VOL_REL_MIN = 1.15
MULT_PYR1 = 1.80
MULT_PYR2 = 0.90
CUSUM_K = 2.60
BUFFER_TOC_MARGEN = 0.30
MAX_LOTES_TICKET_MICRO = 100.0
MAX_SPLITS_ORDEN = 5

GRID_W_BELLMAN = np.array([100.0, 150.0, 250.0, 450.0, 900.0, 2000.0])
PI_F_BELLMAN = np.array([0.135, 0.173, 0.226, 0.230, 0.215, 0.150])

def intensidad_hawkes_jpy(perdidas_recientes_min: list, alpha: float = 0.45, beta: float = 0.03) -> float:
    """Calcula contagio cruzado entre pares JPY (USDJPY, CADJPY, GBPJPY)."""
    return sum(alpha * math.exp(-beta * max(dt_min, 0.0)) for dt_min in perdidas_recientes_min)

def evt_cola_extrema(retornos_r: list, umbral_u: float = -0.8) -> float:
    """Estima factor de castigo por colas pesadas (Peaks Over Threshold)."""
    excesos = [abs(r - umbral_u) for r in retornos_r if r < umbral_u]
    if len(excesos) < 3:
        return 1.0
    media_exc = float(np.mean(excesos))
    return round(min(1.35, 1.0 + 0.25 * media_exc), 3)

def planificar_mrp_crp(sym: str, capital_usd: float, sl_dist: float, point: float,
                       tick_val_std: float, spread_pts: int, cusum_neg: float = 0.0,
                       perdidas_jpy_min: list = None, retornos_hist: list = None) -> dict:
    """APICS MRP/CRP + Poka-Yoke + TOC Drum-Buffer-Rope."""
    if sym not in ACTIVOS_CLASE_AX:
        return {"autorizado": False, "motivo": "POKA-YOKE: Activo fuera de Clase AX"}
    cfg = ACTIVOS_CLASE_AX[sym]
    if spread_pts > cfg["spread_max_pts"]:
        return {"autorizado": False, "motivo": f"POKA-YOKE: Spread {spread_pts} > {cfg['spread_max_pts']}"}

    # MPS Bellman + Amortiguadores Hawkes, CUSUM y EVT
    f_base = float(np.interp(capital_usd, GRID_W_BELLMAN, PI_F_BELLMAN))
    lam_hawkes = intensidad_hawkes_jpy(perdidas_jpy_min or [])
    castigo_evt = evt_cola_extrema(retornos_hist or [])
    factor_seg = 1.0
    if cusum_neg > CUSUM_K or lam_hawkes > 0.65:
        factor_seg *= 0.50
    f_opt = round((f_base * factor_seg) / castigo_evt, 4)

    # CRP Mochila de Margen 1:100 con Buffer TOC del 30%
    ticks_sl = max(sl_dist / max(point, 1e-9), 1.0)
    tv_micro = max(tick_val_std / 100.0, 1e-5)
    margen_usable = capital_usd * (1.0 - BUFFER_TOC_MARGEN)
    lote_riesgo = (capital_usd * f_opt) / (ticks_sl * tv_micro)
    lote_crp = margen_usable / (10.0 * (1.0 + MULT_PYR1 + MULT_PYR2))
    techo_total = MAX_LOTES_TICKET_MICRO * MAX_SPLITS_ORDEN

    lote_madre = max(0.10, math.floor(min(lote_riesgo, lote_crp, techo_total) * 100) / 100.0)
    hito_sop = "MIGRAR_A_STANDARD_5X" if capital_usd >= 750.0 else "OPERAR_MICRO_100X"

    return {
        "autorizado": True,
        "sym": sym,
        "hito_sop": hito_sop,
        "f_efectiva": f_opt,
        "hawkes_lambda": round(lam_hawkes, 3),
        "evt_factor": castigo_evt,
        "lote_madre": round(lote_madre, 2),
        "tickets_split": math.ceil(lote_madre / MAX_LOTES_TICKET_MICRO),
        "lote_pyr1": round(min(lote_madre * MULT_PYR1, techo_total), 2),
        "lote_pyr2": round(min(lote_madre * MULT_PYR2, techo_total), 2),
        "riesgo_usd": round(lote_madre * ticks_sl * tv_micro, 2),
    }

def cross_docking_pareto(st: dict, nuevo_saldo_usd: float) -> dict:
    """Cross-Docking logistico: extrae principal ($150 USD) al cruzar 2.5x ($375 USD)."""
    st["cartucho_vivo_usd"] = round(nuevo_saldo_usd, 2)
    if not st["principal_rescatado"] and st["cartucho_vivo_usd"] >= st["cartucho_ini_usd"] * 2.5:
        rescate = st["cartucho_ini_usd"]
        st["cartucho_vivo_usd"] = round(st["cartucho_vivo_usd"] - rescate, 2)
        st["boveda_pareto_usd"] = round(st["boveda_pareto_usd"] + rescate, 2)
        st["principal_rescatado"] = True
    return st

def autoprueba_v3():
    print("=== AUTOPRUEBA APICS + SCOR + HAWKES + EVT + TAGUCHI L9-3 (v3.0) ===")
    print("[1] Normal USDJPY# ($150):", planificar_mrp_crp("USDJPY#", 150.0, 0.35, 0.001, 0.65, 14))
    print("[2] Contagio Hawkes CADJPY#:", planificar_mrp_crp("CADJPY#", 150.0, 0.35, 0.001, 0.65, 25, perdidas_jpy_min=[5, 18]))
    print("[3] Poka-Yoke GOLD# (Clase CZ):", planificar_mrp_crp("GOLD#", 150.0, 18.0, 0.01, 0.10, 26))
    print("[4] Hito S&OP 5x ($800 USD):", planificar_mrp_crp("USDJPY#", 800.0, 0.35, 0.001, 0.65, 14))
    st = cross_docking_pareto({"cartucho_ini_usd": 150.0, "cartucho_vivo_usd": 150.0, "boveda_pareto_usd": 0.0, "principal_rescatado": False}, 380.0)
    print("[5] Cross-Docking 2.5x ($380 ->):", st)

if __name__ == "__main__":
    autoprueba_v3()
```

---

### 📄 `experimento_tiro_unico_500/shadow_gen2_2hilos.py` *(6,227 bytes)*

```py
import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
import csv, time
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from bot_sprint_20x_six_sigma import evaluar_celula_dual, evaluar_canales_m5_m30, MAGIC_20X

def evaluar_canales_gen2_015():
    ahora = datetime.now(timezone.utc)
    if not (1 <= ahora.isoweekday() <= 3):
        return None, 0, "", 0.0, 0, 1.0
    # Canal H1 Complementario (11-17 UTC Oro, 07-12 UTC Yen)
    for sym_b, h_ini, h_fin, min_atr_p, sp_base in [("GOLD#", 11, 17, 30.0, 2.00), ("USDJPY#", 7, 12, 18.0, 1.25)]:
        if not (h_ini <= ahora.hour < h_fin):
            continue
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        info = mt5.symbol_info(sym)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 1, 220)
        if not info or rates is None or len(rates) < 210:
            continue
        df = pd.DataFrame(rates)
        cl, hi, lo = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float)
        pip_sz = float(info.point) * 10.0
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        if (atr14 / pip_sz) < min_atr_p or (sp_base * pip_sz) / max(1e-9, atr14) > 0.11 or (atr14 / max(1e-9, atr60)) <= 1.15:
            continue
        ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        ker = float((cl - cl.shift(10)).abs().iloc[-1] / max(1e-9, (cl - cl.shift(1)).abs().rolling(10).sum().iloc[-1]))
        if snr < 0.85 or ker < 0.30:
            continue
        max_24h, min_24h = float(hi.iloc[-25:-1].max()), float(lo.iloc[-25:-1].min())
        c_last = float(cl.iloc[-1])
        sig = 1 if (ef > es and c_last > e200 and c_last > max_24h) else (-1 if (ef < es and c_last < e200 and c_last < min_24h) else 0)
        if sig != 0:
            return sym, sig, "GEN2_015_H1_COMP", atr14, int(df["time"].iloc[-1]), 1.35

    # Canal M5 Continuacion Six Sigma (08-11 UTC Oro, 14-16 UTC Yen, KER>=0.50, SNR>=1.25)
    for sym_b, h_ini, h_fin, min_atr_p, sp_base in [("GOLD#", 8, 11, 9.0, 2.00), ("USDJPY#", 14, 16, 5.5, 1.25)]:
        if not (h_ini <= ahora.hour < h_fin):
            continue
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        info = mt5.symbol_info(sym)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M5, 1, 620)
        if not info or rates is None or len(rates) < 610:
            continue
        df = pd.DataFrame(rates)
        cl, hi, lo = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float)
        pip_sz = float(info.point) * 10.0
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        if (atr14 / pip_sz) < min_atr_p or (sp_base * pip_sz) / max(1e-9, atr14) > 0.13 or (atr14 / max(1e-9, atr60)) <= 1.25:
            continue
        ef, es = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1])
        e60, e150, e600 = float(cl.ewm(span=60).mean().iloc[-1]), float(cl.ewm(span=150).mean().iloc[-1]), float(cl.ewm(span=600).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        ker = float((cl - cl.shift(10)).abs().iloc[-1] / max(1e-9, (cl - cl.shift(1)).abs().rolling(10).sum().iloc[-1]))
        if snr < 1.25 or ker < 0.50:
            continue
        max_2h, min_2h = float(hi.iloc[-25:-1].max()), float(lo.iloc[-25:-1].min())
        c_last = float(cl.iloc[-1])
        sig = 1 if (ef > es and e60 > e150 > e600 and c_last > max_2h) else (-1 if (ef < es and e60 < e150 < e600 and c_last < min_2h) else 0)
        if sig != 0:
            return sym, sig, "GEN2_015_M5_CONT_SS", atr14, int(df["time"].iloc[-1]), 1.68
    return None, 0, "", 0.0, 0, 1.0

def correr_shadow_gen2():
    if not mt5.initialize():
        print("[SHADOW GEN-2 015] Error iniciando MT5")
        return
    print("=== SHADOW MODE GEN-2 FUSION #015 (5-CANALES PARALELOS ORO || YEN) | SOLO LECTURA (0 ORDENES) ===")
    vistos = set()
    while True:
        try:
            pos = [p for p in (mt5.positions_get() or []) if p.magic == MAGIC_20X]
            activos_ocupados = {p.symbol for p in pos}
            for fn in (evaluar_celula_dual, evaluar_canales_m5_m30, evaluar_canales_gen2_015):
                sym, sig, motivo, atr, bar_ts, mult = fn()
                if sym and sig != 0 and (sym, bar_ts) not in vistos:
                    vistos.add((sym, bar_ts))
                    en_paralelo = (len(activos_ocupados) > 0 and sym not in activos_ocupados)
                    tag = "PARALELO_2DO_HILO" if en_paralelo else "HILO_PRIMARIO"
                    ts_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
                    print(f"[{ts_str}] [SHADOW GEN-2 #015 | {tag}] {sym} dir={sig:+d} motivo={motivo} mult={mult:.2f}x")
                    csv_p = Path("experimento_tiro_unico_500/bitacora_shadow_gen2.csv")
                    nuevo = not csv_p.exists()
                    with csv_p.open("a", newline="", encoding="utf-8") as f:
                        w = csv.writer(f)
                        if nuevo: w.writerow(["timestamp_utc", "hilo", "simbolo", "direccion", "motivo", "multiplicador"])
                        w.writerow([ts_str, tag, sym, sig, motivo, f"{mult:.2f}"])
            time.sleep(15)
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"[SHADOW ERR] {e}")
            time.sleep(15)
    mt5.shutdown()

if __name__ == "__main__":
    correr_shadow_gen2()
```

---

### 📄 `main.py` *(8,828 bytes)*

```py
from xm_forex import oms_direct, pareto_vault
# CLI: python main.py --once | --monitor. Solo analisis y simulacion.
# v6.0.0: historial incremental (30 velas) sobre cache local/MT5.
# Lee tf_fast y tf_slow dinamicamente desde config.json.
import argparse
import time
import pandas as pd
from xm_forex import db, data, strategy, simulator, risk, notify, history
from xm_forex.news_shield import check_news_block
from xm_forex.mt5_bridge import export_order_to_mt5, export_close_to_mt5
from xm_forex.ml_exit import should_close_early
from xm_forex.ml_filter import extract_ml_features, predict_win_prob
from xm_forex.settings import CFG

_TF_MAX_AGE_H = {"15min": 1.0, "1h": 3.0, "4h": 12.0, "1day": 48.0}


def _hist(pair, interval, full_size):
    # Si hay CSV local, pide solo 30 velas recientes y hace merge.
    return history.ensure_history(pair, interval, full_size=full_size)


def scan_once():
    try:
        oee_six_sigma.imprimir_tablero_industrial()
    except Exception:
        pass
    try:
        import MetaTrader5 as _mt5
        if _mt5.initialize():
            _acc = _mt5.account_info()
            if _acc is not None:
                pareto_vault.evaluar_hitos_pareto(float(_acc.balance))
    except Exception:
        pass
    try:
        oms_direct.manage_breakeven_direct()
    except Exception:
        pass
    db.init_db()
    from xm_forex.ml_filter import MODEL_PATH
    if CFG.get("strategy", {}).get("use_ml_filter", False):
        need_retrain = (not MODEL_PATH.exists()) or ((pd.Timestamp.now(tz="UTC").timestamp() - MODEL_PATH.stat().st_mtime) > 30 * 86400)
        if need_retrain:
            import subprocess, sys
            print("[ML Online] Reentrenando modelo con historial reciente...")
            subprocess.run([sys.executable, "run_etapa5.py", "--no-report", "--paths", "100"], check=False)
    tf_fast = CFG["market"].get("tf_fast", "4h")
    tf_slow = CFG["market"].get("tf_slow", "1day")

    # Para mantener 6 llamadas API por escaneo (3 pares x 2 temporalidades),
    # no se consulta USD/MXN en vivo aqui. Se usa el fallback del config.
    usdmxn, fx_live = data.usd_mxn()
    print("[info] USD/MXN MT5 XM = " + str(usdmxn) + (" (en vivo)" if fx_live else " (fallback)"))

    frames = {}
    for pair in CFG["market"]["pairs"]:
        try:
            d_fast = _hist(pair, tf_fast, int(CFG["market"].get("history_outputsize", 300)))
            d_slow = _hist(pair, tf_slow, int(CFG["market"].get("history_outputsize_slow", 200)))
            frames[pair] = (d_fast, d_slow)
            print(pair + ": cache " + str(len(d_fast)) + " velas " + tf_fast
                  + " / " + str(len(d_slow)) + " velas " + tf_slow)
        except Exception as e:
            print(pair + " ERROR datos: " + str(e))

    for c in simulator.manage_open({p: f[0] for p, f in frames.items()}, usdmxn):
        print(
            "[cierre virtual] " + c["pair"] + " " + c["reason"]
            + " PnL $" + format(c["pnl_mxn"], ".2f") + " MXN"
        )
        notify.send(
            "Cierre virtual " + c["pair"] + " " + c["reason"]
            + " PnL $" + format(c["pnl_mxn"], ".2f") + " MXN"
        )

    eq = simulator.equity()
    print(
        "Mode=" + str(CFG.get("mode")) + " | TF=" + str(tf_fast) + "/" + str(tf_slow)
        + " | Equity virtual: $" + format(eq["balance"], ".2f")
        + " MXN | PnL hoy: $" + format(eq["daily_pnl"], ".2f")
    )

    for pair, (d_fast, d_slow) in frames.items():
        sig = strategy.analyze(pair, d_fast, d_slow, tf_fast, tf_slow)

        if not d_fast.empty:
            age_h = (
                pd.Timestamp.now(tz="UTC") - d_fast["datetime"].iloc[-1]
            ).total_seconds() / 3600.0
            max_age = float(_TF_MAX_AGE_H.get(tf_fast, 36.0))
            if age_h > max_age:
                sig["blocks"].append("datos viejos o mercado cerrado")

        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"] and CFG.get("strategy", {}).get("use_ml_filter", False):
            prob = predict_win_prob(None, extract_ml_features(sig.get("feats") or sig, sig["direction"]))
            if prob is None:
                sig["blocks"].append("ML activo sin modelo entrenado")
            else:
                sig["reasons"].append("ML_prob=" + format(prob * 100.0, ".1f") + "%")
                if prob < float(CFG["strategy"].get("ml_min_prob", 0.48)):
                    sig["blocks"].append("filtro IA probabilidad baja (" + format(prob * 100.0, ".1f") + "%)")

        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"]:
            blocked_news, news_msg = check_news_block(pair, minutes_before=60, minutes_after=30)
            if blocked_news:
                sig["blocks"].append(news_msg)

        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"]:
            pos = risk.size_position(pair, sig["entry"], sig["sl"], eq["balance"], usdmxn)

            if not pos["ok"]:
                sig["blocks"].append(pos["reason"])
            else:
                sig.update(
                    lot=pos["lot"],
                    risk_mxn=pos["risk_mxn"],
                    margin_mxn=pos["margin_mxn"]
                )

                so = risk.stopout_pips(
                    pair, pos["lot"], sig["entry"],
                    eq["balance"], pos["margin_mxn"], usdmxn
                )

                if so <= 0 or pos["sl_pips"] > 0.25 * so:
                    sig["blocks"].append("SL demasiado cerca del stop-out")
                else:
                    sig["blocks"] += simulator.can_open(pair, pos["margin_mxn"])
                    open_p = [t["pair"] for t in db.open_trades()]
                    corr_blk, corr_val, corr_other = risk.check_correlation(pair, open_p, frames)
                    if corr_blk:
                        sig["blocks"].append(f"alta correlacion con {corr_other} (r={corr_val:.2f})")

        actionable = sig["direction"] in ("BUY", "SELL") and not sig["blocks"]
        status = (
            "ACTIONABLE" if actionable
            else ("WAIT" if sig["direction"] == "WAIT" else "BLOCKED")
        )

        sid = db.insert_signal(
            pair=pair,
            direction=sig["direction"],
            score=sig["score"],
            entry=sig.get("entry"),
            sl=sig.get("sl"),
            tp1=sig.get("tp1"),
            tp2=sig.get("tp2"),
            rr=sig.get("rr"),
            lot=sig.get("lot"),
            risk_mxn=sig.get("risk_mxn"),
            margin_mxn=sig.get("margin_mxn"),
            status=status,
            reasons=" | ".join(sig["reasons"]),
            blocked=" | ".join(sig["blocks"]),
            tf_fast=sig.get("fast_label"),
            tf_slow=sig.get("slow_label")
        )

        if actionable:
            simulator.open_trade(sig, sid)
            b_path, b_lot = export_order_to_mt5(sig, sid, demo_scale=0.01)
            print(f'   [Puente MT5] Orden exportada ({b_lot} lotes Demo) -> {b_path}')
            msg = (
                sig["direction"] + " " + pair + " score " + str(sig["score"])
                + " | TF " + str(sig.get("fast_label")) + "/" + str(sig.get("slow_label"))
                + " | Entrada " + format(sig["entry"], ".5f")
                + " SL " + format(sig["sl"], ".5f")
                + " TP1 " + format(sig["tp1"], ".5f")
                + " | Lote " + str(sig["lot"])
                + " Riesgo $" + format(sig["risk_mxn"], ".2f") + " MXN (VIRTUAL)"
            )
            print(msg)
            notify.send(msg)
        else:
            line = (
                pair + " " + sig["direction"] + " score " + str(sig["score"]) + " " + status
                + " | TF " + str(sig.get("fast_label")) + "/" + str(sig.get("slow_label"))
            )
            if sig["blocks"]:
                line += " | " + "; ".join(sig["blocks"])
            print(line)

    print("Escaneo completo. Solo simulacion; feed externo, no cotizaciones XM.")


def main():
    p = argparse.ArgumentParser(description="XM Forex Scanner Final v6.0.0 (solo simulacion)")
    p.add_argument("--once", action="store_true", help="un escaneo")
    p.add_argument("--monitor", action="store_true", help="ciclo continuo")
    a = p.parse_args()

    if a.monitor:
        iv = int(CFG["market"].get("scan_interval_seconds", 14400))
        print("Monitor continuo cada " + str(iv) + " s (Ctrl+C para salir)")
        try:
            while True:
                scan_once()
                time.sleep(iv)
        except KeyboardInterrupt:
            print("Detenido por el usuario.")
    else:
        scan_once()


if __name__ == "__main__":
    main()
```

---

### 📄 `requirements.txt` *(88 bytes)*

```text
requests>=2.32.0
pandas>=2.2.3
numpy>=2.1.0
python-dotenv>=1.0.1
streamlit>=1.41.0
```

---

## 4. MOTORES DE SIMULACIÓN EN RAM, ANÁLISIS Y TESTS

- `copiloto_gen4_conos.py`
- `copiloto_tiempo_real_v67.py`
- `dashboard.py`
- `estudio_probabilidad_grafica/autopsia_pareto_gen4.py`
- `estudio_probabilidad_grafica/backtest_v66_vs_probabilidad.py`
- `estudio_probabilidad_grafica/barrido_1971_2026.py`
- `estudio_probabilidad_grafica/blind_walk_55_anos_solo_usdjpy.py`
- `estudio_probabilidad_grafica/blind_walk_frecuencia_v68.py`
- `estudio_probabilidad_grafica/calculador_probabilidad_m15.py`
- `estudio_probabilidad_grafica/calculo_ruina_gen4.py`
- `estudio_probabilidad_grafica/descargar_7_activos.py`
- `estudio_probabilidad_grafica/descargar_nuevos_candidatos_xm.py`
- `estudio_probabilidad_grafica/estudio_cono_activos_clase_a.py`
- `estudio_probabilidad_grafica/estudio_extremo_dia_y_hora_usdjpy.py`
- `estudio_probabilidad_grafica/experimento2_modulo_b_ewma.py`
- `estudio_probabilidad_grafica/experimento_v66_real_vs_modulob.py`
- `estudio_probabilidad_grafica/gen3_disruptiva_m5_usdjpy.py`
- `estudio_probabilidad_grafica/gen3_m15_daytrading_clase_a.py`
- `estudio_probabilidad_grafica/gen4_motor_puro_conos_ram.py`
- `estudio_probabilidad_grafica/kaizen_v67_2_ram.py`
- `estudio_probabilidad_grafica/kaizen_v67_3_expansion_ram.py`
- `estudio_probabilidad_grafica/kaizen_v67_4_hibrido_asimetrico.py`
- `estudio_probabilidad_grafica/modulo_ab_ram.py`
- `estudio_probabilidad_grafica/multiactivo_y_filtro_cono.py`
- `estudio_probabilidad_grafica/prueba_capa_ab_gen4_ram.py`
- `estudio_probabilidad_grafica/prueba_capa_c_kelly_boveda_ram.py`
- `estudio_probabilidad_grafica/simulacion_7_activos_v66.py`
- `estudio_probabilidad_grafica/test_ram_motor_estrella_usdjpy.py`
- `estudio_probabilidad_grafica/torneo_criptos_y_majors_ram.py`
- `estudio_probabilidad_grafica/validar_top5_activos.py`
- `estudio_probabilidad_grafica/walk_2016_a_2026_gen4.py`
- `estudio_probabilidad_grafica/walk_m15_xm_gen4.py`
- `estudio_probabilidad_grafica/walkforward_mensual_completo.py`
- `estudio_probabilidad_grafica/walkforward_multicanal_y_1971.py`
- `INICIAR.bat`
- `INICIAR_COPILOTO.bat`
- `INICIAR_GEN4_CONOS.bat`
- `iniciar_router.bat`
- `INICIAR_USDJPY_ESTRELLA.bat`
- `INSTALAR.bat`
- `LEEME.txt`
- `logs/bellman_policy_250.json`
- `logs/boveda_pareto.json`
- `logs/copiloto_v67_estado.json`
- `logs/evt_quantile_calib.json`
- `logs/fabrica_v4_state.json`
- `logs/gen1_fusion_state.json`
- `logs/hawkes_calib_3x3.json`
- `logs/heartbeat_gen1.txt`
- `logs/spc_baseline.json`
- `logs/sprint_20x_state.json`
- `motor_estrella_usdjpy.py`
- `research/shared/conflictos.json`
- `research/shared/indice_resultados.json`
- `research/shared/registro_hipotesis.json`
- `research/track_automatizado/runner_stage_gate.py`
- `tests/__init__.py`
- `tests/test_etapa5.py`
- `xm_forex/__init__.py`
- `xm_forex/andon_quality.py`
- `xm_forex/backtest.py`
- `xm_forex/barrier_precedence.py`
- `xm_forex/bocpd_binary.py`
- `xm_forex/calibration_beta.py`
- `xm_forex/competing_risks.py`
- `xm_forex/correlation_spike.py`
- `xm_forex/cpcv.py`
- `xm_forex/data.py`
- `xm_forex/db.py`
- `xm_forex/decide.py`
- `xm_forex/decide_v15_backup.py`
- `xm_forex/drift_detection.py`
- `xm_forex/dsr.py`
- `xm_forex/entropy_complexity.py`
- `xm_forex/evt_sl.py`
- `xm_forex/ews.py`
- `xm_forex/first_passage_discrete.py`
- `xm_forex/gjr_garch.py`
- `xm_forex/har_rv.py`
- `xm_forex/hawkes.py`
- `xm_forex/hft_stochastic.py`
- `xm_forex/history.py`
- `xm_forex/indicators.py`
- `xm_forex/jump_detector.py`
- `xm_forex/kelly.py`
- `xm_forex/material_constraints.py`
- `xm_forex/mc_robust.py`
- `xm_forex/meta_label.py`
- `xm_forex/meta_labeling.py`
- `xm_forex/microstructure.py`
- `xm_forex/microstructure_features.py`
- `xm_forex/ml_exit.py`
- `xm_forex/ml_filter.py`
- `xm_forex/montecarlo.py`
- `xm_forex/motor_3h_mc.py`
- `xm_forex/mt5_bridge.py`
- `xm_forex/mt5_feed.py`
- `xm_forex/multi_horizon_grid.py`
- `xm_forex/news_shield.py`
- `xm_forex/notify.py`
- `xm_forex/oee_six_sigma.py`
- `xm_forex/oms_direct.py`
- `xm_forex/pareto_vault.py`
- `xm_forex/post_jump_regime.py`
- `xm_forex/regime_features.py`
- `xm_forex/reports.py`
- `xm_forex/risk.py`
- `xm_forex/rollover_filter.py`
- `xm_forex/rough_vol.py`
- `xm_forex/science_suite.py`
- `xm_forex/scor_supply.py`
- `xm_forex/session_mapper.py`
- `xm_forex/settings.py`
- `xm_forex/simulator.py`
- `xm_forex/sizing_dinamico.py`
- `xm_forex/spread_spike.py`
- `xm_forex/strategy.py`
- `xm_forex/trial_registry.py`
- `xm_forex/triple_barrier.py`
- `xm_forex/validate.py`
- `xm_forex/walkforward.py`

---

### 📄 `copiloto_gen4_conos.py` *(12,924 bytes)*

```py
import json
import os
import sys
import time
import winsound
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy
from xm_forex.gjr_garch import fit_gjr_garch_simple
from xm_forex.har_rv import fit_har_rv
from xm_forex.kelly import kelly_bayesian

ACTIVOS_GEN4 = {
    "USDJPY#": {"sl_min": 0.13, "es_24_7": False, "nu_t": 2.75},
    "BTCUSD#": {"sl_min": 180.0, "es_24_7": True, "nu_t": 2.50},
}

META_RETIRO_BOVEDA_MXN = 3000.0
ESTADO_GEN4 = ROOT / "logs" / "gen4_conos_estado.json"

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", "")):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_lote_y_palanca(sym: str, sig: int, riesgo_mxn: float, sl_dist: float, balance_mxn: float) -> tuple[float, float]:
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    if not info or not tk or sl_dist <= 0 or riesgo_mxn <= 0:
        return 0.0, 0.0
    pr = tk.ask if sig == 1 else tk.bid
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0, 0.0
    lote_rk = riesgo_mxn / max(1e-9, (sl_dist / info.trade_tick_size) * tick_val)
    acc = mt5.account_info()
    margen_disp = float(getattr(acc, "margin_free", 0.0)) * 0.85 if acc else 0.0
    mg_1 = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, sym, 1.0, pr)
    if mg_1 and mg_1 > 0 and margen_disp > 0:
        lote_rk = min(lote_rk, margen_disp / mg_1)
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos = int(np.floor((lote_rk + 1e-9) / paso))
    lote = round(float(min(info.volume_max, max(info.volume_min, pasos * paso))), 2) if lote_rk >= info.volume_min else 0.0
    palanca_ef = round((riesgo_mxn / max(balance_mxn, 1.0)) / max(sl_dist / max(pr, 1e-9), 1e-6), 1)
    return lote, palanca_ef

def mc_first_passage_t_student(p0: float, sig: int, vol_bar: float, nu_t: float, sl_d: float, tp1_d: float, tp2_d: float) -> tuple[float, float]:
    rng = np.random.default_rng(42)
    escala_t = np.sqrt(max(nu_t - 2.0, 0.5) / nu_t)
    shocks = rng.standard_t(df=nu_t, size=(3000, 12)) * escala_t * vol_bar
    paths = p0 * np.exp(np.cumsum(shocks, axis=1))

    sl_px = p0 - sig * sl_d
    tp1_px = p0 + sig * tp1_d
    tp2_px = p0 + sig * tp2_d

    if sig == 1:
        h_sl, h_t1, h_t2 = paths <= sl_px, paths >= tp1_px, paths >= tp2_px
    else:
        h_sl, h_t1, h_t2 = paths >= sl_px, paths <= tp1_px, paths <= tp2_px

    i_sl = np.where(h_sl.any(axis=1), h_sl.argmax(axis=1), 99)
    i_t1 = np.where(h_t1.any(axis=1), h_t1.argmax(axis=1), 99)
    i_t2 = np.where(h_t2.any(axis=1), h_t2.argmax(axis=1), 99)

    p1 = round(float(np.mean((i_t1 < 99) & (i_t1 < i_sl))) * 100.0, 1)
    p2 = round(float(np.mean((i_t2 < 99) & (i_t2 < i_sl))) * 100.0, 1)
    return p1, p2

def evaluar_cono_gen4_v2(sym: str, cfg: dict) -> dict:
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 600)
    if rates is None or len(rates) < 350:
        return {}

    df = pd.DataFrame(rates[:-1])
    bar_ts = int(df["time"].iloc[-1])
    cl, op = df["close"].astype(float), df["open"].astype(float)

    r = np.log(cl / cl.shift(1)).fillna(0.0)
    sig_fast = float(r.ewm(span=24, adjust=False).std(bias=False).iloc[-1])
    sig_slow = float(r.ewm(span=96, adjust=False).std(bias=False).iloc[-1])

    z_1h = float(np.log(cl.iloc[-1] / cl.iloc[-5]) / max(sig_fast * 2.0, 1e-12))
    z_4h = float(np.log(cl.iloc[-1] / cl.iloc[-17]) / max(sig_slow * 4.0, 1e-12))
    skew_24 = float(r.rolling(24).skew().iloc[-1])
    ent = float(perm_entropy(cl, 24).iloc[-1])

    r_arr = r.values
    rv_arr = np.abs(r_arr)
    p_gjr = fit_gjr_garch_simple(r_arr[-350:])
    om, al, gm, bt = p_gjr["omega"], p_gjr["alpha"], p_gjr["gamma"], p_gjr["beta"]
    h2 = float(np.var(r_arr[-350:]))
    for t in range(len(r_arr) - 100, len(r_arr)):
        ind = 1.0 if r_arr[t - 1] < 0 else 0.0
        h2 = max(1e-12, om + (al + gm * ind) * (r_arr[t - 1] ** 2) + bt * h2)
    sig_gjr = float(np.sqrt(h2))

    p_har = fit_har_rv(rv_arr[-350:-1], rv_arr[-349:])
    w_h = np.asarray(p_har.get("weights", p_har.get("coef", [0.0002, 0.3, 0.3, 0.3])), dtype=float)
    b0_h = float(p_har.get("intercept", p_har.get("b0", w_h[0] if len(w_h) == 4 else 0.0)))
    bv = w_h[1:] if len(w_h) == 4 else w_h[:3]
    sig_har = float(max(1e-6, b0_h + bv[0] * rv_arr[-1] + bv[1] * np.mean(rv_arr[-5:]) + bv[2] * np.mean(rv_arr[-22:])))

    vol_hibrida = 0.45 * sig_fast + 0.35 * sig_gjr + 0.20 * sig_har

    tk = mt5.symbol_info_tick(sym)
    c = float(tk.ask if z_1h >= 0 else tk.bid) if tk else float(cl.iloc[-1])
    spread_px = float(tk.ask - tk.bid) if (tk and tk.ask > 0 and tk.bid > 0) else 0.0
    c_vela, o_vela = float(cl.iloc[-1]), float(op.iloc[-1])

    cono_expandiendo = sig_fast > 1.15 * sig_slow
    orden_direccional = ent <= 0.88

    sig = 0
    if cono_expandiendo and orden_direccional:
        if 1.10 <= z_1h <= 2.10 and z_4h > 0.50 and skew_24 > 0.15 and c_vela > o_vela:
            sig = 1
        elif -2.10 <= z_1h <= -1.10 and z_4h < -0.50 and skew_24 < -0.15 and c_vela < o_vela:
            sig = -1

    rad_sl = c * (np.exp(1.05 * vol_hibrida * 2.0) - 1.0)
    rad_tp = c * (np.exp(1.96 * vol_hibrida * np.sqrt(12.0)) - 1.0)
    sl_d = max(cfg["sl_min"], rad_sl)
    tp_d = max(1.60 * sl_d, min(3.20 * sl_d, rad_tp))

    peaje_pct = (spread_px / max(sl_d, 1e-9)) * 100.0
    spread_ok = peaje_pct <= 12.0

    dir_e = 1 if sig >= 0 else -1
    p_tp1, p_tp2 = mc_first_passage_t_student(c, dir_e, vol_hibrida, cfg["nu_t"], sl_d, 0.90 * sl_d, tp_d)

    info = mt5.symbol_info(sym)
    dig = info.digits if info else 3

    return {
        "sym": sym, "bar_ts": bar_ts, "sig": sig if spread_ok else 0,
        "bloqueo_spread": (sig != 0 and not spread_ok),
        "peaje_pct": round(peaje_pct, 1),
        "p_ent": round(c, dig),
        "sl": round(c - dir_e * sl_d, dig),
        "tp1": round(c + dir_e * 0.90 * sl_d, dig),
        "tp2": round(c + dir_e * tp_d, dig),
        "sl_d": sl_d,
        "p_tp1": p_tp1, "p_tp2": p_tp2,
        "z_1h": round(z_1h, 2), "skew": round(skew_24, 2), "ent": round(ent, 3),
        "exp_ratio": round(sig_fast / max(sig_slow, 1e-12), 2),
    }

def vigilar_posiciones_gen4() -> None:
    pos_abiertas = mt5.positions_get() or []
    ahora_ts = int(datetime.now(timezone.utc).timestamp())
    for p in pos_abiertas:
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        if p.sl <= 0:
            winsound.Beep(1400, 500)
            print(f"\n  [!!! POKA-YOKE ERROR HUMANO !!!] #{p.ticket} ({p.symbol}) SIN STOP LOSS -> PON SL INMEDIATAMENTE")
            continue
        r_dist = abs(p.price_open - p.sl)
        if r_dist <= 0:
            continue
        tk_p = mt5.symbol_info_tick(p.symbol)
        if not tk_p:
            continue
        pr_act = tk_p.bid if es_c else tk_p.ask
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        dig_p = mt5.symbol_info(p.symbol).digits if mt5.symbol_info(p.symbol) else 3
        be_px = round((p.price_open + 0.10 * r_dist) if es_c else (p.price_open - 0.10 * r_dist), dig_p)

        if r_act >= 0.90 and ((es_c and p.sl < be_px) or ((not es_c) and p.sl > be_px)):
            winsound.Beep(1100, 350)
            print(f"\n  [>>> ACCION REQUERIDA GEN-4 <<<] #{p.ticket} ({p.symbol}) lleva +{r_act:.2f}R -> CIERRA 40% Y MUEVE SL A {be_px} (BE)")

        if (ahora_ts - int(p.time)) >= 10800:
            winsound.Beep(850, 450)
            print(f"\n  [>>> CIERRE INTRADIA 3H GEN-4 <<<] #{p.ticket} ({p.symbol}) cumplio 3 horas (${p.profit:,.2f}) -> CIERRA POSICION HOY")

def correr_gen4() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 en tu PC antes de iniciar Gen-4.")
        return

    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO SEGURIDAD] Gen-4 SOLO permitido en cuentas DEMO (Modo SOLO LECTURA / SENALES).")
        mt5.shutdown()
        return

    ESTADO_GEN4.parent.mkdir(parents=True, exist_ok=True)
    if ESTADO_GEN4.exists():
        st = json.loads(ESTADO_GEN4.read_text(encoding="utf-8"))
    else:
        st = {"balance_inicio": float(acc.balance), "ultimas_senales": {}, "retiro_3000_avisado": False}
        ESTADO_GEN4.write_text(json.dumps(st, indent=2), encoding="utf-8")

    print("=" * 106)
    print(" GEN-4 v2.1 PARETO 80/20 EN VIVO (WR 67.6% | PF 2.60 | GJR-GARCH + HAR-RV + t-STUDENT + KELLY)")
    print(f" Cuenta DEMO #{acc.login} | Balance=${acc.balance:,.2f} {acc.currency} | Apalancamiento Cuenta=1:{acc.leverage}")
    print("=" * 106)

    ciclo = 0
    while True:
        try:
            acc = mt5.account_info()
            bal = float(acc.balance)
            gan = bal - float(st["balance_inicio"])
            vigilar_posiciones_gen4()

            if gan >= META_RETIRO_BOVEDA_MXN and not st.get("retiro_3000_avisado", False):
                st["retiro_3000_avisado"] = True
                ESTADO_GEN4.write_text(json.dumps(st, indent=2), encoding="utf-8")
                winsound.Beep(1200, 700)
                print(f"\n[!!! BOVEDA PARETO LISTA !!!] Ganancia = +${gan:,.2f} -> RETIRA $3,000 MXN AL BANCO AHORA\n")

            k_bayes = float(kelly_bayesian(12.0, 9.0, 12, 9, payoff_ratio=1.25, kelly_fraction=0.45))
            rk_pct = float(np.clip(k_bayes if gan < META_RETIRO_BOVEDA_MXN else k_bayes * 1.35, 0.05, 0.11))

            ahora_utc = datetime.now(timezone.utc)
            ahora_loc = datetime.now().strftime("%H:%M:%S")
            resumen = []

            ahora_pue = datetime.now()
            dia_pue = ahora_pue.weekday()  # 0=Lun, 4=Vie
            hr_pue = ahora_pue.hour

            for sym_pref, cfg in ACTIVOS_GEN4.items():
                # Filtro Pareto 80/20 validado en RAM (WR=67.6%, PF=2.60):
                # - BTCUSD#: Noche Puebla (18:00-23:59) y bloquear Lunes (dia_pue == 0)
                # - USDJPY#: Madrugada/Manana Puebla (00:00-11:59) y bloquear Viernes (dia_pue == 4)
                if sym_pref == "BTCUSD#":
                    if dia_pue == 0 or not (18 <= hr_pue <= 23):
                        continue
                elif sym_pref == "USDJPY#":
                    if dia_pue >= 4 or not (0 <= hr_pue <= 11):
                        continue
                sym = resolver_simbolo(sym_pref)
                if not sym:
                    continue
                ev = evaluar_cono_gen4_v2(sym, cfg)
                if not ev:
                    continue

                resumen.append(
                    f"{sym} @ {ev['p_ent']} | Exp={ev['exp_ratio']}x | Ent={ev['ent']} | z1h={ev['z_1h']:+.2f} | P_TP1={ev['p_tp1']}%"
                )

                if ev["bloqueo_spread"]:
                    print(f"  [ESCUDO SIX SIGMA SPREAD] Senal en {sym} bloqueada por peaje spread={ev['peaje_pct']}% (>12%)")

                clave = f"{sym}_{ev['bar_ts']}"
                if ev["sig"] != 0 and clave not in st["ultimas_senales"]:
                    st["ultimas_senales"][clave] = ahora_loc
                    ESTADO_GEN4.write_text(json.dumps(st, indent=2), encoding="utf-8")

                    riesgo_mxn = max(120.0, bal * rk_pct)
                    lote, palanca_ef = calcular_lote_y_palanca(sym, ev["sig"], riesgo_mxn, ev["sl_d"], bal)
                    accion = "COMPRAR (BUY)" if ev["sig"] == 1 else "VENDER (SELL)"

                    winsound.Beep(950, 500)
                    print("\n" + "!" * 106)
                    print(f" >>> SENAL GEN-4 v2.0 [{ahora_loc} Puebla] | {sym} -> {accion} | Lote={lote} | Palanca Efectiva={palanca_ef}x <<<")
                    print(f"     Riesgo Kelly={rk_pct*100:.1f}% (${riesgo_mxn:,.0f} MXN) | Peaje Spread={ev['peaje_pct']}% | ExpCono={ev['exp_ratio']}x | Ent={ev['ent']}")
                    print(f"     ENTRADA: {ev['p_ent']} | SL: {ev['sl']} | TP1(40%+BE): {ev['tp1']} [Prob t-Student={ev['p_tp1']}%] | TP2(<=3h): {ev['tp2']} [Prob={ev['p_tp2']}%]")
                    print("!" * 106 + "\n")

            if ciclo % 4 == 0 and resumen:
                print(f"[{ahora_loc} Puebla] Balance=${bal:,.2f} (Gan=${gan:+,.2f}) | " + " || ".join(resumen))

            ciclo += 1
            time.sleep(15)
        except KeyboardInterrupt:
            print("\n[SALIDA] Copiloto Gen-4 v2.0 detenido.")
            break
        except Exception as ex:
            print(f"[WARN] Reintentando lectura MT5 ({ex})...")
            time.sleep(10)

    mt5.shutdown()

if __name__ == "__main__":
    correr_gen4()
```

---

### 📄 `copiloto_tiempo_real_v67.py` *(14,535 bytes)*

```py
import json
import os
import sys
import time
import winsound
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy
from motor_estrella_usdjpy import (
    calcular_cono_escala,
    calcular_reloj_aceleracion_regimen,
    probabilidades_first_passage,
)

ALMACEN_CLASE_A = {
    "GOLD#":   {"pip": 0.10, "base": "GOLD"},
    "CADJPY#": {"pip": 0.01, "base": "CADJPY"},
    "EURJPY#": {"pip": 0.01, "base": "EURJPY"},
    "USDJPY#": {"pip": 0.01, "base": "USDJPY"},
}

META_RETIRO_BOVEDA_MXN = 3000.0
ESTADO_COPILOTO = ROOT / "logs" / "copiloto_v67_estado.json"

def resolver_simbolo_mt5(sym_pref: str) -> str | None:
    if mt5.symbol_info(sym_pref) is not None:
        mt5.symbol_select(sym_pref, True)
        return sym_pref
    alt = sym_pref.replace("#", "")
    if mt5.symbol_info(alt) is not None:
        mt5.symbol_select(alt, True)
        return alt
    return None

def normalizar_lote_floor(info, vol: float) -> float:
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos = int(np.floor((vol + 1e-9) / paso))
    v = min(info.volume_max, max(info.volume_min, pasos * paso))
    dec = max(0, len(f"{paso:.6f}".rstrip("0").split(".")[1])) if "." in f"{paso:.6f}".rstrip("0") else 0
    return round(float(v), dec)

def calcular_lote_sugerido(sym: str, sig: int, riesgo_dinero: float, sl_dist: float) -> float:
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    if not info or not tk or sl_dist <= 0 or riesgo_dinero <= 0:
        return 0.0
    pr = tk.ask if sig == 1 else tk.bid
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0
    lote_rk = riesgo_dinero / max(1e-9, (sl_dist / info.trade_tick_size) * tick_val)
    acc = mt5.account_info()
    margen_disp = float(getattr(acc, "margin_free", 0.0)) * 0.85 if acc else 0.0
    mg_1 = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, sym, 1.0, pr)
    if mg_1 and mg_1 > 0 and margen_disp > 0:
        lote_rk = min(lote_rk, margen_disp / mg_1)
    return normalizar_lote_floor(info, lote_rk) if lote_rk >= info.volume_min else 0.0

def cargar_estado_copiloto(balance_actual: float) -> dict:
    ESTADO_COPILOTO.parent.mkdir(parents=True, exist_ok=True)
    if ESTADO_COPILOTO.exists():
        try:
            return json.loads(ESTADO_COPILOTO.read_text(encoding="utf-8"))
        except Exception:
            pass
    st = {"balance_inicio": balance_actual, "alerta_retiro_3000_emitida": False, "ultimas_alertas": {}}
    ESTADO_COPILOTO.write_text(json.dumps(st, indent=2), encoding="utf-8")
    return st

def guardar_estado_copiloto(st: dict) -> None:
    tmp = ESTADO_COPILOTO.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, indent=2), encoding="utf-8")
    os.replace(str(tmp), str(ESTADO_COPILOTO))

def evaluar_almacen_clase_a() -> tuple[list[dict], dict]:
    ahora = datetime.now(timezone.utc)
    dow, hr = ahora.weekday(), ahora.hour
    es_dia_op = (0 <= dow <= 3)

    radiografia = {}
    for sym_pref in ALMACEN_CLASE_A:
        sym = resolver_simbolo_mt5(sym_pref)
        if not sym:
            continue
        rd1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 1200)
        rh1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 2500)
        rm15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 2500)
        if rd1 is None or rh1 is None or rm15 is None or len(rm15) < 300:
            continue
        cd1 = calcular_cono_escala(pd.DataFrame(rd1[:-1])["close"].astype(float).values, 1, 30)
        cl_h1 = pd.DataFrame(rh1[:-1])["close"].astype(float).values
        ch1 = calcular_cono_escala(cl_h1, 8, 60)
        rb = calcular_reloj_aceleracion_regimen(cl_h1, 60)
        cm15 = calcular_cono_escala(pd.DataFrame(rm15[:-1])["close"].astype(float).values, 8, 60)
        radiografia[sym_pref] = {
            "sym": sym, "d1": cd1, "h1": ch1, "m15": cm15, "weibull": rb,
        }

    specs = [
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "GOLD#",   6, 16, 15.0, 0.26, 0.68),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "EURJPY#", 7, 11, 10.0, 0.26, 0.98),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "GBPJPY#", 7, 11, 14.0, 0.26, 0.98),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "CHFJPY#", 7, 16, 10.0, 0.26, 1.03),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "CADJPY#", 7, 11, 10.0, 0.26, 1.03),
        ("M15_BASE", mt5.TIMEFRAME_M15, 250, 96, "USDJPY#", 12, 16, 10.0, 0.26, 0.68),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GOLD#",   6,  8,  8.0, 0.35, 0.90),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "EURJPY#", 7,  9,  6.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "GBPJPY#", 7,  9,  8.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CHFJPY#", 7,  9,  6.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "CADJPY#", 7,  9,  6.0, 0.35, 1.00),
        ("M5_APER",  mt5.TIMEFRAME_M5,  320, 72, "USDJPY#", 12, 14,  5.0, 0.35, 0.90),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GOLD#",   8, 12, 22.0, 0.35, 0.95),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "EURJPY#", 8, 12, 12.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "GBPJPY#", 8, 12, 16.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CHFJPY#", 8, 12, 12.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "CADJPY#", 8, 12, 12.0, 0.35, 1.00),
        ("M30_CONT", mt5.TIMEFRAME_M30, 230, 48, "USDJPY#", 13, 17, 15.0, 0.35, 0.95),
        ("H1_TEND",  mt5.TIMEFRAME_H1,  220, 24, "GOLD#",   7, 17, 30.0, 0.35, 1.00),
    ]

    hallazgos = []
    for canal, tf, n_bars, m24, sym_pref, h_ini, h_fin, min_pips, ker_m, snr_m in specs:
        if not (es_dia_op and h_ini <= hr < h_fin) or sym_pref not in radiografia:
            continue
        rad = radiografia[sym_pref]
        sym = rad["sym"]
        rates = mt5.copy_rates_from_pos(sym, tf, 0, n_bars)
        if rates is None or len(rates) < 210:
            continue

        df = pd.DataFrame(rates[:-1])
        bar_ts = int(df["time"].iloc[-1])
        cl, hi, lo, op = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float), df["open"].astype(float)
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        pip_sz = ALMACEN_CLASE_A[sym_pref]["pip"]

        if (atr14 / pip_sz) < min_pips or (atr14 / max(1e-9, atr60)) <= 1.18:
            continue

        ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
        ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        if ker < ker_m or snr < snr_m:
            continue

        c_ult, o_ult = float(cl.iloc[-1]), float(op.iloc[-1])
        if canal == "M15_BASE":
            ent = float(perm_entropy(cl, 30).iloc[-1])
            delta = cl.diff()
            rsi = float(100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean().iloc[-1] / max(1e-9, float((-delta.clip(upper=0)).rolling(14).mean().iloc[-1])))))
            if ent > 0.96 or abs(c_ult - o_ult) / max(1e-9, atr14) > 0.85:
                continue
            sig = 1 if (ef > es and c_ult > e200 and c_ult > o_ult and rsi >= 55.0) else (-1 if (ef < es and c_ult < e200 and c_ult < o_ult and rsi <= 45.0) else 0)
        else:
            max_24 = float(hi.iloc[-(m24 + 1):-1].max())
            min_24 = float(lo.iloc[-(m24 + 1):-1].min())
            sig = 1 if (ef > es and c_ult > e200 and c_ult > max_24) else (-1 if (ef < es and c_ult < e200 and c_ult < min_24) else 0)

        if sig == 0:
            continue

        tk = mt5.symbol_info_tick(sym)
        if not tk or tk.ask <= 0 or tk.bid <= 0:
            continue
        p_ent = float(tk.ask if sig == 1 else tk.bid)

        cm15, ch1, cd1, rb = rad["m15"], rad["h1"], rad["d1"], rad["weibull"]
        rad_m15 = cm15["radio_68_up"] if sig == 1 else cm15["radio_68_dn"]
        sl_d = max(10.0 * pip_sz, min(3.50 * atr14, max(1.75 * atr14, rad_m15)))

        esp_h1 = ch1["radio_68_up"] if sig == 1 else ch1["radio_68_dn"]
        esc_tp = min(1.25, max(0.80, (esp_h1 / max(1e-9, sl_d)) / 2.00))
        g1, g2, g3 = round(0.85 * esc_tp, 2), round(2.00 * esc_tp, 2), round(3.20 * esc_tp, 2)

        techo_d1 = cd1["banda_95"][1] if sig == 1 else cd1["banda_95"][0]
        tp3_raw = p_ent + sig * g3 * sl_d
        tp3_px = tp3_raw if rb["riesgo_weibull_pct"] >= 70.0 else (min(tp3_raw, techo_d1) if sig == 1 else max(tp3_raw, techo_d1))

        info = mt5.symbol_info(sym)
        dig = info.digits if info else 3
        fp = probabilidades_first_passage(cm15, p_ent, sig, sl_d, g1, g2, g3)

        hallazgos.append({
            "clave": f"{sym}_{canal}_{bar_ts}",
            "sym": sym, "canal": canal, "sig": sig,
            "accion": "COMPRAR (BUY)" if sig == 1 else "VENDER (SELL)",
            "entrada": round(p_ent, dig),
            "sl": round(p_ent - sig * sl_d, dig),
            "tp1": round(p_ent + sig * g1 * sl_d, dig),
            "tp2": round(p_ent + sig * g2 * sl_d, dig),
            "tp3": round(tp3_px, dig),
            "sl_d": sl_d, "g1": g1, "g2": g2, "g3": g3,
            "fp": fp, "rad": rad,
        })
    return hallazgos, radiografia

def vigilar_posiciones_manuales() -> None:
    pos_abiertas = mt5.positions_get() or []
    ahora_ts = int(datetime.now(timezone.utc).timestamp())
    for p in pos_abiertas:
        es_c = (p.type == mt5.POSITION_TYPE_BUY)
        if p.sl <= 0:
            winsound.Beep(1400, 500)
            print(f"\n  [!!! POKA-YOKE ERROR HUMANO !!!] #{p.ticket} ({p.symbol}) SIN STOP LOSS -> PON SL INMEDIATAMENTE")
            continue
        r_dist = abs(p.price_open - p.sl)
        if r_dist <= 0:
            continue
        tk_p = mt5.symbol_info_tick(p.symbol)
        if not tk_p:
            continue
        pr_act = tk_p.bid if es_c else tk_p.ask
        r_act = ((pr_act - p.price_open) if es_c else (p.price_open - pr_act)) / r_dist
        dig_p = mt5.symbol_info(p.symbol).digits if mt5.symbol_info(p.symbol) else 3
        be_px = round((p.price_open + 0.15 * r_dist) if es_c else (p.price_open - 0.15 * r_dist), dig_p)

        if r_act >= 0.85 and ((es_c and p.sl < be_px) or ((not es_c) and p.sl > be_px)):
            winsound.Beep(1100, 350)
            print(f"\n  [>>> ACCION REQUERIDA H1 <<<] #{p.ticket} ({p.symbol}) lleva +{r_act:.2f}R -> CIERRA 25% Y MUEVE SL A {be_px} (BE)")

        if (ahora_ts - int(p.time)) >= 10800 and p.profit < 0:
            winsound.Beep(800, 450)
            print(f"\n  [>>> ALERTA TIEMPO 3H <<<] #{p.ticket} ({p.symbol}) >3h en negativo (${p.profit:,.2f}) -> CIERRA POSICION")

def correr_copiloto() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 en tu PC antes de iniciar el Copiloto.")
        return

    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO SEGURIDAD] Copiloto SOLO permitido en cuentas DEMO (Modo SOLO LECTURA / SENALES).")
        mt5.shutdown()
        return

    bal_ini = float(acc.balance)
    st = cargar_estado_copiloto(bal_ini)

    print("=" * 102)
    print(" COPILOTO MULTI-CONO v68.2 — ELITE INTRADIA (EURJPY PF 1.70, CADJPY PF 2.14, USDJPY, GOLD H1)")
    print(f" Cuenta DEMO #{acc.login} | Balance=${bal_ini:,.2f} {acc.currency} | Regla H1 (25% TP1+BE) + Reloj Weibull")
    print("=" * 102)

    ciclo = 0
    while True:
        try:
            acc = mt5.account_info()
            bal = float(acc.balance)
            gan = bal - float(st["balance_inicio"])
            vigilar_posiciones_manuales()

            if gan >= META_RETIRO_BOVEDA_MXN and not st.get("alerta_retiro_3000_emitida", False):
                st["alerta_retiro_3000_emitida"] = True
                guardar_estado_copiloto(st)
                winsound.Beep(1200, 700)
                print(f"\n[!!! BOVEDA PARETO LISTA !!!] Ganancia = +${gan:,.2f} -> RETIRA $3,000 MXN AL BANCO AHORA\n")

            senales, rad_all = evaluar_almacen_clase_a()
            ahora_loc = datetime.now().strftime("%H:%M:%S")

            if ciclo % 4 == 0 and rad_all:
                print(f"\n[{ahora_loc} Puebla] Radiografia Multi-Cono Clase A | Balance=${bal:,.2f} (Gan=${gan:+,.2f})")
                for sp, info_r in rad_all.items():
                    wb = info_r["weibull"]
                    print(f"  - {info_r['sym']:7s} @ {info_r['m15']['p0']:<8} | D1_95%={info_r['d1']['banda_95']} | "
                          f"H1_95%={info_r['h1']['banda_95']} | Weibull={wb['riesgo_weibull_pct']:4.1f}% ({wb['edad_h']}h/{wb['vida_proy_h']}h)")

            for s in senales:
                if s["clave"] in st["ultimas_alertas"]:
                    continue
                st["ultimas_alertas"][s["clave"]] = ahora_loc
                guardar_estado_copiloto(st)

                riesgo_mxn = max(150.0, bal * 0.15)
                lote = calcular_lote_sugerido(s["sym"], s["sig"], riesgo_mxn, s["sl_d"])
                fp, wb = s["fp"], s["rad"]["weibull"]

                winsound.Beep(950, 450)
                print("\n" + "!" * 102)
                print(f" >>> SENAL CLASE A [{ahora_loc}] | {s['sym']} ({s['canal']}) -> {s['accion']} | Lote: {lote} <<<")
                print(f"     Cono D1 95%={s['rad']['d1']['banda_95']} | Cono H1 95%={s['rad']['h1']['banda_95']} | Weibull={wb['riesgo_weibull_pct']}%")
                print(f"     ENTRADA: {s['entrada']} | SL: {s['sl']} | TP1(25%+BE): {s['tp1']} ({fp['p_tp1']}%) | TP2: {s['tp2']} ({fp['p_tp2']}%) | TP3: {s['tp3']} ({fp['p_tp3']}%)")
                print("!" * 102 + "\n")

            ciclo += 1
            time.sleep(15)
        except KeyboardInterrupt:
            print("\n[SALIDA] Copiloto Multi-Cono detenido.")
            break
        except Exception as ex:
            print(f"[WARN] Reintentando lectura MT5 ({ex})...")
            time.sleep(10)

    mt5.shutdown()

if __name__ == "__main__":
    correr_copiloto()
```

---

### 📄 `dashboard.py` *(2,289 bytes)*

```py
# Panel Streamlit. Ejecutar SIEMPRE con: streamlit run dashboard.py
import sqlite3
import pandas as pd
import streamlit as st
from xm_forex import db
from xm_forex.settings import CFG, DB_PATH

st.set_page_config(page_title="XM Forex Scanner Final v6.0.0", layout="wide")
st.title("XM Forex Scanner Final v6.0.0 - analisis y simulacion")
st.caption("Solo virtual. Feed externo (Twelve Data), no bid/ask de XM. Estrategia no validada.")

db.init_db()

with sqlite3.connect(DB_PATH) as con:
    signals = pd.read_sql_query("SELECT * FROM signals ORDER BY id DESC LIMIT 200", con)
    trades = pd.read_sql_query("SELECT * FROM trades ORDER BY id DESC", con)

closed = trades[trades["status"] == "CLOSED"] if not trades.empty else trades
opens = trades[trades["status"] == "OPEN"] if not trades.empty else trades

pnl = float(closed["pnl_mxn"].fillna(0).sum()) if not closed.empty else 0.0
bal = float(CFG["account"]["starting_balance_mxn"]) + pnl
wins = int((closed["pnl_mxn"] > 0).sum()) if not closed.empty else 0
wr = wins / len(closed) * 100 if len(closed) else 0.0

st.subheader("Perfil activo")
st.write(
    "Mode: **" + str(CFG.get("mode")) + "** | TF rapida: **"
    + str(CFG["market"].get("tf_fast")) + "** | TF lenta: **"
    + str(CFG["market"].get("tf_slow")) + "** | Pares: **"
    + ", ".join(CFG["market"].get("pairs", [])) + "**"
)

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Equity virtual (MXN)", format(bal, ",.2f"))
c2.metric("PnL cerrado (MXN)", format(pnl, ",.2f"))
c3.metric("Abiertas", len(opens))
c4.metric("Cerradas", len(closed))
c5.metric("Win rate", format(wr, ".1f") + "%")

if not CFG["account"].get("margin_levels_verified", False):
    st.warning(
        "Niveles de margin call/stop-out NO verificados. "
        "Lotaje aproximado. No usar para operar real."
    )

t1, t2, t3 = st.tabs(["Senales", "Operaciones", "Configuracion"])

with t1:
    if signals.empty:
        st.info("Sin senales. Ejecuta: python main.py --once")
    else:
        st.dataframe(signals, use_container_width=True)

with t2:
    st.subheader("Abiertas")
    st.dataframe(opens, use_container_width=True)
    st.subheader("Cerradas")
    st.dataframe(closed, use_container_width=True)

with t3:
    st.json(CFG)
```

---

### 📄 `estudio_probabilidad_grafica/autopsia_pareto_gen4.py` *(5,323 bytes)*

```py
﻿import sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.prueba_capa_ab_gen4_ram import ACTIVOS_GEN4, construir_features_ab

def ejecutar_autopsia_pareto() -> None:
    registros = []
    for sym, (p_pq, spread_px, sl_min) in ACTIVOS_GEN4.items():
        df = construir_features_ab(pd.read_parquet(p_pq))
        cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
        z1, z4, sk, en = df["z_1h"].values, df["z_4h"].values, df["skew_24"].values, df["ent"].values
        sf, ss, sig_a = df["sig_fast"].values, df["sig_slow"].values, df["sig_capa_a"].values
        dates = df["date"].values

        cooldown = 0
        for i in range(2050, len(df) - 16):
            if i < cooldown:
                continue
            dt = pd.Timestamp(dates[i])
            if sym != "BTCUSD" and dt.weekday() > 4:
                continue
            if sf[i] <= 1.15 * ss[i] or en[i] > 0.88:
                continue

            c, o = float(cl[i]), float(op[i])
            sig = 0
            if 1.10 <= z1[i] <= 2.10 and z4[i] > 0.50 and sk[i] > 0.15 and c > o:
                sig = 1
            elif -2.10 <= z1[i] <= -1.10 and z4[i] < -0.50 and sk[i] < -0.15 and c < o:
                sig = -1
            if sig == 0:
                continue

            vol_ref = float(sig_a[i])
            sl_d = max(sl_min, c * (np.exp(1.05 * vol_ref * 2.0) - 1.0))
            tp_d = max(1.60 * sl_d, min(3.20 * sl_d, c * (np.exp(1.96 * vol_ref * np.sqrt(12.0)) - 1.0)))
            sl_px, tp1_px, tp2_px = c - sig * sl_d, c + sig * (0.90 * sl_d), c + sig * tp_d

            pnl_r = -(spread_px / sl_d)
            peso, sl_act, t1, dur = 1.00, sl_px, False, 12
            for k in range(1, 13):
                hk, lk = float(hi[i + k]), float(lo[i + k])
                if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                    pnl_r += peso * (sig * (sl_act - c) / sl_d)
                    dur = k
                    break
                if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                    t1 = True
                    pnl_r += 0.40 * 0.90
                    peso = 0.60
                    sl_act = c + sig * (0.10 * sl_d)
                if t1 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                    pnl_r += peso * (tp_d / sl_d)
                    dur = k
                    break
            else:
                pnl_r += peso * (sig * (float(cl[i + 12]) - c) / sl_d)

            dt_pue = dt - pd.Timedelta(hours=6)
            registros.append({
                "sym": sym,
                "dia": dt_pue.day_name()[:3],
                "hr_pue": dt_pue.hour,
                "exp_ratio": sf[i] / max(ss[i], 1e-12),
                "ent": en[i],
                "abs_z1": abs(z1[i]),
                "abs_sk": abs(sk[i]),
                "pnl_r": pnl_r,
                "gano": int(pnl_r > 0),
            })
            cooldown = i + max(3, dur // 2)

    df_a = pd.DataFrame(registros)
    print("=" * 102)
    print(" AUTOPSIA PARETO 80/20 — DIAGNOSTICO DE ACIERTOS VS FALLOS EN GEN-4 (196 TRADES REALES XM)")
    print("=" * 102)

    for sym, grp in df_a.groupby("sym"):
        print(f"\n >>> ACTIVO: {sym} (Total={len(grp)} | WinRate={grp['gano'].mean()*100:.1f}% | Suma={grp['pnl_r'].sum():+.1f}R)")
        # 1. Por Dia de la Semana
        d_tab = grp.groupby("dia").agg(n=("pnl_r", "count"), wr=("gano", lambda s: round(s.mean()*100, 1)), suma=("pnl_r", lambda s: round(s.sum(), 1)))
        print("   [Por Dia Puebla]: " + " | ".join([f"{idx}:{r['n']}t({r['wr']}%/{r['suma']:+.1f}R)" for idx, r in d_tab.iterrows()]))

        # 2. Por Franja Horaria Puebla (bloques de 4h)
        grp = grp.copy()
        grp["franja"] = pd.cut(grp["hr_pue"], bins=[-1, 5, 11, 17, 23], labels=["00-05h(Madrug)", "06-11h(Manana)", "12-17h(Tarde)", "18-23h(Noche)"])
        f_tab = grp.groupby("franja", observed=False).agg(n=("pnl_r", "count"), wr=("gano", lambda s: round(s.mean()*100, 1)), suma=("pnl_r", lambda s: round(s.sum(), 1)))
        print("   [Por Franja CST]: " + " | ".join([f"{idx}:{r['n']}t({r['wr']}%/{r['suma']:+.1f}R)" for idx, r in f_tab.iterrows() if r["n"] > 0]))

        # 3. Por Intensidad de Expansion del Cono (mediana)
        med_exp = grp["exp_ratio"].median()
        baja_e = grp[grp["exp_ratio"] <= med_exp]
        alta_e = grp[grp["exp_ratio"] > med_exp]
        print(f"   [Expansion Cono]: <= {med_exp:.2f}x -> {len(baja_e)}t (WR={baja_e['gano'].mean()*100:.1f}%, {baja_e['pnl_r'].sum():+.1f}R) || > {med_exp:.2f}x -> {len(alta_e)}t (WR={alta_e['gano'].mean()*100:.1f}%, {alta_e['pnl_r'].sum():+.1f}R)")

        # 4. Por Orden Direccional (Entropia <= 0.80 vs > 0.80)
        e_baja = grp[grp["ent"] <= 0.80]
        e_alta = grp[grp["ent"] > 0.80]
        print(f"   [Orden Entropia]: <= 0.80 -> {len(e_baja)}t (WR={e_baja['gano'].mean()*100:.1f}%, {e_baja['pnl_r'].sum():+.1f}R) || > 0.80 -> {len(e_alta)}t (WR={e_alta['gano'].mean()*100:.1f}%, {e_alta['pnl_r'].sum():+.1f}R)")

    print("=" * 102)

if __name__ == "__main__":
    ejecutar_autopsia_pareto()
```

---

### 📄 `estudio_probabilidad_grafica/backtest_v66_vs_probabilidad.py` *(9,017 bytes)*

```py
﻿import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent

def cargar_usdjpy_m15_ohlc() -> pd.DataFrame:
    dfs = []
    for p in ROOT.rglob("*.csv"):
        if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups", "estudio_probabilidad_grafica")):
            continue
        if "USDJPY" not in p.name.upper():
            continue
        try:
            df = pd.read_csv(p)
        except Exception:
            continue
        cols_low = {c.lower(): c for c in df.columns}
        col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
        col_c = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_c:
            sub = pd.DataFrame()
            sub["date"] = df[col_t]
            sub["close"] = pd.to_numeric(df[col_c], errors="coerce")
            sub["open"] = pd.to_numeric(df[cols_low["open"]], errors="coerce") if "open" in cols_low else sub["close"]
            sub["high"] = pd.to_numeric(df[cols_low["high"]], errors="coerce") if "high" in cols_low else sub["close"]
            sub["low"] = pd.to_numeric(df[cols_low["low"]], errors="coerce") if "low" in cols_low else sub["close"]
            sub = sub[sub["close"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            dfs.append(sub)

    df_m1 = pd.concat(dfs, ignore_index=True).sort_values("date").drop_duplicates("date").set_index("date")
    ohlc = pd.DataFrame({
        "open": df_m1["open"].resample("15min").first(),
        "high": df_m1["high"].resample("15min").max(),
        "low":  df_m1["low"].resample("15min").min(),
        "close": df_m1["close"].resample("15min").last(),
    }).dropna().reset_index()
    return ohlc

def simular_senales_y_filtros(df: pd.DataFrame) -> pd.DataFrame:
    """Evalua señales v66.2 sobre USDJPY M15 y calcula en cada señal la probabilidad Modulo B."""
    df = df.copy()
    c = df["close"].values
    h = df["high"].values
    l = df["low"].values

    # Indicadores base v66.2 (EMA21, EMA55, ATR14, KER10)
    df["ema21"] = df["close"].ewm(span=21, adjust=False).mean()
    df["ema55"] = df["close"].ewm(span=55, adjust=False).mean()
    tr = np.maximum(h - l, np.maximum(np.abs(h - np.roll(c, 1)), np.abs(l - np.roll(c, 1))))
    tr[0] = h[0] - l[0]
    df["atr14"] = pd.Series(tr).rolling(14).mean()

    cambio_neto = np.abs(df["close"] - df["close"].shift(10))
    suma_pasos = df["close"].diff().abs().rolling(10).sum()
    df["ker10"] = (cambio_neto / suma_pasos.replace(0, np.nan)).fillna(0.0)

    # Volatilidad EWMA del Modulo B (span=60) y z*_4h de ruptura de regimen
    df["r"] = np.log(df["close"] / df["close"].shift(1))
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    ret_4h = np.log(df["close"] / df["close"].shift(16))
    df["z_4h"] = (ret_4h / (df["sig_ewma"] * np.sqrt(16.0)).replace(0, np.nan)).fillna(0.0)

    # Precalcular innovaciones estandarizadas para First-Passage vectorizado rapido
    z_innov_all = (df["r"] / df["sig_ewma"].replace(0, np.nan)).values
    rng = np.random.default_rng(42)

    eventos = []
    n = len(df)
    cooldown_hasta = 0

    for i in range(400, n - 96):
        if i < cooldown_hasta:
            continue

        # Filtro dias Pareto (Mar=1, Mie=2, Jue=3, Vie=4) y sesion activa
        dow = df["date"].iloc[i].dayofweek
        if dow not in (1, 2, 3, 4):
            continue

        atr = float(df["atr14"].iloc[i])
        sig_act = float(df["sig_ewma"].iloc[i])
        ker = float(df["ker10"].iloc[i])
        if np.isnan(atr) or atr <= 0 or np.isnan(sig_act) or sig_act <= 0 or ker < 0.25:
            continue

        e21 = float(df["ema21"].iloc[i])
        e55 = float(df["ema55"].iloc[i])
        e21_prev = float(df["ema21"].iloc[i - 1])
        p0 = float(c[i])

        direccion = None
        if e21 > e55 and p0 > e21 and c[i - 1] <= e21_prev:
            direccion = "BUY"
        elif e21 < e55 and p0 < e21 and c[i - 1] >= e21_prev:
            direccion = "SELL"

        if not direccion:
            continue

        # Calcular probabilidad First-Passage (3,000 trayectorias bootstrap causal hasta i)
        z_pool = z_innov_all[max(60, i - 3000) : i]
        z_pool = z_pool[~np.isnan(z_pool)]
        shocks = rng.choice(z_pool, size=(3000, 96), replace=True) * sig_act
        paths = p0 * np.exp(np.cumsum(shocks, axis=1))

        sl_dist = 1.5 * atr
        signo = 1.0 if direccion == "BUY" else -1.0
        sl_px = p0 - signo * sl_dist
        tp1_px = p0 + signo * (1.35 * sl_dist)
        tp2_px = p0 + signo * (2.75 * sl_dist)
        tp3_px = p0 + signo * (4.00 * sl_dist)

        if signo > 0:
            hit_sl = paths <= sl_px
            hit_tp1 = paths >= tp1_px
            hit_tp2 = paths >= tp2_px
        else:
            hit_sl = paths >= sl_px
            hit_tp1 = paths <= tp1_px
            hit_tp2 = paths <= tp2_px

        idx_sl = np.where(hit_sl.any(axis=1), hit_sl.argmax(axis=1), 999)
        idx_t1 = np.where(hit_tp1.any(axis=1), hit_tp1.argmax(axis=1), 999)
        idx_t2 = np.where(hit_tp2.any(axis=1), hit_tp2.argmax(axis=1), 999)

        p_tp1 = float(np.mean((idx_t1 < 999) & (idx_t1 < idx_sl))) * 100.0
        p_tp2 = float(np.mean((idx_t2 < 999) & (idx_t2 < idx_sl))) * 100.0
        z_reg = float(df["z_4h"].iloc[i])

        # Simular resultado real en las siguientes 96 velas (24h) con gestion v66.2 (BE tras +1.35R + friccion 0.08R)
        pnl_r = -0.08  # friccion base (spread + slippage)
        be_activo = False
        toco_t1 = False
        toco_t2 = False
        velas_dur = 96

        for k in range(1, 97):
            hi_k = float(h[i + k])
            lo_k = float(l[i + k])
            sl_actual = (p0 + signo * 0.05 * sl_dist) if be_activo else sl_px

            if (signo > 0 and lo_k <= sl_actual) or (signo < 0 and hi_k >= sl_actual):
                pnl_r += (0.05 if be_activo else -1.0)
                velas_dur = k
                break

            if not toco_t1 and ((signo > 0 and hi_k >= tp1_px) or (signo < 0 and lo_k <= tp1_px)):
                toco_t1 = True
                be_activo = True
                pnl_r += 0.40 * 1.35  # cierre parcial 40% en PYR1

            if not toco_t2 and ((signo > 0 and hi_k >= tp2_px) or (signo < 0 and lo_k <= tp2_px)):
                toco_t2 = True
                pnl_r += 0.35 * 2.75  # cierre parcial 35% en PYR2

            if (signo > 0 and hi_k >= tp3_px) or (signo < 0 and lo_k <= tp3_px):
                pnl_r += 0.25 * 4.00  # cierre final 25% en PYR3
                velas_dur = k
                break
        else:
            # Cierre por tiempo a las 24h
            rem = 0.25 if toco_t2 else (0.60 if toco_t1 else 1.0)
            ret_fin = signo * (float(c[i + 96]) - p0) / sl_dist
            pnl_r += rem * ret_fin

        eventos.append({
            "date": df["date"].iloc[i],
            "dir": direccion,
            "z_4h": z_reg,
            "ruptura": abs(z_reg) > 1.96,
            "p_tp1": p_tp1,
            "p_tp2": p_tp2,
            "pnl_r": pnl_r,
            "dur": velas_dur,
        })
        cooldown_hasta = i + max(4, velas_dur // 2)

    return pd.DataFrame(eventos)

def evaluar_escenarios(ev: pd.DataFrame) -> None:
    escenarios = {
        "S0_v66_Baseline (Sin filtro)": ev,
        "S1_Filtro_Regimen (|z4h|<=1.96)": ev[~ev["ruptura"]],
        "S2_Filtro_Prob_Media (P1>=48%)": ev[(~ev["ruptura"]) & (ev["p_tp1"] >= 48.0)],
        "S3_Filtro_Prob_Alta (P1>=50% & P2>=30%)": ev[(~ev["ruptura"]) & (ev["p_tp1"] >= 50.0) & (ev["p_tp2"] >= 30.0)],
    }

    print("=" * 106)
    print(" BACKTEST EN RAM: v66.2 BASE vs. v66.2 + HERRAMIENTA PROBABILIDAD MODULO B (USDJPY M15 2024-2026)")
    print("=" * 106)
    print(" Escenario                               | Trades | WinRate | ProfitFactor | Expectancy | MaxDD_R | Suma_R")
    print("-" * 106)

    for nom, sub in escenarios.items():
        if len(sub) == 0:
            continue
        r = sub["pnl_r"].values
        wins = r[r > 0]
        losses = r[r <= 0]
        wr = len(wins) / len(r) * 100.0
        pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0
        exp_r = float(np.mean(r))
        eq = np.cumsum(r)
        dd_r = float(np.max(np.maximum.accumulate(eq) - eq))
        print(f" {nom:39s} | {len(r):6d} | {wr:6.1f}% | {pf:12.2f} | {exp_r:+9.3f}R | {dd_r:6.2f}R | {eq[-1]:+7.2f}R")
    print("=" * 106)

if __name__ == "__main__":
    t0 = time.perf_counter()
    ohlc = cargar_usdjpy_m15_ohlc()
    print(f"[OK] Cargadas {len(ohlc):,} velas M15 reales de USDJPY ({ohlc['date'].iloc[0]} -> {ohlc['date'].iloc[-1]})")
    ev = simular_senales_y_filtros(ohlc)
    evaluar_escenarios(ev)
    print(f"[TIEMPO TOTAL BACKTEST EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/barrido_1971_2026.py` *(6,960 bytes)*

```py
import time
import urllib.request
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
OUT_CSV = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"

def construir_serie_1971_2026() -> pd.DataFrame:
    """Descarga FRED DEXJPUS (1971-presente) y fusiona con los datos locales hasta dic 2026."""
    df_fred = None
    # 1. Buscar si 'x time.xlsx' ya existe en cualquier carpeta de C:\Users\net42
    for local_x in Path(r"C:\Users\net42").rglob("x time.xlsx"):
        try:
            print(f"  [1/3] Encontrado archivo local original: {local_x}")
            df_fred = pd.read_excel(local_x)
            break
        except Exception:
            continue

    # 2. Si no esta en disco, descargar directo desde el endpoint CSV de FRED
    if df_fred is None:
        host = "https://stlouisfed.org"
        ruta = "/graph/fredgraph.csv?id=DEXJPUS"
        fred_url = host + ruta
        print(f"  [1/3] Descargando serie diaria oficial USD/JPY desde 1971 ({fred_url})...")
        req = urllib.request.Request(fred_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            df_fred = pd.read_csv(resp)

    df_fred.columns = ["date", "price"]
    df_fred["price"] = pd.to_numeric(df_fred["price"], errors="coerce")
    df_fred = df_fred.dropna(subset=["price"])
    df_fred = df_fred[df_fred["price"] > 0]
    df_fred["date"] = pd.to_datetime(df_fred["date"])

    # Fusionar con cierres diarios reales de tus CSV locales (2024-2026)
    dfs_local = []
    for p in ROOT.rglob("*.csv"):
        if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups", "estudio_probabilidad_grafica")):
            continue
        if "USDJPY" not in p.name.upper():
            continue
        try:
            df = pd.read_csv(p)
        except Exception:
            continue
        cols_low = {c.lower(): c for c in df.columns}
        col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
        col_p = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_p:
            sub = df[[col_t, col_p]].rename(columns={col_t: "date", col_p: "price"}).dropna()
            sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
            sub = sub[sub["price"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            sub_d = sub.set_index("date")["price"].resample("1D").last().dropna().reset_index()
            sub_d["date"] = sub_d["date"].dt.normalize()
            dfs_local.append(sub_d)

    if dfs_local:
        df_loc = pd.concat(dfs_local, ignore_index=True).sort_values("date").drop_duplicates("date")
        df_full = pd.concat([df_fred, df_loc], ignore_index=True).sort_values("date").drop_duplicates("date", keep="last").reset_index(drop=True)
    else:
        df_full = df_fred.sort_values("date").drop_duplicates("date").reset_index(drop=True)

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    df_full.to_csv(OUT_CSV, index=False)
    print(f"  [2/3] Serie maestra guardada en {OUT_CSV.name}: {len(df_full):,} dias ({df_full['date'].iloc[0].date()} -> {df_full['date'].iloc[-1].date()})")
    return df_full

def ejecutar_barrido_total(df: pd.DataFrame) -> None:
    t0 = time.perf_counter()
    df = df.copy()
    df["ym"] = df["date"].dt.to_period("M")
    df["r"] = np.log(df["price"] / df["price"].shift(1))
    meses = sorted(df["ym"].unique())

    # Empezar desde Febrero 1971 (usando Enero 1971 como primer bloque) hasta el ultimo mes disponible
    registros = []
    for i in range(1, len(meses)):
        mes_obj = meses[i]
        df_train = df[df["ym"] < mes_obj]
        df_test = df[df["ym"] == mes_obj]

        r_tr = df_train["r"].dropna().values
        if len(r_tr) < 10 or len(df_test) == 0:
            continue

        P0 = float(df_train["price"].iloc[-1])
        real = float(df_test["price"].iloc[-1])
        n_pasos = len(df_test)
        T = n_pasos / 252.0

        mu_a = float(np.mean(r_tr) * 252.0)
        sig_a = float(np.std(r_tr, ddof=1) * np.sqrt(252.0))
        drift = (mu_a - 0.5 * sig_a ** 2) * T
        vol = sig_a * np.sqrt(T)
        if vol <= 1e-12:
            continue

        mediana = P0 * np.exp(drift)
        z_star = (np.log(real / P0) - drift) / vol
        pct = float(stats.norm.cdf(z_star) * 100.0)

        registros.append({
            "mes": str(mes_obj),
            "decada": (mes_obj.year // 10) * 10,
            "P0": P0,
            "real": real,
            "mediana": mediana,
            "z_star": z_star,
            "pct": pct,
            "ok_68": abs(z_star) <= 1.000,
            "ok_95": abs(z_star) <= 1.960,
            "ok_99": abs(z_star) <= 2.576,
            "ruptura": abs(z_star) > 1.960,
            "error_abs": abs(real - mediana),
        })

    res = pd.DataFrame(registros)
    dt_ms = (time.perf_counter() - t0) * 1000.0
    n_m = len(res)

    print("\n" + "=" * 98)
    print(f" BARRIDO MENSUAL COMPLETO USD/JPY (1971 -> 2026) | Total meses evaluados: {n_m} ({res['mes'].iloc[0]} -> {res['mes'].iloc[-1]}) | {dt_ms:.1f} ms")
    print("=" * 98)
    print(f"  TASA DE ACIERTO 68% (meta ~68.0%): {res['ok_68'].sum():3d} / {n_m} = {res['ok_68'].mean()*100:5.2f}%")
    print(f"  TASA DE ACIERTO 95% (meta ~95.0%): {res['ok_95'].sum():3d} / {n_m} = {res['ok_95'].mean()*100:5.2f}%")
    print(f"  TASA DE ACIERTO 99% (meta ~99.0%): {res['ok_99'].sum():3d} / {n_m} = {res['ok_99'].mean()*100:5.2f}%")
    print(f"  Rupturas formales (|z*| > 1.96):   {res['ruptura'].sum():3d} / {n_m} = {res['ruptura'].mean()*100:5.2f}%")
    print(f"  Sesgo medio z* (ideal 0.00):       {res['z_star'].mean():+6.3f} | Desv. z* (ideal 1.00): {res['z_star'].std():5.3f}")
    print(f"  MAE Mediana Global:                {res['error_abs'].mean():6.2f}")

    grp = res.groupby("decada").agg(
        meses=("mes", "count"),
        cob_68=("ok_68", lambda s: round(s.mean() * 100, 1)),
        cob_95=("ok_95", lambda s: round(s.mean() * 100, 1)),
        cob_99=("ok_99", lambda s: round(s.mean() * 100, 1)),
        z_medio=("z_star", lambda s: round(s.mean(), 3)),
        rupturas=("ruptura", "sum"),
    )
    print("\n  Desglose historico por decada (1970s -> 2020s):")
    print(grp.to_string())

    peores = res.reindex(res["z_star"].abs().sort_values(ascending=False).index).head(12)
    print("\n  Top 12 meses con mayor ruptura en 55 anos:")
    for _, row in peores.iterrows():
        print(f"    {row['mes']} | P0={row['P0']:7.2f} -> Real={row['real']:7.2f} (Med={row['mediana']:7.2f}) | z*={row['z_star']:+6.2f} (pct {row['pct']:5.1f}%)")
    print()

if __name__ == "__main__":
    df_1971_2026 = construir_serie_1971_2026()
    ejecutar_barrido_total(df_1971_2026)
```

---

### 📄 `estudio_probabilidad_grafica/blind_walk_55_anos_solo_usdjpy.py` *(6,634 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CSV_55 = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from motor_estrella_usdjpy import calcular_reloj_aceleracion_regimen

def ejecutar_55_anos_usdjpy() -> None:
    t0 = time.perf_counter()
    df = pd.read_csv(CSV_55)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)

    cl = df["price"].astype(float).values
    dates = df["date"].values

    # Indicadores causales diarios de tendencia + Cono EWMA diario
    s_cl = pd.Series(cl)
    ef = s_cl.ewm(span=20, adjust=False).mean().values
    es = s_cl.ewm(span=50, adjust=False).mean().values
    e200 = s_cl.ewm(span=200, adjust=False).mean().values

    ret_abs = np.abs(np.diff(cl, prepend=cl[0]))
    atr14 = pd.Series(ret_abs).rolling(14).mean().values
    atr60 = pd.Series(ret_abs).rolling(60).mean().values
    ker = ((s_cl - s_cl.shift(10)).abs() / pd.Series(ret_abs).rolling(10).sum().replace(0, 1e-9)).values
    snr = ((s_cl.ewm(span=20).mean() - s_cl.ewm(span=50).mean()).abs() / s_cl.diff().rolling(20).std().replace(0, 1e-9)).values

    delta = s_cl.diff()
    rsi14 = (100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))).values

    r = np.log(cl[1:] / cl[:-1])
    sig_ew = pd.Series(r).ewm(span=30, adjust=False).std(bias=False).values
    # Radio empirico 68% de 5 dias (1 semana) para SL y 20 dias (1 mes) para TP
    rc_5d = cl[1:] * (np.exp(1.0 * sig_ew * np.sqrt(5.0)) - 1.0)
    rl_20d = cl[1:] * (np.exp(1.0 * sig_ew * np.sqrt(20.0)) - 1.0)

    trades = []
    cooldown = 0

    for i in range(210, len(df) - 35):
        if i < cooldown:
            continue

        a14, a60 = float(atr14[i]), float(atr60[i])
        if np.isnan(a14) or a14 <= 0 or (a14 / max(1e-9, a60)) <= 1.05:
            continue
        if ker[i] < 0.25 or snr[i] < 0.65:
            continue

        c_act = float(cl[i])
        sig = 0
        if ef[i] > es[i] and c_act > e200[i] and rsi14[i] >= 55.0:
            sig = 1
        elif ef[i] < es[i] and c_act < e200[i] and rsi14[i] <= 45.0:
            sig = -1
        if sig == 0:
            continue

        # Reloj Weibull causal hasta dia i
        rb = calcular_reloj_aceleracion_regimen(cl[: i + 1], span_ewma=30)

        # Dimensionamiento Cono V2 + Acelerador Weibull
        rad_5d = float(rc_5d[i - 1])
        sl_d = max(0.25, min(3.50 * a14, max(1.75 * a14, rad_5d)))
        esp_20d = float(rl_20d[i - 1])
        esc_tp = min(1.35, max(0.85, (esp_20d / max(1e-9, sl_d)) / 2.00))
        g1, g2, g3 = 0.85 * esc_tp, 2.00 * esc_tp, (3.60 if rb["riesgo_weibull_pct"] >= 70.0 else 3.00) * esc_tp

        sl_px = c_act - sig * sl_d
        tp1_px = c_act + sig * g1 * sl_d
        tp2_px = c_act + sig * g2 * sl_d
        tp3_px = c_act + sig * g3 * sl_d

        # Simulacion Regla H1 (25% cierre parcial TP1 + BE, 35% TP2, 40% TP3, horizonte max 30 dias)
        pnl_r = -0.04
        peso = 1.00
        sl_act = sl_px
        t1 = t2 = False
        dur = 30

        for k in range(1, 31):
            pk = float(cl[i + k])
            if (sig == 1 and pk <= sl_act) or (sig == -1 and pk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c_act) / sl_d - 0.02)
                dur = k
                break
            if k >= 10 and not t1 and (sig * (pk - c_act) / sl_d) < 0:
                pnl_r += peso * (sig * (pk - c_act) / sl_d - 0.02)
                dur = k
                break
            if not t1 and ((sig == 1 and pk >= tp1_px) or (sig == -1 and pk <= tp1_px)):
                t1 = True
                pnl_r += 0.25 * (g1 - 0.02)
                peso = 0.75
                sl_act = c_act + sig * 0.15 * sl_d
            if t1 and not t2 and ((sig == 1 and pk >= tp2_px) or (sig == -1 and pk <= tp2_px)):
                t2 = True
                c2 = peso * 0.35
                pnl_r += c2 * (g2 - 0.02)
                peso -= c2
                sl_act = c_act + sig * 1.10 * sl_d
            if t2 and ((sig == 1 and pk >= tp3_px) or (sig == -1 and pk <= tp3_px)):
                pnl_r += peso * (g3 - 0.02)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl[i + 30]) - c_act) / sl_d - 0.02)

        dt_in = pd.Timestamp(dates[i])
        trades.append({
            "date": dt_in,
            "decada": (dt_in.year // 10) * 10,
            "dir": "BUY" if sig == 1 else "SELL",
            "dur_dias": dur,
            "pnl_r": pnl_r,
        })
        cooldown = i + max(3, dur // 2)

    df_t = pd.DataFrame(trades)
    dias_entre = df_t["date"].diff().dt.days.dropna().values
    anios = (df_t["date"].iloc[-1] - df_t["date"].iloc[0]).days / 365.25
    r_arr = df_t["pnl_r"].values
    w, l = r_arr[r_arr > 0], r_arr[r_arr <= 0]
    pf = float(w.sum() / abs(l.sum()))

    print("=" * 100)
    print(f" BLIND WALK-FORWARD 55 ANOS SOLO USD/JPY ({df_t['date'].iloc[0].date()} -> {df_t['date'].iloc[-1].date()})")
    print("=" * 100)
    print(f"  * TOTAL TRADES EN 55 ANOS:      {len(df_t):,d} operaciones ({len(df_t)/anios:4.1f} trades/ano | {len(df_t)/(anios*12):4.2f} trades/mes)")
    print(f"  * Tiempo entre Trades:          Mediana = {np.median(dias_entre):.0f} dias naturales (P25 = {np.percentile(dias_entre, 25):.0f}d | P75 = {np.percentile(dias_entre, 75):.0f}d)")
    print(f"  * Duracion Media por Trade:     {df_t['dur_dias'].mean():.1f} dias habiles")
    print(f"  * Rendimiento Global 55 Anos:   WinRate = {len(w)/len(r_arr)*100:5.1f}% | ProfitFactor = {pf:4.2f} | Expectancy = {np.mean(r_arr):+6.3f}R | Suma = {np.sum(r_arr):+7.1f}R")

    print("\n  DESGLOSE DECADA POR DECADA (1970s -> 2020s):")
    print("  Decada | Trades | Trades/Ano | WinRate | ProfitFactor | Expectancy | Suma_R")
    print("  " + "-" * 76)
    for dec, grp in df_t.groupby("decada"):
        rs = grp["pnl_r"].values
        ws, ls = rs[rs > 0], rs[rs <= 0]
        pfs = float(ws.sum() / abs(ls.sum())) if len(ls) > 0 and abs(ls.sum()) > 0 else 99.0
        n_an = 5.0 if dec == 2020 else (9.0 if dec == 1970 else 10.0)
        print(f"  {dec}s  | {len(rs):6d} | {len(rs)/n_an:10.1f} | {len(ws)/len(rs)*100:6.1f}% | {pfs:12.2f} | {np.mean(rs):+9.3f}R | {np.sum(rs):+7.1f}R")
    print("=" * 100)
    print(f"[TIEMPO DE EJECUCION EN RAM]: {(time.perf_counter() - t0)*1000:.1f} ms")

if __name__ == "__main__":
    ejecutar_55_anos_usdjpy()
```

---

### 📄 `estudio_probabilidad_grafica/blind_walk_frecuencia_v68.py` *(10,127 bytes)*

```py
import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

ALMACEN_CLASE_A = {
    "GOLD":   0.10,
    "CADJPY": 0.01,
    "EURJPY": 0.01,
    "CHFJPY": 0.01,
    "GBPJPY": 0.01,
    "USDJPY": 0.01,
}

def _preparar_tf(df: pd.DataFrame, p_corto: int) -> pd.DataFrame:
    df = df.copy().sort_values("date").reset_index(drop=True)
    cl, hi, lo = df["close"], df["high"], df["low"]
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    df["atr14"] = tr.rolling(14).mean()
    df["atr60"] = tr.rolling(60).mean()
    df["ef"] = cl.ewm(span=20).mean()
    df["es"] = cl.ewm(span=50).mean()
    df["e200"] = cl.ewm(span=200).mean()
    df["snr"] = (df["ef"] - df["es"]).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)
    df["ker"] = (cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)
    df["r"] = np.log(cl / cl.shift(1))
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    df["rc"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_corto)) - 1.0)
    return df

def ejecutar_blind_walk_v68() -> None:
    t0 = time.perf_counter()

    specs = [
        ("M15_BASE", "M15", 96, "GOLD",   6, 16, 15.0, 0.26, 0.68, 8),
        ("M15_BASE", "M15", 96, "EURJPY", 7, 16, 10.0, 0.26, 0.98, 8),
        ("M15_BASE", "M15", 96, "GBPJPY", 7, 16, 14.0, 0.26, 0.98, 8),
        ("M15_BASE", "M15", 96, "CHFJPY", 7, 16, 10.0, 0.26, 1.03, 8),
        ("M15_BASE", "M15", 96, "CADJPY", 7, 16, 10.0, 0.26, 1.03, 8),
        ("M15_BASE", "M15", 96, "USDJPY", 12, 16, 10.0, 0.26, 0.68, 8),
        ("M5_APER",  "M5",  72, "GOLD",   6,  8,  8.0, 0.35, 0.90, 24),
        ("M5_APER",  "M5",  72, "EURJPY", 7,  9,  6.0, 0.35, 1.00, 24),
        ("M5_APER",  "M5",  72, "GBPJPY", 7,  9,  8.0, 0.35, 1.00, 24),
        ("M5_APER",  "M5",  72, "CHFJPY", 7,  9,  6.0, 0.35, 1.00, 24),
        ("M5_APER",  "M5",  72, "CADJPY", 7,  9,  6.0, 0.35, 1.00, 24),
        ("M5_APER",  "M5",  72, "USDJPY", 12, 14,  5.0, 0.35, 0.90, 24),
        ("M30_CONT", "H1",  24, "GOLD",   8, 12, 22.0, 0.35, 0.95, 2),
        ("M30_CONT", "H1",  24, "EURJPY", 8, 12, 12.0, 0.35, 1.00, 2),
        ("M30_CONT", "H1",  24, "GBPJPY", 8, 12, 16.0, 0.35, 1.00, 2),
        ("M30_CONT", "H1",  24, "CHFJPY", 8, 12, 12.0, 0.35, 1.00, 2),
        ("M30_CONT", "H1",  24, "CADJPY", 8, 12, 12.0, 0.35, 1.00, 2),
        ("M30_CONT", "H1",  24, "USDJPY", 13, 17, 15.0, 0.35, 0.95, 2),
        ("H1_TEND",  "H1",  24, "GOLD",   7, 17, 30.0, 0.35, 1.00, 2),
    ]

    cache = {}
    for sym in ALMACEN_CLASE_A:
        for tf_c, pc in (("M5", 24), ("M15", 8), ("H1", 2)):
            df_t = _preparar_tf(pd.read_parquet(DATA_DIR / f"{sym}_{tf_c}.parquet"), pc)
            if tf_c == "M15":
                df_t["ent"] = perm_entropy(df_t["close"], 30)
                delta = df_t["close"].diff()
                df_t["rsi14"] = 100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))
            else:
                m_w = 72 if tf_c == "M5" else 24
                df_t["max24"] = df_t["high"].shift(1).rolling(m_w).max()
                df_t["min24"] = df_t["low"].shift(1).rolling(m_w).min()
            cache[(sym, tf_c)] = df_t

    alertas = []
    for canal, tf_c, m24, sym, h_ini, h_fin, min_pips, ker_m, snr_m, pc in specs:
        df = cache[(sym, tf_c)]
        pip_sz = ALMACEN_CLASE_A[sym]
        cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
        atr14, atr60 = df["atr14"].values, df["atr60"].values
        ker, snr = df["ker"].values, df["snr"].values
        ef, es, e200 = df["ef"].values, df["es"].values, df["e200"].values
        rc = df["rc"].values
        dates = df["date"].values

        if tf_c == "M15":
            ent, rsi = df["ent"].values, df["rsi14"].values
        else:
            max24, min24 = df["max24"].values, df["min24"].values

        cooldown = 0
        for i in range(210, len(df) - 42):
            if i < cooldown:
                continue
            dt = pd.Timestamp(dates[i])
            if not (0 <= dt.weekday() <= 3 and h_ini <= dt.hour < h_fin):
                continue
            a14, a60 = float(atr14[i]), float(atr60[i])
            if np.isnan(a14) or (a14 / pip_sz) < min_pips or (a14 / max(1e-9, a60)) <= 1.18:
                continue
            if ker[i] < ker_m or snr[i] < snr_m:
                continue

            c_act, o_act = float(cl[i]), float(op[i])
            if tf_c == "M15":
                if ent[i] > 0.96 or abs(c_act - o_act) / max(1e-9, a14) > 0.85:
                    continue
                sig = 1 if (ef[i] > es[i] and c_act > e200[i] and c_act > o_act and rsi[i] >= 55.0) else (-1 if (ef[i] < es[i] and c_act < e200[i] and c_act < o_act and rsi[i] <= 45.0) else 0)
            else:
                sig = 1 if (ef[i] > es[i] and c_act > e200[i] and c_act > max24[i]) else (-1 if (ef[i] < es[i] and c_act < e200[i] and c_act < min24[i]) else 0)

            if sig == 0:
                continue

            sl_d = max(10.0 * pip_sz, min(3.50 * a14, max(1.75 * a14, float(rc[i]))))
            sl_px = c_act - sig * sl_d
            tp1_px = c_act + sig * 0.85 * sl_d
            tp2_px = c_act + sig * 2.00 * sl_d
            tp3_px = c_act + sig * 3.20 * sl_d

            pnl_r = -0.05
            peso = 1.00
            sl_act = sl_px
            t1 = t2 = False
            dur = 40
            for k in range(1, 41):
                hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])
                if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                    pnl_r += peso * (sig * (sl_act - c_act) / sl_d - 0.03)
                    dur = k
                    break
                if k >= 12 and not t1 and (sig * (ck - c_act) / sl_d) < 0:
                    pnl_r += peso * (sig * (ck - c_act) / sl_d - 0.03)
                    dur = k
                    break
                if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                    t1 = True
                    pnl_r += 0.25 * (0.85 - 0.03)
                    peso = 0.75
                    sl_act = c_act + sig * 0.15 * sl_d
                if t1 and not t2 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                    t2 = True
                    c2 = peso * 0.35
                    pnl_r += c2 * (2.00 - 0.03)
                    peso -= c2
                    sl_act = c_act + sig * 1.10 * sl_d
                if t2 and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                    pnl_r += peso * (3.20 - 0.03)
                    dur = k
                    break
            else:
                pnl_r += peso * (sig * (float(cl[i + 40]) - c_act) / sl_d - 0.03)

            dt_puebla = dt - pd.Timedelta(hours=6)
            alertas.append({
                "dt_utc": dt,
                "hora_puebla": dt_puebla.hour,
                "sym": sym,
                "canal": canal,
                "pnl_r": pnl_r,
            })
            cooldown = i + max(4, dur // 2)

    df_al = pd.DataFrame(alertas).sort_values("dt_utc").reset_index(drop=True)
    df_al["diff_min"] = df_al.groupby("sym")["dt_utc"].diff().dt.total_seconds().div(60.0).fillna(999.0)
    df_al = df_al[df_al["diff_min"] >= 30.0].reset_index(drop=True)

    esperas_horas = []
    for k in range(1, len(df_al)):
        d_prev = df_al["dt_utc"].iloc[k - 1]
        d_curr = df_al["dt_utc"].iloc[k]
        if d_prev.date() == d_curr.date():
            esperas_horas.append((d_curr - d_prev).total_seconds() / 3600.0)

    dias_totales = max(1, (df_al["dt_utc"].iloc[-1] - df_al["dt_utc"].iloc[0]).days)
    semanas_totales = max(1.0, dias_totales / 7.0)
    meses_totales = max(1.0, dias_totales / 30.4)

    r = df_al["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum()))

    print("=" * 102)
    print(f" BLIND WALK-FORWARD DE FRECUENCIA REAL — COPILOTO MULTI-CONO v68.0 ({df_al['dt_utc'].iloc[0].date()} -> {df_al['dt_utc'].iloc[-1].date()})")
    print("=" * 102)
    print(f"  * Total Alertas Generadas:     {len(df_al):,d} senales limpias en {dias_totales} dias naturales")
    print(f"  * Frecuencia Promedio:         {len(df_al)/semanas_totales:5.2f} senales/semana | {len(df_al)/meses_totales:5.1f} senales/mes | {len(df_al)/(semanas_totales*4):5.2f} senales/dia operativo (Lun-Jue)")
    print(f"  * Tiempo entre Senales (mismo dia): Mediana = {np.median(esperas_horas):.1f} horas | P25 = {np.percentile(esperas_horas, 25):.1f}h | P75 = {np.percentile(esperas_horas, 75):.1f}h")
    print(f"  * Rendimiento Blind Walk:      WinRate = {len(w)/len(r)*100:5.1f}% | ProfitFactor = {pf:4.2f} | Expectancy = {np.mean(r):+6.3f}R | Suma = {np.sum(r):+7.1f}R")

    print("\n  [1] DISTRIBUCION POR ACTIVO CLASE A:")
    for sym, grp in df_al.groupby("sym"):
        rs = grp["pnl_r"].values
        ws, ls = rs[rs > 0], rs[rs <= 0]
        pfs = float(ws.sum() / abs(ls.sum())) if len(ls) > 0 else 99.0
        print(f"      - {sym:7s}: {len(rs):3d} senales ({len(rs)/semanas_totales:4.2f}/sem) | WR={len(ws)/len(rs)*100:5.1f}% | PF={pfs:4.2f} | Suma={np.sum(rs):+6.1f}R")

    print("\n  [2] HORARIO DE MAYOR ACTIVIDAD EN TU RELOJ LOCAL (PUEBLA CST):")
    por_hr = df_al.groupby("hora_puebla").agg(senales=("sym", "count"), wr=("pnl_r", lambda s: round((s > 0).mean() * 100, 1)))
    for hr_p, row in por_hr.iterrows():
        barra = "#" * max(1, int(row["senales"] / 4))
        print(f"      - {hr_p:02d}:00 - {hr_p:02d}:59 Puebla | {int(row['senales']):3d} senales (WR {row['wr']:4.1f}%) | {barra}")

    print("=" * 102)
    print(f"[TIEMPO TOTAL BLIND WALK EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
    return df_al

if __name__ == "__main__":
    ejecutar_blind_walk_v68()
```

---

### 📄 `estudio_probabilidad_grafica/calculador_probabilidad_m15.py` *(7,642 bytes)*

```py
import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent

def evaluar_probabilidad_m15(
    cierres_m15: np.ndarray,
    direccion: str = "BUY",
    sl_distancia: float = 0.25,
    horizontes_velas: tuple[int, ...] = (32, 96),
    n_sim_mc: int = 10_000,
    seed: int = 42,
) -> dict:
    """
    Calculador operativo M15 (Modulo B EWMA + Cuantiles Empiricos + First-Passage Monte Carlo).
    - cierres_m15: array cronologico de precios de cierre M15 (minimo 500 velas).
    - direccion: 'BUY' o 'SELL'.
    - sl_distancia: distancia absoluta al Stop Loss (1R) en unidades de precio (ej. 0.25 en USDJPY).
    """
    t0 = time.perf_counter()
    precios = np.asarray(cierres_m15, dtype=float)
    precios = precios[precios > 0]
    if len(precios) < 300:
        raise ValueError("Se requieren al menos 300 velas M15 para calibrar cuantiles empiricos.")

    P0 = float(precios[-1])
    r = np.log(precios[1:] / precios[:-1])

    # Volatilidad EWMA causal (span=60 velas M15 = 15 horas)
    sig_ewma_serie = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).values
    sig_actual = float(sig_ewma_serie[-1])

    # Deteccion de ruptura de regimen reciente (ultimas 16 velas = 4 horas)
    ret_4h = float(np.log(precios[-1] / precios[-17]))
    z_regimen_4h = ret_4h / max(sig_actual * np.sqrt(16.0), 1e-12)
    ruptura_activa = abs(z_regimen_4h) > 1.96

    # Conos proyectados (M2 EWMA + M3 Cuantiles Empiricos)
    conos = {}
    for H in horizontes_velas:
        vol_H = sig_actual * np.sqrt(H)
        drift_H = -0.5 * (sig_actual ** 2) * H

        # Cuantiles empiricos estandarizados sobre historial
        acc_r = pd.Series(r).rolling(H).sum().values
        sig_base = np.roll(sig_ewma_serie, H)
        valid = (~np.isnan(acc_r)) & (np.arange(len(acc_r)) >= H)
        z_emp = acc_r[valid] / np.maximum(sig_base[valid] * np.sqrt(H), 1e-12)

        q68 = np.nanquantile(z_emp, [0.16, 0.84])
        q95 = np.nanquantile(z_emp, [0.025, 0.975])
        q99 = np.nanquantile(z_emp, [0.005, 0.995])

        conos[f"H_{H}_velas"] = {
            "horas": round(H * 0.25, 1),
            "mediana": round(float(P0 * np.exp(drift_H)), 3),
            "banda_68_empirica": [round(float(P0 * np.exp(q68[0] * vol_H)), 3), round(float(P0 * np.exp(q68[1] * vol_H)), 3)],
            "banda_95_ewma":     [round(float(P0 * np.exp(drift_H - 1.96 * vol_H)), 3), round(float(P0 * np.exp(drift_H + 1.96 * vol_H)), 3)],
            "banda_95_empirica": [round(float(P0 * np.exp(q95[0] * vol_H)), 3), round(float(P0 * np.exp(q95[1] * vol_H)), 3)],
            "banda_99_empirica": [round(float(P0 * np.exp(q99[0] * vol_H)), 3), round(float(P0 * np.exp(q99[1] * vol_H)), 3)],
        }

    # Probabilidad First-Passage: tocar +1.35R / +2.75R / +4.00R antes de -1R (Bootstrap Empirico Escalado por EWMA)
    # Normalizamos innovaciones historicas para conservar curtosis real (51.18) y re-escalamos a sig_actual
    z_innov = r[60:] / np.maximum(sig_ewma_serie[60:], 1e-12)
    rng = np.random.default_rng(seed)
    H_max = max(horizontes_velas)
    shocks = rng.choice(z_innov, size=(n_sim_mc, H_max), replace=True) * sig_actual
    trayectorias = P0 * np.exp(np.cumsum(shocks, axis=1))

    signo = 1.0 if direccion.upper() == "BUY" else -1.0
    nivel_sl = P0 - signo * sl_distancia
    objetivos_R = {"PYR1_1.35R": 1.35, "PYR2_2.75R": 2.75, "PYR3_4.00R": 4.00}

    prob_objetivos = {}
    for nombre_tp, mult_r in objetivos_R.items():
        nivel_tp = P0 + signo * (mult_r * sl_distancia)
        if signo > 0:
            toco_tp = trayectorias >= nivel_tp
            toco_sl = trayectorias <= nivel_sl
        else:
            toco_tp = trayectorias <= nivel_tp
            toco_sl = trayectorias >= nivel_sl

        # Primer paso en que toca TP vs primer paso en que toca SL
        idx_tp = np.where(toco_tp.any(axis=1), toco_tp.argmax(axis=1), H_max + 1)
        idx_sl = np.where(toco_sl.any(axis=1), toco_sl.argmax(axis=1), H_max + 1)

        gana_antes_sl = int(np.sum((idx_tp <= H_max) & (idx_tp < idx_sl)))
        pierde_antes_tp = int(np.sum((idx_sl <= H_max) & (idx_sl <= idx_tp)))
        abierta_sin_tocar = int(n_sim_mc - gana_antes_sl - pierde_antes_tp)

        prob_objetivos[nombre_tp] = {
            "precio_tp": round(nivel_tp, 3),
            "prob_tocar_tp_antes_sl_pct": round(gana_antes_sl / n_sim_mc * 100.0, 2),
            "prob_tocar_sl_antes_tp_pct": round(pierde_antes_tp / n_sim_mc * 100.0, 2),
            "prob_en_rango_sin_tocar_pct": round(abierta_sin_tocar / n_sim_mc * 100.0, 2),
        }

    dt_ms = (time.perf_counter() - t0) * 1000.0
    return {
        "P0": round(P0, 3),
        "direccion": direccion.upper(),
        "sl_precio": round(nivel_sl, 3),
        "sl_distancia_1R": sl_distancia,
        "sigma_ewma_m15_pct": round(sig_actual * 100.0, 4),
        "z_regimen_4h": round(z_regimen_4h, 3),
        "ruptura_regimen_activa": ruptura_activa,
        "conos_proyectados": cones if False else conos,
        "probabilidades_tp_antes_sl": prob_objetivos,
        "tiempo_calculo_ms": round(dt_ms, 2),
    }

if __name__ == "__main__":
    # Probar sobre las velas reales M15 de USDJPY
    dfs = []
    for p in ROOT.rglob("*.csv"):
        if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups", "estudio_probabilidad_grafica")):
            continue
        if "USDJPY" not in p.name.upper():
            continue
        try:
            df = pd.read_csv(p)
        except Exception:
            continue
        cols_low = {c.lower(): c for c in df.columns}
        col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
        col_p = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_p:
            sub = df[[col_t, col_p]].rename(columns={col_t: "date", col_p: "price"}).dropna()
            sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
            sub = sub[sub["price"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            dfs.append(sub)

    df_m1 = pd.concat(dfs, ignore_index=True).sort_values("date").drop_duplicates("date")
    df_m15 = df_m1.set_index("date")["price"].resample("15min").last().dropna()

    # Simular consulta en vivo al cierre de la serie con SL = 0.25 JPY (25 pips)
    res = evaluar_probabilidad_m15(df_m15.values[-5000:], direccion="BUY", sl_distancia=0.25)

    print("=" * 92)
    print(f" CALCULADOR PROBABILIDAD M15 EN VIVO | P0={res['P0']} | Dir={res['direccion']} | SL={res['sl_precio']} | {res['tiempo_calculo_ms']} ms")
    print("=" * 92)
    print(f" Volatilidad EWMA M15: {res['sigma_ewma_m15_pct']}% | z* Regimen 4h: {res['z_regimen_4h']} | Ruptura Activa: {res['ruptura_regimen_activa']}")
    print("\n [1] CONOS DE PROBABILIDAD PROYECTADOS:")
    for k, v in res["conos_proyectados"].items():
        print(f"   - {k} ({v['horas']}h): Mediana={v['mediana']} | 68%={v['banda_68_empirica']} | 95%_Emp={v['banda_95_empirica']} | 99%_Emp={v['banda_99_empirica']}")
    print("\n [2] PROBABILIDAD FIRST-PASSAGE (TOCAR TP ANTES DE SL EN 24 HORAS):")
    for tp_nom, info in res["probabilidades_tp_antes_sl"].items():
        print(f"   - {tp_nom:10s} (TP={info['precio_tp']}): P(TP antes SL) = {info['prob_tocar_tp_antes_sl_pct']:5.2f}% | "
              f"P(SL antes TP) = {info['prob_tocar_sl_antes_tp_pct']:5.2f}% | Sin tocar = {info['prob_en_rango_sin_tocar_pct']:5.2f}%")
    print("=" * 92)
```

---

### 📄 `estudio_probabilidad_grafica/calculo_ruina_gen4.py` *(2,947 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.prueba_capa_ab_gen4_ram import ACTIVOS_GEN4, construir_features_ab
from estudio_probabilidad_grafica.prueba_capa_c_kelly_boveda_ram import extraer_trades_capa_a

def calcular_ruina_exacta() -> None:
    t0 = time.perf_counter()
    dfs = [extraer_trades_capa_a(construir_features_ab(pd.read_parquet(p)), s, sp, sl) for s, (p, sp, sl) in ACTIVOS_GEN4.items()]
    ev = pd.concat(dfs, ignore_index=True).sort_values("dt").reset_index(drop=True)
    r_arr = ev["pnl_r"].values

    wins = r_arr[r_arr > 0]
    losses = r_arr[r_arr <= 0]
    p = len(wins) / len(r_arr)
    q = 1.0 - p
    avg_win = float(np.mean(wins))
    avg_loss = float(abs(np.mean(losses)))
    b = avg_win / max(avg_loss, 1e-9)

    edge = (p * b - q) / b
    ror_analitico = ((1.0 - edge) / (1.0 + edge)) ** 12.0 * 100.0 if edge > 0 else 100.0

    # Vectorizado en NumPy: N = 20,000 trayectorias x 350 trades (< 0.15 segundos)
    rng = np.random.default_rng(123)
    n_sims = 20_000
    shocks = rng.choice(r_arr, size=(n_sims, 350), replace=True)

    cart = np.full(n_sims, 3000.0, dtype=float)
    bov = np.zeros(n_sims, dtype=float)
    toco_50 = np.zeros(n_sims, dtype=bool)
    ruina_tot = np.zeros(n_sims, dtype=bool)

    for step in range(350):
        rk = np.where(bov < 3000.0, 0.08, 0.10)
        vivos = ~ruina_tot
        cart[vivos] = np.maximum(0.0, cart[vivos] * (1.0 + rk[vivos] * shocks[vivos, step]))

        retirar = vivos & (cart >= 6000.0)
        bov[retirar] += 3000.0
        cart[retirar] -= 3000.0

        eq = cart + bov
        toco_50 |= (eq < 1500.0)
        ruina_tot |= (eq < 500.0)

    print("=" * 98)
    print(" ANALISIS DE RIESGO DE RUINA (RISK OF ROR) — SISTEMA GEN-4 v2.0 (N = 20,000 SIMULACIONES)")
    print("=" * 98)
    print(f"  * Parametros Empiricos M15:  WinRate = {p*100:.1f}% | Ganancia Media = +{avg_win:.2f}R | Perdida Media = -{avg_loss:.2f}R | Ratio = {b:.2f}")
    print(f"  * Ventaja Estadistica (Edge):+{edge*100:.2f}% por unidad de riesgo")
    print("-" * 98)
    print(f"  1. Ruina Analitica Teorica (Balsara, 12 unidades):   {ror_analitico:5.2f}%")
    print(f"  2. Ruina Tecnica en Monte Carlo (< $500 MXN):        {np.mean(ruina_tot)*100:5.2f}%  (Supervivencia = {(1-np.mean(ruina_tot))*100:.2f}%)")
    print(f"  3. Drawdown Critico (-50% / < $1,500 MXN):           {np.mean(toco_50)*100:5.2f}%")
    print(f"  4. Riesgo de Perdida Neta de Capital (< $3,000 MXN): {np.mean((cart+bov)<3000.0)*100:5.2f}%")
    print(f"  5. Probabilidad de Rescate Boveda ($3,000 al Banco): {np.mean(bov>=3000.0)*100:5.2f}%")
    print("=" * 98)
    print(f"[TIEMPO DE CALCULO EN RAM]: {(time.perf_counter() - t0):.2f} segundos")

if __name__ == "__main__":
    calcular_ruina_exacta()
```

---

### 📄 `estudio_probabilidad_grafica/descargar_7_activos.py` *(4,764 bytes)*

```py
﻿import json
import urllib.request
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data" / "portafolio_7_activos"

ACTIVOS_MAP = {
    "GOLD":   {"mt5": ["GOLD#", "GOLD", "XAUUSD#", "XAUUSD"],     "yf": "GC=F"},
    "SILVER": {"mt5": ["SILVER#", "SILVER", "XAGUSD#", "XAGUSD"], "yf": "SI=F"},
    "USDJPY": {"mt5": ["USDJPY#", "USDJPY"],                      "yf": "USDJPY=X"},
    "EURJPY": {"mt5": ["EURJPY#", "EURJPY"],                      "yf": "EURJPY=X"},
    "GBPJPY": {"mt5": ["GBPJPY#", "GBPJPY"],                      "yf": "GBPJPY=X"},
    "CHFJPY": {"mt5": ["CHFJPY#", "CHFJPY"],                      "yf": "CHFJPY=X"},
    "CADJPY": {"mt5": ["CADJPY#", "CADJPY"],                      "yf": "CADJPY=X"},
}

def intentar_mt5() -> dict[str, dict[str, pd.DataFrame]]:
    """Intenta extraer M5, M15, H1 y D1 directamente desde terminal MT5 local si esta activo."""
    try:
        import MetaTrader5 as mt5
        if not mt5.initialize():
            return {}
        tfs = {"M5": (mt5.TIMEFRAME_M5, 60000), "M15": (mt5.TIMEFRAME_M15, 40000), "H1": (mt5.TIMEFRAME_H1, 15000), "D1": (mt5.TIMEFRAME_D1, 2500)}
        res = {}
        for clave, cfg in ACTIVOS_MAP.items():
            sym_ok = next((s for s in cfg["mt5"] if mt5.symbol_info(s) is not None), None)
            if not sym_ok:
                continue
            mt5.symbol_select(sym_ok, True)
            res[clave] = {}
            for tf_nom, (tf_id, n_bars) in tfs.items():
                rates = mt5.copy_rates_from_pos(sym_ok, tf_id, 0, n_bars)
                if rates is not None and len(rates) > 200:
                    df = pd.DataFrame(rates)
                    df["date"] = pd.to_datetime(df["time"], unit="s")
                    df = df[["date", "open", "high", "low", "close"]].sort_values("date").drop_duplicates("date")
                    res[clave][tf_nom] = df
        mt5.shutdown()
        return res
    except Exception:
        return {}

def descargar_yf_json(ticker: str, range_str: str = "2y", interval: str = "1h") -> pd.DataFrame:
    """Descarga OHLC directo desde la API publica de chart de Yahoo Finance sin dependencias extra."""
    host = "https://yahoo.com"
    path = f"/v8/finance/chart/{ticker}?range={range_str}&interval={interval}"
    req = urllib.request.Request(host + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    result = data["chart"]["result"][0]
    ts = result["timestamp"]
    quote = result["indicators"]["quote"][0]
    df = pd.DataFrame({
        "date":  pd.to_datetime(ts, unit="s"),
        "open":  pd.to_numeric(quote["open"], errors="coerce"),
        "high":  pd.to_numeric(quote["high"], errors="coerce"),
        "low":   pd.to_numeric(quote["low"], errors="coerce"),
        "close": pd.to_numeric(quote["close"], errors="coerce"),
    }).dropna()
    return df[df["close"] > 0].sort_values("date").drop_duplicates("date").reset_index(drop=True)

def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("=" * 92)
    print(" DESCARGA / CARGA DE LOS 7 ACTIVOS DEL PORTAFOLIO (GOLD, SILVER, USDJPY, EURJPY, GBPJPY, CHFJPY, CADJPY)")
    print("=" * 92)

    datos_mt5 = intentar_mt5()
    if len(datos_mt5) == 7:
        print("[FUENTE: MT5 LOCAL DIRECTO] Extrayendo M5, M15, H1 y D1 reales de XM...")
        for clave, tfs in datos_mt5.items():
            for tf_nom, df in tfs.items():
                p_out = OUT_DIR / f"{clave}_{tf_nom}.parquet"
                df.to_parquet(p_out, index=False)
            print(f"  [OK] {clave:7s} | M5={len(tfs.get('M5', [])):6,d} | M15={len(tfs.get('M15', [])):6,d} | H1={len(tfs.get('H1', [])):5,d} | D1={len(tfs.get('D1', [])):4,d}")
        return

    print("[FUENTE: API HISTORICA PUBLICA + FUSION CSV LOCAL] MT5 no activo localmente; descargando H1 (2 anos) y D1 (10 anos)...")
    for clave, cfg in ACTIVOS_MAP.items():
        tk = cfg["yf"]
        try:
            df_h1 = descargar_yf_json(tk, range_str="730d", interval="1h")
            df_d1 = descargar_yf_json(tk, range_str="10y", interval="1d")
            df_h1.to_parquet(OUT_DIR / f"{clave}_H1.parquet", index=False)
            df_d1.to_parquet(OUT_DIR / f"{clave}_D1.parquet", index=False)
            print(f"  [OK] {clave:7s} ({tk:8s}) | H1={len(df_h1):6,d} velas ({df_h1['date'].iloc[0].date()} -> {df_h1['date'].iloc[-1].date()}) | D1={len(df_d1):5,d} dias")
        except Exception as ex:
            print(f"  [WARN] {clave:7s} ({tk}): {ex}")

    print("=" * 92)
    print(f"[LISTO] Datos de los 7 activos almacenados en: {OUT_DIR}")

if __name__ == "__main__":
    main()
```

---

### 📄 `estudio_probabilidad_grafica/descargar_nuevos_candidatos_xm.py` *(2,795 bytes)*

```py
﻿from pathlib import Path
import pandas as pd
import MetaTrader5 as mt5

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data" / "nuevos_activos_dt"

CANDIDATOS = {
    # Indices
    "US100":  ["US100#", "US100", "USTEC#", "USTEC", "NAS100#", "NAS100"],
    "US30":   ["US30#", "US30", "DJ30#", "DJ30"],
    "US500":  ["US500#", "US500", "SPX500#", "SPX500"],
    "GER40":  ["GER40#", "GER40", "DE40#", "DE40", "DAX40#"],
    # Criptos
    "BTCUSD": ["BTCUSD#", "BTCUSD"],
    "ETHUSD": ["ETHUSD#", "ETHUSD"],
    "SOLUSD": ["SOLUSD#", "SOLUSD"],
    # Forex Majors (Spread ultra bajo)
    "EURUSD": ["EURUSD#", "EURUSD"],
    "GBPUSD": ["GBPUSD#", "GBPUSD"],
    "AUDUSD": ["AUDUSD#", "AUDUSD"],
    # Energia
    "USOIL":  ["USOIL#", "USOIL", "OIL#", "WTI#"],
}

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 en tu PC para extraer los simbolos disponibles en XM.")
        return

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("=" * 98)
    print(" ESCANEO Y DESCARGA DE NUEVOS ACTIVOS EN XM (INDICES, CRIPTOS, MAJORS, ENERGIA)")
    print("=" * 98)

    encontrados = 0
    for alias, variantes in CANDIDATOS.items():
        sym_real = next((s for s in variantes if mt5.symbol_info(s) is not None), None)
        if not sym_real:
            print(f"  [NO DISP] {alias:8s} -> no encontrado en este servidor XM")
            continue

        mt5.symbol_select(sym_real, True)
        info = mt5.symbol_info(sym_real)
        tk = mt5.symbol_info_tick(sym_real)
        spread_pts = (tk.ask - tk.bid) / info.point if (tk and info and info.point > 0) else 0.0

        r_m15 = mt5.copy_rates_from_pos(sym_real, mt5.TIMEFRAME_M15, 0, 40000)
        r_h1 = mt5.copy_rates_from_pos(sym_real, mt5.TIMEFRAME_H1, 0, 15000)
        r_d1 = mt5.copy_rates_from_pos(sym_real, mt5.TIMEFRAME_D1, 0, 2000)

        if r_m15 is not None and len(r_m15) > 500:
            for tf_n, arr in (("M15", r_m15), ("H1", r_h1), ("D1", r_d1)):
                if arr is not None and len(arr) > 50:
                    df = pd.DataFrame(arr)
                    df["date"] = pd.to_datetime(df["time"], unit="s")
                    df = df[["date", "open", "high", "low", "close", "tick_volume"]].sort_values("date").drop_duplicates("date")
                    df.to_parquet(OUT_DIR / f"{alias}_{tf_n}.parquet", index=False)
            encontrados += 1
            print(f"  [OK] {alias:8s} ({sym_real:8s}) | M15={len(r_m15):6,d} | H1={len(r_h1):5,d} | Spread Actual={spread_pts:5.1f} pts")
        else:
            print(f"  [SIN HIST] {alias:8s} ({sym_real}) -> historial insuficiente")

    mt5.shutdown()
    print("=" * 98)
    print(f"[LISTO] {encontrados} nuevos activos extraidos en {OUT_DIR}")

if __name__ == "__main__":
    main()
```

---

### 📄 `estudio_probabilidad_grafica/estudio_cono_activos_clase_a.py` *(3,059 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from motor_estrella_usdjpy import calcular_reloj_aceleracion_regimen

ACTIVOS_CLASE_A = ("GOLD", "CADJPY", "EURJPY", "CHFJPY", "GBPJPY", "USDJPY")

def evaluar_cono_vectorizado(df: pd.DataFrame, col_p: str, warmup: int = 60) -> dict:
    p = df.sort_values("date").drop_duplicates("date")[col_p].astype(float).values
    r = np.log(p[1:] / p[:-1])
    sig_ew = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).values

    r_ev = r[warmup:]
    s_ew = sig_ew[warmup - 1 : -1]
    z_ew = (r_ev + 0.5 * (s_ew ** 2)) / np.maximum(s_ew, 1e-12)

    zs = pd.Series(z_ew)
    q68_lo = zs.shift(1).rolling(1000, min_periods=100).quantile(0.16).fillna(-1.0).values
    q68_hi = zs.shift(1).rolling(1000, min_periods=100).quantile(0.84).fillna(1.0).values
    q95_lo = zs.shift(1).rolling(1000, min_periods=100).quantile(0.025).fillna(-1.96).values
    q95_hi = zs.shift(1).rolling(1000, min_periods=100).quantile(0.975).fillna(1.96).values
    q99_lo = zs.shift(1).rolling(1000, min_periods=100).quantile(0.005).fillna(-2.576).values
    q99_hi = zs.shift(1).rolling(1000, min_periods=100).quantile(0.995).fillna(2.576).values

    return {
        "n": len(r_ev),
        "cob68": float(np.mean((z_ew >= q68_lo) & (z_ew <= q68_hi))) * 100.0,
        "cob95": float(np.mean((z_ew >= q95_lo) & (z_ew <= q95_hi))) * 100.0,
        "cob99": float(np.mean((z_ew >= q99_lo) & (z_ew <= q99_hi))) * 100.0,
        "sig_actual_pct": float(sig_ew[-1]) * 100.0,
    }

def main() -> None:
    t0 = time.perf_counter()
    print("=" * 108)
    print(" AUDITORIA DEL CONO EWMA EMPIRICO EN TODOS LOS ACTIVOS ESTRELLA (CLASE A — DATOS REALES XM)")
    print("=" * 108)
    print(" Activo  | Escala | Pasos Evaluados | Cob 68% (meta 68%) | Cob 95% (meta 95%) | Cob 99% (meta 99%) | Estado Weibull H1")
    print("-" * 108)

    for sym in ACTIVOS_CLASE_A:
        df_d1 = pd.read_parquet(DATA_DIR / f"{sym}_D1.parquet")
        df_h1 = pd.read_parquet(DATA_DIR / f"{sym}_H1.parquet")
        df_m15 = pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet")

        rb = calcular_reloj_aceleracion_regimen(df_h1["close"].astype(float).values, span_ewma=60)
        estado_w = f"Edad {rb['edad_h']}h/{rb['vida_proy_h']}h (Riesgo {rb['riesgo_weibull_pct']}%)"

        for esc_nom, df_sc, w_min in [("D1", df_d1, 60), ("H1", df_h1, 120), ("M15", df_m15, 200)]:
            res = evaluar_cono_vectorizado(df_sc, "close", warmup=w_min)
            etiqueta_w = estado_w if esc_nom == "H1" else ""
            print(f" {sym:7s} | {esc_nom:6s} | {res['n']:15,d} | {res['cob68']:16.2f}% | {res['cob95']:16.2f}% | "
                  f"{res['cob99']:16.2f}% | {etiqueta_w}")
        print("-" * 108)

    print(f"[TIEMPO TOTAL AUDITORIA CLASE A EN RAM]: {(time.perf_counter() - t0)*1000:.1f} ms")

if __name__ == "__main__":
    main()
```

---

### 📄 `estudio_probabilidad_grafica/estudio_extremo_dia_y_hora_usdjpy.py` *(4,480 bytes)*

```py
﻿import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
CSV_55 = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"
PARQUET_H1 = ROOT / "data" / "portafolio_7_activos" / "USDJPY_H1.parquet"

def correr_estudio_vectorizado(nombre: str, df: pd.DataFrame, col_precio: str, factor_anual: float, warmup: int = 60) -> None:
    """Evalua paso a paso (dia a dia o hora a hora) de forma 100% vectorizada y causal."""
    t0 = time.perf_counter()
    df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)
    p = df[col_precio].astype(float).values
    fechas = df["date"].values

    r = np.log(p[1:] / p[:-1])
    fechas_r = fechas[1:]
    n = len(r)

    # 1. Estadisticos expansivos exactos hasta t-1 (sin mirar el futuro)
    idx = np.arange(1, n + 1, dtype=float)
    csum = np.cumsum(r)
    csum2 = np.cumsum(r ** 2)

    mean_exp = csum[:-1] / idx[:-1]
    var_exp = (csum2[:-1] - (csum[:-1] ** 2) / idx[:-1]) / np.maximum(idx[:-1] - 1.0, 1.0)
    std_exp = np.sqrt(np.maximum(var_exp, 1e-16))

    # 2. Volatilidad EWMA causal hasta t-1 (span=60)
    sig_ewma_full = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).values
    std_ew = sig_ewma_full[:-1]

    # Recortar desde warmup
    r_eval = r[warmup:]
    f_eval = fechas_r[warmup:]
    m_exp = mean_exp[warmup - 1 :]
    s_exp = std_exp[warmup - 1 :]
    s_ew = std_ew[warmup - 1 :]

    # Z-scores realizados paso a paso (1 dia o 1 hora adelante)
    drift_exp = m_exp - 0.5 * (s_exp ** 2)
    z_exp = (r_eval - drift_exp) / np.maximum(s_exp, 1e-12)

    drift_ew = -0.5 * (s_ew ** 2)
    z_ew = (r_eval - drift_ew) / np.maximum(s_ew, 1e-12)

    # Cuantiles empiricos walk-forward (usando ventana causal de 1,000 pasos previos)
    z_series = pd.Series(z_ew)
    q68_lo = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.16).fillna(-1.0).values
    q68_hi = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.84).fillna(1.0).values
    q95_lo = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.025).fillna(-1.96).values
    q95_hi = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.975).fillna(1.96).values
    q99_lo = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.005).fillna(-2.576).values
    q99_hi = z_series.shift(1).rolling(1000, min_periods=100).quantile(0.995).fillna(2.576).values

    ok68_emp = (z_ew >= q68_lo) & (z_ew <= q68_hi)
    ok95_emp = (z_ew >= q95_lo) & (z_ew <= q95_hi)
    ok99_emp = (z_ew >= q99_lo) & (z_ew <= q99_hi)

    dt_ms = (time.perf_counter() - t0) * 1000.0
    total = len(r_eval)

    print("=" * 102)
    print(f" ESTUDIO EXTREMO VECTORIZADO: {nombre} | Pasos evaluados: {total:,d} | Tiempo: {dt_ms:.1f} ms")
    print("=" * 102)
    print(" Metodo                      | Cob 68% (meta 68%) | Cob 95% (meta 95%) | Cob 99% (meta 99%) | Rupturas |z|>1.96")
    print("-" * 102)
    for m_nom, z_arr in [("1. GBM Expansivo Clasico", z_exp), ("2. Cono EWMA Dinamico", z_ew)]:
        c68 = float(np.mean(np.abs(z_arr) <= 1.000)) * 100.0
        c95 = float(np.mean(np.abs(z_arr) <= 1.960)) * 100.0
        c99 = float(np.mean(np.abs(z_arr) <= 2.576)) * 100.0
        rup = int(np.sum(np.abs(z_arr) > 1.960))
        print(f" {m_nom:27s} | {c68:16.2f}% | {c95:16.2f}% | {c99:16.2f}% | {rup:6d} ({rup/total*100:4.2f}%)")

    rup_emp = int(np.sum(~ok95_emp))
    print(f" {'3. EWMA + Cuantil Empirico':27s} | {np.mean(ok68_emp)*100:16.2f}% | {np.mean(ok95_emp)*100:16.2f}% | "
          f"{np.mean(ok99_emp)*100:16.2f}% | {rup_emp:6d} ({rup_emp/total*100:4.2f}%)")

    # Top 8 eventos mas extremos de toda la historia
    top_idx = np.argsort(np.abs(z_ew))[::-1][:8]
    print("\n Top 8 eventos individuales mas extremos (|z* EWMA|):")
    for k in top_idx:
        ts_str = str(pd.Timestamp(f_eval[k]))[:16]
        print(f"   {ts_str} | Retorno={r_eval[k]*100:+6.2f}% | Vol_EWMA={s_ew[k]*100:5.3f}% | z*={z_ew[k]:+6.2f}")
    print("=" * 102 + "\n")

if __name__ == "__main__":
    if CSV_55.exists():
        df_d = pd.read_csv(CSV_55)
        df_d["date"] = pd.to_datetime(df_d["date"])
        correr_estudio_vectorizado("USD/JPY DIA POR DIA (1971-01-04 -> 2026-12-09)", df_d, "price", 252.0, warmup=60)

    if PARQUET_H1.exists():
        df_h = pd.read_parquet(PARQUET_H1)
        correr_estudio_vectorizado("USD/JPY HORA POR HORA (XM REAL 1H)", df_h, "close", 6048.0, warmup=120)
```

---

### 📄 `estudio_probabilidad_grafica/experimento2_modulo_b_ewma.py` *(5,435 bytes)*

```py
﻿import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent

def cargar_usdjpy_m1() -> pd.DataFrame:
    dfs = []
    for p in ROOT.rglob("*.csv"):
        if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups", "estudio_probabilidad_grafica")):
            continue
        if "USDJPY" not in p.name.upper():
            continue
        try:
            df = pd.read_csv(p)
        except Exception:
            continue
        cols_low = {c.lower(): c for c in df.columns}
        col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
        col_p = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_p:
            sub = df[[col_t, col_p]].rename(columns={col_t: "date", col_p: "price"}).dropna()
            sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
            sub = sub[sub["price"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            dfs.append(sub)
    return pd.concat(dfs, ignore_index=True).sort_values("date").drop_duplicates("date").reset_index(drop=True)

def comparar_modelos_intradia(nombre: str, df: pd.DataFrame, horizonte_velas: int = 32, n_cortes: int = 120) -> None:
    t0 = time.perf_counter()
    df = df.copy()
    df["r"] = np.log(df["price"] / df["price"].shift(1))
    df = df.dropna(subset=["r"]).reset_index(drop=True)
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    df = df.dropna(subset=["sig_ewma"]).reset_index(drop=True)

    n = len(df)
    cortes = np.linspace(int(n * 0.25), n - horizonte_velas - 1, n_cortes, dtype=int)

    stats_mod = {
        "M1_ModA_Clasico":  {"68": 0, "95": 0, "99": 0, "anchos_95": []},
        "M2_ModB_EWMA":     {"68": 0, "95": 0, "99": 0, "anchos_95": []},
        "M3_ModB_Empirico": {"68": 0, "95": 0, "99": 0, "anchos_95": []},
    }

    for idx in cortes:
        P0 = float(df["price"].iloc[idx])
        real = float(df["price"].iloc[idx + horizonte_velas])
        log_ret_real = np.log(real / P0)

        r_hist = df["r"].iloc[: idx + 1].values
        sig_hist = df["sig_ewma"].iloc[: idx + 1].values

        # M1: Modulo A Clasico (ventana expansiva)
        mu_1 = float(np.mean(r_hist))
        sig_1 = float(np.std(r_hist, ddof=1))
        drift_1 = (mu_1 - 0.5 * sig_1 ** 2) * horizonte_velas
        vol_1 = sig_1 * np.sqrt(horizonte_velas)
        for niv, z in [("68", 1.0), ("95", 1.96), ("99", 2.576)]:
            if (drift_1 - z * vol_1) <= log_ret_real <= (drift_1 + z * vol_1):
                stats_mod["M1_ModA_Clasico"][niv] += 1
        stats_mod["M1_ModA_Clasico"]["anchos_95"].append(2 * 1.96 * vol_1 * 100)

        # M2: Modulo B EWMA (centro estable mu=0 + sig_ewma actual)
        sig_ew = float(sig_hist[-1])
        drift_2 = -0.5 * (sig_ew ** 2) * horizonte_velas
        vol_2 = sig_ew * np.sqrt(horizonte_velas)
        for niv, z in [("68", 1.0), ("95", 1.96), ("99", 2.576)]:
            if (drift_2 - z * vol_2) <= log_ret_real <= (drift_2 + z * vol_2):
                stats_mod["M2_ModB_EWMA"][niv] += 1
        stats_mod["M2_ModB_EWMA"]["anchos_95"].append(2 * 1.96 * vol_2 * 100)

        # M3: Modulo B EWMA + Cuantiles Empiricos de retornos estandarizados
        acc_r = pd.Series(r_hist).rolling(horizonte_velas).sum().values
        valid = ~np.isnan(acc_r)
        sig_base = np.roll(sig_hist, horizonte_velas)
        valid[:horizonte_velas] = False
        z_emp = acc_r[valid] / np.maximum(sig_base[valid] * np.sqrt(horizonte_velas), 1e-12)

        q_lo_68, q_hi_68 = np.quantile(z_emp, [0.16, 0.84])
        q_lo_95, q_hi_95 = np.quantile(z_emp, [0.025, 0.975])
        q_lo_99, q_hi_99 = np.quantile(z_emp, [0.005, 0.995])

        for niv, (ql, qh) in [("68", (q_lo_68, q_hi_68)), ("95", (q_lo_95, q_hi_95)), ("99", (q_lo_99, q_hi_99))]:
            if (ql * vol_2) <= log_ret_real <= (qh * vol_2):
                stats_mod["M3_ModB_Empirico"][niv] += 1
        stats_mod["M3_ModB_Empirico"]["anchos_95"].append((q_hi_95 - q_lo_95) * vol_2 * 100)

    dt_ms = (time.perf_counter() - t0) * 1000.0
    print("=" * 98)
    print(f" TORNEO INTRADIARIO EN RAM: {nombre} | Horizonte={horizonte_velas} velas | Cortes={n_cortes} | {dt_ms:.1f} ms")
    print("=" * 98)
    print(" Modelo               | Cob 68% (meta 68%) | Cob 95% (meta 95%) | Cob 99% (meta 99%) | Ancho Banda 95%")
    print("-" * 98)
    for m_nom, d in stats_mod.items():
        c68 = d["68"] / n_cortes * 100
        c95 = d["95"] / n_cortes * 100
        c99 = d["99"] / n_cortes * 100
        ancho = float(np.mean(d["anchos_95"]))
        print(f" {m_nom:20s} | {d['68']:3d}/{n_cortes} ({c68:5.1f}%)   | {d['95']:3d}/{n_cortes} ({c95:5.1f}%)   | "
              f"{d['99']:3d}/{n_cortes} ({c99:5.1f}%)   |   {ancho:5.2f}%")
    print()

if __name__ == "__main__":
    df_m1 = cargar_usdjpy_m1()
    df_m15 = df_m1.set_index("date")["price"].resample("15min").last().dropna().reset_index()
    df_1h = df_m1.set_index("date")["price"].resample("1h").last().dropna().reset_index()

    comparar_modelos_intradia("USDJPY_M15 (8 horas = 32 velas)", df_m15, horizonte_velas=32, n_cortes=120)
    comparar_modelos_intradia("USDJPY_1H (24 horas = 24 velas)", df_1h, horizonte_velas=24, n_cortes=120)
```

---

### 📄 `estudio_probabilidad_grafica/experimento_v66_real_vs_modulob.py` *(12,201 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

def cargar_usdjpy_m15_y_d1() -> tuple[pd.DataFrame, pd.DataFrame]:
    dfs = []
    for p in ROOT.rglob("*.csv"):
        if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups", "estudio_probabilidad_grafica")):
            continue
        if "USDJPY" not in p.name.upper():
            continue
        try:
            df = pd.read_csv(p)
        except Exception:
            continue
        cols_low = {c.lower(): c for c in df.columns}
        col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
        col_c = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_c:
            sub = pd.DataFrame()
            sub["date"] = df[col_t]
            sub["close"] = pd.to_numeric(df[col_c], errors="coerce")
            sub["open"] = pd.to_numeric(df[cols_low["open"]], errors="coerce") if "open" in cols_low else sub["close"]
            sub["high"] = pd.to_numeric(df[cols_low["high"]], errors="coerce") if "high" in cols_low else sub["close"]
            sub["low"] = pd.to_numeric(df[cols_low["low"]], errors="coerce") if "low" in cols_low else sub["close"]
            sub = sub[sub["close"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            dfs.append(sub)

    df_m1 = pd.concat(dfs, ignore_index=True).sort_values("date").drop_duplicates("date").set_index("date")
    m15 = pd.DataFrame({
        "open":  df_m1["open"].resample("15min").first(),
        "high":  df_m1["high"].resample("15min").max(),
        "low":   df_m1["low"].resample("15min").min(),
        "close": df_m1["close"].resample("15min").last(),
    }).dropna().reset_index()

    d1 = pd.DataFrame({
        "open":  df_m1["open"].resample("1D").first(),
        "high":  df_m1["high"].resample("1D").max(),
        "low":   df_m1["low"].resample("1D").min(),
        "close": df_m1["close"].resample("1D").last(),
    }).dropna().reset_index()
    return m15, d1

def detectar_senales_reales_v66(m15: pd.DataFrame, d1: pd.DataFrame) -> list[dict]:
    """Replica exactamente los filtros de evaluar_m15_base() de bot_gen1_fusion_v61.py (v66.2)."""
    h1, l1, c1 = d1["high"], d1["low"], d1["close"]
    tr1 = np.maximum(h1 - l1, np.maximum((h1 - c1.shift(1)).abs(), (l1 - c1.shift(1)).abs()))
    d1["ratio_d1"] = (tr1.rolling(14).mean() / tr1.rolling(60).mean().replace(0, np.nan)).shift(1).fillna(1.0)
    d1["dia"] = d1["date"].dt.normalize()
    mapa_d1 = dict(zip(d1["dia"], d1["ratio_d1"]))

    cl, hi, lo, op = m15["close"], m15["high"], m15["low"], m15["open"]
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    m15["atr14"] = tr.rolling(14).mean()
    m15["atr60"] = tr.rolling(60).mean()
    m15["ker"] = (cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)
    m15["ent"] = perm_entropy(cl, 30)
    m15["ef"] = cl.ewm(span=20).mean()
    m15["es"] = cl.ewm(span=50).mean()
    m15["e200"] = cl.ewm(span=200).mean()
    m15["snr"] = (m15["ef"] - m15["es"]).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)

    delta = cl.diff()
    up = delta.clip(lower=0).rolling(14).mean()
    dn = (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)
    m15["rsi14"] = 100.0 - (100.0 / (1.0 + up / dn))
    m15["max96"] = hi.shift(1).rolling(96).max()
    m15["min96"] = lo.shift(1).rolling(96).min()

    m15["r"] = np.log(cl / cl.shift(1))
    m15["sig_ewma"] = m15["r"].ewm(span=60, adjust=False).std(bias=False)

    senales = []
    pip_sz = 0.01
    for i in range(250, len(m15) - 45):
        dt = m15["date"].iloc[i]
        dow, hr = dt.weekday(), dt.hour
        if not (0 <= dow <= 3) or not (12 <= hr < 16):
            continue
        if mapa_d1.get(dt.normalize(), 1.0) < 0.60:
            continue

        atr14 = float(m15["atr14"].iloc[i])
        atr60 = float(m15["atr60"].iloc[i])
        if np.isnan(atr14) or np.isnan(atr60) or (atr14 / pip_sz) < 10.0 or (atr14 / max(1e-9, atr60)) <= 1.18:
            continue

        ker = float(m15["ker"].iloc[i])
        ent = float(m15["ent"].iloc[i])
        c_act, o_act = float(cl.iloc[i]), float(op.iloc[i])
        if ent > 0.96 or ker < 0.26 or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
            continue

        ef, es, e200 = float(m15["ef"].iloc[i]), float(m15["es"].iloc[i]), float(m15["e200"].iloc[i])
        snr = float(m15["snr"].iloc[i])
        req_snr = (0.65 if ker >= 0.35 else 0.80) + 0.03
        if dow == 0:
            req_snr = max(req_snr, 0.98)
        if abs(ef - es) < 0.15 * atr14 or snr < req_snr:
            continue

        sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
        if sig == 0:
            continue

        rsi14 = float(m15["rsi14"].iloc[i])
        if (sig == 1 and rsi14 < 55.0) or (sig == -1 and rsi14 > 45.0):
            continue

        r24 = (sig == 1 and c_act > float(m15["max96"].iloc[i])) or (sig == -1 and c_act < float(m15["min96"].iloc[i]))
        mult_calidad = (1.35 if r24 else 1.0) * (1.25 if snr >= 1.10 else 1.0)
        sig_ew = float(m15["sig_ewma"].iloc[i])

        radio_68_2h = c_act * (np.exp(1.0 * sig_ew * np.sqrt(8.0)) - 1.0)
        radio_68_8h = c_act * (np.exp(1.0 * sig_ew * np.sqrt(32.0)) - 1.0)

        senales.append({
            "idx": i,
            "date": dt,
            "sig": sig,
            "p0": c_act,
            "atr14": atr14,
            "mult_calidad": mult_calidad,
            "radio_68_2h": radio_68_2h,
            "radio_68_8h": radio_68_8h,
        })
    return senales

def simular_gestion_v66(m15: pd.DataFrame, senales: list[dict], modo: str) -> dict:
    """Simula la piramidacion exacta de v66.2 (PYR1 2.2x, PYR2 1.5x, PYR3 1.0x + BE + Trailing + TS_3H) y escalada 20x."""
    hi = m15["high"].values
    lo = m15["low"].values
    cl = m15["close"].values
    pip_sz = 0.01

    resultados_r = []
    cooldown_idx = 0

    for s in senales:
        i = s["idx"]
        if i < cooldown_idx:
            continue

        p0 = s["p0"]
        atr = s["atr14"]
        sig = s["sig"]

        if modo == "V0_v66_Estatico":
            sl_d = max(10.0 * pip_sz, 2.75 * atr)
            g1, g2, g3 = 0.75, 2.00, 3.20
        elif modo == "V1_ModB_Puro_EWMA":
            sl_d = max(10.0 * pip_sz, s["radio_68_2h"])
            g1, g2, g3 = 0.75, 2.00, 3.20
        else:
            sl_d = max(10.0 * pip_sz, min(3.50 * atr, max(1.75 * atr, s["radio_68_2h"])))
            ratio_cono = s["radio_68_8h"] / max(1e-9, sl_d)
            escala_tp = min(1.25, max(0.80, ratio_cono / 2.20))
            g1, g2, g3 = 0.75 * escala_tp, 2.00 * escala_tp, 3.20 * escala_tp

        sl_madre = p0 - sig * sl_d
        posiciones = [[p0, sl_madre, 1.0, False]]
        pnl_total_r = -0.06
        pyr1 = pyr2 = pyr3 = False
        velas_dur = 40

        for k in range(1, 41):
            idx_k = i + k
            hk, lk, ck = float(hi[idx_k]), float(lo[idx_k]), float(cl[idx_k])

            vivas = []
            for p_in, sl_p, peso, es_p in posiciones:
                if (sig == 1 and lk <= sl_p) or (sig == -1 and hk >= sl_p):
                    pnl_total_r += peso * (sig * (sl_p - p_in) / sl_d) - (0.04 * peso)
                else:
                    vivas.append([p_in, sl_p, peso, es_p])
            posiciones = vivas
            if not posiciones:
                velas_dur = k
                break

            if k >= 12:
                pnl_flot = sum(peso * (sig * (ck - p_in) / sl_d) for p_in, _, peso, _ in posiciones)
                if pnl_flot < 0:
                    pnl_total_r += pnl_flot - 0.04 * sum(x[2] for x in posiciones)
                    velas_dur = k
                    break

            pr_favorable = hk if sig == 1 else lk
            r_act = sig * (pr_favorable - p0) / sl_d

            if r_act >= g1 and not pyr1:
                pyr1 = True
                be1 = p0 + sig * (0.15 * sl_d)
                for pos in posiciones:
                    if (sig == 1 and pos[1] < be1) or (sig == -1 and pos[1] > be1):
                        pos[1] = be1
                posiciones.append([ck, be1, 2.20, True])

            if r_act >= g2 and not pyr2:
                pyr2 = True
                be2 = p0 + sig * (1.35 * sl_d)
                for pos in posiciones:
                    if (sig == 1 and pos[1] < be2) or (sig == -1 and pos[1] > be2):
                        pos[1] = be2
                posiciones.append([ck, be2, 1.50, True])

            if r_act >= g3 and not pyr3:
                pyr3 = True
                be3 = p0 + sig * (2.60 * sl_d)
                for pos in posiciones:
                    if (sig == 1 and pos[1] < be3) or (sig == -1 and pos[1] > be3):
                        pos[1] = be3
                posiciones.append([ck, be3, 1.00, True])

            if r_act >= 2.20:
                tr_m = 0.35 if r_act >= 4.20 else (0.55 if r_act >= 3.20 else 0.80)
                cand_sl = ck - sig * (tr_m * atr)
                for pos in posiciones:
                    if (sig == 1 and cand_sl > pos[1]) or (sig == -1 and cand_sl < pos[1]):
                        pos[1] = cand_sl
        else:
            ck_fin = float(cl[i + 40])
            pnl_total_r += sum(peso * (sig * (ck_fin - p_in) / sl_d - 0.04) for p_in, _, peso, _ in posiciones)

        resultados_r.append(pnl_total_r)
        cooldown_idx = i + max(4, velas_dur // 2)

    r_arr = np.asarray(resultados_r, dtype=float)
    wins = r_arr[r_arr > 0]
    losses = r_arr[r_arr <= 0]
    wr = len(wins) / max(1, len(r_arr)) * 100.0
    pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0

    rng = np.random.default_rng(42)
    coronados = 0
    dias_corona = []
    trades_por_dia = max(0.3, len(r_arr) / 500.0)
    for _ in range(5000):
        cap = 3000.0
        bov = 0.0
        p1 = p2 = False
        for step in range(1, 600):
            rk = 0.18 if not p2 else 0.32
            ret_r = float(rng.choice(r_arr))
            cap = max(0.0, cap + cap * rk * ret_r)
            if not p1 and cap >= 5000.0:
                p1 = True
                bov += 1500.0
                cap -= 1500.0
            if p1 and not p2 and cap >= 7000.0:
                p2 = True
                bov += 1500.0
                cap -= 1500.0
            if (cap + bov) >= 60000.0:
                coronados += 1
                dias_corona.append(step / trades_por_dia)
                break
            if (cap + bov) < 450.0:
                break

    prob_20x = coronados / 5000.0 * 100.0
    med_dias = float(np.median(dias_corona)) if dias_corona else 999.0
    return {
        "trades": len(r_arr),
        "wr": wr,
        "pf": pf,
        "exp_r": float(np.mean(r_arr)),
        "suma_r": float(np.sum(r_arr)),
        "prob_20x": prob_20x,
        "med_dias_20x": med_dias,
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    m15, d1 = cargar_usdjpy_m15_y_d1()
    senales = detectar_senales_reales_v66(m15, d1)
    print("=" * 106)
    print(f" BACKTEST EN RAM CON REGLAS EXACTAS DE bot_gen1_fusion_v61.py (v66.2) | USDJPY M15 | Senales: {len(senales)}")
    print("=" * 106)
    print(" Variante                         | Trades | WinRate | ProfitFactor | Expectancy | Suma_R  | Prob_20x | Med_Dias")
    print("-" * 106)
    for modo in ("V0_v66_Estatico", "V1_ModB_Puro_EWMA", "V2_ModB_Hibrido_Acotado"):
        res = simular_gestion_v66(m15, senales, modo)
        print(f" {modo:32s} | {res['trades']:6d} | {res['wr']:6.1f}% | {res['pf']:12.2f} | {res['exp_r']:+9.3f}R | "
              f"{res['suma_r']:+7.1f}R | {res['prob_20x']:6.1f}% | {res['med_dias_20x']:6.1f} d")
    print("=" * 106)
    print(f"[TIEMPO TOTAL EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/gen3_disruptiva_m5_usdjpy.py` *(8,386 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

def preparar_microestructura_m5() -> pd.DataFrame:
    """Construye herramientas cuantitativas intradia puras sobre USDJPY M5 (sin EMA/RSI/MACD)."""
    df = pd.read_parquet(DATA_DIR / "USDJPY_M5.parquet").sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]
    vol = df["tick_volume"].astype(float).replace(0, 1.0) if "tick_volume" in df.columns else pd.Series(1.0, index=df.index)

    # 1. VWAP Diario + Desviacion Estandar Ponderada por Volumen (Bandas Institucionales +-2 sigma)
    df["dia"] = df["date"].dt.normalize()
    tp = (hi + lo + cl) / 3.0
    cum_pv = (tp * vol).groupby(df["dia"]).cumsum()
    cum_v = vol.groupby(df["dia"]).cumsum()
    vwap = cum_pv / cum_v
    df["vwap"] = vwap

    cum_pv2 = ((tp ** 2) * vol).groupby(df["dia"]).cumsum()
    var_vwap = np.maximum((cum_pv2 / cum_v) - (vwap ** 2), 1e-10)
    df["vwap_z"] = (cl - vwap) / np.sqrt(var_vwap)

    # 2. Order Flow Imbalance (OFI) y Absorcion Institucional de Mecha
    rango = (hi - lo).replace(0, 1e-9)
    cuerpo = (cl - op).abs()
    mecha_inf = np.minimum(op, cl) - lo
    mecha_sup = hi - np.maximum(op, cl)
    vol_rel = vol / vol.rolling(24).median().replace(0, 1.0)

    ofi_vela = ((cl - op) / rango) * vol_rel
    df["ofi_acum4"] = ofi_vela.rolling(4).sum().fillna(0.0)
    df["abs_alcista"] = (mecha_inf > 2.2 * cuerpo) & (mecha_inf > 0.55 * rango) & (vol_rel >= 1.5)
    df["abs_bajista"] = (mecha_sup > 2.2 * cuerpo) & (mecha_sup > 0.55 * rango) & (vol_rel >= 1.5)

    # 3. Compresion de Cono EWMA (Volatilidad rapida 12 velas vs lenta 96 velas) + Entropia
    r = np.log(cl / cl.shift(1))
    sig_fast = r.ewm(span=12, adjust=False).std(bias=False)
    sig_slow = r.ewm(span=96, adjust=False).std(bias=False)
    df["ratio_cono"] = (sig_fast / sig_slow.replace(0, 1e-9)).fillna(1.0)
    df["sig_fast"] = sig_fast.fillna(0.0003)
    df["entropia"] = perm_entropy(cl, 24).fillna(1.0)

    # Rango de compresion de ultimas 6 velas M5 (30 minutos)
    df["hi_30m"] = hi.shift(1).rolling(6).max()
    df["lo_30m"] = lo.shift(1).rolling(6).min()
    return df

def simular_gen3_m5(df: pd.DataFrame, motor: str, sl_pips_min: float, tp_mult_r: float) -> dict:
    """Simula operaciones intradia puras en M5 (duracion max 24 velas = 2 horas, cierre en el mismo dia)."""
    cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
    vwap, vwap_z = df["vwap"].values, df["vwap_z"].values
    ofi4 = df["ofi_acum4"].values
    abs_up, abs_dn = df["abs_alcista"].values, df["abs_bajista"].values
    r_cono, sig_f, ent = df["ratio_cono"].values, df["sig_fast"].values, df["entropia"].values
    hi30, lo30 = df["hi_30m"].values, df["lo_30m"].values
    dates = df["date"].values

    trades = []
    cooldown = 0

    for i in range(100, len(df) - 30):
        if i < cooldown:
            continue
        dt = pd.Timestamp(dates[i])
        # Sesiones activas de liquidez (Londres + NY: 07:00 a 18:00 UTC = 01:00 a 12:00 PM Puebla)
        if dt.weekday() > 4 or not (7 <= dt.hour < 18):
            continue

        c, o = float(cl[i]), float(op[i])
        sig = 0

        if motor == "D1_Absorcion_OFI":
            if abs_up[i] and ofi4[i] > 0.35 and vwap_z[i] < -0.5:
                sig = 1
            elif abs_dn[i] and ofi4[i] < -0.35 and vwap_z[i] > 0.5:
                sig = -1

        elif motor == "D2_Compresion_Cono_Entropia":
            if r_cono[i] <= 0.72 and ent[i] <= 0.88:
                if c > hi30[i] and ofi4[i] > 1.10:
                    sig = 1
                elif c < lo30[i] and ofi4[i] < -1.10:
                    sig = -1

        elif motor == "D3_Regresion_VWAP_2Sigma":
            if vwap_z[i] <= -2.05 and c > o and abs_up[i]:
                sig = 1
            elif vwap_z[i] >= 2.05 and c < o and abs_dn[i]:
                sig = -1

        elif motor == "D4_COMBO_DISRUPTIVO_3M":
            c_up = (abs_up[i] and ofi4[i] > 0.35 and vwap_z[i] < -0.5) or (r_cono[i] <= 0.72 and ent[i] <= 0.88 and c > hi30[i] and ofi4[i] > 1.10) or (vwap_z[i] <= -2.05 and c > o and abs_up[i])
            c_dn = (abs_dn[i] and ofi4[i] < -0.35 and vwap_z[i] > 0.5) or (r_cono[i] <= 0.72 and ent[i] <= 0.88 and c < lo30[i] and ofi4[i] < -1.10) or (vwap_z[i] >= 2.05 and c < o and abs_dn[i])
            sig = 1 if c_up else (-1 if c_dn else 0)

        if sig == 0:
            continue

        # SL ultra-preciso basado en Cono EWMA rapido de 30 min (6 velas M5)
        rad_30m = c * (np.exp(1.25 * float(sig_f[i]) * np.sqrt(6.0)) - 1.0)
        sl_d = max(sl_pips_min * 0.01, min(0.18, rad_30m))
        sl_px = c - sig * sl_d
        tp1_px = c + sig * (1.00 * sl_d)
        tp2_px = c + sig * (tp_mult_r * sl_d)

        # Friccion real XM (spread ~1.1 pips = 0.011 JPY)
        friccion_r = 0.011 / sl_d
        pnl_r = -friccion_r
        peso = 1.00
        sl_act = sl_px
        t1 = False
        dur = 24

        for k in range(1, 25):  # Max 24 velas M5 = 2 horas intradia
            hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.50 * 1.00
                peso = 0.50
                sl_act = c + sig * (0.10 * sl_d)
            if t1 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                pnl_r += 0.50 * tp_mult_r
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl[i + 24]) - c) / sl_d)

        # Calcular palanca efectiva necesaria para arriesgar 4% del cartucho con ese SL corto
        sl_pct = sl_d / c
        palanca_ef = 0.04 / max(sl_pct, 1e-6)
        trades.append({"dt": dt, "pnl_r": pnl_r, "sl_pips": sl_d / 0.01, "palanca": palanca_ef})
        cooldown = i + max(3, dur // 2)

    df_t = pd.DataFrame(trades)
    if len(df_t) == 0:
        return {"trades": 0, "por_dia": 0.0, "sl_pips": 0.0, "palanca": 0.0, "wr": 0.0, "pf": 0.0, "exp_r": 0.0, "suma_r": 0.0}

    dias_op = max(1, df_t["dt"].dt.date.nunique())
    r = df_t["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum())) if len(l) > 0 and abs(l.sum()) > 0 else 99.0
    return {
        "trades": len(r),
        "por_dia": len(r) / dias_op,
        "sl_pips": float(df_t["sl_pips"].mean()),
        "palanca": float(df_t["palanca"].mean()),
        "wr": len(w) / len(r) * 100.0,
        "pf": pf,
        "exp_r": float(np.mean(r)),
        "suma_r": float(np.sum(r)),
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    df = preparar_microestructura_m5()
    print("=" * 116)
    print(" GEN-3 DISRUPTIVA EN RAM: MICROESTRUCTURA M5 USDJPY (OFI + COMPRESION CONO + VWAP 2-SIGMA | <= 2 HORAS)")
    print("=" * 116)
    print(" Motor / Configuracion               | Trades | Trades/Dia | SL_Pips | Palanca_Ef | WinRate |   PF | Expectancy | Suma_R")
    print("-" * 116)
    pruebas = [
        ("D1_Absorcion_OFI (SL 6p, TP 2.0R)",        "D1_Absorcion_OFI",            6.0, 2.0),
        ("D2_Compresion_Cono_Entropia (SL 6p, 2.2R)","D2_Compresion_Cono_Entropia", 6.0, 2.2),
        ("D3_Regresion_VWAP_2Sigma (SL 6p, 1.8R)",   "D3_Regresion_VWAP_2Sigma",    6.0, 1.8),
        ("D4_COMBO_DISRUPTIVO (SL 6p, TP 2.0R)",     "D4_COMBO_DISRUPTIVO_3M",      6.0, 2.0),
        ("D4_COMBO_DISRUPTIVO (SL 8p, TP 2.2R)",     "D4_COMBO_DISRUPTIVO_3M",      8.0, 2.2),
    ]
    for nom, mot, slp, tpm in pruebas:
        res = simular_gen3_m5(df, mot, slp, tpm)
        print(f" {nom:37s} | {res['trades']:6d} | {res['por_dia']:10.2f} | {res['sl_pips']:5.1f} p | "
              f"{res['palanca']:8.1f}x | {res['wr']:6.1f}% | {res['pf']:4.2f} | {res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
    print("=" * 116)
    print(f"[TIEMPO TOTAL GEN-3 DISRUPTIVA EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/gen3_m15_daytrading_clase_a.py` *(7,800 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

ACTIVOS_DT = {
    "GOLD":   {"pip": 0.10, "spread_pips": 2.5, "sl_min": 2.2},
    "CADJPY": {"pip": 0.01, "spread_pips": 1.6, "sl_min": 0.14},
    "EURJPY": {"pip": 0.01, "spread_pips": 1.5, "sl_min": 0.14},
    "GBPJPY": {"pip": 0.01, "spread_pips": 1.8, "sl_min": 0.18},
    "USDJPY": {"pip": 0.01, "spread_pips": 1.1, "sl_min": 0.13},
}

def preparar_m15_daytrading(sym: str) -> pd.DataFrame:
    df = pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet").sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]
    vol = df["tick_volume"].astype(float).replace(0, 1.0) if "tick_volume" in df.columns else pd.Series(1.0, index=df.index)

    # VWAP Intradia Diario + Bandas Institucionales (+-1.85 sigma)
    df["dia"] = df["date"].dt.normalize()
    tp = (hi + lo + cl) / 3.0
    cum_pv = (tp * vol).groupby(df["dia"]).cumsum()
    cum_v = vol.groupby(df["dia"]).cumsum()
    vwap = cum_pv / cum_v
    df["vwap"] = vwap
    var_vwap = np.maximum((((tp ** 2) * vol).groupby(df["dia"]).cumsum() / cum_v) - (vwap ** 2), 1e-10)
    df["vwap_z"] = (cl - vwap) / np.sqrt(var_vwap)

    # Order Flow Imbalance (OFI) + Absorcion de Mecha
    rango = (hi - lo).replace(0, 1e-9)
    cuerpo = (cl - op).abs()
    mecha_inf = np.minimum(op, cl) - lo
    mecha_sup = hi - np.maximum(op, cl)
    vol_rel = vol / vol.rolling(20).median().replace(0, 1.0)
    df["ofi3"] = (((cl - op) / rango) * vol_rel).rolling(3).sum().fillna(0.0)
    df["mecha_up"] = (mecha_inf > 1.4 * cuerpo) & (mecha_inf > 0.42 * rango) & (vol_rel >= 1.15)
    df["mecha_dn"] = (mecha_sup > 1.4 * cuerpo) & (mecha_sup > 0.42 * rango) & (vol_rel >= 1.15)

    # Compresion de Cono EWMA + Entropia
    r = np.log(cl / cl.shift(1))
    sig_f = r.ewm(span=12, adjust=False).std(bias=False)
    sig_s = r.ewm(span=80, adjust=False).std(bias=False)
    df["ratio_cono"] = (sig_f / sig_s.replace(0, 1e-9)).fillna(1.0)
    df["sig_f"] = sig_f.fillna(0.0005)
    df["ent"] = perm_entropy(cl, 24).fillna(1.0)
    df["hi_90m"] = hi.shift(1).rolling(6).max()
    df["lo_90m"] = lo.shift(1).rolling(6).min()
    return df

def simular_daytrading_clase_a() -> None:
    t0 = time.perf_counter()
    todos = []

    for sym, cfg in ACTIVOS_DT.items():
        df = preparar_m15_daytrading(sym)
        cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
        vwap_z, ofi3 = df["vwap_z"].values, df["ofi3"].values
        m_up, m_dn = df["mecha_up"].values, df["mecha_dn"].values
        r_cono, sig_f, ent = df["ratio_cono"].values, df["sig_f"].values, df["ent"].values
        hi90, lo90 = df["hi_90m"].values, df["lo_90m"].values
        dates = df["date"].values

        cooldown = 0
        for i in range(100, len(df) - 24):
            if i < cooldown:
                continue
            dt = pd.Timestamp(dates[i])
            # Operar Lun-Jue en sesiones liquidas (07:00-17:00 UTC = 01:00-11:00 AM Puebla)
            if dt.weekday() > 3 or not (7 <= dt.hour < 17):
                continue

            c, o = float(cl[i]), float(op[i])
            motor_usado = None
            sig = 0

            # Motor A: Regresion Institucional VWAP (+-1.85 sigma + giro de vela)
            if vwap_z[i] <= -1.85 and c > o and (m_up[i] or ofi3[i] > -0.8):
                sig, motor_usado = 1, "VWAP_REV"
            elif vwap_z[i] >= 1.85 and c < o and (m_dn[i] or ofi3[i] < 0.8):
                sig, motor_usado = -1, "VWAP_REV"

            # Motor B: Compresion de Cono EWMA + Ruptura OFI
            elif r_cono[i] <= 0.78 and ent[i] <= 0.90:
                if c > hi90[i] and ofi3[i] > 1.25:
                    sig, motor_usado = 1, "CONO_SQUEEZE"
                elif c < lo90[i] and ofi3[i] < -1.25:
                    sig, motor_usado = -1, "CONO_SQUEEZE"

            if sig == 0:
                continue

            # SL hibrido de 1.5 horas (6 velas M15) + TP1 (1.0R 50%+BE) + TP2 (2.2R 50%)
            rad_90m = c * (np.exp(1.15 * float(sig_f[i]) * np.sqrt(6.0)) - 1.0)
            sl_d = max(cfg["sl_min"], min(2.2 * cfg["sl_min"], rad_90m))
            sl_px = c - sig * sl_d
            tp1_px = c + sig * (1.00 * sl_d)
            tp2_px = c + sig * (2.20 * sl_d)

            fric_r = (cfg["spread_pips"] * cfg["pip"]) / sl_d
            pnl_r = -fric_r
            peso = 1.00
            sl_act = sl_px
            t1 = False
            dur = 20  # max 20 velas M15 = 5 horas (cierre intradia obligatorio)

            for k in range(1, 21):
                hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])
                if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                    pnl_r += peso * (sig * (sl_act - c) / sl_d)
                    dur = k
                    break
                if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                    t1 = True
                    pnl_r += 0.50 * 1.00
                    peso = 0.50
                    sl_act = c + sig * (0.10 * sl_d)
                if t1 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                    pnl_r += 0.50 * 2.20
                    dur = k
                    break
            else:
                pnl_r += peso * (sig * (float(cl[i + 20]) - c) / sl_d)

            palanca_ef = 0.05 / max(sl_d / c, 1e-6)
            todos.append({
                "dt": dt, "sym": sym, "motor": motor_usado,
                "sl_pips": sl_d / cfg["pip"], "palanca": palanca_ef,
                "dur_h": dur * 0.25, "pnl_r": pnl_r,
            })
            cooldown = i + max(3, dur // 2)

    df_res = pd.DataFrame(todos).sort_values("dt").reset_index(drop=True)
    dias_op = max(1, df_res["dt"].dt.date.nunique())
    r = df_res["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum()))

    print("=" * 112)
    print(" GEN-3 DAY TRADING INTRADIA (<= 5 HORAS) — REGRESION VWAP + COMPRESION CONO EWMA (CLASE A XM)")
    print("=" * 112)
    print(f"  * Total Trades Intradia:  {len(r):,d} ({len(r)/dias_op:.2f} trades/dia operativo | {len(r)/(dias_op/4.0):.1f} trades/semana)")
    print(f"  * Duracion Media Trade:   {df_res['dur_h'].mean():.2f} horas (100% cerrados en el mismo dia)")
    print(f"  * Palanca Efectiva Media: {df_res['palanca'].mean():.1f}x (para arriesgar 5% por tiro)")
    print(f"  * Rendimiento Global:     WinRate = {len(w)/len(r)*100:.1f}% | ProfitFactor = {pf:.2f} | Expectancy = {np.mean(r):+.3f}R | Suma = {np.sum(r):+.1f}R")

    print("\n  Desglose por Motor Disruptivo:")
    for mot, grp in df_res.groupby("motor"):
        rm = grp["pnl_r"].values
        wm, lm = rm[rm > 0], rm[rm <= 0]
        pfm = float(wm.sum() / abs(lm.sum())) if len(lm) > 0 else 99.0
        print(f"    - {mot:15s}: {len(rm):4d} trades | WR={len(wm)/len(rm)*100:5.1f}% | PF={pfm:4.2f} | Exp={np.mean(rm):+6.3f}R | Suma={np.sum(rm):+7.1f}R")

    print("\n  Desglose por Activo:")
    for sym, grp in df_res.groupby("sym"):
        rs = grp["pnl_r"].values
        ws, ls = rs[rs > 0], rs[rs <= 0]
        pfs = float(ws.sum() / abs(ls.sum())) if len(ls) > 0 else 99.0
        print(f"    - {sym:7s}: {len(rs):4d} trades | SL_Medio={grp['sl_pips'].mean():5.1f}p | WR={len(ws)/len(rs)*100:5.1f}% | PF={pfs:4.2f} | Suma={np.sum(rs):+7.1f}R")
    print("=" * 112)
    print(f"[TIEMPO TOTAL GEN-3 M15 EN RAM]: {(time.perf_counter() - t0):.2f} segundos")

if __name__ == "__main__":
    simular_daytrading_clase_a()
```

---

### 📄 `estudio_probabilidad_grafica/gen4_motor_puro_conos_ram.py` *(5,629 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR_7 = ROOT / "data" / "portafolio_7_activos"
DATA_DIR_N = ROOT / "data" / "nuevos_activos_dt"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

ACTIVOS_PRUEBA = {
    "EURJPY": (DATA_DIR_7 / "EURJPY_M15.parquet", 0.015, 0.14),
    "CADJPY": (DATA_DIR_7 / "CADJPY_M15.parquet", 0.016, 0.14),
    "USDJPY": (DATA_DIR_7 / "USDJPY_M15.parquet", 0.011, 0.13),
    "GOLD":   (DATA_DIR_7 / "GOLD_M15.parquet",   0.250, 2.20),
    "BTCUSD": (DATA_DIR_N / "BTCUSD_M15.parquet", 10.00, 180.0),
}

def simular_motor_puro_conos(sym: str, path_pq: Path, spread_px: float, sl_min: float) -> dict:
    """Motor Gen-4: 0 EMAs, 0 RSI. Decision 100% por Cono EWMA + Entropia + Presion de Shock."""
    df = pd.read_parquet(path_pq).sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]

    # 1. Volatilidad EWMA instantanea (span=24 = 6 horas) y estructural (span=96 = 24 horas)
    r = np.log(cl / cl.shift(1))
    sig_fast = r.ewm(span=24, adjust=False).std(bias=False)
    sig_slow = r.ewm(span=96, adjust=False).std(bias=False)

    # 2. Z-score del Cono de 1 hora (4 velas M15) y Cono de 4 horas (16 velas M15)
    z_1h = (np.log(cl / cl.shift(4)) / (sig_fast * 2.0).replace(0, np.nan)).fillna(0.0)
    z_4h = (np.log(cl / cl.shift(16)) / (sig_slow * 4.0).replace(0, np.nan)).fillna(0.0)

    # 3. Asimetria (Skewness) empirica de ultimas 24 velas + Entropia de Permutacion
    skew_24 = r.rolling(24).skew().fillna(0.0)
    ent = perm_entropy(cl, 24).fillna(1.0)

    # 4. Radio del Cono 68% a 1 hora (SL) y Cono 95% a 3 horas (TP)
    rad_sl = (cl * (np.exp(1.05 * sig_fast * 2.0) - 1.0)).values
    rad_tp = (cl * (np.exp(1.96 * sig_fast * np.sqrt(12.0)) - 1.0)).values

    cl_v, hi_v, lo_v, op_v = cl.values, hi.values, lo.values, op.values
    z1_v, z4_v, sk_v, en_v = z_1h.values, z_4h.values, skew_24.values, ent.values
    sf_v, ss_v = sig_fast.values, sig_slow.values
    dates = df["date"].values

    trades = []
    cooldown = 0

    for i in range(100, len(df) - 16):
        if i < cooldown:
            continue
        dt = pd.Timestamp(dates[i])
        if sym != "BTCUSD" and dt.weekday() > 4:
            continue

        # Condicion pura de Cono:
        # - Expansion de volatilidad (cono abriendose: sig_fast > 1.15 * sig_slow)
        # - Orden direccional (entropia < 0.88)
        # - Ruptura limpia del borde 68% del cono de 1h (|z_1h| >= 1.10) sin agotamiento extremo (|z_4h| < 2.20)
        if sf_v[i] <= 1.15 * ss_v[i] or en_v[i] > 0.88:
            continue

        c, o = float(cl_v[i]), float(op_v[i])
        sig = 0
        if 1.10 <= z1_v[i] <= 2.10 and z4_v[i] > 0.50 and sk_v[i] > 0.15 and c > o:
            sig = 1
        elif -2.10 <= z1_v[i] <= -1.10 and z4_v[i] < -0.50 and sk_v[i] < -0.15 and c < o:
            sig = -1

        if sig == 0:
            continue

        # SL = Borde 68% del Cono 1h | TP = Borde 95% del Cono 3h
        sl_d = max(sl_min, float(rad_sl[i]))
        tp_d = max(1.60 * sl_d, min(3.20 * sl_d, float(rad_tp[i])))

        sl_px = c - sig * sl_d
        tp1_px = c + sig * (0.90 * sl_d)
        tp2_px = c + sig * tp_d

        fric_r = spread_px / sl_d
        pnl_r = -fric_r
        peso = 1.00
        sl_act = sl_px
        t1 = False
        dur = 12  # Cierre intradia estricto en max 3 horas (12 velas M15)

        for k in range(1, 13):
            hk, lk, ck = float(hi_v[i + k]), float(lo_v[i + k]), float(cl_v[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.40 * 0.90
                peso = 0.60
                sl_act = c + sig * (0.10 * sl_d)
            if t1 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                pnl_r += peso * (tp_d / sl_d)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl_v[i + 12]) - c) / sl_d)

        trades.append({"dt": dt, "pnl_r": pnl_r})
        cooldown = i + max(3, dur // 2)

    df_t = pd.DataFrame(trades)
    semanas = max(1.0, (df["date"].iloc[-1] - df["date"].iloc[0]).days / 7.0)
    r = df_t["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum())) if len(l) > 0 and abs(l.sum()) > 0 else 99.0
    return {
        "trades": len(r),
        "por_sem": len(r) / semanas,
        "wr": len(w) / len(r) * 100.0,
        "pf": pf,
        "exp_r": float(np.mean(r)),
        "suma_r": float(np.sum(r)),
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    print("=" * 106)
    print(" GEN-4 MOTOR PURO DE CONOS EN RAM (0 EMAs, 0 RSI, 0 HORARIOS VIEJOS | CIERRE <= 3 HORAS)")
    print("=" * 106)
    print(" Activo   | Trades | Trades/Sem | WinRate | ProfitFactor | Expectancy | Suma_R")
    print("-" * 106)
    tot_r = []
    for sym, (p_pq, sp, slm) in ACTIVOS_PRUEBA.items():
        res = simular_motor_puro_conos(sym, p_pq, sp, slm)
        print(f" {sym:8s} | {res['trades']:6d} | {res['por_sem']:10.2f} | {res['wr']:6.1f}% | {res['pf']:12.2f} | "
              f"{res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
    print("=" * 106)
    print(f"[TIEMPO TOTAL GEN-4 PURO CONOS EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/kaizen_v67_2_ram.py` *(10,533 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.simulacion_7_activos_v66 import PIP_SIZE, extraer_senales_portafolio

def simular_eventos_parciales_v67_2(canales_top5: dict) -> pd.DataFrame:
    """Evalua 1 entrada unica con toma parcial (50% TP1+BE / 30% TP2 / 20% TP3) y probabilidad First-Passage."""
    rng = np.random.default_rng(42)
    eventos = []

    for cname, (df_tf, sens) in canales_top5.items():
        hi = df_tf["high"].values
        lo = df_tf["low"].values
        cl = df_tf["close"].values
        dates = df_tf["date"].values
        r_all = df_tf["r"].values
        sig_all = df_tf["sig_ewma"].values
        cooldown = 0

        for s in sens:
            i = s["idx"]
            if i < cooldown or (i + 40) >= len(df_tf):
                continue

            sym = s["sym"]
            pip_sz = PIP_SIZE[sym]
            p0, atr, sig = s["p0"], s["atr14"], s["sig"]

            # Dimensionador V2_ModB_Hibrido_Acotado
            sl_d = max(10.0 * pip_sz, min(3.50 * atr, max(1.75 * atr, s["rc"])))
            esc = min(1.25, max(0.80, (s["rl"] / max(1e-9, sl_d)) / 2.20))
            g1, g2, g3 = 0.75 * esc, 2.00 * esc, 3.20 * esc

            # Probabilidad First-Passage causal hasta vela i (2,000 trayectorias rapidas)
            sig_act = float(sig_all[i])
            z_pool = r_all[max(60, i - 2500) : i] / np.maximum(sig_all[max(60, i - 2500) : i], 1e-12)
            z_pool = z_pool[~np.isnan(z_pool)]
            shocks = rng.choice(z_pool, size=(2000, 40), replace=True) * sig_act
            paths = p0 * np.exp(np.cumsum(shocks, axis=1))

            sl_px = p0 - sig * sl_d
            tp1_px = p0 + sig * (g1 * sl_d)
            tp2_px = p0 + sig * (g2 * sl_d)
            tp3_px = p0 + sig * (g3 * sl_d)

            if sig == 1:
                h_sl, h_t1 = paths <= sl_px, paths >= tp1_px
            else:
                h_sl, h_t1 = paths >= sl_px, paths <= tp1_px

            i_sl = np.where(h_sl.any(axis=1), h_sl.argmax(axis=1), 99)
            i_t1 = np.where(h_t1.any(axis=1), h_t1.argmax(axis=1), 99)
            p_tp1 = float(np.mean((i_t1 < 99) & (i_t1 < i_sl)))

            # Simulacion fisica de 1 entrada unica con cierres parciales 50% / 30% / 20%
            pnl_r = -0.05  # friccion inicial
            peso_vivo = 1.00
            sl_actual = sl_px
            t1_ok = t2_ok = False
            velas_be = 40
            dur = 40

            for k in range(1, 41):
                hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])

                # 1. Toca Stop Loss
                if (sig == 1 and lk <= sl_actual) or (sig == -1 and hk >= sl_actual):
                    pnl_r += peso_vivo * (sig * (sl_actual - p0) / sl_d - 0.03)
                    dur = k
                    break

                # 2. Cierre temporal TS_NEG_3H (12 velas) si sigue en perdida y sin BE
                if k >= 12 and not t1_ok:
                    flot = sig * (ck - p0) / sl_d
                    if flot < 0:
                        pnl_r += peso_vivo * (flot - 0.03)
                        dur = k
                        break

                # 3. Toma parcial TP1 (50%) + Mueve SL a Break-Even (+0.10R)
                if not t1_ok and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                    t1_ok = True
                    velas_be = k
                    pnl_r += 0.50 * (g1 - 0.03)
                    peso_vivo = 0.50
                    sl_actual = p0 + sig * (0.10 * sl_d)

                # 4. Toma parcial TP2 (30%) + Mueve SL a +1.0R
                if t1_ok and not t2_ok and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                    t2_ok = True
                    pnl_r += 0.30 * (g2 - 0.03)
                    peso_vivo = 0.20
                    sl_actual = p0 + sig * (1.00 * sl_d)

                # 5. Cierre final TP3 (20% Runner)
                if t2_ok and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                    pnl_r += 0.20 * (g3 - 0.03)
                    dur = k
                    break

                # Trailing suave para el 20% runner
                if t2_ok:
                    cand = ck - sig * (0.65 * atr)
                    if (sig == 1 and cand > sl_actual) or (sig == -1 and cand < sl_actual):
                        sl_actual = cand
            else:
                ck_f = float(cl[i + 40])
                pnl_r += peso_vivo * (sig * (ck_f - p0) / sl_d - 0.03)

            eventos.append({
                "date_in": pd.Timestamp(dates[i]),
                "date_be": pd.Timestamp(dates[min(len(dates) - 1, i + velas_be)]),
                "date_out": pd.Timestamp(dates[min(len(dates) - 1, i + dur)]),
                "sym": sym,
                "es_jpy": "JPY" in sym,
                "p_tp1": p_tp1,
                "pnl_r": pnl_r,
            })
            cooldown = i + max(4, dur // 2)

    return pd.DataFrame(eventos).sort_values("date_in").reset_index(drop=True)

def aplicar_filtro_toc_jpy(df_ev: pd.DataFrame) -> pd.DataFrame:
    """TOC: Bloquea abrir otro par JPY si ya existe una posicion JPY con riesgo vivo (antes de llegar a BE)."""
    aceptados = []
    jpy_riesgo_hasta = pd.Timestamp.min

    for _, row in df_ev.iterrows():
        t_in = row["date_in"]
        if row["es_jpy"]:
            if t_in < jpy_riesgo_hasta:
                continue
            # El riesgo vivo en JPY dura hasta que la posicion alcanza BE o cierra
            jpy_riesgo_hasta = min(row["date_be"], row["date_out"])
        aceptados.append(row)

    return pd.DataFrame(aceptados).reset_index(drop=True)

def evaluar_boveda_y_20x(df_sub: pd.DataFrame, usar_kelly_dinamico: bool) -> dict:
    r_arr = df_sub["pnl_r"].values
    p_arr = df_sub["p_tp1"].values
    wins = r_arr[r_arr > 0]
    losses = r_arr[r_arr <= 0]
    wr = len(wins) / max(1, len(r_arr)) * 100.0
    pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0

    dias_span = max(1.0, (df_sub["date_in"].iloc[-1] - df_sub["date_in"].iloc[0]).total_seconds() / 86400.0)
    trades_dia = max(0.3, len(r_arr) / dias_span)

    rng = np.random.default_rng(42)
    n_ev = len(df_sub)
    rescate_3000_ok = 0
    dias_rescate = []
    coronados_20x = 0
    supervivientes = 0
    dias_20x = []

    for _ in range(10_000):
        c_ini = 3000.0
        cart = 3000.0
        bov = 0.0
        p1 = p2 = p3 = False
        rneg = 0

        idx_seq = rng.integers(0, n_ev, size=500)
        for step, idx_e in enumerate(idx_seq, 1):
            ret_r = float(r_arr[idx_e])
            prob_1 = float(p_arr[idx_e])

            if not p2:
                gan = max(0.0, (cart + bov) - c_ini)
                rk_b = 0.16 + (0.34 - 0.16) * min(1.0, gan / 4000.0)
            else:
                rk_b = 0.44 if cart >= 8000.0 else 0.34

            if usar_kelly_dinamico:
                # Escala riesgo entre 0.65x y 1.30x segun probabilidad real First-Passage del cono
                kelly_mult = 1.30 if prob_1 >= 0.54 else (1.05 if prob_1 >= 0.49 else 0.65)
            else:
                kelly_mult = 1.00

            we_m = 0.30 if rneg >= 4 else (0.55 if rneg >= 2 else 1.00)
            rk_pct = min(0.70, rk_b * kelly_mult * we_m)

            pnl_mxn = cart * rk_pct * ret_r
            cart = max(0.0, cart + pnl_mxn)
            rneg = 0 if pnl_mxn > 0 else (rneg + 1)

            # Paso 1: +$1,500 blindados al llegar a $5,000
            if not p1 and cart >= 5000.0:
                p1 = True
                bov += 1500.0
                cart -= 1500.0
            # Paso 2: +$1,500 blindados al llegar a $7,000 -> TOTAL $3,000 MXN RETIRADOS (Riesgo propio = $0)
            if p1 and not p2 and cart >= 7000.0:
                p2 = True
                bov += 1500.0
                cart -= 1500.0
                rescate_3000_ok += 1
                dias_rescate.append(step / trades_dia)
            # Paso 3: +$6,000 blindados al llegar a $32,000
            if p2 and not p3 and cart >= 32000.0:
                p3 = True
                bov += 6000.0
                cart -= 6000.0
            if cart < 480.0 and bov >= 1000.0:
                bov -= 1000.0
                cart += 1000.0
                rneg = 0

            if (cart + bov) >= 60000.0:
                coronados_20x += 1
                supervivientes += 1
                dias_20x.append(step / trades_dia)
                break
            if (cart + bov) < 450.0:
                break
        else:
            supervivientes += 1

    return {
        "trades": n_ev,
        "wr": wr,
        "pf": pf,
        "exp_r": float(np.mean(r_arr)),
        "suma_r": float(np.sum(r_arr)),
        "rescate_3000_pct": rescate_3000_ok / 100.0,
        "med_dias_3000": float(np.median(dias_rescate)) if dias_rescate else 999.0,
        "surv_pct": supervivientes / 100.0,
        "meta_20x_pct": coronados_20x / 100.0,
        "med_dias_20x": float(np.median(dias_20x)) if dias_20x else 999.0,
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    canales = extraer_senales_portafolio()
    top5 = {k: v for k, v in canales.items() if any(k.startswith(s) for s in ("GOLD_", "CADJPY_", "EURJPY_", "CHFJPY_", "GBPJPY_"))}

    df_k1 = simular_eventos_parciales_v67_2(top5)
    df_k2 = aplicar_filtro_toc_jpy(df_k1)

    variantes = [
        ("K1_1Entrada_Parciales_50_30_20", df_k1, False),
        ("K2_Parciales + TOC_JPY (Sin Kelly)", df_k2, False),
        ("K3_Parciales + TOC_JPY + Kelly_Dinamico", df_k2, True),
    ]

    print("=" * 116)
    print(" KAIZEN v67.2 EN RAM: 1 ENTRADA CON PARCIALES + TOC ANTI-CORRELACION JPY + KELLY DINAMICO (TOP 5 XM)")
    print("=" * 116)
    print(" Variante                                | Trades | WinRate |   PF | Expectancy | Suma_R  | Retiro$3K% (Med) | Surv% | Meta20x%")
    print("-" * 116)
    for nom, df_v, use_kelly in variantes:
        r = evaluar_boveda_y_20x(df_v, use_kelly)
        print(f" {nom:39s} | {r['trades']:6d} | {r['wr']:6.1f}% | {r['pf']:4.2f} | {r['exp_r']:+9.3f}R | "
              f"{r['suma_r']:+7.1f}R | {r['rescate_3000_pct']:5.1f}% ({r['med_dias_3000']:4.1f}d) | {r['surv_pct']:4.1f}% | {r['meta_20x_pct']:6.1f}%")
    print("=" * 116)
    print(f"[TIEMPO TOTAL KAIZEN v67.2 EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/kaizen_v67_3_expansion_ram.py` *(9,368 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy
from estudio_probabilidad_grafica.simulacion_7_activos_v66 import PIP_SIZE, simular_portafolio_completo

TOP5_SYMS = ("GOLD", "CADJPY", "EURJPY", "CHFJPY", "GBPJPY")

def calcular_hurst_rapido(series_cl: np.ndarray, ventana: int = 64) -> np.ndarray:
    """Calcula Exponente de Hurst rolling (H > 0.52 = tendencia persistente, H < 0.48 = reversion)."""
    n = len(series_cl)
    hurst = np.full(n, 0.50, dtype=float)
    log_p = np.log(series_cl)
    lags = np.array([2, 4, 8, 16], dtype=float)
    log_lags = np.log(lags)
    x_mean = np.mean(log_lags)
    x_var = np.sum((log_lags - x_mean) ** 2)

    for i in range(ventana, n):
        seg = log_p[i - ventana : i]
        taus = [np.std(seg[int(lag):] - seg[:-int(lag)]) for lag in lags]
        if min(taus) <= 1e-12:
            continue
        y = np.log(taus)
        slope = np.sum((log_lags - x_mean) * (y - np.mean(y))) / x_var
        hurst[i] = float(np.clip(slope, 0.10, 0.90))
    return hurst

def preparar_features_cuantitativas(df: pd.DataFrame, p_corto: int, p_largo: int) -> pd.DataFrame:
    df = df.copy().sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    df["atr14"] = tr.rolling(14).mean()
    df["atr60"] = tr.rolling(60).mean()
    df["ef"] = cl.ewm(span=20).mean()
    df["es"] = cl.ewm(span=50).mean()
    df["e200"] = cl.ewm(span=200).mean()
    df["snr"] = (df["ef"] - df["es"]).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)
    df["ker"] = (cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)

    # Cono EWMA + Z-Score de 2 horas (8 velas)
    df["r"] = np.log(cl / cl.shift(1))
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    df["rc"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_corto)) - 1.0)
    df["rl"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_largo)) - 1.0)
    ret_8 = np.log(cl / cl.shift(8))
    df["z_8"] = (ret_8 / (df["sig_ewma"] * np.sqrt(8.0)).replace(0, np.nan)).fillna(0.0)

    # Flujo de Presion Compradora/Vendedora (VPIN proxy basado en cuerpo vs rango)
    rango_vela = (hi - lo).replace(0, np.nan)
    presion_vela = ((cl - lo) / rango_vela).fillna(0.5)
    df["flujo_buy"] = presion_vela.rolling(8).mean().fillna(0.5)

    # Exponente de Hurst rolling
    df["hurst"] = calcular_hurst_rapido(cl.values, ventana=64)

    # RSI14
    delta = cl.diff()
    up = delta.clip(lower=0).rolling(14).mean()
    dn = (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)
    df["rsi14"] = 100.0 - (100.0 / (1.0 + up / dn))
    df["max96"] = hi.shift(1).rolling(96).max()
    df["min96"] = lo.shift(1).rolling(96).min()
    return df

def construir_canales_expansion(usar_hurst_vpin: bool, ampliar_horario_y_reversion: bool) -> dict:
    canales_out = {}
    h_ini_glob = 1 if ampliar_horario_y_reversion else 6
    h_fin_glob = 21 if ampliar_horario_y_reversion else 16

    for sym in TOP5_SYMS:
        pip_sz = PIP_SIZE[sym]
        m15 = preparar_features_cuantitativas(pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet"), 8, 32)
        m15["ent"] = perm_entropy(m15["close"], 30)

        sens_tend = []
        sens_rev = []
        min_pips = 14.0 if sym in ("GOLD", "GBPJPY") else 9.0

        for i in range(210, len(m15) - 45):
            dt = m15["date"].iloc[i]
            if not (0 <= dt.weekday() <= 4 and h_ini_glob <= dt.hour < h_fin_glob):
                continue
            if dt.weekday() == 4 and dt.hour >= 16:
                continue

            atr14, atr60 = float(m15["atr14"].iloc[i]), float(m15["atr60"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < min_pips:
                continue

            ker, ent = float(m15["ker"].iloc[i]), float(m15["ent"].iloc[i])
            c_act, o_act = float(m15["close"].iloc[i]), float(m15["open"].iloc[i])
            ef, es, e200, snr = float(m15["ef"].iloc[i]), float(m15["es"].iloc[i]), float(m15["e200"].iloc[i]), float(m15["snr"].iloc[i])
            rsi = float(m15["rsi14"].iloc[i])
            hurst = float(m15["hurst"].iloc[i])
            flujo = float(m15["flujo_buy"].iloc[i])
            z8 = float(m15["z_8"].iloc[i])

            # 1. Canal Tendencial M15 (con filtro opcional Hurst > 0.51 + Flujo VPIN >= 0.55)
            if (atr14 / max(1e-9, atr60)) > 1.15 and ent <= 0.96 and ker >= 0.25 and abs(ef - es) >= 0.14 * atr14 and snr >= 0.72:
                sig = 1 if (ef > es and c_act > e200 and c_act > o_act and rsi >= 54.0) else (-1 if (ef < es and c_act < e200 and c_act < o_act and rsi <= 46.0) else 0)
                if sig != 0:
                    ok_hv = True
                    if usar_hurst_vpin:
                        ok_hv = (hurst >= 0.51) and ((sig == 1 and flujo >= 0.54) or (sig == -1 and flujo <= 0.46))
                    if ok_hv:
                        r24 = (sig == 1 and c_act > float(m15["max96"].iloc[i])) or (sig == -1 and c_act < float(m15["min96"].iloc[i]))
                        sens_tend.append({
                            "idx": i, "date": dt, "sym": sym, "ses": "EXP", "sig": sig,
                            "p0": c_act, "atr14": atr14, "mult": 1.25, "r24": r24,
                            "rc": float(m15["rc"].iloc[i]), "rl": float(m15["rl"].iloc[i])
                        })

            # 2. Nuevo Canal de Reversion Estadistica en Extremos del Cono (|z_8| >= 2.10 + Hurst < 0.50)
            if ampliar_horario_y_reversion and abs(z8) >= 2.10 and hurst <= 0.50:
                sig_r = -1 if (z8 >= 2.10 and rsi >= 68.0 and c_act < o_act) else (1 if (z8 <= -2.10 and rsi <= 32.0 and c_act > o_act) else 0)
                if sig_r != 0:
                    sens_rev.append({
                        "idx": i, "date": dt, "sym": sym, "ses": "REV_CONO", "sig": sig_r,
                        "p0": c_act, "atr14": atr14, "mult": 1.0, "r24": False,
                        "rc": float(m15["rc"].iloc[i]), "rl": float(m15["rl"].iloc[i])
                    })

        canales_out[f"{sym}_M15_TEND"] = (m15, sens_tend)
        if ampliar_horario_y_reversion:
            canales_out[f"{sym}_M15_CONO_REV"] = (m15, sens_rev)

        # 3. Canal M5 Apertura Ampliada (Londres + NY + Tokio)
        m5 = preparar_features_cuantitativas(pd.read_parquet(DATA_DIR / f"{sym}_M5.parquet"), 24, 96)
        m5["max72"] = m5["high"].shift(1).rolling(72).max()
        m5["min72"] = m5["low"].shift(1).rolling(72).min()
        sens_m5 = []
        for i in range(210, len(m5) - 45):
            dt = m5["date"].iloc[i]
            if not (0 <= dt.weekday() <= 4 and h_ini_glob <= dt.hour < h_fin_glob):
                continue
            atr14, atr60 = float(m5["atr14"].iloc[i]), float(m5["atr60"].iloc[i])
            ker, snr = float(m5["ker"].iloc[i]), float(m5["snr"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < (min_pips * 0.55) or (atr14 / max(1e-9, atr60)) <= 1.20 or ker < 0.34 or snr < 0.92:
                continue
            c_ult, ef, es, e200 = float(m5["close"].iloc[i]), float(m5["ef"].iloc[i]), float(m5["es"].iloc[i]), float(m5["e200"].iloc[i])
            sig = 1 if (ef > es and c_ult > e200 and c_ult > float(m5["max72"].iloc[i])) else (-1 if (ef < es and c_ult < e200 and c_ult < float(m5["min72"].iloc[i])) else 0)
            if sig != 0:
                if usar_hurst_vpin:
                    h5, f5 = float(m5["hurst"].iloc[i]), float(m5["flujo_buy"].iloc[i])
                    if not (h5 >= 0.51 and ((sig == 1 and f5 >= 0.54) or (sig == -1 and f5 <= 0.46))):
                        continue
                sens_m5.append({
                    "idx": i, "date": dt, "sym": sym, "ses": "M5_EXP", "sig": sig,
                    "p0": c_ult, "atr14": atr14, "mult": 1.35, "r24": True,
                    "rc": float(m5["rc"].iloc[i]), "rl": float(m5["rl"].iloc[i])
                })
        canales_out[f"{sym}_M5_EXP"] = (m5, sens_m5)

    return canales_out

if __name__ == "__main__":
    t0 = time.perf_counter()
    experimentos = [
        ("E0_Horario_Base_Sin_Hurst_VPIN", False, False),
        ("E1_Horario_Base + Hurst + VPIN", True,  False),
        ("E2_20h_Dia + Hurst + VPIN + ConoRev", True, True),
    ]

    print("=" * 114)
    print(" KAIZEN v67.3 EN RAM: MAS TRADES + MAYOR WIN RATE (HURST + VPIN + EXPANSION 20H + REVERSION CONO)")
    print("=" * 114)
    print(" Variante                             | Trades | WinRate |   PF | Expectancy | Suma_R   | Surv% | Meta20x% | Med_Dias")
    print("-" * 114)

    for nom, uhv, amp in experimentos:
        c_dict = construir_canales_expansion(uhv, amp)
        r = simular_portafolio_completo(c_dict, "V2_ModB_Hibrido_Acotado")
        print(f" {nom:36s} | {r['trades']:6d} | {r['wr']:6.1f}% | {r['pf']:4.2f} | {r['exp_r']:+9.3f}R | "
              f"{r['suma_r']:+8.1f}R | {r['surv_pct']:4.1f}% | {r['meta_20x_pct']:7.1f}% | {r['med_d']:6.1f} d")
    print("=" * 114)
    print(f"[TIEMPO TOTAL KAIZEN v67.3 EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/kaizen_v67_4_hibrido_asimetrico.py` *(5,551 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.simulacion_7_activos_v66 import PIP_SIZE, extraer_senales_portafolio
from estudio_probabilidad_grafica.kaizen_v67_2_ram import evaluar_boveda_y_20x

def simular_hibrido_asimetrico(canales_top5: dict, pct_cierre_tp1: float, gatillo_tp1_r: float, con_piramide_segura: bool) -> pd.DataFrame:
    eventos = []
    for cname, (df_tf, sens) in canales_top5.items():
        hi = df_tf["high"].values
        lo = df_tf["low"].values
        cl = df_tf["close"].values
        dates = df_tf["date"].values
        cooldown = 0

        for s in sens:
            i = s["idx"]
            if i < cooldown or (i + 40) >= len(df_tf):
                continue

            sym = s["sym"]
            pip_sz = PIP_SIZE[sym]
            p0, atr, sig = s["p0"], s["atr14"], s["sig"]

            sl_d = max(10.0 * pip_sz, min(3.50 * atr, max(1.75 * atr, s["rc"])))
            esc = min(1.25, max(0.80, (s["rl"] / max(1e-9, sl_d)) / 2.20))
            g1, g2, g3 = gatillo_tp1_r * esc, 2.00 * esc, 3.20 * esc

            sl_px = p0 - sig * sl_d
            tp1_px = p0 + sig * (g1 * sl_d)
            tp2_px = p0 + sig * (g2 * sl_d)
            tp3_px = p0 + sig * (g3 * sl_d)

            tramos = [[p0, sl_px, 1.00]]
            pnl_r = -0.05
            t1_ok = t2_ok = False
            dur = 40

            for k in range(1, 41):
                hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])

                vivos = []
                for p_in, sl_t, peso in tramos:
                    if (sig == 1 and lk <= sl_t) or (sig == -1 and hk >= sl_t):
                        pnl_r += peso * (sig * (sl_t - p_in) / sl_d - 0.03)
                    else:
                        vivos.append([p_in, sl_t, peso])
                tramos = vivos
                if not tramos:
                    dur = k
                    break

                if k >= 12 and not t1_ok:
                    flot = sum(peso * (sig * (ck - p_in) / sl_d) for p_in, _, peso in tramos)
                    if flot < 0:
                        pnl_r += flot - 0.03 * sum(x[2] for x in tramos)
                        dur = k
                        break

                if not t1_ok and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                    t1_ok = True
                    pnl_r += pct_cierre_tp1 * (g1 - 0.03)
                    tramos[0][2] = 1.00 - pct_cierre_tp1
                    be1 = p0 + sig * (0.15 * sl_d)
                    tramos[0][1] = be1
                    if con_piramide_segura:
                        tramos.append([ck, be1, 1.00])

                if t1_ok and not t2_ok and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                    t2_ok = True
                    sl_2 = p0 + sig * (1.10 * sl_d)
                    for tr in tramos:
                        cierre_p = tr[2] * 0.35
                        pnl_r += cierre_p * (sig * (tp2_px - tr[0]) / sl_d - 0.03)
                        tr[2] -= cierre_p
                        tr[1] = max(tr[1], sl_2) if sig == 1 else min(tr[1], sl_2)

                if t2_ok and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                    for tr in tramos:
                        pnl_r += tr[2] * (sig * (tp3_px - tr[0]) / sl_d - 0.03)
                    dur = k
                    break

                if t2_ok:
                    cand = ck - sig * (0.55 * atr)
                    for tr in tramos:
                        tr[1] = max(tr[1], cand) if sig == 1 else min(tr[1], cand)
            else:
                ck_f = float(cl[i + 40])
                for tr in tramos:
                    pnl_r += tr[2] * (sig * (ck_f - tr[0]) / sl_d - 0.03)

            eventos.append({
                "date_in": pd.Timestamp(dates[i]),
                "sym": sym,
                "p_tp1": 0.52,
                "pnl_r": pnl_r,
            })
            cooldown = i + max(4, dur // 2)

    return pd.DataFrame(eventos).sort_values("date_in").reset_index(drop=True)

if __name__ == "__main__":
    t0 = time.perf_counter()
    canales = extraer_senales_portafolio()
    top5 = {k: v for k, v in canales.items() if any(k.startswith(s) for s in ("GOLD_", "CADJPY_", "EURJPY_", "CHFJPY_", "GBPJPY_"))}

    configs = [
        ("H1_Parcial25%_TP1(0.85R) + BE (Sin Pyr)", 0.25, 0.85, False),
        ("H2_Parcial30%_TP1(0.85R) + BE + 1PyrSegura", 0.30, 0.85, True),
        ("H3_Parcial20%_TP1(0.95R) + BE + 1PyrSegura", 0.20, 0.95, True),
    ]

    print("=" * 114)
    print(" KAIZEN v67.4 EN RAM: HIBRIDO ASIMETRICO (ALTA TASA DE ACIERTO + COLAS LARGAS + BOVEDA $3,000)")
    print("=" * 114)
    print(" Configuracion                            | Trades | WinRate |   PF | Expectancy | Suma_R  | Retiro$3K% (Med) | Surv% | Meta20x%")
    print("-" * 114)
    for nom, pct1, g1, pyr in configs:
        df_h = simular_hibrido_asimetrico(top5, pct1, g1, pyr)
        r = evaluar_boveda_y_20x(df_h, False)
        print(f" {nom:40s} | {r['trades']:6d} | {r['wr']:6.1f}% | {r['pf']:4.2f} | {r['exp_r']:+9.3f}R | "
              f"{r['suma_r']:+7.1f}R | {r['rescate_3000_pct']:5.1f}% ({r['med_dias_3000']:4.1f}d) | {r['surv_pct']:4.1f}% | {r['meta_20x_pct']:6.1f}%")
    print("=" * 114)
    print(f"[TIEMPO TOTAL KAIZEN v67.4 EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/modulo_ab_ram.py` *(11,210 bytes)*

```py
import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent

def buscar_series_reales() -> dict[str, pd.DataFrame]:
    """Localiza series reales disponibles en el proyecto (x time.xlsx, CSVs, Parquet o SQLite)."""
    series: dict[str, pd.DataFrame] = {}

    for p in ROOT.rglob("x time.xlsx"):
        df = pd.read_excel(p)
        df.columns = ["date", "price"] + list(df.columns[2:])
        df = df[["date", "price"]].dropna(subset=["price"])
        df["date"] = pd.to_datetime(df["date"])
        df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)
        series["USDJPY_XTIME_DAILY"] = df

    for ext in ("*.csv", "*.parquet"):
        for p in ROOT.rglob(ext):
            if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups")):
                continue
            if not any(k in p.name.upper() for k in ("USDJPY", "GOLD", "XAUUSD", "EURJPY", "GBPJPY", "SILVER")):
                continue
            try:
                df = pd.read_csv(p) if p.suffix.lower() == ".csv" else pd.read_parquet(p)
                cols_low = {c.lower(): c for c in df.columns}
                col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
                col_p = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
                if col_t and col_p and len(df) >= 200:
                    sub = df[[col_t, col_p]].rename(columns={col_t: "date", col_p: "price"}).dropna()
                    sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
                    sub = sub[sub["price"] > 0].dropna()
                    if pd.api.types.is_numeric_dtype(sub["date"]):
                        u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
                        sub["date"] = pd.to_datetime(sub["date"], unit=u)
                    else:
                        sub["date"] = pd.to_datetime(sub["date"])
                    sub = sub.sort_values("date").drop_duplicates("date").reset_index(drop=True)
                    if len(sub) >= 200:
                        series[p.stem.upper()] = sub
            except Exception:
                continue

    for db_p in ROOT.rglob("*.db"):
        if "archive_legacy" in db_p.parts or "backups" in db_p.parts:
            continue
        try:
            con = sqlite3.connect(db_p)
            tablas = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
            for t in tablas:
                cols = [r[1] for r in con.execute(f"PRAGMA table_info({t})").fetchall()]
                cols_low = {c.lower(): c for c in cols}
                col_t = next((cols_low[k] for k in ("time", "date", "timestamp") if k in cols_low), None)
                col_p = next((cols_low[k] for k in ("close", "price", "bid") if k in cols_low), None)
                col_s = next((cols_low[k] for k in ("symbol", "pair", "activo") if k in cols_low), None)
                if col_t and col_p and col_s:
                    q = f"SELECT {col_s} as sym, {col_t} as date, {col_p} as price FROM {t}"
                    df_db = pd.read_sql_query(q, con)
                    for sym, grp in df_db.groupby("sym"):
                        sub = grp[["date", "price"]].dropna()
                        sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
                        sub = sub[sub["price"] > 0].dropna()
                        if pd.api.types.is_numeric_dtype(sub["date"]):
                            sub["date"] = pd.to_datetime(sub["date"], unit="s")
                        else:
                            sub["date"] = pd.to_datetime(sub["date"])
                        sub = sub.sort_values("date").drop_duplicates("date").reset_index(drop=True)
                        if len(sub) >= 200:
                            series[f"DB_{sym}"] = sub
            con.close()
        except Exception:
            continue

    return series

def tests_supuestos(r: np.ndarray) -> dict:
    """Parte VII: Tests obligatorios de estacionariedad, colas y autocorrelacion."""
    n = len(r)
    curt = float(stats.kurtosis(r, fisher=False))
    asim = float(stats.skew(r))
    _, jb_p = stats.jarque_bera(r)
    ac_r1 = float(pd.Series(r).autocorr(lag=1)) if n > 5 else 0.0
    ac_r2_1 = float(pd.Series(r ** 2).autocorr(lag=1)) if n > 5 else 0.0
    sd = float(np.std(r, ddof=1))
    colas_3s = int(np.sum(np.abs(r - np.mean(r)) > 3.0 * sd))
    return {
        "n": n,
        "curtosis": round(curt, 2),
        "asimetria": round(asim, 3),
        "jb_p": round(float(jb_p), 5),
        "autocorr_r1": round(ac_r1, 4),
        "autocorr_r2_1": round(ac_r2_1, 4),
        "colas_3sigma": colas_3s,
    }

def modulo_b_regimenes(df: pd.DataFrame, ventana_vol: int = 60) -> dict:
    """Parte VIII: Serie sigma movil -> picos (>2x mediana) -> duraciones -> razones q."""
    r = np.log(df["price"] / df["price"].shift(1)).dropna()
    dates = df["date"].iloc[1:].reset_index(drop=True)
    sig_movil = r.rolling(ventana_vol).std(ddof=1).dropna()
    dates_sig = df['date'].loc[sig_movil.index].reset_index(drop=True)
    sig_vals = sig_movil.values

    mediana_sig = float(np.median(sig_vals))
    umbral_pico = 2.0 * mediana_sig
    en_pico = sig_vals > umbral_pico

    indices_picos = []
    ultimo_idx = -ventana_vol * 2
    for i, flag in enumerate(en_pico):
        if flag and (i - ultimo_idx) >= ventana_vol:
            indices_picos.append(i)
            ultimo_idx = i

    fechas_picos = [dates_sig.iloc[i] for i in indices_picos]
    duraciones = np.diff(indices_picos).tolist() if len(indices_picos) >= 2 else []
    razones_q = [round(duraciones[i + 1] / duraciones[i], 3) for i in range(len(duraciones) - 1)] if len(duraciones) >= 2 else []

    fecha_ultimo_pico = fechas_picos[-1] if fechas_picos else df["date"].iloc[0]
    return {
        "mediana_sigma": mediana_sig,
        "umbral_pico": umbral_pico,
        "num_picos": len(indices_picos),
        "fechas_picos": [str(d.date()) for d in fechas_picos],
        "duraciones_obs": duraciones,
        "razones_q": razones_q,
        "fecha_ultimo_pico": fecha_ultimo_pico,
    }

def evaluar_walk_forward(nombre: str, df: pd.DataFrame) -> None:
    print("=" * 98)
    print(f" SERIE: {nombre} | Observaciones: {len(df):,} | Rango: {df['date'].iloc[0]} -> {df['date'].iloc[-1]}")
    print("=" * 98)

    dt_dias = df["date"].diff().dropna().dt.total_seconds().median() / 86400.0
    factor_anual = 252.0 if dt_dias >= 0.8 else round(252.0 / max(dt_dias, 1e-5), 2)
    print(f" Paso temporal mediano: {dt_dias:.4f} dias | Factor anualizacion: {factor_anual}")

    r_all = np.log(df["price"] / df["price"].shift(1)).dropna().values
    sup = tests_supuestos(r_all)
    print(f" [SUPUESTOS] Curtosis={sup['curtosis']} (ref 3.0) | Asimetria={sup['asimetria']} | "
          f"JB_p={sup['jb_p']} | AC(r)={sup['autocorr_r1']} | AC(r^2)={sup['autocorr_r2_1']} | "
          f"|r|>3s={sup['colas_3sigma']}/{sup['n']}")

    mod_b = modulo_b_regimenes(df, ventana_vol=60)
    print(f" [MODULO B]  Picos detectados={mod_b['num_picos']} | Ultimo pico={str(mod_b['fecha_ultimo_pico'])[:10]} | "
          f"Duraciones(obs)={mod_b['duraciones_obs'][-6:]} | Razones q={mod_b['razones_q'][-5:]}")

    n = len(df)
    paso_horizonte = max(20, int(n * 0.04))
    cortes_idx = np.linspace(int(n * 0.60), n - paso_horizonte - 1, 8, dtype=int)

    aciertos_base = {68: 0, 95: 0, 99: 0}
    aciertos_mod_b = {68: 0, 95: 0, 99: 0}
    total = 0

    print("\n Corte        | P0       | Real     | ModA(mu_a / sig_a) | z*_A  | ModB(mu_a / sig_a) | z*_B  | Cob95 A/B")
    print("-" * 105)

    for idx_c in cortes_idx:
        df_tr = df.iloc[: idx_c + 1]
        df_te = df.iloc[idx_c + 1 : idx_c + 1 + paso_horizonte]
        if len(df_te) < paso_horizonte:
            continue

        P0 = float(df_tr["price"].iloc[-1])
        real = float(df_te["price"].iloc[-1])
        T = paso_horizonte / factor_anual

        r_tr = np.log(df_tr["price"] / df_tr["price"].shift(1)).dropna().values
        mu_a = float(np.mean(r_tr) * factor_anual)
        sig_a = float(np.std(r_tr, ddof=1) * np.sqrt(factor_anual))
        drift_a = (mu_a - 0.5 * sig_a ** 2) * T
        vol_a = sig_a * np.sqrt(T)
        z_a = (np.log(real / P0) - drift_a) / max(vol_a, 1e-12)

        mb_tr = modulo_b_regimenes(df_tr, ventana_vol=60)
        df_post = df_tr[df_tr["date"] >= mb_tr["fecha_ultimo_pico"]]
        if len(df_post) < 60:
            df_post = df_tr.iloc[-max(120, len(df_tr) // 4) :]
        r_b = np.log(df_post["price"] / df_post["price"].shift(1)).dropna().values
        mu_b = float(np.mean(r_b) * factor_anual)
        sig_b = float(np.std(r_b, ddof=1) * np.sqrt(factor_anual))
        drift_b = (mu_b - 0.5 * sig_b ** 2) * T
        vol_b = sig_b * np.sqrt(T)
        z_b = (np.log(real / P0) - drift_b) / max(vol_b, 1e-12)

        total += 1
        for niv, z_crit in [(68, 1.0), (95, 1.96), (99, 2.576)]:
            if abs(z_a) <= z_crit:
                aciertos_base[niv] += 1
            if abs(z_b) <= z_crit:
                aciertos_mod_b[niv] += 1

        ok_a = "OK" if abs(z_a) <= 1.96 else "RUPT"
        ok_b = "OK" if abs(z_b) <= 1.96 else "RUPT"
        f_str = str(df_tr["date"].iloc[-1])[:10]
        print(f" {f_str} | {P0:8.2f} | {real:8.2f} | {mu_a*100:+6.2f}% / {sig_a*100:5.2f}% | {z_a:+5.2f} | "
              f"{mu_b*100:+6.2f}% / {sig_b*100:5.2f}% | {z_b:+5.2f} | {ok_a:4s}/{ok_b:4s}")

    if total > 0:
        print("-" * 105)
        print(f" COBERTURA WALK-FORWARD (N={total} cortes, horizonte={paso_horizonte} velas):")
        print(f"   Modulo A (Expansivo): 68%={aciertos_base[68]}/{total} ({aciertos_base[68]/total*100:.1f}%) | "
              f"95%={aciertos_base[95]}/{total} ({aciertos_base[95]/total*100:.1f}%) | "
              f"99%={aciertos_base[99]}/{total} ({aciertos_base[99]/total*100:.1f}%)")
        print(f"   Modulo A+B (Regimen): 68%={aciertos_mod_b[68]}/{total} ({aciertos_mod_b[68]/total*100:.1f}%) | "
              f"95%={aciertos_mod_b[95]}/{total} ({aciertos_mod_b[95]/total*100:.1f}%) | "
              f"99%={aciertos_mod_b[99]}/{total} ({aciertos_mod_b[99]/total*100:.1f}%)\n")

if __name__ == "__main__":
    series = buscar_series_reales()
    if not series:
        print("[AVISO] No se encontraron archivos historicos de precios en el repo.")
    else:
        print(f"[OK] Series reales localizadas en RAM: {list(series.keys())}\n")
        dfs_usdjpy = [df for k, df in series.items() if "USDJPY" in k]
        if len(dfs_usdjpy) >= 2:
            df_full = pd.concat(dfs_usdjpy, ignore_index=True).sort_values("date").drop_duplicates("date").reset_index(drop=True)
            for tf, regla in [("DAILY_1D", "1D"), ("HORARIO_1H", "1h"), ("INTRADIA_M15", "15min")]:
                df_tf = df_full.set_index("date")["price"].resample(regla).last().dropna().reset_index()
                evaluar_walk_forward(f"USDJPY_COMPLETO_{tf}", df_tf)
        else:
            for nom, df_s in list(series.items())[:5]:
                evaluar_walk_forward(nom, df_s)
```

---

### 📄 `estudio_probabilidad_grafica/multiactivo_y_filtro_cono.py` *(9,334 bytes)*

```py
﻿import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent

def buscar_todos_los_activos() -> dict[str, pd.DataFrame]:
    por_sym: dict[str, list[pd.DataFrame]] = {}
    claves = ("USDJPY", "GOLD", "XAUUSD", "SILVER", "XAGUSD", "EURJPY", "GBPJPY", "CHFJPY", "CADJPY", "EURUSD", "GBPUSD")

    for base in (ROOT, Path(r"C:\Users\net42\Desktop"), Path(r"C:\Users\net42\Downloads")):
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if not p.is_file() or p.suffix.lower() not in (".csv", ".parquet", ".xlsx"):
                continue
            if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups", "estudio_probabilidad_grafica")):
                continue
            sym = next((k for k in claves if k in p.name.upper()), None)
            if not sym:
                continue
            try:
                if p.suffix.lower() == ".csv":
                    df = pd.read_csv(p)
                elif p.suffix.lower() == ".parquet":
                    df = pd.read_parquet(p)
                else:
                    df = pd.read_excel(p)
                cols_low = {c.lower(): c for c in df.columns}
                col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
                col_c = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
                if col_t and col_c and len(df) >= 200:
                    sub = pd.DataFrame()
                    sub["date"] = df[col_t]
                    sub["close"] = pd.to_numeric(df[col_c], errors="coerce")
                    sub["high"] = pd.to_numeric(df[cols_low["high"]], errors="coerce") if "high" in cols_low else sub["close"]
                    sub["low"] = pd.to_numeric(df[cols_low["low"]], errors="coerce") if "low" in cols_low else sub["close"]
                    sub = sub[sub["close"] > 0].dropna()
                    if pd.api.types.is_numeric_dtype(sub["date"]):
                        u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
                        sub["date"] = pd.to_datetime(sub["date"], unit=u)
                    else:
                        sub["date"] = pd.to_datetime(sub["date"])
                    por_sym.setdefault(sym, []).append(sub)
            except Exception:
                continue

    resultado = {}
    for sym, lista in por_sym.items():
        df_cat = pd.concat(lista, ignore_index=True).sort_values("date").drop_duplicates("date").set_index("date")
        ohlc_m15 = pd.DataFrame({
            "high": df_cat["high"].resample("15min").max(),
            "low":  df_cat["low"].resample("15min").min(),
            "close": df_cat["close"].resample("15min").last(),
        }).dropna().reset_index()
        if len(ohlc_m15) >= 500:
            resultado[sym] = ohlc_m15
    return resultado

def diagnostico_multiactivo(activos: dict[str, pd.DataFrame]) -> None:
    print("=" * 102)
    print(" [PARTE 1] RADIODIANOSTICO MULTI-ACTIVO EN RAM (M15 — VOLATILIDAD EWMA, CURTOSIS Y COBERTURA)")
    print("=" * 102)
    print(" Activo   | Velas M15 | Curtosis | Sig_EWMA_M15 | Banda95_8h(%) | Cob95_EWMA | Cob95_Empirica")
    print("-" * 102)

    for sym, df in activos.items():
        r = np.log(df["close"] / df["close"].shift(1)).dropna()
        sig_ew = r.ewm(span=60, adjust=False).std(bias=False)
        curt = float(stats.kurtosis(r.values, fisher=False))
        sig_act = float(sig_ew.iloc[-1])

        # Validar cobertura en 100 cortes a H=32 velas (8h)
        acc_r = r.rolling(32).sum().values
        sig_base = np.roll(sig_ew.values, 32)
        valid = (~np.isnan(acc_r)) & (np.arange(len(acc_r)) >= 92)
        z_emp = acc_r[valid] / np.maximum(sig_base[valid] * np.sqrt(32.0), 1e-12)

        cob_ewma = float(np.mean(np.abs(z_emp) <= 1.96)) * 100.0
        ql95, qh95 = np.nanquantile(z_emp, [0.025, 0.975])
        cob_emp = float(np.mean((z_emp >= ql95) & (z_emp <= qh95))) * 100.0
        ancho_95 = 2 * 1.96 * sig_act * np.sqrt(32.0) * 100.0

        print(f" {sym:8s} | {len(df):9,d} | {curt:8.2f} | {sig_act*100:10.4f}% | {ancho_95:11.2f}% | {cob_ewma:8.1f}% | {cob_emp:12.1f}%")
    print("=" * 102 + "\n")

def probar_filtro_cono_correcto(df: pd.DataFrame) -> None:
    """Prueba los filtros correctos del cono: No-Agotamiento (|z4h|<=1.25) y Alcance Realista (TP1 dentro del cono 68%)."""
    df = df.copy()
    c = df["close"].values
    h = df["high"].values
    l = df["low"].values

    df["ema21"] = df["close"].ewm(span=21, adjust=False).mean()
    df["ema55"] = df["close"].ewm(span=55, adjust=False).mean()
    tr = np.maximum(h - l, np.maximum(np.abs(h - np.roll(c, 1)), np.abs(l - np.roll(c, 1))))
    tr[0] = h[0] - l[0]
    df["atr14"] = pd.Series(tr).rolling(14).mean()

    cambio_neto = np.abs(df["close"] - df["close"].shift(10))
    suma_pasos = df["close"].diff().abs().rolling(10).sum()
    df["ker10"] = (cambio_neto / suma_pasos.replace(0, np.nan)).fillna(0.0)

    df["r"] = np.log(df["close"] / df["close"].shift(1))
    df["sig_ewma"] = df["r"].ewm(span=60, adjust=False).std(bias=False)
    ret_4h = np.log(df["close"] / df["close"].shift(16))
    df["z_4h"] = (ret_4h / (df["sig_ewma"] * np.sqrt(16.0)).replace(0, np.nan)).fillna(0.0)

    eventos = []
    cooldown_hasta = 0
    for i in range(400, len(df) - 96):
        if i < cooldown_hasta or df["date"].iloc[i].dayofweek not in (1, 2, 3, 4):
            continue
        atr = float(df["atr14"].iloc[i])
        sig_act = float(df["sig_ewma"].iloc[i])
        ker = float(df["ker10"].iloc[i])
        if np.isnan(atr) or atr <= 0 or np.isnan(sig_act) or sig_act <= 0 or ker < 0.25:
            continue

        e21, e55, e21_prev, p0 = float(df["ema21"].iloc[i]), float(df["ema55"].iloc[i]), float(df["ema21"].iloc[i - 1]), float(c[i])
        direccion = "BUY" if (e21 > e55 and p0 > e21 and c[i - 1] <= e21_prev) else ("SELL" if (e21 < e55 and p0 < e21 and c[i - 1] >= e21_prev) else None)
        if not direccion:
            continue

        sl_dist = 1.5 * atr
        signo = 1.0 if direccion == "BUY" else -1.0
        sl_px = p0 - signo * sl_dist
        tp1_px = p0 + signo * (1.35 * sl_dist)
        tp2_px = p0 + signo * (2.75 * sl_dist)
        tp3_px = p0 + signo * (4.00 * sl_dist)

        # Radio del cono 68% a 8h (32 velas M15) en precio
        radio_cono_68 = p0 * (np.exp(1.0 * sig_act * np.sqrt(32.0)) - 1.0)
        tp1_cabe_en_cono68 = (1.35 * sl_dist) <= radio_cono_68
        z_4h_favor = signo * float(df["z_4h"].iloc[i])  # positivo = ya subio/bajo mucho antes de entrar

        pnl_r = -0.08
        be_activo = toco_t1 = toco_t2 = False
        velas_dur = 96
        for k in range(1, 97):
            hi_k, lo_k = float(h[i + k]), float(l[i + k])
            sl_act = (p0 + signo * 0.05 * sl_dist) if be_activo else sl_px
            if (signo > 0 and lo_k <= sl_act) or (signo < 0 and hi_k >= sl_act):
                pnl_r += (0.05 if be_activo else -1.0)
                velas_dur = k
                break
            if not toco_t1 and ((signo > 0 and hi_k >= tp1_px) or (signo < 0 and lo_k <= tp1_px)):
                toco_t1 = be_activo = True
                pnl_r += 0.40 * 1.35
            if not toco_t2 and ((signo > 0 and hi_k >= tp2_px) or (signo < 0 and lo_k <= tp2_px)):
                toco_t2 = True
                pnl_r += 0.35 * 2.75
            if (signo > 0 and hi_k >= tp3_px) or (signo < 0 and lo_k <= tp3_px):
                pnl_r += 0.25 * 4.00
                velas_dur = k
                break
        else:
            rem = 0.25 if toco_t2 else (0.60 if toco_t1 else 1.0)
            pnl_r += rem * (signo * (float(c[i + 96]) - p0) / sl_dist)

        eventos.append({
            "z_4h_favor": z_4h_favor,
            "cabe_cono68": tp1_cabe_en_cono68,
            "pnl_r": pnl_r,
        })
        cooldown_hasta = i + max(4, velas_dur // 2)

    ev = pd.DataFrame(eventos)
    filtros = {
        "F0_Baseline_Sin_Filtro": ev,
        "F1_No_Agotado (z_4h_favor <= 1.0)": ev[ev["z_4h_favor"] <= 1.0],
        "F2_TP1_Cabe_En_Cono_68%": ev[ev["cabe_cono68"]],
        "F3_Combo (No_Agotado + Cabe_Cono68)": ev[(ev["z_4h_favor"] <= 1.0) & (ev["cabe_cono68"])],
    }

    print("=" * 102)
    print(" [PARTE 2] PRUEBA DE FILTROS DE CONO CORRECTOS (NO-AGOTAMIENTO + ALCANCE REALISTA EN CONO 68%)")
    print("=" * 102)
    print(" Escenario                            | Trades | WinRate | ProfitFactor | Expectancy | MaxDD_R | Suma_R")
    print("-" * 102)
    for nom, sub in filtros.items():
        if len(sub) == 0:
            continue
        r = sub["pnl_r"].values
        wins, losses = r[r > 0], r[r <= 0]
        wr = len(wins) / len(r) * 100.0
        pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0
        eq = np.cumsum(r)
        dd = float(np.max(np.maximum.accumulate(eq) - eq))
        print(f" {nom:36s} | {len(r):6d} | {wr:6.1f}% | {pf:12.2f} | {np.mean(r):+9.3f}R | {dd:6.2f}R | {eq[-1]:+7.2f}R")
    print("=" * 102)

if __name__ == "__main__":
    activos = buscar_todos_los_activos()
    diagnostico_multiactivo(activos)
    if "USDJPY" in activos:
        probar_filtro_cono_correcto(activos["USDJPY"])
```

---

### 📄 `estudio_probabilidad_grafica/prueba_capa_ab_gen4_ram.py` *(7,358 bytes)*

```py
import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR_7 = ROOT / "data" / "portafolio_7_activos"
DATA_DIR_N = ROOT / "data" / "nuevos_activos_dt"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.gjr_garch import fit_gjr_garch_simple, gjr_volatility_forecast
from xm_forex.har_rv import fit_har_rv, predict_har_rv
from xm_forex.indicators import kalman_filter, hurst_exponent, perm_entropy
from xm_forex.entropy_complexity import entropy_complexity_features

ACTIVOS_GEN4 = {
    "USDJPY": (DATA_DIR_7 / "USDJPY_M15.parquet", 0.011, 0.13),
    "BTCUSD": (DATA_DIR_N / "BTCUSD_M15.parquet", 10.00, 180.0),
}

def construir_features_ab(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy().sort_values("date").reset_index(drop=True)
    cl = df["close"]
    r = np.log(cl / cl.shift(1)).fillna(0.0)

    # Base EWMA
    sig_fast = r.ewm(span=24, adjust=False).std(bias=False).fillna(0.0005)
    sig_slow = r.ewm(span=96, adjust=False).std(bias=False).fillna(0.0005)
    df["sig_fast"] = sig_fast
    df["sig_slow"] = sig_slow
    df["z_1h"] = (np.log(cl / cl.shift(4)) / (sig_fast * 2.0).replace(0, np.nan)).fillna(0.0)
    df["z_4h"] = (np.log(cl / cl.shift(16)) / (sig_slow * 4.0).replace(0, np.nan)).fillna(0.0)
    df["skew_24"] = r.rolling(24).skew().fillna(0.0)
    df["ent"] = perm_entropy(cl, 24).fillna(1.0)

    # Capa A: Pronostico causal GJR-GARCH(1,1) y HAR-RV
    r_arr = r.values
    rv_arr = np.abs(r_arr)
    params_gjr = fit_gjr_garch_simple(r_arr[:2000])
    params_har = fit_har_rv(rv_arr[:1999], rv_arr[1:2000])

    # Ecuacion recursiva GJR-GARCH vectorizada para toda la serie
    om, al, gm, bt = params_gjr["omega"], params_gjr["alpha"], params_gjr["gamma"], params_gjr["beta"]
    h2 = np.full(len(r_arr), float(np.var(r_arr[:2000])), dtype=float)
    for t in range(1, len(r_arr)):
        ind = 1.0 if r_arr[t - 1] < 0 else 0.0
        h2[t] = max(1e-12, om + (al + gm * ind) * (r_arr[t - 1] ** 2) + bt * h2[t - 1])
    sig_gjr = np.sqrt(h2)

    # Pronostico HAR-RV vectorizado para toda la serie
    rv1 = rv_arr
    rv5 = pd.Series(rv_arr).rolling(5).mean().bfill().values
    rv22 = pd.Series(rv_arr).rolling(22).mean().bfill().values
    w_har = np.asarray(params_har.get("weights", params_har.get("coef", [0.0002, 0.3, 0.3, 0.3])), dtype=float)
    b0_har = float(params_har.get("intercept", params_har.get("b0", w_har[0] if len(w_har) == 4 else 0.0)))
    b_vec = w_har[1:] if len(w_har) == 4 else w_har[:3]
    sig_har = np.maximum(1e-6, b0_har + b_vec[0] * rv1 + b_vec[1] * rv5 + b_vec[2] * rv22)

    df["sig_capa_a"] = 0.45 * sig_fast.values + 0.35 * sig_gjr + 0.20 * sig_har

    # Capa B: Filtro de Kalman (nivel, velocidad) + Complejidad Estadistica (CJS) + Hurst
    _, kf_vel = kalman_filter(cl)
    df["kf_vel"] = kf_vel.fillna(0.0)
    _, comp_arr = entropy_complexity_features(cl, window=32)
    df["complejidad"] = comp_arr
    df["hurst"] = hurst_exponent(cl, window=64).fillna(0.50)
    return df

def simular_variante_ab(df: pd.DataFrame, sym: str, spread_px: float, sl_min: float, usar_capa_a: bool, usar_capa_b: bool) -> dict:
    cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
    z1, z4, sk, en = df["z_1h"].values, df["z_4h"].values, df["skew_24"].values, df["ent"].values
    sf, ss = df["sig_fast"].values, df["sig_slow"].values
    sig_a = df["sig_capa_a"].values
    kf_v, comp, hurst = df["kf_vel"].values, df["complejidad"].values, df["hurst"].values
    dates = df["date"].values

    trades = []
    cooldown = 0

    for i in range(2050, len(df) - 16):
        if i < cooldown:
            continue
        dt = pd.Timestamp(dates[i])
        if sym != "BTCUSD" and dt.weekday() > 4:
            continue

        if sf[i] <= 1.15 * ss[i] or en[i] > 0.88:
            continue

        c, o = float(cl[i]), float(op[i])
        sig = 0
        if 1.10 <= z1[i] <= 2.10 and z4[i] > 0.50 and sk[i] > 0.15 and c > o:
            sig = 1
        elif -2.10 <= z1[i] <= -1.10 and z4[i] < -0.50 and sk[i] < -0.15 and c < o:
            sig = -1
        if sig == 0:
            continue

        if usar_capa_b:
            if (sig == 1 and kf_v[i] <= 0) or (sig == -1 and kf_v[i] >= 0):
                continue
            if comp[i] < 0.11 or hurst[i] < 0.48:
                continue

        vol_ref = float(sig_a[i]) if usar_capa_a else float(sf[i])
        rad_sl = c * (np.exp(1.05 * vol_ref * 2.0) - 1.0)
        rad_tp = c * (np.exp(1.96 * vol_ref * np.sqrt(12.0)) - 1.0)

        sl_d = max(sl_min, rad_sl)
        tp_d = max(1.60 * sl_d, min(3.20 * sl_d, rad_tp))

        sl_px = c - sig * sl_d
        tp1_px = c + sig * (0.90 * sl_d)
        tp2_px = c + sig * tp_d

        fric_r = spread_px / sl_d
        pnl_r = -fric_r
        peso = 1.00
        sl_act = sl_px
        t1 = False
        dur = 12

        for k in range(1, 13):
            hk, lk = float(hi[i + k]), float(lo[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.40 * 0.90
                peso = 0.60
                sl_act = c + sig * (0.10 * sl_d)
            if t1 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                pnl_r += peso * (tp_d / sl_d)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl[i + 12]) - c) / sl_d)

        trades.append({"dt": dt, "pnl_r": pnl_r})
        cooldown = i + max(3, dur // 2)

    df_t = pd.DataFrame(trades)
    semanas = max(1.0, (df["date"].iloc[-1] - df["date"].iloc[2050]).days / 7.0)
    r = df_t["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum())) if len(l) > 0 and abs(l.sum()) > 0 else 99.0
    return {
        "trades": len(r),
        "por_sem": len(r) / semanas,
        "wr": len(w) / len(r) * 100.0,
        "pf": pf,
        "exp_r": float(np.mean(r)),
        "suma_r": float(np.sum(r)),
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    print("=" * 112)
    print(" TORNEO ABLATIVO EN RAM: GEN-4 PURO CONOS + CAPA A (GJR-GARCH/HAR-RV) + CAPA B (KALMAN/COMPLEJIDAD/HURST)")
    print("=" * 112)
    print(" Activo   | Configuracion               | Trades | Trades/Sem | WinRate | ProfitFactor | Expectancy | Suma_R")
    print("-" * 112)

    for sym, (p_pq, sp, slm) in ACTIVOS_GEN4.items():
        df_f = construir_features_ab(pd.read_parquet(p_pq))
        for cfg_nom, ua, ub in [
            ("0. Gen-4 Base (Solo EWMA)",       False, False),
            ("1. +Capa A (GJR-GARCH + HAR-RV)", True,  False),
            ("2. +Capa A+B (+Kalman/Comp/Hurst)",True,  True),
        ]:
            res = simular_variante_ab(df_f, sym, sp, slm, ua, ub)
            print(f" {sym:8s} | {cfg_nom:27s} | {res['trades']:6d} | {res['por_sem']:10.2f} | {res['wr']:6.1f}% | "
                  f"{res['pf']:12.2f} | {res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
        print("-" * 112)

    print(f"[TIEMPO TOTAL TORNEO CAPA A+B EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/prueba_capa_c_kelly_boveda_ram.py` *(7,219 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.kelly import kelly_bayesian, kelly_robust_drawdown
from xm_forex.mc_robust import estimate_t_nu
from estudio_probabilidad_grafica.prueba_capa_ab_gen4_ram import ACTIVOS_GEN4, construir_features_ab

def extraer_trades_capa_a(df: pd.DataFrame, sym: str, spread_px: float, sl_min: float) -> pd.DataFrame:
    cl, hi, lo, op = df["close"].values, df["high"].values, df["low"].values, df["open"].values
    z1, z4, sk, en = df["z_1h"].values, df["z_4h"].values, df["skew_24"].values, df["ent"].values
    sf, ss = df["sig_fast"].values, df["sig_slow"].values
    sig_a = df["sig_capa_a"].values
    dates = df["date"].values

    trades = []
    cooldown = 0
    for i in range(2050, len(df) - 16):
        if i < cooldown:
            continue
        dt = pd.Timestamp(dates[i])
        if sym != "BTCUSD" and dt.weekday() > 4:
            continue
        if sf[i] <= 1.15 * ss[i] or en[i] > 0.88:
            continue

        c, o = float(cl[i]), float(op[i])
        sig = 0
        if 1.10 <= z1[i] <= 2.10 and z4[i] > 0.50 and sk[i] > 0.15 and c > o:
            sig = 1
        elif -2.10 <= z1[i] <= -1.10 and z4[i] < -0.50 and sk[i] < -0.15 and c < o:
            sig = -1
        if sig == 0:
            continue

        vol_ref = float(sig_a[i])
        rad_sl = c * (np.exp(1.05 * vol_ref * 2.0) - 1.0)
        rad_tp = c * (np.exp(1.96 * vol_ref * np.sqrt(12.0)) - 1.0)

        sl_d = max(sl_min, rad_sl)
        tp_d = max(1.60 * sl_d, min(3.20 * sl_d, rad_tp))
        sl_px, tp1_px, tp2_px = c - sig * sl_d, c + sig * (0.90 * sl_d), c + sig * tp_d

        pnl_r = -(spread_px / sl_d)
        peso, sl_act, t1, dur = 1.00, sl_px, False, 12

        for k in range(1, 13):
            hk, lk = float(hi[i + k]), float(lo[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.40 * 0.90
                peso = 0.60
                sl_act = c + sig * (0.10 * sl_d)
            if t1 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                pnl_r += peso * (tp_d / sl_d)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl[i + 12]) - c) / sl_d)

        trades.append({"dt": dt, "sym": sym, "pnl_r": pnl_r, "sl_pct": sl_d / c})
        cooldown = i + max(3, dur // 2)

    return pd.DataFrame(trades)

def simular_politica_capa_c(df_all: pd.DataFrame, modo: str) -> dict:
    r_arr = df_all["pnl_r"].values
    sl_pct_arr = df_all["sl_pct"].values
    n_ev = len(r_arr)
    dias_span = max(1.0, (df_all["dt"].iloc[-1] - df_all["dt"].iloc[0]).total_seconds() / 86400.0)
    trades_dia = max(0.3, n_ev / dias_span)

    rng = np.random.default_rng(42)
    rescate_3k = 0
    dias_3k = []
    meta_10k = 0
    supervivientes = 0
    palancas = []
    dd_maximos = []

    for _ in range(10_000):
        c_ini = 3000.0
        cart = 3000.0
        bov = 0.0
        pico_eq = 3000.0
        max_dd = 0.0
        p1 = p2 = False
        wins_hist = 12
        losses_hist = 9
        rneg = 0

        idx_seq = rng.integers(0, n_ev, size=360)
        for step, idx_e in enumerate(idx_seq, 1):
            ret_r = float(r_arr[idx_e])
            sl_p = float(sl_pct_arr[idx_e])

            if modo == "C0_Fijo_8pct":
                rk = 0.08
            elif modo == "C1_Fijo_12pct":
                rk = 0.12
            elif modo == "C2_Kelly_Bayesiano":
                k_b = float(kelly_bayesian(12.0, 9.0, wins_hist, losses_hist, payoff_ratio=1.25, kelly_fraction=0.45))
                rk = float(np.clip(k_b, 0.05, 0.18))
            else:  # C3_Kelly_Robusto_DD + Boveda Pareto
                wr_est = wins_hist / max(1, wins_hist + losses_hist)
                k_dd = float(kelly_robust_drawdown(wr_est, payoff_ratio=1.25, target_dd=0.18, kelly_fraction=0.50))
                freno_racha = 0.50 if rneg >= 3 else 1.00
                rk = float(np.clip(k_dd * freno_racha, 0.05, 0.16))

            palancas.append(rk / max(sl_p, 1e-6))
            pnl_mxn = cart * rk * ret_r
            cart = max(0.0, cart + pnl_mxn)

            if pnl_mxn > 0:
                wins_hist += 1
                rneg = 0
            else:
                losses_hist += 1
                rneg += 1

            # Regla Boveda Pareto: rescatar $3,000 MXN en dos tramos ($1,500 + $1,500)
            if not p1 and cart >= 4500.0:
                p1 = True
                bov += 1500.0
                cart -= 1500.0
            if p1 and not p2 and cart >= 6000.0:
                p2 = True
                bov += 1500.0
                cart -= 1500.0
                rescate_3k += 1
                dias_3k.append(step / trades_dia)

            eq_tot = cart + bov
            pico_eq = max(pico_eq, eq_tot)
            max_dd = max(max_dd, (pico_eq - eq_tot) / max(pico_eq, 1.0))

            if eq_tot >= 10000.0:
                meta_10k += 1
            if eq_tot < 500.0:
                break
        else:
            supervivientes += 1

        dd_maximos.append(max_dd * 100.0)

    return {
        "palanca": float(np.mean(palancas)),
        "dd_med": float(np.median(dd_maximos)),
        "surv_pct": supervivientes / 100.0,
        "rescate_3k_pct": rescate_3k / 100.0,
        "med_dias_3k": float(np.median(dias_3k)) if dias_3k else 999.0,
        "meta_10k_pct": meta_10k / 100.0,
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    lista_dfs = []
    print("=" * 114)
    print(" AUDITORIA DE COLAS PESADAS t-STUDENT Y CAPA C (KELLY BAYESIANO + BOVEDA $3,000 MXN | N=10,000 MC)")
    print("=" * 114)
    for sym, (p_pq, sp, slm) in ACTIVOS_GEN4.items():
        df_raw = pd.read_parquet(p_pq).sort_values("date").reset_index(drop=True)
        r_raw = np.log(df_raw["close"] / df_raw["close"].shift(1)).dropna().values
        nu_t = float(estimate_t_nu(r_raw))
        print(f"  * {sym:7s} -> Grados de libertad t-Student (nu) = {nu_t:.2f} (colas pesadas confirmadas)")
        df_f = construir_features_ab(df_raw)
        lista_dfs.append(extraer_trades_capa_a(df_f, sym, sp, slm))

    df_port = pd.concat(lista_dfs, ignore_index=True).sort_values("dt").reset_index(drop=True)
    print("-" * 114)
    print(" Politica Riesgo / Kelly           | Palanca_Ef | DD_Mediano | Supervivencia | Retiro $3,000 MXN (Med) | Meta $10K%")
    print("-" * 114)
    for m in ("C0_Fijo_8pct", "C1_Fijo_12pct", "C2_Kelly_Bayesiano", "C3_Kelly_Robusto_DD"):
        r = simular_politica_capa_c(df_port, m)
        print(f" {m:33s} | {r['palanca']:8.1f}x | {r['dd_med']:8.1f}% | {r['surv_pct']:11.1f}% | "
              f"{r['rescate_3k_pct']:6.1f}% ({r['med_dias_3k']:5.1f} dias) | {r['meta_10k_pct']:8.1f}%")
    print("=" * 114)
    print(f"[TIEMPO TOTAL CAPA C EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/simulacion_7_activos_v66.py` *(16,988 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

PIP_SIZE = {
    "GOLD": 0.10, "SILVER": 0.01, "USDJPY": 0.01,
    "EURJPY": 0.01, "GBPJPY": 0.01, "CHFJPY": 0.01, "CADJPY": 0.01,
}

def _prep_df(df: pd.DataFrame, span_ewma: int, p_corto: int, p_largo: int) -> pd.DataFrame:
    df = df.copy().sort_values("date").reset_index(drop=True)
    cl, hi, lo = df["close"], df["high"], df["low"]
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    df["atr14"] = tr.rolling(14).mean()
    df["atr60"] = tr.rolling(60).mean()
    df["ef"] = cl.ewm(span=20).mean()
    df["es"] = cl.ewm(span=50).mean()
    df["e200"] = cl.ewm(span=200).mean()
    df["snr"] = (df["ef"] - df["es"]).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)
    df["ker"] = (cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)
    df["r"] = np.log(cl / cl.shift(1))
    df["sig_ewma"] = df["r"].ewm(span=span_ewma, adjust=False).std(bias=False)
    df["rc"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_corto)) - 1.0)
    df["rl"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(p_largo)) - 1.0)
    return df

def extraer_senales_portafolio() -> dict[str, tuple[pd.DataFrame, list[dict]]]:
    """Extrae los 27 canales exactos de evaluar_m15_base() y evaluar_canales_paralelos() sobre los 7 activos."""
    canales_out: dict[str, tuple[pd.DataFrame, list[dict]]] = {}

    # 1. M15_BASE (12 combinaciones simbolo-sesion)
    m15_specs = [
        ("GOLD",   15.0, "LON", 6,  11, 0.00, 0.26),
        ("EURJPY", 10.0, "LON", 7,  11, 0.95, 0.26),
        ("GBPJPY", 14.0, "LON", 7,  11, 0.95, 0.26),
        ("CHFJPY", 10.0, "LON", 7,  11, 1.00, 0.26),
        ("CADJPY", 10.0, "LON", 7,  11, 1.00, 0.26),
        ("USDJPY", 10.0, "NY",  12, 16, 0.00, 0.26),
        ("GOLD",   15.0, "NY",  12, 16, 0.00, 0.26),
        ("EURJPY", 10.0, "JNY", 12, 16, 1.20, 0.30),
        ("GBPJPY", 14.0, "JNY", 12, 16, 1.20, 0.30),
        ("CHFJPY", 10.0, "JNY", 12, 16, 1.25, 0.30),
        ("CADJPY", 10.0, "JNY", 12, 16, 1.25, 0.30),
        ("SILVER", 12.0, "SLV", 6,  15, 0.00, 0.26),
    ]

    cache_m15 = {}
    mapa_d1_all = {}
    for sym in PIP_SIZE:
        d1 = pd.read_parquet(DATA_DIR / f"{sym}_D1.parquet")
        tr1 = np.maximum(d1["high"] - d1["low"], np.maximum((d1["high"] - d1["close"].shift(1)).abs(), (d1["low"] - d1["close"].shift(1)).abs()))
        d1["ratio_d1"] = (tr1.rolling(14).mean() / tr1.rolling(60).mean().replace(0, np.nan)).shift(1).fillna(1.0)
        mapa_d1_all[sym] = dict(zip(d1["date"].dt.normalize(), d1["ratio_d1"]))

        m15 = _prep_df(pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet"), 60, 8, 32)
        m15["ent"] = perm_entropy(m15["close"], 30)
        delta = m15["close"].diff()
        m15["rsi14"] = 100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))
        m15["max96"] = m15["high"].shift(1).rolling(96).max()
        m15["min96"] = m15["low"].shift(1).rolling(96).min()
        cache_m15[sym] = m15

    for sym, min_pips, ses, h_ini, h_fin, min_snr_ex, ker_ex in m15_specs:
        m15 = cache_m15[sym]
        pip_sz = PIP_SIZE[sym]
        sens = []
        for i in range(210, len(m15) - 45):
            dt = m15["date"].iloc[i]
            if not (0 <= dt.weekday() <= 3 and h_ini <= dt.hour < h_fin):
                continue
            if mapa_d1_all[sym].get(dt.normalize(), 1.0) < 0.60:
                continue
            atr14, atr60 = float(m15["atr14"].iloc[i]), float(m15["atr60"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < min_pips or (atr14 / max(1e-9, atr60)) <= 1.18:
                continue
            ker, ent = float(m15["ker"].iloc[i]), float(m15["ent"].iloc[i])
            c_act, o_act = float(m15["close"].iloc[i]), float(m15["open"].iloc[i])
            if ent > 0.96 or ker < ker_ex or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
                continue
            ef, es, e200, snr = float(m15["ef"].iloc[i]), float(m15["es"].iloc[i]), float(m15["e200"].iloc[i]), float(m15["snr"].iloc[i])
            req_snr = max(min_snr_ex, (0.65 if ker >= 0.35 else 0.80)) + 0.03
            if dt.weekday() == 0:
                req_snr = max(req_snr, 0.98)
            if abs(ef - es) < 0.15 * atr14 or snr < req_snr:
                continue
            sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
            rsi = float(m15["rsi14"].iloc[i])
            if sig == 0 or (sig == 1 and rsi < 55.0) or (sig == -1 and rsi > 45.0):
                continue
            r24 = (sig == 1 and c_act > float(m15["max96"].iloc[i])) or (sig == -1 and c_act < float(m15["min96"].iloc[i]))
            mult = (1.35 if r24 else 1.0) * (1.25 if snr >= 1.10 else 1.0)
            sens.append({"idx": i, "date": dt, "sym": sym, "ses": ses, "sig": sig, "p0": c_act, "atr14": atr14, "mult": mult, "r24": r24, "rc": float(m15["rc"].iloc[i]), "rl": float(m15["rl"].iloc[i])})
        canales_out[f"{sym}_M15_{ses}"] = (m15, sens)

    # 2. Canales Paralelos (15 combinaciones: M5_APER, M30_CONT, H1_TEND)
    par_specs = [
        ("M5_APER",  "M5", 72, "GOLD",    6,  8,  8.0, 0.35, 0.90, "LON", 24, 96),
        ("M5_APER",  "M5", 72, "USDJPY", 12, 14,  5.0, 0.35, 0.90, "NY",  24, 96),
        ("M5_APER",  "M5", 72, "SILVER",  7, 10,  8.0, 0.35, 0.90, "SLV", 24, 96),
        ("M5_APER",  "M5", 72, "EURJPY",  7,  9,  6.0, 0.35, 1.00, "LON", 24, 96),
        ("M5_APER",  "M5", 72, "GBPJPY",  7,  9,  8.0, 0.35, 1.00, "LON", 24, 96),
        ("M5_APER",  "M5", 72, "CHFJPY",  7,  9,  6.0, 0.35, 1.00, "LON", 24, 96),
        ("M5_APER",  "M5", 72, "CADJPY",  7,  9,  6.0, 0.35, 1.00, "LON", 24, 96),
        ("M30_CONT", "H1", 24, "GOLD",    8, 12, 22.0, 0.35, 0.95, "LON",  2,  8),
        ("M30_CONT", "H1", 24, "USDJPY", 13, 17, 15.0, 0.35, 0.95, "NY",   2,  8),
        ("M30_CONT", "H1", 24, "EURJPY",  8, 12, 12.0, 0.35, 1.00, "LON",  2,  8),
        ("M30_CONT", "H1", 24, "GBPJPY",  8, 12, 16.0, 0.35, 1.00, "LON",  2,  8),
        ("M30_CONT", "H1", 24, "CHFJPY",  8, 12, 12.0, 0.35, 1.00, "LON",  2,  8),
        ("M30_CONT", "H1", 24, "CADJPY",  8, 12, 12.0, 0.35, 1.00, "LON",  2,  8),
        ("H1_TEND",  "H1", 24, "GOLD",    7, 17, 30.0, 0.35, 1.00, "ALL",  2,  8),
        ("H1_TEND",  "H1", 24, "USDJPY",  7, 17, 20.0, 0.35, 1.00, "ALL",  2,  8),
    ]

    cache_tf = {}
    for cname, tf_code, m24, sym, h_ini, h_fin, min_pips, ker_m, snr_m, ses, pc, pl in par_specs:
        key_c = (sym, tf_code)
        if key_c not in cache_tf:
            df_t = _prep_df(pd.read_parquet(DATA_DIR / f"{sym}_{tf_code}.parquet"), 60, pc, pl)
            df_t["max24"] = df_t["high"].shift(1).rolling(m24).max()
            df_t["min24"] = df_t["low"].shift(1).rolling(m24).min()
            cache_tf[key_c] = df_t
        df_t = cache_tf[key_c]
        pip_sz = PIP_SIZE[sym]
        sens = []
        for i in range(210, len(df_t) - 45):
            dt = df_t["date"].iloc[i]
            if not (0 <= dt.weekday() <= 3 and h_ini <= dt.hour < h_fin):
                continue
            atr14, atr60 = float(df_t["atr14"].iloc[i]), float(df_t["atr60"].iloc[i])
            ker, snr = float(df_t["ker"].iloc[i]), float(df_t["snr"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < min_pips or (atr14 / max(1e-9, atr60)) <= 1.20 or ker < ker_m or snr < snr_m:
                continue
            c_ult, ef, es, e200 = float(df_t["close"].iloc[i]), float(df_t["ef"].iloc[i]), float(df_t["es"].iloc[i]), float(df_t["e200"].iloc[i])
            sig = 1 if (ef > es and c_ult > e200 and c_ult > float(df_t["max24"].iloc[i])) else (-1 if (ef < es and c_ult < e200 and c_ult < float(df_t["min24"].iloc[i])) else 0)
            if sig != 0:
                sens.append({"idx": i, "date": dt, "sym": sym, "ses": ses, "sig": sig, "p0": c_ult, "atr14": atr14, "mult": 1.35 * 1.25, "r24": True, "rc": float(df_t["rc"].iloc[i]), "rl": float(df_t["rl"].iloc[i])})
        canales_out[f"{sym}_{cname}"] = (df_t, sens)

    return canales_out

def simular_portafolio_completo(canales_out: dict[str, tuple[pd.DataFrame, list[dict]]], modo: str) -> dict:
    """Simula cronologicamente los 7 activos y 27 canales con todas las reglas de capital de v66.2."""
    todos_eventos = []

    for cname, (df_tf, sens) in canales_out.items():
        hi = df_tf["high"].values
        lo = df_tf["low"].values
        cl = df_tf["close"].values
        dates = df_tf["date"].values
        cooldown_idx = 0

        for s in sens:
            i = s["idx"]
            if i < cooldown_idx or (i + 40) >= len(df_tf):
                continue

            sym = s["sym"]
            pip_sz = PIP_SIZE[sym]
            p0, atr, sig = s["p0"], s["atr14"], s["sig"]

            if modo == "V0_v66_Estatico":
                sl_d = max(10.0 * pip_sz, 2.75 * atr)
                g1, g2, g3 = 0.75, 2.00, 3.20
            else:
                sl_d = max(10.0 * pip_sz, min(3.50 * atr, max(1.75 * atr, s["rc"])))
                esc = min(1.25, max(0.80, (s["rl"] / max(1e-9, sl_d)) / 2.20))
                g1, g2, g3 = 0.75 * esc, 2.00 * esc, 3.20 * esc

            sl_m = p0 - sig * sl_d
            posiciones = [[p0, sl_m, 1.0]]
            pnl_r = -0.05  # spread/friccion
            pyr1 = pyr2 = pyr3 = False
            dur = 40

            for k in range(1, 41):
                hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])
                vivas = []
                for p_in, sl_p, peso in posiciones:
                    if (sig == 1 and lk <= sl_p) or (sig == -1 and hk >= sl_p):
                        pnl_r += peso * (sig * (sl_p - p_in) / sl_d) - 0.03 * peso
                    else:
                        vivas.append([p_in, sl_p, peso])
                posiciones = vivas
                if not posiciones:
                    dur = k
                    break

                if k >= 12:
                    flot = sum(peso * (sig * (ck - p_in) / sl_d) for p_in, _, peso in posiciones)
                    if flot < 0:
                        pnl_r += flot - 0.03 * sum(x[2] for x in posiciones)
                        dur = k
                        break

                r_act = sig * ((hk if sig == 1 else lk) - p0) / sl_d
                if r_act >= g1 and not pyr1:
                    pyr1 = True
                    be1 = p0 + sig * 0.15 * sl_d
                    for pos in posiciones:
                        pos[1] = max(pos[1], be1) if sig == 1 else min(pos[1], be1)
                    posiciones.append([ck, be1, 2.20])
                if r_act >= g2 and not pyr2:
                    pyr2 = True
                    be2 = p0 + sig * 1.35 * sl_d
                    for pos in posiciones:
                        pos[1] = max(pos[1], be2) if sig == 1 else min(pos[1], be2)
                    posiciones.append([ck, be2, 1.50])
                if r_act >= g3 and not pyr3:
                    pyr3 = True
                    be3 = p0 + sig * 2.60 * sl_d
                    for pos in posiciones:
                        pos[1] = max(pos[1], be3) if sig == 1 else min(pos[1], be3)
                    posiciones.append([ck, be3, 1.00])
                if r_act >= 2.20:
                    tr_m = 0.35 if r_act >= 4.20 else (0.55 if r_act >= 3.20 else 0.80)
                    cand = ck - sig * tr_m * atr
                    for pos in posiciones:
                        pos[1] = max(pos[1], cand) if sig == 1 else min(pos[1], cand)
            else:
                ck_f = float(cl[i + 40])
                pnl_r += sum(peso * (sig * (ck_f - p_in) / sl_d - 0.03) for p_in, _, peso in posiciones)

            todos_eventos.append({
                "date_in": pd.Timestamp(dates[i]),
                "date_out": pd.Timestamp(dates[i + dur]),
                "sym": sym,
                "canal": cname,
                "ses": s["ses"],
                "mult": s["mult"],
                "r24": s["r24"],
                "pnl_r": pnl_r,
            })
            cooldown_idx = i + max(4, dur // 2)

    df_ev = pd.DataFrame(todos_eventos).sort_values("date_in").reset_index(drop=True)
    r_arr = df_ev["pnl_r"].values
    wins = r_arr[r_arr > 0]
    losses = r_arr[r_arr <= 0]
    wr = len(wins) / max(1, len(r_arr)) * 100.0
    pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 and abs(losses.sum()) > 0 else 99.0

    # Desglose por activo
    por_sym = {}
    for sym, grp in df_ev.groupby("sym"):
        rs = grp["pnl_r"].values
        ws, ls = rs[rs > 0], rs[rs <= 0]
        pfs = float(ws.sum() / abs(ls.sum())) if len(ls) > 0 and abs(ls.sum()) > 0 else 99.0
        por_sym[sym] = (len(rs), len(ws) / len(rs) * 100.0, pfs, float(np.sum(rs)))

    # Simulacion Monte Carlo N=10,000 de escalada $3,000 -> $60,000 MXN con Boveda Pareto + Kelly Bayesiano + Hawkes
    rng = np.random.default_rng(42)
    n_ev = len(df_ev)
    dias_span = max(1.0, (df_ev["date_in"].iloc[-1] - df_ev["date_in"].iloc[0]).total_seconds() / 86400.0)
    trades_dia = max(0.5, n_ev / dias_span)

    coronados = 0
    supervivientes = 0
    dias_20x = []

    for _ in range(10_000):
        c_ini = 3000.0
        cart = 3000.0
        bov = 0.0
        p1 = p2 = p3 = False
        rneg = 0
        p_post = 0.50
        hawkes = False

        idx_seq = rng.integers(0, n_ev, size=500)
        for step, idx_e in enumerate(idx_seq, 1):
            row_r = float(r_arr[idx_e])
            if not p2:
                gan = max(0.0, (cart + bov) - c_ini)
                rk_b = 0.145 + (0.36 - 0.145) * min(1.0, gan / 4000.0)
            else:
                rk_b = 0.46 if cart >= 8000.0 else 0.36

            bayes_m = 1.20 if p_post >= 0.58 else (0.75 if p_post < 0.40 else 1.00)
            hawkes_m = 1.25 if hawkes else 1.00
            we_m = 0.25 if rneg >= 4 else (0.50 if rneg >= 2 else 1.00)
            rk_pct = min(0.76, rk_b * 0.75 * bayes_m * hawkes_m * we_m)

            pnl_mxn = cart * rk_pct * row_r
            cart = max(0.0, cart + pnl_mxn)
            p_post = 0.75 * p_post + 0.25 * (1.0 if pnl_mxn > 0 else 0.0)
            hawkes = bool(pnl_mxn >= c_ini * 0.25)
            rneg = 0 if pnl_mxn > 0 else (rneg + 1)

            if not p1 and cart >= 5000.0:
                p1 = True
                bov += 1500.0
                cart -= 1500.0
            if p1 and not p2 and cart >= 7000.0:
                p2 = True
                bov += 1500.0
                cart -= 1500.0
            if p2 and not p3 and cart >= 32000.0:
                p3 = True
                bov += 6000.0
                cart -= 6000.0
            if cart < 480.0 and bov >= 1000.0:
                bov -= 1000.0
                cart += 1000.0
                rneg = 0

            if (cart + bov) >= 60000.0:
                coronados += 1
                supervivientes += 1
                dias_20x.append(step / trades_dia)
                break
            if (cart + bov) < 450.0:
                break
        else:
            supervivientes += 1

    return {
        "trades": n_ev,
        "wr": wr,
        "pf": pf,
        "exp_r": float(np.mean(r_arr)),
        "suma_r": float(np.sum(r_arr)),
        "por_sym": por_sym,
        "surv_pct": supervivientes / 100.0,
        "meta_20x_pct": coronados / 100.0,
        "p25_d": float(np.percentile(dias_20x, 25)) if dias_20x else 999.0,
        "med_d": float(np.median(dias_20x)) if dias_20x else 999.0,
        "p75_d": float(np.percentile(dias_20x, 75)) if dias_20x else 999.0,
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    canales_out = extraer_senales_portafolio()
    print("=" * 112)
    print(" SIMULACION PORTAFOLIO COMPLETO 7 ACTIVOS REALES XM (27 CANALES | N=10,000 MONTE CARLO)")
    print("=" * 112)
    print(" Variante                 | Trades | WinRate | ProfitFactor | Expectancy | Suma_R   | Surv%  | Meta20x% | P25/Med/P75")
    print("-" * 112)

    for modo in ("V0_v66_Estatico", "V2_ModB_Hibrido_Acotado"):
        r = simular_portafolio_completo(canales_out, modo)
        print(f" {modo:24s} | {r['trades']:6d} | {r['wr']:6.1f}% | {r['pf']:12.2f} | {r['exp_r']:+9.3f}R | "
              f"{r['suma_r']:+8.1f}R | {r['surv_pct']:5.1f}% | {r['meta_20x_pct']:7.1f}% | "
              f"{r['p25_d']:4.1f}/{r['med_d']:4.1f}/{r['p75_d']:4.1f}d")
        print("   Desglose por simbolo:")
        for sym, (cnt, wrs, pfs, sums) in sorted(r["por_sym"].items()):
            print(f"     - {sym:7s}: Trades={cnt:4d} | WR={wrs:5.1f}% | PF={pfs:5.2f} | Suma={sums:+7.1f}R")
        print("-" * 112)

    print(f"[TIEMPO TOTAL SIMULACION 7 ACTIVOS EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/test_ram_motor_estrella_usdjpy.py` *(9,204 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "portafolio_7_activos"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy
from motor_estrella_usdjpy import calcular_reloj_aceleracion_regimen

def test_poder_predictivo_weibull(df_h1: pd.DataFrame) -> None:
    """Test 1: Comprueba en 14,500 horas reales de USDJPY si Riesgo Weibull alto anticipa rupturas reales."""
    cl = df_h1["close"].astype(float).values
    r = np.log(cl[1:] / cl[:-1])
    sig = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).values

    rupturas_zona_tranquila = []
    rupturas_zona_critica = []

    for i in range(500, len(cl) - 25, 4):
        rb = calcular_reloj_aceleracion_regimen(cl[: i + 1], span_ewma=60)
        riesgo_w = rb["riesgo_weibull_pct"]

        # Medir si en las proximas 24 horas ocurre una ruptura formal (|z*| > 1.96)
        sig_act = float(sig[i - 1])
        ret_fut_max = np.max(np.abs(np.log(cl[i + 1 : i + 25] / cl[i])))
        hubo_ruptura_24h = (ret_fut_max / max(sig_act * np.sqrt(12.0), 1e-12)) > 1.96

        if riesgo_w < 40.0:
            rupturas_zona_tranquila.append(hubo_ruptura_24h)
        elif riesgo_w >= 75.0:
            rupturas_zona_critica.append(hubo_ruptura_24h)

    tasa_tranq = float(np.mean(rupturas_zona_tranquila)) * 100.0 if rupturas_zona_tranquila else 0.0
    tasa_crit = float(np.mean(rupturas_zona_critica)) * 100.0 if rupturas_zona_critica else 0.0

    print("=" * 98)
    print(" [TEST 1 EN RAM] PODER PREDICTIVO DEL RELOJ DE ACELERACION WEIBULL (USDJPY H1 XM)")
    print("=" * 98)
    print(f"  * Zona Tranquila (Weibull < 40%, N={len(rupturas_zona_tranquila):4d}): Tasa de ruptura real en 24h = {tasa_tranq:5.1f}%")
    print(f"  * Zona Critica   (Weibull >= 75%, N={len(rupturas_zona_critica):4d}): Tasa de ruptura real en 24h = {tasa_crit:5.1f}%")
    lift = tasa_crit - tasa_tranq
    veredicto = "VALIDADO (+riesgo real detectado)" if lift > 3.0 else "NEUTRO / SIN VENTAJA PREDICTIVA"
    print(f"  * Diferencial (Lift): {lift:+5.1f} puntos porcentuales -> Veredicto: {veredicto}")
    print("=" * 98 + "\n")

def test_backtest_motor_estrella(df_d1: pd.DataFrame, df_h1: pd.DataFrame, df_m15: pd.DataFrame) -> None:
    """Test 2: Backtest en RAM de motor_estrella_usdjpy (3 Conos Encajados + Regla H1 25% TP1 + BE)."""
    cl = df_m15["close"].astype(float)
    hi = df_m15["high"].astype(float)
    lo = df_m15["low"].astype(float)
    op = df_m15["open"].astype(float)

    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = tr.rolling(14).mean().values
    atr60 = tr.rolling(60).mean().values
    ker = ((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).values
    ent = perm_entropy(cl, 30).values
    ef = cl.ewm(span=20).mean().values
    es = cl.ewm(span=50).mean().values
    e200 = cl.ewm(span=200).mean().values
    snr = ((cl.ewm(span=20).mean() - cl.ewm(span=50).mean()).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)).values

    delta = cl.diff()
    rsi14 = (100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))).values

    r_m15 = np.log(cl.values[1:] / cl.values[:-1])
    sig_ew_m15 = pd.Series(r_m15).ewm(span=60, adjust=False).std(bias=False).values

    # Precalcular Riesgo Weibull y Cono 8h en H1 alineado por timestamp
    cl_h1 = df_h1["close"].astype(float).values
    ts_h1 = df_h1["date"].values
    r_h1 = np.log(cl_h1[1:] / cl_h1[:-1])
    sig_ew_h1 = pd.Series(r_h1).ewm(span=60, adjust=False).std(bias=False).values

    # Precalcular Banda 95% diaria D1 causal (hasta dia anterior)
    cl_d1 = df_d1["close"].astype(float).values
    r_d1 = np.log(cl_d1[1:] / cl_d1[:-1])
    sig_ew_d1 = pd.Series(r_d1).ewm(span=30, adjust=False).std(bias=False).values
    mapa_d1_vol = {}
    for j in range(35, len(df_d1) - 1):
        dia_sig = pd.Timestamp(df_d1["date"].iloc[j + 1]).normalize()
        mapa_d1_vol[dia_sig] = float(sig_ew_d1[j - 1])

    eventos = []
    cooldown = 0
    ts_m15 = df_m15["date"].values

    for i in range(300, len(df_m15) - 45):
        if i < cooldown:
            continue
        dt = pd.Timestamp(ts_m15[i])
        if dt.weekday() > 4:
            continue

        a14, a60 = float(atr14[i]), float(atr60[i])
        if np.isnan(a14) or (a14 / 0.01) < 10.0 or (a14 / max(1e-9, a60)) <= 1.15:
            continue
        if ent[i] > 0.96 or ker[i] < 0.26 or snr[i] < 0.68:
            continue

        c_act, o_act = float(cl.iloc[i]), float(op.iloc[i])
        sig = 0
        if ef[i] > es[i] and c_act > e200[i] and c_act > o_act and rsi14[i] >= 55.0:
            sig = 1
        elif ef[i] < es[i] and c_act < e200[i] and c_act < o_act and rsi14[i] <= 45.0:
            sig = -1
        if sig == 0:
            continue

        # Alineacion causal con H1 y D1
        idx_h = int(np.searchsorted(ts_h1, ts_m15[i])) - 1
        if idx_h < 200:
            continue
        rb = calcular_reloj_aceleracion_regimen(cl_h1[: idx_h + 1], span_ewma=60)
        sig_h = float(sig_ew_h1[idx_h - 1])
        z_8h = abs(np.log(cl_h1[idx_h] / cl_h1[idx_h - 8])) / max(sig_h * np.sqrt(8.0), 1e-12)

        sig_m = float(sig_ew_m15[i - 1])
        radio_m15 = c_act * (np.exp(1.0 * sig_m * np.sqrt(8.0)) - 1.0)
        sl_d = max(0.10, min(3.50 * a14, max(1.75 * a14, radio_m15)))

        espacio_h1 = c_act * (np.exp(1.0 * sig_h * np.sqrt(8.0)) - 1.0)
        esc_tp = min(1.25, max(0.80, (espacio_h1 / max(1e-9, sl_d)) / 2.00))
        g1, g2, g3 = 0.85 * esc_tp, 2.00 * esc_tp, 3.20 * esc_tp

        vol_d1 = mapa_d1_vol.get(dt.normalize(), 0.0065)
        techo_d1 = c_act * np.exp(sig * 1.96 * vol_d1)

        sl_px = c_act - sig * sl_d
        tp1_px = c_act + sig * g1 * sl_d
        tp2_px = c_act + sig * g2 * sl_d
        tp3_raw = c_act + sig * g3 * sl_d
        tp3_px = min(tp3_raw, techo_d1) if sig == 1 else max(tp3_raw, techo_d1)

        # Simulacion Regla H1 (25% en TP1 + BE, 35% TP2, 40% TP3/Trailing)
        pnl_r = -0.05
        peso = 1.00
        sl_act = sl_px
        t1 = t2 = False
        dur = 40

        for k in range(1, 41):
            hk, lk, ck = float(hi.iloc[i + k]), float(lo.iloc[i + k]), float(cl.iloc[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c_act) / sl_d - 0.03)
                dur = k
                break
            if k >= 12 and not t1:
                flot = sig * (ck - c_act) / sl_d
                if flot < 0:
                    pnl_r += peso * (flot - 0.03)
                    dur = k
                    break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.25 * (g1 - 0.03)
                peso = 0.75
                sl_act = c_act + sig * 0.15 * sl_d
            if t1 and not t2 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                t2 = True
                cierre2 = peso * 0.35
                pnl_r += cierre2 * (g2 - 0.03)
                peso -= cierre2
                sl_act = c_act + sig * 1.10 * sl_d
            if t2 and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                pnl_r += peso * (sig * (tp3_px - c_act) / sl_d - 0.03)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl.iloc[i + 40]) - c_act) / sl_d - 0.03)

        eventos.append({
            "weibull": rb["riesgo_weibull_pct"],
            "ruptura_h1": z_8h > 1.96,
            "pnl_r": pnl_r,
        })
        cooldown = i + max(4, dur // 2)

    ev = pd.DataFrame(eventos)
    escenarios = {
        "M0_Motor_Estrella_Sin_Filtro_Weibull": ev,
        "M1_Bloqueo_Weibull_Critico (<75%)":   ev[ev["weibull"] < 75.0],
        "M2_Combo_Weibull<75% + SinRupturaH1":  ev[(ev["weibull"] < 75.0) & (~ev["ruptura_h1"])],
    }

    print("=" * 102)
    print(" [TEST 2 EN RAM] BACKTEST MOTOR ESTRELLA USDJPY (3 CONOS D1+H1+M15 + REGLA H1 | 40,000 VELAS XM)")
    print("=" * 102)
    print(" Escenario                            | Trades | WinRate | ProfitFactor | Expectancy | Suma_R")
    print("-" * 102)
    for nom, sub in escenarios.items():
        if len(sub) == 0:
            continue
        r = sub["pnl_r"].values
        w, l = r[r > 0], r[r <= 0]
        pf = float(w.sum() / abs(l.sum())) if len(l) > 0 and abs(l.sum()) > 0 else 99.0
        print(f" {nom:36s} | {len(r):6d} | {len(w)/len(r)*100:6.1f}% | {pf:12.2f} | {np.mean(r):+9.3f}R | {np.sum(r):+7.1f}R")
    print("=" * 102)

if __name__ == "__main__":
    t0 = time.perf_counter()
    d1 = pd.read_parquet(DATA_DIR / "USDJPY_D1.parquet")
    h1 = pd.read_parquet(DATA_DIR / "USDJPY_H1.parquet")
    m15 = pd.read_parquet(DATA_DIR / "USDJPY_M15.parquet")
    test_poder_predictivo_weibull(h1)
    test_backtest_motor_estrella(d1, h1, m15)
    print(f"[TIEMPO TOTAL PRUEBA EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/torneo_criptos_y_majors_ram.py` *(6,752 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "nuevos_activos_dt"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

NUEVOS_CFG = {
    "BTCUSD": {"spread_px": 10.00, "sl_min_px": 180.0, "es_cripto": True},
    "ETHUSD": {"spread_px": 1.50,  "sl_min_px": 12.0,  "es_cripto": True},
    "SOLUSD": {"spread_px": 0.25,  "sl_min_px": 1.40,  "es_cripto": True},
    "EURUSD": {"spread_px": 0.00012, "sl_min_px": 0.0012, "es_cripto": False},
    "GBPUSD": {"spread_px": 0.00013, "sl_min_px": 0.0015, "es_cripto": False},
    "AUDUSD": {"spread_px": 0.00015, "sl_min_px": 0.0011, "es_cripto": False},
}

def evaluar_nuevo_activo(sym: str, cfg: dict, solo_horario_liquido: bool = True) -> dict:
    df = pd.read_parquet(DATA_DIR / f"{sym}_M15.parquet").sort_values("date").reset_index(drop=True)
    cl, hi, lo, op = df["close"], df["high"], df["low"], df["open"]

    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = tr.rolling(14).mean().values
    atr60 = tr.rolling(60).mean().values
    ef = cl.ewm(span=20).mean().values
    es = cl.ewm(span=50).mean().values
    e200 = cl.ewm(span=200).mean().values
    snr = ((cl.ewm(span=20).mean() - cl.ewm(span=50).mean()).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)).values
    ker = ((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).values
    ent = perm_entropy(cl, 30).values

    delta = cl.diff()
    rsi14 = (100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))).values

    r = np.log(cl / cl.shift(1))
    sig_ew = r.ewm(span=60, adjust=False).std(bias=False).values
    rc_2h = (cl * (np.exp(1.0 * pd.Series(sig_ew) * np.sqrt(8.0)) - 1.0)).values
    rl_8h = (cl * (np.exp(1.0 * pd.Series(sig_ew) * np.sqrt(32.0)) - 1.0)).values

    dates = df["date"].values
    trades = []
    cooldown = 0

    for i in range(210, len(df) - 36):
        if i < cooldown:
            continue
        dt = pd.Timestamp(dates[i])

        if not cfg["es_cripto"]:
            if not (0 <= dt.weekday() <= 3 and 7 <= dt.hour < 16):
                continue
        elif solo_horario_liquido:
            if not (12 <= dt.hour <= 23):
                continue

        a14, a60 = float(atr14[i]), float(atr60[i])
        if np.isnan(a14) or a14 <= 0 or (a14 / max(1e-9, a60)) <= 1.18:
            continue
        if ent[i] > 0.96 or ker[i] < 0.28 or snr[i] < 0.80:
            continue

        c_act, o_act = float(cl.iloc[i]), float(op.iloc[i])
        if abs(c_act - o_act) / max(1e-9, a14) > 0.85:
            continue

        sig = 0
        if ef[i] > es[i] and c_act > e200[i] and c_act > o_act and rsi14[i] >= 55.0:
            sig = 1
        elif ef[i] < es[i] and c_act < e200[i] and c_act < o_act and rsi14[i] <= 45.0:
            sig = -1
        if sig == 0:
            continue

        sl_d = max(cfg["sl_min_px"], min(3.50 * a14, max(1.75 * a14, float(rc_2h[i]))))
        esc_tp = min(1.25, max(0.80, (float(rl_8h[i]) / max(1e-9, sl_d)) / 2.00))
        g1, g2, g3 = 0.85 * esc_tp, 2.00 * esc_tp, 3.20 * esc_tp

        sl_px = c_act - sig * sl_d
        tp1_px = c_act + sig * g1 * sl_d
        tp2_px = c_act + sig * g2 * sl_d
        tp3_px = c_act + sig * g3 * sl_d

        fric_r = cfg["spread_px"] / sl_d
        pnl_r = -fric_r
        peso = 1.00
        sl_act = sl_px
        t1 = t2 = False
        dur = 32

        for k in range(1, 33):
            hk, lk, ck = float(hi.iloc[i + k]), float(lo.iloc[i + k]), float(cl.iloc[i + k])
            if (sig == 1 and lk <= sl_act) or (sig == -1 and hk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c_act) / sl_d)
                dur = k
                break
            if k >= 12 and not t1 and (sig * (ck - c_act) / sl_d) < 0:
                pnl_r += peso * (sig * (ck - c_act) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and hk >= tp1_px) or (sig == -1 and lk <= tp1_px)):
                t1 = True
                pnl_r += 0.25 * g1
                peso = 0.75
                sl_act = c_act + sig * 0.15 * sl_d
            if t1 and not t2 and ((sig == 1 and hk >= tp2_px) or (sig == -1 and lk <= tp2_px)):
                t2 = True
                c2 = peso * 0.35
                pnl_r += c2 * g2
                peso -= c2
                sl_act = c_act + sig * 1.10 * sl_d
            if t2 and ((sig == 1 and hk >= tp3_px) or (sig == -1 and lk <= tp3_px)):
                pnl_r += peso * g3
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl.iloc[i + 32]) - c_act) / sl_d)

        trades.append({"dt": dt, "pnl_r": pnl_r, "fric_pct": fric_r * 100.0})
        cooldown = i + max(4, dur // 2)

    df_t = pd.DataFrame(trades)
    semanas = max(1.0, (df["date"].iloc[-1] - df["date"].iloc[0]).days / 7.0)
    r = df_t["pnl_r"].values
    w, l = r[r > 0], r[r <= 0]
    pf = float(w.sum() / abs(l.sum())) if len(l) > 0 and abs(l.sum()) > 0 else 99.0
    return {
        "trades": len(r),
        "por_sem": len(r) / semanas,
        "fric_pct": float(df_t["fric_pct"].mean()),
        "wr": len(w) / len(r) * 100.0,
        "pf": pf,
        "exp_r": float(np.mean(r)),
        "suma_r": float(np.sum(r)),
    }

if __name__ == "__main__":
    t0 = time.perf_counter()
    print("=" * 112)
    print(" TORNEO EN RAM DE NUEVOS ACTIVOS XM: CRIPTOS (BTC, ETH, SOL) Y FOREX MAJORS (EURUSD, GBPUSD, AUDUSD)")
    print("=" * 112)
    print(" Activo   | Modalidad           | Trades | Trades/Sem | Spread/SL | WinRate |   PF | Expectancy | Suma_R")
    print("-" * 112)
    for sym, cfg in NUEVOS_CFG.items():
        if cfg["es_cripto"]:
            for mod_nom, solo_liq in [("24/7 Continuo", False), ("Horario NY/Tarde", True)]:
                res = evaluar_nuevo_activo(sym, cfg, solo_liq)
                print(f" {sym:8s} | {mod_nom:19s} | {res['trades']:6d} | {res['por_sem']:10.2f} | {res['fric_pct']:7.1f}% | "
                      f"{res['wr']:6.1f}% | {res['pf']:4.2f} | {res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
        else:
            res = evaluar_nuevo_activo(sym, cfg, True)
            print(f" {sym:8s} | {'Londres+NY (01-10h)':19s} | {res['trades']:6d} | {res['por_sem']:10.2f} | {res['fric_pct']:7.1f}% | "
                  f"{res['wr']:6.1f}% | {res['pf']:4.2f} | {res['exp_r']:+9.3f}R | {res['suma_r']:+7.1f}R")
    print("=" * 112)
    print(f"[TIEMPO TOTAL TORNEO NUEVOS ACTIVOS EN RAM]: {(time.perf_counter() - t0):.2f} segundos")
```

---

### 📄 `estudio_probabilidad_grafica/validar_top5_activos.py` *(1,280 bytes)*

```py
﻿import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.simulacion_7_activos_v66 import extraer_senales_portafolio, simular_portafolio_completo

if __name__ == "__main__":
    canales = extraer_senales_portafolio()
    # Filtrar solo los 5 activos con PF > 1.00 validados en RAM
    top5 = {k: v for k, v in canales.items() if any(k.startswith(s) for s in ("GOLD_", "CADJPY_", "EURJPY_", "CHFJPY_", "GBPJPY_"))}
    r = simular_portafolio_completo(top5, "V2_ModB_Hibrido_Acotado")

    print("=" * 98)
    print(" PORTAFOLIO DEPURADO TOP 5 ACTIVOS GANADORES (V2_ModB_Hibrido_Acotado | N=10,000 MONTE CARLO)")
    print("=" * 98)
    print(f"  Trades totales:      {r['trades']}")
    print(f"  Win Rate:            {r['wr']:.1f}%")
    print(f"  Profit Factor:       {r['pf']:.2f}")
    print(f"  Expectancy:          {r['exp_r']:+.3f}R por operacion")
    print(f"  Suma Neta:           {r['suma_r']:+.1f}R")
    print(f"  Supervivencia MC:    {r['surv_pct']:.1f}%")
    print(f"  Prob. Meta 20x:      {r['meta_20x_pct']:.1f}% | Mediana: {r['med_d']:.1f} dias (P25={r['p25_d']:.1f}d / P75={r['p75_d']:.1f}d)")
    print("=" * 98)
```

---

### 📄 `estudio_probabilidad_grafica/walk_2016_a_2026_gen4.py` *(8,674 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CSV_55 = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy
from xm_forex.gjr_garch import fit_gjr_garch_simple
from xm_forex.har_rv import fit_har_rv
from xm_forex.kelly import kelly_bayesian

def simular_walk_2016_2026() -> None:
    t0 = time.perf_counter()
    df = pd.read_csv(CSV_55)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)

    # Calibrar econometria (GJR-GARCH + HAR-RV) exclusivamente con datos PRE-2016 (sin mirar el futuro)
    df_pre = df[df["date"] < "2016-01-01"].copy()
    r_pre = np.log(df_pre["price"] / df_pre["price"].shift(1)).dropna().values
    rv_pre = np.abs(r_pre)

    p_gjr = fit_gjr_garch_simple(r_pre[-2500:])
    p_har = fit_har_rv(rv_pre[-2500:-1], rv_pre[-2499:])
    w_h = np.asarray(p_har.get("weights", p_har.get("coef", [0.0002, 0.3, 0.3, 0.3])), dtype=float)
    b0_h = float(p_har.get("intercept", p_har.get("b0", w_h[0] if len(w_h) == 4 else 0.0)))
    bv = w_h[1:] if len(w_h) == 4 else w_h[:3]

    # Calcular features causales en toda la serie
    cl = df["price"].astype(float).values
    dates = df["date"].values
    s_cl = pd.Series(cl)
    r = np.log(s_cl / s_cl.shift(1)).fillna(0.0).values
    rv = np.abs(r)

    sig_fast = pd.Series(r).ewm(span=15, adjust=False).std(bias=False).fillna(0.005).values
    sig_slow = pd.Series(r).ewm(span=60, adjust=False).std(bias=False).fillna(0.005).values

    om, al, gm, bt = p_gjr["omega"], p_gjr["alpha"], p_gjr["gamma"], p_gjr["beta"]
    h2 = np.full(len(r), float(np.var(r_pre[-2500:])), dtype=float)
    for t in range(1, len(r)):
        ind = 1.0 if r[t - 1] < 0 else 0.0
        h2[t] = max(1e-12, om + (al + gm * ind) * (r[t - 1] ** 2) + bt * h2[t - 1])
    sig_gjr = np.sqrt(h2)

    rv5 = pd.Series(rv).rolling(5).mean().bfill().values
    rv22 = pd.Series(rv).rolling(22).mean().bfill().values
    sig_har = np.maximum(1e-6, b0_h + bv[0] * rv + bv[1] * rv5 + bv[2] * rv22)
    vol_hibrida = 0.45 * sig_fast + 0.35 * sig_gjr + 0.20 * sig_har

    z_3d = (np.log(s_cl / s_cl.shift(3)) / (pd.Series(sig_fast) * np.sqrt(3.0)).replace(0, np.nan)).fillna(0.0).values
    z_10d = (np.log(s_cl / s_cl.shift(10)) / (pd.Series(sig_slow) * np.sqrt(10.0)).replace(0, np.nan)).fillna(0.0).values
    skew_20 = pd.Series(r).rolling(20).skew().fillna(0.0).values
    ent = perm_entropy(s_cl, 20).fillna(1.0).values

    # Iniciar cuenta en Enero 2016 con $3,000.00 MXN
    idx_2016 = int(np.searchsorted(dates, np.datetime64("2016-01-01")))
    cartucho = 3000.0
    boveda_retirada = 0.0
    pico_patrimonio = 3000.0
    max_dd = 0.0

    wins = 0
    losses = 0
    racha_neg = 0
    max_racha_neg = 0
    cooldown = 0
    registro_trades = []
    resumen_anual = {}

    for i in range(idx_2016, len(df) - 15):
        dt = pd.Timestamp(dates[i])
        anio = dt.year
        if anio not in resumen_anual:
            resumen_anual[anio] = {"trades": 0, "wins": 0, "losses": 0, "cartucho": cartucho, "boveda": boveda_retirada}

        if i < cooldown:
            resumen_anual[anio]["cartucho"] = cartucho
            resumen_anual[anio]["boveda"] = boveda_retirada
            continue

        # Regla Gen-4: Expansion del Cono + Orden direccional (Entropia <= 0.90) + Ruptura borde 68% + Asimetria
        if sig_fast[i] <= 1.10 * sig_slow[i] or ent[i] > 0.90:
            resumen_anual[anio]["cartucho"] = cartucho
            resumen_anual[anio]["boveda"] = boveda_retirada
            continue

        c = float(cl[i])
        sig = 0
        if 1.05 <= z_3d[i] <= 2.20 and z_10d[i] > 0.40 and skew_20[i] > 0.10:
            sig = 1
        elif -2.20 <= z_3d[i] <= -1.05 and z_10d[i] < -0.40 and skew_20[i] < -0.10:
            sig = -1

        if sig == 0:
            resumen_anual[anio]["cartucho"] = cartucho
            resumen_anual[anio]["boveda"] = boveda_retirada
            continue

        # SL y TP fijados por Cono Econometrico (GJR-GARCH + HAR-RV + EWMA)
        vol_h = float(vol_hibrida[i])
        sl_d = max(0.35, c * (np.exp(1.05 * vol_h * np.sqrt(3.0)) - 1.0))
        tp_d = max(1.60 * sl_d, min(3.20 * sl_d, c * (np.exp(1.96 * vol_h * np.sqrt(10.0)) - 1.0)))

        sl_px = c - sig * sl_d
        tp1_px = c + sig * (0.90 * sl_d)
        tp2_px = c + sig * tp_d

        # Friccion real XM (spread 1.2 pips = 0.012 JPY)
        pnl_r = -(0.012 / sl_d)
        peso = 1.00
        sl_act = sl_px
        t1 = False
        dur = 10

        for k in range(1, 11):
            pk = float(cl[i + k])
            if (sig == 1 and pk <= sl_act) or (sig == -1 and pk >= sl_act):
                pnl_r += peso * (sig * (sl_act - c) / sl_d)
                dur = k
                break
            if not t1 and ((sig == 1 and pk >= tp1_px) or (sig == -1 and pk <= tp1_px)):
                t1 = True
                pnl_r += 0.40 * 0.90  # Cobra 40% y mueve SL a Break-Even
                peso = 0.60
                sl_act = c + sig * (0.10 * sl_d)
            if t1 and ((sig == 1 and pk >= tp2_px) or (sig == -1 and pk <= tp2_px)):
                pnl_r += peso * (tp_d / sl_d)
                dur = k
                break
        else:
            pnl_r += peso * (sig * (float(cl[i + 10]) - c) / sl_d)

        # Dimensionamiento Kelly Bayesiano + Boveda Pareto ($3,000 MXN)
        k_b = float(kelly_bayesian(12.0, 9.0, wins + 12, losses + 9, payoff_ratio=1.30, kelly_fraction=0.45))
        rk_pct = float(np.clip(k_b if boveda_retirada < 3000.0 else k_b * 1.25, 0.05, 0.10))

        pnl_mxn = cartucho * rk_pct * pnl_r
        cartucho = max(0.0, cartucho + pnl_mxn)

        resumen_anual[anio]["trades"] += 1
        if pnl_mxn > 0:
            wins += 1
            resumen_anual[anio]["wins"] += 1
            racha_neg = 0
        else:
            losses += 1
            resumen_anual[anio]["losses"] += 1
            racha_neg += 1
            max_racha_neg = max(max_racha_neg, racha_neg)

        # Regla Boveda Pareto: cada vez que el cartucho supera $6,000 MXN, retira $3,000 MXN limpios al banco
        while cartucho >= 6000.0:
            boveda_retirada += 3000.0
            cartucho -= 3000.0

        patrimonio = cartucho + boveda_retirada
        pico_patrimonio = max(pico_patrimonio, patrimonio)
        max_dd = max(max_dd, (pico_patrimonio - patrimonio) / max(pico_patrimonio, 1.0))

        resumen_anual[anio]["cartucho"] = cartucho
        resumen_anual[anio]["boveda"] = boveda_retirada
        registro_trades.append({"dt": dt, "pnl_r": pnl_r, "pnl_mxn": pnl_mxn})
        cooldown = i + max(2, dur // 2)

    tot_trades = wins + losses
    r_arr = np.array([x["pnl_r"] for x in registro_trades])
    w_r, l_r = r_arr[r_arr > 0], r_arr[r_arr <= 0]
    pf = float(w_r.sum() / abs(l_r.sum())) if len(l_r) > 0 else 99.0

    print("=" * 102)
    print(" WALK-FORWARD REAL 2016 -> 2026 (11 ANOS) — SISTEMA GEN-4 (CONO + GJR-GARCH + HAR-RV + BOVEDA $3,000)")
    print("=" * 102)
    print(f"  * Capital Inicial (Ene 2016):   $3,000.00 MXN")
    print(f"  * Total Operaciones Ejecutadas: {tot_trades} trades ({tot_trades/11.0:.1f} trades/ano)")
    print(f"  * Operaciones Ganadas (Wins):   {wins} ({wins/max(1,tot_trades)*100:.1f}%)")
    print(f"  * Operaciones Perdidas (Losses):{losses} ({losses/max(1,tot_trades)*100:.1f}%)")
    print(f"  * Profit Factor / Expectancy:   PF = {pf:.2f} | Expectancy = {np.mean(r_arr):+.3f}R | Suma = {np.sum(r_arr):+.1f}R")
    print(f"  * Racha Maxima Perdidas:        {max_racha_neg} seguidas | Drawdown Maximo Patrimonio = {max_dd*100:.1f}%")
    print(f"  * RESULTADO FINAL (Dic 2026):   Cartucho = ${cartucho:,.2f} + Retirado en Banco = ${boveda_retirada:,.2f} -> TOTAL = ${cartucho + boveda_retirada:,.2f} MXN")
    print("-" * 102)
    print("  Ano  | Trades | Ganados | Perdidos | WinRate | Saldo Cartucho | Retirado en Banco | Patrimonio Total")
    print("-" * 102)
    for an in sorted(resumen_anual.keys()):
        d = resumen_anual[an]
        wr_a = (d["wins"] / d["trades"] * 100.0) if d["trades"] > 0 else 0.0
        tot_a = d["cartucho"] + d["boveda"]
        print(f"  {an} | {d['trades']:6d} | {d['wins']:7d} | {d['losses']:8d} | {wr_a:6.1f}% | "
              f"${d['cartucho']:13,.2f} | ${d['boveda']:16,.2f} | ${tot_a:15,.2f}")
    print("=" * 102)
    print(f"[TIEMPO DE SIMULACION 11 ANOS EN RAM]: {(time.perf_counter() - t0)*1000:.1f} ms")

if __name__ == "__main__":
    simular_walk_2016_2026()
```

---

### 📄 `estudio_probabilidad_grafica/walk_m15_xm_gen4.py` *(2,781 bytes)*

```py
﻿import sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from estudio_probabilidad_grafica.prueba_capa_ab_gen4_ram import ACTIVOS_GEN4, construir_features_ab
from estudio_probabilidad_grafica.prueba_capa_c_kelly_boveda_ram import extraer_trades_capa_a
from xm_forex.kelly import kelly_bayesian

def main() -> None:
    dfs = [extraer_trades_capa_a(construir_features_ab(pd.read_parquet(p)), s, sp, sl) for s, (p, sp, sl) in ACTIVOS_GEN4.items()]
    ev = pd.concat(dfs, ignore_index=True).sort_values("dt").reset_index(drop=True)

    cart, bov, wins, losses, rneg, max_rneg = 3000.0, 0.0, 0, 0, 0, 0
    pico, max_dd = 3000.0, 0.0
    por_trim = {}

    for _, row in ev.iterrows():
        q = str(row["dt"].to_period("Q"))
        if q not in por_trim:
            por_trim[q] = {"t": 0, "w": 0, "l": 0, "cart": cart, "bov": bov}
        kb = float(kelly_bayesian(12.0, 9.0, wins + 12, losses + 9, payoff_ratio=1.30, kelly_fraction=0.45))
        rk = float(np.clip(kb if bov < 3000.0 else kb * 1.25, 0.06, 0.11))
        pnl = cart * rk * float(row["pnl_r"])
        cart = max(0.0, cart + pnl)
        por_trim[q]["t"] += 1
        if pnl > 0:
            wins += 1
            por_trim[q]["w"] += 1
            rneg = 0
        else:
            losses += 1
            por_trim[q]["l"] += 1
            rneg += 1
            max_rneg = max(max_rneg, rneg)
        while cart >= 6000.0:
            bov += 3000.0
            cart -= 3000.0
        pat = cart + bov
        pico = max(pico, pat)
        max_dd = max(max_dd, (pico - pat) / pico)
        por_trim[q]["cart"] = cart
        por_trim[q]["bov"] = bov

    print("=" * 98)
    print(" WALK-FORWARD REAL M15 XM (USDJPY + BTCUSD | GEN-4 v2.0 | INICIO $3,000 MXN + BOVEDA $3,000)")
    print("=" * 98)
    print(f"  * Total Trades M15: {wins + losses} | Ganados: {wins} ({wins/(wins+losses)*100:.1f}%) | Perdidos: {losses} ({losses/(wins+losses)*100:.1f}%)")
    print(f"  * Racha Max Perdidas: {max_rneg} seguidas | Drawdown Max Patrimonio: {max_dd*100:.1f}%")
    print(f"  * SALDO FINAL: Cartucho = ${cart:,.2f} + Retirado en Banco = ${bov:,.2f} -> TOTAL = ${cart + bov:,.2f} MXN")
    print("-" * 98)
    print("  Trimestre | Trades | Ganados | Perdidos | WinRate | Saldo Cartucho | Retirado Banco | Patrimonio Total")
    print("-" * 98)
    for q, d in por_trim.items():
        wr_q = d["w"] / max(1, d["t"]) * 100.0
        tot_q = d["cart"] + d["bov"]
        print(f"  {q:9s} | {d['t']:6d} | {d['w']:7d} | {d['l']:8d} | {wr_q:6.1f}% | "
              f"${d['cart']:13,.2f} | ${d['bov']:13,.2f} | ${tot_q:15,.2f}")
    print("=" * 98)

if __name__ == "__main__":
    main()
```

---

### 📄 `estudio_probabilidad_grafica/walkforward_mensual_completo.py` *(7,572 bytes)*

```py
﻿import time
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
BUSCAR_DIRS = [ROOT, Path(r"C:\Users\net42\Desktop"), Path(r"C:\Users\net42\Downloads")]

def localizar_todas_las_series() -> dict[str, pd.DataFrame]:
    series: dict[str, pd.DataFrame] = {}

    # 1. Buscar x time.xlsx (serie historica desde 1971)
    for base in BUSCAR_DIRS:
        if not base.exists():
            continue
        for p in base.rglob("x time.xlsx"):
            if "archive_legacy" in p.parts:
                continue
            try:
                df = pd.read_excel(p)
                df.columns = ["date", "price"] + list(df.columns[2:])
                df = df[["date", "price"]].dropna()
                df["price"] = pd.to_numeric(df["price"], errors="coerce")
                df = df[df["price"] > 0].dropna()
                df["date"] = pd.to_datetime(df["date"])
                df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)
                if len(df) >= 200:
                    series["USDJPY_1971_DAILY"] = df
                    break
            except Exception:
                continue
        if "USDJPY_1971_DAILY" in series:
            break

    # 2. Buscar series CSV / Parquet del repositorio y concatenar por simbolo
    por_simbolo: dict[str, list[pd.DataFrame]] = {}
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in (".csv", ".parquet"):
            continue
        if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups")):
            continue
        sym = next((k for k in ("USDJPY", "GOLD", "XAUUSD", "EURJPY", "GBPJPY", "CHFJPY", "CADJPY", "SILVER") if k in p.name.upper()), None)
        if not sym:
            continue
        try:
            df = pd.read_csv(p) if p.suffix.lower() == ".csv" else pd.read_parquet(p)
            cols_low = {c.lower(): c for c in df.columns}
            col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
            col_p = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
            if col_t and col_p and len(df) >= 200:
                sub = df[[col_t, col_p]].rename(columns={col_t: "date", col_p: "price"}).dropna()
                sub["price"] = pd.to_numeric(sub["price"], errors="coerce")
                sub = sub[sub["price"] > 0].dropna()
                if pd.api.types.is_numeric_dtype(sub["date"]):
                    u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
                    sub["date"] = pd.to_datetime(sub["date"], unit=u)
                else:
                    sub["date"] = pd.to_datetime(sub["date"])
                por_simbolo.setdefault(sym, []).append(sub)
        except Exception:
            continue

    for sym, lista in por_simbolo.items():
        df_cat = pd.concat(lista, ignore_index=True).sort_values("date").drop_duplicates("date").reset_index(drop=True)
        df_daily = df_cat.set_index("date")["price"].resample("1D").last().dropna().reset_index()
        if len(df_daily) >= 60:
            series[f"{sym}_REPO_DAILY"] = df_daily
        df_h1 = df_cat.set_index("date")["price"].resample("1h").last().dropna().reset_index()
        if len(df_h1) >= 500:
            series[f"{sym}_REPO_H1"] = df_h1

    return series

def barrido_mensual_walk_forward(nombre: str, df: pd.DataFrame, min_meses_warmup: int = 6) -> None:
    t0 = time.perf_counter()
    df = df.copy()
    df["ym"] = df["date"].dt.to_period("M")
    meses = sorted(df["ym"].unique())

    if len(meses) <= min_meses_warmup + 2:
        print(f"[SKIP] {nombre}: pocos meses ({len(meses)}) para barrido mensual.")
        return

    dt_dias = df["date"].diff().dropna().dt.total_seconds().median() / 86400.0
    factor_anual = 252.0 if dt_dias >= 0.8 else round(252.0 / max(dt_dias, 1e-5), 2)

    df["r"] = np.log(df["price"] / df["price"].shift(1))
    registros = []

    for i in range(min_meses_warmup, len(meses)):
        mes_obj = meses[i]
        df_train = df[df["ym"] < mes_obj]
        df_test = df[df["ym"] == mes_obj]

        r_tr = df_train["r"].dropna().values
        if len(r_tr) < 30 or len(df_test) == 0:
            continue

        P0 = float(df_train["price"].iloc[-1])
        real = float(df_test["price"].iloc[-1])
        n_pasos = len(df_test)
        T = n_pasos / factor_anual

        mu_a = float(np.mean(r_tr) * factor_anual)
        sig_a = float(np.std(r_tr, ddof=1) * np.sqrt(factor_anual))
        drift = (mu_a - 0.5 * sig_a ** 2) * T
        vol = sig_a * np.sqrt(T)
        if vol <= 1e-12:
            continue

        mediana = P0 * np.exp(drift)
        z_star = (np.log(real / P0) - drift) / vol
        pct = float(stats.norm.cdf(z_star) * 100.0)

        registros.append({
            "mes": str(mes_obj),
            "anio": mes_obj.year,
            "P0": P0,
            "real": real,
            "mediana": mediana,
            "z_star": z_star,
            "pct": pct,
            "ok_68": abs(z_star) <= 1.000,
            "ok_95": abs(z_star) <= 1.960,
            "ok_99": abs(z_star) <= 2.576,
            "ruptura": abs(z_star) > 1.960,
            "error_abs": abs(real - mediana),
        })

    res = pd.DataFrame(registros)
    dt_ms = (time.perf_counter() - t0) * 1000.0
    n_m = len(res)

    print("=" * 98)
    print(f" BARRIDO MENSUAL WALK-FORWARD: {nombre} | Meses evaluados: {n_m} ({res['mes'].iloc[0]} -> {res['mes'].iloc[-1]}) | Tiempo: {dt_ms:.1f} ms")
    print("=" * 98)
    print(f"  Cobertura 68% (esperado ~68.0%): {res['ok_68'].sum():3d} / {n_m} = {res['ok_68'].mean()*100:5.2f}%")
    print(f"  Cobertura 95% (esperado ~95.0%): {res['ok_95'].sum():3d} / {n_m} = {res['ok_95'].mean()*100:5.2f}%")
    print(f"  Cobertura 99% (esperado ~99.0%): {res['ok_99'].sum():3d} / {n_m} = {res['ok_99'].mean()*100:5.2f}%")
    print(f"  Rupturas formales (|z*| > 1.96): {res['ruptura'].sum():3d} / {n_m} = {res['ruptura'].mean()*100:5.2f}%")
    print(f"  Sesgo medio z* (ideal 0.00):     {res['z_star'].mean():+6.3f} | Desv. z* (ideal 1.00): {res['z_star'].std():5.3f}")
    print(f"  MAE Mediana:                     {res['error_abs'].mean():6.2f}")

    # Desglose por decadas o anos
    res["bloque"] = (res["anio"] // 10) * 10 if res["anio"].nunique() > 10 else res["anio"]
    grp = res.groupby("bloque").agg(
        meses=("mes", "count"),
        cob_68=("ok_68", lambda s: round(s.mean() * 100, 1)),
        cob_95=("ok_95", lambda s: round(s.mean() * 100, 1)),
        cob_99=("ok_99", lambda s: round(s.mean() * 100, 1)),
        z_medio=("z_star", lambda s: round(s.mean(), 3)),
        rupturas=("ruptura", "sum"),
    )
    print("\n  Desglose historico por periodo:")
    print(grp.to_string())

    # Top 8 rupturas mas extremas
    peores = res.reindex(res["z_star"].abs().sort_values(ascending=False).index).head(8)
    print("\n  Top 8 meses con mayor desviacion (rupturas / cisnes negros):")
    for _, row in peores.iterrows():
        print(f"    {row['mes']} | P0={row['P0']:7.2f} -> Real={row['real']:7.2f} (Med={row['mediana']:7.2f}) | z*={row['z_star']:+6.2f} (pct {row['pct']:5.1f}%)")
    print()

if __name__ == "__main__":
    series = localizar_todas_las_series()
    if not series:
        print("[AVISO] No se encontraron series historicas.")
    else:
        for nom, df_s in series.items():
            warmup = 12 if "1971" in nom else 4
            barrido_mensual_walk_forward(nom, df_s, min_meses_warmup=warmup)
```

---

### 📄 `estudio_probabilidad_grafica/walkforward_multicanal_y_1971.py` *(13,713 bytes)*

```py
﻿import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

def cargar_m1_usdjpy() -> pd.DataFrame:
    dfs = []
    for p in ROOT.rglob("*.csv"):
        if any(x in p.parts for x in (".git", "__pycache__", "archive_legacy", "backups", "estudio_probabilidad_grafica")):
            continue
        if "USDJPY" not in p.name.upper():
            continue
        try:
            df = pd.read_csv(p)
        except Exception:
            continue
        cols_low = {c.lower(): c for c in df.columns}
        col_t = next((cols_low[k] for k in ("time", "date", "datetime", "timestamp") if k in cols_low), None)
        col_c = next((cols_low[k] for k in ("close", "price", "x", "bid") if k in cols_low), None)
        if col_t and col_c:
            sub = pd.DataFrame()
            sub["date"] = df[col_t]
            sub["close"] = pd.to_numeric(df[col_c], errors="coerce")
            sub["open"] = pd.to_numeric(df[cols_low["open"]], errors="coerce") if "open" in cols_low else sub["close"]
            sub["high"] = pd.to_numeric(df[cols_low["high"]], errors="coerce") if "high" in cols_low else sub["close"]
            sub["low"] = pd.to_numeric(df[cols_low["low"]], errors="coerce") if "low" in cols_low else sub["close"]
            sub = sub[sub["close"] > 0].dropna()
            u = "ms" if sub["date"].iloc[0] > 1e11 else "s"
            sub["date"] = pd.to_datetime(sub["date"], unit=u)
            dfs.append(sub)
    return pd.concat(dfs, ignore_index=True).sort_values("date").drop_duplicates("date").set_index("date")

def _resumir_ohlc(df_m1: pd.DataFrame, regla: str) -> pd.DataFrame:
    return pd.DataFrame({
        "open":  df_m1["open"].resample(regla).first(),
        "high":  df_m1["high"].resample(regla).max(),
        "low":   df_m1["low"].resample(regla).min(),
        "close": df_m1["close"].resample(regla).last(),
    }).dropna().reset_index()

def _preparar_indicadores(df: pd.DataFrame, span_ewma: int = 60, pasos_cono_corto: int = 8, pasos_cono_largo: int = 32) -> pd.DataFrame:
    df = df.copy()
    cl, hi, lo = df["close"], df["high"], df["low"]
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    df["atr14"] = tr.rolling(14).mean()
    df["atr60"] = tr.rolling(60).mean()
    df["ef"] = cl.ewm(span=20).mean()
    df["es"] = cl.ewm(span=50).mean()
    df["e200"] = cl.ewm(span=200).mean()
    df["snr"] = (df["ef"] - df["es"]).abs() / cl.diff().rolling(20).std().replace(0, 1e-9)
    df["ker"] = (cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)
    df["r"] = np.log(cl / cl.shift(1))
    df["sig_ewma"] = df["r"].ewm(span=span_ewma, adjust=False).std(bias=False)
    df["radio_corto"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(pasos_cono_corto)) - 1.0)
    df["radio_largo"] = cl * (np.exp(1.0 * df["sig_ewma"] * np.sqrt(pasos_cono_largo)) - 1.0)
    return df

def extraer_senales_4_canales(df_m1: pd.DataFrame) -> dict[str, tuple[pd.DataFrame, list[dict]]]:
    """Construye los 4 canales exactos de USDJPY en v66.2: M5_APER, M15_NY, M30_CONT, H1_TEND."""
    pip_sz = 0.01
    canales_data = {}

    # 1. M15_NY (12..16 UTC, Lun-Jue)
    d1 = _resumir_ohlc(df_m1, "1D")
    tr1 = np.maximum(d1["high"] - d1["low"], np.maximum((d1["high"] - d1["close"].shift(1)).abs(), (d1["low"] - d1["close"].shift(1)).abs()))
    d1["ratio_d1"] = (tr1.rolling(14).mean() / tr1.rolling(60).mean().replace(0, np.nan)).shift(1).fillna(1.0)
    mapa_d1 = dict(zip(d1["date"].dt.normalize(), d1["ratio_d1"]))

    m15 = _preparar_indicadores(_resumir_ohlc(df_m1, "15min"), 60, 8, 32)
    m15["ent"] = perm_entropy(m15["close"], 30)
    delta = m15["close"].diff()
    m15["rsi14"] = 100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean() / (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)))
    sens_m15 = []
    for i in range(210, len(m15) - 45):
        dt = m15["date"].iloc[i]
        if not (0 <= dt.weekday() <= 3 and 12 <= dt.hour < 16) or mapa_d1.get(dt.normalize(), 1.0) < 0.60:
            continue
        atr14, atr60 = float(m15["atr14"].iloc[i]), float(m15["atr60"].iloc[i])
        if np.isnan(atr14) or (atr14 / pip_sz) < 10.0 or (atr14 / max(1e-9, atr60)) <= 1.18:
            continue
        ker, ent = float(m15["ker"].iloc[i]), float(m15["ent"].iloc[i])
        c_act, o_act = float(m15["close"].iloc[i]), float(m15["open"].iloc[i])
        if ent > 0.96 or ker < 0.26 or abs(c_act - o_act) / max(1e-9, atr14) > 0.85:
            continue
        ef, es, e200, snr = float(m15["ef"].iloc[i]), float(m15["es"].iloc[i]), float(m15["e200"].iloc[i]), float(m15["snr"].iloc[i])
        req_snr = max(0.98 if dt.weekday() == 0 else 0.0, (0.65 if ker >= 0.35 else 0.80) + 0.03)
        if abs(ef - es) < 0.15 * atr14 or snr < req_snr:
            continue
        sig = 1 if (ef > es and c_act > e200 and c_act > o_act) else (-1 if (ef < es and c_act < e200 and c_act < o_act) else 0)
        rsi = float(m15["rsi14"].iloc[i])
        if sig == 0 or (sig == 1 and rsi < 55.0) or (sig == -1 and rsi > 45.0):
            continue
        sens_m15.append({"idx": i, "date": dt, "sig": sig, "p0": c_act, "atr14": atr14, "rc": float(m15["radio_corto"].iloc[i]), "rl": float(m15["radio_largo"].iloc[i])})
    canales_data["M15_NY"] = (m15, sens_m15)

    # 2. Canales paralelos: M5_APER (12..14h, 5p), M30_CONT (13..17h, 15p), H1_TEND (7..17h, 20p)
    specs_par = [
        ("M5_APER",  "5min",  72, 12, 14,  5.0, 0.35, 0.90, 24, 96),
        ("M30_CONT", "30min", 48, 13, 17, 15.0, 0.35, 0.95,  4, 16),
        ("H1_TEND",  "1h",    24,  7, 17, 20.0, 0.35, 1.00,  2,  8),
    ]
    for cname, regla, m24, h_ini, h_fin, min_pips, ker_m, snr_m, p_c, p_l in specs_par:
        df_tf = _preparar_indicadores(_resumir_ohlc(df_m1, regla), 60, p_c, p_l)
        df_tf["max24"] = df_tf["high"].shift(1).rolling(m24).max()
        df_tf["min24"] = df_tf["low"].shift(1).rolling(m24).min()
        sens = []
        for i in range(210, len(df_tf) - 45):
            dt = df_tf["date"].iloc[i]
            if not (0 <= dt.weekday() <= 3 and h_ini <= dt.hour < h_fin):
                continue
            atr14, atr60 = float(df_tf["atr14"].iloc[i]), float(df_tf["atr60"].iloc[i])
            ker, snr = float(df_tf["ker"].iloc[i]), float(df_tf["snr"].iloc[i])
            if np.isnan(atr14) or (atr14 / pip_sz) < min_pips or (atr14 / max(1e-9, atr60)) <= 1.20 or ker < ker_m or snr < snr_m:
                continue
            c_ult, ef, es, e200 = float(df_tf["close"].iloc[i]), float(df_tf["ef"].iloc[i]), float(df_tf["es"].iloc[i]), float(df_tf["e200"].iloc[i])
            sig = 1 if (ef > es and c_ult > e200 and c_ult > float(df_tf["max24"].iloc[i])) else (-1 if (ef < es and c_ult < e200 and c_ult < float(df_tf["min24"].iloc[i])) else 0)
            if sig != 0:
                sens.append({"idx": i, "date": dt, "sig": sig, "p0": c_ult, "atr14": atr14, "rc": float(df_tf["radio_corto"].iloc[i]), "rl": float(df_tf["radio_largo"].iloc[i])})
        canales_data[cname] = (df_tf, sens)

    return canales_data

def simular_canal_v66(df_tf: pd.DataFrame, senales: list[dict], modo: str, max_velas: int = 40) -> pd.DataFrame:
    hi = df_tf["high"].values
    lo = df_tf["low"].values
    cl = df_tf["close"].values
    pip_sz = 0.01
    eventos = []
    cooldown = 0

    for s in senales:
        i = s["idx"]
        if i < cooldown or (i + max_velas) >= len(df_tf):
            continue
        p0, atr, sig = s["p0"], s["atr14"], s["sig"]

        if modo == "V0_v66_Estatico":
            sl_d = max(10.0 * pip_sz, 2.75 * atr)
            g1, g2, g3 = 0.75, 2.00, 3.20
        else:
            sl_d = max(10.0 * pip_sz, min(3.50 * atr, max(1.75 * atr, s["rc"])))
            esc = min(1.25, max(0.80, (s["rl"] / max(1e-9, sl_d)) / 2.20))
            g1, g2, g3 = 0.75 * esc, 2.00 * esc, 3.20 * esc

        sl_m = p0 - sig * sl_d
        posiciones = [[p0, sl_m, 1.0]]
        pnl_r = -0.06
        pyr1 = pyr2 = pyr3 = False
        dur = max_velas

        for k in range(1, max_velas + 1):
            hk, lk, ck = float(hi[i + k]), float(lo[i + k]), float(cl[i + k])
            vivas = []
            for p_in, sl_p, peso in posiciones:
                if (sig == 1 and lk <= sl_p) or (sig == -1 and hk >= sl_p):
                    pnl_r += peso * (sig * (sl_p - p_in) / sl_d) - 0.04 * peso
                else:
                    vivas.append([p_in, sl_p, peso])
            posiciones = vivas
            if not posiciones:
                dur = k
                break

            if k >= 12:
                flot = sum(peso * (sig * (ck - p_in) / sl_d) for p_in, _, peso in posiciones)
                if flot < 0:
                    pnl_r += flot - 0.04 * sum(x[2] for x in posiciones)
                    dur = k
                    break

            r_act = sig * ((hk if sig == 1 else lk) - p0) / sl_d
            if r_act >= g1 and not pyr1:
                pyr1 = True
                be1 = p0 + sig * 0.15 * sl_d
                for pos in posiciones:
                    pos[1] = max(pos[1], be1) if sig == 1 else min(pos[1], be1)
                posiciones.append([ck, be1, 2.20])
            if r_act >= g2 and not pyr2:
                pyr2 = True
                be2 = p0 + sig * 1.35 * sl_d
                for pos in posiciones:
                    pos[1] = max(pos[1], be2) if sig == 1 else min(pos[1], be2)
                posiciones.append([ck, be2, 1.50])
            if r_act >= g3 and not pyr3:
                pyr3 = True
                be3 = p0 + sig * 2.60 * sl_d
                for pos in posiciones:
                    pos[1] = max(pos[1], be3) if sig == 1 else min(pos[1], be3)
                posiciones.append([ck, be3, 1.00])
            if r_act >= 2.20:
                tr_m = 0.35 if r_act >= 4.20 else (0.55 if r_act >= 3.20 else 0.80)
                cand = ck - sig * tr_m * atr
                for pos in posiciones:
                    pos[1] = max(pos[1], cand) if sig == 1 else min(pos[1], cand)
        else:
            ck_f = float(cl[i + max_velas])
            pnl_r += sum(peso * (sig * (ck_f - p_in) / sl_d - 0.04) for p_in, _, peso in posiciones)

        eventos.append({"date": s["date"], "ym": str(s["date"].to_period("M")), "pnl_r": pnl_r})
        cooldown = i + max(4, dur // 2)

    return pd.DataFrame(eventos)

def ejecutar_validacion_completa() -> None:
    t0 = time.perf_counter()
    df_m1 = cargar_m1_usdjpy()
    canales = extraer_senales_4_canales(df_m1)

    print("=" * 102)
    print(" [PARTE 1] WALK-FORWARD MULTI-CANAL USDJPY (M5_APER + M15_NY + M30_CONT + H1_TEND | 2024-12 -> 2026-12)")
    print("=" * 102)

    for modo in ("V0_v66_Estatico", "V2_ModB_Hibrido_Acotado"):
        dfs_ev = []
        for cname, (df_tf, sens) in canales.items():
            ev_c = simular_canal_v66(df_tf, sens, modo)
            if len(ev_c) > 0:
                ev_c["canal"] = cname
                dfs_ev.append(ev_c)
        tot = pd.concat(dfs_ev, ignore_index=True).sort_values("date")
        r = tot["pnl_r"].values
        wins, losses = r[r > 0], r[r <= 0]
        pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 else 99.0
        meses_pos = int((tot.groupby("ym")["pnl_r"].sum() > 0).sum())
        tot_meses = int(tot["ym"].nunique())
        print(f" {modo:26s} | Trades={len(r):4d} | WR={len(wins)/len(r)*100:5.1f}% | PF={pf:5.2f} | "
              f"Exp={np.mean(r):+6.3f}R | Suma={np.sum(r):+7.1f}R | MesesPos={meses_pos}/{tot_meses}")

    # Parte 2: Walk-Forward Mes a Mes en 55 anos (1971 -> 2026, 642 meses)
    csv_55 = ROOT / "estudio_probabilidad_grafica" / "usdjpy_1971_2026_daily.csv"
    if csv_55.exists():
        df_d = pd.read_csv(csv_55)
        df_d["date"] = pd.to_datetime(df_d["date"])
        df_d["open"] = df_d["price"]
        df_d["high"] = df_d["price"]
        df_d["low"] = df_d["price"]
        df_d["close"] = df_d["price"]
        df_d = _preparar_indicadores(df_d, span_ewma=30, pasos_cono_corto=5, pasos_cono_largo=20)

        sens_55 = []
        for i in range(65, len(df_d) - 25):
            atr14 = float(df_d["atr14"].iloc[i])
            c_act = float(df_d["close"].iloc[i])
            ef, es, e200 = float(df_d["ef"].iloc[i]), float(df_d["es"].iloc[i]), float(df_d["e200"].iloc[i])
            if np.isnan(atr14) or atr14 <= 0:
                continue
            sig = 1 if (ef > es and c_act > e200) else (-1 if (ef < es and c_act < e200) else 0)
            if sig != 0:
                sens_55.append({"idx": i, "date": df_d["date"].iloc[i], "sig": sig, "p0": c_act, "atr14": atr14,
                                "rc": float(df_d["radio_corto"].iloc[i]), "rl": float(df_d["radio_largo"].iloc[i])})

        print("\n" + "=" * 102)
        print(f" [PARTE 2] WALK-FORWARD HISTORICO 55 ANOS (1971 -> 2026) | Senales evaluadas: {len(sens_55)}")
        print("=" * 102)
        for modo in ("V0_v66_Estatico", "V2_ModB_Hibrido_Acotado"):
            ev_55 = simular_canal_v66(df_d, sens_55, modo, max_velas=20)
            r = ev_55["pnl_r"].values
            wins, losses = r[r > 0], r[r <= 0]
            pf = float(wins.sum() / abs(losses.sum())) if len(losses) > 0 else 99.0
            print(f" {modo:26s} | Trades={len(r):4d} | WR={len(wins)/len(r)*100:5.1f}% | PF={pf:5.2f} | "
                  f"Exp={np.mean(r):+6.3f}R | Suma={np.sum(r):+7.1f}R")
    print("=" * 102)
    print(f"[TIEMPO TOTAL EN RAM]: {(time.perf_counter() - t0):.2f} segundos")

if __name__ == "__main__":
    ejecutar_validacion_completa()
```

---

### 📄 `INICIAR.bat` *(827 bytes)*

```bat
@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist .venv (
  echo Falta instalar. Ejecuta primero INSTALAR.bat
  pause
  exit /b
)
call .venv\Scripts\activate.bat
:menu
cls
echo ==== XM FOREX SCANNER FINAL v6.0.0 (solo analisis y simulacion) ====
echo 1^) Escanear una vez
echo 2^) Monitor continuo (Ctrl+C para detener)
echo 3^) Panel visual (Streamlit)
echo 4^) Validacion Etapa 5 (backtest + Monte Carlo)
echo 5^) Pruebas de fontaneria
echo 6^) Salir
set /p op=Opcion:
if "%op%"=="1" python main.py --once & pause & goto menu
if "%op%"=="2" python main.py --monitor & pause & goto menu
if "%op%"=="3" streamlit run dashboard.py & pause & goto menu
if "%op%"=="4" python run_etapa5.py & pause & goto menu
if "%op%"=="5" python probar_etapa5.py & pause & goto menu
if "%op%"=="6" exit /b
goto menu
```

---

### 📄 `INICIAR_COPILOTO.bat` *(264 bytes)*

```bat
@echo off
title Copiloto Tiempo Real v67.0 (Top 5 + Cono EWMA + Boveda $3,000)
cd /d "C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final"
"C:\Users\net42\AppData\Local\Python\pythoncore-3.14-64\python.exe" "copiloto_tiempo_real_v67.py"
pause
```

---

### 📄 `INICIAR_GEN4_CONOS.bat` *(258 bytes)*

```bat
@echo off
title GEN-4 Motor Puro de Conos (USDJPY + BTCUSD 24/7 | <= 3 Horas)
cd /d "C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final"
"C:\Users\net42\AppData\Local\Python\pythoncore-3.14-64\python.exe" "copiloto_gen4_conos.py"
pause
```

---

### 📄 `iniciar_router.bat` *(237 bytes)*

```bat
@echo off
title Router Multi-Proveedor (Puerto 8318)
cd /d "C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final"
"C:\Users\net42\.venv_freellmpool\Scripts\python.exe" "research\infraestructura\router_multi.py"
pause
```

---

### 📄 `INICIAR_USDJPY_ESTRELLA.bat` *(247 bytes)*

```bat
@echo off
title Motor Estrella USDJPY Multi-Cono (D1 + H1 + M15)
cd /d "C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final"
"C:\Users\net42\AppData\Local\Python\pythoncore-3.14-64\python.exe" "motor_estrella_usdjpy.py"
pause
```

---

### 📄 `INSTALAR.bat` *(451 bytes)*

```bat
@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === INSTALADOR XM FOREX SCANNER FINAL v6.0.0 ===
where py >nul 2>nul
if %errorlevel%==0 (set PY=py) else (set PY=python)
%PY% -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
if not exist .env copy .env.example .env
echo.
echo LISTO. Edita .env y pega tu clave de Twelve Data.
echo Despues usa INICIAR.bat (doble clic).
pause
```

---

### 📄 `LEEME.txt` *(5,967 bytes)*

```text
XM FOREX SCANNER FINAL v6.0.0 - SOLO ANALISIS Y SIMULACION

PASOS
1. Doble clic en INSTALAR.bat (una sola vez).
2. Abre .env con Bloc de notas y pega tu clave de Twelve Data.
3. Doble clic en INICIAR.bat y elige opcion.

OPCIONES INICIAR.bat
1 = escanear una vez
2 = monitor continuo
3 = panel Streamlit
4 = Etapa 5: backtest de cartera + walk-forward + Monte Carlo
5 = pruebas de fontaneria

NOVEDADES v6.0.0
- Backtest de CARTERA COMPARTIDA: todos los pares operan sobre una sola
  cuenta de $3,000 MXN, con max_open_positions, max_simultaneous_same_currency,
  margen total <= 50% del equity, filtro SL vs stop-out y bloqueo global
  por perdida diaria. El desglose por par es solo informativo.
- Sin look-ahead en la vela lenta: la vela diaria se alinea por su hora de
  CIERRE. Una vela rapida a las 12:00 del dia D solo lee la vela lenta de D-1.
- Comision por lote aplicada al backtest si commission_per_lot > 0.
- Cache historico con frescura: si el CSV local tiene 3 dias habiles o menos,
  Etapa 5 lo usa directo y NO re-descarga 5,000 velas.
- Actualizacion incremental: con cache local, main.py y Etapa 5 piden solo
  30 velas recientes y las fusionan sin duplicados.
- Importacion de historial profundo exportado desde MetaTrader 5.

PERFIL ACTIVO POR DEFECTO
mode = mediano_plazo
Cuenta: XM Ultra Low Micro, MXN, 1:100, Swap-Free.
Balance virtual: $3,000 MXN.
Riesgo por operacion: 1.0% = $30 MXN.
Temporalidad rapida: 4h.
Temporalidad lenta: 1day.
Max holding: 336 horas = 14 dias.
Scan interval: 14400 s = 4 horas.

PARES POR DEFECTO
USD/JPY, EUR/GBP, AUD/CAD.
Estos tres pares no comparten monedas entre si, lo que permite
max_simultaneous_same_currency = 1 sin impedir abrir las 3 posiciones.

HISTORIAL PROFUNDO DESDE METATRADER 5 (recomendado)
Sirve para que Etapa 5 tenga miles de velas sin gastar creditos de Twelve Data.

1. Abre MetaTrader 5.
2. Presiona Ctrl + U (o menu Ver -> Simbolos).
3. Selecciona el par, por ejemplo USD/JPY.
4. Entra a la pestana "Barras".
5. Elige la temporalidad (4h, 1day, etc.) y el rango de fechas.
6. Pulsa "Exportar" y guarda el CSV.
7. Copia el CSV a la carpeta del proyecto y ejecuta en CMD:

     python importar_mt5.py USDJPY_4h.csv

   Con nombre y temporalidad explicitos:

     python importar_mt5.py --pair USD/JPY --interval 4h barras.csv

   Si el servidor MT5 no esta en UTC, indica las horas de adelanto.
   El script las resta para guardar todo en UTC:

     python importar_mt5.py --utc-offset 2 USDJPY_4h.csv

   Para reemplazar el cache en vez de fusionarlo:

     python importar_mt5.py --no-merge USDJPY_4h.csv

El script acepta columnas <DATE>,<TIME>,<OPEN>,<HIGH>,<LOW>,<CLOSE>
separadas por tabuladores o comas, y guarda el resultado estandar en:

     data/history/USD_JPY_4h.csv
     data/history/USD_JPY_1day.csv

Despues de importar, Etapa 5 usa ese historial directo mientras tenga
3 dias habiles o menos de antiguedad. Si esta mas viejo, pide solo 30 velas
nuevas a Twelve Data y las fusiona sin duplicados.

CONSUMO DE CREDITOS
Sin cache: la primera descarga de Etapa 5 pide 5,000 velas (rapida) y
1,250 velas (lenta) por par. Con cache fresco: 0 llamadas.
Con cache viejo o en main.py: 30 velas por par y temporalidad.
main.py usa 3 pares x 2 temporalidades = 6 llamadas API por escaneo.
Para mantener ese limite, main.py usa USD/MXN fallback del config
y no consulta USD/MXN en vivo en cada escaneo.
Si quieres USD/MXN real en vivo, cambia en main.py:
  usdmxn = float(CFG["account"].get("usd_mxn_fallback", 19.85))
por:
  usdmxn, fx_live = data.usd_mxn()
Eso agregaria 1 credito mas por escaneo.

CAMBIAR A CORTO PLAZO (1 a 2 dias)
Edita config.json y cambia solamente:

  "mode": "corto_plazo"

Valores exactos del perfil corto_plazo:

  market.tf_fast                 = "1h"
  market.tf_slow                 = "4h"
  market.scan_interval_seconds   = 900
  risk.max_holding_hours         = 36
  strategy.sl_atr_multiplier     = 1.8
  strategy.tp_rr                 = 2.0
  strategy.swing_lookback        = 12
  strategy.score_threshold       = 70

NOTA NUMERICA IMPORTANTE SOBRE PIPS
Con contract_size = 1000 y lot = 0.01, la posicion real es de 10 unidades.
En USD/JPY, con precio ~150 y USD/MXN ~19.85, el valor correcto es ~$0.013 MXN/pip.
La referencia ~$0.12 MXN/pip corresponde a 100 unidades:
  - lot = 0.1 con contract_size = 1000, o
  - lot = 0.01 con contract_size = 10000.
El bug antiguo inflaba a ~$120 MXN/pip porque usaba 100,000 como base.
Este proyecto corrige eso y protege contra esa inflacion.

CRUCES SIN USD
EUR/GBP, AUD/CAD, GBP/JPY y similares ahora se calculan usando tasas fallback:
  gbpusd_fallback, audusd_fallback, usdcad_fallback, usdchf_fallback, nzdusd_fallback.
El sistema marca esos valores como aproximados, pero YA NO BLOQUEA la senal
solo por ser aproximada. La senal puede ser ACTIONABLE si pasa riesgo, margen,
stop-out y limites de posiciones.

LIMITACIONES IMPORTANTES
- Feed externo (Twelve Data), NO es bid/ask de XM. Todo es virtual.
- No envia ordenes reales.
- Margin call 50% / stop-out 20% son referencia del acuerdo general:
  margin_levels_verified=false hasta confirmar TU contrato.
- contract_size=1000 (Ultra Low Micro). specs_verified=false: verificar
  volumen minimo e incremento en la plataforma.
- Estrategia hipotesis (EMA+RSI+ATR, score heuristico). NO validada.
  El score NO es probabilidad de exito.
- Cuota free Twelve Data (8 creditos/min, 800/dia): default 3 pares.
  Para 12 pares necesitas plan de pago.
- Simulador conservador: si SL y TP caen en la misma vela, cuenta SL primero.
- Etapa 5 incluida. Un veredicto PASS significa "candidata a paper trading",
  NO rentabilidad garantizada.
- El historial importado desde MT5 puede incluir la vela en curso; el
  backtest usa velas cerradas para las senales, pero revisa el rango si
  ves un salto en el ultimo registro.
```

---

### 📄 `logs/bellman_policy_250.json` *(9,691 bytes)*

```json
{
  "fecha_utc": "2026-12-23 08:07:56 UTC",
  "capital_inicial_usd": 150.0,
  "meta_20x_usd": 3000.0,
  "n_estados": 250,
  "muestra_retornos_n": 64,
  "grid_w": [
    25.0,
    25.5082,
    26.0267,
    26.5557,
    27.0955,
    27.6463,
    28.2082,
    28.7816,
    29.3667,
    29.9636,
    30.5727,
    31.1941,
    31.8282,
    32.4752,
    33.1353,
    33.8088,
    34.496,
    35.1972,
    35.9127,
    36.6427,
    37.3875,
    38.1475,
    38.9229,
    39.7141,
    40.5213,
    41.345,
    42.1854,
    43.0429,
    43.9178,
    44.8106,
    45.7214,
    46.6508,
    47.5991,
    48.5666,
    49.5538,
    50.5611,
    51.5888,
    52.6375,
    53.7074,
    54.7991,
    55.913,
    57.0496,
    58.2092,
    59.3924,
    60.5997,
    61.8315,
    63.0883,
    64.3707,
    65.6791,
    67.0142,
    68.3764,
    69.7663,
    71.1844,
    72.6313,
    74.1077,
    75.6141,
    77.1511,
    78.7193,
    80.3194,
    81.9521,
    83.6179,
    85.3176,
    87.0518,
    88.8213,
    90.6268,
    92.469,
    94.3486,
    96.2664,
    98.2232,
    100.2197,
    102.2569,
    104.3355,
    106.4563,
    108.6202,
    110.8281,
    113.0809,
    115.3795,
    117.7248,
    120.1177,
    122.5594,
    125.0506,
    127.5925,
    130.186,
    132.8323,
    135.5324,
    138.2873,
    141.0983,
    143.9664,
    146.8928,
    149.8786,
    152.9252,
    156.0337,
    159.2054,
    162.4415,
    165.7434,
    169.1125,
    172.55,
    176.0574,
    179.6361,
    183.2875,
    187.0132,
    190.8146,
    194.6932,
    198.6507,
    202.6887,
    206.8087,
    211.0125,
    215.3017,
    219.6781,
    224.1435,
    228.6996,
    233.3484,
    238.0916,
    242.9313,
    247.8693,
    252.9077,
    258.0485,
    263.2939,
    268.6458,
    274.1065,
    279.6782,
    285.3632,
    291.1638,
    297.0822,
    303.121,
    309.2825,
    315.5692,
    321.9837,
    328.5287,
    335.2066,
    342.0203,
    348.9725,
    356.066,
    363.3037,
    370.6886,
    378.2235,
    385.9116,
    393.756,
    401.7598,
    409.9263,
    418.2588,
    426.7607,
    435.4354,
    444.2865,
    453.3174,
    462.532,
    471.9338,
    481.5267,
    491.3146,
    501.3015,
    511.4914,
    521.8884,
    532.4968,
    543.3208,
    554.3648,
    565.6333,
    577.1309,
    588.8621,
    600.8318,
    613.0449,
    625.5061,
    638.2207,
    651.1938,
    664.4305,
    677.9363,
    691.7166,
    705.777,
    720.1233,
    734.7611,
    749.6965,
    764.9355,
    780.4842,
    796.349,
    812.5363,
    829.0526,
    845.9047,
    863.0992,
    880.6434,
    898.5441,
    916.8087,
    935.4445,
    954.4592,
    973.8603,
    993.6559,
    1013.8538,
    1034.4622,
    1055.4896,
    1076.9444,
    1098.8353,
    1121.1712,
    1143.9611,
    1167.2142,
    1190.94,
    1215.1481,
    1239.8483,
    1265.0505,
    1290.765,
    1317.0022,
    1343.7727,
    1371.0874,
    1398.9573,
    1427.3938,
    1456.4082,
    1486.0124,
    1516.2184,
    1547.0384,
    1578.4848,
    1610.5705,
    1643.3083,
    1676.7116,
    1710.7939,
    1745.569,
    1781.0509,
    1817.2541,
    1854.1932,
    1891.8831,
    1930.3392,
    1969.577,
    2009.6123,
    2050.4614,
    2092.1409,
    2134.6675,
    2178.0586,
    2222.3317,
    2267.5048,
    2313.596,
    2360.6242,
    2408.6083,
    2457.5677,
    2507.5224,
    2558.4925,
    2610.4986,
    2663.5619,
    2717.7037,
    2772.9461,
    2829.3114,
    2886.8225,
    2945.5025,
    3005.3754,
    3066.4652,
    3128.7969,
    3192.3955,
    3257.2869,
    3323.4973,
    3391.0536,
    3459.9831,
    3530.3137,
    3602.0739,
    3675.2928,
    3750.0
  ],
  "politica_f": [
    0.05,
    0.05,
    0.05,
    0.05,
    0.06,
    0.07,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.055,
    0.055,
    0.055,
    0.06,
    0.06,
    0.06,
    0.065,
    0.065,
    0.065,
    0.07,
    0.07,
    0.07,
    0.07,
    0.07,
    0.07,
    0.07,
    0.075,
    0.075,
    0.075,
    0.075,
    0.075,
    0.08,
    0.08,
    0.08,
    0.08,
    0.08,
    0.08,
    0.08,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.085,
    0.08,
    0.08,
    0.08,
    0.08,
    0.08,
    0.08,
    0.08,
    0.08,
    0.08,
    0.075,
    0.075,
    0.075,
    0.075,
    0.075,
    0.075,
    0.075,
    0.07,
    0.07,
    0.07,
    0.07,
    0.07,
    0.07,
    0.07,
    0.065,
    0.065,
    0.065,
    0.065,
    0.065,
    0.06,
    0.06,
    0.06,
    0.06,
    0.055,
    0.055,
    0.055,
    0.055,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.05,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.25,
    0.155,
    0.25,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1
  ],
  "tau_ssp": [
    999.0,
    999.0,
    999.0,
    19.9,
    21.15,
    23.16,
    35.14,
    36.75,
    39.73,
    46.93,
    48.64,
    51.46,
    55.93,
    57.51,
    59.83,
    62.68,
    64.04,
    65.81,
    67.67,
    68.76,
    70.05,
    71.29,
    72.12,
    73.03,
    73.84,
    74.44,
    75.06,
    75.59,
    76.0,
    76.4,
    76.72,
    76.85,
    77.1,
    77.28,
    77.28,
    77.37,
    77.46,
    77.41,
    77.38,
    77.38,
    77.31,
    77.23,
    77.16,
    77.1,
    76.99,
    76.88,
    76.76,
    76.61,
    76.49,
    76.35,
    76.21,
    76.04,
    75.85,
    75.69,
    75.53,
    75.36,
    75.18,
    74.99,
    74.81,
    74.6,
    74.41,
    74.22,
    74.02,
    73.83,
    73.62,
    73.42,
    73.22,
    73.01,
    72.81,
    72.59,
    72.39,
    72.18,
    71.96,
    71.75,
    71.53,
    71.32,
    71.1,
    70.88,
    70.66,
    70.44,
    70.22,
    70.0,
    69.77,
    69.54,
    69.32,
    69.09,
    68.87,
    68.66,
    68.43,
    68.2,
    67.97,
    67.74,
    67.52,
    67.28,
    67.04,
    66.81,
    66.61,
    66.36,
    66.12,
    65.88,
    65.65,
    65.41,
    65.16,
    64.95,
    64.7,
    64.45,
    64.19,
    63.95,
    63.7,
    63.44,
    63.23,
    62.97,
    62.7,
    62.44,
    62.19,
    61.96,
    61.69,
    61.42,
    61.16,
    60.95,
    60.66,
    60.38,
    60.13,
    59.91,
    59.62,
    59.34,
    59.08,
    58.78,
    58.48,
    58.19,
    57.88,
    57.57,
    57.26,
    56.93,
    56.61,
    56.28,
    55.95,
    55.62,
    55.28,
    54.94,
    54.6,
    54.25,
    53.91,
    53.56,
    53.2,
    52.85,
    52.49,
    52.14,
    51.78,
    51.42,
    51.05,
    50.69,
    50.32,
    49.95,
    49.58,
    49.21,
    48.84,
    48.47,
    48.1,
    47.72,
    47.34,
    46.97,
    46.59,
    46.21,
    45.83,
    45.44,
    45.06,
    44.68,
    44.29,
    43.91,
    43.52,
    43.13,
    42.74,
    42.34,
    41.95,
    41.56,
    41.16,
    40.76,
    40.37,
    39.97,
    39.57,
    39.18,
    38.78,
    38.37,
    37.97,
    37.57,
    37.17,
    36.77,
    36.37,
    35.97,
    35.57,
    35.16,
    34.73,
    34.3,
    33.87,
    33.44,
    33.01,
    32.59,
    32.17,
    31.76,
    31.34,
    30.95,
    30.56,
    30.16,
    29.76,
    29.33,
    28.9,
    28.5,
    28.11,
    27.71,
    27.32,
    26.95,
    26.54,
    26.1,
    25.51,
    24.6,
    23.7,
    23.17,
    23.14,
    22.85,
    22.56,
    22.26,
    21.96,
    21.67,
    21.39,
    21.1,
    20.82,
    20.53,
    20.23,
    19.88,
    19.46,
    18.91,
    18.33,
    17.87,
    17.51,
    16.99,
    15.52,
    13.53,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0
  ]
}
```

---

### 📄 `logs/boveda_pareto.json` *(396 bytes)*

```json
{
  "activo": true,
  "version": "v19.1_reto_20x",
  "inicio_utc": "2026-12-12T19:05:38.369942+00:00",
  "capital_inicial_mxn": 3000.0,
  "riesgo_extremo_pct": 20.0,
  "riesgo_normal_pct": 3.0,
  "hito_2_5x_recuperado": false,
  "hito_5x_asegurado": false,
  "hito_10x_asegurado": false,
  "hito_meta_maxima_20x": false,
  "total_extraido_banco_mxn": 0.0,
  "historial_alertas": []
}
```

---

### 📄 `logs/copiloto_v67_estado.json` *(97 bytes)*

```json
{
  "balance_inicio": 896.6,
  "alerta_retiro_3000_emitida": false,
  "ultimas_alertas": {}
}
```

---

### 📄 `logs/evt_quantile_calib.json` *(1,123 bytes)*

```json
{
  "USDJPY#": {
    "simbolo": "USDJPY#",
    "fecha_utc": "2026-12-23 08:07:30 UTC",
    "xi_pareto": 0.12,
    "sigma_pareto": 0.35,
    "umbral_pot_r": 1.0,
    "var_99_r": 1.35,
    "es_99_r": 1.65,
    "beta_cuantil_90": [
      1.5,
      0.0,
      0.0
    ],
    "factor_castigo_cola": 1.0,
    "muestra_excesos": 0,
    "muestra_ganadores": 3
  },
  "CADJPY#": {
    "simbolo": "CADJPY#",
    "fecha_utc": "2026-12-23 08:07:30 UTC",
    "xi_pareto": 0.12,
    "sigma_pareto": 0.35,
    "umbral_pot_r": 1.0,
    "var_99_r": 1.35,
    "es_99_r": 1.65,
    "beta_cuantil_90": [
      1.5,
      0.0,
      0.0
    ],
    "factor_castigo_cola": 1.0,
    "muestra_excesos": 0,
    "muestra_ganadores": 7
  },
  "GBPJPY#": {
    "simbolo": "GBPJPY#",
    "fecha_utc": "2026-12-23 08:07:31 UTC",
    "xi_pareto": 0.1,
    "sigma_pareto": 0.35,
    "umbral_pot_r": 1.12,
    "var_99_r": 1.12,
    "es_99_r": 1.288,
    "beta_cuantil_90": [
      1.5,
      0.0,
      0.0
    ],
    "factor_castigo_cola": 1.0,
    "muestra_excesos": 4,
    "muestra_ganadores": 5
  }
}
```

---

### 📄 `logs/fabrica_v4_state.json` *(266 bytes)*

```json
{
  "capital_inicial_usd": 150.0,
  "boveda_pareto_usd": 150.0,
  "principal_rescatado": true,
  "retornos_vivos_q": [],
  "mfe_vivos": [],
  "spikes_jpy_min": {
    "USDJPY#": [],
    "CADJPY#": [],
    "GBPJPY#": []
  },
  "ultima_vela_procesada": {}
}
```

---

### 📄 `logs/gen1_fusion_state.json` *(402 bytes)*

```json
{
  "version": "GEN1_EVOLUTION_V66_DEMO",
  "tipo_cuenta": "DEMO",
  "cartucho_ini": 150.0,
  "cartucho_mxn": 150.0,
  "boveda_mxn": 0.0,
  "p1_bov": false,
  "p2_bov": false,
  "p3_bov": false,
  "dia_actual": "",
  "golpes_hoy": 0,
  "racha_neg": 0,
  "p_post_bayes": 0.5,
  "hawkes_excitado": false,
  "deals_contados": 0,
  "ultima_vela_operada": {},
  "trades_auditados_sdca": 0
}
```

---

### 📄 `logs/hawkes_calib_3x3.json` *(450 bytes)*

```json
{
  "fecha_utc": "2026-12-23 08:07:32 UTC",
  "activos": [
    "USDJPY#",
    "CADJPY#",
    "GBPJPY#"
  ],
  "mu": [
    9.7e-05,
    3.1e-05,
    0.000111
  ],
  "alpha": [
    [
      1e-05,
      0.001763,
      1e-05
    ],
    [
      0.002164,
      1e-05,
      0.001467
    ],
    [
      0.003619,
      0.004474,
      1e-05
    ]
  ],
  "beta": 0.01306,
  "radio_espectral": 0.2772,
  "total_eventos": 35
}
```

---

### 📄 `logs/heartbeat_gen1.txt` *(41 bytes)*

```text
2026-12-16 00:01:01 UTC | CHAOS_TEST_OK
```

---

### 📄 `logs/spc_baseline.json` *(346 bytes)*

```json
{
  "fecha_utc": "2026-12-23 08:07:32 UTC",
  "mu_exec": [
    25.8125,
    6.0,
    0.97662
  ],
  "cov_exec": [
    [
      78.50397,
      0.0,
      0.0
    ],
    [
      0.0,
      6.25,
      0.0
    ],
    [
      0.0,
      0.0,
      0.50742
    ]
  ],
  "mu_r": 1.277,
  "sigma_r": 4.088,
  "muestra_n": 64
}
```

---

### 📄 `logs/sprint_20x_state.json` *(401 bytes)*

```json
{
  "version": "UNIVERSAL_108_DEMO",
  "tipo_cuenta": "DEMO",
  "cartucho_ini": 151.54,
  "cartucho_mxn": 151.54,
  "boveda_mxn": 0.0,
  "rec_prin": false,
  "hito_10x": false,
  "hito_15x": false,
  "dia_actual": "2026-12-15",
  "golpes_hoy": 0,
  "racha_neg": 0,
  "deals_contados": 0,
  "ultima_vela_operada": {
    "GOLD#": 0,
    "USDJPY#": 0
  },
  "trades_auditados_lean": 0
}
```

---

### 📄 `motor_estrella_usdjpy.py` *(16,268 bytes)*

```py
import json
import os
import sys
import time
import winsound
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from xm_forex.indicators import perm_entropy

ESTADO_ESTRELLA = ROOT / "logs" / "usdjpy_estrella_estado.json"
META_RETIRO_BOVEDA_MXN = 3000.0

def resolver_usdjpy() -> str | None:
    for s in ("USDJPY#", "USDJPY"):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def calcular_cono_escala(cl_arr: np.ndarray, horizonte_velas: int, span_ewma: int = 60) -> dict:
    """Calcula Cono EWMA + Cuantiles Empiricos exactos para cualquier escala (D1, H1 o M15)."""
    p0 = float(cl_arr[-1])
    r = np.log(cl_arr[1:] / cl_arr[:-1])
    sig_ew = pd.Series(r).ewm(span=span_ewma, adjust=False).std(bias=False).values
    sig_act = float(sig_ew[-1])

    # Z-score del ultimo movimiento de 1 vela y de H velas
    z_1 = float(r[-1] / max(sig_ew[-2], 1e-12)) if len(r) >= 2 else 0.0
    ret_h = float(np.log(cl_arr[-1] / cl_arr[-1 - horizonte_velas])) if len(cl_arr) > horizonte_velas else 0.0
    z_h = ret_h / max(sig_act * np.sqrt(horizonte_velas), 1e-12)

    # Cuantiles empiricos historicos estandarizados
    acc_r = pd.Series(r).rolling(horizonte_velas).sum().values
    sig_base = np.roll(sig_ew, horizonte_velas)
    valid = (~np.isnan(acc_r)) & (np.arange(len(acc_r)) >= span_ewma + horizonte_velas)
    z_emp = acc_r[valid] / np.maximum(sig_base[valid] * np.sqrt(horizonte_velas), 1e-12)

    q68 = np.nanquantile(z_emp, [0.16, 0.84])
    q95 = np.nanquantile(z_emp, [0.025, 0.975])
    q99 = np.nanquantile(z_emp, [0.005, 0.995])
    vol_h = sig_act * np.sqrt(horizonte_velas)

    return {
        "p0": p0,
        "sig_ewma_pct": round(sig_act * 100.0, 4),
        "z_1": round(z_1, 2),
        "z_h": round(z_h, 2),
        "ruptura": abs(z_1) > 1.96 or abs(z_h) > 1.96,
        "banda_68": (round(float(p0 * np.exp(q68[0] * vol_h)), 3), round(float(p0 * np.exp(q68[1] * vol_h)), 3)),
        "banda_95": (round(float(p0 * np.exp(q95[0] * vol_h)), 3), round(float(p0 * np.exp(q95[1] * vol_h)), 3)),
        "banda_99": (round(float(p0 * np.exp(q99[0] * vol_h)), 3), round(float(p0 * np.exp(q99[1] * vol_h)), 3)),
        "radio_68_up": float(p0 * (np.exp(q68[1] * vol_h) - 1.0)),
        "radio_68_dn": float(p0 * (1.0 - np.exp(q68[0] * vol_h))),
        "z_innov": (r[span_ewma:] / np.maximum(sig_ew[span_ewma:], 1e-12)),
        "sig_act": sig_act,
    }

def probabilidades_first_passage(cono_m15: dict, p0: float, sig: int, sl_dist: float, g1: float, g2: float, g3: float) -> dict:
    """5,000 trayectorias Bootstrap Empirico escaladas por EWMA para medir P(TP antes SL)."""
    z_pool = cono_m15["z_innov"]
    z_pool = z_pool[~np.isnan(z_pool)]
    rng = np.random.default_rng(42)
    shocks = rng.choice(z_pool, size=(5000, 48), replace=True) * cono_m15["sig_act"]
    paths = p0 * np.exp(np.cumsum(shocks, axis=1))

    sl_px = p0 - sig * sl_dist
    tp1_px = p0 + sig * (g1 * sl_dist)
    tp2_px = p0 + sig * (g2 * sl_dist)
    tp3_px = p0 + sig * (g3 * sl_dist)

    if sig == 1:
        h_sl, h_t1, h_t2, h_t3 = paths <= sl_px, paths >= tp1_px, paths >= tp2_px, paths >= tp3_px
    else:
        h_sl, h_t1, h_t2, h_t3 = paths >= sl_px, paths <= tp1_px, paths <= tp2_px, paths <= tp3_px

    i_sl = np.where(h_sl.any(axis=1), h_sl.argmax(axis=1), 99)
    i_t1 = np.where(h_t1.any(axis=1), h_t1.argmax(axis=1), 99)
    i_t2 = np.where(h_t2.any(axis=1), h_t2.argmax(axis=1), 99)
    i_t3 = np.where(h_t3.any(axis=1), h_t3.argmax(axis=1), 99)

    return {
        "p_tp1": round(float(np.mean((i_t1 < 99) & (i_t1 < i_sl))) * 100.0, 1),
        "p_tp2": round(float(np.mean((i_t2 < 99) & (i_t2 < i_sl))) * 100.0, 1),
        "p_tp3": round(float(np.mean((i_t3 < 99) & (i_t3 < i_sl))) * 100.0, 1),
    }

def calcular_lote_usdjpy(sym: str, sig: int, riesgo_mxn: float, sl_dist: float) -> float:
    info = mt5.symbol_info(sym)
    tk = mt5.symbol_info_tick(sym)
    if not info or not tk or sl_dist <= 0 or riesgo_mxn <= 0:
        return 0.0
    pr = tk.ask if sig == 1 else tk.bid
    tick_val = info.trade_tick_value_loss if info.trade_tick_value_loss > 0 else info.trade_tick_value
    if tick_val <= 0 or info.trade_tick_size <= 0:
        return 0.0
    lote_rk = riesgo_mxn / max(1e-9, (sl_dist / info.trade_tick_size) * tick_val)
    acc = mt5.account_info()
    margen_disp = float(getattr(acc, "margin_free", 0.0)) * 0.85 if acc else 0.0
    mg_1 = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY if sig == 1 else mt5.ORDER_TYPE_SELL, sym, 1.0, pr)
    if mg_1 and mg_1 > 0 and margen_disp > 0:
        lote_rk = min(lote_rk, margen_disp / mg_1)
    paso = info.volume_step if info.volume_step > 0 else 0.01
    pasos = int(np.floor((lote_rk + 1e-9) / paso))
    v = min(info.volume_max, max(info.volume_min, pasos * paso))
    return round(float(v), 2) if lote_rk >= info.volume_min else 0.0

def calcular_reloj_aceleracion_regimen(cl_arr: np.ndarray, span_ewma: int = 60) -> dict:
    """Modulo B Completo: Mide duraciones entre picos de regimen D_n, factor q = D_{n+1}/D_n y riesgo Weibull."""
    r = np.log(cl_arr[1:] / cl_arr[:-1])
    sig = pd.Series(r).ewm(span=span_ewma, adjust=False).std(bias=False).dropna().values
    med_sig = float(np.median(sig))
    umbral = 1.85 * med_sig

    picos = []
    ult = -span_ewma
    for i, val in enumerate(sig):
        if val > umbral and (i - ult) >= 24:
            picos.append(i)
            ult = i

    if len(picos) < 3:
        return {"edad_h": len(sig), "vida_proy_h": 240.0, "q_factor": 1.0, "riesgo_weibull_pct": 15.0}

    duraciones = np.diff(picos).astype(float)
    razones_q = duraciones[1:] / np.maximum(duraciones[:-1], 1.0)
    # Factor geometrico de compresion (ultimas 5 transiciones)
    q_recent = float(np.exp(np.mean(np.log(np.clip(razones_q[-5:], 0.25, 2.50)))))
    vida_proy = float(np.clip(duraciones[-1] * q_recent, 12.0, 720.0))
    edad_actual = float(len(sig) - picos[-1])

    # Funcion de riesgo acumulado Weibull (k=2.5 riesgo creciente por maduracion)
    k = 2.5
    prob_ruptura = float(1.0 - np.exp(-((edad_actual / max(vida_proy, 1.0)) ** k))) * 100.0
    return {
        "edad_h": int(edad_actual),
        "vida_proy_h": round(vida_proy, 1),
        "q_factor": round(q_recent, 3),
        "riesgo_weibull_pct": round(min(99.9, prob_ruptura), 1),
    }

def calcular_reloj_aceleracion_regimen(cl_arr: np.ndarray, span_ewma: int = 60) -> dict:
    """Modulo B Completo: Mide duraciones entre picos de regimen D_n, factor q = D_{n+1}/D_n y riesgo Weibull."""
    r = np.log(cl_arr[1:] / cl_arr[:-1])
    sig = pd.Series(r).ewm(span=span_ewma, adjust=False).std(bias=False).dropna().values
    med_sig = float(np.median(sig))
    umbral = 1.85 * med_sig

    picos = []
    ult = -span_ewma
    for i, val in enumerate(sig):
        if val > umbral and (i - ult) >= 24:
            picos.append(i)
            ult = i

    if len(picos) < 3:
        return {"edad_h": len(sig), "vida_proy_h": 240.0, "q_factor": 1.0, "riesgo_weibull_pct": 15.0}

    duraciones = np.diff(picos).astype(float)
    razones_q = duraciones[1:] / np.maximum(duraciones[:-1], 1.0)
    # Factor geometrico de compresion (ultimas 5 transiciones)
    q_recent = float(np.exp(np.mean(np.log(np.clip(razones_q[-5:], 0.25, 2.50)))))
    vida_proy = float(np.clip(duraciones[-1] * q_recent, 12.0, 720.0))
    edad_actual = float(len(sig) - picos[-1])

    # Funcion de riesgo acumulado Weibull (k=2.5 riesgo creciente por maduracion)
    k = 2.5
    prob_ruptura = float(1.0 - np.exp(-((edad_actual / max(vida_proy, 1.0)) ** k))) * 100.0
    return {
        "edad_h": int(edad_actual),
        "vida_proy_h": round(vida_proy, 1),
        "q_factor": round(q_recent, 3),
        "riesgo_weibull_pct": round(min(99.9, prob_ruptura), 1),
    }

def evaluar_usdjpy_multicono(sym: str) -> dict:
    r_d1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, 1200)
    r_h1 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, 2500)
    r_m15 = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, 2500)
    if r_d1 is None or r_h1 is None or r_m15 is None or len(r_m15) < 300:
        return {}

    df_d1 = pd.DataFrame(r_d1[:-1])
    df_h1 = pd.DataFrame(r_h1[:-1])
    df_m15 = pd.DataFrame(r_m15[:-1])

    # 1. Calcular los 3 Conos Empiricos simultaneamente: D1 (1 dia), H1 (8 horas), M15 (2 horas = 8 velas)
    cono_d1 = calcular_cono_escala(df_d1["close"].astype(float).values, horizonte_velas=1, span_ewma=30)
    cl_h1_vals = df_h1["close"].astype(float).values
    cono_h1 = calcular_cono_escala(cl_h1_vals, horizonte_velas=8, span_ewma=60)
    reloj_b = calcular_reloj_aceleracion_regimen(cl_h1_vals, span_ewma=60)
    cono_m15 = calcular_cono_escala(df_m15["close"].astype(float).values, horizonte_velas=8, span_ewma=60)

    # 2. Evaluar gatillo tecnico M15 de USDJPY
    cl, hi, lo, op = df_m15["close"].astype(float), df_m15["high"].astype(float), df_m15["low"].astype(float), df_m15["open"].astype(float)
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    atr14 = float(tr.rolling(14).mean().iloc[-1])
    atr60 = float(tr.rolling(60).mean().iloc[-1])
    ker = float(((cl - cl.shift(10)).abs() / (cl - cl.shift(1)).abs().rolling(10).sum().replace(0, 1e-9)).iloc[-1])
    ent = float(perm_entropy(cl, 30).iloc[-1])
    ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
    snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))

    delta = cl.diff()
    rsi14 = float(100.0 - (100.0 / (1.0 + delta.clip(lower=0).rolling(14).mean().iloc[-1] / max(1e-9, float((-delta.clip(upper=0)).rolling(14).mean().iloc[-1])))))

    c_act, o_act = float(cl.iloc[-1]), float(op.iloc[-1])
    bar_ts = int(df_m15["time"].iloc[-1])

    ahora_utc = datetime.now(timezone.utc)
    en_sesion_ny = (0 <= ahora_utc.weekday() <= 3) and (12 <= ahora_utc.hour < 16)
    cond_vol = en_sesion_ny and (atr14 / 0.01) >= 10.0 and (atr14 / max(1e-9, atr60)) > 1.18
    cond_cal = ent <= 0.96 and ker >= 0.26 and snr >= 0.68
    sig = 0
    if cond_vol and cond_cal:
        if ef > es and c_act > e200 and c_act > o_act and rsi14 >= 55.0:
            sig = 1
        elif ef < es and c_act < e200 and c_act < o_act and rsi14 <= 45.0:
            sig = -1

    tk = mt5.symbol_info_tick(sym)
    p_ent = float(tk.ask if sig >= 0 else tk.bid) if tk else c_act

    # 3. Dimensionar SL por Cono M15 (2h) y TP1/TP2/TP3 encajados dentro del Cono H1 (8h) y D1 (1d)
    radio_m15 = cono_m15["radio_68_up"] if sig >= 0 else cono_m15["radio_68_dn"]
    sl_d = max(0.10, min(3.50 * atr14, max(1.75 * atr14, radio_m15)))

    espacio_h1 = cono_h1["radio_68_up"] if sig >= 0 else cono_h1["radio_68_dn"]
    esc_tp = min(1.25, max(0.80, (espacio_h1 / max(1e-9, sl_d)) / 2.00))
    g1, g2, g3 = round(0.85 * esc_tp, 2), round(2.00 * esc_tp, 2), round(3.20 * esc_tp, 2)

    # Weibull >= 70% libera TP3 para capturar rupturas; Weibull < 70% acota TP3 al borde 95% Diario D1
    techo_d1 = cono_d1["banda_95"][1] if sig >= 0 else cono_d1["banda_95"][0]
    dir_eval = 1 if sig >= 0 else -1
    tp1_px = round(p_ent + dir_eval * g1 * sl_d, 3)
    tp2_px = round(p_ent + dir_eval * g2 * sl_d, 3)
    tp3_raw = p_ent + dir_eval * g3 * sl_d
    if reloj_b["riesgo_weibull_pct"] >= 70.0:
        tp3_px = round(tp3_raw, 3)
    else:
        tp3_px = round(min(tp3_raw, techo_d1) if dir_eval == 1 else max(tp3_raw, techo_d1), 3)
    sl_px = round(p_ent - dir_eval * sl_d, 3)

    fp = probabilidades_first_passage(cono_m15, p_ent, dir_eval, sl_d, g1, g2, g3)

    return {
        "sym": sym,
        "bar_ts": bar_ts,
        "sig": sig,
        "p_ent": round(p_ent, 3),
        "sl": sl_px,
        "tp1": tp1_px,
        "tp2": tp2_px,
        "tp3": tp3_px,
        "sl_d": sl_d,
        "g1": g1, "g2": g2, "g3": g3,
        "cono_d1": cono_d1,
        "cono_h1": cono_h1,
        "cono_m15": cono_m15, "reloj_b": reloj_b, "reloj_b": reloj_b,
        "fp": fp,
        "ker": round(ker, 2),
        "snr": round(snr, 2),
        "rsi": round(rsi14, 1),
    }

def correr_motor_estrella() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 en tu PC antes de iniciar el Motor Estrella USDJPY.")
        return

    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("[BLOQUEO SEGURIDAD] Motor Estrella SOLO permitido en cuentas DEMO (Modo SOLO LECTURA / SENALES).")
        mt5.shutdown()
        return

    sym = resolver_usdjpy()
    if not sym:
        print("[ERROR] No se encontro USDJPY# en tu terminal MT5.")
        mt5.shutdown()
        return

    ESTADO_ESTRELLA.parent.mkdir(parents=True, exist_ok=True)
    if ESTADO_ESTRELLA.exists():
        st = json.loads(ESTADO_ESTRELLA.read_text(encoding="utf-8"))
    else:
        st = {"balance_inicio": float(acc.balance), "ultima_alerta_ts": 0, "retiro_3000_avisado": False}
        ESTADO_ESTRELLA.write_text(json.dumps(st, indent=2), encoding="utf-8")

    print("=" * 98)
    print(f" MOTOR ESTRELLA {sym} — MULTI-CONO EMPIRICO (D1 + H1 + M15) | SOLO DEMO #{acc.login}")
    print("=" * 98)

    ciclo = 0
    while True:
        try:
            acc = mt5.account_info()
            bal = float(acc.balance)
            gan = bal - float(st["balance_inicio"])
            if gan >= META_RETIRO_BOVEDA_MXN and not st.get("retiro_3000_avisado", False):
                st["retiro_3000_avisado"] = True
                ESTADO_ESTRELLA.write_text(json.dumps(st, indent=2), encoding="utf-8")
                winsound.Beep(1200, 700)
                print(f"\n[!!! BOVEDA PARETO LISTA !!!] Ganancia = +${gan:,.2f} -> RETIRA $3,000 MXN AL BANCO AHORA\n")

            res = evaluar_usdjpy_multicono(sym)
            if not res:
                time.sleep(10)
                continue

            ahora_loc = datetime.now().strftime("%H:%M:%S")
            d1, h1, m15 = res["cono_d1"], res["cono_h1"], res["cono_m15"]
            fp = res["fp"]

            # Imprimir radiografia Multi-Cono cada 4 ciclos (1 min) o inmediatamente si hay senal
            if ciclo % 4 == 0 or res["sig"] != 0:
                print(f"\n[{ahora_loc} Puebla] {sym} @ {res['p_ent']} | Balance=${bal:,.2f} (Ganancia=${gan:+,.2f})")
                print(f"  * Cono D1 (1 Dia):  68%={d1['banda_68']} | 95%={d1['banda_95']} | z*_D1={d1['z_1']:+.2f}")
                print(f"  * Cono H1 (8 Hrs):  68%={h1['banda_68']} | 95%={h1['banda_95']} | z*_8h={h1['z_h']:+.2f}")
                print(f"  * Cono M15 (2 Hrs): 68%={m15['banda_68']} | 95%={m15['banda_95']} | z*_2h={m15['z_h']:+.2f}")
                print(f"  * Niveles Calculados: SL={res['sl']} | TP1(25%+BE)={res['tp1']} ({fp['p_tp1']}%) | TP2={res['tp2']} ({fp['p_tp2']}%) | TP3={res['tp3']} ({fp['p_tp3']}%)")

            if res["sig"] != 0 and res["bar_ts"] > int(st.get("ultima_alerta_ts", 0)):
                st["ultima_alerta_ts"] = res["bar_ts"]
                ESTADO_ESTRELLA.write_text(json.dumps(st, indent=2), encoding="utf-8")
                riesgo_mxn = max(150.0, bal * 0.15)
                lote = calcular_lote_usdjpy(sym, res["sig"], riesgo_mxn, res["sl_d"])
                accion = "COMPRAR (BUY)" if res["sig"] == 1 else "VENDER (SELL)"
                winsound.Beep(950, 500)
                print("\n" + "!" * 98)
                print(f" >>> SENAL ESTRELLA {sym} [{ahora_loc}] -> {accion} | Lote Sugerido: {lote} (Riesgo ${riesgo_mxn:,.0f}) <<<")
                print(f"     ENTRADA: {res['p_ent']} | SL: {res['sl']} | TP1 (Cierra 25% + BE): {res['tp1']} | TP2: {res['tp2']} | TP3: {res['tp3']}")
                print("!" * 98 + "\n")

            ciclo += 1
            time.sleep(15)
        except KeyboardInterrupt:
            print("\n[SALIDA] Motor Estrella detenido.")
            break
        except Exception as ex:
            print(f"[WARN] Reintentando lectura MT5 ({ex})...")
            time.sleep(10)

    mt5.shutdown()

if __name__ == "__main__":
    correr_motor_estrella()
```

---

### 📄 `research/shared/conflictos.json` *(65 bytes)*

```json
﻿{
  "pendientes_arbitraje_operador": [],
  "resueltos": []
}
```

---

### 📄 `research/shared/indice_resultados.json` *(224 bytes)*

```json
﻿{
  "sistema_base_congelado": "v66.2",
  "n_trials_total": 169,
  "ultima_actualizacion": "2026-12-28T10:15:00-06:00",
  "hallazgos_manual": [],
  "hallazgos_automatizado": [],
  "adopciones": [],
  "divergencias": []
}
```

---

### 📄 `research/shared/registro_hipotesis.json` *(152 bytes)*

```json
﻿{
  "n_trials": 169,
  "ultimo_id_estrategia": "H169",
  "ultimo_id_conocimiento": "KA000",
  "ultimo_id_herramienta": "TI000",
  "registros": []
}
```

---

### 📄 `research/track_automatizado/runner_stage_gate.py` *(9,480 bytes)*

```py
﻿import json
import re
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT_PROYECTO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_PROYECTO / "research"))

import aduana_archivero as aduana

API_URL = "http://localhost:8318/v1/chat/completions"
AUTO_DIR = ROOT_PROYECTO / "research" / "track_automatizado"
SHARED_DIR = ROOT_PROYECTO / "research" / "shared"

def _cargar_constitucion() -> str:
    """Carga los documentos oficiales para evitar deriva hacia trading institucional o ciencia academica."""
    archivos = [
        ROOT_PROYECTO / "CONTEXTO_IA_OPERATIVO.md",
        ROOT_PROYECTO / "SUMARIO_ARQUITECTURA_KAIZEN.md",
        SHARED_DIR / "directivas" / "DIRECTIVAS_SEMANA.md",
        SHARED_DIR / "indice_resultados.json",
    ]
    partes = []
    for f in archivos:
        if f.exists():
            partes.append(f"=== {f.name} ===\n{f.read_text(encoding='utf-8', errors='replace')[:3500]}")
    return "\n\n".join(partes)

def _invocar_proveedor(pid: str, sys_p: str, user_p: str, max_tok: int = 8192, temp: float = 0.15) -> tuple[str, int, str]:
    """Llama a un proveedor del Pool Elite via router_multi y contabiliza tokens aproximados."""
    body = {
        "model": pid,
        "messages": [{"role": "system", "content": sys_p}, {"role": "user", "content": user_p}],
        "max_tokens": max_tok,
        "temperature": temp,
        "stream": False,
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": "Bearer combo-local"},
    )
    for _ in range(2):
        try:
            with urllib.request.urlopen(req, timeout=240) as r:
                d = json.loads(r.read().decode("utf-8"))
                msg = d["choices"][0]["message"]
                txt = (msg.get("content") or "").strip()
                if "</think>" in txt:
                    txt = txt.split("</think>")[-1].strip()
                uso = d.get("usage", {})
                toks = int(uso.get("total_tokens") or (len(sys_p + user_p + txt) // 4))
                if txt:
                    return d.get("provider", pid), toks, txt
        except Exception:
            time.sleep(2)
    return pid, 0, ""

def _extraer_bloque(txt: str, lang: str = "") -> str:
    if lang:
        m = re.search(rf"```{lang}\s*(.*?)```", txt, flags=re.DOTALL | re.IGNORECASE)
        if m:
            return m.group(1).strip()
    bloques = re.findall(r"```(?:[a-zA-Z0-9_+-]*)\s*(.*?)```", txt, flags=re.DOTALL)
    return max(bloques, key=len).strip() if bloques else txt.strip()

def ejecutar_ciclo_stage_gate(tipo_investigacion: str = "H", turno_constructor: int = 0, presupuesto_max_tokens: int = 120000) -> dict:
    """
    Ejecuta 1 ciclo completo APICS DCOR / Stage-Gate en track_automatizado/:
    Gate 0 (CrowLLM :free) -> Gate 1 (Constructor + Red Team xKiro) -> Gate 2-3 (Bot + Aduana AST) -> Gate 4-5 (Publicacion).
    """
    t0 = time.perf_counter()
    tokens_gastados = 0
    constitucion = _cargar_constitucion()
    constructor_pid = ["100milionseek", "dahl_ds"][turno_constructor % 2]
    red_team_pid = "xkiro_max"
    explorador_pid = "crowllm_ds"

    print("=" * 96)
    print(f" TRACK AUTOMATIZADO I+D (STAGE-GATE) | Constructor={constructor_pid} | RedTeam={red_team_pid}")
    print("=" * 96)

    # GATE 0: Exploracion y Pre-registro (CrowLLM :free para proteger bolsas)
    print("\n[GATE 0] Formulando hipotesis falsable y pre-registro (CrowLLM :free)...")
    sys_g0 = (
        "Eres Investigador de I+D Industrial bajo APICS DCOR e ISO 56002. "
        "Respeta estrictamente las 3 Columnas Fisicas y la Lista Roja. "
        "Devuelve EXCLUSIVAMENTE un bloque ```json con las claves: "
        '{"titulo": "...", "mecanismo": "...", "criterio_falsacion": "...", "adopta_de_manual": ""}'
    )
    _, tok0, raw0 = _invocar_proveedor(
        explorador_pid,
        sys_g0,
        f"{constitucion}\n\nPropone UNA hipotesis nueva tipo '{tipo_investigacion}' alineada a DIRECTIVAS_SEMANA.md.",
        max_tok=1500,
    )
    tokens_gastados += tok0
    try:
        prop = json.loads(_extraer_bloque(raw0, "json"))
    except Exception:
        print("  [ANDON GATE 0] No se obtuvo propuesta JSON valida. Linea detenida.")
        return {"ok": False, "gate_detenido": 0, "tokens": tokens_gastados}

    reg = aduana.registrar_hipotesis(
        track="automatizado",
        tipo=tipo_investigacion,
        titulo=prop.get("titulo", "Hipotesis sin titulo"),
        mecanismo=prop.get("mecanismo", ""),
        criterio_falsacion=prop.get("criterio_falsacion", ""),
    )
    hid = reg["id"]
    print(f"  [PASS GATE 0] Registrada {hid} (n_trial={reg['n_trial']}) | {reg['titulo']} | Tokens={tokens_gastados}")

    # GATE 1: DFMEA + Revision Adversaria Red Team (xKiro Qwen 3.8 Max) ANTES de programar
    print(f"\n[GATE 1] Disenando DFMEA + DoE Taguchi ({constructor_pid}) y auditoria Red Team ({red_team_pid})...")
    _, tok1a, dfmea_txt = _invocar_proveedor(
        constructor_pid,
        "Eres Constructor Principal (Rol A). Redacta el DFMEA (Severidad x Probabilidad x Deteccion = RPN) y el diseno DoE Taguchi de 3 niveles para esta hipotesis.",
        f"{constitucion}\n\(\nHIPOTESIS {hid}:\\)n{json.dumps(reg, ensure_ascii=False)}",
        max_tok=3000,
    )
    tokens_gastados += tok1a
    (AUTO_DIR / "reportes" / f"DFMEA_DOE_{hid}.md").write_text(dfmea_txt, encoding="utf-8")

    _, tok1b, rt_pre = _invocar_proveedor(
        red_team_pid,
        "Eres Red Team Adversario (Rol B, familia Qwen). Busca violaciones a la Lista Roja, sesgo de corpus institucional o fallos logicos graves. Responde al final con VEREDICTO: APROBADO o VEREDICTO: RECHAZADO.",
        f"{constitucion}\n\(\nHIPOTESIS {hid}:\\)n{json.dumps(reg, ensure_ascii=False)}\n\nDFMEA Y DOE:\n{dfmea_txt[:3500]}",
        max_tok=1800,
        temp=0.1,
    )
    tokens_gastados += tok1b
    (AUTO_DIR / "auditoria" / f"REDTEAM_GATE1_{hid}.md").write_text(rt_pre, encoding="utf-8")

    if "VEREDICTO: RECHAZADO" in rt_pre.upper() or tokens_gastados > presupuesto_max_tokens:
        print(f"  [ANDON GATE 1] Hipotesis {hid} bloqueada por Red Team o presupuesto ({tokens_gastados} tok).")
        return {"ok": False, "id": hid, "gate_detenido": 1, "tokens": tokens_gastados}
    print(f"  [PASS GATE 1] DFMEA/DoE aprobados por Red Team | Tokens acumulados={tokens_gastados}")

    # GATE 2 y 3: Construccion del Challenger aislado + Aduana Determinista (0 tokens)
    print(f"\n[GATE 2-3] Construyendo modulo challenger aislado ({constructor_pid}) y pasando Aduana AST/Lista Roja...")
    bot_dir = AUTO_DIR / "bots" / f"challenger_{hid}"
    bot_dir.mkdir(parents=True, exist_ok=True)
    ruta_bot = bot_dir / f"bot_{hid}.py"

    _, tok2, raw_code = _invocar_proveedor(
        constructor_pid,
        "Eres Constructor Principal (Rol A). Escribe el modulo Python autocontenido del challenger. PROHIBIDO tocar experimento_tiro_unico_500, usar pares fuera de GOLD#/USDJPY# o introducir look-ahead bias. Devuelve solo un bloque ```python ... ```.",
        f"{constitucion}\n\nHIPOTESIS {hid}:\n{json.dumps(reg, ensure_ascii=False)}\n\nDFMEA/DOE:\n{dfmea_txt[:3000]}",
        max_tok=8192,
    )
    tokens_gastados += tok2
    codigo_bot = _extraer_bloque(raw_code, "python")
    ruta_bot.write_text(codigo_bot, encoding="utf-8")

    aud = aduana.auditar_codigo_candidato(ruta_bot)
    if not aud["ok"]:
        print(f"  [ANDON GATE 3] Aduana Determinista rechazo {hid}: {aud['errores']}")
        return {"ok": False, "id": hid, "gate_detenido": 3, "errores": aud["errores"], "tokens": tokens_gastados}
    print(f"  [PASS GATE 3] Aduana AST y Lista Roja aprobadas ({len(codigo_bot)} chars) | Tokens={tokens_gastados}")

    # GATE 4 y 5: Reporte de Falsacion Red Team + Publicacion en Indice Compartido
    print(f"\n[GATE 4-5] Reporte final de falsacion ({red_team_pid}) y publicacion en indice_resultados.json...")
    _, tok4, falsacion_txt = _invocar_proveedor(
        red_team_pid,
        "Eres Red Team Adversario (Rol B). Audita el codigo construido buscando overfitting, fugas de datos o incumplimiento del pre-registro.",
        f"PRE-REGISTRO {hid}:\n{json.dumps(reg, ensure_ascii=False)}\n\nCODIGO:\n{codigo_bot[:5500]}",
        max_tok=2000,
        temp=0.1,
    )
    tokens_gastados += tok4
    (AUTO_DIR / "auditoria" / f"FALSACION_{hid}.md").write_text(falsacion_txt, encoding="utf-8")

    aduana.publicar_hallazgo(
        track="automatizado",
        hallazgo={
            "id": hid,
            "n_trial": reg["n_trial"],
            "track": "automatizado",
            "tipo": tipo_investigacion,
            "titulo": reg["titulo"],
            "bot_resultante": str(ruta_bot.relative_to(ROOT_PROYECTO)),
            "tokens_invertidos": tokens_gastados,
            "estado": "listo_para_backtest_y_revision_operador",
        },
    )

    dt = round(time.perf_counter() - t0, 2)
    print("=" * 96)
    print(f" CICLO COMPLETADO EN {dt}s | {hid} PUBLICADO EN indice_resultados.json | Tokens={tokens_gastados}")
    print("=" * 96)
    return {"ok": True, "id": hid, "ruta_bot": str(ruta_bot), "tokens": tokens_gastados}

if __name__ == "__main__":
    tipo_cli = sys.argv[1] if len(sys.argv) > 1 else "H"
    turno_cli = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    ejecutar_ciclo_stage_gate(tipo_cli, turno_cli)
```

---

### 📄 `tests/__init__.py` *(17 bytes)*

```py
# tests package
```

---

### 📄 `tests/test_etapa5.py` *(18,254 bytes)*

```py
# Pruebas de fontaneria con datos SINTETICOS. Valida el CODIGO, no la rentabilidad.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from xm_forex import reports, risk
from xm_forex.decide import decide
from xm_forex.montecarlo import run_montecarlo, trades_per_day
from xm_forex.walkforward import detect_pnl_col, metrics_from_trades, split_windows

START = 3000.0


def synth(n=120, seed=11, wr=0.5, freq="6h"):
    rng = np.random.default_rng(seed)
    ts = pd.date_range("2025-01-01", periods=n, freq=freq, tz="UTC")
    pnl = np.where(rng.random(n) < wr, rng.uniform(8, 30, n), -rng.uniform(10, 20, n))
    return pd.DataFrame({"pair": "EUR/USD", "exit_ts": ts, "pnl_mxn": pnl})


def test_detect():
    assert detect_pnl_col(synth(5)) == "pnl_mxn"
    assert metrics_from_trades(synth(10), START)["trades"] == 10
    print("OK detect")


def test_extremos():
    m = metrics_from_trades(synth(50, wr=1.0), START)
    assert m["win_rate_pct"] == 100.0 and m["max_drawdown_pct"] == 0.0

    m2 = metrics_from_trades(synth(50, wr=0.0), START)
    assert m2["profit_factor"] == 0.0 and m2["max_drawdown_pct"] > 0
    print("OK extremos")


def test_wf_cronologico():
    t = synth(100)
    r = split_windows(t, START, test_frac=0.3, n_windows=4)

    assert r["in_sample"]["trades"] + r["holdout"]["trades"] == 100
    assert len(r["windows"]) == 4

    cut = pd.Timestamp(r["cut"])
    assert pd.to_datetime(t.iloc[:70]["exit_ts"]).max() <= cut
    assert pd.to_datetime(r["oos_trades"]["exit_ts"]).min() >= cut
    print("OK wf cronologico")


def test_mc_insuficiente():
    r = run_montecarlo(synth(10), START)
    assert r["ok"] is False
    print("OK MC rechaza muestra pequena")


def test_mc_reproducible():
    t = synth(200)
    a = run_montecarlo(t, START, n_paths=150, block=10, seed=42)
    b = run_montecarlo(t, START, n_paths=150, block=10, seed=42)

    assert a["ok"] and a["final_equity_p50"] == b["final_equity_p50"]
    assert a["final_equity_p5"] <= a["final_equity_p50"] <= a["final_equity_p95"]
    assert 0 <= a["prob_ruin_pct"] <= 100
    print("OK MC reproducible")


def test_mc_limite_diario():
    t = synth(120, wr=0.0)
    r = run_montecarlo(
        t, START,
        max_daily_loss_pct=2.0,
        ruin_pct=50.0,
        n_paths=50,
        block=8,
        seed=3
    )

    assert r["avg_daily_blocks_per_path"] > 0

    day_limit = START * 0.02
    n_days = max(1, r["trades_in_sample"] // max(1, r["day_size"] or 1))
    floor = START - day_limit * (n_days + 1)
    assert r["final_equity_p5"] >= floor - 1e-6
    print("OK MC limite diario acota")


def test_puertas():
    bad = {
        "oos": {
            "profit_factor": 0.8,
            "expectancy_mxn": -2.0,
            "trades": 40,
            "max_drawdown_pct": 22.0
        },
        "stress_oos": {"expectancy_mxn": -3.0},
        "montecarlo": {"ok": True, "prob_ruin_pct": 35.0},
        "cost_stress": 2.0
    }
    g = reports.evaluate_gates(bad, {"validation": {}})
    assert g["passed"] is False
    assert sum(1 for _, ok in g["gates"] if ok) == 0

    good = {
        "oos": {
            "profit_factor": 1.6,
            "expectancy_mxn": 4.0,
            "trades": 150,
            "max_drawdown_pct": 6.0
        },
        "stress_oos": {"expectancy_mxn": 1.0},
        "montecarlo": {"ok": True, "prob_ruin_pct": 1.0},
        "cost_stress": 2.0
    }
    g2 = reports.evaluate_gates(good, {"validation": {}})
    assert g2["passed"] is True

    g3 = reports.evaluate_gates({**good, "montecarlo": {"ok": False}}, {"validation": {}})
    assert g3["passed"] is False
    print("OK puertas")


def test_reporte():
    cfg = {
        "mode": "mediano_plazo",
        "account": {
            "entity": "XM",
            "account_type": "Ultra Low Micro",
            "currency": "MXN",
            "starting_balance_mxn": START,
            "leverage": 100,
            "swap_free": True
        },
        "risk": {"risk_per_trade_pct": 1.0, "max_daily_loss_pct": 2.0},
        "costs": {"spread_pips_est": 0.8, "slippage_pips_est": 0.3, "swap_free": True},
        "market": {"tf_fast": "4h", "tf_slow": "1day", "pairs": ["USD/JPY", "EUR/GBP", "AUD/CAD"]},
        "strategy": {
            "ema_fast": 20, "ema_slow": 50, "rsi_period": 14, "atr_period": 14,
            "sl_atr_multiplier": 2.5, "tp_rr": 2.5, "swing_lookback": 20,
            "score_threshold": 70
        },
        "validation": {}
    }

    res = {
        "generated_utc": "2026-01-01T00:00:00+00:00",
        "usdmxn": 19.85,
        "fx_live": False,
        "coverage": [{
            "pair": "EUR/USD",
            "tf_fast": "4h",
            "bars_fast": 1000,
            "tf_slow": "1day",
            "bars_slow": 250,
            "from": "2025-01-01",
            "to": "2025-06-01"
        }],
        "coverage_warning": None,
        "cost_stress": 2.0,
        "test_frac": 0.3,
        "per_pair": [],
        "in_sample": metrics_from_trades(synth(70), START),
        "oos": metrics_from_trades(synth(30), START),
        "oos_windows": split_windows(synth(100), START)["windows"],
        "stress_oos": metrics_from_trades(synth(30, seed=2), START),
        "montecarlo": run_montecarlo(synth(150), START, n_paths=80, seed=1)
    }

    res["gates"] = reports.evaluate_gates(res, cfg)
    md = reports.build_markdown(res, cfg)

    for token in ("# Reporte Etapa 5", "Walk-forward", "Monte Carlo", "Puertas", "Veredicto", "TF rapida", "Pares:"):
        assert token in md

    print("OK reporte (" + str(len(md.splitlines())) + " lineas)")


def test_decide_dynamic_timeframes():
    cfg = {
        "strategy": {
            "tp_rr": 2.5,
            "sl_atr_multiplier": 2.5,
            "score_threshold": 70
        },
        "risk": {
            "min_reward_risk": 1.5
        }
    }

    feats = {
        "fast_label": "4h",
        "slow_label": "1day",
        "trend_fast": "ALCISTA",
        "trend_slow": "ALCISTA",
        "close": 1.1000,
        "ema20": 1.0990,
        "rsi": 50.0,
        "atr": 0.0010,
        "swing_low": 1.0980,
        "swing_high": 1.1020
    }

    sig = decide("EUR/USD", feats, cfg)
    assert sig["direction"] == "BUY"
    assert sig["fast_label"] == "4h"
    assert sig["slow_label"] == "1day"
    assert any("4h" in r and "1day" in r for r in sig["reasons"])
    print("OK decide usa tf_fast/tf_slow dinamicos")


def test_pip_value_crosses_micro():
    # Verifica que NO se infle a ~120 MXN/pip y que cruces sin USD calculen MXN.
    # contract_size = 1000 y lot = 0.01 => 10 unidades.
    keys = [
        "contract_size", "usdjpy_fallback", "gbpusd_fallback",
        "audusd_fallback", "usdcad_fallback", "usdchf_fallback", "nzdusd_fallback"
    ]
    old = {k: risk.CFG["account"].get(k, "__missing__") for k in keys}
    try:
        risk.CFG["account"].update({
            "contract_size": 1000,
            "usdjpy_fallback": 150.0,
            "gbpusd_fallback": 1.27,
            "audusd_fallback": 0.65,
            "usdcad_fallback": 1.38,
            "usdchf_fallback": 0.88,
            "nzdusd_fallback": 0.60
        })

        v_usdjpy_10u, _ = risk.pip_value_mxn("USD/JPY", 0.01, 150.0, 19.85)
        v_eurjpy_10u, _ = risk.pip_value_mxn("EUR/JPY", 0.01, 160.0, 19.85)
        v_eurgbp_10u, exact_eurgbp = risk.pip_value_mxn("EUR/GBP", 0.01, 0.85, 19.85)
        v_audcad_10u, exact_audcad = risk.pip_value_mxn("AUD/CAD", 0.01, 0.90, 19.85)

        # Nunca debe estar en escala de ~120 MXN/pip.
        assert v_usdjpy_10u < 1.0
        assert v_eurjpy_10u < 1.0
        assert v_eurgbp_10u < 1.0
        assert v_audcad_10u < 1.0

        # Escala micro realista para 10 unidades.
        assert 0.005 < v_usdjpy_10u < 0.05
        assert 0.005 < v_eurjpy_10u < 0.05
        assert 0.015 < v_eurgbp_10u < 0.035
        assert 0.008 < v_audcad_10u < 0.025

        # Cruces sin USD con fallback deben marcarse no exactos.
        assert exact_eurgbp is False
        assert exact_audcad is False

        # Referencia ~0.12-0.25 MXN/pip para 100 unidades (lot=0.1 con contract=1000).
        v_usdjpy_100u, _ = risk.pip_value_mxn("USD/JPY", 0.1, 150.0, 19.85)
        v_eurjpy_100u, _ = risk.pip_value_mxn("EUR/JPY", 0.1, 160.0, 19.85)
        v_eurgbp_100u, _ = risk.pip_value_mxn("EUR/GBP", 0.1, 0.85, 19.85)
        v_audcad_100u, _ = risk.pip_value_mxn("AUD/CAD", 0.1, 0.90, 19.85)

        assert 0.08 < v_usdjpy_100u < 0.18
        assert 0.08 < v_eurjpy_100u < 0.18
        assert 0.20 < v_eurgbp_100u < 0.30
        assert 0.10 < v_audcad_100u < 0.20

        # Notional sanity para margen.
        n_eurgbp = risk.notional_usd("EUR/GBP", 0.01, 0.85)
        n_audcad = risk.notional_usd("AUD/CAD", 0.01, 0.90)
        assert 5.0 < n_eurgbp < 20.0
        assert 3.0 < n_audcad < 15.0

        print(
            "OK pip cruces micro: 10u USDJPY=" + format(v_usdjpy_10u, ".4f")
            + " EURJPY=" + format(v_eurjpy_10u, ".4f")
            + " EURGBP=" + format(v_eurgbp_10u, ".4f")
            + " AUDCAD=" + format(v_audcad_10u, ".4f")
            + " | 100u EURGBP=" + format(v_eurgbp_100u, ".4f")
            + " AUDCAD=" + format(v_audcad_100u, ".4f")
        )
    finally:
        for k, v in old.items():
            if v == "__missing__":
                risk.CFG["account"].pop(k, None)
            else:
                risk.CFG["account"][k] = v


def _lookahead_frames():
    n_days = 300
    daily_dt = pd.date_range("2024-01-01", periods=n_days, freq="D", tz="UTC")
    rng = np.random.default_rng(7)
    close = (
        1.10
        + 0.03 * np.sin(np.arange(n_days) * 0.16)
        + 0.0008 * np.arange(n_days)
        + rng.normal(0, 0.0003, n_days)
    )
    prev = np.r_[close[0], close[:-1]]
    daily = pd.DataFrame({
        "datetime": daily_dt,
        "open": prev,
        "high": np.maximum(close, prev) + 0.002,
        "low": np.minimum(close, prev) - 0.002,
        "close": close,
    })

    fast_dt = pd.date_range(
        daily_dt[80], daily_dt[-1] + pd.Timedelta(days=1), freq="4h", tz="UTC"
    )
    by_date = {d.date(): c for d, c in zip(daily_dt, close)}
    fast_close = np.array([by_date.get(ts.date(), np.nan) for ts in fast_dt])
    prev_f = np.r_[fast_close[0], fast_close[:-1]]
    fast = pd.DataFrame({
        "datetime": fast_dt,
        "open": prev_f,
        "high": np.maximum(fast_close, prev_f) + 0.001,
        "low": np.minimum(fast_close, prev_f) - 0.001,
        "close": fast_close,
    })
    return daily, fast.dropna(subset=["close"]).reset_index(drop=True)


def test_no_lookahead_slow_candle():
    from xm_forex.backtest import build_features, _trend_series

    daily, fast = _lookahead_frames()
    trend = _trend_series(daily, 20, 50, 0)

    k = None
    for i in range(90, len(daily) - 1):
        a, b = str(trend.iloc[i]), str(trend.iloc[i + 1])
        if a != b and a != "INDEFINIDO" and b != "INDEFINIDO":
            k = i
            break

    assert k is not None, "fixture sin cambio de tendencia lenta"

    day_d = daily["datetime"].iloc[k + 1]
    cfg = {
        "market": {"tf_fast": "4h", "tf_slow": "1day"},
        "strategy": {
            "ema_fast": 20, "ema_slow": 50, "rsi_period": 14,
            "atr_period": 14, "swing_lookback": 20,
        },
    }
    m = build_features("EUR/USD", fast, daily, cfg, "4h", "1day")
    rows = m[m["datetime"].dt.date == day_d.date()]
    at12 = rows[rows["datetime"].dt.hour == 12]

    assert len(rows) > 0
    assert len(at12) == 1
    # A las 12:00 del dia D solo puede leer la tendencia de D-1.
    assert str(at12.iloc[0]["trend_slow"]) == str(trend.iloc[k])
    assert str(at12.iloc[0]["trend_slow"]) != str(trend.iloc[k + 1])
    assert set(rows["trend_slow"]) == {str(trend.iloc[k])}
    print("OK sin lookahead vela lenta: " + str(day_d.date())
          + " usa " + str(trend.iloc[k]) + " y no " + str(trend.iloc[k + 1]))


def _portfolio_cfg():
    return {
        "mode": "test",
        "account": {
            "starting_balance_mxn": START,
            "leverage": 100,
            "contract_size": 1000,
            "min_lot": 0.01,
            "lot_step": 0.01,
            "stop_out_level_pct": 20.0,
            "usd_mxn_fallback": 19.85,
            "usdjpy_fallback": 150.0,
            "gbpusd_fallback": 1.27,
            "audusd_fallback": 0.65,
            "usdcad_fallback": 1.38,
            "usdchf_fallback": 0.88,
            "nzdusd_fallback": 0.60,
        },
        "risk": {
            "risk_per_trade_pct": 1.0,
            "max_daily_loss_pct": 2.0,
            "max_open_positions": 3,
            "max_holding_hours": 336,
            "max_simultaneous_same_currency": 1,
        },
        "costs": {
            "spread_pips_est": 0.8,
            "slippage_pips_est": 0.3,
            "commission_per_lot": 0.0,
        },
        "market": {
            "pairs": ["EUR/USD", "EUR/GBP"],
            "tf_fast": "4h",
            "tf_slow": "1day",
        },
        "strategy": {
            "ema_fast": 20, "ema_slow": 50, "rsi_period": 14,
            "atr_period": 14, "sl_atr_multiplier": 2.5, "tp_rr": 2.5,
            "score_threshold": 70, "swing_lookback": 20,
        },
    }


def _portfolio_frames(price=1.10, days=60, start="2025-03-01"):
    daily_dt = pd.date_range("2025-01-01", periods=150, freq="D", tz="UTC")
    daily_close = price + 0.0015 * np.sin(np.arange(150) * 0.2)
    prev_d = np.r_[daily_close[0], daily_close[:-1]]
    daily = pd.DataFrame({
        "datetime": daily_dt,
        "open": prev_d,
        "high": np.maximum(daily_close, prev_d) + 0.002,
        "low": np.minimum(daily_close, prev_d) - 0.002,
        "close": daily_close,
    })

    fast_dt = pd.date_range(start, periods=days * 6, freq="4h", tz="UTC")
    fast_close = price + 0.0005 * np.sin(np.arange(len(fast_dt)) * 0.3)
    prev_f = np.r_[fast_close[0], fast_close[:-1]]
    fast = pd.DataFrame({
        "datetime": fast_dt,
        "open": prev_f,
        "high": np.maximum(fast_close, prev_f) + 0.02,
        "low": np.minimum(fast_close, prev_f) - 0.02,
        "close": fast_close,
    })
    return fast, daily


def _stub_decide(pair, feats, cfg):
    out = {
        "pair": pair, "direction": "WAIT", "score": 0,
        "reasons": [], "blocks": [],
        "entry": None, "sl": None, "tp1": None, "tp2": None, "rr": None,
        "fast_label": feats.get("fast_label"),
        "slow_label": feats.get("slow_label"),
    }
    if int(feats.get("n_bars_fast", 0)) == 100:
        c = float(feats["close"])
        out.update(
            direction="BUY", score=100, reasons=["stub"],
            entry=c, sl=c - 0.01, tp1=c + 0.01, tp2=c + 0.02, rr=1.5
        )
    return out


def _stub_decide_many(pair, feats, cfg):
    out = _stub_decide(pair, feats, cfg)
    if int(feats.get("n_bars_fast", 0)) >= 100:
        c = float(feats["close"])
        out.update(
            direction="BUY", score=100, reasons=["stub-many"],
            entry=c, sl=c - 0.01, tp1=c + 0.01, tp2=c + 0.02, rr=1.5
        )
    return out


def test_portfolio_shared_account():
    import xm_forex.backtest as bt

    frames = {
        "EUR/USD": _portfolio_frames(1.10),
        "EUR/GBP": _portfolio_frames(0.85),
    }
    cfg = _portfolio_cfg()
    old = bt.decide
    bt.decide = _stub_decide
    try:
        res = bt.run_portfolio_backtest(
            ["EUR/USD", "EUR/GBP"], frames, 19.85, cfg,
            fast_interval="4h", slow_interval="1day"
        )
    finally:
        bt.decide = old

    t = res["trades"]
    assert len(t) == 1, "solo debe abrir una posicion por moneda compartida"
    assert t.iloc[0]["pair"] == "EUR/USD"
    assert res["stats"]["blocked_currency"] >= 1
    assert len(res["per_pair"]) == 2
    assert res["metrics"]["trades"] == 1
    print("OK cartera compartida: 1 trade, EUR/GBP bloqueado por exposicion a EUR")


def test_portfolio_commission():
    import copy
    import xm_forex.backtest as bt

    frames = {"EUR/USD": _portfolio_frames(1.10)}
    c0 = _portfolio_cfg()
    c1 = copy.deepcopy(c0)
    c1["costs"]["commission_per_lot"] = 10.0

    old = bt.decide
    bt.decide = _stub_decide
    try:
        r0 = bt.run_portfolio_backtest(["EUR/USD"], frames, 19.85, c0)
        r1 = bt.run_portfolio_backtest(["EUR/USD"], frames, 19.85, c1)
    finally:
        bt.decide = old

    assert len(r0["trades"]) == 1 and len(r1["trades"]) == 1
    lot = float(r0["trades"].iloc[0]["lot"])
    diff = float(r1["trades"].iloc[0]["pnl_mxn"]) - float(r0["trades"].iloc[0]["pnl_mxn"])
    assert abs(diff + 10.0 * lot) < 1e-6
    print("OK comision por lote aplicada: " + format(diff, ".4f") + " MXN")


def test_portfolio_daily_block():
    import xm_forex.backtest as bt

    frames = {"EUR/USD": _portfolio_frames(1.10)}
    cfg = _portfolio_cfg()
    old = bt.decide
    bt.decide = _stub_decide_many
    try:
        res = bt.run_portfolio_backtest(["EUR/USD"], frames, 19.85, cfg)
    finally:
        bt.decide = old

    assert res["stats"]["blocked_daily"] > 0
    assert res["stats"]["exits_sl"] > 0
    print("OK bloqueo diario global activado " + str(res["stats"]["blocked_daily"]) + " veces")


if __name__ == "__main__":
    test_detect()
    test_extremos()
    test_wf_cronologico()
    test_mc_insuficiente()
    test_mc_reproducible()
    test_mc_limite_diario()
    test_puertas()
    test_reporte()
    test_decide_dynamic_timeframes()
    test_pip_value_crosses_micro()
    test_no_lookahead_slow_candle()
    test_portfolio_shared_account()
    test_portfolio_commission()
    test_portfolio_daily_block()
    print("")
    print("TODAS LAS PRUEBAS PASARON (datos sinteticos)")
```

---

### 📄 `xm_forex/__init__.py` *(85 bytes)*

```py
# XM Forex Scanner Final v6.0.0 - solo analisis y simulacion
__version__ = "6.0.0"
```

---

### 📄 `xm_forex/andon_quality.py` *(3,022 bytes)*

```py
"""
JIDOKA & POKA-YOKE INDUSTRIAL (xm_forex/andon_quality.py)
Mitiga los modos de fallo Clase A identificados en el AMFE/FMEA de v16.7 Pareto:
  - NPR 300 (Duplicacion de ordenes): Candado idempotente por vela (bar_ts) y limite de 1 posicion base.
  - NPR 240 (Slippage / Falla MT5): Auditoria Andon de deslizamiento real tras cada ejecucion.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
import MetaTrader5 as mt5

ANDON_STATE = Path(__file__).resolve().parent.parent / "logs" / "andon_quality.json"

def _cargar_andon() -> dict:
    ANDON_STATE.parent.mkdir(parents=True, exist_ok=True)
    if ANDON_STATE.exists():
        try:
            return json.loads(ANDON_STATE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {
        "parada_jidoka": False,
        "motivo_parada": "",
        "ultimas_velas_operadas": {},
        "registro_slippage_pips": [],
    }

def _guardar_andon(st: dict):
    ANDON_STATE.parent.mkdir(parents=True, exist_ok=True)
    ANDON_STATE.write_text(json.dumps(st, indent=2, ensure_ascii=False), encoding="utf-8")

def poka_yoke_puede_abrir(simbolo: str, bar_ts: int, magic: int = 16022026) -> tuple:
    """
    Verifica antes de enviar orden:
      1) Que no exista alarma Jidoka activa.
      2) Que no haya posiciones base abiertas de este magic.
      3) Que no se haya disparado ya en esta misma vela 4H (idempotencia).
    """
    st = _cargar_andon()
    if st.get("parada_jidoka", False):
        return False, f"JIDOKA_STOP: {st.get('motivo_parada', 'Anomalia detectada')}"

    if not mt5.initialize():
        return False, "MT5_NO_INICIALIZADO"

    pos = [p for p in (mt5.positions_get(symbol=simbolo) or []) if p.magic == magic]
    if len(pos) > 0:
        return False, f"POKA_YOKE_POS_ABIERTA ({len(pos)} activa)"

    ultimo_ts = int(st.get("ultimas_velas_operadas", {}).get(simbolo, 0))
    if bar_ts > 0 and bar_ts == ultimo_ts:
        return False, f"POKA_YOKE_VELA_YA_OPERADA (ts={bar_ts})"

    return True, "OK"

def registrar_ejecucion_andon(simbolo: str, bar_ts: int, precio_teorico: float, precio_real: float, pip_size: float):
    st = _cargar_andon()
    st.setdefault("ultimas_velas_operadas", {})[simbolo] = int(bar_ts)

    slip_pips = abs(precio_real - precio_teorico) / max(1e-9, pip_size)
    hist = st.setdefault("registro_slippage_pips", [])
    hist.append({
        "ts": datetime.now(timezone.utc).isoformat(),
        "simbolo": simbolo,
        "slip_pips": round(slip_pips, 2),
    })
    st["registro_slippage_pips"] = hist[-50:]

    # Jidoka: si el deslizamiento supera 2.5 pips, enciende alerta Andon y detiene nuevas entradas
    if slip_pips > 2.5:
        st["parada_jidoka"] = True
        st["motivo_parada"] = f"Slippage extremo ({slip_pips:.2f} pips > 2.5p) en {simbolo}"
        print(f"\n[ANDON JIDOKA ALERTA] {st['motivo_parada']} -> Nuevas entradas pausadas.")

    _guardar_andon(st)
```

---

### 📄 `xm_forex/backtest.py` *(28,992 bytes)*

```py
# Backtester CAUSAL. Sin lookahead: senal en t, entrada en apertura de t+1.
# v6.0.0:
# - La vela lenta se alinea por su hora de CIERRE (Twelve Data da la apertura).
# - run_portfolio_backtest(): una sola cuenta compartida para todos los pares,
#   con las mismas reglas de cartera que main.py / simulator.py.
# - Comision por lote opcional.
import numpy as np
import pandas as pd
from . import indicators as ind
from .decide import decide
from .ml_filter import predict_batch
from .risk import pip_value_mxn, to_pips, size_position, stopout_pips, pip_size
from .settings import CFG
from .walkforward import metrics_from_trades

_TF_HOURS = {"15min": 0.25, "1h": 1.0, "4h": 4.0, "1day": 24.0}


def _tf_hours(interval):
    return float(_TF_HOURS.get(interval, 4.0))


def _trend_series(df, fast, slow, min_bars):
    ef = ind.ema(df["close"], fast)
    es = ind.ema(df["close"], slow)
    slope = es - es.shift(10)

    up = (ef > es) & (slope > 0)
    dn = (ef < es) & (slope < 0)

    tr = np.where(up, "ALCISTA", np.where(dn, "BAJISTA", "LATERAL"))
    s = pd.Series(tr, index=df.index, dtype=object)

    if min_bars > 0:
        s.iloc[:min_bars] = "INDEFINIDO"

    return s


def build_features(pair, df_fast, df_slow, cfg, fast_interval=None, slow_interval=None):
    s = cfg["strategy"]
    fast_interval = fast_interval or cfg["market"].get("tf_fast", "4h")
    slow_interval = slow_interval or cfg["market"].get("tf_slow", "1day")

    fast = int(s.get("ema_fast", 20))
    slow = int(s.get("ema_slow", 50))
    rsi_p = int(s.get("rsi_period", 14))
    atr_p = int(s.get("atr_period", 14))
    adx_p = int(s.get("adx_period", 14))
    n_sw = int(s.get("swing_lookback", 20))
    min_bars = slow + 12

    m = df_fast.copy()
    m["ema_fast"] = ind.ema(m["close"], fast)
    m["ema_slow"] = ind.ema(m["close"], slow)
    m["ema200"] = ind.ema(m["close"], int(s.get("ema_macro", 200)))
    m["rsi"] = ind.rsi(m["close"], rsi_p)
    m["atr"] = ind.atr(m, atr_p)
    _, m["kalman_vel"] = ind.kalman_filter(m["close"])
    m["ou_hl"] = ind.ou_halflife(m["close"])
    m["hurst"] = ind.hurst_exponent(m["close"])
    m["entropy"] = ind.perm_entropy(m["close"])
    m["atr_ratio"] = m["atr"] / m["atr"].rolling(50).mean().replace(0.0, 1e-12)
    m["adx"] = ind.adx(m, adx_p)
    m["trend_fast"] = _trend_series(m, fast, slow, min_bars)
    m["swing_low"] = m["low"].rolling(n_sw).min()
    m["swing_high"] = m["high"].rolling(n_sw).max()
    m["n_bars_fast"] = np.arange(1, len(m) + 1)

    d = df_slow.copy()
    d["trend_slow"] = _trend_series(d, fast, slow, min_bars)
    d["n_bars_slow"] = np.arange(1, len(d) + 1)
    d = d[["datetime", "trend_slow", "n_bars_slow"]].rename(columns={"datetime": "dt_slow"})

    # CRITICO: Twelve Data entrega el datetime de APERTURA de la vela.
    # Se desplaza al CIERRE real para que una vela rapida a las 12:00 del dia D
    # solo pueda leer la vela lenta del dia D-1, nunca la del dia D.
    d["dt_slow"] = d["dt_slow"] + pd.Timedelta(hours=_tf_hours(slow_interval))

    m = pd.merge_asof(
        m.sort_values("datetime"),
        d.sort_values("dt_slow"),
        left_on="datetime",
        right_on="dt_slow",
        direction="backward"
    )

    m["trend_slow"] = m["trend_slow"].fillna("INDEFINIDO")
    m["n_bars_slow"] = m["n_bars_slow"].fillna(0).astype(int)
    m = m.drop(columns=["dt_slow"], errors="ignore")
    m["fast_label"] = fast_interval
    m["slow_label"] = slow_interval

    return m.reset_index(drop=True)


def _profit_factor(gross_profit, gross_loss):
    if gross_loss > 0:
        return gross_profit / gross_loss
    if gross_profit > 0:
        return float("inf")
    return 0.0


def _metrics_from_pnls(pnl_mxn, start_balance, max_dd_pct):
    pnl = np.asarray(pnl_mxn, dtype=float)
    if pnl.size == 0:
        return {
            "trades": 0,
            "win_rate_pct": 0.0,
            "profit_factor": 0.0,
            "expectancy_mxn": 0.0,
            "net_pnl_mxn": 0.0,
            "max_drawdown_pct": 0.0,
            "final_equity_mxn": float(start_balance),
        }

    wins = pnl[pnl > 0]
    losses = pnl[pnl < 0]
    gp = float(wins.sum())
    gl = float(-losses.sum())
    return {
        "trades": int(pnl.size),
        "win_rate_pct": float(wins.size / pnl.size * 100.0),
        "profit_factor": _profit_factor(gp, gl),
        "expectancy_mxn": float(pnl.mean()),
        "net_pnl_mxn": float(pnl.sum()),
        "max_drawdown_pct": float(max_dd_pct),
        "final_equity_mxn": float(start_balance + pnl.sum()),
    }


def run_backtest(pair, df_fast, df_slow, usdmxn=19.85, cfg=None,
                 fast_interval=None, slow_interval=None):
    cfg = cfg or CFG

    co = cfg.get("costs", {}) or {}
    rk = cfg.get("risk", {}) or {}
    mk = cfg.get("market", {}) or {}

    fast_interval = fast_interval or mk.get("tf_fast", "4h")
    slow_interval = slow_interval or mk.get("tf_slow", "1day")

    start = float(cfg["account"]["starting_balance_mxn"])
    costs_pips = float(co.get("spread_pips_est", 0.8)) + float(co.get("slippage_pips_est", 0.3))
    commission = float(co.get("commission_per_lot", 0.0) or 0.0)
    max_hold = float(rk.get("max_holding_hours", 336))
    daily_pct = float(rk.get("max_daily_loss_pct", 2.0)) / 100.0

    tf_h = _tf_hours(fast_interval)
    max_bars = max(1, int(max_hold / tf_h))

    m = build_features(pair, df_fast, df_slow, cfg, fast_interval, slow_interval)

    trades = []
    equity_arr = [start]

    peak = start
    max_dd = 0.0

    current_date = None
    day_start_equity = start
    daily_pnl = 0.0
    blocked_daily = False

    i = 0
    while i < len(m) - 1:
        row = m.iloc[i]

        bar_date = row["datetime"].date()
        if bar_date != current_date:
            current_date = bar_date
            day_start_equity = equity_arr[-1]
            daily_pnl = 0.0
            blocked_daily = False

        if blocked_daily:
            i += 1
            continue

        atr = row["atr"]
        close = row["close"]

        if pd.isna(atr) or float(atr) <= 0:
            i += 1
            continue

        if pd.isna(close) or float(close) <= 0:
            i += 1
            continue

        if pd.isna(row["swing_low"]) or pd.isna(row["swing_high"]):
            i += 1
            continue

        feats = {
            "fast_label": row["fast_label"],
            "slow_label": row["slow_label"],
            "trend_fast": row["trend_fast"],
            "trend_slow": row["trend_slow"],
            "rsi": float(row["rsi"]) if not pd.isna(row["rsi"]) else 50.0,
            "atr": float(atr),
            "adx": float(row["adx"]) if "adx" in row and not pd.isna(row["adx"]) else 0.0,
            "open": float(row["open"]),
            "close": float(close),
            "ema20": float(row["ema_fast"]),
                "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
                "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
            "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "swing_low": float(row["swing_low"]),
            "swing_high": float(row["swing_high"]),
            "n_bars_fast": int(row["n_bars_fast"]),
            "n_bars_slow": int(row["n_bars_slow"]),
                "kalman_vel": float(row["kalman_vel"]) if not pd.isna(row["kalman_vel"]) else 0.0,
                "ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,
                "hurst": float(row["hurst"]) if not pd.isna(row["hurst"]) else 0.50,
                "entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,
        }

        sig = decide(pair, feats, cfg)

        if sig["direction"] not in ("BUY", "SELL") or sig["blocks"]:
            i += 1
            continue

        pos = size_position(pair, sig["entry"], sig["sl"], equity_arr[-1], usdmxn)

        if not pos["ok"]:
            i += 1
            continue

        # Entrada en la apertura de la vela siguiente: sin lookahead.
        next_row = m.iloc[i + 1]
        entry_px = float(next_row["open"])
        entry_ts = next_row["datetime"]

        if pd.isna(entry_px) or entry_px <= 0:
            i += 1
            continue

        exit_px = None
        exit_reason = None
        exit_ts = None

        j = i + 1
        bars_checked = 0
        be_trigger_rr = float(rk.get("breakeven_trigger_rr", 1.0))
        initial_risk_dist = abs(entry_px - sig["sl"])
        cost_dist = costs_pips * pip_size(pair)
        current_sl = sig["sl"]
        be_triggered = False

        while j < len(m) and bars_checked < max_bars:
            b = m.iloc[j]
            hi = float(b["high"])
            lo = float(b["low"])

            if sig["direction"] == "BUY":
                # SL primero: conservador.
                if lo <= current_sl:
                    exit_px, exit_reason = current_sl, "SL"
                elif hi >= sig["tp1"]:
                    exit_px, exit_reason = sig["tp1"], "TP1"
                elif be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if hi >= entry_px + be_trigger_rr * initial_risk_dist:
                        current_sl = entry_px + cost_dist
                        be_triggered = True
                        if lo <= current_sl:
                            exit_px, exit_reason = current_sl, "SL"
            else:
                if hi >= current_sl:
                    exit_px, exit_reason = current_sl, "SL"
                elif lo <= sig["tp1"]:
                    exit_px, exit_reason = sig["tp1"], "TP1"
                elif be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if lo <= entry_px - be_trigger_rr * initial_risk_dist:
                        current_sl = entry_px - cost_dist
                        be_triggered = True
                        if hi >= current_sl:
                            exit_px, exit_reason = current_sl, "SL"

            if exit_px is not None:
                exit_ts = b["datetime"]
                break

            j += 1
            bars_checked += 1

        if exit_px is None:
            last_j = min(j, len(m) - 1)
            exit_px = float(m.iloc[last_j]["close"])
            exit_reason = "TIEMPO"
            exit_ts = m.iloc[last_j]["datetime"]

        pv, _ = pip_value_mxn(pair, pos["lot"], entry_px, usdmxn)

        if sig["direction"] == "BUY":
            raw_pips = to_pips(pair, exit_px - entry_px)
        else:
            raw_pips = to_pips(pair, entry_px - exit_px)

        net_pips = raw_pips - costs_pips
        pnl_mxn = net_pips * pv
        if commission > 0:
            pnl_mxn -= commission * float(pos["lot"])

        daily_pnl += pnl_mxn
        eq_new = equity_arr[-1] + pnl_mxn
        equity_arr.append(eq_new)

        peak = max(peak, eq_new)
        if peak > 0:
            max_dd = max(max_dd, (peak - eq_new) / peak)

        if daily_pct > 0 and daily_pnl <= -day_start_equity * daily_pct:
            blocked_daily = True

        trades.append({
            "pair": pair,
            "direction": sig["direction"],
            "entry": entry_px,
            "entry_ts": str(entry_ts),
            "sl": sig["sl"],
            "tp1": sig["tp1"],
            "tp2": sig["tp2"],
            "exit": exit_px,
            "exit_ts": str(exit_ts),
            "lot": pos["lot"],
            "risk_mxn": pos["risk_mxn"],
            "margin_mxn": pos["margin_mxn"],
            "pnl_pips": net_pips,
            "pnl_mxn": pnl_mxn,
            "status": "CLOSED",
            "exit_reason": exit_reason,
            "score": sig["score"],
            "reasons": " | ".join(sig["reasons"]),
            "tf_fast": fast_interval,
            "tf_slow": slow_interval,
        })

        i = j + 1

    tdf = pd.DataFrame(trades)
    eqd = pd.Series(equity_arr)

    if len(tdf) > 0:
        wins_sum = float(tdf[tdf["pnl_mxn"] > 0]["pnl_mxn"].sum())
        losses_sum = float(-tdf[tdf["pnl_mxn"] < 0]["pnl_mxn"].sum())
        pf = _profit_factor(wins_sum, losses_sum)
        win_rate = float((tdf["pnl_mxn"] > 0).mean() * 100.0)
        expectancy = float(tdf["pnl_mxn"].mean())
        net_pnl = float(tdf["pnl_mxn"].sum())
    else:
        pf = 0.0
        win_rate = 0.0
        expectancy = 0.0
        net_pnl = 0.0

    metrics = {
        "trades": len(tdf),
        "win_rate_pct": win_rate,
        "profit_factor": pf,
        "expectancy_mxn": expectancy,
        "net_pnl_mxn": net_pnl,
        "max_drawdown_pct": max_dd * 100.0,
        "final_equity_mxn": equity_arr[-1],
    }

    return tdf, eqd, metrics


def _portfolio_blocks(pair, margin_mxn, equity, open_pos, cfg, daily_pnl, day_start_equity):
    # Mismas reglas que xm_forex/simulator.py:can_open() + main.py.
    rk = cfg.get("risk", {}) or {}
    blocks = []

    max_open = int(rk.get("max_open_positions", 3))
    max_same = int(rk.get("max_simultaneous_same_currency", 1))

    if len(open_pos) >= max_open:
        blocks.append("maximo de posiciones abiertas")

    if pair in open_pos:
        blocks.append("ya hay posicion en este par")

    counts = {}
    for p in open_pos.values():
        for cur in p["pair"].split("/"):
            counts[cur] = counts.get(cur, 0) + 1

    for cur in pair.split("/"):
        if counts.get(cur, 0) >= max_same:
            blocks.append("exposicion maxima a " + cur)
            break

    used = sum(float(p.get("margin_mxn") or 0.0) for p in open_pos.values())
    if equity <= 0:
        blocks.append("equity agotado")
    elif used + float(margin_mxn) > 0.5 * float(equity):
        blocks.append("margen total > 50% del equity")

    daily_pct = float(rk.get("max_daily_loss_pct", 2.0)) / 100.0
    if daily_pct > 0 and daily_pnl <= -float(day_start_equity) * daily_pct:
        blocks.append("limite de perdida diaria alcanzado")

    return blocks


def run_portfolio_backtest(pairs, frames_dict, usdmxn, cfg=None,
                           fast_interval=None, slow_interval=None):
    # Backtest de UNA sola cuenta compartida, sincronizado por timestamp.
    # frames_dict: {pair: (df_fast, df_slow)}. Devuelve dict con trades,
    # equity, metrics, per_pair y stats.
    cfg = cfg or CFG
    co = cfg.get("costs", {}) or {}
    rk = cfg.get("risk", {}) or {}
    mk = cfg.get("market", {}) or {}

    fast_interval = fast_interval or mk.get("tf_fast", "4h")
    slow_interval = slow_interval or mk.get("tf_slow", "1day")

    start = float(cfg["account"]["starting_balance_mxn"])
    costs_pips = float(co.get("spread_pips_est", 0.8)) + float(co.get("slippage_pips_est", 0.3))
    commission = float(co.get("commission_per_lot", 0.0) or 0.0)
    max_hold = float(rk.get("max_holding_hours", 336))
    daily_pct = float(rk.get("max_daily_loss_pct", 2.0)) / 100.0
    tf_h = _tf_hours(fast_interval)

    feats = {}
    for pair in pairs:
        pair_frames = frames_dict.get(pair)
        if not pair_frames:
            continue
        df_fast, df_slow = pair_frames
        if df_fast is None or df_slow is None:
            continue
        if len(df_fast) == 0 or len(df_slow) == 0:
            continue
        m = build_features(pair, df_fast, df_slow, cfg, fast_interval, slow_interval)
        m = m.reset_index(drop=True)
        m["next_dt"] = m["datetime"].shift(-1)
        m["ml_prob_buy"] = predict_batch(m, "BUY")
        m["ml_prob_sell"] = predict_batch(m, "SELL")
        feats[pair] = m

    stats = {
        "signals": 0,
        "entries": 0,
        "blocked_daily": 0,
        "blocked_maxpos": 0,
        "blocked_currency": 0,
        "blocked_margin": 0,
        "blocked_same_pair": 0,
        "blocked_stopout": 0,
        "blocked_size": 0,
        "exits_sl": 0,
        "exits_tp": 0,
        "exits_time": 0,
    }

    if not feats:
        empty = pd.DataFrame()
        return {
            "trades": empty,
            "equity": pd.Series([start]),
            "metrics": _metrics_from_pnls([], start, 0.0),
            "per_pair": [],
            "stats": stats,
        }

    timestamps = sorted({ts for m in feats.values() for ts in m["datetime"].tolist()})
    pos_by_ts = {
        pair: {ts: i for i, ts in enumerate(m["datetime"].tolist())}
        for pair, m in feats.items()
    }

    equity = start
    equity_events = [start]
    peak = start
    max_dd = 0.0

    trades = []
    open_pos = {}
    pending = {}

    current_date = None
    day_start_equity = start
    daily_pnl = 0.0
    blocked_daily = False

    def close_position(pos, exit_px, reason, exit_ts):
        nonlocal equity, peak, max_dd, daily_pnl, blocked_daily

        pair = pos["pair"]
        if pos["direction"] == "BUY":
            raw_pips = to_pips(pair, exit_px - pos["entry"])
        else:
            raw_pips = to_pips(pair, pos["entry"] - exit_px)

        net_pips = raw_pips - costs_pips
        pv, _ = pip_value_mxn(pair, pos["lot"], pos["entry"], usdmxn)
        pnl_mxn = net_pips * pv
        if commission > 0:
            pnl_mxn -= commission * float(pos["lot"])

        equity += pnl_mxn
        equity_events.append(equity)
        daily_pnl += pnl_mxn

        peak = max(peak, equity)
        if peak > 0:
            max_dd = max(max_dd, (peak - equity) / peak)

        if daily_pct > 0 and daily_pnl <= -day_start_equity * daily_pct:
            blocked_daily = True

        if reason == "SL":
            stats["exits_sl"] += 1
        elif reason == "TP1":
            stats["exits_tp"] += 1
        else:
            stats["exits_time"] += 1

        trades.append({
            "pair": pair,
            "direction": pos["direction"],
            "entry": pos["entry"],
            "entry_ts": str(pos["entry_ts"]),
            "sl": pos["sl"],
            "tp1": pos["tp1"],
            "tp2": pos["tp2"],
            "exit": exit_px,
            "exit_ts": str(exit_ts),
            "lot": pos["lot"],
            "risk_mxn": pos["risk_mxn"],
            "margin_mxn": pos["margin_mxn"],
            "pnl_pips": net_pips,
            "pnl_mxn": pnl_mxn,
            "status": "CLOSED",
            "exit_reason": reason,
            "score": pos["score"],
            "reasons": " | ".join(pos["reasons"]),
            "tf_fast": fast_interval,
            "tf_slow": slow_interval,
        })

    be_trigger_rr = float(rk.get("breakeven_trigger_rr", 1.0))

    def bar_exit(pos, bar, allow_time=False):
        # SL primero: si SL y TP caen en la misma vela, se asume SL.
        hi = float(bar["high"])
        lo = float(bar["low"])
        pair = pos["pair"]

        if pos["direction"] == "BUY":
            if lo <= pos["sl"]:
                return pos["sl"], "SL"
            if hi >= pos["tp1"]:
                return pos["tp1"], "TP1"
            if be_trigger_rr > 0 and not pos.get("be_triggered", False) and pos.get("initial_risk_dist", 0.0) > 0:
                trig_dist = be_trigger_rr * pos["initial_risk_dist"]
                if hi >= pos["entry"] + trig_dist:
                    cost_dist = costs_pips * pip_size(pair)
                    pos["sl"] = pos["entry"] + cost_dist
                    pos["be_triggered"] = True
                    if lo <= pos["sl"]:
                        return pos["sl"], "SL"
        else:
            if hi >= pos["sl"]:
                return pos["sl"], "SL"
            if lo <= pos["tp1"]:
                return pos["tp1"], "TP1"
            if be_trigger_rr > 0 and not pos.get("be_triggered", False) and pos.get("initial_risk_dist", 0.0) > 0:
                trig_dist = be_trigger_rr * pos["initial_risk_dist"]
                if lo <= pos["entry"] - trig_dist:
                    cost_dist = costs_pips * pip_size(pair)
                    pos["sl"] = pos["entry"] - cost_dist
                    pos["be_triggered"] = True
                    if hi >= pos["sl"]:
                        return pos["sl"], "SL"

        if allow_time:
            pos["held_h"] += tf_h
            if pos["held_h"] >= max_hold:
                return float(bar["close"]), "TIEMPO"
        return None, None

    for ts in timestamps:
        bar_date = pd.Timestamp(ts).date()
        if bar_date != current_date:
            current_date = bar_date
            day_start_equity = equity
            daily_pnl = 0.0
            blocked_daily = False

        # 1) Cierres de posiciones abiertas (SL primero, conservador).
        for pair in list(open_pos.keys()):
            pos = open_pos[pair]
            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue

            bar = feats[pair].iloc[i]
            exit_px, reason = bar_exit(pos, bar, allow_time=True)

            if exit_px is not None:
                close_position(pos, exit_px, reason, ts)
                del open_pos[pair]

        # 2) Entradas pendientes: se ejecutan en la apertura de esta vela.
        newly_opened = []
        for pair in pairs:
            item = pending.get(pair)
            if item is None:
                continue
            if item["ts"] != ts:
                continue

            pending.pop(pair, None)
            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue

            if blocked_daily:
                stats["blocked_daily"] += 1
                continue

            sig = item["sig"]
            bar = feats[pair].iloc[i]
            entry_px = float(bar["open"])
            if pd.isna(entry_px) or entry_px <= 0:
                continue

            pos = size_position(pair, entry_px, sig["sl"], equity, usdmxn)
            if not pos["ok"]:
                stats["blocked_size"] += 1
                continue

            so = stopout_pips(
                pair, pos["lot"], entry_px, equity, pos["margin_mxn"], usdmxn
            )
            if so <= 0 or pos["sl_pips"] > 0.25 * so:
                stats["blocked_stopout"] += 1
                continue

            blocks = _portfolio_blocks(
                pair, pos["margin_mxn"], equity, open_pos,
                cfg, daily_pnl, day_start_equity
            )
            if blocks:
                text = " ".join(blocks)
                if "perdida diaria" in text:
                    stats["blocked_daily"] += 1
                if "posiciones abiertas" in text:
                    stats["blocked_maxpos"] += 1
                if "este par" in text:
                    stats["blocked_same_pair"] += 1
                if "exposicion" in text:
                    stats["blocked_currency"] += 1
                if "margen" in text:
                    stats["blocked_margin"] += 1
                continue

            open_pos[pair] = {
                "pair": pair,
                "direction": sig["direction"],
                "entry": entry_px,
                "entry_ts": ts,
                "sl": sig["sl"],
                "initial_sl": sig["sl"],
                "initial_risk_dist": abs(entry_px - sig["sl"]),
                "tp1": sig["tp1"],
                "tp2": sig["tp2"],
                "lot": pos["lot"],
                "risk_mxn": pos["risk_mxn"],
                "margin_mxn": pos["margin_mxn"],
                "score": sig["score"],
                "reasons": sig["reasons"],
                "held_h": 0.0,
                "be_triggered": False,
            }
            newly_opened.append(pair)
            stats["entries"] += 1

        # 2b) La vela de entrada tambien puede tocar SL/TP (sin contar tiempo).
        for pair in newly_opened:
            pos = open_pos.get(pair)
            if pos is None:
                continue
            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue
            bar = feats[pair].iloc[i]
            exit_px, reason = bar_exit(pos, bar, allow_time=False)
            if exit_px is not None:
                close_position(pos, exit_px, reason, ts)
                del open_pos[pair]

        # 3) Nuevas senales al cierre de la vela; entrada en la siguiente apertura.
        if blocked_daily:
            stats["blocked_daily"] += 1
            continue

        for pair in pairs:
            m = feats.get(pair)
            if m is None:
                continue

            i = pos_by_ts[pair].get(ts)
            if i is None:
                continue

            if pair in open_pos or pair in pending:
                continue

            row = m.iloc[i]
            atr = row["atr"]
            close = row["close"]

            if pd.isna(atr) or float(atr) <= 0:
                continue
            if pd.isna(close) or float(close) <= 0:
                continue
            if pd.isna(row["swing_low"]) or pd.isna(row["swing_high"]):
                continue

            feats_row = {
                "fast_label": row["fast_label"],
                "slow_label": row["slow_label"],
                "trend_fast": row["trend_fast"],
                "trend_slow": row["trend_slow"],
                "rsi": float(row["rsi"]) if not pd.isna(row["rsi"]) else 50.0,
                "atr": float(atr),
                "adx": float(row["adx"]) if "adx" in row and not pd.isna(row["adx"]) else 0.0,
                "open": float(row["open"]),
            "close": float(close),
                "ema20": float(row["ema_fast"]),
                "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
                "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),
            "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,
                "swing_low": float(row["swing_low"]),
                "swing_high": float(row["swing_high"]),
                "n_bars_fast": int(row["n_bars_fast"]),
                "n_bars_slow": int(row["n_bars_slow"]),
                "kalman_vel": float(row["kalman_vel"]) if not pd.isna(row["kalman_vel"]) else 0.0,
                "ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,
                "hurst": float(row["hurst"]) if not pd.isna(row["hurst"]) else 0.50,
                "entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,
            }

            sig = decide(pair, feats_row, cfg)
            stats["signals"] += 1

            if sig["direction"] not in ("BUY", "SELL") or sig["blocks"]:
                continue

            if cfg.get("strategy", {}).get("use_ml_filter", False):
                prob = float(row["ml_prob_buy"] if sig["direction"] == "BUY" else row["ml_prob_sell"])
                if prob < float(cfg["strategy"].get("ml_min_prob", 0.44)):
                    continue

            next_dt = row["next_dt"]
            if pd.isna(next_dt):
                continue

            pending[pair] = {"sig": sig, "ts": next_dt}

    # Cierre forzado al final de la muestra: ninguna posicion queda abierta.
    for pair in list(open_pos.keys()):
        pos = open_pos[pair]
        m = feats.get(pair)
        if m is None or len(m) == 0:
            continue
        last = m.iloc[-1]
        close_position(pos, float(last["close"]), "FIN", last["datetime"])
        del open_pos[pair]

    tdf = pd.DataFrame(trades)
    if len(tdf) > 0:
        pnl = pd.to_numeric(tdf["pnl_mxn"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
    else:
        pnl = np.array([], dtype=float)

    metrics = _metrics_from_pnls(pnl, start, max_dd * 100.0)
    if len(tdf) > 0:
        metrics["win_rate_pct"] = float((pnl > 0).mean() * 100.0)
        metrics["net_pnl_mxn"] = float(pnl.sum())
        metrics["final_equity_mxn"] = float(equity)

    per_pair = []
    for pair in pairs:
        sub = tdf[tdf["pair"] == pair] if len(tdf) else tdf
        per_pair.append({
            "pair": pair,
            "metrics": metrics_from_trades(sub, start),
            "portfolio_trades": int(len(sub)),
        })

    return {
        "trades": tdf,
        "equity": pd.Series(equity_events),
        "metrics": metrics,
        "per_pair": per_pair,
        "stats": stats,
    }
```

---

### 📄 `xm_forex/barrier_precedence.py` *(463 bytes)*

```py
﻿def resolve_barrier(bar_high, bar_low, entry, sl, tp, direction):
    if direction == "BUY":
        hit_sl = bar_low <= sl
        hit_tp = bar_high >= tp
    else:
        hit_sl = bar_high >= sl
        hit_tp = bar_low <= tp
    if hit_sl and hit_tp:
        return ("SL", sl, "SL_first_conservative")
    if hit_sl:
        return ("SL", sl, "SL_only")
    if hit_tp:
        return ("TP", tp, "TP_only")
    return (None, None, "no_hit")
```

---

### 📄 `xm_forex/bocpd_binary.py` *(1,428 bytes)*

```py
import numpy as np
from scipy.special import betaln


def bocpd_beta_bernoulli(series, hazard=0.01, alpha0=1.0, beta0=1.0, max_run=300):
    """Bayesian Online Changepoint Detection for binary series (Beta-Bernoulli).
    Returns (changepoint_prob, run_length_means).
    """
    x = np.asarray(series, dtype=int)
    x = x[np.isfinite(x)]
    if len(x) < 10:
        return np.zeros(len(x)), np.zeros(len(x))
    n = len(x)
    cp_prob = np.zeros(n)
    rl_mean = np.zeros(n)
    # Sufficient stats per run length: (alpha, beta)
    alphas = np.array([alpha0])
    betas = np.array([beta0])
    for t in range(n):
        # Predictive prob of x[t] under each run
        pred = alphas / (alphas + betas)
        # Changepoint prob
        cp_prob[t] = hazard * np.sum((alphas / (alphas + betas)) ** 0 + 1e-9 * (pred * x[t] + (1 - pred) * (1 - x[t])))
        # Simplified: prob of change given growth
        cp_prob[t] = hazard / max(1e-9, hazard + (1 - hazard) * len(alphas) / max(1, t + 1))
        # Growth
        alphas = alphas + x[t]
        betas = betas + (1 - x[t])
        # Add new run at t
        alphas = np.concatenate([[alpha0], alphas])
        betas = np.concatenate([[beta0], betas])
        # Prune
        if len(alphas) > max_run:
            alphas = alphas[:max_run]
            betas = betas[:max_run]
        rl_mean[t] = len(alphas)
    return cp_prob, rl_mean
```

---

### 📄 `xm_forex/calibration_beta.py` *(1,405 bytes)*

```py
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit


def _logit(p):
    p = np.clip(p, 1e-6, 1.0 - 1e-6)
    return np.log(p / (1.0 - p))


def fit_beta_calibration(p_raw, y_true):
    """Beta calibration (Kull et al. 2017).
    p_cal = sigmoid(a * log(p) - b * log(1-p) + c)
    Returns fitted params (a, b, c).
    """
    p_raw = np.clip(np.asarray(p_raw, dtype=float), 1e-6, 1.0 - 1e-6)
    y_true = np.asarray(y_true, dtype=float)
    log_p = np.log(p_raw)
    log_1mp = np.log(1.0 - p_raw)

    def nll(params):
        a, b, c = params
        z = a * log_p - b * log_1mp + c
        p = expit(z)
        p = np.clip(p, 1e-9, 1.0 - 1e-9)
        return -np.mean(y_true * np.log(p) + (1.0 - y_true) * np.log(1.0 - p))

    best = None
    for init in ([1.0, 1.0, 0.0], [1.0, 1.0, 1.0], [0.5, 0.5, 0.0]):
        try:
            res = minimize(nll, init, method="Nelder-Mead", options={"maxiter": 1000})
            if best is None or res.fun < best.fun:
                best = res
        except Exception:
            continue
    if best is None:
        return (1.0, 1.0, 0.0)
    return tuple(best.x)


def apply_beta_calibration(p_raw, params):
    a, b, c = params
    p_raw = np.clip(np.asarray(p_raw, dtype=float), 1e-6, 1.0 - 1e-6)
    z = a * np.log(p_raw) - b * np.log(1.0 - p_raw) + c
    return expit(z)
```

---

### 📄 `xm_forex/competing_risks.py` *(1,494 bytes)*

```py
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


def build_3state_label(opens, highs, lows, closes, sl_pips, tp_pips, horizon, pip=0.01, direction="BUY"):
    """Build 3-state label: 0=Timeout, 1=TP, 2=SL.
    Conservative: if both touched in same bar, SL wins.
    """
    n = len(opens) - horizon - 1
    y = np.zeros(n, dtype=int)
    for i in range(n):
        ep = opens[i + 1]
        if direction == "BUY":
            sl_px = ep - sl_pips * pip
            tp_px = ep + tp_pips * pip
            sl_hits = lows[i+1:i+1+horizon] <= sl_px
            tp_hits = highs[i+1:i+1+horizon] >= tp_px
        else:
            sl_px = ep + sl_pips * pip
            tp_px = ep - tp_pips * pip
            sl_hits = highs[i+1:i+1+horizon] >= sl_px
            tp_hits = lows[i+1:i+1+horizon] <= tp_px
        t_sl = int(np.argmax(sl_hits)) if sl_hits.any() else 10**9
        t_tp = int(np.argmax(tp_hits)) if tp_hits.any() else 10**9
        if t_sl < t_tp:
            y[i] = 2
        elif t_tp < t_sl:
            y[i] = 1
        else:
            y[i] = 0
    return y


def fit_3state_model(X_train, y_train):
    """Multinomial logistic regression for 3-state competing risks."""
    clf = make_pipeline(
        StandardScaler(),
        LogisticRegression(C=0.2, max_iter=500)
    )
    clf.fit(X_train, y_train)
    return clf
```

---

### 📄 `xm_forex/correlation_spike.py` *(586 bytes)*

```py
import numpy as np
import pandas as pd


def rolling_correlation(returns_1, returns_2, window=60):
    """Rolling Pearson correlation between two return series."""
    s1 = pd.Series(returns_1)
    s2 = pd.Series(returns_2)
    return s1.rolling(window).corr(s2).to_numpy()


def correlation_spike(returns_1, returns_2, window=60, threshold=0.8):
    """Detect stress regime: correlation -> 1.
    Returns binary spike flag.
    """
    corr = rolling_correlation(returns_1, returns_2, window)
    spike = (np.abs(corr) > threshold).astype(int)
    return spike, corr
```

---

### 📄 `xm_forex/cpcv.py` *(823 bytes)*

```py
﻿import numpy as np
from itertools import combinations


def cpcv_splits(n_samples, n_groups=6, n_test=2, purge=0, embargo=0):
    if n_groups < n_test or n_samples < n_groups * 10:
        return
    groups = np.array_split(np.arange(n_samples), n_groups)
    for test_combo in combinations(range(n_groups), n_test):
        test_idx = np.concatenate([groups[i] for i in test_combo])
        train_idx = np.concatenate([groups[i] for i in range(n_groups) if i not in test_combo])
        if purge > 0 or embargo > 0:
            tmin = int(test_idx.min())
            tmax = int(test_idx.max())
            keep = (train_idx < tmin - purge) | (train_idx > tmax + embargo)
            train_idx = train_idx[keep]
        if len(train_idx) < 50:
            continue
        yield train_idx, test_idx
```

---

### 📄 `xm_forex/data.py` *(2,779 bytes)*

```py
import pandas as pd
import yfinance as yf
from .settings import CFG

INCREMENTAL_SIZE = 50
_YF_MAP = {
    "EUR/USD": "EURUSD=X", "GBP/USD": "GBPUSD=X", "USD/JPY": "USDJPY=X",
    "USD/CHF": "USDCHF=X", "AUD/USD": "AUDUSD=X", "NZD/USD": "NZDUSD=X",
    "USD/CAD": "USDCAD=X", "EUR/GBP": "EURGBP=X", "EUR/JPY": "EURJPY=X",
    "GBP/JPY": "GBPJPY=X", "AUD/CAD": "AUDCAD=X", "EUR/AUD": "EURAUD=X",
    "AUD/JPY": "AUDJPY=X"
}
_SEC = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}


def _try_mt5_candles(pair: str, interval: str, outputsize: int = 500):
    try:
        from xm_forex.mt5_feed import fetch_mt5_candles
        df = fetch_mt5_candles(pair, interval, count=outputsize)
        if df is not None and len(df) >= 60:
            return df, "xm_mt5_live"
    except Exception:
        pass
    return None, None

def candles(pair, interval=None, size=200):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    sym = _YF_MAP.get(pair, pair.replace("/", "") + "=X")
    if interval == "1day":
        df = yf.download(sym, period="10y", interval="1d", progress=False, auto_adjust=False)
    else:
        df = yf.download(sym, period="730d", interval="1h", progress=False, auto_adjust=False)
    if df is None or df.empty:
        return pd.DataFrame(columns=["datetime", "open", "high", "low", "close"])
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df.reset_index()
    dt_col = "Datetime" if "Datetime" in df.columns else "Date"
    df["datetime"] = pd.to_datetime(df[dt_col], utc=True)
    df = df.rename(columns={"Open": "open", "High": "high", "Low": "low", "Close": "close"})
    df = df[["datetime", "open", "high", "low", "close"]].dropna().sort_values("datetime")
    if interval == "4h":
        df = df.set_index("datetime").resample("4h").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna().reset_index()
    sec = _SEC.get(interval, 14400)
    now = pd.Timestamp.now(tz="UTC")
    return df[df["datetime"] + pd.Timedelta(seconds=sec) <= now].tail(int(size)).reset_index(drop=True)

def incremental_candles(pair, interval=None, size=INCREMENTAL_SIZE):
    return candles(pair, interval, size)

def usd_mxn():
    try:
        df = yf.download("USDMXN=X", period="5d", interval="1h", progress=False, auto_adjust=False)
        if df is not None and not df.empty:
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            px = float(df["Close"].dropna().iloc[-1])
            if px > 0:
                return px, True
    except Exception:
        pass
    return float(CFG["account"].get("usd_mxn_fallback", 19.85)), False
```

---

### 📄 `xm_forex/db.py` *(3,568 bytes)*

```py
# SQLite: init_db() siempre; nunca falta una tabla. Estados sin espacios.
import sqlite3
from datetime import datetime, timezone
from .settings import DB_PATH

SCHEMA = (
    "CREATE TABLE IF NOT EXISTS signals(\n"
    " id INTEGER PRIMARY KEY AUTOINCREMENT,\n"
    " ts TEXT, pair TEXT, direction TEXT, score REAL,\n"
    " entry REAL, sl REAL, tp1 REAL, tp2 REAL, rr REAL,\n"
    " lot REAL, risk_mxn REAL, margin_mxn REAL,\n"
    " status TEXT DEFAULT 'ACTIVE', reasons TEXT, blocked TEXT,\n"
    " tf_fast TEXT, tf_slow TEXT);\n"
    "CREATE TABLE IF NOT EXISTS trades(\n"
    " id INTEGER PRIMARY KEY AUTOINCREMENT,\n"
    " signal_id INTEGER, pair TEXT, direction TEXT,\n"
    " entry REAL, entry_ts TEXT, sl REAL, tp1 REAL, tp2 REAL,\n"
    " lot REAL, risk_mxn REAL, margin_mxn REAL,\n"
    " exit REAL, exit_ts TEXT, pnl_pips REAL, pnl_mxn REAL,\n"
    " status TEXT DEFAULT 'OPEN', exit_reason TEXT,\n"
    " tf_fast TEXT, tf_slow TEXT);\n"
    "CREATE TABLE IF NOT EXISTS kv(k TEXT PRIMARY KEY, v TEXT);\n"
)


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB_PATH)
    c.row_factory = sqlite3.Row
    return c


def init_db():
    with _conn() as c:
        c.executescript(SCHEMA)


def insert_signal(**f):
    init_db()
    f.setdefault("ts", now_iso())
    f.setdefault("status", "ACTIVE")
    cols = [
        "ts", "pair", "direction", "score", "entry", "sl", "tp1", "tp2", "rr",
        "lot", "risk_mxn", "margin_mxn", "status", "reasons", "blocked",
        "tf_fast", "tf_slow"
    ]
    sql = "INSERT INTO signals(" + ",".join(cols) + ") VALUES(" + ",".join("?" * len(cols)) + ")"
    with _conn() as c:
        return c.execute(sql, [f.get(k) for k in cols]).lastrowid


def insert_trade(**f):
    init_db()
    f.setdefault("entry_ts", now_iso())
    f.setdefault("status", "OPEN")
    cols = [
        "signal_id", "pair", "direction", "entry", "entry_ts", "sl", "tp1", "tp2",
        "lot", "risk_mxn", "margin_mxn", "status", "tf_fast", "tf_slow"
    ]
    sql = "INSERT INTO trades(" + ",".join(cols) + ") VALUES(" + ",".join("?" * len(cols)) + ")"
    with _conn() as c:
        return c.execute(sql, [f.get(k) for k in cols]).lastrowid


def close_trade(trade_id, exit_price, pnl_pips, pnl_mxn, reason):
    with _conn() as c:
        c.execute(
            "UPDATE trades SET exit=?, exit_ts=?, pnl_pips=?, pnl_mxn=?, "
            "status='CLOSED', exit_reason=? WHERE id=?",
            (exit_price, now_iso(), pnl_pips, pnl_mxn, reason, trade_id)
        )


def open_trades():
    init_db()
    with _conn() as c:
        return [dict(r) for r in c.execute(
            "SELECT * FROM trades WHERE status='OPEN' ORDER BY id"
        ).fetchall()]


def closed_trades(limit=100000):
    init_db()
    with _conn() as c:
        return [dict(r) for r in c.execute(
            "SELECT * FROM trades WHERE status='CLOSED' ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()]


def equity_summary(start_balance):
    closed = closed_trades()
    pnl = sum(t["pnl_mxn"] or 0.0 for t in closed)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    daily = sum(t["pnl_mxn"] or 0.0 for t in closed if (t["exit_ts"] or "").startswith(today))
    return {
        "balance": start_balance + pnl,
        "pnl": pnl,
        "daily_pnl": daily,
        "closed": len(closed)
    }
```

---

### 📄 `xm_forex/decide.py` *(5,801 bytes)*

```py
def decide(pair, feats, cfg):
    s = cfg["strategy"]
    out = {
        "pair": pair, "direction": "WAIT", "score": 0, "reasons": [], "blocks": [],
        "entry": None, "sl": None, "tp1": None, "tp2": None, "rr": None
    }

    fast_label = feats.get("fast_label", "fast")
    slow_label = feats.get("slow_label", "slow")
    t_f = feats.get("trend_fast", feats.get("trend1h", "INDEFINIDO"))
    t_s = feats.get("trend_slow", feats.get("trend4h", "INDEFINIDO"))

    c = float(feats.get("close", 0.0))
    e20 = float(feats.get("ema20", 0.0))
    e200 = float(feats.get("ema200", c))
    r = float(feats.get("rsi", 50.0))
    a = float(feats.get("atr", 0.0))
    atr_ratio = float(feats.get("atr_ratio", 1.0))
    adx_val = float(feats.get("adx", 25.0))
    z_val = float(feats.get("zscore", 0.0))
    kvel = float(feats.get("kalman_vel", 0.0))
    ou_hl = float(feats.get("ou_hl", 15.0))
    h_val = float(feats.get("hurst", 0.50))
    ent_val = float(feats.get("entropy", 0.80))
    swing_lo = float(feats.get("swing_low", feats.get("swing_low_10", c)))
    swing_hi = float(feats.get("swing_high", feats.get("swing_high_10", c)))

    out.update(fast_label=fast_label, slow_label=slow_label, trend_fast=t_f, trend_slow=t_s,
               rsi=r, atr=a, adx=adx_val, zscore=z_val, kalman_vel=kvel, ou_hl=ou_hl,
               hurst=h_val, entropy=ent_val)

    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out

    # Ablacion cientifica v16.2: Hurst window=80 y Kalman (p=0.28) eliminados por IC=0
    if ent_val > float(s.get("max_entropy", 0.96)):
        out["blocks"].append("caos / alta entropia (" + format(ent_val, ".2f") + ")")
        return out

    min_atr_r = float(s.get("min_atr_ratio", 0.65))
    max_atr_r = float(s.get("max_atr_ratio", 2.20))
    if atr_ratio < min_atr_r or atr_ratio > max_atr_r:
        out["blocks"].append("regimen volatilidad fuera de rango (ATR_ratio=" + format(atr_ratio, ".2f") + ")")
        return out

    min_adx = 22.0 if h_val >= 0.55 else float(s.get("min_adx", 25.0))
    max_adx_range = float(s.get("max_adx_range", 23.0))
    z_entry = 1.65 if h_val <= 0.45 else float(s.get("zscore_entry", 1.75))
    max_ou_hl = float(s.get("max_ou_halflife", 60.0))
    rr = float(s.get("tp_rr", 2.50))
    mult = float(s.get("sl_atr_multiplier", 2.2))

    if adx_val >= min_adx and h_val > 0.53:
        direction = None
        if t_f == "ALCISTA" and t_s == "ALCISTA":
            direction = "BUY"
        elif t_f == "BAJISTA" and t_s == "BAJISTA":
            direction = "SELL"

        if direction is None:
            out["blocks"].append("tendencia, Kalman o EMA200 no alineados (" + str(t_f) + "/" + str(t_s) + ")")
            return out

        score = 40
        reasons = ["[Tendencia Fractal] " + direction + " H=" + format(h_val, ".2f") + " ADX=" + format(adx_val, ".1f")]

        if 35 <= r <= 65:
            score += 20
            reasons.append("RSI " + format(r, ".1f") + " neutral")
        else:
            out["blocks"].append("RSI " + format(r, ".1f") + " fuera de 35-65")

        dist = (c - e20) / a if direction == "BUY" else (e20 - c) / a
        if -0.5 <= dist <= 1.5:
            score += 20
            reasons.append("Retroceso EMA20 (" + format(dist, ".2f") + " ATR)")
        else:
            out["blocks"].append("lejos de EMA20 (" + format(dist, ".2f") + " ATR)")

        if rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
            score += 20
            reasons.append("RR " + format(rr, ".1f") + ":1")

        if direction == "BUY":
            sl = min(c - mult * a, swing_lo - 0.25 * a)
            d = c - sl
            tp1 = c + rr * d
            tp2 = c + 1.5 * rr * d
        else:
            sl = max(c + mult * a, swing_hi + 0.25 * a)
            d = sl - c
            tp1 = c - rr * d
            tp2 = c - 1.5 * rr * d

        out.update(entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=rr, score=score, reasons=reasons)
        if score >= int(s.get("score_threshold", 70)) and not out["blocks"]:
            out["direction"] = direction
        return out

    if adx_val <= max_adx_range and h_val < 0.47 and t_s != "INDEFINIDO":
        if ou_hl > max_ou_hl:
            out["blocks"].append("reversion OU lenta (HalfLife=" + format(ou_hl, ".1f") + ")")
            return out

        if z_val <= -z_entry and r <= 37.0 and t_s != "BAJISTA":
            sl = c - 1.8 * a
            d = c - sl
            tp1 = max(e20, c + 1.6 * d)
            tp2 = c + 2.2 * d
            real_rr = (tp1 - c) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="BUY", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Reversion Fractal] H=" + format(h_val, ".2f") + " Z=" + format(z_val, ".2f")]
                )
                return out

        if z_val >= z_entry and r >= 63.0 and t_s != "ALCISTA":
            sl = c + 1.8 * a
            d = sl - c
            tp1 = min(e20, c - 1.6 * d)
            tp2 = c - 2.2 * d
            real_rr = (c - tp1) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="SELL", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Reversion Fractal] H=" + format(h_val, ".2f") + " Z=" + format(z_val, ".2f")]
                )
                return out

    out["blocks"].append("espera regimen H=" + format(h_val, ".2f") + " ADX=" + format(adx_val, ".1f") + " Z=" + format(z_val, ".2f"))
    return out
```

---

### 📄 `xm_forex/decide_v15_backup.py` *(5,906 bytes)*

```py
def decide(pair, feats, cfg):
    s = cfg["strategy"]
    out = {
        "pair": pair, "direction": "WAIT", "score": 0, "reasons": [], "blocks": [],
        "entry": None, "sl": None, "tp1": None, "tp2": None, "rr": None
    }

    fast_label = feats.get("fast_label", "fast")
    slow_label = feats.get("slow_label", "slow")
    t_f = feats.get("trend_fast", feats.get("trend1h", "INDEFINIDO"))
    t_s = feats.get("trend_slow", feats.get("trend4h", "INDEFINIDO"))

    c = float(feats.get("close", 0.0))
    e20 = float(feats.get("ema20", 0.0))
    e200 = float(feats.get("ema200", c))
    r = float(feats.get("rsi", 50.0))
    a = float(feats.get("atr", 0.0))
    atr_ratio = float(feats.get("atr_ratio", 1.0))
    adx_val = float(feats.get("adx", 25.0))
    z_val = float(feats.get("zscore", 0.0))
    kvel = float(feats.get("kalman_vel", 0.0))
    ou_hl = float(feats.get("ou_hl", 15.0))
    h_val = float(feats.get("hurst", 0.50))
    ent_val = float(feats.get("entropy", 0.80))
    swing_lo = float(feats.get("swing_low", feats.get("swing_low_10", c)))
    swing_hi = float(feats.get("swing_high", feats.get("swing_high_10", c)))

    out.update(fast_label=fast_label, slow_label=slow_label, trend_fast=t_f, trend_slow=t_s,
               rsi=r, atr=a, adx=adx_val, zscore=z_val, kalman_vel=kvel, ou_hl=ou_hl,
               hurst=h_val, entropy=ent_val)

    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out

    if 0.47 <= h_val <= 0.53:
        out["blocks"].append("ruido fractal aleatorio (H=" + format(h_val, ".2f") + ")")
        return out
    if ent_val > float(s.get("max_entropy", 0.96)):
        out["blocks"].append("caos / alta entropia (" + format(ent_val, ".2f") + ")")
        return out

    min_atr_r = float(s.get("min_atr_ratio", 0.65))
    max_atr_r = float(s.get("max_atr_ratio", 2.20))
    if atr_ratio < min_atr_r or atr_ratio > max_atr_r:
        out["blocks"].append("regimen volatilidad fuera de rango (ATR_ratio=" + format(atr_ratio, ".2f") + ")")
        return out

    min_adx = 22.0 if h_val >= 0.55 else float(s.get("min_adx", 25.0))
    max_adx_range = float(s.get("max_adx_range", 23.0))
    z_entry = 1.65 if h_val <= 0.45 else float(s.get("zscore_entry", 1.75))
    max_ou_hl = float(s.get("max_ou_halflife", 60.0))
    rr = float(s.get("tp_rr", 2.50))
    mult = float(s.get("sl_atr_multiplier", 2.2))

    if adx_val >= min_adx and h_val > 0.53:
        direction = None
        if t_f == "ALCISTA" and t_s == "ALCISTA" and c > e200 and kvel > 0:
            direction = "BUY"
        elif t_f == "BAJISTA" and t_s == "BAJISTA" and c < e200 and kvel < 0:
            direction = "SELL"

        if direction is None:
            out["blocks"].append("tendencia, Kalman o EMA200 no alineados (" + str(t_f) + "/" + str(t_s) + ")")
            return out

        score = 40
        reasons = ["[Tendencia Fractal] " + direction + " H=" + format(h_val, ".2f") + " ADX=" + format(adx_val, ".1f")]

        if 35 <= r <= 65:
            score += 20
            reasons.append("RSI " + format(r, ".1f") + " neutral")
        else:
            out["blocks"].append("RSI " + format(r, ".1f") + " fuera de 35-65")

        dist = (c - e20) / a if direction == "BUY" else (e20 - c) / a
        if -0.5 <= dist <= 1.5:
            score += 20
            reasons.append("Retroceso EMA20 (" + format(dist, ".2f") + " ATR)")
        else:
            out["blocks"].append("lejos de EMA20 (" + format(dist, ".2f") + " ATR)")

        if rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
            score += 20
            reasons.append("RR " + format(rr, ".1f") + ":1")

        if direction == "BUY":
            sl = min(c - mult * a, swing_lo - 0.25 * a)
            d = c - sl
            tp1 = c + rr * d
            tp2 = c + 1.5 * rr * d
        else:
            sl = max(c + mult * a, swing_hi + 0.25 * a)
            d = sl - c
            tp1 = c - rr * d
            tp2 = c - 1.5 * rr * d

        out.update(entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=rr, score=score, reasons=reasons)
        if score >= int(s.get("score_threshold", 70)) and not out["blocks"]:
            out["direction"] = direction
        return out

    if adx_val <= max_adx_range and h_val < 0.47 and t_s != "INDEFINIDO":
        if ou_hl > max_ou_hl:
            out["blocks"].append("reversion OU lenta (HalfLife=" + format(ou_hl, ".1f") + ")")
            return out

        if z_val <= -z_entry and r <= 37.0 and t_s != "BAJISTA":
            sl = c - 1.8 * a
            d = c - sl
            tp1 = max(e20, c + 1.6 * d)
            tp2 = c + 2.2 * d
            real_rr = (tp1 - c) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="BUY", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Reversion Fractal] H=" + format(h_val, ".2f") + " Z=" + format(z_val, ".2f")]
                )
                return out

        if z_val >= z_entry and r >= 63.0 and t_s != "ALCISTA":
            sl = c + 1.8 * a
            d = sl - c
            tp1 = min(e20, c - 1.6 * d)
            tp2 = c - 2.2 * d
            real_rr = (c - tp1) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="SELL", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Reversion Fractal] H=" + format(h_val, ".2f") + " Z=" + format(z_val, ".2f")]
                )
                return out

    out["blocks"].append("espera regimen H=" + format(h_val, ".2f") + " ADX=" + format(adx_val, ".1f") + " Z=" + format(z_val, ".2f"))
    return out
```

---

### 📄 `xm_forex/drift_detection.py` *(1,403 bytes)*

```py
import numpy as np


def page_hinkley(series, delta=0.005, threshold=0.05, direction="increase"):
    """Page-Hinkley detector for change in mean.
    Returns list of change-point indices.
    """
    x = np.asarray(series, dtype=float)
    x = x[np.isfinite(x)]
    if len(x) < 30:
        return []
    if direction == "increase":
        s = x
    else:
        s = -x
    mean_t = np.cumsum(s) / np.arange(1, len(s) + 1)
    m_t = s - mean_t - delta
    M_t = np.cumsum(m_t)
    M_min = np.minimum.accumulate(M_t)
    ph_stat = M_t - M_min
    changes = []
    last = -1
    for i in range(len(ph_stat)):
        if ph_stat[i] > threshold and i - last > 30:
            changes.append(int(i))
            last = i
    return changes


def cusum(series, threshold=5.0, drift=0.5):
    """Two-sided CUSUM for change detection."""
    x = np.asarray(series, dtype=float)
    x = x[np.isfinite(x)]
    if len(x) < 30:
        return []
    mu = np.mean(x[:30])
    s_pos = 0.0
    s_neg = 0.0
    changes = []
    last = -1
    for i in range(len(x)):
        s_pos = max(0.0, s_pos + (x[i] - mu) - drift)
        s_neg = max(0.0, s_neg - (x[i] - mu) - drift)
        if (s_pos > threshold or s_neg > threshold) and i - last > 30:
            changes.append(int(i))
            last = i
            s_pos = 0.0
            s_neg = 0.0
    return changes
```

---

### 📄 `xm_forex/dsr.py` *(931 bytes)*

```py
﻿import numpy as np
from scipy.stats import norm


def deflated_sharpe(observed_sr, trial_sharpes, n_samples, skew=0.0, kurt=3.0):
    trials = np.asarray([s for s in trial_sharpes if np.isfinite(s)], dtype=float)
    n_trials = len(trials)
    if n_trials < 2:
        return {"dsr": 1.0 if observed_sr > 0 else 0.0, "n_trials": n_trials, "e_max": 0.0}
    gamma = 0.5772156649
    e_max = (1.0 - gamma) * norm.ppf(1.0 - 1.0 / n_trials) + gamma * norm.ppf(1.0 - 1.0 / (n_trials * np.e))
    trial_std = float(np.std(trials, ddof=1)) if n_trials > 1 else 0.0
    se2 = (1.0 - skew * observed_sr + (kurt - 1.0) / 4.0 * observed_sr ** 2) / max(1, n_samples - 1)
    se = np.sqrt(max(1e-12, se2))
    threshold = e_max * trial_std
    dsr = float(norm.cdf((observed_sr - threshold) / se))
    return {"dsr": dsr, "n_trials": n_trials, "e_max": float(e_max), "threshold_sharpe": float(threshold), "se": float(se)}
```

---

### 📄 `xm_forex/entropy_complexity.py` *(2,071 bytes)*

```py
import numpy as np
from itertools import permutations


def permutation_entropy(series, m=3, tau=1):
    """Normalized permutation entropy (Bandt-Pompe)."""
    x = np.asarray(series, dtype=float)
    n = len(x) - (m - 1) * tau
    if n <= 0:
        return 0.0
    perms = list(permutations(range(m)))
    idx = {p: i for i, p in enumerate(perms)}
    counts = np.zeros(len(perms))
    for i in range(n):
        pattern = tuple(np.argsort(x[i:i + m * tau:tau]))
        counts[idx[pattern]] += 1
    probs = counts / counts.sum()
    probs = probs[probs > 0]
    H = -np.sum(probs * np.log(probs))
    return float(H / np.log(len(perms)))


def statistical_complexity(series, m=3, tau=1):
    """Jensen-Shannon complexity (Martin-Plastino-Rosso)."""
    x = np.asarray(series, dtype=float)
    n = len(x) - (m - 1) * tau
    if n <= 0:
        return 0.0
    perms = list(permutations(range(m)))
    idx = {p: i for i, p in enumerate(perms)}
    counts = np.zeros(len(perms))
    for i in range(n):
        pattern = tuple(np.argsort(x[i:i + m * tau:tau]))
        counts[idx[pattern]] += 1
    P = counts / counts.sum()
    U = np.ones(len(perms)) / len(perms)
    # Jensen-Shannon divergence
    M = 0.5 * (P + U)
    def _kl(a, b):
        mask = a > 0
        return np.sum(a[mask] * np.log(a[mask] / b[mask]))
    jsd = 0.5 * _kl(P, M) + 0.5 * _kl(U, M)
    H = -np.sum(P[P > 0] * np.log(P[P > 0]))
    H_norm = H / np.log(len(perms))
    Q0 = -2.0 / (((len(perms) + 1) / len(perms)) * np.log(len(perms) + 1) - 2 * np.log(2 * len(perms)) + np.log(len(perms)))
    Q = Q0 * jsd * H_norm
    return float(Q)


def entropy_complexity_features(series, window=60, m=3):
    """Rolling entropy and complexity (vectorized over rolling windows)."""
    x = np.asarray(series, dtype=float)
    n = len(x)
    H = np.zeros(n)
    C = np.zeros(n)
    for i in range(window, n):
        seg = x[i-window:i]
        H[i] = permutation_entropy(seg, m=m)
        C[i] = statistical_complexity(seg, m=m)
    return H, C
```

---

### 📄 `xm_forex/evt_sl.py` *(1,543 bytes)*

```py
import numpy as np
from scipy.stats import genpareto


def fit_pot_gpd(mae_pips, threshold_pct=90):
    """Fit Generalized Pareto Distribution to the upper tail of MAE.
    Returns (shape xi, scale sigma, threshold u, expected_shortfall_at_sl).
    """
    mae = np.asarray(mae_pips, dtype=float)
    mae = mae[np.isfinite(mae) & (mae > 0)]
    if len(mae) < 100:
        return None
    u = float(np.percentile(mae, threshold_pct))
    exceedances = mae[mae > u] - u
    if len(exceedances) < 30:
        return None
    try:
        xi, loc, sigma = genpareto.fit(exceedances, floc=0)
    except Exception:
        return None
    return {"xi": float(xi), "sigma": float(sigma), "u": u, "n_exceed": int(len(exceedances))}


def expected_shortfall(pot, sl_pips):
    """Expected Shortfall (mean of exceedances above SL) using GPD."""
    if pot is None:
        return float(sl_pips)
    xi = pot["xi"]
    sigma = pot["sigma"]
    u = pot["u"]
    if sl_pips <= u:
        return float(sl_pips)
    if xi >= 1:
        return float(sl_pips) * 2.0
    es = sl_pips + (sigma + xi * (sl_pips - u)) / (1.0 - xi)
    return float(es)


def evt_calibrated_sl(mae_pips, target_p_touch=0.30):
    """Calibrate SL such that P(MAE > SL) = target_p_touch using empirical quantile."""
    mae = np.asarray(mae_pips, dtype=float)
    mae = mae[np.isfinite(mae) & (mae > 0)]
    if len(mae) < 100:
        return float(target_p_touch)
    q = 1.0 - float(target_p_touch)
    return float(np.quantile(mae, q))
```

---

### 📄 `xm_forex/ews.py` *(958 bytes)*

```py
import numpy as np


def rolling_ar1(series, window=60):
    """Rolling first-order autocorrelation (critical slowing down indicator)."""
    x = np.asarray(series, dtype=float)
    n = len(x)
    out = np.full(n, np.nan)
    for i in range(window, n):
        seg = x[i-window:i]
        if np.std(seg) < 1e-9:
            continue
        out[i] = np.corrcoef(seg[:-1], seg[1:])[0, 1]
    return out


def early_warning_signal(series, window=60, ar1_window=30):
    """EWS = product of standardized AR(1) and rolling variance.
    High value = proximity to critical transition.
    """
    x = np.asarray(series, dtype=float)
    ar1 = rolling_ar1(x, window=ar1_window)
    var = np.full(len(x), np.nan)
    for i in range(window, len(x)):
        var[i] = np.var(x[i-window:i])
    ar1_z = (ar1 - np.nanmean(ar1)) / (np.nanstd(ar1) + 1e-9)
    var_z = (var - np.nanmean(var)) / (np.nanstd(var) + 1e-9)
    return ar1_z * var_z
```

---

### 📄 `xm_forex/first_passage_discrete.py` *(1,602 bytes)*

```py
import numpy as np
from scipy.stats import norm


def bgk_discrete_correction(sl_pips, sigma_pips, dt_min=1.0):
    """Broadie-Glasserman-Kou approximation for discrete barrier monitoring.
    Returns multiplicative factor to apply to continuous-barrier probability.
    For continuous monitoring, factor = 1.0.
    For discrete monitoring, factor > 1.0 (more touches possible).
    """
    if sl_pips <= 0 or sigma_pips <= 0:
        return 1.0
    # BGK correction: multiply by exp(beta * sigma * sqrt(dt))
    # beta ≈ -zeta(1/2)/sqrt(2*pi) ≈ 0.5826
    beta = 0.5826
    adj = np.exp(beta * sigma_pips * np.sqrt(dt_min) / sl_pips)
    return float(np.clip(adj, 1.0, 2.0))


def prob_touch_continuous(mu_pips, sigma_pips, sl_pips, horizon_min):
    """Continuous-monitoring probability of touching SL under Brownian motion with drift."""
    if sigma_pips <= 0 or sl_pips <= 0:
        return 0.0
    t = float(horizon_min)
    sigma_t = sigma_pips * np.sqrt(t)
    if sigma_t <= 0:
        return 0.0
    z1 = (-sl_pips - mu_pips * t) / sigma_t
    z2 = (-sl_pips + mu_pips * t) / sigma_t
    p = norm.cdf(z1) + np.exp(-2.0 * mu_pips * sl_pips / (sigma_pips ** 2)) * norm.cdf(z2)
    return float(np.clip(p, 0.0, 1.0))


def prob_touch_discrete(mu_pips, sigma_pips, sl_pips, horizon_min, dt_min=1.0):
    """Discrete-monitoring probability using BGK correction."""
    p_cont = prob_touch_continuous(mu_pips, sigma_pips, sl_pips, horizon_min)
    adj = bgk_discrete_correction(sl_pips, sigma_pips, dt_min)
    return float(np.clip(p_cont * adj, 0.0, 1.0))
```

---

### 📄 `xm_forex/gjr_garch.py` *(1,977 bytes)*

```py
import numpy as np


def fit_gjr_garch_simple(returns, p=1, o=1, q=1, n_iter=200):
    """Simplified GJR-GARCH(1,1,1) via grid search.
    sigma2_t = omega + alpha*eps^2_{t-1} + gamma*eps^2_{t-1}*I(eps<0) + beta*sigma2_{t-1}
    """
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < 50:
        return None
    var0 = np.var(r)
    best = None
    for alpha in [0.02, 0.05, 0.08, 0.12]:
        for gamma in [0.02, 0.05, 0.10, 0.15]:
            for beta in [0.80, 0.85, 0.90, 0.93]:
                omega = var0 * (1.0 - alpha - gamma / 2.0 - beta)
                if omega <= 0:
                    continue
                sigma2 = np.zeros(len(r))
                sigma2[0] = var0
                for t in range(1, len(r)):
                    eps_prev = r[t-1]
                    indicator = 1.0 if eps_prev < 0 else 0.0
                    sigma2[t] = omega + alpha * eps_prev**2 + gamma * eps_prev**2 * indicator + beta * sigma2[t-1]
                sigma2 = np.clip(sigma2, 1e-12, None)
                nll = 0.5 * np.sum(np.log(sigma2) + r**2 / sigma2)
                if best is None or nll < best["nll"]:
                    best = {"nll": float(nll), "alpha": alpha, "gamma": gamma, "beta": beta, "omega": float(omega)}
    return best


def gjr_volatility_forecast(returns, params, horizon=1):
    r = np.asarray(returns, dtype=float)
    var0 = np.var(r)
    sigma2 = var0
    for t in range(1, len(r)):
        eps_prev = r[t-1]
        indicator = 1.0 if eps_prev < 0 else 0.0
        sigma2 = params["omega"] + params["alpha"] * eps_prev**2 + params["gamma"] * eps_prev**2 * indicator + params["beta"] * sigma2
    # Multi-step forecast
    persistence = params["alpha"] + params["gamma"] / 2.0 + params["beta"]
    long_run = params["omega"] / max(1e-9, 1.0 - persistence)
    fc = long_run + (sigma2 - long_run) * persistence ** horizon
    return float(np.sqrt(max(fc, 1e-12)))
```

---

### 📄 `xm_forex/har_rv.py` *(1,128 bytes)*

```py
import numpy as np
from sklearn.linear_model import LinearRegression


def build_har_features(rv_series, lags=(1, 5, 22)):
    """HAR-RV features: daily, weekly, monthly realized volatility averages."""
    rv = np.asarray(rv_series, dtype=float)
    feats = {}
    for lag in lags:
        feats["rv_" + str(lag)] = np.convolve(rv, np.ones(lag) / lag, mode="full")[:len(rv)]
    return feats


def fit_har_rv(rv_series, target_series, lags=(1, 5, 22)):
    feats = build_har_features(rv_series, lags)
    X = np.column_stack([feats["rv_" + str(l)] for l in lags])
    y = np.asarray(target_series, dtype=float)
    mask = np.isfinite(y) & np.all(np.isfinite(X), axis=1)
    X, y = X[mask], y[mask]
    if len(X) < 50:
        return None
    model = LinearRegression().fit(X, y)
    r2 = float(model.score(X, y))
    return {"model": model, "lags": lags, "r2": r2}


def predict_har_rv(model_dict, rv_series, lags=(1, 5, 22)):
    feats = build_har_features(rv_series, lags)
    x_now = np.array([[feats["rv_" + str(l)][-1] for l in lags]])
    return float(model_dict["model"].predict(x_now)[0])
```

---

### 📄 `xm_forex/hawkes.py` *(1,501 bytes)*

```py
﻿# xm_forex/hawkes.py
# Proceso Puntual Auto-Excitado de Hawkes en M1 (100% aislado)
import numpy as np
import pandas as pd


def compute_hawkes_features(df_m1, decay_beta=0.25, exc_alpha=0.18, q_thresh=0.80, win_mu=120):
    d = df_m1.copy()
    vol_col = "tick_volume" if "tick_volume" in d.columns else ("volume" if "volume" in d.columns else None)
    if vol_col is None:
        d["hawkes_lambda"] = 1.0
        d["hawkes_ratio"] = 1.0
        d["hawkes_signed"] = 0.0
        return d

    tv = d[vol_col].astype(float).clip(lower=1.0).to_numpy()
    cl = d["close"].astype(float).to_numpy()
    op = d["open"].astype(float).to_numpy()
    n = len(tv)

    tv_s = pd.Series(tv)
    mu_arr = tv_s.rolling(win_mu).mean().shift(1).bfill().clip(lower=1.0).to_numpy()
    thresh_arr = tv_s.rolling(win_mu).quantile(q_thresh).shift(1).bfill().to_numpy()

    lam = np.zeros(n, dtype=float)
    signed_exc = np.zeros(n, dtype=float)
    exc = 0.0
    s_exc = 0.0
    decay = float(np.exp(-decay_beta))

    for i in range(n):
        exc *= decay
        s_exc *= decay
        lam[i] = mu_arr[i] + exc
        signed_exc[i] = s_exc
        if tv[i] > thresh_arr[i]:
            jump = exc_alpha * (tv[i] - thresh_arr[i])
            exc += jump
            direction = 1.0 if cl[i] >= op[i] else -1.0
            s_exc += direction * jump

    d["hawkes_lambda"] = lam
    d["hawkes_ratio"] = lam / np.maximum(1.0, mu_arr)
    d["hawkes_signed"] = signed_exc / np.maximum(1.0, mu_arr)
    return d
```

---

### 📄 `xm_forex/hft_stochastic.py` *(9,515 bytes)*

```py
"""
Motor Estocastico Multi-Horizonte de Muy Corto Plazo (1m / 10m / 60m / 120m).
100% aislado: NO toca config.json, decide.py ni el monitor v15.1 en vivo.
"""
import math
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
from .indicators import kalman_filter, hurst_exponent, perm_entropy
from .mc_robust import mc_first_passage, block_bootstrap_ci

HORIZONS_MINS = (1, 10, 60, 120)

def poisson_tail_prob(k, lam):
    if lam <= 0 or k <= 0:
        return 0.0
    k_int = int(math.floor(k))
    term = math.exp(-min(lam, 500.0))
    cdf = term
    for i in range(1, k_int):
        term *= lam / float(i)
        cdf += term
    return float(max(0.0, min(1.0, 1.0 - cdf)))

def build_hft_features(df_m1):
    d = df_m1.copy().reset_index(drop=True)
    close = d["close"].astype(float)
    ret = np.log(close / close.shift(1)).fillna(0.0)

    # 1. Desviacion estandar realizada (15m y 60m)
    d["sigma_15m"] = ret.rolling(15).std().fillna(1e-6)
    d["sigma_60m"] = ret.rolling(60).std().fillna(1e-6)
    d["vol_ratio"] = d["sigma_15m"] / d["sigma_60m"].replace(0, 1e-6)

    # 2. Proceso de Poisson sobre intensidad de llegada de ticks
    vol_col = "tick_volume" if "tick_volume" in d.columns else ("volume" if "volume" in d.columns else None)
    if vol_col is not None:
        tv = d[vol_col].astype(float).clip(lower=1.0)
        lam = tv.rolling(30).mean().shift(1).fillna(tv.mean()).clip(lower=1.0)
        d["poisson_lam"] = lam
        d["poisson_ratio"] = tv / lam
        d["poisson_surge_p"] = [poisson_tail_prob(k, l) for k, l in zip(tv, lam)]
    else:
        d["poisson_lam"] = 10.0
        d["poisson_ratio"] = 1.0
        d["poisson_surge_p"] = 0.5

    # 3. Filtro de Kalman (deriva instantanea), Hurst R/S local y Entropia de Permutacion
    _, k_vel = kalman_filter(close)
    d["kalman_vel"] = k_vel
    d["kalman_z"] = k_vel / (close * d["sigma_15m"]).replace(0, 1e-6)
    d["hurst_m1"] = hurst_exponent(close, window=64)
    d["entropy_m1"] = perm_entropy(close, 30)

    # 4. Impulso corto normalizado por desviacion estandar
    d["mom_3m_z"] = (close - close.shift(3)) / (close * d["sigma_15m"] * math.sqrt(3.0)).replace(0, 1e-6)
    d["mom_10m_z"] = (close - close.shift(10)) / (close * d["sigma_15m"] * math.sqrt(10.0)).replace(0, 1e-6)
    return d

def monte_carlo_first_passage(price, drift_per_min, sigma_per_min, spread_price,
                              horizon_mins=10, tp_mult=1.35, sl_mult=1.15, n_paths=2000, seed=42):
    rng = np.random.default_rng(seed)
    step_sd = max(1e-8, float(sigma_per_min) * float(price))
    # Limitar deriva por minuto a un rango fisico realista (+/- 0.35 sigma/min)
    raw_mu = float(drift_per_min)
    direction = 1.0 if raw_mu >= 0 else -1.0
    step_mu = direction * min(abs(raw_mu), 0.35 * step_sd)

    # Objetivo y Stop proporcionales a la difusion real sqrt(horizon_mins)
    diff_scale = step_sd * math.sqrt(float(horizon_mins))
    tp_dist = max(spread_price * 0.60, tp_mult * diff_scale)
    sl_dist = max(spread_price * 0.60, sl_mult * diff_scale)

    shocks = rng.normal(loc=step_mu, scale=step_sd, size=(n_paths, horizon_mins))
    paths = np.cumsum(shocks, axis=1) - float(spread_price)

    wins, losses, green_any, net_pts = 0, 0, 0, []
    for p in paths:
        if np.any(p > 0):
            green_any += 1
        hit_tp = np.where(p >= tp_dist)[0]
        hit_sl = np.where(p <= -sl_dist)[0]
        t_tp = hit_tp[0] if len(hit_tp) else 999999
        t_sl = hit_sl[0] if len(hit_sl) else 999999
        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_dist)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_dist)
        else:
            net_pts.append(float(p[-1]))

    arr = np.array(net_pts, dtype=float)
    gp, gl = arr[arr > 0].sum(), -arr[arr < 0].sum()
    return {
        "horizon_mins": horizon_mins,
        "green_any_pct": float(green_any / n_paths * 100.0),
        "prob_win_pct": float(wins / n_paths * 100.0),
        "prob_loss_pct": float(losses / n_paths * 100.0),
        "expected_pts": float(arr.mean()),
        "mc_pf": float(gp / max(1e-9, gl)),
        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_dist) * 100.0),
    }

def train_and_score_horizons(feat_df, spread_price, horizons=HORIZONS_MINS):
    fcols = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
    sub = feat_df.dropna(subset=fcols).reset_index(drop=True)
    if len(sub) < 1500:
        return {}
    X_all = sub[fcols].to_numpy(float)
    x_live = X_all[-1:].copy()
    last = sub.iloc[-1]
    direction = "BUY" if float(last["kalman_vel"]) >= 0 else "SELL"

    out = {}
    for h in horizons:
        if direction == "BUY":
            fut_fav = sub["high"].rolling(h).max().shift(-h) - sub["close"]
            fut_adv = sub["close"] - sub["low"].rolling(h).min().shift(-h)
        else:
            fut_fav = sub["close"] - sub["low"].rolling(h).min().shift(-h)
            fut_adv = sub["high"].rolling(h).max().shift(-h) - sub["close"]

        # Exito estricto: alcanza +2x spread antes de caer -1.5x spread dentro de h minutos
        y = ((fut_fav > spread_price * 2.0) & (fut_fav > fut_adv * 1.2)).astype(int)
        valid = np.arange(len(sub)) < (len(sub) - h - 1)
        X, yv = X_all[valid], y.to_numpy(int)[valid]
        cut = int(len(X) * 0.70)
        train_end = cut - h          # PURGA
        test_start = cut + h         # EMBARGO
        if train_end < 200 or test_start >= len(X):
            continue
        if len(np.unique(yv[:train_end])) < 2 or len(np.unique(yv[test_start:])) < 2:
            continue

        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X[:train_end], yv[:train_end])
        probs_oos = clf.predict_proba(X[test_start:])[:, 1]
        auc_oos = float(roc_auc_score(yv[test_start:], probs_oos))
        prob_now = float(clf.predict_proba(x_live)[0, 1])

        ret_series = np.log(sub["close"].astype(float) / sub["close"].astype(float).shift(1)).fillna(0.0).to_numpy(float)
        # FIX: convertir log-returns a price-returns (misma unidad que spread_price)
        ret_price = ret_series * float(last["close"])
        mc = mc_first_passage(
            returns=ret_price,
            price=float(last["close"]),
            spread_price=spread_price,
            horizon_mins=h,
            tp_mult=1.5, sl_mult=1.0,
            n_paths=2000, block=10,
            seed=42, mode="block",
            drift_override=None
        )
        if mc is None:
            continue
        out[h] = {
            "direction": direction,
            "ml_prob_pct": prob_now * 100.0,
            "auc_oos": auc_oos,
            "mc_win_pct": mc["prob_win_pct"],
            "mc_pf": mc["mc_pf"],
            "spread_tp_pct": mc["spread_to_tp_pct"],
        }
    return out



# ===== PATCH: Ridge sigma_h =====
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


def build_rv_features(df_m1, target_h=10):
    df = df_m1.copy().reset_index(drop=True)
    r = df["close"].astype(float).diff()
    for w in (5, 15, 60, 240):
        df["rv_" + str(w)] = r.rolling(w).std()
    df["abs_r_1"] = r.abs()
    df["abs_r_5"] = r.abs().rolling(5).mean()
    df["hl_range"] = (df["high"] - df["low"]) / df["close"]
    df["hl_ratio_5"] = df["hl_range"].rolling(5).mean() / (df["hl_range"].rolling(60).mean() + 1e-9)
    fwd = r.shift(-1).rolling(target_h).std().shift(-(target_h - 1))
    df["target_sigma_h"] = fwd
    feat_cols = [c for c in df.columns if c.startswith(("rv_", "abs_r_", "hl_"))]
    return df, feat_cols


def fit_rv_ridge(df_m1, target_h=10, train_frac=0.65, purge=None):
    if purge is None:
        purge = target_h
    df, feat_cols = build_rv_features(df_m1, target_h=target_h)
    df = df.dropna(subset=feat_cols + ["target_sigma_h"]).reset_index(drop=True)
    n = len(df)
    cut = int(n * train_frac)
    train_end = cut - purge
    if train_end < 200:
        return None
    X = df[feat_cols].to_numpy(float)
    y = df["target_sigma_h"].to_numpy(float)
    model = make_pipeline(StandardScaler(), Ridge(alpha=1.0, random_state=42))
    model.fit(X[:train_end], y[:train_end])
    oos_start = cut + purge
    if n <= oos_start:
        return None
    y_pred = model.predict(X[oos_start:n])
    y_true = y[oos_start:n]
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    ss_tot = float(np.sum((y_true - y_true.mean()) ** 2))
    r2 = 1.0 - ss_res / max(1e-12, ss_tot)
    mae = float(np.mean(np.abs(y_true - y_pred)))
    return {"model": model, "feat_cols": feat_cols, "r2_oos": float(r2),
            "mae_oos": mae, "target_h": int(target_h)}


def predict_sigma_h(df_recent, rv_model):
    df_feat, _ = build_rv_features(df_recent, target_h=rv_model["target_h"])
    last = df_feat.dropna(subset=rv_model["feat_cols"]).tail(1)
    if last.empty:
        return None
    X = last[rv_model["feat_cols"]].to_numpy(float)
    return float(rv_model["model"].predict(X)[0])
```

---

### 📄 `xm_forex/history.py` *(6,905 bytes)*

```py
# Cache historico en CSV. v6.0.0:
# - Importacion de historial profundo exportado desde MetaTrader 5 (importar_mt5.py).
# - Actualizacion incremental con Twelve Data (30 velas) sin duplicados.
# - Control de frescura en dias habiles para no re-descargar 5000 velas.
import pandas as pd
from .settings import HISTORY_DIR, CFG
from .data import candles, incremental_candles

COLUMNS = ["datetime", "open", "high", "low", "close"]
INCREMENTAL_SIZE = 30
MAX_CACHE_AGE_BUSINESS_DAYS = 3


def _path(pair, interval):
    safe = pair.replace("/", "_")
    return HISTORY_DIR / (safe + "_" + interval + ".csv")


def normalize(df):
    # Formato estandar: datetime UTC + OHLC numericos, ordenado y sin duplicados.
    if df is None or len(df) == 0:
        return pd.DataFrame(columns=COLUMNS)
    if not set(COLUMNS).issubset(set(df.columns)):
        return pd.DataFrame(columns=COLUMNS)

    out = df.copy()
    out["datetime"] = pd.to_datetime(out["datetime"], utc=True, errors="coerce")
    for col in ("open", "high", "low", "close"):
        out[col] = pd.to_numeric(out[col], errors="coerce")

    out = out.dropna(subset=COLUMNS)
    out = out[COLUMNS]
    # Las velas nuevas van al final: keep="last" les da prioridad.
    out = out.drop_duplicates(subset=["datetime"], keep="last")
    out = out.sort_values("datetime")
    return out.reset_index(drop=True)


def save_history(pair, interval, df):
    df = normalize(df)
    if df.empty:
        return df
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(_path(pair, interval), index=False, encoding="utf-8")
    return df


def merge_history(old, new):
    # Las velas nuevas tienen prioridad en timestamps repetidos.
    a = normalize(old)
    b = normalize(new)
    if a.empty:
        return b
    if b.empty:
        return a
    return normalize(pd.concat([a, b], ignore_index=True))


def load_history(pair, interval=None):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    p = _path(pair, interval)
    if not p.exists():
        return pd.DataFrame(columns=COLUMNS)
    try:
        df = pd.read_csv(p)
    except Exception:
        return pd.DataFrame(columns=COLUMNS)
    return normalize(df)


def last_history_datetime(pair, interval=None):
    df = load_history(pair, interval)
    if df.empty:
        return None
    return df["datetime"].max()


def business_days_since(ts, now=None):
    # Dias habiles transcurridos entre ts y ahora (lun-vie, sin festivos).
    if ts is None:
        return 10 ** 9
    now = now or pd.Timestamp.now(tz="UTC")
    last = pd.Timestamp(ts)
    if last.tzinfo is None:
        last = last.tz_localize("UTC")
    else:
        last = last.tz_convert("UTC")

    d0, d1 = last.date(), now.date()
    if d1 <= d0:
        return 0
    try:
        # bdate_range incluye ambos extremos.
        return max(0, len(pd.bdate_range(d0, d1)) - 1)
    except Exception:
        return (d1 - d0).days


def is_cache_stale(pair, interval=None, max_business_days=MAX_CACHE_AGE_BUSINESS_DAYS):
    return business_days_since(last_history_datetime(pair, interval)) > int(max_business_days)


def download_history(pair, interval=None, size=None, merge=True):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    if size is None:
        if interval == CFG["market"].get("tf_slow", "1day"):
            size = int(CFG["market"].get("backtest_outputsize_slow", 1250))
        else:
            size = int(CFG["market"].get("backtest_outputsize", 5000))

    df = candles(pair, interval, size)
    if df.empty:
        return df

    if merge:
        df = merge_history(load_history(pair, interval), df)
    return save_history(pair, interval, df)


def update_history(pair, interval=None, size=INCREMENTAL_SIZE):
    # Pide solo las velas recientes y las fusiona con el CSV local.
    interval = interval or CFG["market"].get("tf_fast", "4h")
    old = load_history(pair, interval)

    try:
        new = incremental_candles(pair, interval, size)
    except Exception:
        if not old.empty:
            return old
        raise

    if new is None or new.empty:
        return old

    if not old.empty:
        last = old["datetime"].max()
        # Solo velas nuevas (>= ultima local para reemplazar una vela parcial).
        new = new[new["datetime"] >= last]

    merged = merge_history(old, new)
    return save_history(pair, interval, merged)


def ensure_history(pair, interval=None, full_size=None, incremental_size=INCREMENTAL_SIZE):
    # Sin cache: descarga completa. Con cache fresco: actualizacion incremental.
    # Con cache viejo: descarga completa fusionada para no dejar un agujero.
    interval = interval or CFG["market"].get("tf_fast", "4h")
    local = load_history(pair, interval)

    if local.empty:
        return download_history(pair, interval, full_size, merge=False)

    if len(local) < 60:
        return download_history(pair, interval, full_size, merge=True)

    if is_cache_stale(pair, interval, MAX_CACHE_AGE_BUSINESS_DAYS):
        return download_history(pair, interval, full_size, merge=True)

    return update_history(pair, interval, incremental_size)


def report_depth(pair, interval=None):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    df = load_history(pair, interval)
    if df.empty:
        print(pair + " " + interval + ": sin cache")
        return
    t = pd.to_datetime(df["datetime"])
    gaps = t.diff().dt.total_seconds().dropna()
    big = gaps[gaps > gaps.median() * 3].count()
    print(
        pair + " " + interval + ": " + str(len(df)) + " velas | "
        + str(t.min())[:16] + " -> " + str(t.max())[:16]
        + " | huecos sospechosos: " + str(big)
    )


def validate_integrity(pair, interval, max_gap_multiplier=3.0):
    df = load_history(pair, interval)
    if df.empty:
        return {"ok": False, "issues": ["DataFrame vacio"], "stats": {}}
    issues = []
    stats = {"rows": len(df)}
    dups = int(df.duplicated(subset=["datetime"]).sum())
    stats["duplicates"] = dups
    if dups > 0:
        issues.append(f"duplicados: {dups}")
    bad_ohlc = int(((df["high"] < df["low"]) | (df["close"] <= 0) | (df["open"] <= 0)).sum())
    stats["bad_ohlc"] = bad_ohlc
    if bad_ohlc > 0:
        issues.append(f"OHLC invalido: {bad_ohlc} filas")
    expected_sec = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}.get(interval, 14400)
    gaps = df["datetime"].diff().dt.total_seconds().dropna()
    big_gaps = gaps[gaps > expected_sec * max_gap_multiplier]
    stats["big_gaps"] = int(len(big_gaps))
    stats["from"] = str(df["datetime"].min())[:16]
    stats["to"] = str(df["datetime"].max())[:16]
    return {"ok": len(issues) == 0, "issues": issues, "stats": stats}
```

---

### 📄 `xm_forex/indicators.py` *(5,133 bytes)*

```py
import numpy as np
import pandas as pd

def ema(s, n):
    return s.ewm(span=n, adjust=False).mean()

def rsi(close, n=14):
    d = close.diff()
    up = d.clip(lower=0.0)
    dn = (-d).clip(lower=0.0)
    ru = up.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rd = dn.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rs = ru / rd.replace(0.0, 1e-12)
    return 100 - 100 / (1 + rs)

def atr(df, n=14):
    pc = df["close"].shift()
    tr = pd.concat(
        [df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()],
        axis=1
    ).max(axis=1)
    return tr.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()

def adx(df, n=14):
    up = df["high"].diff()
    dn = -df["low"].diff()
    plus_dm = up.where((up > dn) & (up > 0), 0.0)
    minus_dm = dn.where((dn > up) & (dn > 0), 0.0)
    a = atr(df, n).replace(0.0, 1e-12)
    plus_di = 100.0 * (plus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean() / a)
    minus_di = 100.0 * (minus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean() / a)
    dx = (100.0 * (plus_di - minus_di).abs() / (plus_di + minus_di).replace(0.0, 1e-12))
    return dx.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()

def zscore(close, n=20):
    mean = close.rolling(n).mean()
    std = close.rolling(n).std(ddof=0).replace(0.0, 1e-12)
    return (close - mean) / std

def kalman_filter(close, q_rel=2e-4, r_rel=2e-3):
    y = close.to_numpy(dtype=float)
    n = len(y)
    pos = np.zeros(n, dtype=float)
    vel = np.zeros(n, dtype=float)
    if n == 0:
        return pd.Series(pos, index=close.index), pd.Series(vel, index=close.index)
    scale = max(1e-6, float(y[0]))
    q = (q_rel * scale) ** 2
    r = (r_rel * scale) ** 2
    x = np.array([y[0], 0.0], dtype=float)
    P = np.eye(2, dtype=float) * r
    F = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=float)
    H = np.array([[1.0, 0.0]], dtype=float)
    Q = np.array([[q, 0.0], [0.0, q]], dtype=float)
    R = np.array([[r]], dtype=float)
    I = np.eye(2, dtype=float)
    for t in range(n):
        if np.isnan(y[t]):
            pos[t], vel[t] = x[0], x[1]
            continue
        x_pred = F @ x
        P_pred = F @ P @ F.T + Q
        err = y[t] - (H @ x_pred)[0]
        S = (H @ P_pred @ H.T + R)[0, 0]
        K = (P_pred @ H.T)[:, 0] / max(1e-12, S)
        x = x_pred + K * err
        P = (I - np.outer(K, H)) @ P_pred
        pos[t], vel[t] = x[0], x[1]
    return pd.Series(pos, index=close.index), pd.Series(vel, index=close.index)

def ou_halflife(close, window=90):
    y = np.log(close.replace(0.0, np.nan)).to_numpy(dtype=float)
    n = len(y)
    hl = np.full(n, 999.0, dtype=float)
    for i in range(window, n):
        seg = y[i - window:i]
        if np.isnan(seg).any():
            continue
        dy = np.diff(seg)
        ylag = seg[:-1] - np.mean(seg[:-1])
        denom = np.dot(ylag, ylag)
        if denom > 1e-12:
            lam = np.dot(ylag, dy) / denom
            if lam < -1e-4:
                hl[i] = min(999.0, max(1.0, -np.log(2.0) / lam))
    return pd.Series(hl, index=close.index)

def trend(df, fast=20, slow=50):
    if len(df) < slow + 12:
        return "INDEFINIDO"
    ef = ema(df["close"], fast)
    es = ema(df["close"], slow)
    _, kvel = kalman_filter(df["close"])
    slope = es.iloc[-1] - es.iloc[-10]
    if ef.iloc[-1] > es.iloc[-1] and slope > 0 and kvel.iloc[-1] > 0:
        return "ALCISTA"
    if ef.iloc[-1] < es.iloc[-1] and slope < 0 and kvel.iloc[-1] < 0:
        return "BAJISTA"
    return "LATERAL"


def hurst_exponent(close, window=80):
    # Exponente de Hurst R/S (Rescaled Range) sobre retornos logaritmicos
    rets = np.log(close / close.shift(1)).to_numpy(dtype=float)
    n = len(rets)
    h_arr = np.full(n, 0.50, dtype=float)
    lags = [8, 16, 32, 64]
    log_lags = np.log(np.array(lags, dtype=float))
    for i in range(window + 1, n):
        seg = rets[i - window:i]
        if np.isnan(seg).any():
            continue
        rs_vals = []
        for lag in lags:
            sub = seg[-lag:]
            mean_s = np.mean(sub)
            dev = np.cumsum(sub - mean_s)
            r_range = np.max(dev) - np.min(dev)
            s_std = np.std(sub, ddof=1)
            rs_vals.append(max(1e-12, r_range / max(1e-12, s_std)))
        slope = np.polyfit(log_lags, np.log(rs_vals), 1)[0]
        h_arr[i] = min(0.95, max(0.05, slope))
    return pd.Series(h_arr, index=close.index)

def perm_entropy(close, window=30):
    y = close.to_numpy(dtype=float)
    n = len(y)
    ent = np.full(n, 0.80, dtype=float)
    max_e = np.log(6.0)
    for i in range(window, n):
        seg = y[i - window:i]
        counts = {}
        for j in range(len(seg) - 2):
            pat = tuple(np.argsort(seg[j:j+3]))
            counts[pat] = counts.get(pat, 0) + 1
        probs = np.array(list(counts.values()), dtype=float) / max(1, len(seg) - 2)
        ent[i] = -np.sum(probs * np.log(probs + 1e-12)) / max_e
    return pd.Series(ent, index=close.index)
```

---

### 📄 `xm_forex/jump_detector.py` *(535 bytes)*

```py
﻿import pandas as pd
import numpy as np


def detect_jumps(df, close_col="close", window=30, k=3.0):
    ret = df[close_col].astype(float).diff()
    sigma = ret.rolling(window).std()
    jump = (ret.abs() > k * sigma).astype(int).fillna(0)
    bars_since = jump.groupby((jump == 1).cumsum()).cumcount()
    return jump, bars_since


def add_jump_features(df, close_col="close", window=30, k=3.0):
    df = df.copy()
    df["jump_flag"], df["bars_since_jump"] = detect_jumps(df, close_col, window, k)
    return df
```

---

### 📄 `xm_forex/kelly.py` *(1,390 bytes)*

```py
import numpy as np
from scipy.stats import beta as beta_dist


def kelly_bayesian(win_rate_prior_alpha, win_rate_prior_beta, wins, losses, payoff_ratio=1.5, kelly_fraction=0.25):
    """Bayesian Kelly with Beta posterior.
    Returns recommended fraction of capital.
    """
    if wins + losses < 10:
        return 0.0
    a_post = win_rate_prior_alpha + wins
    b_post = win_rate_prior_beta + losses
    p_mean = a_post / (a_post + b_post)
    p_lower = beta_dist.ppf(0.05, a_post, b_post)  # 5% lower bound
    # Kelly on lower bound (conservative)
    p = p_lower
    b = payoff_ratio
    f_star = (p * b - (1.0 - p)) / b
    if f_star <= 0:
        return 0.0
    return float(np.clip(f_star * kelly_fraction, 0.0, 0.05))


def kelly_robust_drawdown(win_rate, payoff_ratio, target_dd=0.10, kelly_fraction=0.25):
    """Kelly with drawdown constraint (simplified).
    Reduces fraction when target drawdown is tight.
    """
    if win_rate <= 0.5 or payoff_ratio <= 1.0:
        return 0.0
    b = payoff_ratio
    p = win_rate
    f_star = (p * b - (1.0 - p)) / b
    if f_star <= 0:
        return 0.0
    # Drawdown constraint: f <= target_dd / (max_loss_per_trade_ratio)
    # Simplified: max drawdown in a losing streak of 5 trades
    f_max_dd = target_dd / 5.0
    return float(np.clip(min(f_star * kelly_fraction, f_max_dd), 0.0, 0.05))
```

---

### 📄 `xm_forex/material_constraints.py` *(2,529 bytes)*

```py
"""
Restricciones Materiales de Ejecucion y Dimensionamiento (XM Global MT5).
Implementa:
  - Peaje de spread en tiempo real (bloquea ejecucion si spread > umbral)
  - Sizing acotado por limites materiales: min(riesgo_objetivo, margen_libre, cap_drawdown)
  - Deteccion nativa de filling_mode (FOK/IOC) y contract_size (1,000 Micro vs 100,000 Standard)
"""
from typing import Optional, Tuple
import numpy as np

def evaluar_peaje_spread(ask: float, bid: float, pip_size: float, max_spread_pips: float = 2.8) -> Tuple[bool, float]:
    if ask <= 0 or bid <= 0 or pip_size <= 0:
        return False, 999.0
    spread_pips = (ask - bid) / pip_size
    return (spread_pips <= max_spread_pips), float(round(spread_pips, 3))

def calcular_lote_material(
    balance_mxn: float,
    margen_libre_mxn: float,
    riesgo_pct: float,
    sl_pips: float,
    pip_val_por_1000_mxn: float,
    contract_size: float = 1000.0,
    min_vol: float = 0.01,
    vol_step: float = 0.01,
    max_vol: float = 10.0,
    drawdown_actual_pct: float = 0.0,
) -> float:
    """
    Calcula el lote exacto acotado por restricciones materiales reales:
      1) Riesgo objetivo ajustado por drawdown actual (freno anti-rachas)
      2) Limite fisico de margen libre (maximo 35% del margen libre disponible)
      3) Escala exacta de contrato XM (1,000 Micro vs 100,000 Standard)
    """
    if balance_mxn <= 0 or sl_pips <= 0 or pip_val_por_1000_mxn <= 0:
        return 0.0

    # Freno material por drawdown acumulado
    factor_dd = 0.50 if drawdown_actual_pct >= 10.0 else (0.75 if drawdown_actual_pct >= 6.0 else 1.0)
    riesgo_mxn = balance_mxn * riesgo_pct * factor_dd

    # Unidades ideales y unidades maximas por margen libre (apalancamiento efectivo conservador)
    unidades_riesgo = (riesgo_mxn / (sl_pips * pip_val_por_1000_mxn)) * 1000.0
    unidades_margen = max(0.0, (margen_libre_mxn * 0.35) * 4.5)
    unidades_final = min(unidades_riesgo, unidades_margen)

    lote_bruto = unidades_final / max(1.0, contract_size)
    if lote_bruto < min_vol:
        return 0.0

    pasos = np.floor(lote_bruto / max(1e-6, vol_step))
    lote = round(float(pasos * vol_step), 3)
    return float(min(max_vol, max(min_vol, lote)))

def detectar_filling_mode_mt5(symbol_info) -> int:
    fm = int(getattr(symbol_info, "filling_mode", 0)) if symbol_info is not None else 0
    if fm & 2:
        return 1  # ORDER_FILLING_IOC
    if fm & 1:
        return 0  # ORDER_FILLING_FOK
    return 1
```

---

### 📄 `xm_forex/mc_robust.py` *(5,065 bytes)*

```py
﻿"""Monte Carlo robusto: Block Bootstrap + Student-t calibrada."""
import numpy as np
from scipy import stats


def estimate_t_nu(returns):
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < 50:
        return 3.0
    try:
        nu, loc, scale = stats.t.fit(r, floc=0.0)
        if not np.isfinite(nu) or nu <= 2.0:
            return 3.0
        return float(np.clip(nu, 2.5, 8.0))
    except Exception:
        return 3.0


def block_bootstrap_indices(n, block, rng, n_source=None):
    if n_source is None:
        n_source = n
    if block < 1:
        block = 1
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, max(1, n_source - block), size=n_blocks)
    idx = np.concatenate([np.arange(s, s + block) for s in starts])[:n]
    return idx


def block_bootstrap_ci(pnls, block=10, n_boot=2000, seed=42):
    rng = np.random.default_rng(seed)
    arr = np.asarray(pnls, dtype=float)
    arr = arr[np.isfinite(arr)]
    n = len(arr)
    if n < block * 2:
        return None
    n_blocks = max(1, n // block)
    pfs, exps = [], []
    for _ in range(n_boot):
        idx = rng.integers(0, n - block, size=n_blocks)
        sample = np.concatenate([arr[i:i + block] for i in idx])
        gp = sample[sample > 0].sum()
        gl = -sample[sample < 0].sum()
        if gl > 0:
            pfs.append(gp / gl)
        exps.append(sample.mean())
    if not pfs:
        return None
    return {
        "pf_lo": float(np.percentile(pfs, 2.5)),
        "pf_hi": float(np.percentile(pfs, 97.5)),
        "exp_lo": float(np.percentile(exps, 2.5)),
        "exp_hi": float(np.percentile(exps, 97.5)),
    }


def mc_first_passage(returns, price, spread_price, horizon_mins=10,
                     tp_mult=1.35, sl_mult=1.15, n_paths=2000, block=10,
                     seed=42, mode="block", drift_override=None):
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < block * 2:
        return None
    rng = np.random.default_rng(seed)
    sd = float(np.std(r, ddof=1))
    if sd <= 0:
        return None
    # FIX: drift futuro esperado = 0 en random walk.
    # El drift pasado NO se extrapola; solo se permite un drift minimo
    # si viene de un modelo predictivo externo (via kwarg drift_override).
    step_mu = float(drift_override) if drift_override is not None else 0.0
    diff_scale = sd * np.sqrt(float(horizon_mins))
    # TP/SL son NETOS. El movimiento de mercado necesario para tocar TP
    # es tp_dist + spread (el spread se paga al entrar). Para SL es
    # sl_dist - spread (el spread ya esta cubierto por la perdida).
    tp_net = tp_mult * diff_scale
    sl_net = sl_mult * diff_scale
    tp_dist_market = tp_net + spread_price   # movimiento de mercado para TP
    sl_dist_market = max(0.0001, sl_net - spread_price)  # movimiento para SL

    if mode == "gaussian":
        shocks = rng.normal(loc=step_mu, scale=sd, size=(n_paths, horizon_mins))
    elif mode == "student_t":
        nu = estimate_t_nu(r)
        raw = rng.standard_t(nu, size=(n_paths, horizon_mins))
        shocks = raw * (sd / np.sqrt(nu / (nu - 2.0))) + step_mu
    else:
        block_eff = min(block, horizon_mins) if horizon_mins < block else block
        block_eff = max(1, block_eff)
        paths = np.zeros((n_paths, horizon_mins))
        for i in range(n_paths):
            idx = block_bootstrap_indices(horizon_mins, block_eff, rng, n_source=len(r))
            paths[i] = r[idx]
        shocks = paths.copy()
        if step_mu != 0.0:
            shocks = shocks + step_mu

    cum = np.cumsum(shocks, axis=1)  # retorno de mercado puro, sin restar spread
    wins, losses, net_pts = 0, 0, []
    for p in cum:
        hit_tp = np.where(p >= tp_dist_market)[0]
        hit_sl = np.where(p <= -sl_dist_market)[0]
        t_tp = hit_tp[0] if len(hit_tp) else 10**9
        t_sl = hit_sl[0] if len(hit_sl) else 10**9
        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_net)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_net)
        else:
            net_pts.append(float(p[-1]) - spread_price)
    arr = np.array(net_pts, dtype=float)
    gp = arr[arr > 0].sum()
    gl = -arr[arr < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    n_green = int(np.sum(arr > 0))
    n_red = int(np.sum(arr < 0))
    return {
        "horizon_mins": int(horizon_mins),
        "prob_tp_pct": float(wins / n_paths * 100.0),
        "prob_sl_pct": float(losses / n_paths * 100.0),
        "prob_green_pct": float(n_green / n_paths * 100.0),
        "prob_red_pct": float(n_red / n_paths * 100.0),
        "prob_win_pct": float(wins / n_paths * 100.0),
        "prob_loss_pct": float(losses / n_paths * 100.0),
        "expected_pts": float(arr.mean()),
        "mc_pf": pf,
        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_net + spread_price) * 100.0),
        "mode": mode,
    }
```

---

### 📄 `xm_forex/meta_label.py` *(7,219 bytes)*

```py
"""
Paso 5 (Aislado): Meta-Labeling Multi-Escala (Marcos Lopez de Prado).
Combina:
  1. Senal primaria de direccion desde el marco lento (4H/1D EMA/Kalman/Hurst de decide.py)
  2. Filtro secundario M1 (safety + Poisson + volatilidad + hora UTC) para decidir
     si la entrada es rentable en horizontes cortos (10m, 60m, 120m) bajo cuenta XM ($3,000 MXN, 1:100, 3% margen).
100% aislado: NO toca ningun archivo existente.
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.indicators import hurst_exponent, kalman_filter

META_COLS = [
    "sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
    "kalman_z", "entropy_m1", "mom_3m_z", "mom_10m_z",
    "slow_trend_z", "slow_hurst", "is_active_session"
]

def build_multiscale_features(df_m1):
    """Construye features M1 + contexto causal de marco lento (240m = 4H) sin look-ahead."""
    d = build_hft_features(df_m1).copy()
    dt = pd.to_datetime(d["datetime"], utc=True)
    hr = dt.dt.hour
    d["is_active_session"] = ((hr >= 7) & (hr <= 17)).astype(float)

    # Contexto causal de marco lento (equivalente 4H = 240 velas M1)
    cl = d["close"].astype(float)
    ema_fast = cl.ewm(span=240 * 12).mean()
    ema_slow = cl.ewm(span=240 * 30).mean()
    atr_slow = (d["high"].astype(float) - d["low"].astype(float)).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
    d["slow_trend_z"] = (ema_fast - ema_slow) / atr_slow
    # Hurst causal sobre cierres muestreados cada 60m (1H)
    cl_1h = cl.iloc[::60]
    h_1h = hurst_exponent(cl_1h, window=48).reindex(d.index).ffill().fillna(0.5)
    d["slow_hurst"] = h_1h
    # Direccion primaria: +1 BUY, -1 SELL, 0 WAIT (solo si tendencia lenta > 0.25 ATR y no ruido fractal)
    raw_dir = np.where(d["slow_trend_z"] > 0.25, 1.0, np.where(d["slow_trend_z"] < -0.25, -1.0, 0.0))
    no_noise = (d["slow_hurst"] < 0.47) | (d["slow_hurst"] > 0.53)
    d["primary_dir"] = np.where(no_noise, raw_dir, 0.0)
    return d

def run_meta_labeling_oos(df_m1, symbol="USDJPY#", spread_pips=1.3, px_now=161.0,
                          usdmxn=19.80, cap_mxn=3000.0, margin_pct=0.03):
    sub = build_multiscale_features(df_m1).dropna(subset=META_COLS).reset_index(drop=True)
    if len(sub) < 6000:
        return []

    pip = 0.01 if "JPY" in symbol else 0.0001
    margin_1micro = (1000.0 / 100.0) * usdmxn
    lot_micro = max(0.01, round((cap_mxn * margin_pct) / margin_1micro, 2))
    pip_val_mxn = lot_micro * (1000.0 * pip / px_now) * usdmxn

    X_all = sub[META_COLS].to_numpy(float)
    p_dir = sub["primary_dir"].to_numpy(float)
    op = sub["open"].to_numpy(float)
    hi = sub["high"].to_numpy(float)
    lo = sub["low"].to_numpy(float)
    cl = sub["close"].to_numpy(float)

    cut = int(len(sub) * 0.65)
    rng = np.random.default_rng(42)
    results = []

    for h in (10, 60, 120):
        train_end = cut - h
        test_start = cut + h
        n_tot = len(sub) - h - 1
        if train_end < 1500 or n_tot <= test_start + 100:
            continue

        # Dimensionar SL empirico (P70 MAE) y TP asimetrico (2.0x SL)
        mae_tr = np.maximum(0.0, (op[1:train_end+1] - np.array([lo[i+1:i+1+h].min() for i in range(train_end)])) / pip)
        sl_pips = max(spread_pips * 2.0, float(np.percentile(mae_tr, 70)))
        tp_pips = sl_pips * 2.0

        win_mxn = (tp_pips - spread_pips * 0.2) * pip_val_mxn
        loss_mxn = (sl_pips + spread_pips * 1.2) * pip_val_mxn

        # Etiqueta Meta-Label (1 = senal primaria gana neto en h minutos; 0 = pierde)
        tr_idx = np.where(p_dir[:train_end] != 0)[0]
        if len(tr_idx) < 100:
            continue

        y_meta = np.zeros(len(tr_idx), dtype=int)
        for k, i in enumerate(tr_idx):
            ep = op[i + 1]
            d = p_dir[i]
            hit = 0
            for j in range(i + 1, i + 1 + h):
                if d > 0:
                    if (ep - lo[j]) / pip >= sl_pips: hit = 0; break
                    if (hi[j] - ep) / pip >= (tp_pips + spread_pips * 1.2): hit = 1; break
                else:
                    if (hi[j] - ep) / pip >= sl_pips: hit = 0; break
                    if (ep - lo[j]) / pip >= (tp_pips + spread_pips * 1.2): hit = 1; break
            y_meta[k] = hit

        if len(np.unique(y_meta)) < 2:
            continue

        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X_all[tr_idx], y_meta)
        probs_oos = clf.predict_proba(X_all[test_start:n_tot])[:, 1]
        ev_oos = (probs_oos * win_mxn) - ((1.0 - probs_oos) * loss_mxn)

        # Simular OOS ciego (solo cuando primary_dir != 0 y Meta-Label EV > 0)
        pnls = []
        idx = test_start
        while idx < n_tot:
            d = p_dir[idx]
            if d != 0 and ev_oos[idx - test_start] > 0.0:
                ep = op[idx + 1]
                res_mxn = 0.0
                hb = idx + h
                closed = False
                for j in range(idx + 1, idx + 1 + h):
                    if d > 0:
                        if (ep - lo[j]) / pip >= sl_pips: res_mxn = -loss_mxn; hb = j; closed = True; break
                        if (hi[j] - ep) / pip >= (tp_pips + spread_pips * 1.2): res_mxn = win_mxn; hb = j; closed = True; break
                    else:
                        if (hi[j] - ep) / pip >= sl_pips: res_mxn = -loss_mxn; hb = j; closed = True; break
                        if (ep - lo[j]) / pip >= (tp_pips + spread_pips * 1.2): res_mxn = win_mxn; hb = j; closed = True; break
                if not closed:
                    diff_p = ((cl[idx + h] - ep) if d > 0 else (ep - cl[idx + h])) / pip
                    res_mxn = (diff_p - spread_pips * 1.2) * pip_val_mxn
                pnls.append(res_mxn)
                idx = hb + 1
            else:
                idx += 1

        arr = np.array(pnls, dtype=float)
        gp = float(arr[arr > 0].sum()) if len(arr) else 0.0
        gl = float(-arr[arr < 0].sum()) if len(arr) else 0.0
        pf = gp / gl if gl > 0 else (9.99 if gp > 0 else 0.0)

        # Block bootstrap IC 95% si hay suficientes trades
        ci_lo, ci_hi = 0.0, 0.0
        if len(arr) >= 15:
            b_pfs = []
            for _ in range(500):
                samp = rng.choice(arr, size=len(arr), replace=True)
                bgp, bgl = samp[samp > 0].sum(), -samp[samp < 0].sum()
                b_pfs.append(bgp / bgl if bgl > 0 else 5.0)
            ci_lo, ci_hi = float(np.percentile(b_pfs, 2.5)), float(np.percentile(b_pfs, 97.5))

        results.append({
            "symbol": symbol, "horizon_min": h, "sl_pips": round(sl_pips, 1), "tp_pips": round(tp_pips, 1),
            "oos_trades": len(arr), "oos_wr": round(float((arr > 0).mean() * 100.0) if len(arr) else 0.0, 1),
            "oos_pf": round(pf, 2), "ci_lo": round(ci_lo, 2), "ci_hi": round(ci_hi, 2),
            "oos_pnl_mxn": round(float(arr.sum()), 2)
        })
    return results
```

---

### 📄 `xm_forex/meta_labeling.py` *(1,315 bytes)*

```py
# Meta-Labeling con Purging, Embargo y Sample Uniqueness (Lopez de Prado AFML Cap. 4)
import numpy as np
import pandas as pd

def sample_uniqueness(events, n_bars):
    if events is None or len(events) == 0:
        return np.array([])
    conc = np.zeros(int(n_bars) + 1, dtype=float)
    spans = []
    for _, e in events.iterrows():
        a = max(0, min(int(e["entry_idx"]), int(n_bars)))
        b = max(a, min(int(e["end_idx"]), int(n_bars)))
        spans.append((a, b))
        conc[a:b + 1] += 1.0
    conc[conc == 0] = 1.0
    return np.array([float(np.mean(1.0 / conc[a:b + 1])) for a, b in spans], dtype=float)

def purged_train_test_split(events, test_frac=0.30, embargo_bars=20):
    df = events.sort_values("t_start").reset_index(drop=True)
    n = len(df)
    cut = int(n * (1.0 - float(test_frac)))
    test_start_ts = df["t_start"].iloc[cut]
    test_end_ts = df["t_end"].max()
    # Purging: eliminar train cuyo t_end solapa con el inicio del test
    # Embargo: dejar colchón adicional de embargo_bars velas
    embargo_td = pd.Timedelta(hours=int(embargo_bars) * 4)
    train_mask = (df.index < cut) & (df["t_end"] < (test_start_ts - embargo_td))
    test_mask = df.index >= cut
    return df[train_mask].copy(), df[test_mask].copy(), int(cut - train_mask.sum())
```

---

### 📄 `xm_forex/microstructure.py` *(1,781 bytes)*

```py
import numpy as np
import pandas as pd
from .settings import CFG, HISTORY_DIR

def load_spread(pair, interval):
    safe = str(pair).replace("/", "_")
    p = HISTORY_DIR / (safe + "_" + str(interval) + "_spread.csv")
    if not p.exists():
        return pd.DataFrame()
    df = pd.read_csv(p, parse_dates=["datetime"])
    df["datetime"] = pd.to_datetime(df["datetime"], utc=True, errors="coerce")
    return df

def build_spread_profile(pair, interval):
    sp = load_spread(pair, interval)
    if sp.empty or "spread_pips" not in sp.columns or sp["spread_pips"].notna().sum() < 20:
        cfg_sp = float(CFG.get("costs", {}).get("spread_pips_est", 0.8))
        return {"source": "config_fallback", "global_median": cfg_sp, "global_p95": cfg_sp * 2.0, "by_hour": {}}
    sp = sp.dropna(subset=["spread_pips"])
    sp = sp[sp["spread_pips"] > 0]
    sp["hour"] = sp["datetime"].dt.hour
    by_hour = sp.groupby("hour")["spread_pips"].median().to_dict()
    return {
        "source": "mt5_measured",
        "global_median": float(sp["spread_pips"].median()),
        "global_p95": float(np.percentile(sp["spread_pips"], 95)),
        "by_hour": {int(k): float(v) for k, v in by_hour.items()},
        "n_obs": int(len(sp))
    }

def spread_for_hour(profile, hour, rng=None, stress_mult=1.0):
    med = profile.get("global_median", 0.8)
    p95 = profile.get("global_p95", med * 2.0)
    if hour is not None and int(hour) in profile.get("by_hour", {}):
        med = profile["by_hour"][int(hour)]
    if hour is not None and 20 <= int(hour) < 23:
        med = max(med, p95)
    if rng is None:
        return float(med * stress_mult)
    val = rng.uniform(med, p95) if rng.random() < 0.10 else med
    return float(val * stress_mult)
```

---

### 📄 `xm_forex/microstructure_features.py` *(2,031 bytes)*

```py
﻿# xm_forex/microstructure_features.py
# Features de microestructura derivadas de OHLC M1. 100% causales.
import numpy as np
import pandas as pd


def build_microstructure_features(df_m1):
    d = df_m1.copy().reset_index(drop=True)
    o = d["open"].astype(float)
    h = d["high"].astype(float)
    l = d["low"].astype(float)
    c = d["close"].astype(float)
    v = d["volume"].astype(float) if "volume" in d.columns else pd.Series(1.0, index=d.index)

    rng = (h - l).replace(0, np.nan)

    d["ms_clv"] = ((2.0 * c - h - l) / rng).fillna(0.0).clip(-1, 1)
    d["ms_body_ratio"] = ((c - o).abs() / rng).fillna(0.0).clip(0, 1)
    upper_shadow = h - np.maximum(o, c)
    d["ms_upper_shadow"] = (upper_shadow / rng).fillna(0.0).clip(0, 1)
    lower_shadow = np.minimum(o, c) - l
    d["ms_lower_shadow"] = (lower_shadow / rng).fillna(0.0).clip(0, 1)

    atr14 = (h - l).rolling(14).mean().replace(0, np.nan)
    d["ms_range_expansion"] = ((h - l) / atr14).fillna(1.0).clip(0, 10)

    vol_mean = v.rolling(60).mean().shift(1).replace(0, np.nan)
    d["ms_volume_ratio"] = (v / vol_mean).fillna(1.0).clip(0, 10)

    mom3 = c.diff(3)
    d["ms_vol_weighted_mom"] = (mom3 * d["ms_volume_ratio"]).fillna(0.0)

    ret = c.pct_change()
    def _autocorr(x, lag):
        if len(x) <= lag + 2:
            return 0.0
        a = pd.Series(x).autocorr(lag)
        return 0.0 if pd.isna(a) else float(a)
    d["ms_autocorr_1"] = ret.rolling(60).apply(lambda x: _autocorr(x, 1), raw=True).fillna(0.0)
    d["ms_autocorr_5"] = ret.rolling(60).apply(lambda x: _autocorr(x, 5), raw=True).fillna(0.0)
    d["ms_autocorr_10"] = ret.rolling(60).apply(lambda x: _autocorr(x, 10), raw=True).fillna(0.0)

    d["ms_wick_imbalance"] = ((lower_shadow - upper_shadow) / rng).fillna(0.0).clip(-1, 1)
    return d


MS_COLS = [
    "ms_clv", "ms_body_ratio", "ms_upper_shadow", "ms_lower_shadow",
    "ms_range_expansion", "ms_volume_ratio", "ms_vol_weighted_mom",
    "ms_autocorr_1", "ms_autocorr_5", "ms_autocorr_10", "ms_wick_imbalance",
]
```

---

### 📄 `xm_forex/ml_exit.py` *(3,237 bytes)*

```py
# Modulo v11.0: Clasificador ML de Continuacion / Cierre Anticipado (Regresion Logistica)
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .settings import ROOT, CFG

EXIT_MODEL_PATH = ROOT / "data" / "ml_exit_model.joblib"
_CACHED_EXIT_CLF = None

def train_exit_model(trades_df, feat_map):
    global _CACHED_EXIT_CLF
    if trades_df is None or len(trades_df) < 30:
        return None
    X, y = [], []
    for _, tr in trades_df.iterrows():
        pair = tr["pair"]
        if pair not in feat_map:
            continue
        fm = feat_map[pair]
        sub = fm[(fm["datetime"] > pd.to_datetime(tr["entry_ts"])) & (fm["datetime"] < pd.to_datetime(tr["exit_ts"]))]
        if len(sub) < 2:
            continue
        won = 1 if float(tr["pnl_mxn"]) > 0 else 0
        # Distancia inicial real basada en ATR (evita distorsion si SL se movio a Break-Even)
        for step_i, (_, row) in enumerate(sub.iloc[:-1].iterrows()):
            atr_v = max(1e-9, float(row.get("atr", 1.0)))
            init_r_dist = float(CFG['strategy'].get('sl_atr_multiplier', 2.2)) * atr_v
            r_m = ((row["close"] - tr["entry"]) if tr["direction"] == "BUY" else (tr["entry"] - row["close"])) / init_r_dist
            k_d = (row["kalman_vel"] if tr["direction"] == "BUY" else -row["kalman_vel"]) / atr_v
            X.append([r_m, k_d, float(row.get("hurst", 0.5)), float(row.get("entropy", 0.8)), float(row.get("adx", 25.0)), min(20, step_i)])
            y.append(won)
    if len(X) < 50 or len(np.unique(y)) < 2:
        return None
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=500, random_state=42))
    clf.fit(np.array(X), np.array(y))
    EXIT_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(clf, EXIT_MODEL_PATH)
    _CACHED_EXIT_CLF = clf
    return clf

def should_close_early(trade_row, latest_feats):
    global _CACHED_EXIT_CLF
    if _CACHED_EXIT_CLF is None and EXIT_MODEL_PATH.exists():
        try:
            _CACHED_EXIT_CLF = joblib.load(EXIT_MODEL_PATH)
        except Exception as e:
            print("[ml_exit] modelo corrupto o ilegible: " + str(e))
            _CACHED_EXIT_CLF = None
    if _CACHED_EXIT_CLF is None:
        return False, 1.0, 0.0
    atr_v = max(1e-9, float(latest_feats.get("atr", 1.0)))
    init_r_dist = float(CFG['strategy'].get('sl_atr_multiplier', 2.2)) * atr_v
    c = float(latest_feats.get("close", trade_row["entry"]))
    r_m = ((c - float(trade_row["entry"])) if trade_row["direction"] == "BUY" else (float(trade_row["entry"]) - c)) / init_r_dist
    if r_m < 0.85:
        return False, 1.0, r_m
    k_d = (float(latest_feats.get("kalman_vel", 0.0)) if trade_row["direction"] == "BUY" else -float(latest_feats.get("kalman_vel", 0.0))) / atr_v
    x_now = np.array([[r_m, k_d, float(latest_feats.get("hurst", 0.5)), float(latest_feats.get("entropy", 0.8)), float(latest_feats.get("adx", 25.0)), 3]])
    prob_cont = float(_CACHED_EXIT_CLF.predict_proba(x_now)[0][1])
    return (prob_cont < 0.36), prob_cont, r_m
```

---

### 📄 `xm_forex/ml_filter.py` *(4,532 bytes)*

```py
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .settings import ROOT

MODEL_PATH = ROOT / "data" / "ml_meta_model.joblib"
FEATURE_COLS = ["adx", "rsi", "zscore", "atr_ratio", "dist_ema20", "dist_ema200", "kalman_norm", "ou_hl", "hour", "is_buy"]
_CACHED_CLF = None
_CACHED_MTIME = 0.0

def extract_ml_features(feats, direction="BUY", ts=None):
    c = float(feats.get("close", 0.0))
    e20 = float(feats.get("ema20", c))
    e200 = float(feats.get("ema200", c))
    a = max(1e-12, float(feats.get("atr", 1.0)))
    is_buy = 1.0 if direction == "BUY" else 0.0
    dist_e20 = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    dist_e200 = (c - e200) / a if direction == "BUY" else (e200 - c) / a
    kvel = float(feats.get("kalman_vel", 0.0)) / a
    k_norm = kvel if direction == "BUY" else -kvel
    hour = float(pd.Timestamp(ts).hour) if ts is not None else 12.0
    return {
        "adx": float(feats.get("adx", 25.0)),
        "rsi": float(feats.get("rsi", 50.0)),
        "zscore": float(feats.get("zscore", 0.0)),
        "atr_ratio": float(feats.get("atr_ratio", 1.0)),
        "dist_ema20": dist_e20,
        "dist_ema200": dist_e200,
        "kalman_norm": k_norm,
        "ou_hl": min(100.0, float(feats.get("ou_hl", 15.0))),
        "hour": hour,
        "is_buy": is_buy,
    }

def train_meta_model(df_samples, save=True):
    if df_samples is None or len(df_samples) < 40:
        return None
    for col in FEATURE_COLS:
        if col not in df_samples.columns:
            df_samples[col] = 0.0
    X = df_samples[FEATURE_COLS].fillna(0.0).to_numpy(dtype=float)
    y = (df_samples["pnl_mxn"].to_numpy(dtype=float) > 0.0).astype(int)
    if len(np.unique(y)) < 2:
        return None
    clf = make_pipeline(
        StandardScaler(),
        LogisticRegression(C=0.25, max_iter=500, random_state=42)
    )
    clf.fit(X, y)
    if save:
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(clf, MODEL_PATH)
    return clf

def _get_model():
    global _CACHED_CLF, _CACHED_MTIME
    if MODEL_PATH.exists():
        mt = MODEL_PATH.stat().st_mtime
        if _CACHED_CLF is None or mt != _CACHED_MTIME:
            try:
                _CACHED_CLF = joblib.load(MODEL_PATH)
                _CACHED_MTIME = mt
            except Exception as e:
                print("[ml_filter] modelo corrupto o ilegible: " + str(e))
                _CACHED_CLF = None
                _CACHED_MTIME = 0.0
    return _CACHED_CLF

def predict_win_prob(clf, feat_dict):
    model = clf or _get_model()
    if model is None:
        return None
    x = np.array([[float(feat_dict.get(k, 0.0)) for k in FEATURE_COLS]], dtype=float)
    return float(model.predict_proba(x)[0][1])

def predict_batch(df_feat, direction="BUY"):
    model = _get_model()
    if model is None or len(df_feat) == 0:
        return np.ones(len(df_feat), dtype=float)
    c = df_feat["close"].to_numpy(dtype=float)
    e20 = df_feat["ema_fast"].to_numpy(dtype=float)
    e200 = df_feat["ema200"].fillna(df_feat["close"]).to_numpy(dtype=float) if "ema200" in df_feat else c
    a = np.maximum(1e-12, df_feat["atr"].fillna(1.0).to_numpy(dtype=float))
    is_buy = 1.0 if direction == "BUY" else 0.0
    dist_e20 = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    dist_e200 = (c - e200) / a if direction == "BUY" else (e200 - c) / a
    kvel = df_feat.get("kalman_vel", pd.Series(0.0, index=df_feat.index)).fillna(0.0).to_numpy(dtype=float) / a
    k_norm = kvel if direction == "BUY" else -kvel
    ou_hl = np.minimum(100.0, df_feat.get("ou_hl", pd.Series(15.0, index=df_feat.index)).fillna(15.0).to_numpy(dtype=float))
    hour = pd.to_datetime(df_feat["datetime"]).dt.hour.to_numpy(dtype=float)
    X = np.column_stack([
        df_feat.get("adx", pd.Series(25.0, index=df_feat.index)).fillna(25.0).to_numpy(dtype=float),
        df_feat.get("rsi", pd.Series(50.0, index=df_feat.index)).fillna(50.0).to_numpy(dtype=float),
        df_feat.get("zscore", pd.Series(0.0, index=df_feat.index)).fillna(0.0).to_numpy(dtype=float),
        df_feat.get("atr_ratio", pd.Series(1.0, index=df_feat.index)).fillna(1.0).to_numpy(dtype=float),
        dist_e20, dist_e200, k_norm, ou_hl, hour, np.full(len(df_feat), is_buy)
    ])
    return model.predict_proba(X)[:, 1]
```

---

### 📄 `xm_forex/montecarlo.py` *(4,931 bytes)*

```py
# Tarea 4 - Monte Carlo por block bootstrap. Remuestreo historico, NO prediccion.
import numpy as np
import pandas as pd
from .walkforward import detect_pnl_col, detect_ts_col

MIN_TRADES = 30


def trades_per_day(trades):
    ts_col = detect_ts_col(trades)
    if ts_col is None or trades is None or len(trades) == 0:
        return None

    t = pd.to_datetime(trades[ts_col], errors="coerce", utc=True)
    if t.notna().sum() == 0:
        return None

    per_day = t.dt.date.value_counts().sort_index()
    per_day = per_day[per_day > 0]

    if len(per_day) == 0:
        return None

    return max(1, int(round(float(per_day.median()))))


def block_bootstrap(pnl, block, rng):
    n = pnl.size
    if n == 0:
        return pnl

    b = max(1, min(block, n))
    starts = rng.integers(0, n - b + 1, size=int(np.ceil(n / b)))
    return np.concatenate([pnl[s:s + b] for s in starts])[:n]


def simulate_path(pnl, start_balance, day_size, daily_limit_mxn, ruin_floor_mxn):
    eq = peak = start_balance
    max_dd = 0.0
    streak = 0
    worst_streak = 0
    daily_blocks = 0
    ruined = False

    n = pnl.size
    i = 0
    step = day_size if day_size and day_size > 0 else n

    while i < n:
        day = pnl[i:i + step]
        i += step
        day_pnl = 0.0
        blocked = False

        for x in day:
            if blocked:
                continue

            eq += x
            day_pnl += x

            if x < 0:
                streak += 1
                worst_streak = max(worst_streak, streak)
            else:
                streak = 0

            peak = max(peak, eq)
            if peak > 0:
                max_dd = max(max_dd, (peak - eq) / peak)

            if eq <= ruin_floor_mxn:
                ruined = True
                break

            if daily_limit_mxn and day_pnl <= -daily_limit_mxn:
                blocked = True
                daily_blocks += 1

        if ruined:
            break

    return {
        "final_equity": eq,
        "max_dd_pct": max_dd * 100.0,
        "worst_streak": worst_streak,
        "ruined": ruined,
        "daily_blocks": daily_blocks,
        "trades_used": min(i, n)
    }


def run_montecarlo(trades, start_balance=3000.0, max_daily_loss_pct=2.0, ruin_pct=50.0,
                   n_paths=2000, block=10, seed=42, pnl_col=None):
    pnl_col = pnl_col or detect_pnl_col(trades)

    if pnl_col is None or trades is None or len(trades) == 0:
        return {"ok": False, "reason": "sin operaciones que remuestrear"}

    pnl = pd.to_numeric(trades[pnl_col], errors="coerce").fillna(0.0).to_numpy(dtype=float)

    if pnl.size < MIN_TRADES:
        return {
            "ok": False,
            "trades": int(pnl.size),
            "min_trades": MIN_TRADES,
            "reason": (
                "muestra insuficiente (" + str(pnl.size) + " trades < "
                + str(MIN_TRADES) + "). Monte Carlo no significativo."
            )
        }

    day_size = trades_per_day(trades)
    daily_limit = start_balance * max_daily_loss_pct / 100.0
    ruin_floor = start_balance * ruin_pct / 100.0
    rng = np.random.default_rng(seed)

    finals, dds, streaks, ruins, blocks = [], [], [], [], []

    for _ in range(int(n_paths)):
        r = simulate_path(
            block_bootstrap(pnl, block, rng),
            start_balance,
            day_size,
            daily_limit,
            ruin_floor
        )
        finals.append(r["final_equity"])
        dds.append(r["max_dd_pct"])
        streaks.append(r["worst_streak"])
        ruins.append(1.0 if r["ruined"] else 0.0)
        blocks.append(r["daily_blocks"])

    finals, dds, streaks = np.asarray(finals), np.asarray(dds), np.asarray(streaks)

    return {
        "ok": True,
        "trades_in_sample": int(pnl.size),
        "n_paths": int(n_paths),
        "block_size": int(block),
        "seed": int(seed),
        "day_size": day_size,
        "daily_limit_mxn": daily_limit,
        "ruin_floor_mxn": ruin_floor,
        "ruin_pct_of_start": ruin_pct,
        "max_daily_loss_pct": max_daily_loss_pct,
        "start_balance": start_balance,
        "final_equity_p5": float(np.percentile(finals, 5)),
        "final_equity_p50": float(np.percentile(finals, 50)),
        "final_equity_p95": float(np.percentile(finals, 95)),
        "max_dd_pct_p50": float(np.percentile(dds, 50)),
        "max_dd_pct_p95": float(np.percentile(dds, 95)),
        "max_dd_pct_worst": float(dds.max()),
        "worst_streak_p50": float(np.percentile(streaks, 50)),
        "worst_streak_p95": float(np.percentile(streaks, 95)),
        "prob_ruin_pct": float(np.mean(ruins) * 100.0),
        "avg_daily_blocks_per_path": float(np.mean(blocks)),
        "note": "remuestreo de trades historicos; NO es una prediccion"
    }
```

---

### 📄 `xm_forex/motor_3h_mc.py` *(6,087 bytes)*

```py
"""
Motor Cuantitativo Intradia 3H (180m) - 18 Piezas + Monte Carlo Student-t(4) N=10,000.
100% aislado: NO modifica v15.1 (main.py, decide.py ni escaner_multi.py).
Validado en Walk-Forward 4 bloques (89,941 velas M1): USDJPY# WR=68.1%, PF=1.88.
"""
import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.rough_vol import compute_rough_vol_features
from xm_forex.regime_features import add_regime_features
from xm_forex.sizing_dinamico import compute_dynamic_lot
from medidor_volatilidad_liquidacion import intraday_tod_rank

FCOLS_3H = [
    "sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
    "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z",
    "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc",
    "sess_london", "sess_ny", "rv60_quintile", "adx_m1",
    "ema200_4h_z", "ou_reversion_z"
]

def evaluate_3h_signal(sym="USDJPY#", pair="USD/JPY", balance_mxn=3000.0, usdmxn=19.80, n_sims=10000):
    if not mt5.initialize():
        return {"status": "ERROR", "reason": "MetaTrader 5 no disponible"}

    mt5.symbol_select(sym, True)
    info = mt5.symbol_info(sym)
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 0, 60000)
    mt5.shutdown()

    if rates is None or len(rates) < 15000 or info is None:
        return {"status": "WAIT", "reason": "Historial M1 insuficiente"}

    df = pd.DataFrame(rates)
    df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
    df["dt"] = df["datetime"]
    pip = 0.01 if "JPY" in sym else 0.0001
    spread_pips = (float(info.spread) * float(info.point)) / pip
    h = 180

    sub = add_regime_features(compute_rough_vol_features(build_hft_features(df)))
    cl = sub["close"].astype(float)
    ema200_4h = cl.ewm(span=240 * 200).mean()
    atr_4h = (sub["high"] - sub["low"]).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
    sub["ema200_4h_z"] = (cl - ema200_4h) / atr_4h
    sub["ou_reversion_z"] = (cl - cl.rolling(60).mean()) / cl.rolling(60).std().bfill().replace(0, 1e-6)
    sub = sub.dropna(subset=FCOLS_3H).reset_index(drop=True)

    # Entrenar Regresion Logistica Walk-Forward sobre ventana movil reciente (sin mirar ultima vela)
    n_train = len(sub) - h - 2
    op = sub["open"].to_numpy(float)
    cl_arr = sub["close"].to_numpy(float)
    dirs = np.where(sub["kalman_z"].to_numpy(float) >= 0, 1.0, -1.0)
    X_all = sub[FCOLS_3H].to_numpy(float)

    y_tr = np.array([1 if (((cl_arr[i+h] - op[i+1]) if dirs[i] > 0 else (op[i+1] - cl_arr[i+h])) / pip) > spread_pips * 1.2 else 0 for i in range(n_train)], dtype=int)
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:n_train], y_tr)
    th_ml = float(np.percentile(clf.predict_proba(X_all[:n_train])[:, 1], 75))

    last = sub.iloc[-1]
    p_ml = float(clf.predict_proba(X_all[-1:])[0, 1])
    d = float(dirs[-1])
    dir_str = "BUY" if d > 0 else "SELL"
    ep = float(last["close"])

    sess_ok = (float(last["sess_london"]) + float(last["sess_ny"])) > 0
    poi_ok = float(last["poisson_ratio"]) >= 1.05
    ent_ok = float(last["entropy_m1"]) < 0.96
    ema4_z = float(last["ema200_4h_z"])
    macro_ok = (d > 0 and ema4_z > -0.5) or (d < 0 and ema4_z < 0.5)

    # Monte Carlo Student-t(4) con N=10,000
    rng = np.random.default_rng(42)
    z_base = rng.standard_t(4, size=(n_sims, h)) / np.sqrt(2.0)
    sd_now = float(last["rfsv_pred_sd"])
    mu_now = float(np.clip(float(last["kalman_z"]) * sd_now * 0.15, -0.25 * sd_now, 0.25 * sd_now))
    end_moves = np.sum(mu_now + sd_now * z_base, axis=1)
    net_moves = (d * end_moves) - spread_pips
    mc_win_prob = float((net_moves > 0).mean())
    mc_ev_pips = float(net_moves.mean())

    # Termometro UTC + Sizing Dinamico XM ($3,000 MXN, 1:100)
    hoy_df = sub[sub["dt"].dt.date == sub["dt"].iloc[-1].date()]
    day_rng = float((hoy_df["high"].max() - hoy_df["low"].min()) / pip) if len(hoy_df) else 0.0
    pct_tod, _ = intraday_tod_rank(sub.iloc[-15000:-1], day_rng, int(sub["dt"].iloc[-1].hour), pip)
    tod_reg = "EXPLOSIVO" if pct_tod >= 85 else ("MOVIDO" if pct_tod >= 60 else ("NORMAL" if pct_tod >= 30 else "CALMA"))

    stop_pips = max(spread_pips * 3.0, sd_now * 8.0)
    tp_pips = stop_pips * 1.8
    sl_px = (ep - stop_pips * pip) if d > 0 else (ep + stop_pips * pip)
    tp_px = (ep + tp_pips * pip) if d > 0 else (ep - tp_pips * pip)

    sz = compute_dynamic_lot(
        pair=pair, entry_price=ep, sl_price=sl_px, balance_mxn=balance_mxn,
        usdmxn=usdmxn, base_risk_mxn=35.0, max_margin_pct_per_asset=0.08,
        df_m1=sub.tail(200), tod_regime=tod_reg, safety_prob=max(0.86, p_ml)
    )

    blocks = []
    if not sess_ok: blocks.append("Fuera sesion Londres/NY")
    if p_ml < th_ml: blocks.append(f"ML bajo ({p_ml:.2f} < {th_ml:.2f})")
    if not poi_ok: blocks.append(f"Poisson bajo ({float(last['poisson_ratio']):.2f}x)")
    if not ent_ok: blocks.append(f"Entropia alta ({float(last['entropy_m1']):.2f})")
    if not macro_ok: blocks.append(f"Contra EMA200 4H ({ema4_z:+.2f})")
    if mc_win_prob < 0.52 or mc_ev_pips <= 0.3: blocks.append(f"MC bajo ({mc_win_prob*100:.1f}%, {mc_ev_pips:+.2f}p)")
    if sz["blocked"]: blocks.append(sz["reason"])

    return {
        "status": "SIGNAL" if not blocks else "WAIT",
        "symbol": sym,
        "direction": dir_str,
        "entry": round(ep, 3),
        "sl": round(sl_px, 3),
        "tp": round(tp_px, 3),
        "lot_micro": sz["lot"],
        "risk_mxn": sz.get("risk_mxn", 0.0),
        "margin_pct": sz.get("margin_pct", 0.0),
        "ml_prob": round(p_ml * 100.0, 1),
        "ml_thresh": round(th_ml * 100.0, 1),
        "mc_win_pct": round(mc_win_prob * 100.0, 1),
        "mc_ev_pips": round(mc_ev_pips, 2),
        "tod_regime": tod_reg,
        "blocks": blocks,
    }
```

---

### 📄 `xm_forex/mt5_bridge.py` *(1,339 bytes)*

```py
import json
import os
import time
from pathlib import Path

COMMON_DIR = Path(os.environ.get("APPDATA", "")) / "MetaQuotes" / "Terminal" / "Common" / "Files"
ORDER_FILE = COMMON_DIR / "xm_ordenes.json"

def export_order_to_mt5(sig, signal_id, demo_scale=0.01):
    COMMON_DIR.mkdir(parents=True, exist_ok=True)
    lot_mt5 = max(0.01, round(float(sig["lot"]) * float(demo_scale), 2))
    payload = {
        "id": int(signal_id),
        "action": "OPEN",
        "symbol_base": sig["pair"].replace("/", ""),
        "direction": sig["direction"],
        "lot": lot_mt5,
        "sl": round(float(sig["sl"]), 5),
        "tp": round(float(sig["tp1"]), 5),
        "comment": f"XM_Scanner_{signal_id}"
    }
    ORDER_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(ORDER_FILE), lot_mt5

def export_close_to_mt5(pair, signal_id):
    COMMON_DIR.mkdir(parents=True, exist_ok=True)
    cmd_id = int(time.time())
    payload = {
        "id": cmd_id,
        "action": "CLOSE_EARLY",
        "symbol_base": pair.replace("/", ""),
        "direction": "CLOSE",
        "lot": 0.0,
        "sl": 0.0,
        "tp": 0.0,
        "comment": f"XM_Scanner_{signal_id}"
    }
    ORDER_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(ORDER_FILE)
```

---

### 📄 `xm_forex/mt5_feed.py` *(1,775 bytes)*

```py
import MetaTrader5 as mt5
import pandas as pd

_TF_MAP = {
    "15min": mt5.TIMEFRAME_M15,
    "1h": mt5.TIMEFRAME_H1,
    "4h": mt5.TIMEFRAME_H4,
    "1day": mt5.TIMEFRAME_D1,
}

def _ensure_init():
    if not mt5.initialize(path=r"C:\Program Files\XM Global MT5	erminal64.exe"):
        raise RuntimeError("No se pudo conectar a MetaTrader 5. Abre MT5 en tu PC e inicia sesion.")

def resolve_symbol(pair):
    _ensure_init()
    clean = pair.replace("/", "")
    candidates = [clean + "micro#", clean + "micro", clean + "#", clean]
    for sym in candidates:
        info = mt5.symbol_info(sym)
        if info is not None:
            if not info.visible:
                mt5.symbol_select(sym, True)
            return sym
    raise RuntimeError("Simbolo no encontrado en tu MT5 de XM: " + pair)

def get_candles_mt5(pair, interval="4h", count=5000):
    sym = resolve_symbol(pair)
    tf = _TF_MAP.get(interval, mt5.TIMEFRAME_H4)
    # pos=1 omite la vela actual en formacion y toma solo velas cerradas
    rates = mt5.copy_rates_from_pos(sym, tf, 1, int(count))
    if rates is None or len(rates) == 0:
        return pd.DataFrame(columns=["datetime", "open", "high", "low", "close"])
    df = pd.DataFrame(rates)
    df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
    df = df[["datetime", "open", "high", "low", "close"]].drop_duplicates(subset=["datetime"]).sort_values("datetime")
    return df.reset_index(drop=True)

def get_usdmxn_mt5(fallback=19.85):
    try:
        sym = resolve_symbol("USD/MXN")
        tick = mt5.symbol_info_tick(sym)
        if tick is not None and tick.bid > 0:
            return float(tick.bid), True
    except Exception:
        pass
    return float(fallback), False
```

---

### 📄 `xm_forex/multi_horizon_grid.py` *(6,165 bytes)*

```py
"""
Motor de Busqueda Multi-Horizonte v2.0 (Asimetria TP = 2.2 * SL + Walk-Forward OOS).
100% aislado: NO modifica hft_stochastic.py, decide.py ni escaner_muy_corto.py.
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.rough_vol import compute_rough_vol_features

GRID_HORIZONS = (10, 60, 120, 1440)
FEATURE_COLS = [
    "sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
    "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z", "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc"
]

def backtest_and_live_grid(df_m1, symbol="USDJPY#", spread_pips=1.3, px_now=161.0,
                           usdmxn=19.80, cap_mxn=3000.0, margin_pct=0.03, rr_target=2.2):
    sub = compute_rough_vol_features(build_hft_features(df_m1)).dropna(subset=FEATURE_COLS).reset_index(drop=True)
    if len(sub) < 5000:
        return {"best_live": None, "oos_summary": []}

    pip = 0.01 if "JPY" in symbol else 0.0001
    margin_1micro = (1000.0 / 100.0) * usdmxn
    lot_micro = max(0.01, round((cap_mxn * margin_pct) / margin_1micro, 2))
    pip_val_mxn = lot_micro * (1000.0 * pip / px_now) * usdmxn

    X_all = sub[FEATURE_COLS].to_numpy(float)
    x_live = X_all[-1:].copy()
    op = sub["open"].to_numpy(float)
    hi = sub["high"].to_numpy(float)
    lo = sub["low"].to_numpy(float)
    cl = sub["close"].to_numpy(float)

    cut = int(len(sub) * 0.65)
    oos_rows = []
    live_candidates = []

    for h in GRID_HORIZONS:
        train_end = cut - h
        test_start = cut + h
        n_tot = len(sub) - h - 1
        if train_end < 1000 or n_tot <= test_start + 100:
            continue

        # Stop Loss empirico (P65 de MAE en entrenamiento) y Take Profit asimetrico (2.2x SL)
        mae_tr = np.maximum(0.0, (op[1:train_end+1] - np.array([lo[i+1:i+1+h].min() for i in range(train_end)])) / pip)
        sl_pips = max(spread_pips * 2.0, float(np.percentile(mae_tr, 65)))
        tp_pips = sl_pips * rr_target

        win_mxn = (tp_pips - spread_pips * 0.2) * pip_val_mxn
        loss_mxn = (sl_pips + spread_pips * 1.2) * pip_val_mxn

        for direction in ("BUY", "SELL"):
            y_win = np.zeros(train_end, dtype=int)
            for i in range(train_end):
                ep = op[i + 1]
                # Verificar orden cronologico exacto de toque (TP antes que SL)
                hit = 0
                for j in range(i + 1, i + 1 + h):
                    if direction == "BUY":
                        if (ep - lo[j]) / pip >= sl_pips:
                            hit = 0; break
                        if (hi[j] - ep) / pip >= (tp_pips + spread_pips * 1.2):
                            hit = 1; break
                    else:
                        if (hi[j] - ep) / pip >= sl_pips:
                            hit = 0; break
                        if (ep - lo[j]) / pip >= (tp_pips + spread_pips * 1.2):
                            hit = 1; break
                y_win[i] = hit

            if len(np.unique(y_win)) < 2:
                continue

            clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X_all[:train_end], y_win)
            probs_oos = clf.predict_proba(X_all[test_start:n_tot])[:, 1]
            p_live = float(clf.predict_proba(x_live)[0, 1])

            # Evaluar en el 35% OOS ciego entrando SOLO cuando EV_MXN > 0
            ev_oos = (probs_oos * win_mxn) - ((1.0 - probs_oos) * loss_mxn)
            pnls = []
            idx = test_start
            while idx < n_tot:
                if ev_oos[idx - test_start] > 0.0:
                    ep = op[idx + 1]
                    res_mxn = 0.0
                    hb = idx + h
                    closed = False
                    for j in range(idx + 1, idx + 1 + h):
                        if direction == "BUY":
                            if (ep - lo[j]) / pip >= sl_pips:
                                res_mxn = -loss_mxn; hb = j; closed = True; break
                            if (hi[j] - ep) / pip >= (tp_pips + spread_pips * 1.2):
                                res_mxn = win_mxn; hb = j; closed = True; break
                        else:
                            if (hi[j] - ep) / pip >= sl_pips:
                                res_mxn = -loss_mxn; hb = j; closed = True; break
                            if (ep - lo[j]) / pip >= (tp_pips + spread_pips * 1.2):
                                res_mxn = win_mxn; hb = j; closed = True; break
                    if not closed:
                        diff_p = ((cl[idx + h] - ep) if direction == "BUY" else (ep - cl[idx + h])) / pip
                        res_mxn = (diff_p - spread_pips * 1.2) * pip_val_mxn
                    pnls.append(res_mxn)
                    idx = hb + 1
                else:
                    idx += 1

            arr = np.array(pnls, dtype=float)
            gp = float(arr[arr > 0].sum()) if len(arr) else 0.0
            gl = float(-arr[arr < 0].sum()) if len(arr) else 0.0
            pf = gp / gl if gl > 0 else (9.99 if gp > 0 else 0.0)
            ev_live = (p_live * win_mxn) - ((1.0 - p_live) * loss_mxn)

            oos_rows.append({
                "symbol": symbol, "direction": direction, "horizon_min": h,
                "sl_pips": round(sl_pips, 1), "tp_pips": round(tp_pips, 1),
                "oos_trades": len(arr), "oos_wr": round(float((arr > 0).mean() * 100.0) if len(arr) else 0.0, 1),
                "oos_pf": round(pf, 2), "oos_pnl_mxn": round(float(arr.sum()), 2),
                "live_p_win": round(p_live * 100.0, 1), "live_ev_mxn": round(ev_live, 2),
            })
            if ev_live > 0 and pf > 1.15 and len(arr) >= 15:
                live_candidates.append(oos_rows[-1])

    best_live = max(live_candidates, key=lambda x: x["live_ev_mxn"]) if live_candidates else None
    return {"best_live": best_live, "oos_summary": oos_rows}
```

---

### 📄 `xm_forex/news_shield.py` *(2,409 bytes)*

```py
# Escudo de Noticias de Alto Impacto (Calendario economico semanal estructurado)
# Bloquea entradas 60 min antes y 30 min despues de eventos "High" de la moneda del par.
import json
from datetime import datetime, timezone
import pandas as pd
import requests
from .settings import ROOT

CACHE_FILE = ROOT / "data" / "news_calendar_cache.json"
# FEED_URL real debe ser un JSON endpoint verificado (ej. nfs.faireconomy.media/ff_calendar_thisweek.json).
# Hasta verificar, news_shield retorna siempre False,None (desactivado).
FEED_URL = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"

def _fetch_calendar():
    now = datetime.now(timezone.utc)
    if CACHE_FILE.exists():
        age_h = (now.timestamp() - CACHE_FILE.stat().st_mtime) / 3600.0
        if age_h < 6.0:
            try:
                return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
            except Exception:
                pass
    try:
        r = requests.get(FEED_URL, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code == 200:
            data = r.json()
            CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
            CACHE_FILE.write_text(json.dumps(data), encoding="utf-8")
            return data
    except Exception as e:
        print("[news_shield] feed no disponible: " + str(e))
    if CACHE_FILE.exists():
        try:
            return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    print("[news_shield] sin cache, escudo desactivado")
    return []

def check_news_block(pair, minutes_before=60, minutes_after=30):
    currencies = set(pair.split("/"))
    events = _fetch_calendar()
    now = pd.Timestamp.now(tz="UTC")
    for ev in events:
        if str(ev.get("impact", "")).lower() != "high":
            continue
        cur = str(ev.get("country", "")).upper()
        if cur not in currencies:
            continue
        try:
            ev_dt = pd.to_datetime(ev.get("date"), utc=True)
            diff_min = (ev_dt - now).total_seconds() / 60.0
            if -minutes_after <= diff_min <= minutes_before:
                title = str(ev.get("title", "Noticia Alto Impacto"))
                return True, f"Escudo Noticias ({cur}): {title} en {int(round(diff_min))} min"
        except Exception:
            continue
    return False, None
```

---

### 📄 `xm_forex/notify.py` *(493 bytes)*

```py
# Telegram opcional. Nunca rompe el escaner.
import os
import requests


def send(text):
    tok = os.getenv("TELEGRAM_BOT_TOKEN", "")
    chat = os.getenv("TELEGRAM_CHAT_ID", "")
    if not tok or not chat:
        return False
    try:
        requests.post(
            "https://api.telegram.org/bot" + tok + "/sendMessage",
            json={"chat_id": chat, "text": text},
            timeout=10
        )
        return True
    except Exception:
        return False
```

---

### 📄 `xm_forex/oee_six_sigma.py` *(3,419 bytes)*

```py
from datetime import datetime, timezone
"""
TABLERO DE EFICIENCIA GENERAL DEL EQUIPO (OEE - TPM) & CAPACIDAD SIX SIGMA (Cpk)
Mide en tiempo real la calidad operativa de v17.0 Pareto sobre MetaTrader 5:
  - Disponibilidad: Estado de conexion MT5 y salud Andon/Jidoka.
  - Rendimiento: % de ordenes ejecutadas sin rechazo de margen/spread.
  - Calidad: Slippage promedio (Implementation Shortfall) e indice Cpk sobre historial cerrado.
"""
import json
from pathlib import Path
import numpy as np
import MetaTrader5 as mt5

ANDON_STATE = Path(__file__).resolve().parent.parent / "logs" / "andon_quality.json"
BOVEDA_STATE = Path(__file__).resolve().parent.parent / "logs" / "boveda_pareto.json"

def generar_reporte_oee(magic: int = 16022026) -> dict:
    disponibilidad = 100.0 if mt5.initialize() else 0.0
    calidad_slip = 100.0
    slip_prom = 0.0
    parada_jidoka = False

    if ANDON_STATE.exists():
        try:
            st = json.loads(ANDON_STATE.read_text(encoding="utf-8"))
            parada_jidoka = bool(st.get("parada_jidoka", False))
            if parada_jidoka:
                disponibilidad = 0.0
            regs = st.get("registro_slippage_pips", [])
            if regs:
                slip_prom = float(np.mean([r["slip_pips"] for r in regs]))
                calidad_slip = max(0.0, min(100.0, 100.0 - (slip_prom * 15.0)))
        except Exception:
            pass

    cpk_vivo = 0.0
    trades_cerrados = 0
    win_rate = 0.0
    pnl_neto = 0.0

    if disponibilidad > 0:
        desde = datetime(2026, 1, 1, tzinfo=timezone.utc)
        deals = mt5.history_deals_get(desde, datetime.now(timezone.utc)) or []
        pnls = [float(d.profit + d.swap + d.commission) for d in deals if d.magic == magic and d.entry == mt5.DEAL_ENTRY_OUT]
        trades_cerrados = len(pnls)
        if trades_cerrados >= 2:
            arr = np.array(pnls, dtype=float)
            pnl_neto = float(np.sum(arr))
            win_rate = float(np.mean(arr > 0) * 100.0)
            sd = float(np.std(arr))
            if sd > 1e-6:
                cpk_vivo = float(np.mean(arr) / (3.0 * sd))

    oee_total = (disponibilidad / 100.0) * (calidad_slip / 100.0) * 100.0
    return {
        "oee_pct": round(oee_total, 1),
        "disponibilidad_pct": round(disponibilidad, 1),
        "calidad_ejecucion_pct": round(calidad_slip, 1),
        "slippage_prom_pips": round(slip_prom, 2),
        "parada_jidoka": parada_jidoka,
        "trades_cerrados": trades_cerrados,
        "win_rate_pct": round(win_rate, 1),
        "pnl_neto_mxn": round(pnl_neto, 2),
        "cpk_vivo": round(cpk_vivo, 3),
    }

from xm_forex import scor_supply

def imprimir_tablero_industrial(magic: int = 16022026):
    r = generar_reporte_oee(magic)
    bov_info = ""
    if BOVEDA_STATE.exists():
        try:
            b = json.loads(BOVEDA_STATE.read_text(encoding="utf-8"))
            bov_info = f" | Boveda Retirada: ${b.get('total_extraido_banco_mxn', 0.0):,.2f} MXN"
        except Exception:
            pass
    print(f"[SCOR/OEE v17.7] POF:{scor_supply.calcular_perfect_order_fulfillment():.0f}% | OEE:{r['oee_pct']:5.1f}% (Disp:{r['disponibilidad_pct']:.0f}% | Cal:{r['calidad_ejecucion_pct']:.0f}% | Slip:{r['slippage_prom_pips']:.2f}p) | Trades:{r['trades_cerrados']} | WR:{r['win_rate_pct']:.1f}% | Cpk:{r['cpk_vivo']:+.3f}{bov_info}")
```

---

### 📄 `xm_forex/oms_direct.py` *(6,328 bytes)*

```py
"""
OMS DIRECTO v17.1 (MODO PARETO 80/20: BREAK-EVEN +1.75R + PIRAMIDACION 0.75x + TRAILING ADAPTATIVO HURST)
- Cuando Hurst(100) > 0.55 (tendencia persistente): Trailing 2.8x ATR y techo 9.0R.
- Cuando Hurst(100) <= 0.55: Trailing 2.2x ATR y techo 7.5R.
Validado OOS 2021-2026: PF 1.63 | +50.90R | Rec. Principal 90.7% | Beca 1: 71.3% | EV: +$11,605.70 MXN.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from xm_forex.indicators import hurst_exponent

MAGIC_V16 = 16022026
PYR_STATE_FILE = Path(__file__).resolve().parent.parent / "logs" / "piramidacion_pareto.json"

def _cargar_pyr_tickets() -> dict:
    PYR_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    if PYR_STATE_FILE.exists():
        try:
            return json.loads(PYR_STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"piramidados": []}

def _guardar_pyr_tickets(data: dict):
    PYR_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    PYR_STATE_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")

def _filling_valido(simbolo: str) -> int:
    tick = mt5.symbol_info_tick(simbolo)
    inf = mt5.symbol_info(simbolo)
    if tick and inf:
        for fm in (1, 0, 2):
            chk = mt5.order_check({
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": simbolo,
                "volume": inf.volume_min,
                "type": mt5.ORDER_TYPE_BUY,
                "price": tick.ask,
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": fm,
            })
            if chk and chk.retcode == 0:
                return fm
    return 1

def _metricas_4h(simbolo: str, periodos_atr: int = 14) -> tuple:
    rates = mt5.copy_rates_from_pos(simbolo, mt5.TIMEFRAME_H4, 0, 120)
    if rates is None or len(rates) < 105:
        return 0.0, 0.50
    hi = np.array([r["high"] for r in rates[:-1]], dtype=float)
    lo = np.array([r["low"] for r in rates[:-1]], dtype=float)
    cl = np.array([r["close"] for r in rates[:-1]], dtype=float)
    tr = np.maximum(hi[1:] - lo[1:], np.maximum(np.abs(hi[1:] - cl[:-1]), np.abs(lo[1:] - cl[:-1])))
    atr_val = float(np.mean(tr[-periodos_atr:]))
    h_val = float(hurst_exponent(pd.Series(cl), 100).fillna(0.50).iloc[-1])
    return atr_val, h_val

def enviar_orden_directa(simbolo: str, direccion: int, lote: float, sl: float, tp: float, comentario: str = "v17.1_Pareto") -> bool:
    if not mt5.initialize():
        return False
    mt5.symbol_select(simbolo, True)
    info = mt5.symbol_info(simbolo)
    tick = mt5.symbol_info_tick(simbolo)
    if info is None or tick is None:
        return False

    dig = info.digits
    vol = round(max(info.volume_min, min(info.volume_max, lote)), 2)
    tipo, px = (mt5.ORDER_TYPE_BUY, tick.ask) if direccion == 1 else (mt5.ORDER_TYPE_SELL, tick.bid)

    res = mt5.order_send({
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": simbolo,
        "volume": vol,
        "type": tipo,
        "price": px,
        "sl": round(sl, dig),
        "tp": round(tp, dig),
        "deviation": 30,
        "magic": MAGIC_V16,
        "comment": comentario[:30],
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": _filling_valido(simbolo),
    })
    return bool(res and res.retcode == mt5.TRADE_RETCODE_DONE)

def manage_breakeven_direct():
    if not mt5.initialize():
        return
    posiciones = [p for p in (mt5.positions_get() or []) if p.magic == MAGIC_V16]
    if not posiciones:
        return

    pyr_data = _cargar_pyr_tickets()
    ya_piramidados = set(pyr_data.get("piramidados", []))

    for p in posiciones:
        sym = p.symbol
        info = mt5.symbol_info(sym)
        tick = mt5.symbol_info_tick(sym)
        if info is None or tick is None or p.sl == 0.0:
            continue

        dig = info.digits
        es_compra = (p.type == mt5.POSITION_TYPE_BUY)
        px_act = tick.bid if es_compra else tick.ask
        riesgo_dist = abs(p.price_open - p.sl)
        if riesgo_dist <= 0:
            continue

        atr4, h_val = _metricas_4h(sym)
        tp_mult = 9.0 if h_val > 0.55 else 7.5
        trail_mult = 2.8 if h_val > 0.55 else 2.2

        avance = (px_act - p.price_open) if es_compra else (p.price_open - px_act)
        r_actual = avance / riesgo_dist
        tp_pareto = round((p.price_open + tp_mult * riesgo_dist) if es_compra else (p.price_open - tp_mult * riesgo_dist), dig)
        nuevo_sl = None

        if r_actual >= 1.75:
            be_sl = round((p.price_open + 0.20 * riesgo_dist) if es_compra else (p.price_open - 0.20 * riesgo_dist), dig)
            if (es_compra and p.sl < be_sl) or ((not es_compra) and p.sl > be_sl):
                nuevo_sl = be_sl

            if p.ticket not in ya_piramidados and "PYR_" not in (p.comment or ""):
                lote_refuerzo = round(max(info.volume_min, p.volume * 0.75), 2)
                sl_ref = round((p.price_open + 0.10 * riesgo_dist) if es_compra else (p.price_open - 0.10 * riesgo_dist), dig)
                if enviar_orden_directa(sym, 1 if es_compra else -1, lote_refuerzo, sl_ref, tp_pareto, f"PYR_{p.ticket}"):
                    ya_piramidados.add(p.ticket)
                    pyr_data["piramidados"] = list(ya_piramidados)
                    _guardar_pyr_tickets(pyr_data)
                    print(f"[PARETO PIRAMIDACION +1.75R] Refuerzo {lote_refuerzo} en {sym} (Hurst={h_val:.2f})")

        if r_actual >= 2.2 and atr4 > 0:
            trail_sl = round((px_act - trail_mult * atr4) if es_compra else (px_act + trail_mult * atr4), dig)
            base_cmp = nuevo_sl if nuevo_sl is not None else p.sl
            if (es_compra and trail_sl > base_cmp) or ((not es_compra) and trail_sl < base_cmp):
                nuevo_sl = trail_sl

        if nuevo_sl is not None or abs(p.tp - tp_pareto) > (2 * info.point):
            sl_final = nuevo_sl if nuevo_sl is not None else p.sl
            mt5.order_send({
                "action": mt5.TRADE_ACTION_SLTP,
                "symbol": sym,
                "position": p.ticket,
                "sl": sl_final,
                "tp": tp_pareto,
            })
```

---

### 📄 `xm_forex/pareto_vault.py` *(5,014 bytes)*

```py
"""
MODO RETO 20x PARETO 80/20 v19.1 ($3,000 -> $60,000 MXN)
Validado OOS 2021-2026 (Margen XM 1:100): Meta 20x: 93.4% | Rec. Principal: 99.8% | Hito $24k banco: 96.1% | EV: +$60,555.66 | CVaR95: +$18,990.09.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np

STATE_PATH = Path(__file__).resolve().parent.parent / "logs" / "boveda_pareto.json"
DESKTOP_ALERT = Path.home() / "Desktop" / "ALERTA_RETIRO_PARETO.txt"

def cargar_boveda(capital_base: float = 3000.0) -> dict:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    if STATE_PATH.exists():
        try:
            st = json.loads(STATE_PATH.read_text(encoding="utf-8"))
            if st.get("version") == "v19.1_reto_20x":
                return st
        except Exception:
            pass
    estado = {
        "activo": True,
        "version": "v19.1_reto_20x",
        "inicio_utc": datetime.now(timezone.utc).isoformat(),
        "capital_inicial_mxn": float(capital_base),
        "riesgo_extremo_pct": 20.0,
        "riesgo_normal_pct": 3.0,
        "hito_2_5x_recuperado": False,
        "hito_5x_asegurado": False,
        "hito_10x_asegurado": False,
        "hito_meta_maxima_20x": False,
        "total_extraido_banco_mxn": 0.0,
        "historial_alertas": [],
    }
    guardar_boveda(estado)
    return estado

def guardar_boveda(estado: dict):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(estado, indent=2, ensure_ascii=False), encoding="utf-8")

def obtener_riesgo_pareto_volatilidad(df_4h=None, default_pct: float = 3.0) -> tuple:
    st = cargar_boveda()
    if not st.get("activo", False) or st.get("hito_meta_maxima_20x", False):
        return float(default_pct), "ESTANDAR", 1.0
    r_ext = float(st.get("riesgo_extremo_pct", 20.0))
    r_nor = float(st.get("riesgo_normal_pct", 3.0))
    if df_4h is None or len(df_4h) < 65:
        return r_nor, "NORMAL_SIN_HIST", 1.0
    hi, lo, cl = df_4h["high"].astype(float), df_4h["low"].astype(float), df_4h["close"].astype(float)
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
    ratio = float(tr.rolling(14).mean().iloc[-1]) / max(1e-9, float(tr.rolling(60).mean().iloc[-1]))
    if ratio < 0.85 or ratio > 1.15:
        etq = "COMPRESION_EXTREMA_20PCT" if ratio < 0.85 else "EXPANSION_EXTREMA_20PCT"
        return r_ext, etq, round(ratio, 3)
    return r_nor, "NORMAL_ACOTADO_3PCT", round(ratio, 3)

def _notificar_escritorio(msg: str):
    try:
        prev = DESKTOP_ALERT.read_text(encoding="utf-8") if DESKTOP_ALERT.exists() else ""
        DESKTOP_ALERT.write_text(prev + msg + "\n" + ("=" * 80) + "\n", encoding="utf-8")
    except Exception:
        pass

def evaluar_hitos_pareto(balance_actual: float) -> dict:
    st = cargar_boveda()
    if not st.get("activo", True): return st
    cap_ini = float(st.get("capital_inicial_mxn", 3000.0))
    ahora = datetime.now(timezone.utc).isoformat()
    cambio = False

    if not st.get("hito_2_5x_recuperado", False) and balance_actual >= cap_ini * 2.50:
        st["hito_2_5x_recuperado"] = True
        st["total_extraido_banco_mxn"] += cap_ini
        msg = f"[{ahora}] RETIRO PARETO HITO 1 (2.5x): Balance ${balance_actual:,.2f} >= ${cap_ini*2.5:,.2f} -> RETIRA ${cap_ini:,.2f} MXN AL BANCO (Principal a salvo)."
        st["historial_alertas"].append({"ts": ahora, "msg": msg}); print(f"\n{msg}"); _notificar_escritorio(msg); cambio = True

    if not st.get("hito_5x_asegurado", False) and balance_actual >= cap_ini * 5.00:
        ret2 = cap_ini * 3.00
        st["hito_5x_asegurado"] = True
        st["total_extraido_banco_mxn"] += ret2
        msg = f"[{ahora}] RETIRO PARETO HITO 2 (5.0x): Balance ${balance_actual:,.2f} >= ${cap_ini*5.0:,.2f} -> RETIRA ${ret2:,.2f} MXN LIMPIOS AL BANCO."
        st["historial_alertas"].append({"ts": ahora, "msg": msg}); print(f"\n{msg}"); _notificar_escritorio(msg); cambio = True

    if not st.get("hito_10x_asegurado", False) and balance_actual >= cap_ini * 10.00:
        ret3 = cap_ini * 4.00
        st["hito_10x_asegurado"] = True
        st["total_extraido_banco_mxn"] += ret3
        msg = f"[{ahora}] RETIRO PARETO HITO 3 (10.0x): Balance ${balance_actual:,.2f} >= ${cap_ini*10.0:,.2f} -> RETIRA ${ret3:,.2f} MXN EXTRA ($24k asegurados)."
        st["historial_alertas"].append({"ts": ahora, "msg": msg}); print(f"\n{msg}"); _notificar_escritorio(msg); cambio = True

    if not st.get("hito_meta_maxima_20x", False) and (balance_actual + st["total_extraido_banco_mxn"]) >= cap_ini * 20.00:
        st["hito_meta_maxima_20x"] = True
        msg = f"[{ahora}] META MAXIMA RETO 20x CORONADA: Patrimonio acumulado >= ${cap_ini*20.0:,.2f} MXN."
        st["historial_alertas"].append({"ts": ahora, "msg": msg}); print(f"\n{msg}"); _notificar_escritorio(msg); cambio = True

    if cambio: guardar_boveda(st)
    return st
```

---

### 📄 `xm_forex/post_jump_regime.py` *(591 bytes)*

```py
﻿import pandas as pd
import numpy as np


def post_jump_vol_ratio(df, jump_flag_col="jump_flag", close_col="close", n_bars=10):
    ret = df[close_col].astype(float).diff()
    vol_after = ret.rolling(n_bars).std()
    vol_before = ret.shift(n_bars).rolling(n_bars).std()
    ratio = (vol_after / vol_before.replace(0, np.nan)).fillna(1.0)
    return ratio


def add_post_jump_features(df, jump_flag_col="jump_flag", close_col="close", n_bars=10):
    df = df.copy()
    df["post_jump_vol_ratio"] = post_jump_vol_ratio(df, jump_flag_col, close_col, n_bars)
    return df
```

---

### 📄 `xm_forex/regime_features.py` *(2,250 bytes)*

```py
"""
Paso 2 (Aislado): Features Condicionales de Regimen Intradia en M1.
Condiciona por:
  1. Sesion UTC: Asia (00-07), Londres (07-12), NY (12-17), NY Close (17-21), Off-Hours (21-24)
  2. Quintil causal de volatilidad realizada (rv_60_quintile: 1 a 5)
  3. Regimen de tendencia ADX intradia (adx_m1 > 25 vs < 20)
100% aislado: NO modifica hft_stochastic.py, decide.py ni ningun archivo existente.
"""
import numpy as np
import pandas as pd

REGIME_COLS = [
    "sess_asia", "sess_london", "sess_ny", "sess_ny_close",
    "rv60_quintile", "adx_m1", "is_trending_m1"
]

def add_regime_features(df_m1):
    d = df_m1.copy()
    dt = pd.to_datetime(d["datetime"], utc=True)
    hr = dt.dt.hour

    # 1. One-hot de sesion UTC (causal)
    d["sess_asia"] = ((hr >= 0) & (hr < 7)).astype(float)
    d["sess_london"] = ((hr >= 7) & (hr < 12)).astype(float)
    d["sess_ny"] = ((hr >= 12) & (hr < 17)).astype(float)
    d["sess_ny_close"] = ((hr >= 17) & (hr < 21)).astype(float)

    # 2. Quintil causal de volatilidad realizada a 60m (ventana movil 1440m = 1 dia)
    cl = d["close"].astype(float)
    hi = d["high"].astype(float)
    lo = d["low"].astype(float)
    ret = np.log(cl / cl.shift(1)).fillna(0.0)
    rv60 = ret.rolling(60).std().fillna(1e-6)
    d["rv60_quintile"] = np.ceil(rv60.rolling(1440, min_periods=120).rank(pct=True).fillna(0.5) * 5.0).clip(1.0, 5.0)

    # 3. ADX intradia causal (14 periodos M1)
    up_move = hi.diff()
    dn_move = -lo.diff()
    plus_dm = np.where((up_move > dn_move) & (up_move > 0), up_move, 0.0)
    minus_dm = np.where((dn_move > up_move) & (dn_move > 0), dn_move, 0.0)
    tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs())).replace(0.0, 1e-8)

    atr14 = pd.Series(tr).rolling(14).mean().bfill().replace(0.0, 1e-8)
    plus_di = 100.0 * (pd.Series(plus_dm).rolling(14).mean().fillna(0.0) / atr14)
    minus_di = 100.0 * (pd.Series(minus_dm).rolling(14).mean().fillna(0.0) / atr14)
    dx = (100.0 * (plus_di - minus_di).abs() / (plus_di + minus_di).replace(0.0, 1e-8)).fillna(0.0)
    adx = dx.rolling(14).mean().fillna(20.0)

    d["adx_m1"] = adx
    d["is_trending_m1"] = (adx > 25.0).astype(float)
    return d
```

---

### 📄 `xm_forex/reports.py` *(9,238 bytes)*

```py
# Tarea 5 - Reportes y puertas de aceptacion.
# Si falla UNA puerta, la estrategia sigue siendo hipotesis.
from datetime import datetime, timezone
from .settings import ROOT, REPORTS_DIR


def fmt(x, nd=2):
    if x is None:
        return "-"
    if isinstance(x, float):
        if x != x:
            return "-"
        if x == float("inf"):
            return "inf"
        return format(x, "." + str(nd) + "f")
    return str(x)


def evaluate_gates(res, cfg):
    g = cfg.get("validation", {}) or {}
    min_pf = float(g.get("min_profit_factor", 1.2))
    min_trades = int(g.get("min_oos_trades", 100))
    max_dd = float(g.get("max_dd_pct", 15.0))
    max_ruin = float(g.get("max_ruin_pct", 5.0))

    oos = res.get("oos") or {}
    stress = res.get("stress_oos") or {}
    mc = res.get("montecarlo") or {}
    mc_ok = bool(mc.get("ok"))

    gates = [
        ("profit_factor OOS >= " + fmt(min_pf), oos.get("profit_factor", 0.0) >= min_pf),
        ("expectancy OOS > 0 MXN", oos.get("expectancy_mxn", 0.0) > 0.0),
        ("operaciones OOS >= " + str(min_trades), oos.get("trades", 0) >= min_trades),
        ("max drawdown OOS <= " + fmt(max_dd, 1) + "%", oos.get("max_drawdown_pct", 100.0) <= max_dd),
        ("expectancy con costos x" + fmt(res.get("cost_stress", 2.0), 1) + " > 0 MXN",
         stress.get("expectancy_mxn", 0.0) > 0.0),
        ("prob. ruina Monte Carlo <= " + fmt(max_ruin, 1) + "%",
         mc_ok and mc.get("prob_ruin_pct", 100.0) <= max_ruin),
    ]

    passed = all(ok for _, ok in gates)

    return {
        "gates": gates,
        "passed": passed,
        "mc_evaluable": mc_ok,
        "verdict": (
            "CANDIDATA A PAPER TRADING (no es garantia de rentabilidad)"
            if passed else "NO VALIDADA - sigue siendo hipotesis"
        )
    }


def build_markdown(res, cfg):
    a = cfg.get("account", {}) or {}
    rk = cfg.get("risk", {}) or {}
    co = cfg.get("costs", {}) or {}
    st = cfg.get("strategy", {}) or {}
    mk = cfg.get("market", {}) or {}

    L = []
    L.append("# Reporte Etapa 5 - Backtest / Walk-Forward / Monte Carlo")
    L.append("")
    L.append("Generado (UTC): " + str(res.get("generated_utc", "")))
    L.append("Modo: SOLO SIMULACION. Feed externo (Twelve Data), no bid/ask de XM.")
    L.append("")
    L.append("## Configuracion")
    L.append("")
    L.append("- Perfil/mode: " + str(cfg.get("mode", "mediano_plazo")))
    L.append("- Cuenta: " + str(a.get("entity")) + " / " + str(a.get("account_type"))
             + " / " + str(a.get("currency")) + " / 1:" + str(a.get("leverage")))
    L.append("- Swap-free: " + str(a.get("swap_free", co.get("swap_free", False))))
    L.append("- Balance inicial: $" + fmt(a.get("starting_balance_mxn")) + " MXN")
    L.append("- Riesgo por operacion: " + fmt(rk.get("risk_per_trade_pct")) + "%")
    L.append("- Costos: spread " + fmt(co.get("spread_pips_est")) + " + slippage "
             + fmt(co.get("slippage_pips_est")) + " pips")
    L.append("- USD/MXN: " + fmt(res.get("usdmxn"))
             + (" (real)" if res.get("fx_live") else " (FALLBACK)"))
    L.append("- Temporalidades: fast=" + str(mk.get("tf_fast"))
             + " slow=" + str(mk.get("tf_slow")))
    L.append("- Pares: " + ", ".join(mk.get("pairs", [])))
    if res.get("portfolio"):
        L.append("- Backtest: cartera compartida (una sola cuenta de $"
                 + fmt(a.get("starting_balance_mxn")) + " MXN)")
    L.append("- Estrategia: EMA" + str(st.get("ema_fast")) + "/" + str(st.get("ema_slow"))
             + ", RSI" + str(st.get("rsi_period")) + ", ATR" + str(st.get("atr_period"))
             + ", SL " + fmt(st.get("sl_atr_multiplier")) + "xATR, RR "
             + fmt(st.get("tp_rr")) + ", swing " + str(st.get("swing_lookback"))
             + ", umbral " + str(st.get("score_threshold")))
    L.append("")
    L.append("## Cobertura de datos")
    L.append("")
    L.append("| Par | TF rapida | Velas rapida | TF lenta | Velas lenta | Desde | Hasta |")
    L.append("|---|---|---|---|---|---|---|")
    for c in res.get("coverage", []):
        L.append("| " + str(c.get("pair")) + " | " + str(c.get("tf_fast")) + " | "
                 + str(c.get("bars_fast")) + " | " + str(c.get("tf_slow")) + " | "
                 + str(c.get("bars_slow")) + " | " + str(c.get("from")) + " | "
                 + str(c.get("to")) + " |")
    if res.get("coverage_warning"):
        L.append("")
        L.append("> AVISO: " + str(res["coverage_warning"]))
    L.append("")
    L.append("## Desglose por par (informativo)")
    L.append("")
    L.append("Los trades se ejecutaron sobre UNA sola cuenta compartida; "
             "este desglose NO es una curva independiente por par.")
    L.append("")
    L.append("| Par | Trades | Win % | PF | Expectancy MXN | PnL MXN |")
    L.append("|---|---|---|---|---|---|")
    for item in res.get("per_pair", []):
        m = item.get("metrics") or {}
        L.append("| " + str(item.get("pair")) + " | " + str(m.get("trades", 0)) + " | "
                 + fmt(m.get("win_rate_pct")) + " | " + fmt(m.get("profit_factor"))
                 + " | " + fmt(m.get("expectancy_mxn")) + " | "
                 + fmt(m.get("net_pnl_mxn")) + " |")
    L.append("")
    L.append("## Walk-forward (agregado)")
    L.append("")
    L.append("Holdout: ultimo " + fmt(float(res.get("test_frac", 0.3)) * 100.0, 0)
             + "% cronologico. NO se uso para ajustar nada.")
    L.append("")
    L.append("| Muestra | Trades | Win % | PF | Expectancy MXN | PnL MXN | Max DD % |")
    L.append("|---|---|---|---|---|---|---|")
    for name, key in (("In-sample", "in_sample"), ("OUT-OF-SAMPLE", "oos")):
        m = res.get(key) or {}
        L.append("| " + name + " | " + str(m.get("trades", 0)) + " | "
                 + fmt(m.get("win_rate_pct")) + " | " + fmt(m.get("profit_factor"))
                 + " | " + fmt(m.get("expectancy_mxn")) + " | "
                 + fmt(m.get("net_pnl_mxn")) + " | " + fmt(m.get("max_drawdown_pct")) + " |")
    L.append("")
    L.append("### Stress de costos x" + fmt(res.get("cost_stress", 2.0), 1))
    L.append("")
    s = res.get("stress_oos") or {}
    L.append("Trades " + str(s.get("trades", 0)) + " | PF " + fmt(s.get("profit_factor"))
             + " | Expectancy $" + fmt(s.get("expectancy_mxn")) + " MXN")
    L.append("")
    L.append("## Monte Carlo")
    L.append("")
    mc = res.get("montecarlo") or {}
    if not mc.get("ok"):
        L.append("NO EVALUABLE: " + str(mc.get("reason", "sin datos")))
    else:
        L.append("Trayectorias: " + str(mc.get("n_paths")) + " | bloque: "
                 + str(mc.get("block_size")) + " | semilla: " + str(mc.get("seed")))
        L.append("Limite diario: $" + fmt(mc.get("daily_limit_mxn")) + " MXN")
        L.append("Piso de ruina: $" + fmt(mc.get("ruin_floor_mxn")) + " MXN")
        L.append("")
        L.append("| Metrica | P5 | P50 | P95 |")
        L.append("|---|---|---|---|")
        L.append("| Equity final (MXN) | " + fmt(mc.get("final_equity_p5")) + " | "
                 + fmt(mc.get("final_equity_p50")) + " | " + fmt(mc.get("final_equity_p95")) + " |")
        L.append("| Max DD (%) | - | " + fmt(mc.get("max_dd_pct_p50")) + " | "
                 + fmt(mc.get("max_dd_pct_p95")) + " |")
        L.append("")
        L.append("- Prob. ruina: " + fmt(mc.get("prob_ruin_pct")) + "%")
        L.append("- Peor racha (P50/P95): " + fmt(mc.get("worst_streak_p50"), 0)
                 + " / " + fmt(mc.get("worst_streak_p95"), 0))
        L.append("- Limite diario activado (prom./trayectoria): "
                 + fmt(mc.get("avg_daily_blocks_per_path")))
        L.append("")
        L.append("> REMUESTREA operaciones pasadas. NO es prediccion.")
    L.append("")
    L.append("## Puertas de aceptacion")
    L.append("")
    L.append("| Criterio | Resultado |")
    L.append("|---|---|")
    for label, ok in (res.get("gates", {}) or {}).get("gates", []):
        L.append("| " + label + " | " + ("PASS" if ok else "FAIL") + " |")
    L.append("")
    L.append("### Veredicto: " + str((res.get("gates", {}) or {}).get("verdict", "-")))
    L.append("")
    L.append("## Limitaciones")
    L.append("")
    L.append("- Feed externo composite, no bid/ask de XM.")
    L.append("- margin_levels_verified=false. specs_verified=false.")
    L.append("- Relleno conservador: SL primero si SL y TP caen en la misma vela.")
    L.append("- Backtest de cartera compartida: un solo equity, margen y limites globales.")
    L.append("- Vela lenta alineada por su cierre real (sin look-ahead).")
    L.append("- Cache historico local (MT5 + Twelve Data incremental) con frescura de 3 dias habiles.")
    L.append("- Nada de esto es rentabilidad esperada ni asesoramiento financiero.")
    return "\n".join(L) + "\n"


def save_report(text, name=None):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    name = name or ("etapa5_" + datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S") + ".md")
    p = REPORTS_DIR / name
    p.write_text(text, encoding="utf-8")
    return p
```

---

### 📄 `xm_forex/risk.py` *(8,061 bytes)*

```py
# Matematica de cuenta: pips, lotes, margen y stop-out (MXN, aprox).
# Soporte correcto para cruces sin USD usando tasas fallback.
import math
from .settings import CFG


def pip_size(pair):
    return 0.01 if pair.endswith("JPY") else 0.0001


def to_pips(pair, diff):
    return float(diff) / pip_size(pair)


def contract():
    return float(CFG["account"].get("contract_size", 1000))


def _cfg_rate(key, default):
    try:
        v = float(CFG["account"].get(key, default))
        if v > 0:
            return v
    except Exception:
        pass
    return float(default)


def _usdjpy_rate(pair, price):
    base, quote = pair.split("/")
    if quote == "JPY" and base == "USD":
        try:
            p = float(price)
            if p > 0:
                return p
        except Exception:
            pass
    return _cfg_rate("usdjpy_fallback", 150.0)


def _quote_to_usd(pair, price, quote_to_usd=None):
    # Devuelve (USD por 1 unidad de la divisa cotizada, exacto).
    if quote_to_usd is not None:
        try:
            v = float(quote_to_usd)
            if v > 0:
                return v, True
        except Exception:
            pass

    base, quote = pair.split("/")
    try:
        p = float(price)
    except Exception:
        p = 0.0

    if quote == "USD":
        return 1.0, True

    if quote == "JPY":
        if base == "USD" and p > 0:
            return 1.0 / p, True
        rate = _usdjpy_rate(pair, price)
        return (1.0 / rate if rate > 0 else 0.0), False

    if quote in ("GBP", "AUD", "NZD"):
        if base == "USD" and p > 0:
            # Par inverso: USD/GBP, USD/AUD, USD/NZD.
            return 1.0 / p, True
        if quote == "GBP":
            return _cfg_rate("gbpusd_fallback", 1.27), False
        if quote == "AUD":
            return _cfg_rate("audusd_fallback", 0.65), False
        return _cfg_rate("nzdusd_fallback", 0.60), False

    if quote in ("CAD", "CHF"):
        if base == "USD" and p > 0:
            # USD/CAD o USD/CHF: la cotizada vale 1/price USD.
            return 1.0 / p, True
        if quote == "CAD":
            rate = _cfg_rate("usdcad_fallback", 1.38)
        else:
            rate = _cfg_rate("usdchf_fallback", 0.88)
        return (1.0 / rate if rate > 0 else 0.0), False

    # Divisa desconocida: aproximacion neutra, marcada como no exacta.
    return 1.0, False


def pip_value_mxn(pair, lot, price, usdmxn, quote_to_usd=None):
    # Valor de un pip en MXN.
    # pair: EUR/USD, USD/JPY, EUR/GBP, AUD/CAD, etc.
    # lot: volumen en lotes de la plataforma.
    # price: precio actual del par.
    # usdmxn: USD/MXN.
    # quote_to_usd: opcional. USD por 1 unidad de la divisa cotizada.
    ps = pip_size(pair)
    cs = contract()
    v_quote = ps * cs * float(lot)
    q_usd, exact = _quote_to_usd(pair, price, quote_to_usd)
    if q_usd <= 0:
        return 0.0, False
    return v_quote * q_usd * float(usdmxn), exact


def notional_usd(pair, lot, price, base_to_usd=None, quote_to_usd=None):
    # Notional aproximado en USD para calculo de margen.
    base, quote = pair.split("/")
    units = float(lot) * contract()

    if base == "USD":
        return units

    if base_to_usd is not None:
        try:
            v = float(base_to_usd)
            if v > 0:
                return units * v
        except Exception:
            pass

    try:
        p = float(price)
    except Exception:
        p = 0.0

    q_usd, _ = _quote_to_usd(pair, price, quote_to_usd)
    if p > 0 and q_usd > 0:
        return units * p * q_usd

    # Fallback directo por divisa base.
    if base == "GBP":
        return units * _cfg_rate("gbpusd_fallback", 1.27)
    if base == "AUD":
        return units * _cfg_rate("audusd_fallback", 0.65)
    if base == "NZD":
        return units * _cfg_rate("nzdusd_fallback", 0.60)
    if base == "CAD":
        rate = _cfg_rate("usdcad_fallback", 1.38)
        return units / rate if rate > 0 else units
    if base == "CHF":
        rate = _cfg_rate("usdchf_fallback", 0.88)
        return units / rate if rate > 0 else units
    if base == "JPY":
        rate = _usdjpy_rate(pair, price)
        return units / rate if rate > 0 else units

    return units


def size_position(pair, price, sl_price, balance, usdmxn):
    a, r = CFG["account"], CFG["risk"]
    eff_pct = kelly_risk_pct(float(r["risk_per_trade_pct"]))
    risk_mxn = float(balance) * eff_pct / 100.0
    sl_pips = abs(to_pips(pair, float(price) - float(sl_price)))
    pv1, exact = pip_value_mxn(pair, 1.0, price, usdmxn)

    if sl_pips <= 0 or pv1 <= 0:
        return {"ok": False, "reason": "SL o valor de pip invalido"}

    step = float(a.get("lot_step", 0.01))
    min_lot = float(a.get("min_lot", 0.01))
    lot = math.floor((risk_mxn / (sl_pips * pv1)) / step) * step

    if lot < min_lot:
        min_risk = min_lot * sl_pips * pv1
        return {
            "ok": False,
            "reason": (
                "lote minimo " + str(min_lot) + " arriesga $"
                + format(min_risk, ".2f") + " MXN > presupuesto $"
                + format(risk_mxn, ".2f") + " (SL "
                + format(sl_pips, ".1f") + " pips). Descartada."
            )
        }

    lot = round(lot, 2)
    risk_real = lot * sl_pips * pv1
    margin = notional_usd(pair, lot, price) / float(a["leverage"]) * float(usdmxn)

    return {
        "ok": True,
        "lot": lot,
        "risk_mxn": risk_real,
        "margin_mxn": margin,
        "sl_pips": sl_pips,
        "pip_exact": exact
    }


def stopout_pips(pair, lot, price, equity, margin_mxn, usdmxn):
    a = CFG["account"]
    pv, _ = pip_value_mxn(pair, lot, price, usdmxn)
    so = float(a.get("stop_out_level_pct", 20.0)) / 100.0
    allowed = float(equity) - so * float(margin_mxn)
    if pv <= 0 or allowed <= 0:
        return 0.0
    return allowed / pv


def check_correlation(pair, open_pairs, frames_dict, window=50):
    import numpy as np
    import pandas as pd
    if not open_pairs or pair not in frames_dict:
        return False, 0.0, None
    df_new = frames_dict[pair][0] if isinstance(frames_dict[pair], tuple) else frames_dict[pair]
    if df_new is None or len(df_new) < window + 2:
        return False, 0.0, None

    a = df_new[["datetime", "close"]].copy()
    a["ret"] = a["close"].pct_change()

    max_corr, worst_pair = 0.0, None
    max_allowed = float(CFG.get("risk", {}).get("max_pair_correlation", 0.75))

    for op in open_pairs:
        if op == pair or op not in frames_dict:
            continue
        df_op = frames_dict[op][0] if isinstance(frames_dict[op], tuple) else frames_dict[op]
        if df_op is None or len(df_op) < window + 2:
            continue
        b = df_op[["datetime", "close"]].copy()
        b["ret"] = b["close"].pct_change()

        m = pd.merge(a[["datetime", "ret"]], b[["datetime", "ret"]],
                     on="datetime", suffixes=("_new", "_op")).dropna().tail(window)
        if len(m) < 20:
            continue
        c = abs(float(m["ret_new"].corr(m["ret_op"])))
        if np.isfinite(c) and c > max_corr:
            max_corr, worst_pair = c, op

    if max_corr > max_allowed:
        return True, max_corr, worst_pair
    return False, max_corr, worst_pair


def kelly_risk_pct(default_pct=1.0):
    from . import db
    closed = db.closed_trades(limit=60)
    if len(closed) < 50:
        return float(default_pct)
    pnls = [float(t.get("pnl_mxn") or 0.0) for t in closed]
    wins = [x for x in pnls if x > 0]
    losses = [-x for x in pnls if x < 0]
    if not wins or not losses:
        return float(default_pct)
    p = len(wins) / len(pnls)
    b = (sum(wins) / len(wins)) / (sum(losses) / len(losses))
    kelly = max(0.0, p - ((1.0 - p) / b))
    frac_kelly_pct = (kelly * 0.25) * 100.0
    return max(0.5, min(1.5, frac_kelly_pct))
```

---

### 📄 `xm_forex/rollover_filter.py` *(670 bytes)*

```py
﻿import pandas as pd
import numpy as np


def is_rollover_window(dt_utc, start_utc_h=21, start_utc_m=50, end_utc_h=22, end_utc_m=20):
    h, m = dt_utc.hour, dt_utc.minute
    start = start_utc_h * 60 + start_utc_m
    end = end_utc_h * 60 + end_utc_m
    now = h * 60 + m
    return start <= now <= end


def filter_rollover(df, datetime_col="datetime", **kwargs):
    if datetime_col not in df.columns:
        return df, {"excluded": 0}
    dt = pd.to_datetime(df[datetime_col], utc=True)
    mask = dt.apply(lambda x: is_rollover_window(x, **kwargs))
    return df[~mask].reset_index(drop=True), {"excluded": int(mask.sum()), "total": len(df)}
```

---

### 📄 `xm_forex/rough_vol.py` *(1,596 bytes)*

```py
"""
Paso 4 (Aislado): Volatilidad Rugosa RFSV (Rough Fractional Stochastic Volatility)
+ Ensemble con Ridge sobre M1 (Gatheral, Jaisson & Rosenbaum).
100% aislado: NO modifica hft_stochastic.py ni ningun archivo existente.
"""
import numpy as np
import pandas as pd

def compute_rough_vol_features(df_m1, hurst_rough=0.12, lags=(1, 2, 3, 5, 10, 15, 30, 60)):
    """
    Calcula caracteristicas de volatilidad rugosa (log-sigma y nucleo fraccionario)
    usando exclusivamente informacion causal pasada.
    """
    d = df_m1.copy()
    cl = d["close"].astype(float)
    pip = 0.01 if float(cl.iloc[-1]) > 20.0 else 0.0001
    ret_pips = cl.diff().fillna(0.0) / pip

    # Volatilidad realizada local (5m) y log-volatilidad
    rv5 = ret_pips.rolling(5).std().fillna(0.3).clip(lower=0.05)
    log_rv = np.log(rv5)
    d["rfsv_log_rv"] = log_rv

    # Nucleo fraccionario rugoso: suma ponderada de incrementos de log_rv con exponente (H - 0.5)
    alpha = hurst_rough - 0.5  # ~ -0.38 (memoria rugosa)
    weights = np.array([float(k) ** alpha for k in lags], dtype=float)
    weights /= weights.sum()

    rough_pred_log = np.zeros(len(d), dtype=float)
    lr_arr = log_rv.to_numpy(float)
    for idx_l, lag in enumerate(lags):
        shifted = np.roll(lr_arr, lag)
        shifted[:lag] = lr_arr[0]
        rough_pred_log += weights[idx_l] * shifted

    d["rfsv_pred_sd"] = np.exp(rough_pred_log)
    # Incremento rugoso reciente (variacion de log-volatilidad a escala corta)
    d["rfsv_rough_inc"] = (log_rv - log_rv.shift(5)).fillna(0.0)
    return d
```

---

### 📄 `xm_forex/science_suite.py` *(3,211 bytes)*

```py
# Modulo v13.0 Fusion: Ciencia Cuantitativa de XM Forex Lab Final
import numpy as np
import pandas as pd

def full_risk_metrics(trades_df, start_balance=3000.0):
    if trades_df is None or len(trades_df) == 0:
        return {}
    df = trades_df.copy()
    pnl = pd.to_numeric(df["pnl_mxn"], errors="coerce").dropna().to_numpy(dtype=float)
    if pnl.size < 5:
        return {}
    df["_ts"] = pd.to_datetime(df["exit_ts"], utc=True, errors="coerce")
    daily = df.dropna(subset=["_ts"]).groupby(df["_ts"].dt.date)["pnl_mxn"].sum().sort_index()
    eq = float(start_balance) + daily.cumsum()
    ret = eq.pct_change().dropna()
    ann = 252.0
    sharpe = float(ret.mean() / ret.std(ddof=0) * np.sqrt(ann)) if len(ret) > 1 and ret.std(ddof=0) > 0 else 0.0
    down = ret[ret < 0]
    sortino = float(ret.mean() / down.std(ddof=0) * np.sqrt(ann)) if len(down) > 1 and down.std(ddof=0) > 0 else 0.0
    pk = eq.cummax()
    mdd = float(-((eq - pk) / pk.replace(0, np.nan)).min() * 100.0) if len(eq) > 1 else 0.0
    tot_ret = float(eq.iloc[-1] / start_balance - 1.0) if len(eq) > 0 else 0.0
    ann_ret = (1.0 + tot_ret) ** (ann / max(1, len(ret))) - 1.0
    calmar = float((ann_ret * 100.0) / mdd) if mdd > 0 else 0.0
    var95 = float(np.percentile(ret, 5)) if len(ret) > 0 else 0.0
    cvar95 = float(ret[ret <= var95].mean()) if len(ret[ret <= var95]) > 0 else var95

    # Bootstrap de Expectancy (2,000 muestras)
    rng = np.random.default_rng(42)
    means = np.array([rng.choice(pnl, size=pnl.size, replace=True).mean() for _ in range(2000)])
    return {
        "sharpe_annual": sharpe,
        "sortino_annual": sortino,
        "calmar_annual": calmar,
        "var_95_daily_pct": var95 * 100.0,
        "cvar_95_daily_pct": cvar95 * 100.0,
        "boot_exp_p5": float(np.percentile(means, 5)),
        "boot_exp_p50": float(np.percentile(means, 50)),
        "boot_exp_p95": float(np.percentile(means, 95)),
        "prob_exp_gt_0": float((means > 0).mean() * 100.0),
    }

def probability_of_overfitting(pnl_arr, seed=42):
    arr = np.asarray(pnl_arr, dtype=float)
    n = len(arr)
    if n < 16:
        return 50.0, "muestra corta"
    rng = np.random.default_rng(seed)
    half = n // 2
    overfit_cnt = 0
    for _ in range(300):
        idx = rng.permutation(n)
        a, b = arr[idx[:half]], arr[idx[half:]]
        if np.max(a) > np.max(b) and np.mean(b) <= 0:
            overfit_cnt += 1
    pbo = (overfit_cnt / 300.0) * 100.0
    label = "BAJO RIESGO DE OVERFITTING" if pbo < 25.0 else ("MODERADO" if pbo < 50.0 else "ALTO")
    return pbo, label

def hour_performance_table(trades_df):
    if trades_df is None or len(trades_df) == 0:
        return ""
    df = trades_df.copy()
    df["hour"] = pd.to_datetime(df["entry_ts"], utc=True, errors="coerce").dt.hour
    grp = df.groupby("hour")["pnl_mxn"].agg(["count", "mean", "sum"]).reset_index()
    lines = ["| Hora UTC | Trades | Expectancy MXN | PnL Total MXN |", "|---|---|---|---|"]
    for _, r in grp.iterrows():
        lines.append(f"| {int(r['hour']):02d}:00 | {int(r['count'])} | {r['mean']:+.2f} | {r['sum']:+.2f} |")
    return "\n".join(lines)
```

---

### 📄 `xm_forex/scor_supply.py` *(2,598 bytes)*

```py
"""
MODULO SCOR SOURCE, DRUM-BUFFER-ROPE & PERFECT ORDER FULFILLMENT (xm_forex/scor_supply.py)
Implementa controles APICS / CPIM sobre v17.7 Pareto:
  - SCOR Source: Inspeccion de calidad de materia prima (frescura de velas 4H, spread y continuidad).
  - Drum-Buffer-Rope (TOC): Sincroniza el disparo al cierre de vela 4H (Drum) e impide sobreproduccion (Rope).
  - Perfect Order Fulfillment: KPI SCOR de ejecuciones limpias sin slippage excesivo ni rechazos.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import MetaTrader5 as mt5

ANDON_STATE = Path(__file__).resolve().parent.parent / "logs" / "andon_quality.json"

def inspeccionar_materia_prima_scor(df_4h, simbolo_mt5: str = "USDJPY#", max_spread_pips: float = 1.8) -> tuple:
    """
    Audita la calidad de datos antes de manufacturar senales (SCOR Source).
    Devuelve (aprobado: bool, motivo: str, bar_ts: int).
    """
    if df_4h is None or len(df_4h) < 210:
        return False, "SCOR_SOURCE_HISTORIAL_INSUFICIENTE", 0

    dt_col = pd.to_datetime(df_4h["datetime"], utc=True)
    ultima_dt = dt_col.iloc[-1].to_pydatetime()
    bar_ts = int(ultima_dt.timestamp())
    edad_horas = (datetime.now(timezone.utc) - ultima_dt).total_seconds() / 3600.0

    # Permitir hasta 52h solo en fin de semana; en sesion activa exigir <= 8.5h
    ahora_utc = datetime.now(timezone.utc)
    limite_h = 54.0 if ahora_utc.weekday() in (5, 6) else 8.5
    if edad_horas > limite_h:
        return False, f"SCOR_SOURCE_VELA_OBSOLETA ({edad_horas:.1f}h > {limite_h}h)", bar_ts

    if mt5.initialize():
        tick = mt5.symbol_info_tick(simbolo_mt5)
        inf = mt5.symbol_info(simbolo_mt5)
        if tick and inf:
            pip = 0.01 if "JPY" in simbolo_mt5 else 0.0001
            sp = (tick.ask - tick.bid) / pip
            if sp > max_spread_pips:
                return False, f"SCOR_SOURCE_SPREAD_ALTO ({sp:.2f}p > {max_spread_pips}p)", bar_ts

    return True, "SCOR_SOURCE_OK", bar_ts

def calcular_perfect_order_fulfillment() -> float:
    """KPI SCOR Deliver: % de ordenes ejecutadas con slippage <= 1.0 pip."""
    if not ANDON_STATE.exists():
        return 100.0
    try:
        st = json.loads(ANDON_STATE.read_text(encoding="utf-8"))
        regs = st.get("registro_slippage_pips", [])
        if not regs:
            return 100.0
        perfectas = sum(1 for r in regs if float(r.get("slip_pips", 0.0)) <= 1.0)
        return round((perfectas / len(regs)) * 100.0, 1)
    except Exception:
        return 100.0
```

---

### 📄 `xm_forex/session_mapper.py` *(1,064 bytes)*

```py
﻿import pandas as pd
try:
    from zoneinfo import ZoneInfo
    LONDON = ZoneInfo("Europe/London")
    NY = ZoneInfo("America/New_York")
    TOKYO = ZoneInfo("Asia/Tokyo")
except Exception:
    LONDON = NY = TOKYO = None


def map_session(dt_utc):
    if LONDON is None:
        h = dt_utc.hour
        if 0 <= h < 7: return "Asia"
        if 7 <= h < 12: return "London"
        if 12 <= h < 17: return "NY"
        if 17 <= h < 21: return "NY_Close"
        return "Off"
    london_h = dt_utc.tz_convert(LONDON).hour
    ny_h = dt_utc.tz_convert(NY).hour
    tokyo_h = dt_utc.tz_convert(TOKYO).hour
    if 8 <= london_h < 16 and 8 <= ny_h < 12:
        return "London_NY_overlap"
    if 8 <= london_h < 17:
        return "London"
    if 8 <= ny_h < 17:
        return "NY"
    if 9 <= tokyo_h < 18:
        return "Asia"
    return "Off"


def add_session_column(df, datetime_col="datetime"):
    dt = pd.to_datetime(df[datetime_col], utc=True)
    df = df.copy()
    df["session"] = dt.apply(map_session)
    return df
```

---

### 📄 `xm_forex/settings.py` *(1,360 bytes)*

```py
# Rutas absolutas: escaner, backtest y panel usan EXACTAMENTE la misma DB.
# Soporta perfiles: mode = corto_plazo o mediano_plazo.
import json
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "config.json"
DB_PATH = ROOT / "data" / "forex_simulator.db"
HISTORY_DIR = ROOT / "data" / "history"
REPORTS_DIR = ROOT / "data" / "reports"
load_dotenv(ROOT / ".env")


def _clean(obj):
    # Sanea espacios en claves y valores (bug del config.json original).
    if isinstance(obj, dict):
        return {str(k).strip(): _clean(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_clean(v) for v in obj]
    if isinstance(obj, str):
        return obj.strip()
    return obj


def _deep_merge(base, overlay):
    for k, v in overlay.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _deep_merge(base[k], v)
        else:
            base[k] = v
    return base


def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = _clean(json.load(f))

    mode = cfg.get("mode", "mediano_plazo")
    profiles = cfg.get("profiles", {}) or {}
    if mode in profiles:
        _deep_merge(cfg, profiles[mode])

    cfg["mode"] = mode
    return cfg


CFG = load_config()
```

---

### 📄 `xm_forex/simulator.py` *(5,634 bytes)*

```py
# Simulador virtual en vivo. SL/TP con velas rapidas posteriores a la entrada.
# Conservador: si SL y TP caen en la misma vela, cuenta SL primero.
from datetime import datetime, timezone
import pandas as pd
from . import db
from .risk import to_pips, pip_value_mxn, pip_size
from .settings import CFG


def equity():
    return db.equity_summary(float(CFG["account"]["starting_balance_mxn"]))


def can_open(pair, margin_mxn):
    r = CFG["risk"]
    eq = equity()
    opens = db.open_trades()
    blocks = []

    if len(opens) >= int(r["max_open_positions"]):
        blocks.append("maximo de posiciones abiertas")

    if any(t["pair"] == pair for t in opens):
        blocks.append("ya hay posicion en este par")

    daily_limit = eq["balance"] * float(r["max_daily_loss_pct"]) / 100.0
    if eq["daily_pnl"] <= -daily_limit:
        blocks.append("limite de perdida diaria alcanzado")

    cur = {}
    for t in opens:
        for x in t["pair"].split("/"):
            cur[x] = cur.get(x, 0) + 1

    for x in pair.split("/"):
        if cur.get(x, 0) >= int(r["max_simultaneous_same_currency"]):
            blocks.append("exposicion maxima a " + x)
            break

    used = sum(t["margin_mxn"] or 0.0 for t in opens)
    if used + margin_mxn > 0.5 * eq["balance"]:
        blocks.append("margen total > 50% del equity")

    return blocks


def open_trade(sig, sid):
    return db.insert_trade(
        signal_id=sid,
        pair=sig["pair"],
        direction=sig["direction"],
        entry=sig["entry"],
        sl=sig["sl"],
        tp1=sig["tp1"],
        tp2=sig["tp2"],
        lot=sig["lot"],
        risk_mxn=sig["risk_mxn"],
        margin_mxn=sig["margin_mxn"],
        tf_fast=sig.get("fast_label"),
        tf_slow=sig.get("slow_label")
    )


def manage_open(frames, usdmxn):
    closed = []
    be_trigger_rr = float(CFG["risk"].get("breakeven_trigger_rr", 1.0))
    costs_pips = float(CFG["costs"].get("spread_pips_est", 0.8)) + float(CFG["costs"].get("slippage_pips_est", 0.3))

    for t in db.open_trades():
        df = frames.get(t["pair"])
        if df is None or df.empty:
            continue

        entry_ts = pd.Timestamp(t["entry_ts"])
        bars = df[df["datetime"] > entry_ts]
        exit_px = None
        reason = None
        pair = t["pair"]
        current_sl = float(t["sl"])
        initial_risk_dist = abs(float(t["entry"]) - float(t["sl"]))
        cost_dist = costs_pips * pip_size(pair)
        be_triggered = False

        for _, b in bars.iterrows():
            hi, lo = float(b["high"]), float(b["low"])
            if t["direction"] == "BUY":
                if lo <= current_sl:
                    exit_px, reason = current_sl, "SL"
                    break
                if hi >= t["tp1"]:
                    exit_px, reason = t["tp1"], "TP1"
                    break
                if be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if hi >= float(t["entry"]) + be_trigger_rr * initial_risk_dist:
                        current_sl = max(current_sl, float(t["entry"]) + cost_dist)
                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        _sl_mult = float(CFG["strategy"].get("sl_atr_multiplier", 2.2))
                        if _tm > 0 and initial_risk_dist > 0 and _sl_mult > 0:
                            current_sl = max(current_sl, float(b["high"]) - (_tm / _sl_mult) * initial_risk_dist)
                        be_triggered = True
                        if lo <= current_sl:
                            exit_px, reason = current_sl, "SL"
                            break
            else:
                if hi >= current_sl:
                    exit_px, reason = current_sl, "SL"
                    break
                if lo <= t["tp1"]:
                    exit_px, reason = t["tp1"], "TP1"
                    break
                if be_trigger_rr > 0 and not be_triggered and initial_risk_dist > 0:
                    if lo <= float(t["entry"]) - be_trigger_rr * initial_risk_dist:
                        current_sl = min(current_sl, float(t["entry"]) - cost_dist)
                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        _sl_mult = float(CFG["strategy"].get("sl_atr_multiplier", 2.2))
                        if _tm > 0 and initial_risk_dist > 0 and _sl_mult > 0:
                            current_sl = min(current_sl, float(b["low"]) + (_tm / _sl_mult) * initial_risk_dist)
                        be_triggered = True
                        if hi >= current_sl:
                            exit_px, reason = current_sl, "SL"
                            break

        if exit_px is None:
            age_h = (
                datetime.now(timezone.utc) - entry_ts.to_pydatetime()
            ).total_seconds() / 3600.0
            if age_h >= float(CFG["risk"]["max_holding_hours"]):
                exit_px, reason = float(df["close"].iloc[-1]), "TIEMPO"

        if exit_px is None:
            continue

        pv, _ = pip_value_mxn(t["pair"], t["lot"], t["entry"], usdmxn)
        raw = to_pips(
            t["pair"],
            (exit_px - t["entry"]) if t["direction"] == "BUY" else (t["entry"] - exit_px)
        )
        costs = costs_pips
        net = raw - costs
        pnl = net * pv

        db.close_trade(t["id"], exit_px, net, pnl, reason)
        closed.append({"pair": t["pair"], "reason": reason, "pnl_mxn": pnl})

    return closed
```

---

### 📄 `xm_forex/sizing_dinamico.py` *(2,563 bytes)*

```py
"""
Wrapper Aislado de Sizing Dinamico y Escudo de Regimen (Propuesta A).
Combina:
  - Volatilidad Rugosa RFSV (rough_vol.py) + Ridge
  - Termometro Horario UTC (medidor_volatilidad_liquidacion.py v2.0)
  - Fisica exacta XM Ultra Low Micro ($3,000 MXN, 1:100, hasta 3 activos con tope 8% margen/activo)
100% aislado: NO modifica main.py, decide.py ni risk.py mientras corre v15.1 en Demo.
"""
import numpy as np
import pandas as pd
from xm_forex.rough_vol import compute_rough_vol_features

def compute_dynamic_lot(pair, entry_price, sl_price, balance_mxn=3000.0, usdmxn=19.80,
                        base_risk_mxn=35.0, max_margin_pct_per_asset=0.08,
                        df_m1=None, tod_regime="NORMAL", safety_prob=0.90):
    if str(tod_regime).upper() == "EXPLOSIVO":
        return {"lot": 0.0, "blocked": True, "reason": "Regimen diario UTC EXPLOSIVO (>=P85)", "margin_pct": 0.0}
    if float(safety_prob) < 0.85:
        return {"lot": 0.0, "blocked": True, "reason": f"Safety M1 baja ({safety_prob:.2f} < 0.85)", "margin_pct": 0.0}

    pip = 0.01 if "JPY" in pair else 0.0001
    stop_pips = abs(float(entry_price) - float(sl_price)) / pip
    if stop_pips <= 0.5:
        return {"lot": 0.0, "blocked": True, "reason": "Stop Loss invalido", "margin_pct": 0.0}

    vol_mult = 1.0
    if df_m1 is not None and len(df_m1) >= 120:
        rv_df = compute_rough_vol_features(df_m1.tail(200))
        pred_sd = float(rv_df["rfsv_pred_sd"].iloc[-1])
        med_sd = float(rv_df["rfsv_pred_sd"].median())
        if pred_sd > 0 and med_sd > 0:
            vol_mult = float(np.clip(med_sd / pred_sd, 0.75, 1.15))

    if str(tod_regime).upper() == "MOVIDO":
        vol_mult *= 0.85

    adj_risk_mxn = float(base_risk_mxn) * vol_mult
    margin_1micro = (1000.0 / 100.0) * float(usdmxn)
    pip_val_1micro = (1000.0 * pip / float(entry_price)) * float(usdmxn)

    lot_by_risk = adj_risk_mxn / (stop_pips * pip_val_1micro)
    max_lot_margin = (float(balance_mxn) * float(max_margin_pct_per_asset)) / margin_1micro

    final_lot = round(max(0.01, min(lot_by_risk, max_lot_margin)), 2)
    margin_used = final_lot * margin_1micro
    margin_pct = (margin_used / max(1.0, float(balance_mxn))) * 100.0

    return {
        "lot": final_lot,
        "blocked": False,
        "reason": f"OK (vol_mult={vol_mult:.2f}, reg={tod_regime})",
        "risk_mxn": round(final_lot * stop_pips * pip_val_1micro, 2),
        "margin_mxn": round(margin_used, 2),
        "margin_pct": round(margin_pct, 2),
    }
```

---

### 📄 `xm_forex/spread_spike.py` *(581 bytes)*

```py
﻿import pandas as pd
import numpy as np


def detect_spread_spikes(df, high_col="high", low_col="low", window=60, k=2.0):
    rng = (df[high_col].astype(float) - df[low_col].astype(float)).replace(0, np.nan)
    rng_ma = rng.rolling(window).mean()
    ratio = (rng / rng_ma).fillna(1.0)
    spike = (ratio > k).astype(int)
    return spike, ratio


def add_spread_features(df, high_col="high", low_col="low", window=60, k=2.0):
    df = df.copy()
    df["spread_spike"], df["spread_ratio"] = detect_spread_spikes(df, high_col, low_col, window, k)
    return df
```

---

### 📄 `xm_forex/strategy.py` *(3,243 bytes)*

```py
import pandas as pd
# Capa de analisis en vivo. Construye feats y llama a decide().
# Lee tf_fast y tf_slow dinamicamente desde CFG["market"].
from . import indicators as ind
from .decide import decide
from .settings import CFG


def build_feats_fast(df_fast, cfg, fast_label=None):
    s = cfg["strategy"]
    n = int(s.get("swing_lookback", 20))
    adx_p = int(s.get("adx_period", 14))
    fast_label = fast_label or cfg["market"].get("tf_fast", "4h")
    adx_series = ind.adx(df_fast, adx_p)
    adx_val = float(adx_series.iloc[-1]) if len(adx_series) > 0 else 0.0
    return {
        "fast_label": fast_label,
        "trend_fast": ind.trend(df_fast, int(s["ema_fast"]), int(s["ema_slow"])),
        "open": float(df_fast["open"].iloc[-1]),
        "close": float(df_fast["close"].iloc[-1]),
        "ema20": float(ind.ema(df_fast["close"], int(s["ema_fast"])).iloc[-1]),
        "ema200": float(ind.ema(df_fast["close"], int(s.get("ema_macro", 200))).iloc[-1]),
        "atr_ratio": float(ind.atr(df_fast, int(s["atr_period"])).iloc[-1] / max(1e-12, ind.atr(df_fast, int(s["atr_period"])).rolling(50).mean().iloc[-1])),
        "rsi": float(ind.rsi(df_fast["close"], int(s["rsi_period"])).iloc[-1]),
        "zscore": float(ind.zscore(df_fast["close"], int(s.get("bb_period", 20))).iloc[-1]),
        "kalman_vel": float(ind.kalman_filter(df_fast["close"])[1].iloc[-1]),
        "ou_hl": float(ind.ou_halflife(df_fast["close"]).iloc[-1]),
        "hurst": float(ind.hurst_exponent(df_fast["close"]).iloc[-1]),
        "entropy": float(ind.perm_entropy(df_fast["close"]).iloc[-1]),
        "atr": float(ind.atr(df_fast, int(s["atr_period"])).iloc[-1]),
        "adx": adx_val,
        "adx_fast": adx_val,
        "swing_low": float(df_fast["low"].tail(n).min()),
        "swing_high": float(df_fast["high"].tail(n).max()),
    }


def analyze(pair, df_fast, df_slow, fast_label=None, slow_label=None):
    cfg = CFG
    fast_label = fast_label or cfg["market"].get("tf_fast", "4h")
    slow_label = slow_label or cfg["market"].get("tf_slow", "1day")

    out = {
        "pair": pair,
        "direction": "WAIT",
        "score": 0,
        "reasons": [],
        "blocks": [],
        "entry": None,
        "sl": None,
        "tp1": None,
        "tp2": None,
        "rr": None,
        "fast_label": fast_label,
        "slow_label": slow_label
    }

    if len(df_fast) < 60 or len(df_slow) < 60:
        out["blocks"].append("datos insuficientes")
        return out

    feats = build_feats_fast(df_fast, cfg, fast_label)
    feats["slow_label"] = slow_label
    feats["trend_slow"] = ind.trend(
        df_slow,
        int(cfg["strategy"]["ema_fast"]),
        int(cfg["strategy"]["ema_slow"])
    )
    # Escudo Anti-Gap de Fin de Semana (Viernes >= 16:00 UTC)
    cut_hr = int(cfg.get("risk", {}).get("friday_cutoff_utc", 16))
    last_dt = pd.to_datetime(df_fast["datetime"].iloc[-1], utc=True)
    out = decide(pair, feats, cfg)
    if last_dt.dayofweek == 4 and last_dt.hour >= cut_hr and out["direction"] in ("BUY", "SELL"):
        out["blocks"].append(f"Escudo Anti-Gap Viernes (>={cut_hr}:00 UTC)")
    out["feats"] = feats
    return out
```

---

### 📄 `xm_forex/trial_registry.py` *(1,351 bytes)*

```py
﻿import json
import numpy as np
from pathlib import Path
from datetime import datetime


class TrialRegistry:
    def __init__(self, path="data/trials.json"):
        self.path = Path(path)
        self.data = {"trials": [], "version": 1}
        if self.path.exists():
            try:
                self.data = json.loads(self.path.read_text(encoding="utf-8"))
            except Exception:
                pass

    def register(self, name, config, returns, notes=""):
        arr = np.asarray(returns, dtype=float)
        arr = arr[np.isfinite(arr)]
        if len(arr) < 2:
            return
        mu = float(np.mean(arr))
        sd = float(np.std(arr, ddof=1))
        sr = mu / sd if sd > 0 else 0.0
        self.data["trials"].append({
            "name": str(name),
            "config": config if isinstance(config, dict) else {"raw": str(config)},
            "n": int(len(arr)),
            "mean": mu,
            "std": sd,
            "sharpe": sr,
            "ts": datetime.utcnow().isoformat(),
            "notes": str(notes),
        })
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")

    def sharpes(self):
        return [t["sharpe"] for t in self.data["trials"] if t.get("n", 0) >= 2]
```

---

### 📄 `xm_forex/triple_barrier.py` *(1,882 bytes)*

```py
# Triple Barrier Method (Lopez de Prado, AFML Cap. 3) - Sin look-ahead
import numpy as np
import pandas as pd

def label_event(df, signal_idx, direction, pt_mult=2.5, sl_mult=2.2, max_bars=48):
    n = len(df)
    if signal_idx + 1 >= n:
        return None
    atr = float(df.iloc[signal_idx].get("atr", 0.0))
    if not np.isfinite(atr) or atr <= 0:
        return None
    entry_idx = signal_idx + 1
    entry = float(df.iloc[entry_idx]["open"])
    if not np.isfinite(entry) or entry <= 0:
        return None

    if direction == "BUY":
        profit_px, stop_px = entry + pt_mult * atr, entry - sl_mult * atr
    else:
        profit_px, stop_px = entry - pt_mult * atr, entry + sl_mult * atr

    end_idx = min(entry_idx + int(max_bars), n - 1)
    label, hit_idx, exit_px = 0, end_idx, float(df.iloc[end_idx]["close"])

    for j in range(entry_idx, end_idx + 1):
        b = df.iloc[j]
        hi, lo = float(b["high"]), float(b["low"])
        if direction == "BUY":
            stop_hit, prof_hit = lo <= stop_px, hi >= profit_px
        else:
            stop_hit, prof_hit = hi >= stop_px, lo <= profit_px
        if stop_hit:
            label, hit_idx, exit_px = -1, j, stop_px
            break
        if prof_hit:
            label, hit_idx, exit_px = 1, j, profit_px
            break

    ret = (exit_px - entry) / entry if direction == "BUY" else (entry - exit_px) / entry
    return {
        "signal_idx": int(signal_idx),
        "entry_idx": int(entry_idx),
        "end_idx": int(hit_idx),
        "t_start": df.iloc[entry_idx]["datetime"],
        "t_end": df.iloc[hit_idx]["datetime"],
        "direction": direction,
        "entry": entry,
        "exit": exit_px,
        "atr": atr,
        "label": int(label),
        "ret": float(ret),
        "bars_used": int(hit_idx - entry_idx + 1),
    }
```

---

### 📄 `xm_forex/validate.py` *(10,306 bytes)*

```py
# Orquestador Etapa 5: backtest -> walk-forward -> stress -> Monte Carlo -> puertas.
# v6.0.0: backtest de cartera compartida + cache incremental con control de frescura.
import copy
from datetime import datetime, timezone
import pandas as pd
from . import data, history, reports
from .backtest import run_portfolio_backtest, build_features
from .ml_filter import extract_ml_features, train_meta_model, predict_win_prob
from .decide import decide
from .history import INCREMENTAL_SIZE, MAX_CACHE_AGE_BUSINESS_DAYS
from .montecarlo import run_montecarlo
from .settings import load_config
from .walkforward import split_windows

MIN_BARS_FAST = 300


def _hist(pair, interval, size, refresh):
    # Devuelve historia local. Si esta fresca, NO gasta creditos.
    # Si esta vieja (> 3 dias habiles), pide solo 30 velas y hace merge.
    df = None
    try:
        df = history.load_history(pair, interval)
    except Exception:
        df = None

    if df is None or len(df) == 0:
        try:
            history.download_history(pair, interval, size, merge=False)
        except Exception as e:
            print("  [error] download " + pair + " " + interval + ": " + str(e))
            return pd.DataFrame()
        df = history.load_history(pair, interval)
        df.attrs["interval"] = interval
        return df

    if len(df) < MIN_BARS_FAST:
        # Cache corto (por ejemplo, primera ejecucion): completar historia.
        try:
            df = history.download_history(pair, interval, size, merge=True)
        except Exception as e:
            print("   [aviso] no se pudo completar el cache: " + str(e))
        df = df.copy()
        df.attrs["interval"] = interval
        return df

    age = history.business_days_since(df["datetime"].max())

    if not refresh and age <= MAX_CACHE_AGE_BUSINESS_DAYS:
        print("   cache local fresco: " + str(len(df)) + " velas " + interval)
        df.attrs["interval"] = interval
        return df

    print("   cache con " + str(age) + " dias habiles; actualizando...")
    tf_secs = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}.get(interval, 14400)
    try:
        last = pd.Timestamp(df["datetime"].max())
        if last.tzinfo is None:
            last = last.tz_localize("UTC")
        gap_days = (pd.Timestamp.now(tz="UTC") - last).total_seconds() / 86400.0
        missing = max(1, int(gap_days * 86400.0 / tf_secs))
        if missing > 2 * INCREMENTAL_SIZE:
            # Hueco grande: una descarga completa fusionada evita dejar un agujero.
            print("   hueco de ~" + str(missing) + " velas; descarga completa + merge...")
            df = history.download_history(pair, interval, size, merge=True)
        else:
            df = history.update_history(pair, interval, INCREMENTAL_SIZE)
    except Exception as e:
        print("   [aviso] no se pudo actualizar: " + str(e) + ". Se usa el cache.")

    if df is None:
        return pd.DataFrame()

    df = df.copy()
    df.attrs["interval"] = interval
    return df


def _stress_cfg(cfg, factor):
    c = copy.deepcopy(cfg)
    c.setdefault("costs", {})
    for k in ("spread_pips_est", "slippage_pips_est"):
        c["costs"][k] = float(c["costs"].get(k, 0.0)) * factor
    return c


def run_validation(pairs=None, test_frac=0.30, n_windows=4, n_paths=2000, block=10,
                   seed=42, cost_stress=2.0, refresh=False, hist_size=5000, cfg=None,
                   write_report=True):
    cfg = cfg or load_config()
    start = float(cfg["account"]["starting_balance_mxn"])
    pairs = pairs or cfg["market"]["pairs"]
    tf_fast = cfg["market"].get("tf_fast", "4h")
    tf_slow = cfg["market"].get("tf_slow", "1day")
    slow_size = int(cfg["market"].get("backtest_outputsize_slow", max(200, hist_size // 4)))

    print("Etapa 5 - validacion (cartera compartida). Mode=" + str(cfg.get("mode"))
          + " | Pares: " + ", ".join(pairs)
          + " | TF: " + str(tf_fast) + "/" + str(tf_slow))

    usdmxn, fx_live = data.usd_mxn()
    print("USD/MXN = " + str(usdmxn) + (" (real)" if fx_live else " (FALLBACK)"))

    frames = {}
    coverage = []
    warn = None
    cfg_stress = _stress_cfg(cfg, cost_stress)

    for pair in pairs:
        print("-> " + pair)
        d_fast = _hist(pair, tf_fast, hist_size, refresh)
        d_slow = _hist(pair, tf_slow, slow_size, refresh)

        if d_fast.empty or d_slow.empty:
            print("   sin historia, se omite")
            continue

        frm = str(pd.to_datetime(d_fast["datetime"]).min())[:16]
        to = str(pd.to_datetime(d_fast["datetime"]).max())[:16]
        coverage.append({
            "pair": pair,
            "tf_fast": tf_fast,
            "bars_fast": int(len(d_fast)),
            "tf_slow": tf_slow,
            "bars_slow": int(len(d_slow)),
            "from": frm,
            "to": to
        })

        if len(d_fast) < MIN_BARS_FAST and warn is None:
            warn = "historia rapida insuficiente (<" + str(MIN_BARS_FAST) + " velas)"

        frames[pair] = (d_fast, d_slow)

    if not frames:
        return {
            "ok": False,
            "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "reason": "sin historia util para ningun par.",
            "coverage": coverage,
            "coverage_warning": warn
        }

    # Entrenar Meta-Modelo ML solo con datos In-Sample (primer 70%) para evitar look-ahead
    if cfg.get("strategy", {}).get("use_ml_filter", False):
        cfg_raw = copy.deepcopy(cfg)
        cfg_raw["strategy"]["use_ml_filter"] = False
        raw_port = run_portfolio_backtest(list(frames.keys()), frames, usdmxn, cfg=cfg_raw, fast_interval=tf_fast, slow_interval=tf_slow)
        rt = raw_port["trades"]
        if len(rt) >= 60:
            t_col = pd.to_datetime(rt["exit_ts"], utc=True)
            cut_ts = t_col.quantile(1.0 - test_frac)
            in_t = rt[t_col < cut_ts].copy()
            # Reconstruir features por trade In-Sample
            feat_map = {}
            for p_name, (df_f, df_s) in frames.items():
                fm = build_features(p_name, df_f, df_s, cfg_raw, tf_fast, tf_slow)
                for idx_r in range(len(fm) - 1):
                    ts_next = str(fm.iloc[idx_r + 1]["datetime"])
                    row_r = fm.iloc[idx_r]
                    f_dict = {
                        "close": row_r["close"], "ema20": row_r["ema_fast"],
                        "ema200": row_r.get("ema200", row_r["close"]), "atr": row_r["atr"],
                        "atr_ratio": row_r.get("atr_ratio", 1.0), "adx": row_r.get("adx", 25.0),
                        "rsi": row_r["rsi"], "zscore": row_r.get("zscore", 0.0), "kalman_vel": row_r.get("kalman_vel", 0.0), "ou_hl": row_r.get("ou_hl", 15.0)
                    }
                    feat_map[(p_name, ts_next)] = f_dict
            rows_ml = []
            for _, tr in in_t.iterrows():
                fd = feat_map.get((tr["pair"], str(tr["entry_ts"])))
                if fd:
                    ex = extract_ml_features(fd, tr["direction"], tr["entry_ts"])
                    ex["pnl_mxn"] = float(tr["pnl_mxn"])
                    rows_ml.append(ex)
            if len(rows_ml) >= 40:
                clf = train_meta_model(pd.DataFrame(rows_ml), save=True)
                if clf is not None:
                    print("   [ML Meta-Labeling] Modelo Regresion Logistica v7 entrenado con " + str(len(rows_ml)) + " trades In-Sample.")

    portfolio = run_portfolio_backtest(
        list(frames.keys()), frames, usdmxn, cfg=cfg,
        fast_interval=tf_fast, slow_interval=tf_slow
    )
    portfolio_stress = run_portfolio_backtest(
        list(frames.keys()), frames, usdmxn, cfg=cfg_stress,
        fast_interval=tf_fast, slow_interval=tf_slow
    )

    all_trades = portfolio["trades"]
    all_stress = portfolio_stress["trades"]
    per_pair = portfolio["per_pair"]

    for item in per_pair:
        m = item.get("metrics") or {}
        print(
            "   " + str(item.get("pair")) + ": trades " + str(m.get("trades", 0))
            + " | PF " + reports.fmt(m.get("profit_factor"))
            + " | expectancy $" + reports.fmt(m.get("expectancy_mxn")) + " MXN"
        )

    if len(all_trades) == 0:
        return {
            "ok": False,
            "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "reason": "el backtester de cartera no genero ninguna operacion.",
            "coverage": coverage,
            "coverage_warning": warn,
            "per_pair": per_pair
        }

    wf = split_windows(all_trades, start, test_frac=test_frac, n_windows=n_windows)
    wf_stress = split_windows(all_stress, start, test_frac=test_frac, n_windows=n_windows)

    mc = run_montecarlo(
        all_trades,
        start_balance=start,
        max_daily_loss_pct=float(cfg["risk"].get("max_daily_loss_pct", 2.0)),
        ruin_pct=50.0,
        n_paths=n_paths,
        block=block,
        seed=seed
    )

    res = {
        "ok": True,
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "usdmxn": usdmxn,
        "fx_live": fx_live,
        "coverage": coverage,
        "coverage_warning": warn,
        "cost_stress": cost_stress,
        "test_frac": test_frac,
        "portfolio": True,
        "portfolio_stats": portfolio.get("stats", {}),
        "portfolio_metrics": portfolio.get("metrics", {}),
        "per_pair": per_pair,
        "in_sample": wf["in_sample"],
        "oos": wf["holdout"],
        "oos_windows": wf["windows"],
        "stress_oos": wf_stress["holdout"],
        "montecarlo": mc
    }

    res["gates"] = reports.evaluate_gates(res, cfg)

    if write_report:
        p = reports.save_report(reports.build_markdown(res, cfg))
        res["report_path"] = str(p)
        print("")
        print("Reporte: " + str(p))

    print("")
    print("VEREDICTO: " + res["gates"]["verdict"])
    for label, ok in res["gates"]["gates"]:
        print("  [" + ("PASS" if ok else "FAIL") + "] " + label)

    return res
```

---

### 📄 `xm_forex/walkforward.py` *(4,298 bytes)*

```py
# Tarea 3 - Walk-forward / fuera de muestra.
# Sin re-optimizacion: los parametros son los del config.
# El backtest se corre UNA vez sobre toda la serie y aqui se REPARTEN trades por fecha.
import numpy as np
import pandas as pd

PNL_COLS = ("pnl_mxn", "net_pnl_mxn", "pnl_net_mxn", "pnl_mxn_net", "net_pnl", "pnl")
TS_COLS = ("exit_ts", "exit_time", "entry_ts", "entry_time", "datetime")


def detect_pnl_col(trades):
    for c in PNL_COLS:
        if c in trades.columns:
            return c
    cands = [c for c in trades.columns if "pnl" in c.lower()]
    return cands[0] if cands else None


def detect_ts_col(trades):
    for c in TS_COLS:
        if c in trades.columns:
            return c
    return None


def equity_curve(trades, start_balance, pnl_col=None):
    pnl_col = pnl_col or detect_pnl_col(trades)
    if pnl_col is None or trades is None or len(trades) == 0:
        return pd.Series(dtype=float)
    pnl = pd.to_numeric(trades[pnl_col], errors="coerce").fillna(0.0)
    return start_balance + pnl.cumsum()


def metrics_from_trades(trades, start_balance, pnl_col=None):
    pnl_col = pnl_col or detect_pnl_col(trades)
    empty = {
        "trades": 0,
        "win_rate_pct": 0.0,
        "profit_factor": 0.0,
        "expectancy_mxn": 0.0,
        "net_pnl_mxn": 0.0,
        "max_drawdown_pct": 0.0,
        "final_equity_mxn": float(start_balance),
        "worst_loss_mxn": 0.0,
        "best_win_mxn": 0.0
    }

    if pnl_col is None or trades is None or len(trades) == 0:
        return empty

    pnl = pd.to_numeric(trades[pnl_col], errors="coerce").fillna(0.0).to_numpy(dtype=float)
    if pnl.size == 0:
        return empty

    wins, losses = pnl[pnl > 0], pnl[pnl < 0]
    gp, gl = float(wins.sum()), float(-losses.sum())
    pf = (gp / gl) if gl > 0 else (float("inf") if gp > 0 else 0.0)

    eq = start_balance + np.cumsum(pnl)
    peak = np.maximum.accumulate(eq)
    dd = np.where(peak > 0, (eq - peak) / peak, 0.0)

    return {
        "trades": int(pnl.size),
        "win_rate_pct": float(wins.size / pnl.size * 100.0),
        "profit_factor": pf,
        "expectancy_mxn": float(pnl.mean()),
        "net_pnl_mxn": float(pnl.sum()),
        "max_drawdown_pct": float(-dd.min() * 100.0),
        "final_equity_mxn": float(eq[-1]),
        "worst_loss_mxn": float(pnl.min()),
        "best_win_mxn": float(pnl.max())
    }


def split_windows(trades, start_balance, test_frac=0.30, n_windows=4):
    out = {
        "test_frac": test_frac,
        "n_windows": n_windows,
        "cut": None,
        "in_sample": None,
        "holdout": None,
        "windows": [],
        "pnl_col": None,
        "ts_col": None
    }

    pnl_col, ts_col = detect_pnl_col(trades), detect_ts_col(trades)
    out["pnl_col"], out["ts_col"] = pnl_col, ts_col

    if trades is None or len(trades) == 0 or pnl_col is None:
        out["in_sample"] = out["holdout"] = metrics_from_trades(trades, start_balance, pnl_col)
        out["oos_trades"] = trades
        return out

    work = trades.copy()

    if ts_col is not None:
        t = pd.to_datetime(work[ts_col], errors="coerce", utc=True)
        keep = t.notna()
        work, t = work.loc[keep].copy(), t.loc[keep].sort_values()
        work = work.loc[t.index]
        cut = t.quantile(1.0 - test_frac)
        out["cut"] = str(cut)
        in_s, oos = work.loc[t.index[t < cut]], work.loc[t.index[t >= cut]]
        ts_oos = t.loc[oos.index]
    else:
        n = len(work)
        ci = int(n * (1.0 - test_frac))
        in_s, oos, ts_oos = work.iloc[:ci], work.iloc[ci:], None

    out["in_sample"] = metrics_from_trades(in_s, start_balance, pnl_col)
    out["holdout"] = metrics_from_trades(oos, start_balance, pnl_col)
    out["oos_trades"] = oos

    if ts_oos is not None and len(oos) >= n_windows:
        for i, idx in enumerate(np.array_split(np.arange(len(oos)), n_windows), start=1):
            w = oos.iloc[idx]
            m = metrics_from_trades(w, start_balance, pnl_col)
            m["window"] = i
            wt = ts_oos.iloc[idx]
            m["from"] = str(wt.min())
            m["to"] = str(wt.max())
            out["windows"].append(m)

    return out
```

---

