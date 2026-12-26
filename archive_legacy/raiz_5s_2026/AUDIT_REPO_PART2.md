

## FILE: xm_forex/mt5_bridge.py
```
import json
import os
import time
from pathlib import Path

COMMON_DIR = Path(os.environ.get("APPDATA", "")) / "MetaQuotes" / "Terminal" / "Common" / "Files"
ORDER_FILE = COMMON_DIR / "xm_ordenes.json"

def export_order_to_mt5(sig, signal_id, demo_scale=0.01):
    COMMON_DIR.mkdir(parents=True, exist_ok=True)
    lot_mt5 = max(0.01, round(float(sig["lot"]) * float(demo_scale), 2))
    payload = {
        "id": int(signal_id),
        "action": "OPEN",
        "symbol_base": sig["pair"].replace("/", ""),
        "direction": sig["direction"],
        "lot": lot_mt5,
        "sl": round(float(sig["sl"]), 5),
        "tp": round(float(sig["tp1"]), 5),
        "comment": f"XM_Scanner_{signal_id}"
    }
    ORDER_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(ORDER_FILE), lot_mt5

def export_close_to_mt5(pair, signal_id):
    COMMON_DIR.mkdir(parents=True, exist_ok=True)
    cmd_id = int(time.time())
    payload = {
        "id": cmd_id,
        "action": "CLOSE_EARLY",
        "symbol_base": pair.replace("/", ""),
        "direction": "CLOSE",
        "lot": 0.0,
        "sl": 0.0,
        "tp": 0.0,
        "comment": f"XM_Scanner_{signal_id}"
    }
    ORDER_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(ORDER_FILE)

```


## FILE: xm_forex/db.py
```
# SQLite: init_db() siempre; nunca falta una tabla. Estados sin espacios.
import sqlite3
from datetime import datetime, timezone
from .settings import DB_PATH

SCHEMA = (
    "CREATE TABLE IF NOT EXISTS signals(\n"
    " id INTEGER PRIMARY KEY AUTOINCREMENT,\n"
    " ts TEXT, pair TEXT, direction TEXT, score REAL,\n"
    " entry REAL, sl REAL, tp1 REAL, tp2 REAL, rr REAL,\n"
    " lot REAL, risk_mxn REAL, margin_mxn REAL,\n"
    " status TEXT DEFAULT 'ACTIVE', reasons TEXT, blocked TEXT,\n"
    " tf_fast TEXT, tf_slow TEXT);\n"
    "CREATE TABLE IF NOT EXISTS trades(\n"
    " id INTEGER PRIMARY KEY AUTOINCREMENT,\n"
    " signal_id INTEGER, pair TEXT, direction TEXT,\n"
    " entry REAL, entry_ts TEXT, sl REAL, tp1 REAL, tp2 REAL,\n"
    " lot REAL, risk_mxn REAL, margin_mxn REAL,\n"
    " exit REAL, exit_ts TEXT, pnl_pips REAL, pnl_mxn REAL,\n"
    " status TEXT DEFAULT 'OPEN', exit_reason TEXT,\n"
    " tf_fast TEXT, tf_slow TEXT);\n"
    "CREATE TABLE IF NOT EXISTS kv(k TEXT PRIMARY KEY, v TEXT);\n"
)


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB_PATH)
    c.row_factory = sqlite3.Row
    return c


def init_db():
    with _conn() as c:
        c.executescript(SCHEMA)


def insert_signal(**f):
    init_db()
    f.setdefault("ts", now_iso())
    f.setdefault("status", "ACTIVE")
    cols = [
        "ts", "pair", "direction", "score", "entry", "sl", "tp1", "tp2", "rr",
        "lot", "risk_mxn", "margin_mxn", "status", "reasons", "blocked",
        "tf_fast", "tf_slow"
    ]
    sql = "INSERT INTO signals(" + ",".join(cols) + ") VALUES(" + ",".join("?" * len(cols)) + ")"
    with _conn() as c:
        return c.execute(sql, [f.get(k) for k in cols]).lastrowid


def insert_trade(**f):
    init_db()
    f.setdefault("entry_ts", now_iso())
    f.setdefault("status", "OPEN")
    cols = [
        "signal_id", "pair", "direction", "entry", "entry_ts", "sl", "tp1", "tp2",
        "lot", "risk_mxn", "margin_mxn", "status", "tf_fast", "tf_slow"
    ]
    sql = "INSERT INTO trades(" + ",".join(cols) + ") VALUES(" + ",".join("?" * len(cols)) + ")"
    with _conn() as c:
        return c.execute(sql, [f.get(k) for k in cols]).lastrowid


def close_trade(trade_id, exit_price, pnl_pips, pnl_mxn, reason):
    with _conn() as c:
        c.execute(
            "UPDATE trades SET exit=?, exit_ts=?, pnl_pips=?, pnl_mxn=?, "
            "status='CLOSED', exit_reason=? WHERE id=?",
            (exit_price, now_iso(), pnl_pips, pnl_mxn, reason, trade_id)
        )


def open_trades():
    init_db()
    with _conn() as c:
        return [dict(r) for r in c.execute(
            "SELECT * FROM trades WHERE status='OPEN' ORDER BY id"
        ).fetchall()]


def closed_trades(limit=100000):
    init_db()
    with _conn() as c:
        return [dict(r) for r in c.execute(
            "SELECT * FROM trades WHERE status='CLOSED' ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()]


def equity_summary(start_balance):
    closed = closed_trades()
    pnl = sum(t["pnl_mxn"] or 0.0 for t in closed)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    daily = sum(t["pnl_mxn"] or 0.0 for t in closed if (t["exit_ts"] or "").startswith(today))
    return {
        "balance": start_balance + pnl,
        "pnl": pnl,
        "daily_pnl": daily,
        "closed": len(closed)
    }

```


