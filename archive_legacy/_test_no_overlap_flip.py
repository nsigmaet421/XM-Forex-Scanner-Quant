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

H = 1440  # 1 dia
direction = np.sign(sub["kalman_vel"].to_numpy(float))
direction[direction == 0] = 1.0

print("=" * 115)
print(" TEST NO-SOLAPAMIENTO + BLOCK=h + PERMUTATION (cierra el PASS del flip a 1d)")
print("=" * 115)
print("Spread: " + format(spread, ".5f") + " | sd_1m: " + format(sd, ".5f") + " | h=" + str(H) + "m")
print("")

def build_label_with_spread(direction, h, tp_mult, sl_mult, spread):
    y = np.zeros(n, dtype=int)
    sigma_h = sd * np.sqrt(h)
    tp_mkt = tp_mult * sigma_h + spread
    sl_mkt = max(1e-6, sl_mult * sigma_h - spread)
    for i in range(n - h - 1):
        d = direction[i]
        ep = open_arr[i + 1]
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
        y[i] = 1 if first_tp < first_sl else 0
    return y

def run_wf(direction, h, tp_m, sl_m, flip, overlap=False):
    """overlap=False: trades no solapados (gap=h). overlap=True: como antes."""
    y = build_label_with_spread(direction, h, tp_m, sl_m, spread)
    fold_size = n // 6
    all_pnls = []
    all_entry_idx = []
    fold_counts = []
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
        mask_idx = np.where(p_te >= th)[0]
        last_entry = -10**9
        fold_pnls = []
        for idx in mask_idx:
            i = test_start + idx
            if i + h + 1 >= n:
                continue
            if not overlap and (i - last_entry) < h:
                continue
            last_entry = i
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
            fold_pnls.append(pnl)
            all_entry_idx.append(i)
        all_pnls.extend(fold_pnls)
        fold_counts.append(len(fold_pnls))
    return np.array(all_pnls), fold_counts

def pf_of(pnls):
    gp = pnls[pnls > 0].sum()
    gl = -pnls[pnls < 0].sum()
    return float(gp / gl) if gl > 0 else 0.0

def permutation_test(pnls, n_perm=2000, seed=42):
    """H0: no edge. Asigna signos aleatorios a los PnLs, recalcula PF."""
    rng = np.random.default_rng(seed)
    obs_pf = pf_of(pnls)
    null_pfs = np.zeros(n_perm)
    abs_pnls = np.abs(pnls)
    for i in range(n_perm):
        signs = rng.choice([-1, 1], size=len(pnls), replace=True)
        null_pfs[i] = pf_of(abs_pnls * signs)
    p_value = float((null_pfs >= obs_pf).mean())
    return obs_pf, float(np.percentile(null_pfs, 95)), float(np.percentile(null_pfs, 99)), p_value

payoffs = [(1.0, 1.0), (1.5, 1.0), (1.5, 0.8)]

print("=" * 115)
print(" COMPARATIVA: overlap vs no-overlap | PF, IC95% block=10 vs block=1440, permutation p")
print("=" * 115)
print("")

for tp_m, sl_m in payoffs:
    print("--- Flip=SI | tp=" + format(tp_m, ".1f") + " sl=" + format(sl_m, ".1f") + " h=1d ---")
    
    # Overlap (como antes)
    pnls_ov, folds_ov = run_wf(direction, H, tp_m, sl_m, flip=True, overlap=True)
    # No overlap (correcto)
    pnls_no, folds_no = run_wf(direction, H, tp_m, sl_m, flip=True, overlap=False)
    
    if len(pnls_ov) < 10 or len(pnls_no) < 10:
        print("  pocas señales, skip")
        print("")
        continue
    
    print("  OVERLAP (como antes):")
    print("    n=" + str(len(pnls_ov)) + " | trades/fold: " + str(folds_ov))
    print("    PF=" + format(pf_of(pnls_ov), ".3f") + " | Exp=" + format(pnls_ov.mean(), "+.5f"))
    ci10 = block_bootstrap_ci(pnls_ov, block=10, n_boot=2000, seed=42)
    if ci10:
        print("    IC95% block=10:   [" + format(ci10["pf_lo"], ".3f") + ", " + format(ci10["pf_hi"], ".3f") + "]")
    cih = block_bootstrap_ci(pnls_ov, block=H, n_boot=2000, seed=42)
    if cih:
        print("    IC95% block=" + str(H) + ": [" + format(cih["pf_lo"], ".3f") + ", " + format(cih["pf_hi"], ".3f") + "]")
    
    print("")
    print("  NO-OVERLAP (correcto):")
    print("    n=" + str(len(pnls_no)) + " | trades/fold: " + str(folds_no))
    print("    PF=" + format(pf_of(pnls_no), ".3f") + " | Exp=" + format(pnls_no.mean(), "+.5f"))
    cih2 = block_bootstrap_ci(pnls_no, block=max(5, len(pnls_no)//5), n_boot=2000, seed=42)
    if cih2:
        print("    IC95% (n efectivo): [" + format(cih2["pf_lo"], ".3f") + ", " + format(cih2["pf_hi"], ".3f") + "]")
    obs_pf, p95, p99, pval = permutation_test(pnls_no, n_perm=2000, seed=42)
    print("    Permutation test (H0 sin edge):")
    print("      PF observado=" + format(obs_pf, ".3f") + " | Null PF 95%=" + format(p95, ".3f") + " | Null PF 99%=" + format(p99, ".3f"))
    print("      p-value=" + format(pval, ".4f") + " | " + ("SIGNIFICATIVO (p<0.05)" if pval < 0.05 else "NO significativo"))
    
    # DSR con N=110 (55 combos x 2 flip)
    N_trials = 110
    bonferroni_alpha = 0.05 / N_trials
    print("    Con correccion N=" + str(N_trials) + " (Bonferroni): alpha=" + format(bonferroni_alpha, ".6f"))
    print("      " + ("PASA (p < " + format(bonferroni_alpha, ".5f") + ")" if pval < bonferroni_alpha else "NO PASA"))
    print("")

print("=" * 115)
print(" BASELINE: mismo test con flip=NO para comparar")
print("=" * 115)
print("")
for tp_m, sl_m in payoffs:
    pnls_no, folds_no = run_wf(direction, H, tp_m, sl_m, flip=False, overlap=False)
    if len(pnls_no) < 10:
        continue
    print("--- Flip=NO | tp=" + format(tp_m, ".1f") + " sl=" + format(sl_m, ".1f") + " ---")
    print("  n=" + str(len(pnls_no)) + " | PF=" + format(pf_of(pnls_no), ".3f")
          + " | Exp=" + format(pnls_no.mean(), "+.5f"))
    obs_pf, p95, p99, pval = permutation_test(pnls_no, n_perm=2000, seed=42)
    print("  Permutation p-value=" + format(pval, ".4f")
          + " | " + ("SIGNIFICATIVO" if pval < 0.05 else "NO significativo"))
    print("")

print("=" * 115)
print(" VEREDICTO")
print("=" * 115)
