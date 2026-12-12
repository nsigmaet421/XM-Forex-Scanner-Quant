import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from xm_forex.hft_stochastic import build_hft_features
from xm_forex.rough_vol import compute_rough_vol_features
from xm_forex.regime_features import add_regime_features
from xm_forex.sizing_dinamico import compute_dynamic_lot
from medidor_volatilidad_liquidacion import intraday_tod_rank

CACHE = Path("data/features_base_duka.parquet")
if not CACHE.exists():
    raise SystemExit("Cache no existe. Corre _build_feature_cache.py primero.")

feat = pd.read_parquet(CACHE)
print("=" * 106)
print(" WALK-FORWARD MULTI-BLOQUE DUKASCOPY (2 AÑOS M1) | USDJPY# | 18 PIEZAS + N=10,000 MC | 3H")
print("=" * 106)
print("Velas: " + str(len(feat)) + " | " + str(feat["datetime"].min().date()) + " a " + str(feat["datetime"].max().date()))
print("")

PIP = 0.01
SPREAD = 1.30
H = 180
USD_MXN = 19.80
BALANCE = 3000.0
RISK_MXN = 35.0
MAX_MARGIN_PCT = 0.08

# Reconstruir features 3H
sub = add_regime_features(compute_rough_vol_features(feat)).reset_index(drop=True)
cl = sub["close"].astype(float)
ema_4h_fast = cl.ewm(span=240 * 12).mean()
ema_4h_slow = cl.ewm(span=240 * 30).mean()
atr_4h = (sub["high"].astype(float) - sub["low"].astype(float)).rolling(240 * 14).mean().bfill().replace(0, 1e-6)
sub["slow_trend_z"] = (ema_4h_fast - ema_4h_slow) / atr_4h
sub["ema200_4h_z"] = (cl - cl.ewm(span=240 * 200).mean()) / atr_4h
sub["ou_reversion_z"] = (cl - cl.rolling(60).mean()) / cl.rolling(60).std().bfill().replace(0, 1e-6)

FCOLS = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
         "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z",
         "rfsv_log_rv", "rfsv_pred_sd", "rfsv_rough_inc",
         "sess_london", "sess_ny", "rv60_quintile", "adx_m1",
         "ema200_4h_z", "ou_reversion_z"]

sub = sub.dropna(subset=FCOLS).reset_index(drop=True)
if "dt" not in sub.columns:
    sub["dt"] = pd.to_datetime(sub["datetime"], utc=True)
sub["date_only"] = sub["datetime"].dt.date
sub["day_hi"] = sub.groupby("date_only")["high"].cummax()
sub["day_lo"] = sub.groupby("date_only")["low"].cummin()
day_rng_pips = ((sub["day_hi"] - sub["day_lo"]) / PIP).to_numpy(float)
hr_arr = sub["datetime"].dt.hour.to_numpy(int)

op = sub["open"].to_numpy(float)
cl_arr = sub["close"].to_numpy(float)
dirs = np.where(sub["kalman_z"].to_numpy(float) >= 0, 1.0, -1.0)
X_all = sub[FCOLS].to_numpy(float)
sd_pips = sub["rfsv_pred_sd"].to_numpy(float)
mu_pips = np.clip(sub["kalman_z"].to_numpy(float) * sd_pips * 0.15, -0.25 * sd_pips, 0.25 * sd_pips)
ent = sub["entropy_m1"].to_numpy(float)
poi = sub["poisson_ratio"].to_numpy(float)
sess_ok = (sub["sess_london"].to_numpy(float) + sub["sess_ny"].to_numpy(float)) > 0
ema4_z = sub["ema200_4h_z"].to_numpy(float)

rng = np.random.default_rng(42)
z_base = rng.standard_t(4, size=(10000, H)) / np.sqrt(2.0)

n_len = len(sub) - H - 1
fold_bounds = np.linspace(int(n_len * 0.40), n_len, 6, dtype=int)
all_trades = []

