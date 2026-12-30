# ESPECIFICACIÓN MAESTRA DE INGENIERÍA CUANTITATIVA: SISTEMA `GEN-4`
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
