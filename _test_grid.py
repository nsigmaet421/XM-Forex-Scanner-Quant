#!/usr/bin/env python3
import MetaTrader5 as mt5, pandas as pd
from xm_forex.multi_horizon_grid import backtest_and_live_grid

if not mt5.initialize():
    raise SystemExit("Abre primero XM Global MT5.")

print("=" * 104)
print(" SIMULACION WALK-FORWARD OOS DEL BUSCADOR MULTI-HORIZONTE (TP = 2.2 x SL | 0.45 MICRO)")
print("=" * 104)

for sym in ["USDJPY#", "USDCHF#", "EURUSD#"]:
    if not mt5.symbol_select(sym, True): continue
    info = mt5.symbol_info(sym)
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
    if rates is None or len(rates) < 10000: continue
    df = pd.DataFrame(rates)
    df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
    pip = 0.01 if "JPY" in sym else 0.0001
    spread_pips = (float(info.spread) * float(info.point)) / pip
    res = backtest_and_live_grid(df, symbol=sym, spread_pips=spread_pips, px_now=float(df["close"].iloc[-1]))

    print(f"\n>>> ACTIVO: {sym:8s} (Spread: {spread_pips:.2f} pips | Lote 3% margen: 0.45 Micro)")
    print(f"    {'Dir':5s} | {'Plazo':7s} | {'SL/TP':12s} | {'OOS Trades':10s} | {'OOS WR%':8s} | {'OOS PF':7s} | {'OOS PnL MXN':12s} | {'Live EV':9s}")
    print("    " + "-" * 92)
    for r in res["oos_summary"]:
        tag = " <-- RENTABLE OOS" if (r["oos_pf"] > 1.15 and r["oos_trades"] >= 15) else ""
        print(f"    {r['direction']:5s} | {str(r['horizon_min'])+'m':7s} | {r['sl_pips']:4.1f}/{r['tp_pips']:5.1f}  | {r['oos_trades']:10d} | {r['oos_wr']:6.1f}%  | {r['oos_pf']:7.2f} | ${r['oos_pnl_mxn']:+10.2f}  | ${r['live_ev_mxn']:+7.2f}{tag}")

mt5.shutdown()
