"""
Motor de Decision Cuantitativo v16.0 (Momentum Ockham - Ciencia Cuantitativa).
Validado por Ablacion, IC, Meseta de Parametros (8/9 PF>1.15) y Perturbacion de Ruido (?3 pips):
  - Senal Economica: Alineacion Macro 1D (EMA20 vs EMA60) + Impulso 4H (EMA20 vs EMA50)
  - Filtro de Regimen: Entropia de Permutacion < 0.97 + Escudo Anti-Gap Viernes (>= 16:00 UTC)
  - Gestion de Riesgo: Stop Estructural 2.2 * ATR(14) y Take Profit 2.5 * SL (RR = 2.50)
"""
import numpy as np
import pandas as pd
from xm_forex.settings import load_config

def decide(pair, feats, tf_entry="4h", tf_macro="1day", cfg=None):
    cfg = cfg or load_config()
    st_cfg = cfg.get("strategy", {})
    sl_mult = float(st_cfg.get("sl_atr_multiplier", 2.2))
    rr_target = float(st_cfg.get("rr_target", 2.5))

    close = float(feats.get("close", 0.0))
    atr = float(feats.get("atr", 0.0))
    ema20 = float(feats.get("ema20", close))
    ema50 = float(feats.get("ema50", close))
    macro_ema20 = float(feats.get("macro_ema20", close))
    macro_ema60 = float(feats.get("macro_ema60", feats.get("macro_ema50", close)))
    entropy = float(feats.get("perm_entropy", 0.90))
    dow = int(feats.get("dow_utc", 0))
    hour_utc = int(feats.get("hour_utc", 12))

    blocks = []
    reasons = []

    if close <= 0 or atr <= 0:
        blocks.append("Datos invalidos (close/atr <= 0)")
    if dow == 4 and hour_utc >= 16:
        blocks.append("Escudo Anti-Gap Viernes (>=16:00 UTC)")
    if entropy > 0.97:
        blocks.append(f"Desorden extremo (Entropia={entropy:.2f} > 0.97)")

    # Regla economica limpia (Navaja de Ockham)
    macro_bull = macro_ema20 > macro_ema60
    macro_bear = macro_ema20 < macro_ema60
    fast_bull = ema20 > ema50
    fast_bear = ema20 < ema50

    direction = "WAIT"
    if not blocks:
        if macro_bull and fast_bull:
            direction = "BUY"
            reasons.append("Momentum Ockham Alcista (Macro 1D EMA20>EMA60 + 4H EMA20>EMA50)")
        elif macro_bear and fast_bear:
            direction = "SELL"
            reasons.append("Momentum Ockham Bajista (Macro 1D EMA20<EMA60 + 4H EMA20<EMA50)")
        else:
            reasons.append("Sin alineacion Macro 1D + 4H")

    pip = 0.01 if "JPY" in pair else 0.0001
    sl_dist = max(atr * sl_mult, pip * 15.0)
    tp_dist = sl_dist * rr_target

    if direction == "BUY":
        sl = round(close - sl_dist, 3 if "JPY" in pair else 5)
        tp1 = round(close + tp_dist, 3 if "JPY" in pair else 5)
        tp2 = round(close + tp_dist * 1.4, 3 if "JPY" in pair else 5)
    elif direction == "SELL":
        sl = round(close + sl_dist, 3 if "JPY" in pair else 5)
        tp1 = round(close - tp_dist, 3 if "JPY" in pair else 5)
        tp2 = round(close - tp_dist * 1.4, 3 if "JPY" in pair else 5)
    else:
        sl = tp1 = tp2 = 0.0

    return {
        "direction": direction,
        "score": round(min(100.0, abs(ema20 - ema50) / max(1e-6, atr) * 50.0), 1) if direction != "WAIT" else 0.0,
        "regime": "MOMENTUM_OCKHAM",
        "entry": close,
        "sl": sl,
        "tp1": tp1,
        "tp2": tp2,
        "rr": rr_target,
        "reasons": reasons,
        "blocks": blocks,
    }
