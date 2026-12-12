# Matematica de cuenta: pips, lotes, margen y stop-out (MXN, aprox).
# Soporte correcto para cruces sin USD usando tasas fallback.
import math
from .settings import CFG


def pip_size(pair):
    return 0.01 if pair.endswith("JPY") else 0.0001


def to_pips(pair, diff):
    return float(diff) / pip_size(pair)


def contract():
    return float(CFG["account"].get("contract_size", 1000))


def _cfg_rate(key, default):
    try:
        v = float(CFG["account"].get(key, default))
        if v > 0:
            return v
    except Exception:
        pass
    return float(default)


def _usdjpy_rate(pair, price):
    base, quote = pair.split("/")
    if quote == "JPY" and base == "USD":
        try:
            p = float(price)
            if p > 0:
                return p
        except Exception:
            pass
    return _cfg_rate("usdjpy_fallback", 150.0)


def _quote_to_usd(pair, price, quote_to_usd=None):
    # Devuelve (USD por 1 unidad de la divisa cotizada, exacto).
    if quote_to_usd is not None:
        try:
            v = float(quote_to_usd)
            if v > 0:
                return v, True
        except Exception:
            pass

    base, quote = pair.split("/")
    try:
        p = float(price)
    except Exception:
        p = 0.0

    if quote == "USD":
        return 1.0, True

    if quote == "JPY":
        if base == "USD" and p > 0:
            return 1.0 / p, True
        rate = _usdjpy_rate(pair, price)
        return (1.0 / rate if rate > 0 else 0.0), False

    if quote in ("GBP", "AUD", "NZD"):
        if base == "USD" and p > 0:
            # Par inverso: USD/GBP, USD/AUD, USD/NZD.
            return 1.0 / p, True
        if quote == "GBP":
            return _cfg_rate("gbpusd_fallback", 1.27), False
        if quote == "AUD":
            return _cfg_rate("audusd_fallback", 0.65), False
        return _cfg_rate("nzdusd_fallback", 0.60), False

    if quote in ("CAD", "CHF"):
        if base == "USD" and p > 0:
            # USD/CAD o USD/CHF: la cotizada vale 1/price USD.
            return 1.0 / p, True
        if quote == "CAD":
            rate = _cfg_rate("usdcad_fallback", 1.38)
        else:
            rate = _cfg_rate("usdchf_fallback", 0.88)
        return (1.0 / rate if rate > 0 else 0.0), False

    # Divisa desconocida: aproximacion neutra, marcada como no exacta.
    return 1.0, False


def pip_value_mxn(pair, lot, price, usdmxn, quote_to_usd=None):
    # Valor de un pip en MXN.
    # pair: EUR/USD, USD/JPY, EUR/GBP, AUD/CAD, etc.
    # lot: volumen en lotes de la plataforma.
    # price: precio actual del par.
    # usdmxn: USD/MXN.
    # quote_to_usd: opcional. USD por 1 unidad de la divisa cotizada.
    ps = pip_size(pair)
    cs = contract()
    v_quote = ps * cs * float(lot)
    q_usd, exact = _quote_to_usd(pair, price, quote_to_usd)
    if q_usd <= 0:
        return 0.0, False
    return v_quote * q_usd * float(usdmxn), exact


def notional_usd(pair, lot, price, base_to_usd=None, quote_to_usd=None):
    # Notional aproximado en USD para calculo de margen.
    base, quote = pair.split("/")
    units = float(lot) * contract()

    if base == "USD":
        return units

    if base_to_usd is not None:
        try:
            v = float(base_to_usd)
            if v > 0:
                return units * v
        except Exception:
            pass

    try:
        p = float(price)
    except Exception:
        p = 0.0

    q_usd, _ = _quote_to_usd(pair, price, quote_to_usd)
    if p > 0 and q_usd > 0:
        return units * p * q_usd

    # Fallback directo por divisa base.
    if base == "GBP":
        return units * _cfg_rate("gbpusd_fallback", 1.27)
    if base == "AUD":
        return units * _cfg_rate("audusd_fallback", 0.65)
    if base == "NZD":
        return units * _cfg_rate("nzdusd_fallback", 0.60)
    if base == "CAD":
        rate = _cfg_rate("usdcad_fallback", 1.38)
        return units / rate if rate > 0 else units
    if base == "CHF":
        rate = _cfg_rate("usdchf_fallback", 0.88)
        return units / rate if rate > 0 else units
    if base == "JPY":
        rate = _usdjpy_rate(pair, price)
        return units / rate if rate > 0 else units

    return units


