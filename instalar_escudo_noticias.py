from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Crear modulo xm_forex/news_shield.py (Calendario economico estructurado)
news_code = '''# Escudo de Noticias de Alto Impacto (Calendario economico semanal estructurado)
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
'''
(ROOT / "xm_forex" / "news_shield.py").write_text(news_code, encoding="utf-8")

# 2. Integrar check_news_block en main.py
p_main = ROOT / "main.py"
m_code = p_main.read_text(encoding="utf-8")
if "news_shield" not in m_code:
    m_code = m_code.replace(
        "from xm_forex import db, data, strategy, simulator, risk, notify, history",
        "from xm_forex import db, data, strategy, simulator, risk, notify, history\nfrom xm_forex.news_shield import check_news_block"
    )
    old_blk = '''        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"]:'''
    new_blk = '''        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"]:
            blocked_news, news_msg = check_news_block(pair, minutes_before=60, minutes_after=30)
            if blocked_news:
                sig["blocks"].append(news_msg)

        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"]:'''
    m_code = m_code.replace(old_blk, new_blk, 1)
    p_main.write_text(m_code, encoding="utf-8")

print("OK Escudo de Noticias Estructurado instalado en main.py.")
