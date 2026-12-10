import MetaTrader5 as mt5
import pandas as pd

_TF_MAP = {
    "15min": mt5.TIMEFRAME_M15,
    "1h": mt5.TIMEFRAME_H1,
    "4h": mt5.TIMEFRAME_H4,
    "1day": mt5.TIMEFRAME_D1,
}

def _ensure_init():
    if not mt5.initialize(path=r"C:\Program Files\XM Global MT5	erminal64.exe"):
        raise RuntimeError("No se pudo conectar a MetaTrader 5. Abre MT5 en tu PC e inicia sesion.")

def resolve_symbol(pair):
    _ensure_init()
    clean = pair.replace("/", "")
    candidates = [clean + "micro#", clean + "micro", clean + "#", clean]
    for sym in candidates:
        info = mt5.symbol_info(sym)
        if info is not None:
            if not info.visible:
                mt5.symbol_select(sym, True)
            return sym
    raise RuntimeError("Simbolo no encontrado en tu MT5 de XM: " + pair)

def get_candles_mt5(pair, interval="4h", count=5000):
    sym = resolve_symbol(pair)
    tf = _TF_MAP.get(interval, mt5.TIMEFRAME_H4)
    # pos=1 omite la vela actual en formacion y toma solo velas cerradas
    rates = mt5.copy_rates_from_pos(sym, tf, 1, int(count))
    if rates is None or len(rates) == 0:
        return pd.DataFrame(columns=["datetime", "open", "high", "low", "close"])
    df = pd.DataFrame(rates)
    df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
    df = df[["datetime", "open", "high", "low", "close"]].drop_duplicates(subset=["datetime"]).sort_values("datetime")
    return df.reset_index(drop=True)

def get_usdmxn_mt5(fallback=19.85):
    try:
        sym = resolve_symbol("USD/MXN")
        tick = mt5.symbol_info_tick(sym)
        if tick is not None and tick.bid > 0:
            return float(tick.bid), True
    except Exception:
        pass
    return float(fallback), False
