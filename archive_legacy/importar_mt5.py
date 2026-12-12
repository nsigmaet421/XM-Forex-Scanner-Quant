#!/usr/bin/env python3
# Importador de barras exportadas desde MetaTrader 5 -> data/history/<PAR>_<TF>.csv
# v6.0.0. No usa Twelve Data ni gasta creditos.
#
# Formato de entrada: CSV separado por tabuladores o comas, con columnas
# <DATE>, <TIME>, <OPEN>, <HIGH>, <LOW>, <CLOSE> (y opcionalmente volumen).
# Salida: datetime,open,high,low,close en UTC, sin duplicados.
import argparse
import re
import sys
from io import StringIO
from pathlib import Path

import pandas as pd

from xm_forex import history
from xm_forex.settings import CFG, HISTORY_DIR

CURRENCIES = {
    "USD", "EUR", "GBP", "JPY", "AUD", "CAD", "CHF", "NZD",
    "MXN", "TRY", "SEK", "NOK", "SGD", "HKD", "CNH", "ZAR",
}
VALID_INTERVALS = ("15min", "1h", "4h", "1day")


def _detect_separator(line):
    for sep in ("\t", ";", ","):
        if sep in line:
            return sep
    return ","


def _read_text(path):
    for enc in ("utf-8-sig", "utf-16", "cp1252"):
        try:
            text = path.read_text(encoding=enc)
            if text.strip():
                return text
        except (UnicodeDecodeError, UnicodeError):
            continue
    raise RuntimeError("no se pudo leer el archivo: " + str(path))


def _read_table(path):
    text = _read_text(path)
    first = ""
    for line in text.splitlines():
        if line.strip():
            first = line.strip()
            break

    sep = _detect_separator(first)
    has_header = "DATE" in first.upper()
    df = pd.read_csv(
        StringIO(text),
        sep=sep,
        header=0 if has_header else None,
        dtype=str
    )

    if not has_header:
        n = int(df.shape[1])
        if n >= 9:
            names = ["DATE", "TIME", "OPEN", "HIGH", "LOW", "CLOSE",
                     "TICKVOL", "VOL", "SPREAD"]
        elif n == 8:
            names = ["DATE", "TIME", "OPEN", "HIGH", "LOW", "CLOSE",
                     "TICKVOL", "VOL"]
        elif n == 7:
            # Si la segunda columna es numerica (ej. Open), entonces DATE ya incluye hora
            first_val = str(df.iloc[0, 1]).strip()
            if ":" in first_val:
                names = ["DATE", "TIME", "OPEN", "HIGH", "LOW", "CLOSE", "VOL"]
            else:
                names = ["DATE", "OPEN", "HIGH", "LOW", "CLOSE", "TICKVOL", "VOL"]
        elif n == 6:
            names = ["DATE", "TIME", "OPEN", "HIGH", "LOW", "CLOSE"]
        elif n == 5:
            names = ["DATE", "OPEN", "HIGH", "LOW", "CLOSE"]
        else:
            raise RuntimeError(
                "no se reconocen las columnas (" + str(n) + "). "
                "Exporta desde MT5 con <DATE>,<TIME>,<OPEN>,<HIGH>,<LOW>,<CLOSE>."
            )
        names = names + ["EXTRA" + str(i) for i in range(n - len(names))]
        df.columns = names

    df.columns = [str(c).strip().strip("<>").strip().upper() for c in df.columns]
    return df


def _to_standard(df, utc_offset=0.0):
    need = ("DATE", "OPEN", "HIGH", "LOW", "CLOSE")
    for col in need:
        if col not in df.columns:
            raise RuntimeError("falta la columna <" + col + ">")

    if "TIME" in df.columns and df["TIME"].notna().any():
        raw = (
            df["DATE"].astype(str).str.strip()
            + " "
            + df["TIME"].fillna("").astype(str).str.strip()
        )
    else:
        raw = df["DATE"].astype(str).str.strip()

    # MT5 exporta fechas como 2025.01.02.
    raw = raw.str.replace(".", "-", regex=False)
    dt = pd.to_datetime(raw, format="mixed", errors="coerce")

    # UTC = hora del servidor - adelanto del servidor.
    dt = dt - pd.Timedelta(hours=float(utc_offset))
    out = pd.DataFrame({
        "datetime": dt.dt.tz_localize("UTC"),
        "open": pd.to_numeric(df["OPEN"], errors="coerce"),
        "high": pd.to_numeric(df["HIGH"], errors="coerce"),
        "low": pd.to_numeric(df["LOW"], errors="coerce"),
        "close": pd.to_numeric(df["CLOSE"], errors="coerce"),
    })

    before = len(out)
    out = out.dropna(subset=["datetime", "open", "high", "low", "close"])
    out = out[(out["close"] > 0) & (out["high"] >= out["low"])]
    dropped = before - len(out)
    if dropped > 0:
        print("  [aviso] filas descartadas por datos invalidos: " + str(dropped))

    return history.normalize(out)


