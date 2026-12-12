import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .settings import ROOT

MODEL_PATH = ROOT / "data" / "ml_meta_model.joblib"
FEATURE_COLS = ["adx", "rsi", "zscore", "atr_ratio", "dist_ema20", "dist_ema200", "kalman_norm", "ou_hl", "hour", "is_buy"]
_CACHED_CLF = None
_CACHED_MTIME = 0.0

def extract_ml_features(feats, direction="BUY", ts=None):
    c = float(feats.get("close", 0.0))
    e20 = float(feats.get("ema20", c))
    e200 = float(feats.get("ema200", c))
    a = max(1e-12, float(feats.get("atr", 1.0)))
    is_buy = 1.0 if direction == "BUY" else 0.0
    dist_e20 = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    dist_e200 = (c - e200) / a if direction == "BUY" else (e200 - c) / a
    kvel = float(feats.get("kalman_vel", 0.0)) / a
    k_norm = kvel if direction == "BUY" else -kvel
    hour = float(pd.Timestamp(ts).hour) if ts is not None else 12.0
    return {
        "adx": float(feats.get("adx", 25.0)),
        "rsi": float(feats.get("rsi", 50.0)),
        "zscore": float(feats.get("zscore", 0.0)),
        "atr_ratio": float(feats.get("atr_ratio", 1.0)),
        "dist_ema20": dist_e20,
        "dist_ema200": dist_e200,
        "kalman_norm": k_norm,
        "ou_hl": min(100.0, float(feats.get("ou_hl", 15.0))),
        "hour": hour,
        "is_buy": is_buy,
    }

def train_meta_model(df_samples, save=True):
    if df_samples is None or len(df_samples) < 40:
        return None
    for col in FEATURE_COLS:
        if col not in df_samples.columns:
            df_samples[col] = 0.0
    X = df_samples[FEATURE_COLS].fillna(0.0).to_numpy(dtype=float)
    y = (df_samples["pnl_mxn"].to_numpy(dtype=float) > 0.0).astype(int)
    if len(np.unique(y)) < 2:
        return None
    clf = make_pipeline(
        StandardScaler(),
        LogisticRegression(C=0.25, max_iter=500, random_state=42)
    )
    clf.fit(X, y)
    if save:
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(clf, MODEL_PATH)
    return clf

def _get_model():
    global _CACHED_CLF, _CACHED_MTIME
    if MODEL_PATH.exists():
        mt = MODEL_PATH.stat().st_mtime
        if _CACHED_CLF is None or mt != _CACHED_MTIME:
            try:
                _CACHED_CLF = joblib.load(MODEL_PATH)
                _CACHED_MTIME = mt
            except Exception as e:
                print("[ml_filter] modelo corrupto o ilegible: " + str(e))
                _CACHED_CLF = None
                _CACHED_MTIME = 0.0
    return _CACHED_CLF

def predict_win_prob(clf, feat_dict):
    model = clf or _get_model()
    if model is None:
        return None
    x = np.array([[float(feat_dict.get(k, 0.0)) for k in FEATURE_COLS]], dtype=float)
    return float(model.predict_proba(x)[0][1])

def predict_batch(df_feat, direction="BUY"):
    model = _get_model()
    if model is None or len(df_feat) == 0:
        return np.ones(len(df_feat), dtype=float)
    c = df_feat["close"].to_numpy(dtype=float)
    e20 = df_feat["ema_fast"].to_numpy(dtype=float)
    e200 = df_feat["ema200"].fillna(df_feat["close"]).to_numpy(dtype=float) if "ema200" in df_feat else c
    a = np.maximum(1e-12, df_feat["atr"].fillna(1.0).to_numpy(dtype=float))
    is_buy = 1.0 if direction == "BUY" else 0.0
    dist_e20 = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    dist_e200 = (c - e200) / a if direction == "BUY" else (e200 - c) / a
    kvel = df_feat.get("kalman_vel", pd.Series(0.0, index=df_feat.index)).fillna(0.0).to_numpy(dtype=float) / a
    k_norm = kvel if direction == "BUY" else -kvel
    ou_hl = np.minimum(100.0, df_feat.get("ou_hl", pd.Series(15.0, index=df_feat.index)).fillna(15.0).to_numpy(dtype=float))
    hour = pd.to_datetime(df_feat["datetime"]).dt.hour.to_numpy(dtype=float)
    X = np.column_stack([
        df_feat.get("adx", pd.Series(25.0, index=df_feat.index)).fillna(25.0).to_numpy(dtype=float),
        df_feat.get("rsi", pd.Series(50.0, index=df_feat.index)).fillna(50.0).to_numpy(dtype=float),
        df_feat.get("zscore", pd.Series(0.0, index=df_feat.index)).fillna(0.0).to_numpy(dtype=float),
        df_feat.get("atr_ratio", pd.Series(1.0, index=df_feat.index)).fillna(1.0).to_numpy(dtype=float),
        dist_e20, dist_e200, k_norm, ou_hl, hour, np.full(len(df_feat), is_buy)
    ])
    return model.predict_proba(X)[:, 1]
