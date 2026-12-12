import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Actualizar config.json con parametros del Motor Dual y Trailing Stop ATR
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["market"]["pairs"] = ["USD/JPY", "AUD/USD", "EUR/JPY", "USD/CAD"]
cfg["risk"]["max_open_positions"] = 3
cfg["risk"]["max_simultaneous_same_currency"] = 2
cfg["risk"]["trailing_atr_mult"] = 2.0
cfg["strategy"]["bb_period"] = 20
cfg["strategy"]["zscore_entry"] = 2.0
cfg["strategy"]["max_adx_range"] = 20.0
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

# 2. Agregar Z-Score (Desviacion Estandar) a xm_forex/indicators.py
p_ind = ROOT / "xm_forex" / "indicators.py"
ind_code = p_ind.read_text(encoding="utf-8")
if "def zscore(" not in ind_code:
    ind_code += '''

def zscore(close, n=20):
    mean = close.rolling(n).mean()
    std = close.rolling(n).std(ddof=0).replace(0.0, 1e-12)
    return (close - mean) / std
'''
    p_ind.write_text(ind_code, encoding="utf-8")

# 3. Actualizar xm_forex/decide.py con Motor Dual (Tendencia + Z-Score Lateral)
decide_code = '''# Funcion UNICA de decision - Fase 1: Motor Dual (Tendencia + Reversion a la Media Z-Score)

def decide(pair, feats, cfg):
    s = cfg["strategy"]
    out = {
        "pair": pair,
        "direction": "WAIT",
        "score": 0,
        "reasons": [],
        "blocks": [],
        "entry": None,
        "sl": None,
        "tp1": None,
        "tp2": None,
        "rr": None
    }

    fast_label = feats.get("fast_label", "fast")
    slow_label = feats.get("slow_label", "slow")
    t_f = feats.get("trend_fast", feats.get("trend1h", "INDEFINIDO"))
    t_s = feats.get("trend_slow", feats.get("trend4h", "INDEFINIDO"))

    c = float(feats.get("close", 0.0))
    e20 = float(feats.get("ema20", 0.0))
    r = float(feats.get("rsi", 50.0))
    a = float(feats.get("atr", 0.0))
    adx_val = float(feats.get("adx", 25.0))
    z_val = float(feats.get("zscore", 0.0))
    swing_lo = float(feats.get("swing_low", feats.get("swing_low_10", c)))
    swing_hi = float(feats.get("swing_high", feats.get("swing_high_10", c)))

    out.update(fast_label=fast_label, slow_label=slow_label, trend_fast=t_f, trend_slow=t_s, rsi=r, atr=a, adx=adx_val, zscore=z_val)

    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out

    min_adx = float(s.get("min_adx", 25.0))
    max_adx_range = float(s.get("max_adx_range", 20.0))
    z_entry = float(s.get("zscore_entry", 2.0))
    rr = float(s.get("tp_rr", 2.2))
    mult = float(s.get("sl_atr_multiplier", 2.2))

    # ==========================================================
    # MOTOR A: SEGUIMIENTO DE TENDENCIA (ADX >= min_adx)
    # ==========================================================
    if adx_val >= min_adx:
        direction = None
        if t_f == "ALCISTA" and t_s == "ALCISTA":
            direction = "BUY"
        elif t_f == "BAJISTA" and t_s == "BAJISTA":
            direction = "SELL"

        if direction is None:
            out["blocks"].append("tendencias no alineadas en ADX alto (" + str(t_f) + "/" + str(t_s) + ")")
            return out

        score = 40
        reasons = ["[Motor Tendencia] " + direction + " " + str(fast_label) + "/" + str(slow_label) + " (ADX " + format(adx_val, ".1f") + ")"]

        if 35 <= r <= 65:
            score += 20
            reasons.append("RSI " + format(r, ".1f") + " neutral")
        else:
            out["blocks"].append("RSI " + format(r, ".1f") + " fuera de 35-65")

        dist = (c - e20) / a if direction == "BUY" else (e20 - c) / a
        if -0.5 <= dist <= 1.5:
            score += 20
            reasons.append("Retroceso a EMA20 (" + format(dist, ".2f") + " ATR)")
        else:
            out["blocks"].append("lejos de EMA20 (" + format(dist, ".2f") + " ATR)")

        if rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
            score += 20
            reasons.append("RR " + format(rr, ".1f") + ":1")

        if direction == "BUY":
            sl = min(c - mult * a, swing_lo - 0.25 * a)
            d = c - sl
            tp1 = c + rr * d
            tp2 = c + 1.5 * rr * d
        else:
            sl = max(c + mult * a, swing_hi + 0.25 * a)
            d = sl - c
            tp1 = c - rr * d
            tp2 = c - 1.5 * rr * d

        out.update(entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=rr, score=score, reasons=reasons)
        if score >= int(s.get("score_threshold", 70)) and not out["blocks"]:
            out["direction"] = direction
        return out

    # ==========================================================
    # MOTOR B: REVERSION A LA MEDIA EN RANGO (ADX <= max_adx_range)
    # ==========================================================
    if adx_val <= max_adx_range and t_s != "INDEFINIDO":
        # Solo opera reversion a favor o neutral respecto a la tendencia lenta
        if z_val <= -z_entry and r <= 35.0 and t_s != "BAJISTA":
            sl = c - 1.8 * a
            d = c - sl
            tp1 = max(e20, c + 1.6 * d)
            tp2 = c + 2.2 * d
            real_rr = (tp1 - c) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="BUY", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Motor Rango Z-Score] Sobreventa Z=" + format(z_val, ".2f") + " RSI=" + format(r, ".1f") + " ADX=" + format(adx_val, ".1f")]
                )
                return out

        if z_val >= z_entry and r >= 65.0 and t_s != "ALCISTA":
            sl = c + 1.8 * a
            d = sl - c
            tp1 = min(e20, c - 1.6 * d)
            tp2 = c - 2.2 * d
            real_rr = (c - tp1) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="SELL", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Motor Rango Z-Score] Sobrecompra Z=" + format(z_val, ".2f") + " RSI=" + format(r, ".1f") + " ADX=" + format(adx_val, ".1f")]
                )
                return out

    out["blocks"].append("zona transicion ADX=" + format(adx_val, ".1f") + " Z=" + format(z_val, ".2f"))
    return out
'''
(ROOT / "xm_forex" / "decide.py").write_text(decide_code, encoding="utf-8")

