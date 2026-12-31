# NUEVA ETAPA: DESK CUANTITATIVO HÍBRIDO (PYTHON ECONOMÉTRICO + IA)

> **Aviso de Arquitectura para Auditores y Desarrolladores:**  
> Este documento constituye la especificación técnica y operativa de la **Nueva Era del Sistema (v2.0+ — Desk Cuantitativo Híbrido)**.  
> Los motores autónomos desarrollados en fases anteriores (`Gen-1` a `Gen-4`, `Copiloto Multi-Cono v68.2` y `Motor Estrella USDJPY`) **se conservan íntegros en el repositorio** como legado histórico, referencia matemática y línea de señales automáticas. Sin embargo, a partir de **diciembre de 2026**, la línea principal de investigación, análisis y toma de decisiones evoluciona hacia una arquitectura institucional asistida por Inteligencia Artificial (`quant_lab/` + suite de ejecución bajo demanda).

---

## 1. Contexto de Evolución: ¿Por qué pasamos de Bots Autónomos a un Desk Híbrido?

Durante las primeras generaciones del proyecto (`v1.0` a `v68.2`), el objetivo fue construir un motor 100% autónomo capaz de calcular volatilidad condicional (`GJR-GARCH`, `HAR-RV`), construir conos probabilísticos empíricos, medir desorden mediante entropía de permutación (`perm_entropy`) y dimensionar riesgo mediante Criterio de Kelly Bayesiano.

Al auditar el desempeño real y someter los modelos a pruebas de estrés en mercado vivo, identificamos **cuatro limitaciones estructurales** inherentes a cualquier algoritmo cerrado que opera sin supervisión econométrica superior:

1. **Ceguera Macroeconómica y de Microestructura Horaria:**  
   Un modelo basado exclusivamente en series de precios desconoce si una compresión de volatilidad ocurre por acumulación institucional previa a una ruptura o simplemente porque son las `23:45 UTC` (*rollover* bancario diario) o víspera de cierre anual (30–31 de diciembre), momentos donde los spreads se ensanchan artificialmente y las señales técnicas son trampas de liquidez.
2. **Sesgos Estadísticos en Muestras Finitas:**  
   En ventanas intradía cortas (`100` a `300` velas), estimadores clásicos como el Exponente de Hurst por Rango Reescalado (*R/S*) o la vida media de reversión (*Half-Life*) por Mínimos Cuadrados Ordinarios (OLS) sufren sesgos matemáticos conocidos que inflan la persistencia aparente o subestiman el tiempo real de reversión.
3. **Correlación Oculta y Riesgo Sistémico de Portafolio:**  
   Cuando un escáner evalúa múltiples activos de forma aislada (por ejemplo, `EURJPY#`, `GBPJPY#` y `USDJPY#`), puede emitir señales simultáneas que en el papel parecen diversificadas, pero que en la práctica representan una única apuesta apalancada contra la misma divisa (`correlación > 0.80`).
4. **Selección Adversa en la Ejecución:**  
   Entrar sistemáticamente a mercado en el instante en que se cruza un umbral técnico suele implicar pagar el pico de una vela climática (`Z-Score > +2.3`), exponiendo el Stop Loss a retrocesos naturales inmediatos.

---

## 2. Arquitectura del Desk Híbrido: División Institucional del Trabajo

Para resolver estas limitaciones sin perder la velocidad ni el rigor matemático de Python, reestructuramos el sistema imitando la organización de un **escritorio cuantitativo (*Quant Desk*) moderno**, dividiendo las tareas en tres capas claramente delimitadas:

