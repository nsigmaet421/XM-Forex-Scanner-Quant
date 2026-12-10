from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Escribir xm_forex/indicators.py (Kalman 1D + Ornstein-Uhlenbeck + EMA/RSI/ATR/ADX/ZScore)
ind_v7 = '''import numpy as np
import pandas as pd

def ema(s, n):
    return s.ewm(span=n, adjust=False).mean()

def rsi(close, n=14):
    d = close.diff()
    up = d.clip(lower=0.0)
    dn = (-d).clip(lower=0.0)
    ru = up.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rd = dn.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rs = ru / rd.replace(0.0, 1e-12)
    return 100 - 100 / (1 + rs)

def atr(df, n=14):
    pc = df["close"].shift()
    tr = pd.concat(
        [df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()],
        axis=1
    ).max(axis=1)
    return tr.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()

def adx(df, n=14):
    up = df["high"].diff()
    dn = -df["low"].diff()
    plus_dm = up.where((up > dn) & (up > 0), 0.0)
    minus_dm = dn.where((dn > up) & (dn > 0), 0.0)
    a = atr(df, n).replace(0.0, 1e-12)
    plus_di = 100.0 * (plus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean() / a)
    minus_di = 100.0 * (minus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean() / a)
    dx = (100.0 * (plus_di - minus_di).abs() / (plus_di + minus_di).replace(0.0, 1e-12))
    return dx.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()

def zscore(close, n=20):
    mean = close.rolling(n).mean()
    std = close.rolling(n).std(ddof=0).replace(0.0, 1e-12)
    return (close - mean) / std

def kalman_filter(close, q=1e-5, r=1e-3):
    y = close.to_numpy(dtype=float)
    n = len(y)
    pos = np.zeros(n, dtype=float)
    vel = np.zeros(n, dtype=float)
    if n == 0:
        return pd.Series(pos, index=close.index), pd.Series(vel, index=close.index)
    x = np.array([y[0], 0.0], dtype=float)
    P = np.eye(2, dtype=float)
    F = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=float)
    H = np.array([[1.0, 0.0]], dtype=float)
    Q = np.array([[q, 0.0], [0.0, q]], dtype=float)
    R = np.array([[r]], dtype=float)
    I = np.eye(2, dtype=float)
    for t in range(n):
        if np.isnan(y[t]):
            pos[t], vel[t] = x[0], x[1]
            continue
        x_pred = F @ x
        P_pred = F @ P @ F.T + Q
        err = y[t] - (H @ x_pred)[0]
        S = (H @ P_pred @ H.T + R)[0, 0]
        K = (P_pred @ H.T)[:, 0] / max(1e-12, S)
        x = x_pred + K * err
        P = (I - np.outer(K, H)) @ P_pred
        pos[t], vel[t] = x[0], x[1]
    return pd.Series(pos, index=close.index), pd.Series(vel, index=close.index)

def ou_halflife(close, window=60):
    y = np.log(close.replace(0.0, np.nan)).to_numpy(dtype=float)
    n = len(y)
    hl = np.full(n, 999.0, dtype=float)
    for i in range(window, n):
        seg = y[i - window:i]
        if np.isnan(seg).any():
            continue
        dy = np.diff(seg)
        ylag = seg[:-1] - np.mean(seg[:-1])
        denom = np.dot(ylag, ylag)
        if denom > 1e-12:
            lam = np.dot(ylag, dy) / denom
            if lam < -1e-4:
                hl[i] = min(999.0, max(1.0, -np.log(2.0) / lam))
    return pd.Series(hl, index=close.index)

def trend(df, fast=20, slow=50):
    if len(df) < slow + 12:
        return "INDEFINIDO"
    ef = ema(df["close"], fast)
    es = ema(df["close"], slow)
    _, kvel = kalman_filter(df["close"])
    slope = es.iloc[-1] - es.iloc[-10]
    if ef.iloc[-1] > es.iloc[-1] and slope > 0 and kvel.iloc[-1] > 0:
        return "ALCISTA"
    if ef.iloc[-1] < es.iloc[-1] and slope < 0 and kvel.iloc[-1] < 0:
        return "BAJISTA"
    return "LATERAL"
'''
(ROOT / "xm_forex" / "indicators.py").write_text(ind_v7, encoding="utf-8")

