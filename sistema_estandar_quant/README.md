# `sistema_estandar_quant` — Regime-Aware Volatility-Scaled Engine with Triple-Barrier, Meta-Labeling & Bóvedas Pareto

> **Arquitectura Estandarizada de Ingeniería Financiera + Ingeniería Industrial (`Pareto 80/20` / `Six Sigma` / `Kaizen`)**  
> **Modalidad Operativa:** Co-Piloto de Decisión en Tiempo Real (Operador Humano + IA) sobre MetaTrader 5 (`100% Solo Lectura` / Candado `SOLO DEMO`)

---

## 0. Piedra Fundamental: Objetivo de Cuenta (`Semi-Single-Shot 20x` con Bóvedas) y Finalidad de Pareto / Six Sigma

Toda la ingeniería cuantitativa de este sistema está gobernada por un principio claro e innegociable:

1. **La Naturaleza del Objetivo (`Semi-Single-Shot 20x` con Bóvedas de Rescate):**
   * Operamos un cartucho inicial acotado (`$3,000 MXN`) buscando una expansión apalancada **`20x`** (`$60,000 MXN`) respaldada por **bóvedas escalonadas de retiro** para asegurar capital en el camino.
   * En su estado base, una estrategia de este tipo ofrece aproximadamente un **`80%` de probabilidad de lograr el objetivo a la primera y un `20%` de probabilidad de perder el cartucho** (riesgo que, si se repite sin mejorar el proceso, lleva estadísticamente a perderlo todo a mediano plazo).
2. **La Finalidad Real de Pareto `80/20`, Six Sigma y Kaizen:**
   * **Atacar el `20%` de fracaso y expandir el `80%` de éxito:** El propósito de aplicar **Pareto `80/20`** no es solo administrar retiros, sino **identificar y eliminar sistemáticamente todo factor que produzca ese `20%` de escenarios de pérdida** (horarios tóxicos, días erráticos, regímenes de ruido, saltos macro o spreads altos —cualquier causa que los datos revelen—) y **incorporar todas las herramientas cuantitativas que empujen ese `80%` de victoria lo más cerca posible del `95%+`**.
   * **Six Sigma (`DMAIC`) + Monte Carlo + Kaizen:** Cada herramienta estandarizada que se incrusta en las 4 capas debe demostrar en simulación **Monte Carlo** y **Walk-Forward** que **aumenta la tasa de acierto, eleva la probabilidad de alcanzar la meta `20x` con bóvedas y reduce la probabilidad de pérdida del cartucho**.

---

## 1. Estándar Arquitectónico de 4 Capas (`Regime-Aware Volatility-Scaled Engine`)

Para ejecutar esa tesis financiera con máximo rigor matemático, el motor se estructura en cuatro capas institucionales estandarizadas (basadas en Marcos López de Prado, *AFML*, y sistemas *CTA / Volatility-Managed*), normalizadas a la estructura empírica real de cada activo:

| Capa del Sistema | Archivo | Estándar Institucional Base | Normalización a la Estructura Real |
| :--- | :--- | :--- | :--- |
| **1. Detección de Régimen (El Filtro)** | `capa1_regimen.py` | *Regime-Switching* (Adams & MacKay), *Jump-Diffusion* (Merton) y Filtro *CUSUM* (López de Prado). | Detección Bayesiana en línea (**BOCPD**), filtro de saltos extremos ($\vert z_t \vert > 3.25$), muestreo de eventos **CUSUM** y **Entropía-Complejidad** para conmutar entre **Inercia CTA** y **Breakout de Compresión**, apagando el sistema ante pánico o ruido. |
| **2. Proyección y Señal (El Mapa)** | `capa2_cono_volatilidad.py` | **Cono Log-Normal ($\sigma \cdot \sqrt{t}$)** de opciones y *VaR* paramétrico (GBM). | Calibración dinámica de $\sigma_t$ mediante estimadores OHLC (**Parkinson**, **Garman-Klass**), **GJR-GARCH(1,1)** y **HAR-RV**, ajustando las bandas (`68%`, `95%`, `99%`) por asimetría y curtosis mediante **Cornish-Fisher**. |
| **3. Ejecución y Barreras (El Gatillo)** | `capa3_triple_barrera.py` | **Método de la Triple Barrera** (López de Prado) y *First-Passage Time*. | Barrera Superior (`TP1` parcial + Break-Even, `TP2`), Barrera Inferior (`SL` de cola `EVT`) y Barrera Vertical (`Time-Stop` intradía), con probabilidad real de toque corregida por observación discreta (**BGK**) e innovaciones **t-Student**. |
| **4. Meta-Labeling, Bóvedas y Riesgo** | `capa4_meta_labeling_riesgo.py` | *Meta-Labeling*, *Volatility Targeting*, Criterio de Kelly y Bóvedas Pareto. | Meta-modelo lineal regularizado (*Out-of-Sample* purgado) que estima $P_{\text{meta}}$ para modular el lotaje y apalancamiento efectivo (*Kelly Bayesiano + CVaR*), ejecuta los hitos de **Bóveda Pareto** y aplica escudos **Six Sigma (`Cpk` Spread + `CUSUM` Andon)**. |
| **5. Validación y Co-Piloto en Vivo** | `motor_validacion_y_vivo.py` | *Walk-Forward Purgado*, Monte Carlo Bóveda `20x` y Monitoreo Pasivo MT5. | Ejecuta auditoría ciega histórica sin *data leakage*, mide probabilidad de rescate de Bóveda y opera en vivo en PC local emitiendo fichas de decisión y alertas sonoras (`0` órdenes automáticas). |

---

## 2. Preservación del Repositorio

Ningún módulo, estudio en RAM o bitácora previa (`xm_forex/`, `estudio_probabilidad_grafica/`, `copiloto_gen4_conos.py`, `ESPECIFICACION_MAESTRA_GEN4.md`, `BITACORA_KAIZEN.md`) es eliminado. `sistema_estandar_quant/` constituye la **arquitectura normada y limpia** que ensambla estas herramientas bajo estándares institucionales.
