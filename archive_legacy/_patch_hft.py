from pathlib import Path

p = Path("xm_forex/hft_stochastic.py")
txt = p.read_text(encoding="utf-8")

if "fit_rv_ridge" in txt:
    print("[SKIP] fit_rv_ridge ya existe")
else:
    patch = chr(10) + chr(10) + '''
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
'''
    p.write_text(txt + patch, encoding="utf-8")
    print("[PATCH OK] fit_rv_ridge anadido")

import py_compile
py_compile.compile(str(p), doraise=True)
print("[OK] hft_stochastic.py compila")
