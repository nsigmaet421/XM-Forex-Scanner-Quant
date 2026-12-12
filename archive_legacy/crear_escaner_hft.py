from pathlib import Path

ROOT = Path(__file__).resolve().parent

scanner_code = '''#!/usr/bin/env python3
"""
ESCANER ESTOCASTICO DE MUY CORTO PLAZO (1m / 10m / 60m / 120m)
100% independiente de v15.1. Solo analisis y simulacion en tiempo real.
Uso:
  py escaner_muy_corto.py            (Escaneo unico comparativo)
  py escaner_muy_corto.py --monitor  (Vigilancia continua cada 60s)
"""
import argparse, time
import MetaTrader5 as mt5
import pandas as pd
from xm_forex.hft_stochastic import build_hft_features, train_and_score_horizons, HORIZONS_MINS

ACTIVOS_HFT = ["USDJPY#", "EURUSD#", "GOLD#", "US500Cash#", "SOLUSD#", "ETHUSD#"]

def scan_hft_once():
    if not mt5.initialize():
        print("Abre primero XM Global MT5.")
        return
    print("=" * 84)
    print(" MODO MUY CORTO PLAZO: POISSON + KALMAN + HURST + MONTE CARLO + ML (1m..120m)")
    print("=" * 84)

    for sym in ACTIVOS_HFT:
        if not mt5.symbol_select(sym, True):
            continue
        info = mt5.symbol_info(sym)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 15000)
        if rates is None or len(rates) < 3000 or info is None:
            continue

        df = pd.DataFrame(rates)
        df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
        feat_df = build_hft_features(df)
        last = feat_df.iloc[-1]
        spread_px = float(info.spread) * float(info.point)
        atr_1m = float(last["close"] * last["sigma_15m"])
        sp_vol = spread_px / max(1e-9, atr_1m)

        res = train_and_score_horizons(feat_df, spread_px, HORIZONS_MINS)
        if not res:
            continue

        best_h = max(res.keys(), key=lambda h: res[h]["mc_pf"] * (res[h]["ml_prob_pct"] / 100.0))
        d_now = res[best_h]["direction"]
        print(f"\n>>> {sym:11s} | Dir: {d_now:4s} | Hurst(M1): {last['hurst_m1']:.2f} | Entropia: {last['entropy_m1']:.2f} | PoissonRatio: {last['poisson_ratio']:.2f}x | Spread/Vol(1m): {sp_vol:.2f}x")
        print(f"    {'Horizonte':10s} | {'ML Prob':8s} | {'AUC OOS':8s} | {'MC Win%':8s} | {'MC PF':7s} | {'Spread/TP':10s} | Veredicto")
        for h in HORIZONS_MINS:
            r = res[h]
            ok = (r["mc_pf"] > 1.15) and (r["auc_oos"] > 0.54) and (r["spread_tp_pct"] < 35.0)
            tag = "APTO" if ok else "RUIDO/COSTO"
            star = " <-- OPTIMO" if h == best_h else ""
            print(f"    {str(h)+' min':10s} | {r['ml_prob_pct']:6.1f}% | {r['auc_oos']:8.3f} | {r['mc_win_pct']:6.1f}% | {r['mc_pf']:7.2f} | {r['spread_tp_pct']:8.1f}% | {tag}{star}")

    mt5.shutdown()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--monitor", action="store_true")
    args = ap.parse_args()
    if not args.monitor:
        scan_hft_once()
    else:
        while True:
            scan_hft_once()
            print("\nEsperando 60s para el siguiente cierre de vela M1 (Ctrl+C para salir)...")
            time.sleep(60)

if __name__ == "__main__":
    main()
'''
(ROOT / "escaner_muy_corto.py").write_text(scanner_code, encoding="utf-8")
print("[OK] escaner_muy_corto.py creado. Ejecutando analisis multi-horizonte (1m, 10m, 60m, 120m)...")