### Capa A: El Motor Cuantitativo Local (`Python + MetaTrader 5`) — *Los Ojos y la Calculadora*
* **Responsabilidad:** Extraer datos puros del servidor de XM, verificar su integridad, ejecutar pruebas de auto-calibración en memoria RAM y calcular estadísticos complejos libres de sesgo.
* **Lo que hace:**
  * Sincronización y auditoría de caché local (`copy_rates_range`) para bloquear activos con cotizaciones congeladas.
  * Cálculo de memoria fractal mediante **DFA-1** (*Detrended Fluctuation Analysis*).
  * Regresión de cointegración Engle-Granger con corrección analítica de **Kendall** para estimar el *Half-Life* real.
  * Medición de microestructura intravela mediante **Volatilidad de Rango de Parkinson**, eficiencia de cuerpo y curtosis/colas pesadas.
  * Simulación histórica de **Value at Risk (`VaR 95% / 99%`)** y *Expected Shortfall* (`CVaR`).
  * Cálculo exacto de lotaje en moneda de cuenta (`USD` o `MXN`) según el valor real del tick del bróker.
* **Lo que NO hace:** No dispara operaciones a ciegas sin validación contextual ni asume que todos los activos responden igual a una misma regla.

### Capa B: La Inteligencia Artificial (`LLM`) — *El Econometrista y Gestor de Riesgo*
* **Responsabilidad:** Interpretar la salida matemática de Python, cruzarla con el panorama macroeconómico e inter-mercado, y diseñar la ingeniería exacta de cada operación.
* **Lo que hace:**
  * **Síntesis Inter-Mercado:** Evalúa si el movimiento de un activo (`GOLD#` o `USDJPY#`) está respaldado por sus drivers macro (`EURUSD#`, liquidez global, flujos de refugio o apetito por riesgo).
  * **Diagnóstico de Régimen:** Decide si el mercado exige seguimiento de tendencia (`Hurst > 0.58` + volumen alto), reversión a la media (`Hurst < 0.44` en extremos estadísticos) o **inactividad total** (`Hurst ≈ 0.50` / ruido aleatorio).
  * **Ingeniería de Ejecución:** Selecciona **un único activo ganador por sesión**, determina si conviene entrar a mercado o mediante **Orden Límite en retroceso**, ajusta el multiplicador del Stop Loss según la curtosis y el ratio de Parkinson, y estructura tomas de ganancia escalonadas (`TP1` parcial + `Breakeven` + `TP2`).
  * **Mejora Continua (I+D):** Solicita nuevos scripts o ajustes matemáticos específicos cuando detecta que falta medir una variable para validar una hipótesis.

### Capa C: El Operador Humano — *El Director de Ejecución y Auditoría*
* **Responsabilidad:** Actuar como puente físico y supervisor final del sistema.
* **Lo que hace:** Ejecuta los escáneres bajo demanda en consola, valida la coherencia de las propuestas, dispara las órdenes protegidas hacia los servidores de XM (donde quedan autonomizadas con SL/TP y expiración incluso con la PC apagada) y audita el historial cerrado.

 Mapa Técnico del Repositorio y los 4 Pilares Cuantitativos Institucionales


3. Arquitectura del Proyecto (Separación entre Legado y Nueva Era)

El repositorio organiza sus componentes en dos líneas independientes para evitar confusiones durante auditorías técnicas:
• Núcleo Analítico (quant_lab/): Contiene los motores calibrados de investigación econométrica y validación histórica.
	• mesa_analisis.py: Orquestador maestro que ejecuta el auto-test de calibración en RAM, mide memoria fractal, cointegración de pares y guarda cada corte en historial_escaneos.csv.
	• microestructura_v2.py: Analiza volatilidad de rango, eficiencia de cuerpo y colas pesadas.
	• riesgo_portafolio_var.py: Calcula el Value at Risk (VaR) y exposición nocional en USD.
	• backtest_rapido.py y sincronizar_datos.py: Descargan historiales verificados desde MetaTrader 5 y ejecutan simulaciones Walk-Forward sin sesgo de futuro.
