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
