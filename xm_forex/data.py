import pandas as pd
import yfinance as yf
from .settings import CFG

INCREMENTAL_SIZE = 50
_YF_MAP = {
    "EUR/USD": "EURUSD=X", "GBP/USD": "GBPUSD=X", "USD/JPY": "USDJPY=X",
    "USD/CHF": "USDCHF=X", "AUD/USD": "AUDUSD=X", "NZD/USD": "NZDUSD=X",
    "USD/CAD": "USDCAD=X", "EUR/GBP": "EURGBP=X", "EUR/JPY": "EURJPY=X",
    "GBP/JPY": "GBPJPY=X", "AUD/CAD": "AUDCAD=X", "EUR/AUD": "EURAUD=X",
    "AUD/JPY": "AUDJPY=X"
}
_SEC = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}


def _try_mt5_candles(pair: str, interval: str, outputsize: int = 500):
    try:
        from xm_forex.mt5_feed import fetch_mt5_candles
        df = fetch_mt5_candles(pair, interval, count=outputsize)
        if df is not None and len(df) >= 60:
            return df, "xm_mt5_live"
    except Exception:
        pass
    return None, None

def candles(pair, interval=None, size=200):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    sym = _YF_MAP.get(pair, pair.replace("/", "") + "=X")
    if interval == "1day":
        df = yf.download(sym, period="10y", interval="1d", progress=False, auto_adjust=False)
    else:
        df = yf.download(sym, period="730d", interval="1h", progress=False, auto_adjust=False)
    if df is None or df.empty:
        return pd.DataFrame(columns=["datetime", "open", "high", "low", "close"])
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df.reset_index()
    dt_col = "Datetime" if "Datetime" in df.columns else "Date"
    df["datetime"] = pd.to_datetime(df[dt_col], utc=True)
    df = df.rename(columns={"Open": "open", "High": "high", "Low": "low", "Close": "close"})
    df = df[["datetime", "open", "high", "low", "close"]].dropna().sort_values("datetime")
    if interval == "4h":
        df = df.set_index("datetime").resample("4h").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna().reset_index()
    sec = _SEC.get(interval, 14400)
    now = pd.Timestamp.now(tz="UTC")
    return df[df["datetime"] + pd.Timedelta(seconds=sec) <= now].tail(int(size)).reset_index(drop=True)

def incremental_candles(pair, interval=None, size=INCREMENTAL_SIZE):
    return candles(pair, interval, size)

def usd_mxn():
    try:
        df = yf.download("USDMXN=X", period="5d", interval="1h", progress=False, auto_adjust=False)
        if df is not None and not df.empty:
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            px = float(df["Close"].dropna().iloc[-1])
            if px > 0:
                return px, True
    except Exception:
        pass
    return float(CFG["account"].get("usd_mxn_fallback", 19.85)), False