# 4. Pasar zscore en strategy.py y backtest.py + Trailing Stop ATR en backtest.py
p_str = ROOT / "xm_forex" / "strategy.py"
st = p_str.read_text(encoding="utf-8")
if '"zscore":' not in st:
    st = st.replace(
        '"adx": float(ind.adx(df_fast, int(s.get("adx_period", 14))).iloc[-1]),',
        '"adx": float(ind.adx(df_fast, int(s.get("adx_period", 14))).iloc[-1]),\n        "zscore": float(ind.zscore(df_fast["close"], int(s.get("bb_period", 20))).iloc[-1]),'
    )
    p_str.write_text(st, encoding="utf-8")

p_bt = ROOT / "xm_forex" / "backtest.py"
bt = p_bt.read_text(encoding="utf-8")
if '"zscore":' not in bt:
    bt = bt.replace(
        'm["adx"] = ind.adx(m, int(s.get("adx_period", 14)))',
        'm["adx"] = ind.adx(m, int(s.get("adx_period", 14)))\n    m["zscore"] = ind.zscore(m["close"], int(s.get("bb_period", 20)))'
    )
    bt = bt.replace(
        '"adx": float(row["adx"]) if not pd.isna(row["adx"]) else 25.0,',
        '"adx": float(row["adx"]) if not pd.isna(row["adx"]) else 25.0,\n            "zscore": float(row["zscore"]) if not pd.isna(row["zscore"]) else 0.0,'
    )
    bt = bt.replace(
        '"adx": float(row["adx"]) if not pd.isna(row["adx"]) else 25.0,',
        '"adx": float(row["adx"]) if not pd.isna(row["adx"]) else 25.0,\n                "zscore": float(row["zscore"]) if not pd.isna(row["zscore"]) else 0.0,'
    )

if "trailing_atr_mult" not in bt:
    old_be = '''    be_rr = float(rk.get("breakeven_trigger_rr", 1.0))

    def bar_exit(pos, bar, allow_time=False):
        # SL primero: si SL y TP caen en la misma vela, se asume SL.
        hi = float(bar["high"])
        lo = float(bar["low"])
        init_risk = pos.setdefault("init_risk", abs(pos["entry"] - pos["sl"]))
        if be_rr > 0 and init_risk > 0:
            if pos["direction"] == "BUY" and hi >= pos["entry"] + be_rr * init_risk:
                pos["sl"] = max(pos["sl"], pos["entry"])
            elif pos["direction"] == "SELL" and lo <= pos["entry"] - be_rr * init_risk:
                pos["sl"] = min(pos["sl"], pos["entry"])'''

    new_be = '''    be_rr = float(rk.get("breakeven_trigger_rr", 1.5))
    trail_mult = float(rk.get("trailing_atr_mult", 2.0))

    def bar_exit(pos, bar, allow_time=False):
        hi = float(bar["high"])
        lo = float(bar["low"])
        bar_atr = float(bar["atr"]) if "atr" in bar and not pd.isna(bar["atr"]) else 0.0
        init_risk = pos.setdefault("init_risk", abs(pos["entry"] - pos["sl"]))
        if be_rr > 0 and init_risk > 0:
            if pos["direction"] == "BUY" and hi >= pos["entry"] + be_rr * init_risk:
                pos["sl"] = max(pos["sl"], pos["entry"])
                if trail_mult > 0 and bar_atr > 0:
                    pos["sl"] = max(pos["sl"], hi - trail_mult * bar_atr)
            elif pos["direction"] == "SELL" and lo <= pos["entry"] - be_rr * init_risk:
                pos["sl"] = min(pos["sl"], pos["entry"])
                if trail_mult > 0 and bar_atr > 0:
                    pos["sl"] = min(pos["sl"], lo + trail_mult * bar_atr)'''
    bt = bt.replace(old_be, new_be)
    p_bt.write_text(bt, encoding="utf-8")

print("FASE 1 INSTALADA: Motor Dual (Tendencia + Z-Score) + Trailing Stop ATR.")
