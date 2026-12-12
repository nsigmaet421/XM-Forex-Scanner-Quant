"""
Motor Estocastico Multi-Horizonte de Muy Corto Plazo (1m / 10m / 60m / 120m).
100% aislado: NO toca config.json, decide.py ni el monitor v15.1 en vivo.
"""
import math
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
from .indicators import kalman_filter, hurst_exponent, perm_entropy
from .mc_robust import mc_first_passage, block_bootstrap_ci

HORIZONS_MINS = (1, 10, 60, 120)

def poisson_tail_prob(k, lam):
    if lam <= 0 or k <= 0:
        return 0.0
    k_int = int(math.floor(k))
    term = math.exp(-min(lam, 500.0))
    cdf = term
    for i in range(1, k_int):
        term *= lam / float(i)
        cdf += term
    return float(max(0.0, min(1.0, 1.0 - cdf)))

def build_hft_features(df_m1):
    d = df_m1.copy().reset_index(drop=True)
    close = d["close"].astype(float)
    ret = np.log(close / close.shift(1)).fillna(0.0)

    # 1. Desviacion estandar realizada (15m y 60m)
    d["sigma_15m"] = ret.rolling(15).std().fillna(1e-6)
    d["sigma_60m"] = ret.rolling(60).std().fillna(1e-6)
    d["vol_ratio"] = d["sigma_15m"] / d["sigma_60m"].replace(0, 1e-6)

    # 2. Proceso de Poisson sobre intensidad de llegada de ticks
    vol_col = "tick_volume" if "tick_volume" in d.columns else ("volume" if "volume" in d.columns else None)
    if vol_col is not None:
        tv = d[vol_col].astype(float).clip(lower=1.0)
        lam = tv.rolling(30).mean().shift(1).fillna(tv.mean()).clip(lower=1.0)
        d["poisson_lam"] = lam
        d["poisson_ratio"] = tv / lam
        d["poisson_surge_p"] = [poisson_tail_prob(k, l) for k, l in zip(tv, lam)]
    else:
        d["poisson_lam"] = 10.0
        d["poisson_ratio"] = 1.0
        d["poisson_surge_p"] = 0.5

    # 3. Filtro de Kalman (deriva instantanea), Hurst R/S local y Entropia de Permutacion
    _, k_vel = kalman_filter(close)
    d["kalman_vel"] = k_vel
    d["kalman_z"] = k_vel / (close * d["sigma_15m"]).replace(0, 1e-6)
    d["hurst_m1"] = hurst_exponent(close, window=64)
    d["entropy_m1"] = perm_entropy(close, 30)

    # 4. Impulso corto normalizado por desviacion estandar
    d["mom_3m_z"] = (close - close.shift(3)) / (close * d["sigma_15m"] * math.sqrt(3.0)).replace(0, 1e-6)
    d["mom_10m_z"] = (close - close.shift(10)) / (close * d["sigma_15m"] * math.sqrt(10.0)).replace(0, 1e-6)
    return d

def monte_carlo_first_passage(price, drift_per_min, sigma_per_min, spread_price,
                              horizon_mins=10, tp_mult=1.35, sl_mult=1.15, n_paths=2000, seed=42):
    rng = np.random.default_rng(seed)
    step_sd = max(1e-8, float(sigma_per_min) * float(price))
    # Limitar deriva por minuto a un rango fisico realista (+/- 0.35 sigma/min)
    raw_mu = float(drift_per_min)
    direction = 1.0 if raw_mu >= 0 else -1.0
    step_mu = direction * min(abs(raw_mu), 0.35 * step_sd)

    # Objetivo y Stop proporcionales a la difusion real sqrt(horizon_mins)
    diff_scale = step_sd * math.sqrt(float(horizon_mins))
    tp_dist = max(spread_price * 0.60, tp_mult * diff_scale)
    sl_dist = max(spread_price * 0.60, sl_mult * diff_scale)

    shocks = rng.normal(loc=step_mu, scale=step_sd, size=(n_paths, horizon_mins))
    paths = np.cumsum(shocks, axis=1) - float(spread_price)

    wins, losses, green_any, net_pts = 0, 0, 0, []
    for p in paths:
        if np.any(p > 0):
            green_any += 1
        hit_tp = np.where(p >= tp_dist)[0]
        hit_sl = np.where(p <= -sl_dist)[0]
        t_tp = hit_tp[0] if len(hit_tp) else 999999
        t_sl = hit_sl[0] if len(hit_sl) else 999999
        if t_tp < t_sl:
            wins += 1
            net_pts.append(tp_dist)
        elif t_sl < t_tp:
            losses += 1
            net_pts.append(-sl_dist)
        else:
            net_pts.append(float(p[-1]))

    arr = np.array(net_pts, dtype=float)
    gp, gl = arr[arr > 0].sum(), -arr[arr < 0].sum()
    return {
        "horizon_mins": horizon_mins,
        "green_any_pct": float(green_any / n_paths * 100.0),
        "prob_win_pct": float(wins / n_paths * 100.0),
        "prob_loss_pct": float(losses / n_paths * 100.0),
        "expected_pts": float(arr.mean()),
        "mc_pf": float(gp / max(1e-9, gl)),
        "spread_to_tp_pct": float(spread_price / max(1e-9, tp_dist) * 100.0),
    }