• Operativa y Ejecución en Raíz: Scripts ligeros bajo demanda (diagnostico_rayos_x.py, auditor_profundo.py, ejecutor_demo.py, dividir_orden_servidor.py y post_mortem_edge.py) que permiten hacer zoom estadístico, enviar órdenes con candado Demo y auditar resultados cerrados.
• Legado Histórico: Los scripts anteriores (Gen-4, Multi-Cono y Motor Estrella) permanecen intactos como referencia de señales automatizadas.

4. Detalle Técnico de los 4 Pilares Cuantitativos

1. Pilar 1 — Memoria Fractal y Cointegración (mesa_analisis.py):
	• Exponente de Hurst (DFA-1): Sustituye el método clásico R/S por Detrended Fluctuation Analysis para eliminar el sesgo positivo en muestras cortas. Clasifica el mercado en tendencia (H > 0.58), reversión (H < 0.42) o ruido aleatorio (H ≈ 0.50).
	• Cointegración y Half-Life de Kendall: Estima el ratio de cobertura mediante regresión OLS y aplica la corrección analítica de Kendall para calcular la vida media real de reversión entre activos hermanos, evitando falsas señales en pares altamente correlacionados pero no estacionarios.
	• Volumen Relativo Horario (RVOL): Compara el volumen de ticks actual contra el promedio histórico de esa misma hora exacta del día.
2. Pilar 2 — Microestructura y Colas Pesadas (microestructura_v2.py):
	• Volatilidad de Rango de Parkinson: Contrasta la amplitud intravela (High/Low) frente a la varianza cierre-a-cierre (VR_Parkinson). Si supera 1.25, advierte barridas de mechas y ordena ampliar el Stop Loss de 1.2x a 1.5x ATR.
	• Curtosis y Asimetría: Mide la probabilidad de eventos extremos para proteger el capital contra saltos bruscos.
3. Pilar 3 — Riesgo Sistémico de Portafolio (riesgo_portafolio_var.py):
	• VaR y CVaR Histórico: Simula la distribución conjunta de pérdidas en USD al 95% y 99% de confianza (a 1h y 24h), calculando el apalancamiento nocional efectivo y el beneficio real de diversificación antes de abrir posiciones simultáneas.
