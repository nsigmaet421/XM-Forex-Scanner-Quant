#!/usr/bin/env python3
import MetaTrader5 as mt5, pandas as pd
from xm_forex.meta_label import run_meta_labeling_oos

if not mt5.initialize():
    raise SystemExit("Abre primero XM Global MT5.")

print("=" * 98)
print(" VALIDACION PASO 5 (AISLADA): META-LABELING (DIRECCION LENTA + FILTRO M1 | 0.45 MICRO)")
print("=" * 98)

for sym in ["USDJPY#", "USDCHF#", "EURUSD#"]:
    if not mt5.symbol_select(sym, True): continue
    info = mt5.symbol_info(sym)
    rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
    if rates is None or len(rates) < 10000: continue
    df = pd.DataFrame(rates)
    df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
    pip = 0.01 if "JPY" in sym else 0.0001
    spread_pips = (float(info.spread) * float(info.point)) / pip
    rows = run_meta_labeling_oos(df, symbol=sym, spread_pips=spread_pips, px_now=float(df["close"].iloc[-1]))
    print(f"\n>>> ACTIVO: {sym:8s} (Spread: {spread_pips:.2f} pips | Margen 3% = 0.45 Micro)")
    print(f"    {'Plazo':7s} | {'SL/TP':12s} | {'OOS Trades':10s} | {'OOS WR%':8s} | {'OOS PF':7s} | {'IC 95% PF':15s} | {'OOS PnL MXN':12s}")
    print("    " + "-" * 84)
    for r in rows:
        tag = " <-- PASA TEST (IC>1)" if r["ci_lo"] > 1.0 else (" <-- POSITIVO OOS" if r["oos_pf"] > 1.15 else "")
        print(f"    {str(r['horizon_min'])+'m':7s} | {r['sl_pips']:4.1f}/{r['tp_pips']:5.1f}  | {r['oos_trades']:10d} | {r['oos_wr']:6.1f}%  | {r['oos_pf']:7.2f} | [{r['ci_lo']:4.2f}, {r['ci_hi']:4.2f}]   | ${r['oos_pnl_mxn']:+10.2f}{tag}")

mt5.shutdown()
