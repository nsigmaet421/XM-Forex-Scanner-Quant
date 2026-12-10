import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Actualizar decide.py con Motor C (Liquidity Sweep) + Escudo Numeros Redondos
decide_v9 = '''def _avoid_round_sl(sl, direction, atr_val, price):
    if atr_val <= 0 or price <= 0:
        return sl
    step = 0.50 if price >= 20.0 else 0.0050
    nearest_round = round(sl / step) * step
    if abs(sl - nearest_round) < 0.35 * atr_val:
        if direction == "BUY":
            sl = nearest_round - 0.45 * atr_val
        else:
            sl = nearest_round + 0.45 * atr_val
    return sl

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
    sweep = float(feats.get("liq_sweep", 0.0))
    swing_lo = float(feats.get("swing_low", feats.get("swing_low_10", c)))
    swing_hi = float(feats.get("swing_high", feats.get("swing_high_10", c)))

    out.update(fast_label=fast_label, slow_label=slow_label, trend_fast=t_f, trend_slow=t_s,
               rsi=r, atr=a, adx=adx_val, zscore=z_val, kalman_vel=kvel, ou_hl=ou_hl,
               hurst=h_val, entropy=ent_val, liq_sweep=sweep)

    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out

    # Escudo Teoria del Caos (excepto cuando hay barrido de liquidez institucional claro)
    if sweep == 0.0:
        if 0.47 <= h_val <= 0.53:
            out["blocks"].append("ruido fractal aleatorio (H=" + format(h_val, ".2f") + ")")
            return out
        if ent_val > float(s.get("max_entropy", 0.96)):
            out["blocks"].append("caos / alta entropia (" + format(ent_val, ".2f") + ")")
            return out

    min_atr_r = float(s.get("min_atr_ratio", 0.65))
    max_atr_r = float(s.get("max_atr_ratio", 2.20))
    if atr_ratio < min_atr_r or atr_ratio > max_atr_r:
        out["blocks"].append("regimen volatilidad fuera de rango (ATR_ratio=" + format(atr_ratio, ".2f") + ")")
        return out

    rr = float(s.get("tp_rr", 2.15))
    mult = float(s.get("sl_atr_multiplier", 2.2))

    # ==========================================================================
    # MOTOR C (PRIORITARIO): BARRIDO DE LIQUIDEZ INSTITUCIONAL (ANTI-STOP-HUNT)
    # ==========================================================================
    if sweep == 1.0 and t_s != "BAJISTA" and r <= 55.0:
        sl = _avoid_round_sl(min(c - 1.9 * a, swing_lo - 0.35 * a), "BUY", a, c)
        d = c - sl
        tp1 = c + rr * d
        tp2 = c + 1.5 * rr * d
        out.update(
            direction="BUY", score=92, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=rr,
            reasons=["[Anti-Stop-Hunt] Barrida liquidez alcista detectada (H=" + format(h_val, ".2f") + ")"]
        )
        return out

    if sweep == -1.0 and t_s != "ALCISTA" and r >= 45.0:
        sl = _avoid_round_sl(max(c + 1.9 * a, swing_hi + 0.35 * a), "SELL", a, c)
        d = sl - c
        tp1 = c - rr * d
        tp2 = c - 1.5 * rr * d
        out.update(
            direction="SELL", score=92, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=rr,
            reasons=["[Anti-Stop-Hunt] Barrida liquidez bajista detectada (H=" + format(h_val, ".2f") + ")"]
        )
        return out

    min_adx = 22.0 if h_val >= 0.55 else float(s.get("min_adx", 25.0))
    max_adx_range = float(s.get("max_adx_range", 23.0))
    z_entry = 1.65 if h_val <= 0.45 else float(s.get("zscore_entry", 1.75))
    max_ou_hl = float(s.get("max_ou_halflife", 60.0))

    # ==========================================================================
    # MOTOR A: TENDENCIA PERSISTENTE (H > 0.53 + Kalman + EMA200)
    # ==========================================================================
    if adx_val >= min_adx and h_val > 0.53:
        direction = None
        if t_f == "ALCISTA" and t_s == "ALCISTA" and c > e200 and kvel > 0:
            direction = "BUY"
        elif t_f == "BAJISTA" and t_s == "BAJISTA" and c < e200 and kvel < 0:
            direction = "SELL"

        if direction is None:
            out["blocks"].append("tendencia, Kalman o EMA200 no alineados (" + str(t_f) + "/" + str(t_s) + ")")
            return out

        score = 40
        reasons = ["[Tendencia Fractal] " + direction + " H=" + format(h_val, ".2f") + " ADX=" + format(adx_val, ".1f")]

        if 35 <= r <= 65:
            score += 20
            reasons.append("RSI " + format(r, ".1f") + " neutral")
        else:
            out["blocks"].append("RSI " + format(r, ".1f") + " fuera de 35-65")

        dist = (c - e20) / a if direction == "BUY" else (e20 - c) / a
        if -0.5 <= dist <= 1.5:
            score += 20
            reasons.append("Retroceso EMA20 (" + format(dist, ".2f") + " ATR)")
        else:
            out["blocks"].append("lejos de EMA20 (" + format(dist, ".2f") + " ATR)")

        if rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
            score += 20
            reasons.append("RR " + format(rr, ".1f") + ":1")

        if direction == "BUY":
            sl = _avoid_round_sl(min(c - mult * a, swing_lo - 0.25 * a), "BUY", a, c)
            d = c - sl
            tp1 = c + rr * d
            tp2 = c + 1.5 * rr * d
        else:
            sl = _avoid_round_sl(max(c + mult * a, swing_hi + 0.25 * a), "SELL", a, c)
            d = sl - c
            tp1 = c - rr * d
            tp2 = c - 1.5 * rr * d

        out.update(entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=rr, score=score, reasons=reasons)
        if score >= int(s.get("score_threshold", 70)) and not out["blocks"]:
            out["direction"] = direction
        return out

    # ==========================================================================
    # MOTOR B: REVERSION ANTIPERSISTENTE (H < 0.47 + Ornstein-Uhlenbeck + Z-Score)
    # ==========================================================================
    if adx_val <= max_adx_range and h_val < 0.47 and t_s != "INDEFINIDO":
        if ou_hl > max_ou_hl:
            out["blocks"].append("reversion OU lenta (HalfLife=" + format(ou_hl, ".1f") + ")")
            return out

        if z_val <= -z_entry and r <= 37.0 and t_s != "BAJISTA":
            sl = _avoid_round_sl(c - 1.8 * a, "BUY", a, c)
            d = c - sl
            tp1 = max(e20, c + 1.6 * d)
            tp2 = c + 2.2 * d
            real_rr = (tp1 - c) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="BUY", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Reversion Fractal] H=" + format(h_val, ".2f") + " Z=" + format(z_val, ".2f")]
                )
                return out

        if z_val >= z_entry and r >= 63.0 and t_s != "ALCISTA":
            sl = _avoid_round_sl(c + 1.8 * a, "SELL", a, c)
            d = sl - c
            tp1 = min(e20, c - 1.6 * d)
            tp2 = c - 2.2 * d
            real_rr = (c - tp1) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="SELL", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Reversion Fractal] H=" + format(h_val, ".2f") + " Z=" + format(z_val, ".2f")]
                )
                return out

    out["blocks"].append("espera regimen H=" + format(h_val, ".2f") + " ADX=" + format(adx_val, ".1f") + " Z=" + format(z_val, ".2f"))
    return out
'''
(ROOT / "xm_forex" / "decide.py").write_text(decide_v9, encoding="utf-8")