for f_i in range(5):
    tr_end = int(fold_bounds[f_i]) - H
    te_start = int(fold_bounds[f_i]) + H
    te_end = int(fold_bounds[f_i + 1])
    if tr_end < 5000 or te_end <= te_start + 300:
        continue

    y_tr = np.array([1 if (((cl_arr[i+H] - op[i+1]) if dirs[i] > 0 else (op[i+1] - cl_arr[i+H])) / PIP) > SPREAD * 1.2 else 0 for i in range(tr_end)], dtype=int)
    if len(np.unique(y_tr)) < 2:
        continue
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.2, max_iter=300)).fit(X_all[:tr_end], y_tr)
    th_ml = float(np.percentile(clf.predict_proba(X_all[:tr_end])[:, 1], 75))
    probs_oos = clf.predict_proba(X_all[te_start:te_end])[:, 1]

    fold_pnls = []
    idx = te_start
    while idx < te_end:
        d = dirs[idx]
        macro_ok = (d > 0 and ema4_z[idx] > -0.5) or (d < 0 and ema4_z[idx] < 0.5)
        p_ml = float(probs_oos[idx - te_start])
        if p_ml >= th_ml and sess_ok[idx] and ent[idx] < 0.96 and macro_ok:  # poi filtro eliminado: CSV Dukascopy sin volumen
            end_moves = np.sum(mu_pips[idx] + sd_pips[idx] * z_base, axis=1)
            net_moves = (d * end_moves) - SPREAD
            if float((net_moves > 0).mean()) >= 0.52 and float(net_moves.mean()) > 0.3:
                pct_tod, _ = intraday_tod_rank(sub.iloc[max(0, idx-15000):idx], day_rng_pips[idx], hr_arr[idx], PIP)
                tod_reg = "EXPLOSIVO" if pct_tod >= 85 else ("MOVIDO" if pct_tod >= 60 else ("NORMAL" if pct_tod >= 30 else "CALMA"))
                stop_px = max(SPREAD * 3.0, sd_pips[idx] * 8.0) * PIP
                ep = op[idx + 1]
                sl_px = (ep - stop_px) if d > 0 else (ep + stop_px)
                sz = compute_dynamic_lot(
                    pair="USD/JPY", entry_price=ep, sl_price=sl_px,
                    balance_mxn=BALANCE, usdmxn=USD_MXN, base_risk_mxn=RISK_MXN,
                    max_margin_pct_per_asset=MAX_MARGIN_PCT,
                    df_m1=sub.iloc[max(0, idx-200):idx+1],
                    tod_regime=tod_reg, safety_prob=max(0.86, p_ml)
                )
                if not sz["blocked"] and sz["lot"] > 0:
                    lot = sz["lot"]
                    pv = lot * (1000.0 * PIP / ep) * USD_MXN
                    real_m = ((cl_arr[idx + H] - ep) if d > 0 else (ep - cl_arr[idx + H])) / PIP
                    pnl = (real_m - SPREAD) * pv
                    fold_pnls.append(pnl)
                    all_trades.append((sub["datetime"].iloc[idx], pnl))
                    idx += H
                    continue
        idx += 15

    if fold_pnls:
        arr = np.array(fold_pnls)
        gp = arr[arr > 0].sum(); gl = -arr[arr < 0].sum()
        pf = gp / gl if gl > 0 else 0.0
        wr = float((arr > 0).mean() * 100)
        print("Fold " + str(f_i+1) + ": n=" + str(len(arr)) + " | WR=" + format(wr, ".1f") + "%"
              + " | PF=" + format(pf, ".3f") + " | PnL=" + format(arr.sum(), "+.2f") + " MXN")

print("")
if all_trades:
    arr = np.array([t[1] for t in all_trades])
    gp = arr[arr > 0].sum(); gl = -arr[arr < 0].sum()
    pf = gp / gl if gl > 0 else 0.0
    wr = float((arr > 0).mean() * 100)
    b_pfs = []
    for _ in range(2000):
        s = rng.choice(arr, size=len(arr), replace=True)
        bg, bl = s[s > 0].sum(), -s[s < 0].sum()
        b_pfs.append(bg / bl if bl > 0 else 5.0)
    ci_lo = float(np.percentile(b_pfs, 2.5))
    ci_hi = float(np.percentile(b_pfs, 97.5))
    p_lt1 = float((np.array(b_pfs) < 1.0).mean() * 100)
    print("=" * 106)
    print(" CONSOLIDADO 2 AÑOS M1 (5 FOLDS):")
    print("  Trades OOS: " + str(len(arr)))
    print("  WR: " + format(wr, ".1f") + "%")
    print("  PF: " + format(pf, ".3f"))
    print("  PnL: " + format(arr.sum(), "+.2f") + " MXN")
    print("  IC95% PF: [" + format(ci_lo, ".3f") + ", " + format(ci_hi, ".3f") + "]")
    print("  P(PF<1): " + format(p_lt1, ".1f") + "%")
    print("")
    if p_lt1 < 15.0:
        print("  --> PASA. Motor 3H validado con 2 años de M1. Candidato a produccion.")
    elif p_lt1 < 30.0:
        print("  --> MARGINAL. Necesita mas datos o demo forward.")
    else:
        print("  --> NO PASA. El PF 1.88 en 3 meses era suerte de regimen.")