def _infer_pair(path):
    letters = re.sub(r"[^A-Z]", "", path.stem.upper())
    for i in range(max(0, len(letters) - 5)):
        base = letters[i:i + 3]
        quote = letters[i + 3:i + 6]
        if base in CURRENCIES and quote in CURRENCIES and base != quote:
            return base + "/" + quote
    return None


def _infer_interval(path):
    s = path.stem.lower()
    if re.search(r"(^|[^0-9])(15m|m15|15min)([^0-9]|$)", s):
        return "15min"
    if re.search(r"(^|[^0-9])(1h|h1|60m|60)([^0-9]|$)", s):
        return "1h"
    if re.search(r"(^|[^0-9])(4h|h4|240m|240)([^0-9]|$)", s):
        return "4h"
    if re.search(r"(^|[^0-9])(1d|d1|1day|day|diario)([^0-9]|$)", s):
        return "1day"
    return None


def _parser():
    p = argparse.ArgumentParser(
        description="Importa barras de MetaTrader 5 al cache local (sin gastar creditos API).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Ejemplos:\n"
            "  python importar_mt5.py USDJPY_4h.csv\n"
            "  python importar_mt5.py --pair USD/JPY --interval 4h barras.csv\n"
            "  python importar_mt5.py --utc-offset 2 EURGBP_1h.csv\n"
            "\n"
            "En MT5: Ctrl+U -> pestana 'Barras' -> Exportar.\n"
            "Si el servidor MT5 no esta en UTC, pasa --utc-offset con las horas\n"
            "de adelanto (por ejemplo 2 o 3). El script las resta."
        )
    )
    p.add_argument("files", nargs="+", help="CSV exportados desde MetaTrader 5")
    p.add_argument("--pair", help="Par, por ejemplo USD/JPY. Si falta, se infiere del nombre.")
    p.add_argument("--interval", choices=VALID_INTERVALS,
                   help="Temporalidad. Si falta, se infiere del nombre o usa tf_fast.")
    p.add_argument("--utc-offset", type=float, default=0.0,
                   help="Horas de adelanto del servidor MT5 respecto a UTC (se restan).")
    p.add_argument("--no-merge", action="store_true",
                   help="Reemplaza el CSV local en lugar de fusionarlo.")
    return p


def main():
    args = _parser().parse_args()
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)

    failures = 0
    for name in args.files:
        path = Path(name)
        print("-> " + str(path))

        if not path.exists():
            print("  [error] no existe")
            failures += 1
            continue

        pair = args.pair or _infer_pair(path)
        if not pair:
            print("  [error] no se pudo inferir el par. Usa --pair USD/JPY")
            failures += 1
            continue

        interval = args.interval or _infer_interval(path) or CFG["market"].get("tf_fast", "4h")
        if interval not in VALID_INTERVALS:
            print("  [error] temporalidad invalida: " + str(interval))
            failures += 1
            continue

        try:
            raw = _read_table(path)
            df = _to_standard(raw, args.utc_offset)
        except Exception as e:
            print("  [error] " + str(e))
            failures += 1
            continue

        if df.empty:
            print("  [error] sin velas validas")
            failures += 1
            continue

        old = history.load_history(pair, interval)
        if args.no_merge:
            merged = df
        else:
            merged = history.merge_history(old, df)

        saved = history.save_history(pair, interval, merged)
        nuevas = max(0, len(saved) - len(old)) if not args.no_merge else len(saved)

        print("  par: " + pair + " | TF: " + interval)
        print("  leidas: " + str(len(df)) + " | nuevas: " + str(nuevas)
              + " | total: " + str(len(saved)))
        print("  rango: " + str(saved["datetime"].min())[:19]
              + " -> " + str(saved["datetime"].max())[:19] + " UTC")
        print("  guardado: " + str(history._path(pair, interval)))

    print("")
    if failures:
        print(str(failures) + " archivo(s) con error.")
        sys.exit(1)

    print("Importacion completa. El cache local queda listo para main.py y Etapa 5.")


if __name__ == "__main__":
    main()
