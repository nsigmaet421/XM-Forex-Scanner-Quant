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
