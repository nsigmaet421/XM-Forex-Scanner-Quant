def decide(pair, feats, cfg):
    s = cfg["strategy"]
    out = {
        "pair": pair, "direction": "WAIT", "score": 0, "reasons": [], "blocks": [],
        "entry": None, "sl": None, "tp1": None, "tp2": None, "rr": None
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
    kvel = float(feats.get("kalman_vel", 0.0))
    ou_hl = float(feats.get("ou_hl", 15.0))
    h_val = float(feats.get("hurst", 0.50))
    ent_val = float(feats.get("entropy", 0.80))
    swing_lo = float(feats.get("swing_low", feats.get("swing_low_10", c)))
    swing_hi = float(feats.get("swing_high", feats.get("swing_high_10", c)))

    out.update(fast_label=fast_label, slow_label=slow_label, trend_fast=t_f, trend_slow=t_s,
               rsi=r, atr=a, adx=adx_val, zscore=z_val, kalman_vel=kvel, ou_hl=ou_hl,
               hurst=h_val, entropy=ent_val)

    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out

    if ent_val > float(s.get("max_entropy", 0.96)):
        out["blocks"].append("caos / alta entropia (" + format(ent_val, ".2f") + ")")
        return out

    min_atr_r = float(s.get("min_atr_ratio", 0.65))
    max_atr_r = float(s.get("max_atr_ratio", 2.20))
    if atr_ratio < min_atr_r or atr_ratio > max_atr_r:
        out["blocks"].append("volatilidad fuera de rango (" + format(atr_ratio, ".2f") + ")")
        return out

    dow_utc = int(feats.get("dow_utc", 0))
    hour_utc = int(feats.get("hour_utc", 12))
    if dow_utc == 4 and hour_utc >= 16:
        out["blocks"].append("Escudo Anti-Gap Viernes (>=16:00 UTC)")
        return out

    min_adx = float(s.get("min_adx_trend", 22.0))
    if adx_val < min_adx:
        out["blocks"].append("sin fuerza direccional (ADX=" + format(adx_val, ".1f") + " < " + format(min_adx, ".1f") + ")")
        return out

    # Senal Cientifica Momentum Ockham v16.1 (Macro 1D + Momentum 4H, sin Kalman ni Hurst ruidosos)
    sl_mult = float(s.get("sl_atr_multiplier", 2.2))
    rr_target = float(s.get("rr_target", 2.5))
    pip = 0.01 if "JPY" in pair else 0.0001
    sl_dist = max(a * sl_mult, pip * 15.0)
    tp_dist = sl_dist * rr_target
    dec = 3 if "JPY" in pair else 5

    if t_s == "ALCISTA" and t_f == "ALCISTA":
        out["direction"] = "BUY"
        out["regime"] = "MOMENTUM_OCKHAM"
        out["score"] = round(min(100.0, adx_val * 2.0), 1)
        out["sl"] = round(c - sl_dist, dec)
        out["tp1"] = round(c + tp_dist, dec)
        out["tp2"] = round(c + tp_dist * 1.4, dec)
        out["rr"] = rr_target
        out["reasons"].append("Momentum Ockham Alcista (Macro 1D + 4H + ADX>=" + format(min_adx, ".0f") + ")")
    elif t_s == "BAJISTA" and t_f == "BAJISTA":
        out["direction"] = "SELL"
        out["regime"] = "MOMENTUM_OCKHAM"
        out["score"] = round(min(100.0, adx_val * 2.0), 1)
        out["sl"] = round(c + sl_dist, dec)
        out["tp1"] = round(c - tp_dist, dec)
        out["tp2"] = round(c - tp_dist * 1.4, dec)
        out["rr"] = rr_target
        out["reasons"].append("Momentum Ockham Bajista (Macro 1D + 4H + ADX>=" + format(min_adx, ".0f") + ")")
    else:
        out["reasons"].append("Sin alineacion Macro 1D + 4H")

    return out