## FILE: xm_forex/data.py
```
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

```


## FILE: xm_forex/news_shield.py
```
# Escudo de Noticias de Alto Impacto (Calendario economico semanal estructurado)
# Bloquea entradas 60 min antes y 30 min despues de eventos "High" de la moneda del par.
import json
from datetime import datetime, timezone
import pandas as pd
import requests
from .settings import ROOT

CACHE_FILE = ROOT / "data" / "news_calendar_cache.json"
FEED_URL = "https://faireconomy.media"

def _fetch_calendar():
    now = datetime.now(timezone.utc)
    if CACHE_FILE.exists():
        age_h = (now.timestamp() - CACHE_FILE.stat().st_mtime) / 3600.0
        if age_h < 6.0:
            try:
                return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
            except Exception:
                pass
    try:
        r = requests.get(FEED_URL, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code == 200:
            data = r.json()
            CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
            CACHE_FILE.write_text(json.dumps(data), encoding="utf-8")
            return data
    except Exception:
        pass
    if CACHE_FILE.exists():
        try:
            return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return []

def check_news_block(pair, minutes_before=60, minutes_after=30):
    currencies = set(pair.split("/"))
    events = _fetch_calendar()
    now = pd.Timestamp.now(tz="UTC")
    for ev in events:
        if str(ev.get("impact", "")).lower() != "high":
            continue
        cur = str(ev.get("country", "")).upper()
        if cur not in currencies:
            continue
        try:
            ev_dt = pd.to_datetime(ev.get("date"), utc=True)
            diff_min = (ev_dt - now).total_seconds() / 60.0
            if -minutes_after <= diff_min <= minutes_before:
                title = str(ev.get("title", "Noticia Alto Impacto"))
                return True, f"Escudo Noticias ({cur}): {title} en {int(round(diff_min))} min"
        except Exception:
            continue
    return False, None

```


