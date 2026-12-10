import pandas as pd
# Capa de analisis en vivo. Construye feats y llama a decide().
# Lee tf_fast y tf_slow dinamicamente desde CFG["market"].
from . import indicators as ind
from .decide import decide
from .settings import CFG


def build_feats_fast(df_fast, cfg, fast_label=None):
    s = cfg["strategy"]
    n = int(s.get("swing_lookback", 20))
    adx_p = int(s.get("adx_period", 14))
    fast_label = fast_label or cfg["market"].get("tf_fast", "4h")
    adx_series = ind.adx(df_fast, adx_p)
    adx_val = float(adx_series.iloc[-1]) if len(adx_series) > 0 else 0.0
    return {
        "fast_label": fast_label,
        "trend_fast": ind.trend(df_fast, int(s["ema_fast"]), int(s["ema_slow"])),
        "open": float(df_fast["open"].iloc[-1]),
        "close": float(df_fast["close"].iloc[-1]),
        "ema20": float(ind.ema(df_fast["close"], int(s["ema_fast"])).iloc[-1]),
        "ema200": float(ind.ema(df_fast["close"], int(s.get("ema_macro", 200))).iloc[-1]),
        "atr_ratio": float(ind.atr(df_fast, int(s["atr_period"])).iloc[-1] / max(1e-12, ind.atr(df_fast, int(s["atr_period"])).rolling(50).mean().iloc[-1])),
        "rsi": float(ind.rsi(df_fast["close"], int(s["rsi_period"])).iloc[-1]),
        "zscore": float(ind.zscore(df_fast["close"], int(s.get("bb_period", 20))).iloc[-1]),
        "kalman_vel": float(ind.kalman_filter(df_fast["close"])[1].iloc[-1]),
        "ou_hl": float(ind.ou_halflife(df_fast["close"]).iloc[-1]),
        "hurst": float(ind.hurst_exponent(df_fast["close"]).iloc[-1]),
        "entropy": float(ind.perm_entropy(df_fast["close"]).iloc[-1]),
        "atr": float(ind.atr(df_fast, int(s["atr_period"])).iloc[-1]),
        "adx": adx_val,
        "adx_fast": adx_val,
        "swing_low": float(df_fast["low"].tail(n).min()),
        "swing_high": float(df_fast["high"].tail(n).max()),
    }


def analyze(pair, df_fast, df_slow, fast_label=None, slow_label=None):
    cfg = CFG
    fast_label = fast_label or cfg["market"].get("tf_fast", "4h")
    slow_label = slow_label or cfg["market"].get("tf_slow", "1day")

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
        "rr": None,
        "fast_label": fast_label,
        "slow_label": slow_label
    }

    if len(df_fast) < 60 or len(df_slow) < 60:
        out["blocks"].append("datos insuficientes")
        return out

    feats = build_feats_fast(df_fast, cfg, fast_label)
    feats["slow_label"] = slow_label
    feats["trend_slow"] = ind.trend(
        df_slow,
        int(cfg["strategy"]["ema_fast"]),
        int(cfg["strategy"]["ema_slow"])
    )
    # Escudo Anti-Gap de Fin de Semana (Viernes >= 16:00 UTC)
    cut_hr = int(cfg.get("risk", {}).get("friday_cutoff_utc", 16))
    last_dt = pd.to_datetime(df_fast["datetime"].iloc[-1], utc=True)
    out = decide(pair, feats, cfg)
    if last_dt.dayofweek == 4 and last_dt.hour >= cut_hr and out["direction"] in ("BUY", "SELL"):
        out["blocks"].append(f"Escudo Anti-Gap Viernes (>={cut_hr}:00 UTC)")
    out["feats"] = feats
    return out