# 2. Escribir xm_forex/decide.py (Motor Dual con Kalman + Ornstein-Uhlenbeck)
decide_v7 = '''def decide(pair, feats, cfg):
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
    swing_lo = float(feats.get("swing_low", feats.get("swing_low_10", c)))
    swing_hi = float(feats.get("swing_high", feats.get("swing_high_10", c)))

    out.update(fast_label=fast_label, slow_label=slow_label, trend_fast=t_f, trend_slow=t_s,
               rsi=r, atr=a, adx=adx_val, zscore=z_val, kalman_vel=kvel, ou_hl=ou_hl)

    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out

    min_atr_r = float(s.get("min_atr_ratio", 0.65))
    max_atr_r = float(s.get("max_atr_ratio", 2.20))
    if atr_ratio < min_atr_r or atr_ratio > max_atr_r:
        out["blocks"].append("regimen volatilidad fuera de rango (ATR_ratio=" + format(atr_ratio, ".2f") + ")")
        return out

    min_adx = float(s.get("min_adx", 25.0))
    max_adx_range = float(s.get("max_adx_range", 22.0))
    z_entry = float(s.get("zscore_entry", 1.75))
    max_ou_hl = float(s.get("max_ou_halflife", 28.0))
    rr = float(s.get("tp_rr", 2.2))
    mult = float(s.get("sl_atr_multiplier", 2.2))

    if adx_val >= min_adx:
        direction = None
        if t_f == "ALCISTA" and t_s == "ALCISTA" and c > e200 and kvel > 0:
            direction = "BUY"
        elif t_f == "BAJISTA" and t_s == "BAJISTA" and c < e200 and kvel < 0:
            direction = "SELL"

        if direction is None:
            out["blocks"].append("tendencia, Kalman o EMA200 no alineados (" + str(t_f) + "/" + str(t_s) + ")")
            return out

        score = 40
        reasons = ["[Motor Kalman-Tendencia] " + direction + " ADX=" + format(adx_val, ".1f")]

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

    if adx_val <= max_adx_range and t_s != "INDEFINIDO":
        if ou_hl > max_ou_hl:
            out["blocks"].append("reversion OU lenta (HalfLife=" + format(ou_hl, ".1f") + " > " + format(max_ou_hl, ".0f") + ")")
            return out

        if z_val <= -z_entry and r <= 36.0 and t_s != "BAJISTA":
            sl = c - 1.8 * a
            d = c - sl
            tp1 = max(e20, c + 1.6 * d)
            tp2 = c + 2.2 * d
            real_rr = (tp1 - c) / d if d > 0 else 0.0
            if real_rr >= float(cfg["risk"].get("min_reward_risk", 1.5)):
                out.update(
                    direction="BUY", score=85, entry=c, sl=sl, tp1=tp1, tp2=tp2, rr=real_rr,
                    reasons=["[Motor OU-Rango] Z=" + format(z_val, ".2f") + " HL=" + format(ou_hl, ".1f") + "v"]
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
                    reasons=["[Motor OU-Rango] Z=" + format(z_val, ".2f") + " HL=" + format(ou_hl, ".1f") + "v"]
                )
                return out

    out["blocks"].append("zona transicion ADX=" + format(adx_val, ".1f") + " Z=" + format(z_val, ".2f"))
    return out
'''
(ROOT / "xm_forex" / "decide.py").write_text(decide_v7, encoding="utf-8")
print("OK PASO 1 v7.0: indicators.py (Kalman + OU) y decide.py instalados.")