## FILE: xm_forex/walkforward.py
```
# Tarea 3 - Walk-forward / fuera de muestra.
# Sin re-optimizacion: los parametros son los del config.
# El backtest se corre UNA vez sobre toda la serie y aqui se REPARTEN trades por fecha.
import numpy as np
import pandas as pd

PNL_COLS = ("pnl_mxn", "net_pnl_mxn", "pnl_net_mxn", "pnl_mxn_net", "net_pnl", "pnl")
TS_COLS = ("exit_ts", "exit_time", "entry_ts", "entry_time", "datetime")


def detect_pnl_col(trades):
    for c in PNL_COLS:
        if c in trades.columns:
            return c
    cands = [c for c in trades.columns if "pnl" in c.lower()]
    return cands[0] if cands else None


def detect_ts_col(trades):
    for c in TS_COLS:
        if c in trades.columns:
            return c
    return None


def equity_curve(trades, start_balance, pnl_col=None):
    pnl_col = pnl_col or detect_pnl_col(trades)
    if pnl_col is None or trades is None or len(trades) == 0:
        return pd.Series(dtype=float)
    pnl = pd.to_numeric(trades[pnl_col], errors="coerce").fillna(0.0)
    return start_balance + pnl.cumsum()


def metrics_from_trades(trades, start_balance, pnl_col=None):
    pnl_col = pnl_col or detect_pnl_col(trades)
    empty = {
        "trades": 0,
        "win_rate_pct": 0.0,
        "profit_factor": 0.0,
        "expectancy_mxn": 0.0,
        "net_pnl_mxn": 0.0,
        "max_drawdown_pct": 0.0,
        "final_equity_mxn": float(start_balance),
        "worst_loss_mxn": 0.0,
        "best_win_mxn": 0.0
    }

    if pnl_col is None or trades is None or len(trades) == 0:
        return empty

    pnl = pd.to_numeric(trades[pnl_col], errors="coerce").fillna(0.0).to_numpy(dtype=float)
    if pnl.size == 0:
        return empty

    wins, losses = pnl[pnl > 0], pnl[pnl < 0]
    gp, gl = float(wins.sum()), float(-losses.sum())
    pf = (gp / gl) if gl > 0 else (float("inf") if gp > 0 else 0.0)

    eq = start_balance + np.cumsum(pnl)
    peak = np.maximum.accumulate(eq)
    dd = np.where(peak > 0, (eq - peak) / peak, 0.0)

    return {
        "trades": int(pnl.size),
        "win_rate_pct": float(wins.size / pnl.size * 100.0),
        "profit_factor": pf,
        "expectancy_mxn": float(pnl.mean()),
        "net_pnl_mxn": float(pnl.sum()),
        "max_drawdown_pct": float(-dd.min() * 100.0),
        "final_equity_mxn": float(eq[-1]),
        "worst_loss_mxn": float(pnl.min()),
        "best_win_mxn": float(pnl.max())
    }


def split_windows(trades, start_balance, test_frac=0.30, n_windows=4):
    out = {
        "test_frac": test_frac,
        "n_windows": n_windows,
        "cut": None,
        "in_sample": None,
        "holdout": None,
        "windows": [],
        "pnl_col": None,
        "ts_col": None
    }

    pnl_col, ts_col = detect_pnl_col(trades), detect_ts_col(trades)
    out["pnl_col"], out["ts_col"] = pnl_col, ts_col

    if trades is None or len(trades) == 0 or pnl_col is None:
        out["in_sample"] = out["holdout"] = metrics_from_trades(trades, start_balance, pnl_col)
        out["oos_trades"] = trades
        return out

    work = trades.copy()

    if ts_col is not None:
        t = pd.to_datetime(work[ts_col], errors="coerce", utc=True)
        keep = t.notna()
        work, t = work.loc[keep].copy(), t.loc[keep].sort_values()
        work = work.loc[t.index]
        cut = t.quantile(1.0 - test_frac)
        out["cut"] = str(cut)
        in_s, oos = work.loc[t.index[t < cut]], work.loc[t.index[t >= cut]]
        ts_oos = t.loc[oos.index]
    else:
        n = len(work)
        ci = int(n * (1.0 - test_frac))
        in_s, oos, ts_oos = work.iloc[:ci], work.iloc[ci:], None

    out["in_sample"] = metrics_from_trades(in_s, start_balance, pnl_col)
    out["holdout"] = metrics_from_trades(oos, start_balance, pnl_col)
    out["oos_trades"] = oos

    if ts_oos is not None and len(oos) >= n_windows:
        for i, idx in enumerate(np.array_split(np.arange(len(oos)), n_windows), start=1):
            w = oos.iloc[idx]
            m = metrics_from_trades(w, start_balance, pnl_col)
            m["window"] = i
            wt = ts_oos.iloc[idx]
            m["from"] = str(wt.min())
            m["to"] = str(wt.max())
            out["windows"].append(m)

    return out

```


