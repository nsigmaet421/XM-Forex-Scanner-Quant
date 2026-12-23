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
