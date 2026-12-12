#!/usr/bin/env python3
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
        df["dt"] = pd.to_datetime(df["datetime"], utc=True)
        hoy_df = df[df["dt"].dt.date == df["dt"].iloc[-1].date()]
        pip_sz = 0.01 if "JPY" in sym else (0.1 if "GOLD" in sym or "US500" in sym or "ETH" in sym or "SOL" in sym else 0.0001)
        rango_hoy = float((hoy_df["high"].max() - hoy_df["low"].min()) / pip_sz) if len(hoy_df) else 0.0
        vol_dia_est = float(last["sigma_60m"] * last["close"] * (1440 ** 0.5) / pip_sz)
        pct_consumido = min(100.0, (rango_hoy / max(1.0, vol_dia_est)) * 100.0)
        sp_vol = spread_px / max(1e-9, atr_1m)

        res = train_and_score_horizons(feat_df, spread_px, HORIZONS_MINS)
        if not res:
            continue

        # HORIZONTE FIJO (pre-registrado), no seleccion dinamica por scan.
        # Justificacion: el drift sweep mostro que 120m es el unico horizonte
        # donde la accuracy requerida (52-54%) esta dentro del rango alcanzable.
        # 10m/60m requieren >58% (inviable con spread de XM).
        FIXED_H = 120
        if FIXED_H not in res:
            continue
        d_now = res[FIXED_H]["direction"]
        print(chr(10) + f">>> {sym:11s} | Rango hoy: {rango_hoy:.1f} pips ({pct_consumido:.0f}% del rango diario estimado) | Dir: {d_now:4s} | Hurst(M1): {last['hurst_m1']:.2f} | Entropia: {last['entropy_m1']:.2f} | PoissonRatio: {last['poisson_ratio']:.2f}x | Spread/Vol(1m): {sp_vol:.2f}x")
        print(f"    {'Horizonte':10s} | {'ML Prob':8s} | {'AUC OOS':8s} | {'MC Win%':8s} | {'MC PF':7s} | {'Spread/TP':10s} | Veredicto")
        for h in HORIZONS_MINS:
            r = res[h]
            ok = (r["mc_pf"] > 1.15) and (r["auc_oos"] > 0.54) and (r["spread_tp_pct"] < 35.0)
            tag = "APTO" if ok else "RUIDO/COSTO"
            star = " <-- OPERABLE" if (h == 120 and ok) else ""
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
            print(chr(10) + "Esperando 60s para el siguiente cierre de vela M1 (Ctrl+C para salir)...")
            time.sleep(60)

if __name__ == "__main__":
    main()
