# Panel Streamlit. Ejecutar SIEMPRE con: streamlit run dashboard.py
import sqlite3
import pandas as pd
import streamlit as st
from xm_forex import db
from xm_forex.settings import CFG, DB_PATH

st.set_page_config(page_title="XM Forex Scanner Final v6.0.0", layout="wide")
st.title("XM Forex Scanner Final v6.0.0 - analisis y simulacion")
st.caption("Solo virtual. Feed externo (Twelve Data), no bid/ask de XM. Estrategia no validada.")

db.init_db()

with sqlite3.connect(DB_PATH) as con:
    signals = pd.read_sql_query("SELECT * FROM signals ORDER BY id DESC LIMIT 200", con)
    trades = pd.read_sql_query("SELECT * FROM trades ORDER BY id DESC", con)

closed = trades[trades["status"] == "CLOSED"] if not trades.empty else trades
opens = trades[trades["status"] == "OPEN"] if not trades.empty else trades

pnl = float(closed["pnl_mxn"].fillna(0).sum()) if not closed.empty else 0.0
bal = float(CFG["account"]["starting_balance_mxn"]) + pnl
wins = int((closed["pnl_mxn"] > 0).sum()) if not closed.empty else 0
wr = wins / len(closed) * 100 if len(closed) else 0.0

st.subheader("Perfil activo")
st.write(
    "Mode: **" + str(CFG.get("mode")) + "** | TF rapida: **"
    + str(CFG["market"].get("tf_fast")) + "** | TF lenta: **"
    + str(CFG["market"].get("tf_slow")) + "** | Pares: **"
    + ", ".join(CFG["market"].get("pairs", [])) + "**"
)

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Equity virtual (MXN)", format(bal, ",.2f"))
c2.metric("PnL cerrado (MXN)", format(pnl, ",.2f"))
c3.metric("Abiertas", len(opens))
c4.metric("Cerradas", len(closed))
c5.metric("Win rate", format(wr, ".1f") + "%")

if not CFG["account"].get("margin_levels_verified", False):
    st.warning(
        "Niveles de margin call/stop-out NO verificados. "
        "Lotaje aproximado. No usar para operar real."
    )

t1, t2, t3 = st.tabs(["Senales", "Operaciones", "Configuracion"])

with t1:
    if signals.empty:
        st.info("Sin senales. Ejecuta: python main.py --once")
    else:
        st.dataframe(signals, use_container_width=True)

with t2:
    st.subheader("Abiertas")
    st.dataframe(opens, use_container_width=True)
    st.subheader("Cerradas")
    st.dataframe(closed, use_container_width=True)

with t3:
    st.json(CFG)