4. Pilar 4 — Integridad de Datos y Walk-Forward (sincronizar_datos.py + backtest_rapido.py):
	• Escudo Anti-Velas Congeladas: Verifica mediante copy_rates_range que los historiales estén completos y actualizados al minuto antes de calcular cualquier indicador.
	• Validación Sin Overfitting: Prueba reglas barra a barra sobre 5 meses (2,600 velas H1), confirmando que activos con flujos macro limpios (GOLD# y BTCUSD#) superan a los cruces intradía de divisas.

5. Protocolo de Auto-Calibración Kaizen en RAM

Ningún módulo analítico emite diagnósticos sin superar primero una prueba sintética en memoria al arrancar:
• DFA-1 debe converger alrededor de 0.50 (0.47–0.53) sobre 30 simulaciones de ruido blanco gaussiano.
• El estimador de Half-Life con ajuste de Kendall debe aproximar el valor teórico (4.27 velas) sobre procesos AR(1) sintéticos.
• El ratio de Parkinson debe situarse cerca de 1.00 (0.85–1.15) sobre trayectorias brownianas continuas.

Hallazgos Empíricos, Protocolo Operativo Diario y Gobernanza


6. Hallazgos Empíricos Validados (Walk-Forward 2,600 Velas H1)

Al someter el sistema a 5 meses de datos reales verificados de XM (2,600 velas H1 sin sesgo de futuro), se establecieron tres reglas empíricas que gobiernan la operativa actual:
1. Selección de Activos Core (GOLD# y BTCUSD#):
	• El Oro (GOLD#) demostró ser el vehículo más consistente tanto en seguimiento directo (+10.82R, PF 1.15) como en gestión híbrida con orden límite y cierre parcial (PF 1.18, Win Rate 55.4%), gracias a su bajo peaje de spread (~1.2%–2.4% del ATR) y flujos macro definidos.
	• Bitcoin (BTCUSD#) ofrece excelente asimetría positiva en rupturas con volumen (RVOL > 1.2x), pero presenta selección adversa si se usan órdenes límite lejos del precio durante impulsos fuertes (los mejores tramos continúan sin retroceder).
2. Rol de los Pares Forex (EURJPY#, GBPJPY#, USDJPY#, EURUSD#):
	• En marco H1, las divisas sufren reversión intradía frecuente y peajes de spread altos (10%–20%), arrojando esperanza negativa en estrategias mecánicas puras (PF 0.69–0.98). Por ello, se utilizan principalmente como sensores inter-mercado (drivers macro) o para operaciones puntuales en extremos de sesión activa validados por la IA.
3. Disciplina de Concentración (Un Solo Activo por Sesión):
	• El análisis de VaR y matrices de correlación demostró que abrir múltiples cruces correlacionados multiplica el riesgo sistémico sin mejorar el retorno esperado. Operar un único activo ganador por ventana mantiene el riesgo acotado entre 1.0% y 2.0% real de la cuenta.

7. Protocolo Operativo Estándar (SOP Diario)

Cada sesión de análisis y ejecución sigue estrictamente esta secuencia de 5 pasos:
1. Sincronización y Barrido General (mesa_analisis.py):
	• El operador ejecuta el orquestador maestro al inicio de la ventana operativa (preferentemente sesión Londres/Nueva York, 12:00–20:00 UTC).
	• Se verifica que pasen las auto-calibraciones en RAM (DFA_RW ≈ 0.50 y Kendall_HL ≈ 4.27v) y se registran los datos en historial_escaneos.csv.
2. Síntesis Econométrica y Macro (IA):
	• La IA evalúa el contexto inter-mercado (Drivers Macro), descarta activos en régimen de ruido (Hurst entre 0.44 y 0.56), horas de rollover (23:30–00:30 UTC) o peajes de spread superiores al 12%, y selecciona el mejor candidato único.
3. Zoom Estadístico y Microestructura (auditor_profundo.py + microestructura_v2.py):
	• Sobre el activo seleccionado, se calculan los conos empíricos (68% y 95% en M15, H1 y D1), la simulación Monte Carlo First-Passage (5,000 trayectorias) y el ratio de Parkinson para fijar el Stop Loss (1.2x ATR en flujo limpio o 1.5x ATR si hay mechas/colas pesadas).
4. Ejecución Autónoma en Servidor (ejecutor_demo.py / dividir_orden_servidor.py):
	• La orden se envía con candado estricto de seguridad y se divide directamente en los servidores de XM en dos tramos independientes (Parcial TP1 a +1.0R para asegurar liquidez y Parcial TP2 a +2.0R), dejando el SL y la expiración (4 horas en órdenes límite) protegidos en la nube sin depender de que la PC permanezca encendida.
5. Auditoría Post-Mortem (post_mortem_edge.py):
	• Al cierre de la jornada o semana, se audita el historial real de MetaTrader 5 (Profit Factor, Payoff Ratio, Win Rate y Drawdown Máximo) para retroalimentar el sistema bajo mejora continua Kaizen.

8. Reglas de Gobernanza y Control de Calidad (Kaizen)

• Prohibición de Código Sin Calibrar: Ninguna métrica econométrica nueva se incorpora al flujo operativo sin antes superar una prueba sintética en RAM contra su valor teórico conocido.
• Higiene de Datos Obligatoria: Cualquier activo cuya última vela H1 tenga más de 2 horas de retraso en horario hábil queda excluido automáticamente para evitar decisiones sobre cotizaciones congeladas.
• Separación de Cuentas y Riesgo: El laboratorio híbrido opera bajo gestión de riesgo conservadora (1%–2% por trade en USD) y mantiene su documentación e historial separados de los motores heredados.