## FILE: xm_forex/hft_stochastic.py
```
"""
Motor Estocastico Multi-Horizonte de Muy Corto Plazo (1m / 10m / 60m / 120m).
100% aislado: NO toca config.json, decide.py ni el monitor v15.1 en vivo.
"""
import math
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
from .indicators import kalman_filter, hurst_exponent, perm_entropy

HORIZONS_MINS = (1, 10, 60, 120)

def poisson_tail_prob(k, lam):
    if lam <= 0 or k <= 0:
        return 0.0
    k_int = int(math.floor(k))
    term = math.exp(-min(lam, 500.0))
    cdf = term
    for i in range(1, k_int):
        term *= lam / float(i)
        cdf += term
    return float(max(0.0, min(1.0, 1.0 - cdf)))

def build_hft_features(df_m1):
    d = df_m1.copy().reset_index(drop=True)
    close = d["close"].astype(float)
    ret = np.log(close / close.shift(1)).fillna(0.0)

    # 1. Desviacion estandar realizada (15m y 60m)
    d["sigma_15m"] = ret.rolling(15).std().fillna(1e-6)
    d["sigma_60m"] = ret.rolling(60).std().fillna(1e-6)
    d["vol_ratio"] = d["sigma_15m"] / d["sigma_60m"].replace(0, 1e-6)

    # 2. Proceso de Poisson sobre intensidad de llegada de ticks
    vol_col = "tick_volume" if "tick_volume" in d.columns else ("volume" if "volume" in d.columns else None)
    if vol_col is not None:
        tv = d[vol_col].astype(float).clip(lower=1.0)
        lam = tv.rolling(30).mean().shift(1).fillna(tv.mean()).clip(lower=1.0)
        d["poisson_lam"] = lam
        d["poisson_ratio"] = tv / lam
        d["poisson_surge_p"] = [poisson_tail_prob(k, l) for k, l in zip(tv, lam)]
    else:
        d["poisson_lam"] = 10.0
        d["poisson_ratio"] = 1.0
        d["poisson_surge_p"] = 0.5

    # 3. Filtro de Kalman (deriva instantanea), Hurst R/S local y Entropia de Permutacion
    _, k_vel = kalman_filter(close)
    d["kalman_vel"] = k_vel
    d["kalman_z"] = k_vel / (close * d["sigma_15m"]).replace(0, 1e-6)
    d["hurst_m1"] = hurst_exponent(close, window=64)
    d["entropy_m1"] = perm_entropy(close, 30)

    # 4. Impulso corto normalizado por desviacion estandar
    d["mom_3m_z"] = (close - close.shift(3)) / (close * d["sigma_15m"] * math.sqrt(3.0)).replace(0, 1e-6)
    d["mom_10m_z"] = (close - close.shift(10)) / (close * d["sigma_15m"] * math.sqrt(10.0)).replace(0, 1e-6)
    return d

def monte_carlo_first_passage(price, drift_per_min, sigma_per_min, spread_price,
                              horizon_mins=10, tp_mult=1.35, sl_mult=1.15, n_paths=2000, seed=42):
    rng = np.random.default_rng(seed)
    step_sd = max(1e-8, float(sigma_per_min) * float(price))
    # Limitar deriva por minuto a un rango fisico realista (+/- 0.35 sigma/min)
    raw_mu = float(drift_per_min)
    direction = 1.0 if raw_mu >= 0 else -1.0
    step_mu = direction * min(abs(raw_mu), 0.35 * step_sd)

    # Objetivo y Stop proporcionales a la difusion real sqrt(horizon_mins)
    diff_scale = step_sd * math.sqrt(float(horizon_mins))
    tp_dist = max(spread_price * 0.60, tp_mult * diff_scale)
    sl_dist = max(spread_price * 0.60, sl_mult * diff_scale)

    shocks = rng.normal(loc=step_mu, scale=step_sd, size=(n_paths, horizon_mins))
    paths = np.cumsum(shocks, axis=1) - float(spread_price)

    wins, losses, green_any, net_pts = 0, 0, 0, []
    for p in paths:
        if np.any(p > 0):
            green_any += 1
        hit_tp = np.where(p >= tp_dist)[0]
        hit_sl = np.where(p <= -sl_dist)[0]
        t_tp = hit_tp[0] if len(hit_tp) else 999999
        t_sl = hit_sl[0] if len(hit_sl) else 999999
        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_dist)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_dist)
        else:
            net_pts.append(float(p[-1]))

    arr = np.array(net_pts, dtype=float)
    gp, gl = arr[arr > 0].sum(), -arr[arr < 0].sum()
    return {
        "horizon_mins": horizon_mins,
        "green_any_pct": float(green_any / n_paths * 100.0),
        "prob_win_pct": float(wins / n_paths * 100.0),
        "prob_loss_pct": float(losses / n_paths * 100.0),
        "expected_pts": float(arr.mean()),
        "mc_pf": float(gp / max(1e-9, gl)),
        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_dist) * 100.0),
    }

def train_and_score_horizons(feat_df, spread_price, horizons=HORIZONS_MINS):
    fcols = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
    sub = feat_df.dropna(subset=fcols).reset_index(drop=True)
    if len(sub) < 1500:
        return {}
    X_all = sub[fcols].to_numpy(float)
    x_live = X_all[-1:].copy()
    last = sub.iloc[-1]
    direction = "BUY" if float(last["kalman_vel"]) >= 0 else "SELL"

    out = {}
    for h in horizons:
        if direction == "BUY":
            fut_fav = sub["high"].rolling(h).max().shift(-h) - sub["close"]
            fut_adv = sub["close"] - sub["low"].rolling(h).min().shift(-h)
        else:
            fut_fav = sub["close"] - sub["low"].rolling(h).min().shift(-h)
            fut_adv = sub["high"].rolling(h).max().shift(-h) - sub["close"]

        # Exito estricto: alcanza +2x spread antes de caer -1.5x spread dentro de h minutos
        y = ((fut_fav > spread_price * 2.0) & (fut_fav > fut_adv * 1.2)).astype(int)
        valid = np.arange(len(sub)) < (len(sub) - h - 1)
        X, yv = X_all[valid], y.to_numpy(int)[valid]
        cut = int(len(X) * 0.70)
        if len(np.unique(yv[:cut])) < 2 or len(np.unique(yv[cut:])) < 2:
            continue

        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X[:cut], yv[:cut])
        probs_oos = clf.predict_proba(X[cut:])[:, 1]
        auc_oos = float(roc_auc_score(yv[cut:], probs_oos))
        prob_now = float(clf.predict_proba(x_live)[0, 1])

        mc = monte_carlo_first_passage(
            price=float(last["close"]),
            drift_per_min=float(last["kalman_vel"]),
            sigma_per_min=float(last["sigma_15m"]),
            spread_price=spread_price,
            horizon_mins=h,
            n_paths=1000
        )
        out[h] = {
            "direction": direction,
            "ml_prob_pct": prob_now * 100.0,
            "auc_oos": auc_oos,
            "mc_win_pct": mc["prob_win_pct"],
            "mc_pf": mc["mc_pf"],
            "spread_tp_pct": mc["spread_to_tp_pct"],
        }
    return out



# ===== PATCH: Ridge sigma_h =====
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


def build_rv_features(df_m1, target_h=10):
    df = df_m1.copy().reset_index(drop=True)
    r = df["close"].astype(float).diff()
    for w in (5, 15, 60, 240):
        df["rv_" + str(w)] = r.rolling(w).std()
    df["abs_r_1"] = r.abs()
    df["abs_r_5"] = r.abs().rolling(5).mean()
    df["hl_range"] = (df["high"] - df["low"]) / df["close"]
    df["hl_ratio_5"] = df["hl_range"].rolling(5).mean() / (df["hl_range"].rolling(60).mean() + 1e-9)
    fwd = r.shift(-1).rolling(target_h).std().shift(-(target_h - 1))
    df["target_sigma_h"] = fwd
    feat_cols = [c for c in df.columns if c.startswith(("rv_", "abs_r_", "hl_"))]
    return df, feat_cols


def fit_rv_ridge(df_m1, target_h=10, train_frac=0.65, purge=None):
    if purge is None:
        purge = target_h
    df, feat_cols = build_rv_features(df_m1, target_h=target_h)
    df = df.dropna(subset=feat_cols + ["target_sigma_h"]).reset_index(drop=True)
    n = len(df)
    cut = int(n * train_frac)
    train_end = cut - purge
    if train_end < 200:
        return None
    X = df[feat_cols].to_numpy(float)
    y = df["target_sigma_h"].to_numpy(float)
    model = make_pipeline(StandardScaler(), Ridge(alpha=1.0, random_state=42))
    model.fit(X[:train_end], y[:train_end])
    oos_start = cut + purge
    if n <= oos_start:
        return None
    y_pred = model.predict(X[oos_start:n])
    y_true = y[oos_start:n]
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    ss_tot = float(np.sum((y_true - y_true.mean()) ** 2))
    r2 = 1.0 - ss_res / max(1e-12, ss_tot)
    mae = float(np.mean(np.abs(y_true - y_pred)))
    return {"model": model, "feat_cols": feat_cols, "r2_oos": float(r2),
            "mae_oos": mae, "target_h": int(target_h)}


def predict_sigma_h(df_recent, rv_model):
    df_feat, _ = build_rv_features(df_recent, target_h=rv_model["target_h"])
    last = df_feat.dropna(subset=rv_model["feat_cols"]).tail(1)
    if last.empty:
        return None
    X = last[rv_model["feat_cols"]].to_numpy(float)
    return float(rv_model["model"].predict(X)[0])

```


