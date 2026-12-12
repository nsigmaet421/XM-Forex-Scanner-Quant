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

# Pipeline COMPLETO: 9 features con Hawkes, entropia, Hurst, Poisson
feat_df = build_hft_features(df)
fcols = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
         "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
sub = feat_df.dropna(subset=fcols).reset_index(drop=True)

print("=" * 110)
print(" TEST PIPELINE COMPLETO: 9 features (Hawkes+Entropia+Hurst+Kalman+Poisson) con purge+embargo")
print("=" * 110)
print("Velas validas: " + str(len(sub)) + " | Spread: " + format(spread, ".5f"))
print("Features: " + ", ".join(fcols))
print("")

close_arr = sub["close"].to_numpy(float)
open_arr = sub["open"].to_numpy(float)
high_arr = sub["high"].to_numpy(float)
low_arr = sub["low"].to_numpy(float)
sd = float(np.std(np.diff(close_arr), ddof=1))
X_all = sub[fcols].to_numpy(float)
n = len(X_all)

horizons = [1, 5, 10, 15, 30, 60, 120, 240, 480, 720, 1440]
payoffs = [(0.5, 1.0), (1.0, 1.0), (1.5, 1.0), (2.0, 1.0), (2.0, 0.5)]

def build_label(direction, h, tp_mult, sl_mult, spread):
    y = np.zeros(n, dtype=int)
    sigma_h = sd * np.sqrt(h)
    tp_d = tp_mult * sigma_h
    sl_d = sl_mult * sigma_h
    for i in range(n - h - 1):
        d = direction[i]
        if d == 0:
            continue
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

# Direccion: Kalman velocity (el pipeline completo)
direction = np.sign(sub["kalman_vel"].to_numpy(float))
direction[direction == 0] = 1.0

print("=" * 110)
print(" BARIDO: 11 horizontes x 5 payoffs = 55 combos, ML con 9 features + purge+embargo")
print("=" * 110)
print("")

results = []
for h in horizons:
    for tp_m, sl_m in payoffs:
        y = build_label(direction, h, tp_m, sl_m, spread)
        if y.sum() < 30 or (len(y) - y.sum()) < 30:
            continue
        # Walk-forward con purge+embargo (5 folds expanding)
        fold_size = n // 6
        fold_results = []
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
            # Top 15% de probabilidad calibrada
            th = np.percentile(p_te, 85)
            mask = p_te >= th
            if mask.sum() < 10:
                continue
            # PnL simulado para los seleccionados
            pnls = []
            for idx in np.where(mask)[0]:
                i = test_start + idx
                if i + h + 1 >= n:
                    continue
                d = direction[i]
                ep = open_arr[i + 1]
                sigma_h = sd * np.sqrt(h)
                tp_d = tp_m * sigma_h
                sl_d = sl_m * sigma_h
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
                if first_tp < first_sl:
                    exit_px = ep + d * tp_d
                elif first_sl < first_tp:
                    exit_px = ep - d * sl_d
                else:
                    exit_px = close_arr[i + h]
                pnl = d * (exit_px - ep) - spread
                pnls.append(pnl)
            if pnls:
                fold_results.extend(pnls)
        if len(fold_results) >= 20:
            oos = np.array(fold_results)
            gp = oos[oos > 0].sum(); gl = -oos[oos < 0].sum()
            pf = float(gp / gl) if gl > 0 else 0.0
            results.append({"h": h, "tp": tp_m, "sl": sl_m, "n": len(oos),
                            "pf": pf, "exp": float(oos.mean()), "oos": oos})

print("Combos validos: " + str(len(results)) + "/55")
print("")
print("{:<6} | {:>4} | {:>4} | {:>5} | {:>7} | {:>10} | {:>20} | {}".format(
    "h", "tp", "sl", "n", "PF", "Exp", "IC95% PF", "Veredicto"))
print("-" * 110)

passed = []
for r in results:
    ci = block_bootstrap_ci(r["oos"], block=10, n_boot=2000, seed=42)
    if ci is None:
        continue
    passes = ci["pf_lo"] > 1.0 and r["exp"] > 0
    verdict = "PASS" if passes else "FAIL"
    if passes:
        passed.append(r)
    h_label = str(r["h"]) + "m" if r["h"] < 60 else (str(r["h"]//60) + "h" if r["h"] < 1440 else "1d")
    print("{:<6} | {:>4.1f} | {:>4.1f} | {:>5} | {:>7.3f} | {:>+10.5f} | [{:.3f}, {:.3f}] | {}".format(
        h_label, r["tp"], r["sl"], r["n"], r["pf"], r["exp"],
        ci["pf_lo"], ci["pf_hi"], verdict))

print("")
print("=" * 110)
print(" BETS QUE SOBREVIVEN (IC95% PF_lo > 1.0 Y Exp > 0) — pipeline COMPLETO")
print("=" * 110)
if passed:
    for r in passed:
        h_label = str(r["h"]) + "m" if r["h"] < 60 else (str(r["h"]//60) + "h" if r["h"] < 1440 else "1d")
        ci = block_bootstrap_ci(r["oos"], block=10, n_boot=2000, seed=42)
        print("  PASS: h=" + h_label + " tp=" + format(r["tp"], ".1f") + " sl=" + format(r["sl"], ".1f")
              + " | PF=" + format(r["pf"], ".3f") + " | Exp=" + format(r["exp"], "+.5f")
              + " | IC95% PF_lo=" + format(ci["pf_lo"], ".3f"))
else:
    print("  NINGUN bet sobrevive con el pipeline completo.")
    print("  Eso significa: las 9 features (Hawkes, entropia, Hurst, Poisson, Kalman) NO aportan")
    print("  edge direccional en ningun horizonte de 1m a 1d con OHLC de XM.")