def train_and_score_horizons(feat_df, spread_price, horizons=HORIZONS_MINS):
    fcols = ["sigma_15m", "vol_ratio", "poisson_ratio", "poisson_surge_p",
             "kalman_z", "hurst_m1", "entropy_m1", "mom_3m_z", "mom_10m_z"]
    sub = feat_df.dropna(subset=fcols).reset_index(drop=True)
    if len(sub) < 1500:
        return {}
    X_all = sub[fcols].to_numpy(float)
    x_live = X_all[-1:].copy()
    last = sub.iloc[-1]
    direction = "BUY" if float(last["kalman_vel"]) >= 0 else "SELL"

    out = {}
    for h in horizons:
        if direction == "BUY":
            fut_fav = sub["high"].rolling(h).max().shift(-h) - sub["close"]
            fut_adv = sub["close"] - sub["low"].rolling(h).min().shift(-h)
        else:
            fut_fav = sub["close"] - sub["low"].rolling(h).min().shift(-h)
            fut_adv = sub["high"].rolling(h).max().shift(-h) - sub["close"]

        # Exito estricto: alcanza +2x spread antes de caer -1.5x spread dentro de h minutos
        y = ((fut_fav > spread_price * 2.0) & (fut_fav > fut_adv * 1.2)).astype(int)
        valid = np.arange(len(sub)) < (len(sub) - h - 1)
        X, yv = X_all[valid], y.to_numpy(int)[valid]
        cut = int(len(X) * 0.70)
        train_end = cut - h          # PURGA
        test_start = cut + h         # EMBARGO
        if train_end < 200 or test_start >= len(X):
            continue
        if len(np.unique(yv[:train_end])) < 2 or len(np.unique(yv[test_start:])) < 2:
            continue

        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.25, max_iter=300)).fit(X[:train_end], yv[:train_end])
        probs_oos = clf.predict_proba(X[test_start:])[:, 1]
        auc_oos = float(roc_auc_score(yv[test_start:], probs_oos))
        prob_now = float(clf.predict_proba(x_live)[0, 1])

        ret_series = np.log(sub["close"].astype(float) / sub["close"].astype(float).shift(1)).fillna(0.0).to_numpy(float)
        # FIX: convertir log-returns a price-returns (misma unidad que spread_price)
        ret_price = ret_series * float(last["close"])
        mc = mc_first_passage(
            returns=ret_price,
            price=float(last["close"]),
            spread_price=spread_price,
            horizon_mins=h,
            tp_mult=1.5, sl_mult=1.0,
            n_paths=2000, block=10,
            seed=42, mode="block",
            drift_override=None
        )
        if mc is None:
            continue
        out[h] = {
            "direction": direction,
            "ml_prob_pct": prob_now * 100.0,
            "auc_oos": auc_oos,
            "mc_win_pct": mc["prob_win_pct"],
            "mc_pf": mc["mc_pf"],
            "spread_tp_pct": mc["spread_to_tp_pct"],
        }
    return out



# ===== PATCH: Ridge sigma_h =====
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


def build_rv_features(df_m1, target_h=10):
    df = df_m1.copy().reset_index(drop=True)
    r = df["close"].astype(float).diff()
    for w in (5, 15, 60, 240):
        df["rv_" + str(w)] = r.rolling(w).std()
    df["abs_r_1"] = r.abs()
    df["abs_r_5"] = r.abs().rolling(5).mean()
    df["hl_range"] = (df["high"] - df["low"]) / df["close"]
    df["hl_ratio_5"] = df["hl_range"].rolling(5).mean() / (df["hl_range"].rolling(60).mean() + 1e-9)
    fwd = r.shift(-1).rolling(target_h).std().shift(-(target_h - 1))
    df["target_sigma_h"] = fwd
    feat_cols = [c for c in df.columns if c.startswith(("rv_", "abs_r_", "hl_"))]
    return df, feat_cols


def fit_rv_ridge(df_m1, target_h=10, train_frac=0.65, purge=None):
    if purge is None:
        purge = target_h
    df, feat_cols = build_rv_features(df_m1, target_h=target_h)
    df = df.dropna(subset=feat_cols + ["target_sigma_h"]).reset_index(drop=True)
    n = len(df)
    cut = int(n * train_frac)
    train_end = cut - purge
    if train_end < 200:
        return None
    X = df[feat_cols].to_numpy(float)
    y = df["target_sigma_h"].to_numpy(float)
    model = make_pipeline(StandardScaler(), Ridge(alpha=1.0, random_state=42))
    model.fit(X[:train_end], y[:train_end])
    oos_start = cut + purge
    if n <= oos_start:
        return None
    y_pred = model.predict(X[oos_start:n])
    y_true = y[oos_start:n]
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    ss_tot = float(np.sum((y_true - y_true.mean()) ** 2))
    r2 = 1.0 - ss_res / max(1e-12, ss_tot)
    mae = float(np.mean(np.abs(y_true - y_pred)))
    return {"model": model, "feat_cols": feat_cols, "r2_oos": float(r2),
            "mae_oos": mae, "target_h": int(target_h)}


def predict_sigma_h(df_recent, rv_model):
    df_feat, _ = build_rv_features(df_recent, target_h=rv_model["target_h"])
    last = df_feat.dropna(subset=rv_model["feat_cols"]).tail(1)
    if last.empty:
        return None
    X = last[rv_model["feat_cols"]].to_numpy(float)
    return float(rv_model["model"].predict(X)[0])
