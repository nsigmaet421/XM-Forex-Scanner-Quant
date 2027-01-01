import json, urllib.request
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd

cache_dir = Path("quant_lab/data_cache")
fuentes_yahoo = {
    "US500Cash": "%5EGSPC", "US100Cash": "%5EIXIC", "US30Cash": "%5EDJI",
    "GER40Cash": "%5EGDAXI", "JP225Cash": "%5EN225", "UK100Cash": "%5EFTSE",
    "GOLD": "GC%3DF", "SILVER": "SI%3DF", "OILCash": "CL%3DF",
}
fuentes_fred = {"US30Cash": "DJIA", "GOLD": "GOLDAMGBD228NLBM", "OILCash": "DCOILWTICO"}

for sym in sorted(set(list(fuentes_yahoo.keys()) + list(fuentes_fred.keys()))):
    p_xm = cache_dir / f"{sym}_D1.csv"
    if not p_xm.exists(): continue
    df_xm = pd.read_csv(p_xm)
    t_min = int(df_xm["time"].min())
    yr_0 = datetime.fromtimestamp(t_min, tz=timezone.utc).year
    partes = [df_xm]

    if sym in fuentes_yahoo:
        try:
            url_y = f"https://yahoo.com{fuentes_yahoo[sym]}?period1=-1356998400&period2=1798761600&interval=1d"
            req = urllib.request.Request(url_y, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                d = json.loads(r.read().decode("utf-8"))["chart"]["result"][0]
            q = d["indicators"]["quote"][0]
            df_y = pd.DataFrame({"time": d["timestamp"], "open": q["open"], "high": q["high"], "low": q["low"], "close": q["close"], "tick_volume": 1000, "spread": 0, "real_volume": 0}).dropna(subset=["close"])
            for c in ("open", "high", "low"): df_y[c] = df_y[c].fillna(df_y["close"])
            df_y["time"] = (pd.to_datetime(df_y["time"], unit="s", utc=True).dt.normalize().astype("int64") // 10**9)
            df_y = df_y[df_y["time"] < t_min].drop_duplicates("time")
            if len(df_y) > 0:
                partes.insert(0, df_y)
                t_min = int(df_y["time"].min())
        except Exception:
            pass

    if sym in fuentes_fred:
        try:
            df_f = pd.read_csv(f"https://stlouisfed.org{fuentes_fred[sym]}")
            df_f.columns = ["DATE", "VAL"]
            df_f = df_f[df_f["VAL"] != "."].copy()
            cl = df_f["VAL"].astype(float).values
            ts = (pd.to_datetime(df_f["DATE"], utc=True).astype("int64") // 10**9).values
            r_est = pd.Series(cl).pct_change().abs().rolling(10).mean().fillna(0.008).values
            op = np.r_[cl[0], cl[:-1]]
            df_f2 = pd.DataFrame({"time": ts, "open": op, "high": np.maximum(op, cl)*(1+0.5*r_est), "low": np.minimum(op, cl)*(1-0.5*r_est), "close": cl, "tick_volume": 1000, "spread": 0, "real_volume": 0})
            df_f2 = df_f2[df_f2["time"] < t_min].drop_duplicates("time")
            if len(df_f2) > 0:
                partes.insert(0, df_f2)
        except Exception:
            pass

    df_out = pd.concat(partes, ignore_index=True).drop_duplicates("time").sort_values("time").reset_index(drop=True)
    df_out.to_csv(p_xm, index=False)
    yr_1 = datetime.fromtimestamp(int(df_out["time"].min()), tz=timezone.utc).year
    print(f"  [SECULAR OK] {sym:<12} | {yr_0} -> {yr_1} ({len(df_out):6,d} velas diarias D1)")
