import json
import urllib.request
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data" / "portafolio_7_activos"

ACTIVOS_MAP = {
    "GOLD":   {"mt5": ["GOLD#", "GOLD", "XAUUSD#", "XAUUSD"],     "yf": "GC=F"},
    "SILVER": {"mt5": ["SILVER#", "SILVER", "XAGUSD#", "XAGUSD"], "yf": "SI=F"},
    "USDJPY": {"mt5": ["USDJPY#", "USDJPY"],                      "yf": "USDJPY=X"},
    "EURJPY": {"mt5": ["EURJPY#", "EURJPY"],                      "yf": "EURJPY=X"},
    "GBPJPY": {"mt5": ["GBPJPY#", "GBPJPY"],                      "yf": "GBPJPY=X"},
    "CHFJPY": {"mt5": ["CHFJPY#", "CHFJPY"],                      "yf": "CHFJPY=X"},
    "CADJPY": {"mt5": ["CADJPY#", "CADJPY"],                      "yf": "CADJPY=X"},
}

def intentar_mt5() -> dict[str, dict[str, pd.DataFrame]]:
    """Intenta extraer M5, M15, H1 y D1 directamente desde terminal MT5 local si esta activo."""
    try:
        import MetaTrader5 as mt5
        if not mt5.initialize():
            return {}
        tfs = {"M5": (mt5.TIMEFRAME_M5, 60000), "M15": (mt5.TIMEFRAME_M15, 40000), "H1": (mt5.TIMEFRAME_H1, 15000), "D1": (mt5.TIMEFRAME_D1, 2500)}
        res = {}
        for clave, cfg in ACTIVOS_MAP.items():
            sym_ok = next((s for s in cfg["mt5"] if mt5.symbol_info(s) is not None), None)
            if not sym_ok:
                continue
            mt5.symbol_select(sym_ok, True)
            res[clave] = {}
            for tf_nom, (tf_id, n_bars) in tfs.items():
                rates = mt5.copy_rates_from_pos(sym_ok, tf_id, 0, n_bars)
                if rates is not None and len(rates) > 200:
                    df = pd.DataFrame(rates)
                    df["date"] = pd.to_datetime(df["time"], unit="s")
                    df = df[["date", "open", "high", "low", "close"]].sort_values("date").drop_duplicates("date")
                    res[clave][tf_nom] = df
        mt5.shutdown()
        return res
    except Exception:
        return {}

def descargar_yf_json(ticker: str, range_str: str = "2y", interval: str = "1h") -> pd.DataFrame:
    """Descarga OHLC directo desde la API publica de chart de Yahoo Finance sin dependencias extra."""
    host = "https://yahoo.com"
    path = f"/v8/finance/chart/{ticker}?range={range_str}&interval={interval}"
    req = urllib.request.Request(host + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    result = data["chart"]["result"][0]
    ts = result["timestamp"]
    quote = result["indicators"]["quote"][0]
    df = pd.DataFrame({
        "date":  pd.to_datetime(ts, unit="s"),
        "open":  pd.to_numeric(quote["open"], errors="coerce"),
        "high":  pd.to_numeric(quote["high"], errors="coerce"),
        "low":   pd.to_numeric(quote["low"], errors="coerce"),
        "close": pd.to_numeric(quote["close"], errors="coerce"),
    }).dropna()
    return df[df["close"] > 0].sort_values("date").drop_duplicates("date").reset_index(drop=True)

def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("=" * 92)
    print(" DESCARGA / CARGA DE LOS 7 ACTIVOS DEL PORTAFOLIO (GOLD, SILVER, USDJPY, EURJPY, GBPJPY, CHFJPY, CADJPY)")
    print("=" * 92)

    datos_mt5 = intentar_mt5()
    if len(datos_mt5) == 7:
        print("[FUENTE: MT5 LOCAL DIRECTO] Extrayendo M5, M15, H1 y D1 reales de XM...")
        for clave, tfs in datos_mt5.items():
            for tf_nom, df in tfs.items():
                p_out = OUT_DIR / f"{clave}_{tf_nom}.parquet"
                df.to_parquet(p_out, index=False)
            print(f"  [OK] {clave:7s} | M5={len(tfs.get('M5', [])):6,d} | M15={len(tfs.get('M15', [])):6,d} | H1={len(tfs.get('H1', [])):5,d} | D1={len(tfs.get('D1', [])):4,d}")
        return

    print("[FUENTE: API HISTORICA PUBLICA + FUSION CSV LOCAL] MT5 no activo localmente; descargando H1 (2 anos) y D1 (10 anos)...")
    for clave, cfg in ACTIVOS_MAP.items():
        tk = cfg["yf"]
        try:
            df_h1 = descargar_yf_json(tk, range_str="730d", interval="1h")
            df_d1 = descargar_yf_json(tk, range_str="10y", interval="1d")
            df_h1.to_parquet(OUT_DIR / f"{clave}_H1.parquet", index=False)
            df_d1.to_parquet(OUT_DIR / f"{clave}_D1.parquet", index=False)
            print(f"  [OK] {clave:7s} ({tk:8s}) | H1={len(df_h1):6,d} velas ({df_h1['date'].iloc[0].date()} -> {df_h1['date'].iloc[-1].date()}) | D1={len(df_d1):5,d} dias")
        except Exception as ex:
            print(f"  [WARN] {clave:7s} ({tk}): {ex}")

    print("=" * 92)
    print(f"[LISTO] Datos de los 7 activos almacenados en: {OUT_DIR}")

if __name__ == "__main__":
    main()
