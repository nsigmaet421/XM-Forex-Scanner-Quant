import MetaTrader5 as mt5
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

if not mt5.initialize():
    raise SystemExit("Abre XM MT5.")

sym = "USDJPY#"
mt5.symbol_select(sym, True)
info = mt5.symbol_info(sym)
rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 1, 60000)
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
spread_price = float(info.spread) * float(info.point)
ret = df["close"].astype(float).diff().fillna(0.0)
sd = float(ret.iloc[1:].std())

print("Spread: " + format(spread_price, ".5f") + " | sd_1m (price): " + format(sd, ".5f"))
print("")

df["sd_5m"] = ret.rolling(5).std().fillna(sd)
df["sd_15m"] = ret.rolling(15).std().fillna(sd)
df["sd_60m"] = ret.rolling(60).std().fillna(sd)
df["mom_3m"] = df["close"].diff(3).fillna(0.0)
df["mom_10m"] = df["close"].diff(10).fillna(0.0)
df["hl_range"] = (df["high"] - df["low"]) / df["close"]
df["vol_ratio"] = df["tick_volume"].astype(float) / df["tick_volume"].astype(float).rolling(60).mean().shift(1).fillna(1.0)
df["hour"] = df["datetime"].dt.hour
fcols = ["sd_5m", "sd_15m", "sd_60m", "mom_3m", "mom_10m", "hl_range", "vol_ratio", "hour"]
sub = df.dropna(subset=fcols).reset_index(drop=True)

def wf_acc(sub, fcols, horizon, n_folds=5):
    n = len(sub)
    fold_size = n // (n_folds + 1)
    cl = sub["close"].to_numpy(float)
    op = sub["open"].to_numpy(float)
    X = sub[fcols].to_numpy(float)
    y = np.zeros(n, dtype=int)
    for i in range(n - horizon - 1):
        r_h = cl[i + horizon] - op[i + 1]
        y[i] = 1 if r_h > spread_price else 0
    results = []
    for k in range(1, n_folds + 1):
        cut = k * fold_size
        train_end = cut - horizon
        test_start = cut + horizon
        test_end = min(cut + fold_size, n - horizon - 1)
        if train_end < 500 or test_end <= test_start:
            continue
        if len(np.unique(y[:train_end])) < 2:
            continue
        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=500))
        clf.fit(X[:train_end], y[:train_end])
        p_test = clf.predict_proba(X[test_start:test_end])[:, 1]
        y_test = y[test_start:test_end]
        th = np.percentile(p_test, 85)
        mask = p_test >= th
        if mask.sum() < 20:
            continue
        acc = float(y_test[mask].mean())
        n_sig = int(mask.sum())
        z = 1.96
        denom = 1 + z*z/n_sig
        center = (acc + z*z/(2*n_sig)) / denom
        half = z * np.sqrt(acc*(1-acc)/n_sig + z*z/(4*n_sig*n_sig)) / denom
        results.append({"fold": k, "n_sig": n_sig, "acc": acc,
                        "acc_lo": max(0.0, center - half),
                        "acc_hi": min(1.0, center + half)})
    return results

print("=" * 90)
print(" WALK-FORWARD ACCURACY CON IC95% WILSON (Top 15% senal)")
print("=" * 90)
req = {10: 0.58, 60: 0.65, 120: 0.54}
for h in [10, 60, 120]:
    print("")
    print("=== h=" + str(h) + "m (req=" + format(req[h], ".2f") + ") ===")
    res = wf_acc(sub, fcols, h, n_folds=5)
    accs = []
    for r in res:
        line = "  fold=" + str(r["fold"]) + " n=" + str(r["n_sig"]) + " acc=" + format(r["acc"], ".3f") + " IC95=[" + format(r["acc_lo"], ".3f") + ", " + format(r["acc_hi"], ".3f") + "]"
        print(line)
        accs.append(r["acc"])
    if accs:
        mean_acc = float(np.mean(accs))
        verdict = "ALCANZA" if mean_acc >= req[h] else "NO ALCANZA"
        print("  Pooled mean=" + format(mean_acc, ".3f") + " | req=" + format(req[h], ".3f") + " | " + verdict)
    else:
        print("  Sin folds validos")
