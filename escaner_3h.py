#!/usr/bin/env python3
"""
Escaner Oficial Intradia 3H (180m) - 18 Piezas + N=10,000 MC (Solo Analisis/Senal).
100% independiente de v15.1.
Uso:
  py escaner_3h.py
  py escaner_3h.py --monitor
"""
import argparse, time
from xm_forex.motor_3h_mc import evaluate_3h_signal
from xm_forex import data

def run_once():
    usdmxn, _ = data.usd_mxn()
    res = evaluate_3h_signal("USDJPY#", "USD/JPY", balance_mxn=3000.0, usdmxn=usdmxn, n_sims=10000)
    print("=" * 88)
    print(f" MOTOR INTRADIA 3H (180m) | 18 PIEZAS + N=10,000 MC | USD/MXN: {usdmxn:.2f}")
    print("=" * 88)
    print(f"Estado     : {res['status']} ({res.get('direction', '-')}) | Regimen UTC: {res.get('tod_regime', '-')}")
    print(f"ML Prob    : {res.get('ml_prob', 0)}% (Umbral: {res.get('ml_thresh', 0)}%) | MC Win: {res.get('mc_win_pct', 0)}% (EV: {res.get('mc_ev_pips', 0):+.2f} pips)")
    print(f"Lote XM    : {res.get('lot_micro', 0)} Micro | Riesgo: ${res.get('risk_mxn', 0):.2f} MXN | Margen: {res.get('margin_pct', 0)}%")
    if res.get("blocks"):
        print("Filtros    :", " | ".join(res["blocks"]))
    else:
        print(f"ENTRADA    : {res['direction']} @ {res['entry']} | SL: {res['sl']} | TP: {res['tp']} (Cierre max: 3H)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--monitor", action="store_true")
    args = ap.parse_args()
    if not args.monitor:
        run_once()
    else:
        while True:
            run_once()
            print(chr(10) + "Esperando 15 min para siguiente evaluacion 3H (Ctrl+C para salir)...")
            time.sleep(900)

if __name__ == "__main__":
    main()
