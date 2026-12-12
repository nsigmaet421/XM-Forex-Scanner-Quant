# Cache historico en CSV. v6.0.0:
# - Importacion de historial profundo exportado desde MetaTrader 5 (importar_mt5.py).
# - Actualizacion incremental con Twelve Data (30 velas) sin duplicados.
# - Control de frescura en dias habiles para no re-descargar 5000 velas.
import pandas as pd
from .settings import HISTORY_DIR, CFG
from .data import candles, incremental_candles

COLUMNS = ["datetime", "open", "high", "low", "close"]
INCREMENTAL_SIZE = 30
MAX_CACHE_AGE_BUSINESS_DAYS = 3


def _path(pair, interval):
    safe = pair.replace("/", "_")
    return HISTORY_DIR / (safe + "_" + interval + ".csv")


def normalize(df):
    # Formato estandar: datetime UTC + OHLC numericos, ordenado y sin duplicados.
    if df is None or len(df) == 0:
        return pd.DataFrame(columns=COLUMNS)
    if not set(COLUMNS).issubset(set(df.columns)):
        return pd.DataFrame(columns=COLUMNS)

    out = df.copy()
    out["datetime"] = pd.to_datetime(out["datetime"], utc=True, errors="coerce")
    for col in ("open", "high", "low", "close"):
        out[col] = pd.to_numeric(out[col], errors="coerce")

    out = out.dropna(subset=COLUMNS)
    out = out[COLUMNS]
    # Las velas nuevas van al final: keep="last" les da prioridad.
    out = out.drop_duplicates(subset=["datetime"], keep="last")
    out = out.sort_values("datetime")
    return out.reset_index(drop=True)


def save_history(pair, interval, df):
    df = normalize(df)
    if df.empty:
        return df
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(_path(pair, interval), index=False, encoding="utf-8")
    return df


def merge_history(old, new):
    # Las velas nuevas tienen prioridad en timestamps repetidos.
    a = normalize(old)
    b = normalize(new)
    if a.empty:
        return b
    if b.empty:
        return a
    return normalize(pd.concat([a, b], ignore_index=True))


def load_history(pair, interval=None):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    p = _path(pair, interval)
    if not p.exists():
        return pd.DataFrame(columns=COLUMNS)
    try:
        df = pd.read_csv(p)
    except Exception:
        return pd.DataFrame(columns=COLUMNS)
    return normalize(df)


def last_history_datetime(pair, interval=None):
    df = load_history(pair, interval)
    if df.empty:
        return None
    return df["datetime"].max()


def business_days_since(ts, now=None):
    # Dias habiles transcurridos entre ts y ahora (lun-vie, sin festivos).
    if ts is None:
        return 10 ** 9
    now = now or pd.Timestamp.now(tz="UTC")
    last = pd.Timestamp(ts)
    if last.tzinfo is None:
        last = last.tz_localize("UTC")
    else:
        last = last.tz_convert("UTC")

    d0, d1 = last.date(), now.date()
    if d1 <= d0:
        return 0
    try:
        # bdate_range incluye ambos extremos.
        return max(0, len(pd.bdate_range(d0, d1)) - 1)
    except Exception:
        return (d1 - d0).days


def is_cache_stale(pair, interval=None, max_business_days=MAX_CACHE_AGE_BUSINESS_DAYS):
    return business_days_since(last_history_datetime(pair, interval)) > int(max_business_days)


def download_history(pair, interval=None, size=None, merge=True):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    if size is None:
        if interval == CFG["market"].get("tf_slow", "1day"):
            size = int(CFG["market"].get("backtest_outputsize_slow", 1250))
        else:
            size = int(CFG["market"].get("backtest_outputsize", 5000))

    df = candles(pair, interval, size)
    if df.empty:
        return df

    if merge:
        df = merge_history(load_history(pair, interval), df)
    return save_history(pair, interval, df)


def update_history(pair, interval=None, size=INCREMENTAL_SIZE):
    # Pide solo las velas recientes y las fusiona con el CSV local.
    interval = interval or CFG["market"].get("tf_fast", "4h")
    old = load_history(pair, interval)

    try:
        new = incremental_candles(pair, interval, size)
    except Exception:
        if not old.empty:
            return old
        raise

    if new is None or new.empty:
        return old

    if not old.empty:
        last = old["datetime"].max()
        # Solo velas nuevas (>= ultima local para reemplazar una vela parcial).
        new = new[new["datetime"] >= last]

    merged = merge_history(old, new)
    return save_history(pair, interval, merged)


def ensure_history(pair, interval=None, full_size=None, incremental_size=INCREMENTAL_SIZE):
    # Sin cache: descarga completa. Con cache fresco: actualizacion incremental.
    # Con cache viejo: descarga completa fusionada para no dejar un agujero.
    interval = interval or CFG["market"].get("tf_fast", "4h")
    local = load_history(pair, interval)

    if local.empty:
        return download_history(pair, interval, full_size, merge=False)

    if len(local) < 60:
        return download_history(pair, interval, full_size, merge=True)

    if is_cache_stale(pair, interval, MAX_CACHE_AGE_BUSINESS_DAYS):
        return download_history(pair, interval, full_size, merge=True)

    return update_history(pair, interval, incremental_size)


def report_depth(pair, interval=None):
    interval = interval or CFG["market"].get("tf_fast", "4h")
    df = load_history(pair, interval)
    if df.empty:
        print(pair + " " + interval + ": sin cache")
        return
    t = pd.to_datetime(df["datetime"])
    gaps = t.diff().dt.total_seconds().dropna()
    big = gaps[gaps > gaps.median() * 3].count()
    print(
        pair + " " + interval + ": " + str(len(df)) + " velas | "
        + str(t.min())[:16] + " -> " + str(t.max())[:16]
        + " | huecos sospechosos: " + str(big)
    )


def validate_integrity(pair, interval, max_gap_multiplier=3.0):
    df = load_history(pair, interval)
    if df.empty:
        return {"ok": False, "issues": ["DataFrame vacio"], "stats": {}}
    issues = []
    stats = {"rows": len(df)}
    dups = int(df.duplicated(subset=["datetime"]).sum())
    stats["duplicates"] = dups
    if dups > 0:
        issues.append(f"duplicados: {dups}")
    bad_ohlc = int(((df["high"] < df["low"]) | (df["close"] <= 0) | (df["open"] <= 0)).sum())
    stats["bad_ohlc"] = bad_ohlc
    if bad_ohlc > 0:
        issues.append(f"OHLC invalido: {bad_ohlc} filas")
    expected_sec = {"15min": 900, "1h": 3600, "4h": 14400, "1day": 86400}.get(interval, 14400)
    gaps = df["datetime"].diff().dt.total_seconds().dropna()
    big_gaps = gaps[gaps > expected_sec * max_gap_multiplier]
    stats["big_gaps"] = int(len(big_gaps))
    stats["from"] = str(df["datetime"].min())[:16]
    stats["to"] = str(df["datetime"].max())[:16]
    return {"ok": len(issues) == 0, "issues": issues, "stats": stats}
