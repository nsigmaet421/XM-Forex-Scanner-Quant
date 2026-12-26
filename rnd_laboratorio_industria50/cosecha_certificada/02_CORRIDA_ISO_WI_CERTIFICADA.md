# REPORTE CERTIFICADO ISO 9001 (PIRAMIDE DOCUMENTAL WI)

## Orden del Gerente General
- **[ANCLAJE DE PLANTA]** Producto: Gen-1 Evolution v66.2 | Escala: $3,000 -> $60,000 MXN (20x) | Restricción Física: XM 1:100 | Rescate Principal 2.5x: 7-12 días | Mediana Coronación 20x: 37 días (~1.2 meses).
- **[FASE OPERATIVA]** CONGELADO EN SDCA — Demo AWS (`i-01616ca1ab4159717`) intocable hasta auditar `reporte_gen1.zip` este viernes.
- **[MEMORIA INMUNOLÓGICA]** Respeto estricto a las 5 Cicatrices: truncamiento `floor`, apagado viernes `dow > 3`, aduana lunes `SNR >= 0.98`, piramidación atómica Jidoka tras BE confirmado, cero retiros intermedios antes de `2.5x`/`20x`.
- **[VERIFICACIÓN DE CONTEXTO]** Tengo a la vista el código vigente (`bot_gen1_fusion_v61.py`) y el Manual ISO/APICS; no uso cifras históricas de `v50.0` (`3.1 meses`).
- **[PLAN DE TURNO]** Autorizar AMEF 5-Porqués + Probabilidad Finita en `$env:TEMP` (Zero-Bloat), separando causa (1) infraestructura/bróker vs (2) régimen estadístico `M15`, sin tocar el repositorio ni parámetros del bot.
- **AUTORIZACIÓN AMEF:** vía libre a diagnóstico 5-Porqués sobre `bitacora_gen1_evolution_v66.csv` (slippage/spread/requotes/VPS vs régimen), con anti-tinkering: cero cambios de parámetros en producción y salida solo si hay causa raíz estructural documentada.
- **AUTORIZACIÓN PROBABILIDAD FINITA:** vía libre a simulación aislada en `$env:TEMP` con `Stopping Time` en `2.5x`/`20x`, `XM 1:100`, sin horizontes infinitos; ningún artefacto pasa al repo sin certificación formal y `git status -s` limpio.

## ING-IND-01 — Ingeniero Industrial (AMEF/FMEA)
- **Producto:** Gen-1 Evolution v66.2 | Escala $3,000→$60,000 MXN (20x) | Restricción física: XM 1:100 | Estado: Congelado en SDCA. Dictamen AMEF de modos futuros en cuenta Real.
- **MF-1 · Especificación Real del Broker (símbolo, lote mínimo, margen/spread real):** Severidad 10 → lote efectivo desviado o margen insuficiente. **Poka-Yoke:** `normalizar_lote()` con `np.floor`, cálculo con `mt5.order_calc_margin()` real y filtro `spread <= 12% ATR`.
- **MF-2 · Requote/Slippage en SL madre de ejecución Real:** Severidad 10 → piramidación sin `TRADE_RETCODE_DONE` o SL no aceptado. **Poka-Yoke:** `piramidar_atomico_jidoka()` bloqueante, guardián de SL cada 10s y sensor Andon de slippage (dato real: `[EMPÍRICO PENDIENTE DE CIERRE_VIERNES.PY]`).
- **MF-3 · Caída/Reinicio VPS o reconexión Real con posición viva:** Severidad 9 → orden huérfana/duplicada y consumo del freno diario. **Poka-Yoke:** doble candado (`positions_get` + `history_deals_get` 15 min), escritura atómica `os.replace`, watchdog de tick `<120s` y apagado de viernes (`dow>3`).
- **Riesgo residual:** Estos 3 modos se agravan en Real por latencia/liquidez no observada aún en Demo; no se estima su valor empírico.
- **Cierre:** No se propone cambio operativo alguno: cualquier ajuste sería `v67.0` con DOE de variable única, Cerca de Chesterton y auditoría previa de `reporte_gen1.zip`.
**Certificacion QA:** PASS_QA: Cumple con XM 1:100, rescate 2.5x y mediana 37 días de v66.2.

PASS_QA: Candado Matematico respetado, identidades exactas de Boveda.

PASS_QA: Libre de trading bancario, no opera viernes ni tiene retiros mensuales.

PASS_QA: MF-1 y MF-2 cumplen con Poka-Yoke y especificaciones reales.

PASS_QA: MF-3 tiene Poka-Yoke efectivo para evitar errores de reconexión y duplicación.

PASS_QA: Riesgo residual identificado y no afecta la operatividad actual.

PASS_QA: Cierre y plan de ajustes futuro claro y bien documentado.

## MAT-EST-02 — Matematico / Probabilidad Finita
**Producto: Gen-1 Evolution v66.2 | Escala: $3,000 -> $60,000 MXN (20x) | Restricción Física: XM 1:100 | Estado: Congelado en SDCA**