## FILE: xm_forex/mc_robust.py
```
"""Monte Carlo robusto: Block Bootstrap + Student-t calibrada."""
import numpy as np
from scipy import stats


def estimate_t_nu(returns):
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < 50:
        return 3.0
    try:
        nu, loc, scale = stats.t.fit(r, floc=0.0)
        if not np.isfinite(nu) or nu <= 2.0:
            return 3.0
        return float(np.clip(nu, 2.5, 8.0))
    except Exception:
        return 3.0


def block_bootstrap_indices(n, block, rng, n_source=None):
    if n_source is None:
        n_source = n
    if block < 1:
        block = 1
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, max(1, n_source - block), size=n_blocks)
    idx = np.concatenate([np.arange(s, s + block) for s in starts])[:n]
    return idx


def block_bootstrap_ci(pnls, block=10, n_boot=2000, seed=42):
    rng = np.random.default_rng(seed)
    arr = np.asarray(pnls, dtype=float)
    arr = arr[np.isfinite(arr)]
    n = len(arr)
    if n < block * 2:
        return None
    n_blocks = max(1, n // block)
    pfs, exps = [], []
    for _ in range(n_boot):
        idx = rng.integers(0, n - block, size=n_blocks)
        sample = np.concatenate([arr[i:i + block] for i in idx])
        gp = sample[sample > 0].sum()
        gl = -sample[sample < 0].sum()
        if gl > 0:
            pfs.append(gp / gl)
        exps.append(sample.mean())
    if not pfs:
        return None
    return {
        "pf_lo": float(np.percentile(pfs, 2.5)),
        "pf_hi": float(np.percentile(pfs, 97.5)),
        "exp_lo": float(np.percentile(exps, 2.5)),
        "exp_hi": float(np.percentile(exps, 97.5)),
    }


def mc_first_passage(returns, price, spread_price, horizon_mins=10,
                     tp_mult=1.35, sl_mult=1.15, n_paths=2000, block=10,
                     seed=42, mode="block", drift_override=None):
    r = np.asarray(returns, dtype=float)
    r = r[np.isfinite(r)]
    if len(r) < block * 2:
        return None
    rng = np.random.default_rng(seed)
    sd = float(np.std(r, ddof=1))
    if sd <= 0:
        return None
    # FIX: drift futuro esperado = 0 en random walk.
    # El drift pasado NO se extrapola; solo se permite un drift minimo
    # si viene de un modelo predictivo externo (via kwarg drift_override).
    step_mu = float(drift_override) if drift_override is not None else 0.0
    diff_scale = sd * np.sqrt(float(horizon_mins))
    # TP/SL son NETOS. El movimiento de mercado necesario para tocar TP
    # es tp_dist + spread (el spread se paga al entrar). Para SL es
    # sl_dist - spread (el spread ya esta cubierto por la perdida).
    tp_net = tp_mult * diff_scale
    sl_net = sl_mult * diff_scale
    tp_dist_market = tp_net + spread_price   # movimiento de mercado para TP
    sl_dist_market = max(0.0001, sl_net - spread_price)  # movimiento para SL

    if mode == "gaussian":
        shocks = rng.normal(loc=step_mu, scale=sd, size=(n_paths, horizon_mins))
    elif mode == "student_t":
        nu = estimate_t_nu(r)
        raw = rng.standard_t(nu, size=(n_paths, horizon_mins))
        shocks = raw * (sd / np.sqrt(nu / (nu - 2.0))) + step_mu
    else:
        block_eff = min(block, horizon_mins) if horizon_mins < block else block
        block_eff = max(1, block_eff)
        paths = np.zeros((n_paths, horizon_mins))
        for i in range(n_paths):
            idx = block_bootstrap_indices(horizon_mins, block_eff, rng, n_source=len(r))
            paths[i] = r[idx]
        shocks = paths.copy()
        if step_mu != 0.0:
            shocks = shocks + step_mu

    cum = np.cumsum(shocks, axis=1)  # retorno de mercado puro, sin restar spread
    wins, losses, net_pts = 0, 0, []
    for p in cum:
        hit_tp = np.where(p >= tp_dist_market)[0]
        hit_sl = np.where(p <= -sl_dist_market)[0]
        t_tp = hit_tp[0] if len(hit_tp) else 10**9
        t_sl = hit_sl[0] if len(hit_sl) else 10**9
        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_net)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_net)
        else:
            net_pts.append(float(p[-1]) - spread_price)
    arr = np.array(net_pts, dtype=float)
    gp = arr[arr > 0].sum()
    gl = -arr[arr < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    n_green = int(np.sum(arr > 0))
    n_red = int(np.sum(arr < 0))
    return {
        "horizon_mins": int(horizon_mins),
        "prob_tp_pct": float(wins / n_paths * 100.0),
        "prob_sl_pct": float(losses / n_paths * 100.0),
        "prob_green_pct": float(n_green / n_paths * 100.0),
        "prob_red_pct": float(n_red / n_paths * 100.0),
        "prob_win_pct": float(wins / n_paths * 100.0),
        "prob_loss_pct": float(losses / n_paths * 100.0),
        "expected_pts": float(arr.mean()),
        "mc_pf": pf,
        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_net + spread_price) * 100.0),
        "mode": mode,
    }

```


