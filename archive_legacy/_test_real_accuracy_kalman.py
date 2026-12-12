import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.indicators import kalman_filter

if not mt5.initialize():
    raise SystemExit("Abre XM MT5.")

sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
spread_standard = float(info.spread) * float(info.point)
spread_zero = 0.2 * 0.01
ret = df["close"].astype(float).diff().fillna(0.0)
sd = float(ret.iloc[1:].std())

df["sd_5m"] = ret.rolling(5).std().fillna(sd)
df["sd_15m"] = ret.rolling(15).std().fillna(sd)
df["sd_60m"] = ret.rolling(60).std().fillna(sd)
df["mom_3m"] = df["close"].diff(3).fillna(0.0)
df["mom_10m"] = df["close"].diff(10).fillna(0.0)
df["hl_range"] = (df["high"] - df["low"]) / df["close"]
df["vol_ratio"] = df["tick_volume"].astype(float) / df["tick_volume"].astype(float).rolling(60).mean().shift(1).fillna(1.0)
df["hour"] = df["datetime"].dt.hour
_, df["kalman_vel"] = kalman_filter(df["close"])
fcols = ["sd_5m", "sd_15m", "sd_60m", "mom_3m", "mom_10m", "hl_range", "vol_ratio", "hour", "kalman_vel"]
sub = df.dropna(subset=fcols).reset_index(drop=True)

print("Spread Standard: " + format(spread_standard, ".5f") + " | Zero: " + format(spread_zero, ".5f"))
print("Direccion del modelo: sign(kalman_vel) — NO mom_3m")
print("")

def wf_p_tp_kalman(sub, fcols, horizon, spread_price, tp_mult, sl_mult, n_folds=5):
    n = len(sub)
    fold_size = n // (n_folds + 1)
    cl = sub["close"].to_numpy(float)
    op = sub["open"].to_numpy(float)
    hi = sub["high"].to_numpy(float)
    lo = sub["low"].to_numpy(float)
    X = sub[fcols].to_numpy(float)
    direction = np.sign(sub["kalman_vel"].to_numpy(float))
    direction[direction == 0] = 1.0
    y = np.zeros(n, dtype=int)
    sigma_h = sd * np.sqrt(horizon)
    for i in range(n - horizon - 1):
        ep = op[i + 1]
        d = direction[i]
        tp_px = ep + d * (tp_mult * sigma_h)
        sl_px = ep - d * (sl_mult * sigma_h)
        hit_tp = False
        for j in range(i + 1, i + 1 + horizon):
            if d > 0:
                if hi[j] >= tp_px + spread_price: hit_tp = True; break
                if lo[j] <= sl_px + spread_price: break
            else:
                if lo[j] <= tp_px - spread_price: hit_tp = True; break
                if hi[j] >= sl_px - spread_price: break
        y[i] = 1 if hit_tp else 0
    results = []
    for k in range(1, n_folds + 1):
        cut = k * fold_size
        train_end = cut - horizon
        test_start = cut + horizon
        test_end = min(cut + fold_size, n - horizon - 1)
        if train_end < 500 or test_end <= test_start: continue
        if len(np.unique(y[:train_end])) < 2: continue
        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=500))
        clf.fit(X[:train_end], y[:train_end])
        p_test = clf.predict_proba(X[test_start:test_end])[:, 1]
        y_test = y[test_start:test_end]
        th = np.percentile(p_test, 85)
        mask = p_test >= th
        if mask.sum() < 20: continue
        p_tp = float(y_test[mask].mean())
        results.append({"fold": k, "p_tp": p_tp, "n": int(mask.sum())})
    return results

for spread_name, sp in [("Standard 1.2p", spread_standard), ("Zero 0.2p", spread_zero)]:
    print("=== " + spread_name + " | payoff (1.5, 1.0) | h=120m | dir=Kalman ===")
    res = wf_p_tp_kalman(sub, fcols, 120, sp, 1.5, 1.0)
    pts = []
    for r in res:
        print("  fold=" + str(r["fold"]) + " n=" + str(r["n"]) + " P(TP)=" + format(r["p_tp"], ".3f"))
        pts.append(r["p_tp"])
    if pts:
        print("  Pooled P(TP)=" + format(np.mean(pts), ".3f"))
    print("")