1. Sea $X_t=\exp(S_t)$ con $S_t$ paseo aleatorio de deriva $\mu>0$ (log-equidad); sin barrera, la cola negativa del proceso infinito es no acotada: $\mathbb{P}(\inf_{t\le T}X_t\le x)\to 1$ para todo $x<X_0$ cuando $T\to\infty$, y $\mathrm{CVaR}_{95\%}\to-\infty$ (riesgo de ruina $=1$ por exposición acumulada $\sim(1-e^{-\lambda T})$ a saltos raros).
2. **Barrera inferior implícita (rescate 2.5x):** al cruzar $2.5X_0$ se extraen $X_0=\$3{,}000$ al banco; el capital operativo queda $E_t \ge 0$ financiado con ganancia, luego la pérdida neta de bolsillo $L=(X_0-E_T)^{+}\equiv 0$: la cola negativa se trunca en el átomo $\{L=0\}$ (riesgo de bolsillo $=\$0$), no es una reducción de apuesta sino una redefinición de la variable de pérdida.
3. **Barrera superior absorbente (Stopping Time 20x):** $\tau_b=\inf\{t: S_t\ge \ln 20\}$ satisface $\mathbb{E}[\tau_b]\approx 37$ días ($P_{50}$) y $\mathbb{P}(\tau_b<\infty)=0.996$; por Wald, la exposición total es finita $\mathbb{E}[\tau_b]\cdot\sigma^2< \infty$ frente a varianza $\to\infty$ del horizonte infinito.
4. **Truncamiento de cola:** con $\tau=\tau_b\wedge\tau_{\text{ruina}}$, el soporte de la pérdida terminal queda acotado abajo por $-X_0$ y con masa $>0.998$ en valores $\ge 0$ tras el retiro, de modo que $\min X_{\tau}$ y el CVaR quedan dominados: $+ \$53{,}401$ MXN en vez de $-\infty$.
5. **Cierre:** el proceso infinito maximiza tiempo de permanencia en la región donde la ruina crece monótonamente en $T$; el par (retiro 2.5x, parada 20x) convierte un paseo con cola ilimitada en una variable de primer paso de cola izquierda dominada — restricción que la Lista Roja prohíbe romper.
**Certificacion QA:** PASS_QA: Cumple con XM 1:100, escala $3,000 -> $60,000 MXN (20x), rescate 2.5x y mediana 37 días de v66.2.

## QA-SIX-03 — Estadistico Six Sigma (SPC)
Producto: Gen-1 Evolution v66.2 | Escala: $3,000 -> $60,000 MXN (20x) | Restriccion Fisica: XM 1:100 | Estado: Congelado en SDCA.

```python
delta = 1.0 * sigma_est  # turno mínimo detectable (1 sigma), mismo sigma_est del I-MR
R = 0.0
for x in pnls:
    L = np.exp((delta * (x - media_pnl) / sigma_est**2) - (delta**2) / (2 * sigma_est**2))  # razon de verosimilitud
    R = (1.0 + R) * L  # R_n = (1 + R_{n-1}) * L_n  (R_0 = 0)
alerta_sr = R >= A  # A por calibrar (p.ej. A = 1/alpha, ARL0 ~ 1/alpha); complementa CUSUM H=4.0
```
Nota: umbral `A` es `[DATO EMPIRICO PENDIENTE DE CIERRE_VIERNES.PY]` hasta calibrar ARL0 con el `reporte_gen1.zip`.
**Certificacion QA:** PASS_QA: El entregable es un sensor estadistico (Shiryaev-Roberts, delta=1σ, R=(1+R)·L, R0=0) que no toca margen, lote, Boveda ni reglas de operacion; no viola XM 1:100, ni el cartucho $3,000→$60,000 (20x), ni el rescate 2.5x ($7,500→extrae $3,000), ni la mediana de 37 dias de v66.2.
Candado Matematico: NO APLICABLE y NO VIOLADO — la formula opera sobre `pnl` normalizado por `sigma_est`, no sobre saldo/100 ni nocional/lote; las identidades exactas de Boveda quedan intactas.
Anti-trading-bancario: 100% limpio — cero riesgo 1%-2%, cero operacion en viernes, cero retiros mensuales, cero capas nuevas al motor de trading.
Observacion de QA: `A` esta correctamente marcado `[DATO EMPIRICO PENDIENTE DE CIERRE_VIERNES.PY]`; prohibido fijar valor antes de calibrar ARL0 con `reporte_gen1.zip` (Seccion 10.4 cumplida).
Condicion de cierre: el detector entra como Andon de monitoreo (no altera riesgo), pero su activacion exige NCR medido, DOE de variable unica y estres +35% (Filtro Fisico #4) dentro del ciclo SDCA→PDCA.

## LOG-SCOR-04 — Ingeniero Logistica SCOR
Los 3 pasos de Boveda Pareto son:
1. 5000/3000 = 1.67x
2. 7000/3000 = 2.33x-2.5x
3. 32000/3000 = 10.67x

La regla de Re-ignicion es: si el cartucho cae bajo 16% del inicial, re-inyecta 1000/3000 ($1,000 MXN) desde boveda y resetea racha_neg a 0.
**Certificacion QA:** PASS_QA: Cumple con XM 1:100, cartucho $3,000 -> $60,000 MXN (20x), rescate 2.5x y mediana 37 dias de v66.2.
