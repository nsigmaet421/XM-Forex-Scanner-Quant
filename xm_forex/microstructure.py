import numpy as np
import pandas as pd
from .settings import CFG, HISTORY_DIR

def load_spread(pair, interval):
    safe = str(pair).replace("/", "_")
    p = HISTORY_DIR / (safe + "_" + str(interval) + "_spread.csv")
    if not p.exists():
        return pd.DataFrame()
    df = pd.read_csv(p, parse_dates=["datetime"])
    df["datetime"] = pd.to_datetime(df["datetime"], utc=True, errors="coerce")
    return df

def build_spread_profile(pair, interval):
    sp = load_spread(pair, interval)
    if sp.empty or "spread_pips" not in sp.columns or sp["spread_pips"].notna().sum() < 20:
        cfg_sp = float(CFG.get("costs", {}).get("spread_pips_est", 0.8))
        return {"source": "config_fallback", "global_median": cfg_sp, "global_p95": cfg_sp * 2.0, "by_hour": {}}
    sp = sp.dropna(subset=["spread_pips"])
    sp = sp[sp["spread_pips"] > 0]
    sp["hour"] = sp["datetime"].dt.hour
    by_hour = sp.groupby("hour")["spread_pips"].median().to_dict()
    return {
        "source": "mt5_measured",
        "global_median": float(sp["spread_pips"].median()),
        "global_p95": float(np.percentile(sp["spread_pips"], 95)),
        "by_hour": {int(k): float(v) for k, v in by_hour.items()},
        "n_obs": int(len(sp))
    }

def spread_for_hour(profile, hour, rng=None, stress_mult=1.0):
    med = profile.get("global_median", 0.8)
    p95 = profile.get("global_p95", med * 2.0)
    if hour is not None and int(hour) in profile.get("by_hour", {}):
        med = profile["by_hour"][int(hour)]
    if hour is not None and 20 <= int(hour) < 23:
        med = max(med, p95)
    if rng is None:
        return float(med * stress_mult)
    val = rng.uniform(med, p95) if rng.random() < 0.10 else med
    return float(val * stress_mult)
