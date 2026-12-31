from pathlib import Path
import pandas as pd
import MetaTrader5 as mt5

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data" / "nuevos_activos_dt"

CANDIDATOS = {
    # Indices
    "US100":  ["US100#", "US100", "USTEC#", "USTEC", "NAS100#", "NAS100"],
    "US30":   ["US30#", "US30", "DJ30#", "DJ30"],
    "US500":  ["US500#", "US500", "SPX500#", "SPX500"],
    "GER40":  ["GER40#", "GER40", "DE40#", "DE40", "DAX40#"],
    # Criptos
    "BTCUSD": ["BTCUSD#", "BTCUSD"],
    "ETHUSD": ["ETHUSD#", "ETHUSD"],
    "SOLUSD": ["SOLUSD#", "SOLUSD"],
    # Forex Majors (Spread ultra bajo)
    "EURUSD": ["EURUSD#", "EURUSD"],
    "GBPUSD": ["GBPUSD#", "GBPUSD"],
    "AUDUSD": ["AUDUSD#", "AUDUSD"],
    # Energia
    "USOIL":  ["USOIL#", "USOIL", "OIL#", "WTI#"],
}

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 en tu PC para extraer los simbolos disponibles en XM.")
        return

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("=" * 98)
    print(" ESCANEO Y DESCARGA DE NUEVOS ACTIVOS EN XM (INDICES, CRIPTOS, MAJORS, ENERGIA)")
    print("=" * 98)

    encontrados = 0
    for alias, variantes in CANDIDATOS.items():
        sym_real = next((s for s in variantes if mt5.symbol_info(s) is not None), None)
        if not sym_real:
            print(f"  [NO DISP] {alias:8s} -> no encontrado en este servidor XM")
            continue

        mt5.symbol_select(sym_real, True)
        info = mt5.symbol_info(sym_real)
        tk = mt5.symbol_info_tick(sym_real)
        spread_pts = (tk.ask - tk.bid) / info.point if (tk and info and info.point > 0) else 0.0

        r_m15 = mt5.copy_rates_from_pos(sym_real, mt5.TIMEFRAME_M15, 0, 40000)
        r_h1 = mt5.copy_rates_from_pos(sym_real, mt5.TIMEFRAME_H1, 0, 15000)
        r_d1 = mt5.copy_rates_from_pos(sym_real, mt5.TIMEFRAME_D1, 0, 2000)

        if r_m15 is not None and len(r_m15) > 500:
            for tf_n, arr in (("M15", r_m15), ("H1", r_h1), ("D1", r_d1)):
                if arr is not None and len(arr) > 50:
                    df = pd.DataFrame(arr)
                    df["date"] = pd.to_datetime(df["time"], unit="s")
                    df = df[["date", "open", "high", "low", "close", "tick_volume"]].sort_values("date").drop_duplicates("date")
                    df.to_parquet(OUT_DIR / f"{alias}_{tf_n}.parquet", index=False)
            encontrados += 1
            print(f"  [OK] {alias:8s} ({sym_real:8s}) | M15={len(r_m15):6,d} | H1={len(r_h1):5,d} | Spread Actual={spread_pts:5.1f} pts")
        else:
            print(f"  [SIN HIST] {alias:8s} ({sym_real}) -> historial insuficiente")

    mt5.shutdown()
    print("=" * 98)
    print(f"[LISTO] {encontrados} nuevos activos extraidos en {OUT_DIR}")

if __name__ == "__main__":
    main()
