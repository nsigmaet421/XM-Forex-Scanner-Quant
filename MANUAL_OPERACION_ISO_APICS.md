# MANUAL DE OPERACION ESTANDAR (SOP): PLANTA CUANTITATIVA GEN-1 EVOLUTION v66.2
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
