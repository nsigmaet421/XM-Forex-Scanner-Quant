# XM Forex & Crypto Quantitative Scanner — Arquitectura Híbrida (Python/MT5 + IA)

## 1. Filosofía Operativa (Desk Híbrido)
Este sistema combina la velocidad de cálculo y ejecución local de **Python + MetaTrader 5 (MT5)** con la capacidad de síntesis, contexto macroeconómico y gestión de riesgo institucional de un **LLM (IA)**.

### División de Responsabilidades
* **Motor Local (Python + MT5) — *Los Ojos y la Calculadora*:**
  * Conexión directa en tiempo real con la API de `MetaTrader5`.
  * Extracción de precios (`Bid`/`Ask`), cálculo de `Spread`, volatilidad estadística (`RadioCono`), expansión de rango (`ExpCono`) y desviación normalizada (`Z-Score`).
  * Ejecución de scripts puntuales bajo demanda para validar hipótesis estadísticas antes de operar.
* **Inteligencia Artificial (LLM) — *El Estratega y Gestor de Riesgo*:**
  * **Interpretación Matemática:** Lectura de anomalías estadísticas, regímenes de volatilidad y detección de trampas de costos (ej. *Peaje* excesivo).
  * **Filtro Fundamental y Macro:** Contextualización de catalizadores (bancos centrales, liquidez global, flujos institucionales, calendario económico) que puedan invalidar modelos puramente estadísticos.
  * **Ingeniería de Operaciones:** Cálculo profesional de **Stop Loss (SL)** (evitando ruido de mercado), **Take Profit (TP)** (basado en expansión esperada) y **Lotaje exacto** (gestión estricta de riesgo por porcentaje de cuenta y apalancamiento).
  * **Iteración Continua:** Solicitud de nuevas métricas o módulos al script de Python cuando un activo requiera mayor profundidad de análisis.

---

## 2. Flujo de Trabajo Estándar (SOP)

1. **Escaneo de Telemetría (Python):** Correr el escáner en vivo para obtener la radiografía actual de los activos monitoreados.
2. **Filtro de Viabilidad (Regla del Peaje):**
   * Descartar automáticamente marcos temporales donde el `Peaje` (`Spread / RadioCono`) consuma una porción crítica del movimiento esperado (ej. `> 15% - 20%`).
   * Priorizar activos con expansión de volatilidad (`ExpCono > 1.0x`) y sin sobreextensión extrema (`Z-Score` controlado), salvo estrategias explícitas de reversión a la media.
3. **Auditoría IA (Macro + Estructura):** Pasar el output de consola al LLM para cruzar los datos cuantitativos con el contexto macroeconómico actual.
4. **Profundización (Opcional):** Si la IA detecta falta de información (ej. correlación multi-timeframe, volumen relativo o sesgo direccional), se añade un script puntual para extraer el dato exacto.
5. **Estructuración del Trade:** La IA define niveles exactos de entrada, SL, TP, Ratio Riesgo/Beneficio (R:R) y lotaje acorde al balance y palanca (`1:100`).

---

## 3. Diccionario de Métricas Actuales

| Métrica | Significado Técnico | Uso en la Toma de Decisiones |
| :--- | :--- | :--- |
| **Bid / Ask** | Precios actuales de venta y compra en el bróker (XM). | Referencia exacta para ejecución y cálculo de fricción. |
| **Spread** | Diferencia `Ask - Bid`. | Costo inmediato de abrir la posición. |
| **RadioCono (1h)** | Rango de movimiento estadístico esperado en 1 hora. | Define el potencial real de desplazamiento del activo. |
| **Peaje (%)** | Relación `Spread / RadioCono`. | Mide qué porcentaje del movimiento esperado se lleva el bróker. **Bajo (<5%) = Óptimo / Alto (>20%) = Inviable.** |
| **ExpCono** | Factor de expansión o contracción de la volatilidad actual frente a su media. | `< 1.0x` indica compresión/rango; `> 1.0x` indica expansión activa. |
| **z1h (Z-Score)** | Desviaciones estándar del precio respecto a su media en 1h. | Mide qué tan estirado está el movimiento (`0` = centro, `> +2` o `< -2` = extremo estadístico). |

---

## 4. Changelog & Roadmap de Mejoras Probabilísticas
* [x] **v1.0:** Conexión MT5, telemetría básica en vivo (`Spread`, `RadioCono1h`, `Peaje`, `ExpCono`, `z1h`).
* [x] **v1.1:** Integración de flujo operativo híbrido (Python + IA para filtro macro y gestión de riesgo).
* [ ] **v1.2 (Próximo paso):** Añadir confirmación multi-timeframe (ej. `z4h` / `RadioCono4h`) y métrica de volumen relativo / liquidez por sesión.
* [ ] **v1.3:** Módulo de cálculo automático de lotaje dinámico según balance de cuenta y distancia de SL.
