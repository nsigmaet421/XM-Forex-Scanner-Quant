from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Crear conector directo a MetaTrader 5 (xm_forex/mt5_feed.py)
mt5_code = '''import MetaTrader5 as mt5
import pandas as pd

_TF_MAP = {
    "15min": mt5.TIMEFRAME_M15,
    "1h": mt5.TIMEFRAME_H1,
    "4h": mt5.TIMEFRAME_H4,
    "1day": mt5.TIMEFRAME_D1,
}

def _ensure_init():
    if not mt5.initialize():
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
'''
(ROOT / "xm_forex" / "mt5_feed.py").write_text(mt5_code, encoding="utf-8")

# 2. Actualizar xm_forex/data.py para leer directo de MT5
data_code = '''import pandas as pd
from .settings import CFG
from .mt5_feed import get_candles_mt5, get_usdmxn_mt5

INCREMENTAL_SIZE = 50

def candles(pair, interval=None, size=200):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    return get_candles_mt5(pair, interval, size)

def incremental_candles(pair, interval=None, size=INCREMENTAL_SIZE):
    return candles(pair, interval, size)

def usd_mxn():
    fb = float(CFG["account"].get("usd_mxn_fallback", 19.85))
    return get_usdmxn_mt5(fb)
'''
(ROOT / "xm_forex" / "data.py").write_text(data_code, encoding="utf-8")

# 3. Actualizar main.py para usar USD/MXN en vivo de MT5 sin limites
p_main = ROOT / "main.py"
m_code = p_main.read_text(encoding="utf-8")
m_code = m_code.replace(
    'usdmxn = float(CFG["account"].get("usd_mxn_fallback", 19.85))\n    fx_live = False\n    print("[info] USD/MXN fallback " + str(usdmxn) + " (para mantener 6 llamadas API por escaneo)")',
    'usdmxn, fx_live = data.usd_mxn()\n    print("[info] USD/MXN MT5 XM = " + str(usdmxn) + (" (en vivo)" if fx_live else " (fallback)"))'
)
p_main.write_text(m_code, encoding="utf-8")
print("OK Conexion directa a MetaTrader 5 de XM instalada.")
