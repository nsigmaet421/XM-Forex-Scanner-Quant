# Reporte Etapa 5 - Backtest / Walk-Forward / Monte Carlo

Generado (UTC): 2026-12-09T06:26:41+00:00
Modo: SOLO SIMULACION. Datos: Yahoo Finance (1h agregado a 4h; diario 10y). No es Twelve Data ni bid/ask de XM.

## Configuracion

- Perfil/mode: mediano_plazo
- Cuenta: XM Global Limited / Ultra Low Micro / MXN / 1:100
- Swap-free: True
- Balance inicial: $3000.00 MXN
- Riesgo por operacion: 1.00%
- Costos: spread 0.80 + slippage 0.30 pips
- USD/MXN: 19.85 (FALLBACK)
- Temporalidades: fast=4h slow=1day
- Pares: USD/JPY, EUR/GBP, AUD/CAD
- Backtest: cartera compartida (una sola cuenta de $3000.00 MXN)
- Estrategia: EMA20/50, RSI14, ATR14, SL 2.50xATR, RR 2.50, swing 20, umbral 70

## Cobertura de datos

| Par | TF rapida | Velas rapida | TF lenta | Velas lenta | Desde | Hasta |
|---|---|---|---|---|---|---|
| USD/JPY | 4h | 4445 | 1day | 2600 | 2024-02-22 00:00 | 2026-12-09 00:00 |
| EUR/GBP | 4h | 4451 | 1day | 2601 | 2024-02-22 00:00 | 2026-12-09 00:00 |
| AUD/CAD | 4h | 4457 | 1day | 2603 | 2024-02-22 00:00 | 2026-12-09 00:00 |

## Desglose por par (informativo)

Los trades se ejecutaron sobre UNA sola cuenta compartida; este desglose NO es una curva independiente por par.

| Par | Trades | Win % | PF | Expectancy MXN | PnL MXN |
|---|---|---|---|---|---|
| USD/JPY | 57 | 43.86 | 1.20 | 2.92 | 166.72 |
| EUR/GBP | 49 | 30.61 | 0.72 | -4.67 | -228.79 |
| AUD/CAD | 55 | 36.36 | 0.76 | -3.84 | -211.04 |

## Walk-forward (agregado)

Holdout: ultimo 30% cronologico. NO se uso para ajustar nada.

| Muestra | Trades | Win % | PF | Expectancy MXN | PnL MXN | Max DD % |
|---|---|---|---|---|---|---|
| In-sample | 112 | 37.50 | 0.96 | -0.64 | -71.47 | 13.34 |
| OUT-OF-SAMPLE | 49 | 36.73 | 0.74 | -4.12 | -201.65 | 11.24 |

### Stress de costos x2.0

Trades 49 | PF 0.72 | Expectancy $-4.46 MXN

## Monte Carlo

Trayectorias: 2000 | bloque: 10 | semilla: 42
Limite diario: $60.00 MXN
Piso de ruina: $1500.00 MXN

| Metrica | P5 | P50 | P95 |
|---|---|---|---|
| Equity final (MXN) | 2098.32 | 2723.70 | 3350.37 |
| Max DD (%) | - | 18.45 | 34.48 |

- Prob. ruina: 0.30%
- Peor racha (P50/P95): 8 / 12
- Limite diario activado (prom./trayectoria): 0.00

> REMUESTREA operaciones pasadas. NO es prediccion.

## Puertas de aceptacion

| Criterio | Resultado |
|---|---|
| profit_factor OOS >= 1.20 | FAIL |
| expectancy OOS > 0 MXN | FAIL |
| operaciones OOS >= 100 | FAIL |
| max drawdown OOS <= 15.0% | PASS |
| expectancy con costos x2.0 > 0 MXN | FAIL |
| prob. ruina Monte Carlo <= 5.0% | PASS |

### Veredicto: NO VALIDADA - sigue siendo hipotesis

## Limitaciones

- Feed externo composite, no bid/ask de XM.
- Historial de esta corrida: Yahoo Finance (1h agregado a 4h; diario 10y). No es XM.
- margin_levels_verified=false. specs_verified=false.
- Relleno conservador: SL primero si SL y TP caen en la misma vela.
- Backtest de cartera compartida: un solo equity, margen y limites globales.
- Vela lenta alineada por su cierre real (sin look-ahead).
- Cache historico local (MT5 + Twelve Data incremental) con frescura de 3 dias habiles.
- Nada de esto es rentabilidad esperada ni asesoramiento financiero.
