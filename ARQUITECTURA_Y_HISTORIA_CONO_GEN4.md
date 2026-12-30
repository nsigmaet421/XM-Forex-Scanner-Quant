# Arquitectura Gen-4: El Cono de Probabilidades, Su Historia y el Nuevo Paradigma Humano + IA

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
