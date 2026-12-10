import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Actualizar config.json para Fase 2
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["strategy"]["ema_macro"] = 200
cfg["strategy"]["zscore_entry"] = 1.75
cfg["strategy"]["max_adx_range"] = 22.0
cfg["strategy"]["min_atr_ratio"] = 0.65
cfg["strategy"]["max_atr_ratio"] = 2.20
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

# 2. Actualizar decide.py con EMA 200 Macro + Regimen de Volatilidad ATR
decide_f2 = '''# Funcion UNICA de decision - Fase 2: Motor Dual + EMA200 Macro + Regimen ATR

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
    e200 = float(feats.get("ema200", c))
    r = float(feats.get("rsi", 50.0))
    a = float(feats.get("atr", 0.0))
    atr_ratio = float(feats.get("atr_ratio", 1.0))
    adx_val = float(feats.get("adx", 25.0))
    z_val = float(feats.get("zscore", 0.0))
    swing_lo = float(feats.get("swing_low", feats.get("swing_low_10", c)))
    swing_hi = float(feats.get("swing_high", feats.get("swing_high_10", c)))

    out.update(fast_label=fast_label, slow_label=slow_label, trend_fast=t_f, trend_slow=t_s, rsi=r, atr=a, adx=adx_val, zscore=z_val)

    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out

    # Filtro de Regimen de Volatilidad
    min_atr_r = float(s.get("min_atr_ratio", 0.65))
    max_atr_r = float(s.get("max_atr_ratio", 2.20))
    if atr_ratio < min_atr_r or atr_ratio > max_atr_r:
        out["blocks"].append("regimen volatilidad fuera de rango (ATR_ratio=" + format(atr_ratio, ".2f") + ")")
        return out

    min_adx = float(s.get("min_adx", 25.0))
    max_adx_range = float(s.get("max_adx_range", 22.0))
    z_entry = float(s.get("zscore_entry", 1.75))
    rr = float(s.get("tp_rr", 2.2))
    mult = float(s.get("sl_atr_multiplier", 2.2))

    # ==========================================================
    # MOTOR A: SEGUIMIENTO DE TENDENCIA + FILTRO MACRO EMA200
    # ==========================================================
    if adx_val >= min_adx:
        direction = None
        if t_f == "ALCISTA" and t_s == "ALCISTA" and c > e200:
            direction = "BUY"
        elif t_f == "BAJISTA" and t_s == "BAJISTA" and c < e200:
            direction = "SELL"

        if direction is None:
            out["blocks"].append("tendencia o EMA200 macro no alineadas (" + str(t_f) + "/" + str(t_s) + ")")
            return out

        score = 40
        reasons = ["[Motor Tendencia] " + direction + " sobre EMA200 (ADX " + format(adx_val, ".1f") + ")"]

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
    # MOTOR B: REVERSION A LA MEDIA EN RANGO (Z-Score)
    # ==========================================================
    if adx_val <= max_adx_range and t_s != "INDEFINIDO":
        if z_val <= -z_entry and r <= 36.0 and t_s != "BAJISTA":
            sl = c - 1.8 * a
            d = c - sl
            tp1 = max(e20, c + 1.6 * d)
            tp2 = c + 2.2 * d
            real_rr = (tp1 - c) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="BUY", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Motor Rango Z-Score] Sobreventa Z=" + format(z_val, ".2f") + " RSI=" + format(r, ".1f")]
                )
                return out

        if z_val >= z_entry and r >= 64.0 and t_s != "ALCISTA":
            sl = c + 1.8 * a
            d = sl - c
            tp1 = min(e20, c - 1.6 * d)
            tp2 = c - 2.2 * d
            real_rr = (c - tp1) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="SELL", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Motor Rango Z-Score] Sobrecompra Z=" + format(z_val, ".2f") + " RSI=" + format(r, ".1f")]
                )
                return out

    out["blocks"].append("zona transicion ADX=" + format(adx_val, ".1f") + " Z=" + format(z_val, ".2f"))
    return out
'''
(ROOT / "xm_forex" / "decide.py").write_text(decide_f2, encoding="utf-8")

# 3. Calcular ema200 y atr_ratio en strategy.py y backtest.py
p_str = ROOT / "xm_forex" / "strategy.py"
st = p_str.read_text(encoding="utf-8")
if '"ema200":' not in st:
    extra_feats = '''        "ema200": float(ind.ema(df_fast["close"], int(s.get("ema_macro", 200))).iloc[-1]),
        "atr_ratio": float(ind.atr(df_fast, int(s["atr_period"])).iloc[-1] / max(1e-12, ind.atr(df_fast, int(s["atr_period"])).rolling(50).mean().iloc[-1])),'''
    st = st.replace('"ema20": float(ind.ema(df_fast["close"], int(s["ema_fast"])).iloc[-1]),', '"ema20": float(ind.ema(df_fast["close"], int(s["ema_fast"])).iloc[-1]),\n' + extra_feats)
    p_str.write_text(st, encoding="utf-8")

p_bt = ROOT / "xm_forex" / "backtest.py"
bt = p_bt.read_text(encoding="utf-8")
if '"ema200":' not in bt:
    bt = bt.replace(
        'm["ema_slow"] = ind.ema(m["close"], slow)',
        'm["ema_slow"] = ind.ema(m["close"], slow)\n    m["ema200"] = ind.ema(m["close"], int(s.get("ema_macro", 200)))'
    )
    bt = bt.replace(
        'm["atr"] = ind.atr(m, atr_p)',
        'm["atr"] = ind.atr(m, atr_p)\n    m["atr_ratio"] = m["atr"] / m["atr"].rolling(50).mean().replace(0.0, 1e-12)'
    )
    bt = bt.replace(
        '"ema20": float(row["ema_fast"]),',
        '"ema20": float(row["ema_fast"]),\n            "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),\n            "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,'
    )
    bt = bt.replace(
        '"ema20": float(row["ema_fast"]),',
        '"ema20": float(row["ema_fast"]),\n                "ema200": float(row["ema200"]) if not pd.isna(row["ema200"]) else float(close),\n                "atr_ratio": float(row["atr_ratio"]) if not pd.isna(row["atr_ratio"]) else 1.0,'
    )
    p_bt.write_text(bt, encoding="utf-8")

print("FASE 2 INSTALADA: EMA200 Macro + Regimen Volatilidad ATR + Z-Score 1.75.")