# 2. Conectar liq_sweep en strategy.py y backtest.py
p_str = ROOT / "xm_forex" / "strategy.py"
st = p_str.read_text(encoding="utf-8")
if '"liq_sweep":' not in st:
    st = st.replace(
        '"entropy": float(ind.perm_entropy(df_fast["close"]).iloc[-1]),',
        '"entropy": float(ind.perm_entropy(df_fast["close"]).iloc[-1]),\n        "liq_sweep": float(ind.liquidity_sweep(df_fast, int(s.get("swing_lookback", 20))).iloc[-1]),'
    )
    p_str.write_text(st, encoding="utf-8")

p_bt = ROOT / "xm_forex" / "backtest.py"
bt = p_bt.read_text(encoding="utf-8")
if '"liq_sweep":' not in bt:
    bt = bt.replace(
        'm["entropy"] = ind.perm_entropy(m["close"])',
        'm["entropy"] = ind.perm_entropy(m["close"])\n    m["liq_sweep"] = ind.liquidity_sweep(m, int(s.get("swing_lookback", 20)))'
    )
    bt = bt.replace(
        '"entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,',
        '"entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,\n                "liq_sweep": float(row["liq_sweep"]) if not pd.isna(row["liq_sweep"]) else 0.0,'
    )
    p_bt.write_text(bt, encoding="utf-8")

# 3. Asegurar pares ganadores en config.json
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["market"]["pairs"] = ["USD/JPY", "AUD/USD", "EUR/JPY"]
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

print("[BLOQUE 2 v9.0 OK] Escudo Anti-Stop-Hunt + Barrido de Liquidez instalados.")
