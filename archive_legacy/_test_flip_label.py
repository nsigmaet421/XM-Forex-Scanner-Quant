import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.mc_robust import block_bootstrap_ci

if not mt5.initialize():
    raise SystemExit("Abre MT5")
rates = mt5.copy_rates_from_pos("USDJPY#", mt5.TIMEFRAME_M1, 1, 60000)
info = mt5.symbol_info("USDJPY#")
mt5.shutdown()

df = pd.DataFrame(rates)
df["datetime"] = pd.to_datetime(df["time"], unit="s", utc=True)
spread = float(info.spread) * float(info.point)

feat_df = build_hft_features(df)
fcols = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
         "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
sub = feat_df.dropna(subset=fcols).reset_index(drop=True)

close_arr = sub["close"].to_numpy(float)
open_arr = sub["open"].to_numpy(float)
high_arr = sub["high"].to_numpy(float)
low_arr = sub["low"].to_numpy(float)
sd = float(np.std(np.diff(close_arr), ddof=1))
X_all = sub[fcols].to_numpy(float)
n = len(X_all)

horizons = [60, 120, 240, 480, 720, 1440]  # solo >=1h (label limpio)
payoffs = [(1.0, 1.0), (1.5, 1.0), (2.0, 1.0), (1.5, 0.8)]

direction = np.sign(sub["kalman_vel"].to_numpy(float))
direction[direction == 0] = 1.0

def build_label_with_spread(direction, h, tp_mult, sl_mult, spread):
    """Label: 1 si el trade GANA (neto de spread) antes de perder."""
    y = np.zeros(n, dtype=int)
    sigma_h = sd * np.sqrt(h)
    tp_d = tp_mult * sigma_h + spread   # movimiento de mercado para TP neto
    sl_d = sl_mult * sigma_h - spread   # movimiento de mercado para SL neto
    sl_d = max(1e-6, sl_d)
    for i in range(n - h - 1):
        d = direction[i]
        ep = open_arr[i + 1]
        h_fut = high_arr[i+1:i+1+h]
        l_fut = low_arr[i+1:i+1+h]
        if d > 0:
            hits_tp = h_fut >= ep + tp_d
            hits_sl = l_fut <= ep - sl_d
        else:
            hits_tp = l_fut <= ep - tp_d
            hits_sl = h_fut >= ep + sl_d
        first_tp = np.argmax(hits_tp) if hits_tp.any() else 10**6
        first_sl = np.argmax(hits_sl) if hits_sl.any() else 10**6
        y[i] = 1 if first_tp < first_sl else 0
    return y

def run_backtest(direction, h, tp_m, sl_m, use_ml=True, flip=False):
    y = build_label_with_spread(direction, h, tp_m, sl_m, spread)
    if y.sum() < 30 or (len(y) - y.sum()) < 30:
        return None
    fold_size = n // 6
    all_pnls = []
    for k in range(1, 6):
        cut = k * fold_size
        train_end = cut - h
        test_start = cut + h
        test_end = min(cut + fold_size, n - h - 1)
        if train_end < 500 or test_end <= test_start:
            continue
        y_tr = y[:train_end]
        y_te = y[test_start:test_end]
        if len(np.unique(y_tr)) < 2 or len(np.unique(y_te)) < 2:
            continue
        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=500))
        clf.fit(X_all[:train_end], y_tr)
        p_te = clf.predict_proba(X_all[test_start:test_end])[:, 1]
        if flip:
            p_te = 1.0 - p_te
        th = np.percentile(p_te, 85)
        mask = p_te >= th
        for idx in np.where(mask)[0]:
            i = test_start + idx
            if i + h + 1 >= n:
                continue
            d = direction[i]
            ep = open_arr[i + 1]
            sigma_h = sd * np.sqrt(h)
            tp_mkt = tp_m * sigma_h + spread
            sl_mkt = max(1e-6, sl_m * sigma_h - spread)
            h_fut = high_arr[i+1:i+1+h]
            l_fut = low_arr[i+1:i+1+h]
            if d > 0:
                hits_tp = h_fut >= ep + tp_mkt
                hits_sl = l_fut <= ep - sl_mkt
            else:
                hits_tp = l_fut <= ep - tp_mkt
                hits_sl = h_fut >= ep + sl_mkt
            first_tp = np.argmax(hits_tp) if hits_tp.any() else 10**6
            first_sl = np.argmax(hits_sl) if hits_sl.any() else 10**6
            if first_tp < first_sl:
                exit_px = ep + d * tp_mkt
            elif first_sl < first_tp:
                exit_px = ep - d * sl_mkt
            else:
                exit_px = close_arr[i + h]
            pnl = d * (exit_px - ep) - spread
            all_pnls.append(pnl)
    if len(all_pnls) < 20:
        return None
    oos = np.array(all_pnls)
    gp = oos[oos > 0].sum(); gl = -oos[oos < 0].sum()
    pf = float(gp / gl) if gl > 0 else 0.0
    return {"n": len(oos), "pf": pf, "exp": float(oos.mean()), "oos": oos}

print("=" * 115)
print(" TEST: label corregido por spread + FLIP del modelo")
print("=" * 115)
print("Spread: " + format(spread, ".5f") + " | sd_1m: " + format(sd, ".5f"))
print("")
print("{:<5} | {:>4} | {:>4} | {:>6} | {:>7} | {:>10} | {:>20} | {}".format(
    "h", "tp", "sl", "flip", "n", "PF", "Exp", "IC95% PF", "Veredicto"))
print("-" * 115)

passed = []
for h in horizons:
    h_label = str(h//60) + "h" if h < 1440 else "1d"
    for tp_m, sl_m in payoffs:
        # Sin flip
        r_normal = run_backtest(direction, h, tp_m, sl_m, use_ml=True, flip=False)
        # Con flip
        r_flip = run_backtest(direction, h, tp_m, sl_m, use_ml=True, flip=True)
        for label, r in [("no", r_normal), ("SI", r_flip)]:
            if r is None:
                continue
            ci = block_bootstrap_ci(r["oos"], block=10, n_boot=2000, seed=42)
            if ci is None:
                continue
            passes = ci["pf_lo"] > 1.0 and r["exp"] > 0
            verdict = "PASS" if passes else "FAIL"
            if passes:
                passed.append({"h": h, "tp": tp_m, "sl": sl_m, "flip": label, "r": r, "ci": ci})
            print("{:<5} | {:>4.1f} | {:>4.1f} | {:>6} | {:>6} | {:>7.3f} | {:>+10.5f} | [{:.3f}, {:.3f}] | {}".format(
                h_label, tp_m, sl_m, label, r["n"], r["pf"], r["exp"],
                ci["pf_lo"], ci["pf_hi"], verdict))
    print("")

print("=" * 115)
print(" BETS QUE SOBREVIVEN (label con spread + flip opcional)")
print("=" * 115)
if passed:
    for p in passed:
        h_label = str(p["h"]//60) + "h" if p["h"] < 1440 else "1d"
        print("  PASS: h=" + h_label + " tp=" + format(p["tp"], ".1f") + " sl=" + format(p["sl"], ".1f")
              + " flip=" + p["flip"] + " | PF=" + format(p["r"]["pf"], ".3f")
              + " | Exp=" + format(p["r"]["exp"], "+.5f")
              + " | IC95% PF_lo=" + format(p["ci"]["pf_lo"], ".3f"))
else:
    print("  NINGUN bet sobrevive, NI con label corregido NI con flip.")