## FILE: escaner_muy_corto.py
```
#!/usr/bin/env python3
"""
ESCANER ESTOCASTICO DE MUY CORTO PLAZO (1m / 10m / 60m / 120m)
100% independiente de v15.1. Solo analisis y simulacion en tiempo real.
Uso:
  py escaner_muy_corto.py            (Escaneo unico comparativo)
  py escaner_muy_corto.py --monitor  (Vigilancia continua cada 60s)
"""
import argparse, time
import MetaTrader5 as mt5
import pandas as pd
from xm_forex.hft_stochastic import build_hft_features, train_and_score_horizons, HORIZONS_MINS

ACTIVOS_HFT = ["USDJPY#", "EURUSD#", "GOLD#", "US500Cash#", "SOLUSD#", "ETHUSD#"]

def scan_hft_once():
    if not mt5.initialize():
        print("Abre primero XM Global MT5.")
        return
    print("=" * 84)
    print(" MODO MUY CORTO PLAZO: POISSON + KALMAN + HURST + MONTE CARLO + ML (1m..120m)")
    print("=" * 84)

    for sym in ACTIVOS_HFT:
        if not mt5.symbol_select(sym, True):
            continue
        info = mt5.symbol_info(sym)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 15000)
        if rates is None or len(rates) < 3000 or info is None:
            continue

        df = pd.DataFrame(rates)
        df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
        feat_df = build_hft_features(df)
        last = feat_df.iloc[-1]
        spread_px = float(info.spread) * float(info.point)
        atr_1m = float(last["close"] * last["sigma_15m"])
        df["dt"] = pd.to_datetime(df["datetime"], utc=True)
        hoy_df = df[df["dt"].dt.date == df["dt"].iloc[-1].date()]
        pip_sz = 0.01 if "JPY" in sym else (0.1 if "GOLD" in sym or "US500" in sym or "ETH" in sym or "SOL" in sym else 0.0001)
        rango_hoy = float((hoy_df["high"].max() - hoy_df["low"].min()) / pip_sz) if len(hoy_df) else 0.0
        vol_dia_est = float(last["sigma_60m"] * last["close"] * (1440 ** 0.5) / pip_sz)
        pct_consumido = min(100.0, (rango_hoy / max(1.0, vol_dia_est)) * 100.0)
        sp_vol = spread_px / max(1e-9, atr_1m)

        res = train_and_score_horizons(feat_df, spread_px, HORIZONS_MINS)
        if not res:
            continue

        best_h = max(res.keys(), key=lambda h: res[h]["mc_pf"] * (res[h]["ml_prob_pct"] / 100.0))
        d_now = res[best_h]["direction"]
        print(chr(10) + f">>> {sym:11s} | Rango hoy: {rango_hoy:.1f} pips ({pct_consumido:.0f}% del rango diario estimado) | Dir: {d_now:4s} | Hurst(M1): {last['hurst_m1']:.2f} | Entropia: {last['entropy_m1']:.2f} | PoissonRatio: {last['poisson_ratio']:.2f}x | Spread/Vol(1m): {sp_vol:.2f}x")
        print(f"    {'Horizonte':10s} | {'ML Prob':8s} | {'AUC OOS':8s} | {'MC Win%':8s} | {'MC PF':7s} | {'Spread/TP':10s} | Veredicto")
        for h in HORIZONS_MINS:
            r = res[h]
            ok = (r["mc_pf"] > 1.15) and (r["auc_oos"] > 0.54) and (r["spread_tp_pct"] < 35.0)
            tag = "APTO" if ok else "RUIDO/COSTO"
            star = " <-- OPTIMO" if h == best_h else ""
            print(f"    {str(h)+' min':10s} | {r['ml_prob_pct']:6.1f}% | {r['auc_oos']:8.3f} | {r['mc_win_pct']:6.1f}% | {r['mc_pf']:7.2f} | {r['spread_tp_pct']:8.1f}% | {tag}{star}")

    mt5.shutdown()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--monitor", action="store_true")
    args = ap.parse_args()
    if not args.monitor:
        scan_hft_once()
    else:
        while True:
            scan_hft_once()
            print(chr(10) + "Esperando 60s para el siguiente cierre de vela M1 (Ctrl+C para salir)...")
            time.sleep(60)

if __name__ == "__main__":
    main()

```
