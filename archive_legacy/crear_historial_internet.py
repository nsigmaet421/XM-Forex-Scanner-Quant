#!/usr/bin/env python3
# Crea data/history/<PAR>_<TF>.csv con datos publicos de Yahoo Finance.
# No es XM ni Twelve Data. Las velas de 4h se agregan desde 1h.
# El formato de salida es el mismo que produce importar_mt5.py:
#   datetime,open,high,low,close  (UTC, sin duplicados)
import argparse
import time
from datetime import datetime, timezone

import pandas as pd
import requests

from xm_forex import history
from xm_forex.settings import CFG

YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
HEADERS = {"User-Agent": "Mozilla/5.0"}

SYMBOLS = {
    "EUR/USD": "EURUSD=X",
    "GBP/USD": "GBPUSD=X",
    "USD/JPY": "USDJPY=X",
    "EUR/JPY": "EURJPY=X",
    "GBP/JPY": "GBPJPY=X",
    "AUD/JPY": "AUDJPY=X",
    "USD/CHF": "USDCHF=X",
    "AUD/USD": "AUDUSD=X",
    "NZD/USD": "NZDUSD=X",
    "USD/CAD": "USDCAD=X",
    "EUR/GBP": "EURGBP=X",
    "EUR/JPY": "EURJPY=X",
    "GBP/JPY": "GBPJPY=X",
    "AUD/CAD": "AUDCAD=X",
    "EUR/AUD": "EURAUD=X",
}

TF_SECONDS = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}


def fetch(symbol, interval, rango, retries=3):
    params = {"interval": interval, "range": rango}
    ultimo = None

    for intento in range(retries):
        try:
            r = requests.get(
                YAHOO.format(symbol=symbol),
                params=params,
                headers=HEADERS,
                timeout=30,
            )
            if r.status_code == 429:
                time.sleep(10 * (intento + 1))
                continue
            r.raise_for_status()
            j = r.json()
            res = (j.get("chart", {}) or {}).get("result") or []
            if not res:
                raise RuntimeError(str((j.get("chart", {}) or {}).get("error")))

            res = res[0]
            ts = res.get("timestamp") or []
            q = ((res.get("indicators", {}) or {}).get("quote") or [{}])[0]
            if not ts:
                raise RuntimeError("Yahoo devolvio 0 velas")

            df = pd.DataFrame({
                "datetime": pd.to_datetime(ts, unit="s", utc=True),
                "open": q.get("open"),
                "high": q.get("high"),
                "low": q.get("low"),
                "close": q.get("close"),
            })

            df = df.dropna(subset=["datetime", "open", "high", "low", "close"])
            df = df[(df["close"] > 0) & (df["high"] >= df["low"])]
            return df
        except Exception as e:
            ultimo = e
            time.sleep(2 * (intento + 1))

    raise RuntimeError("Yahoo " + symbol + " " + interval + ": " + str(ultimo))


def solo_cerradas(df, interval):
    sec = TF_SECONDS[interval]
    ahora = pd.Timestamp.now(tz="UTC")
    return df[df["datetime"] + pd.Timedelta(seconds=sec) <= ahora].copy()


def agregar_4h(df_1h):
    # 1h -> 4h alineado a 00:00 UTC.
    idx = df_1h.set_index("datetime").sort_index()
    out = idx.resample("4h", origin="epoch").agg({
        "open": "first",
        "high": "max",
        "low": "min",
        "close": "last",
    }).dropna(subset=["open", "high", "low", "close"])
    return out.reset_index()


def construir(pair, rango_diario, rango_horario):
    simbolo = SYMBOLS[pair]
    print("-> " + pair + " (" + simbolo + ")")

    daily = fetch(simbolo, "1d", rango_diario)
    daily = solo_cerradas(daily, "1day")
    daily = history.normalize(daily)

    hourly = fetch(simbolo, "1h", rango_horario)
    hourly = solo_cerradas(hourly, "1h")
    hourly = history.normalize(hourly)

    four = agregar_4h(hourly)
    four = solo_cerradas(four, "4h")
    four = history.normalize(four)

    if daily.empty or four.empty:
        raise RuntimeError("sin velas validas para " + pair)

    sd = history.save_history(pair, "1day", daily)
    s4 = history.save_history(pair, "4h", four)

    print("   1day: " + str(len(sd)) + " velas | "
          + str(sd["datetime"].min())[:16] + " -> "
          + str(sd["datetime"].max())[:16] + " UTC")
    print("   4h:   " + str(len(s4)) + " velas | "
          + str(s4["datetime"].min())[:16] + " -> "
          + str(s4["datetime"].max())[:16] + " UTC")
    print("   guardado: " + str(history._path(pair, "1day")))
    print("   guardado: " + str(history._path(pair, "4h")))


def main():
    p = argparse.ArgumentParser(
        description="Descarga historial publico de Yahoo Finance y lo guarda en data/history."
    )
    p.add_argument("--pairs", nargs="*", default=None,
                   help="Pares a descargar. Por defecto usa market.pairs del config.")
    p.add_argument("--daily-range", default="10y",
                   help="Rango diario de Yahoo (default 10y).")
    p.add_argument("--hourly-range", default="730d",
                   help="Rango horario de Yahoo (default 730d).")
    a = p.parse_args()

    pares = a.pairs or CFG["market"]["pairs"]
    desconocidos = [x for x in pares if x not in SYMBOLS]
    if desconocidos:
        print("[error] pares sin simbolo Yahoo: " + ", ".join(desconocidos))
        raise SystemExit(1)

    print("Fuente: Yahoo Finance. NO es XM ni Twelve Data.")
    print("4h se agrega desde velas de 1h. Solo se guardan velas cerradas.")
    print("")

    errores = 0
    for pair in pares:
        try:
            construir(pair, a.daily_range, a.hourly_range)
        except Exception as e:
            print("   [error] " + str(e))
            errores += 1
        print("")

    if errores:
        print(str(errores) + " par(es) con error.")
        raise SystemExit(1)

    print("Historial listo. Etapa 5 puede usar el cache sin gastar creditos.")


if __name__ == "__main__":
    main()
