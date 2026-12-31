from datetime import datetime, timedelta, timezone
from pathlib import Path
import pandas as pd
import MetaTrader5 as mt5

ROOT_LAB = Path(__file__).resolve().parent
DIR_DATA = ROOT_LAB / "data_cache"

ACTIVOS_UNIVERSO = [
    "USDJPY#", "EURJPY#", "GBPJPY#", "CHFJPY#", "CADJPY#",
    "EURUSD#", "GBPUSD#", "AUDUSD#", "USDCHF#",
    "GOLD#", "BTCUSD#", "ETHUSD#", "US100Cash#", "US500Cash#", "US30Cash#", "OILCash#"
]

TIMEFRAMES = [
    ("M15", mt5.TIMEFRAME_M15, 3000),
    ("H1",  mt5.TIMEFRAME_H1,  2500),
    ("H4",  mt5.TIMEFRAME_H4,  1000),
    ("D1",  mt5.TIMEFRAME_D1,  500),
]

def resolver_simbolo(sym_pref: str) -> str | None:
    for s in (sym_pref, sym_pref.replace("#", ""), sym_pref.upper()):
        if mt5.symbol_info(s) is not None:
            mt5.symbol_select(s, True)
            return s
    return None

def main() -> None:
    if not mt5.initialize():
        print("[ERROR] Abre MetaTrader 5 antes de sincronizar datos.")
        return

    DIR_DATA.mkdir(parents=True, exist_ok=True)
    ahora_utc = datetime.now(timezone.utc)

    print("=" * 116)
    print(f" AUDITOR Y SINCRONIZADOR DE HISTORIAL MT5 -> DISCO LOCAL | {ahora_utc.strftime('%Y-%m-%d %H:%M UTC')}")
    print("=" * 116)
    print(f" {'ACTIVO':<9} | {'M15 (3000)':<11} | {'H1 (2500)':<10} | {'H4 (1000)':<10} | {'D1 (500)':<9} | {'ULTIMA VELA H1 (UTC)':<21} | {'SALUD'}")
    print("-" * 116)

    for a_pref in ACTIVOS_UNIVERSO:
        sym = resolver_simbolo(a_pref)
        if not sym:
            print(f" {a_pref:<9} | {'NO EXISTE EN BROKER':<78} | DESCARTAR")
            continue

        conteos = {}
        ultima_h1_str = "N/A"
        antiguedad_h = 999.0

        for tf_name, tf_id, n_req in TIMEFRAMES:
            # Pedir por rango de fechas obliga a MT5 a descargar el historial desde el servidor XM
            dias_atras = 45 if tf_name == "M15" else (160 if tf_name == "H1" else (250 if tf_name == "H4" else 800))
            desde = ahora_utc - timedelta(days=dias_atras)
            rates = mt5.copy_rates_range(sym, tf_id, desde, ahora_utc)
            if rates is None or len(rates) == 0:
                rates = mt5.copy_rates_from_pos(sym, tf_id, 0, n_req)

            n_obt = len(rates) if rates is not None else 0
            conteos[tf_name] = n_obt

            if rates is not None and n_obt > 0:
                df = pd.DataFrame(rates)
                df["datetime_utc"] = pd.to_datetime(df["time"], unit="s", utc=True)
                # Guardar respaldo limpio en disco para backtests
                clean_sym = sym.replace("#", "")
                df.to_csv(DIR_DATA / f"{clean_sym}_{tf_name}.csv", index=False)

                if tf_name == "H1":
                    ult_dt = df["datetime_utc"].iloc[-1]
                    ultima_h1_str = ult_dt.strftime("%Y-%m-%d %H:%M")
                    antiguedad_h = (ahora_utc - ult_dt).total_seconds() / 3600.0

        if conteos["H1"] >= 1500 and antiguedad_h <= 2.0:
            salud = "OK (Completo y Vivo)"
        elif conteos["H1"] > 0 and antiguedad_h <= 2.0:
            salud = f"PARCIAL ({conteos['H1']} velas H1)"
        else:
            salud = f"DESACTUALIZADO ({antiguedad_h:.1f}h atras)"

        print(
            f" {sym:<9} | {conteos['M15']:^11} | {conteos['H1']:^10} | {conteos['H4']:^10} | "
            f"{conteos['D1']:^9} | {ultima_h1_str:<21} | {salud}"
        )

    print("=" * 116)
    print(f"[GUARDADO] Archivos CSV sincronizados en -> {DIR_DATA}")
    mt5.shutdown()

if __name__ == "__main__":
    main()

