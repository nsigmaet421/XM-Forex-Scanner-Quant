from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import yfinance as yf

cache_dir = Path("quant_lab/data_cache")
tickers = {
    "US500Cash": "^GSPC",
    "US30Cash":  "^DJI",
    "US100Cash": "^IXIC",
    "JP225Cash": "^N225",
    "GER40Cash": "^GDAXI",
    "UK100Cash": "^FTSE",
    "GOLD":      "GC=F",
    "SILVER":    "SI=F",
    "OILCash":   "CL=F",
    "BTCUSD":    "BTC-USD",
    "ETHUSD":    "ETH-USD",
}

print("=" * 106)
print(" DESCARGA SECULAR COMPLETA VIA YFINANCE (start=1900-01-01 -> 2027) -> DATA_CACHE/")
print("=" * 106)

for sym, tkr in tickers.items():
    p_xm = cache_dir / f"{sym}_D1.csv"
    if not p_xm.exists():
        continue
    df_xm = pd.read_csv(p_xm)
    # Limpiar posibles filas sueltas de 1969/1970 del intento previo
    df_xm = df_xm[df_xm["time"] > 31536000].copy()
    t_min_xm = int(df_xm["time"].min())
    yr_antes = datetime.fromtimestamp(t_min_xm, tz=timezone.utc).year

    try:
        hist = yf.download(tkr, start="1900-01-01", end="2027-01-02", interval="1d", progress=False, auto_adjust=False)
        if hist is None or len(hist) == 0:
            continue
        if isinstance(hist.columns, pd.MultiIndex):
            hist.columns = hist.columns.get_level_values(0)
        hist = hist.reset_index()
        dt_col = "Date" if "Date" in hist.columns else hist.columns[0]
        ts = (pd.to_datetime(hist[dt_col], utc=True).dt.normalize().astype("int64") // 10**9).values
        df_y = pd.DataFrame({
            "time": ts,
            "open": hist["Open"].fillna(hist["Close"]).astype(float).values,
            "high": hist["High"].fillna(hist["Close"]).astype(float).values,
            "low": hist["Low"].fillna(hist["Close"]).astype(float).values,
            "close": hist["Close"].astype(float).values,
            "tick_volume": hist["Volume"].fillna(1000).astype(int).values,
            "spread": 0,
            "real_volume": 0,
        }).dropna(subset=["close"])

        df_prev = df_y[df_y["time"] < t_min_xm].drop_duplicates("time")
        if len(df_prev) > 0:
            df_unido = pd.concat([df_prev, df_xm], ignore_index=True).sort_values("time").reset_index(drop=True)
            df_unido.to_csv(p_xm, index=False)
            yr_despues = datetime.fromtimestamp(int(df_unido["time"].min()), tz=timezone.utc).year
            print(f"  [SECULAR OK] {sym:<12} | Antes: {yr_antes} -> Ahora: {yr_despues} ({len(df_unido):6,d} velas diarias D1)")
        else:
            print(f"  [COMPLETO]   {sym:<12} | Ya estaba al maximo ({yr_antes} | {len(df_xm):6,d} velas)")
    except Exception as e:
        print(f"  [AVISO]      {sym:<12} | {type(e).__name__}")

print("=" * 106)
