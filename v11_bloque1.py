import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Respaldo automatico versionado de v10.0
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v10.0_backup_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(ROOT / "config.json", backup_dir / "config.json")
for fname in ("main.py", "escaner_multi.py"):
    if (ROOT / fname).exists():
        shutil.copy2(ROOT / fname, backup_dir / fname)
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Version 10.0 asegurada en: {backup_dir}")

# 2. Crear modulo xm_forex/ml_exit.py (Clasificador ML de Salidas Dinamicas)
ml_exit_code = '''# Modulo v11.0: Clasificador ML de Continuacion / Cierre Anticipado (Regresion Logistica)
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .settings import ROOT

EXIT_MODEL_PATH = ROOT / "data" / "ml_exit_model.joblib"
_CACHED_EXIT_CLF = None

def train_exit_model(trades_df, feat_map):
    global _CACHED_EXIT_CLF
    if trades_df is None or len(trades_df) < 30:
        return None
    X, y = [], []
    for _, tr in trades_df.iterrows():
        pair = tr["pair"]
        if pair not in feat_map:
            continue
        fm = feat_map[pair]
        sub = fm[(fm["datetime"] > pd.to_datetime(tr["entry_ts"])) & (fm["datetime"] < pd.to_datetime(tr["exit_ts"]))]
        if len(sub) < 2:
            continue
        won = 1 if float(tr["pnl_mxn"]) > 0 else 0
        # Distancia inicial real basada en ATR (evita distorsion si SL se movio a Break-Even)
        for step_i, (_, row) in enumerate(sub.iloc[:-1].iterrows()):
            atr_v = max(1e-9, float(row.get("atr", 1.0)))
            init_r_dist = 2.2 * atr_v
            r_m = ((row["close"] - tr["entry"]) if tr["direction"] == "BUY" else (tr["entry"] - row["close"])) / init_r_dist
            k_d = (row["kalman_vel"] if tr["direction"] == "BUY" else -row["kalman_vel"]) / atr_v
            X.append([r_m, k_d, float(row.get("hurst", 0.5)), float(row.get("entropy", 0.8)), float(row.get("adx", 25.0)), min(20, step_i)])
            y.append(won)
    if len(X) < 50 or len(np.unique(y)) < 2:
        return None
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=500, random_state=42))
    clf.fit(np.array(X), np.array(y))
    EXIT_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(clf, EXIT_MODEL_PATH)
    _CACHED_EXIT_CLF = clf
    return clf

def should_close_early(trade_row, latest_feats):
    global _CACHED_EXIT_CLF
    if _CACHED_EXIT_CLF is None and EXIT_MODEL_PATH.exists():
        _CACHED_EXIT_CLF = joblib.load(EXIT_MODEL_PATH)
    if _CACHED_EXIT_CLF is None:
        return False, 1.0, 0.0
    atr_v = max(1e-9, float(latest_feats.get("atr", 1.0)))
    init_r_dist = 2.2 * atr_v
    c = float(latest_feats.get("close", trade_row["entry"]))
    r_m = ((c - float(trade_row["entry"])) if trade_row["direction"] == "BUY" else (float(trade_row["entry"]) - c)) / init_r_dist
    if r_m < 0.85:
        return False, 1.0, r_m
    k_d = (float(latest_feats.get("kalman_vel", 0.0)) if trade_row["direction"] == "BUY" else -float(latest_feats.get("kalman_vel", 0.0))) / atr_v
    x_now = np.array([[r_m, k_d, float(latest_feats.get("hurst", 0.5)), float(latest_feats.get("entropy", 0.8)), float(latest_feats.get("adx", 25.0)), 3]])
    prob_cont = float(_CACHED_EXIT_CLF.predict_proba(x_now)[0][1])
    return (prob_cont < 0.36), prob_cont, r_m
'''
(ROOT / "xm_forex" / "ml_exit.py").write_text(ml_exit_code, encoding="utf-8")
print("[BLOQUE 1 v11.0 OK] Modulo xm_forex/ml_exit.py creado.")