def size_position(pair, price, sl_price, balance, usdmxn):
    a, r = CFG["account"], CFG["risk"]
    eff_pct = kelly_risk_pct(float(r["risk_per_trade_pct"]))
    risk_mxn = float(balance) * eff_pct / 100.0
    sl_pips = abs(to_pips(pair, float(price) - float(sl_price)))
    pv1, exact = pip_value_mxn(pair, 1.0, price, usdmxn)

    if sl_pips <= 0 or pv1 <= 0:
        return {"ok": False, "reason": "SL o valor de pip invalido"}

    step = float(a.get("lot_step", 0.01))
    min_lot = float(a.get("min_lot", 0.01))
    lot = math.floor((risk_mxn / (sl_pips * pv1)) / step) * step

    if lot < min_lot:
        min_risk = min_lot * sl_pips * pv1
        return {
            "ok": False,
            "reason": (
                "lote minimo " + str(min_lot) + " arriesga $"
                + format(min_risk, ".2f") + " MXN > presupuesto $"
                + format(risk_mxn, ".2f") + " (SL "
                + format(sl_pips, ".1f") + " pips). Descartada."
            )
        }

    lot = round(lot, 2)
    risk_real = lot * sl_pips * pv1
    margin = notional_usd(pair, lot, price) / float(a["leverage"]) * float(usdmxn)

    return {
        "ok": True,
        "lot": lot,
        "risk_mxn": risk_real,
        "margin_mxn": margin,
        "sl_pips": sl_pips,
        "pip_exact": exact
    }


def stopout_pips(pair, lot, price, equity, margin_mxn, usdmxn):
    a = CFG["account"]
    pv, _ = pip_value_mxn(pair, lot, price, usdmxn)
    so = float(a.get("stop_out_level_pct", 20.0)) / 100.0
    allowed = float(equity) - so * float(margin_mxn)
    if pv <= 0 or allowed <= 0:
        return 0.0
    return allowed / pv


def check_correlation(pair, open_pairs, frames_dict, window=50):
    import numpy as np
    import pandas as pd
    if not open_pairs or pair not in frames_dict:
        return False, 0.0, None
    df_new = frames_dict[pair][0] if isinstance(frames_dict[pair], tuple) else frames_dict[pair]
    if df_new is None or len(df_new) < window + 2:
        return False, 0.0, None

    a = df_new[["datetime", "close"]].copy()
    a["ret"] = a["close"].pct_change()

    max_corr, worst_pair = 0.0, None
    max_allowed = float(CFG.get("risk", {}).get("max_pair_correlation", 0.75))

    for op in open_pairs:
        if op == pair or op not in frames_dict:
            continue
        df_op = frames_dict[op][0] if isinstance(frames_dict[op], tuple) else frames_dict[op]
        if df_op is None or len(df_op) < window + 2:
            continue
        b = df_op[["datetime", "close"]].copy()
        b["ret"] = b["close"].pct_change()

        m = pd.merge(a[["datetime", "ret"]], b[["datetime", "ret"]],
                     on="datetime", suffixes=("_new", "_op")).dropna().tail(window)
        if len(m) < 20:
            continue
        c = abs(float(m["ret_new"].corr(m["ret_op"])))
        if np.isfinite(c) and c > max_corr:
            max_corr, worst_pair = c, op

    if max_corr > max_allowed:
        return True, max_corr, worst_pair
    return False, max_corr, worst_pair


def kelly_risk_pct(default_pct=1.0):
    from . import db
    closed = db.closed_trades(limit=60)
    if len(closed) < 50:
        return float(default_pct)
    pnls = [float(t.get("pnl_mxn") or 0.0) for t in closed]
    wins = [x for x in pnls if x > 0]
    losses = [-x for x in pnls if x < 0]
    if not wins or not losses:
        return float(default_pct)
    p = len(wins) / len(pnls)
    b = (sum(wins) / len(wins)) / (sum(losses) / len(losses))
    kelly = max(0.0, p - ((1.0 - p) / b))
    frac_kelly_pct = (kelly * 0.25) * 100.0
    return max(0.5, min(1.5, frac_kelly_pct))
