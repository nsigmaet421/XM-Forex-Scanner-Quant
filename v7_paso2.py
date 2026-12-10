import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Escribir xm_forex/ml_filter.py (Regresion Logistica Regularizada L2 con Kalman + OU)
ml_v7 = '''import joblib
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
            _CACHED_CLF = joblib.load(MODEL_PATH)
            _CACHED_MTIME = mt
    return _CACHED_CLF

def predict_win_prob(clf, feat_dict):
    model = clf or _get_model()
    if model is None:
        return 1.0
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
'''
(ROOT / "xm_forex" / "ml_filter.py").write_text(ml_v7, encoding="utf-8")

# 2. Conectar kalman_vel y ou_hl en strategy.py
p_str = ROOT / "xm_forex" / "strategy.py"
st = p_str.read_text(encoding="utf-8")
if "kalman_vel" not in st:
    st = st.replace(
        '"zscore": float(ind.zscore(df_fast["close"], int(s.get("bb_period", 20))).iloc[-1]),',
        '"zscore": float(ind.zscore(df_fast["close"], int(s.get("bb_period", 20))).iloc[-1]),\n        "kalman_vel": float(ind.kalman_filter(df_fast["close"])[1].iloc[-1]),\n        "ou_hl": float(ind.ou_halflife(df_fast["close"]).iloc[-1]),'
    )
    p_str.write_text(st, encoding="utf-8")

# 3. Conectar kalman_vel y ou_hl en backtest.py
p_bt = ROOT / "xm_forex" / "backtest.py"
bt = p_bt.read_text(encoding="utf-8")
if "kalman_vel" not in bt:
    bt = bt.replace(
        'm["zscore"] = ind.zscore(m["close"], int(s.get("bb_period", 20)))',
        'm["zscore"] = ind.zscore(m["close"], int(s.get("bb_period", 20)))\n    _, m["kalman_vel"] = ind.kalman_filter(m["close"])\n    m["ou_hl"] = ind.ou_halflife(m["close"])'
    )
    bt = bt.replace(
        '"zscore": float(row["zscore"]) if not pd.isna(row["zscore"]) else 0.0,',
        '"zscore": float(row["zscore"]) if not pd.isna(row["zscore"]) else 0.0,\n            "kalman_vel": float(row["kalman_vel"]) if not pd.isna(row["kalman_vel"]) else 0.0,\n            "ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,'
    )
    bt = bt.replace(
        '"zscore": float(row["zscore"]) if not pd.isna(row["zscore"]) else 0.0,',
        '"zscore": float(row["zscore"]) if not pd.isna(row["zscore"]) else 0.0,\n                "kalman_vel": float(row["kalman_vel"]) if not pd.isna(row["kalman_vel"]) else 0.0,\n                "ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,'
    )
    p_bt.write_text(bt, encoding="utf-8")

# 4. Conectar variables v7 en validate.py
p_val = ROOT / "xm_forex" / "validate.py"
val = p_val.read_text(encoding="utf-8")
if "kalman_vel" not in val:
    val = val.replace(
        '"rsi": row_r["rsi"], "zscore": row_r.get("zscore", 0.0)',
        '"rsi": row_r["rsi"], "zscore": row_r.get("zscore", 0.0), "kalman_vel": row_r.get("kalman_vel", 0.0), "ou_hl": row_r.get("ou_hl", 15.0)'
    )
    val = val.replace("Modelo Random Forest entrenado", "Modelo Regresion Logistica v7 entrenado")
    p_val.write_text(val, encoding="utf-8")

# 5. Actualizar config.json para v7.0
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["strategy"]["max_ou_halflife"] = 28.0
cfg["strategy"]["ml_min_prob"] = 0.36
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

print("OK PASO 2 v7.0: Regresion Logistica + Kalman + Ornstein-Uhlenbeck completamente instalados.")
