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
