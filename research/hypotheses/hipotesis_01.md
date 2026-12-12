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

