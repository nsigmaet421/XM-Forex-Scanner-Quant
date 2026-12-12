import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent

ml_code = '''# Fase 3: Filtro de Machine Learning (Meta-Labeling con Random Forest en CPU)
# Entrena EXCLUSIVAMENTE con datos In-Sample (pasado) para filtrar Out-of-Sample y Vivo.
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from .settings import ROOT

MODEL_PATH = ROOT / "data" / "ml_meta_model.joblib"
FEATURE_COLS = ["adx", "rsi", "zscore", "atr_ratio", "dist_ema20", "dist_ema200", "hour", "is_buy"]

def extract_ml_features(feats, direction="BUY", ts=None):
    c = float(feats.get("close", 0.0))
    e20 = float(feats.get("ema20", c))
    e200 = float(feats.get("ema200", c))
    a = max(1e-12, float(feats.get("atr", 1.0)))
    is_buy = 1.0 if direction == "BUY" else 0.0
    dist_e20 = (c - e20) / a if direction == "BUY" else (e20 - c) / a
    dist_e200 = (c - e200) / a if direction == "BUY" else (e200 - c) / a
    hour = float(pd.Timestamp(ts).hour) if ts is not None else 12.0
    return {
        "adx": float(feats.get("adx", 25.0)),
        "rsi": float(feats.get("rsi", 50.0)),
        "zscore": float(feats.get("zscore", 0.0)),
        "atr_ratio": float(feats.get("atr_ratio", 1.0)),
        "dist_ema20": dist_e20,
        "dist_ema200": dist_e200,
        "hour": hour,
        "is_buy": is_buy,
    }

def train_meta_model(df_samples, save=True):
    if df_samples is None or len(df_samples) < 40:
        return None
    X = df_samples[FEATURE_COLS].fillna(0.0).to_numpy(dtype=float)
    y = (df_samples["pnl_mxn"].to_numpy(dtype=float) > 0.0).astype(int)
    if len(np.unique(y)) < 2:
        return None
    clf = RandomForestClassifier(
        n_estimators=200,
        max_depth=4,
        min_samples_leaf=8,
        random_state=42,
        n_jobs=-1
    )
    clf.fit(X, y)
    if save:
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(clf, MODEL_PATH)
    return clf

def predict_win_prob(clf, feat_dict):
    if clf is None:
        if MODEL_PATH.exists():
            clf = joblib.load(MODEL_PATH)
        else:
            return 1.0
    x = np.array([[float(feat_dict.get(k, 0.0)) for k in FEATURE_COLS]], dtype=float)
    return float(clf.predict_proba(x)[0][1])
'''
(ROOT / "xm_forex" / "ml_filter.py").write_text(ml_code, encoding="utf-8")

# 3. Agregar parametros ML a config.json
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["strategy"]["use_ml_filter"] = True
cfg["strategy"]["ml_min_prob"] = 0.44
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

# 4. Integrar entrenamiento In-Sample y filtrado en validate.py y main.py
p_val = ROOT / "xm_forex" / "validate.py"
val_code = p_val.read_text(encoding="utf-8")
if "ml_filter" not in val_code:
    val_code = val_code.replace(
        "from .backtest import run_portfolio_backtest",
        "from .backtest import run_portfolio_backtest, build_features\nfrom .ml_filter import extract_ml_features, train_meta_model, predict_win_prob\nfrom .decide import decide"
    )
    ml_hook = '''    portfolio = run_portfolio_backtest(
        list(frames.keys()), frames, usdmxn, cfg=cfg,
        fast_interval=tf_fast, slow_interval=tf_slow
    )'''
    ml_replacement = '''    # Entrenar Meta-Modelo ML solo con datos In-Sample (primer 70%) para evitar look-ahead
    if cfg.get("strategy", {}).get("use_ml_filter", False):
        cfg_raw = copy.deepcopy(cfg)
        cfg_raw["strategy"]["use_ml_filter"] = False
        raw_port = run_portfolio_backtest(list(frames.keys()), frames, usdmxn, cfg=cfg_raw, fast_interval=tf_fast, slow_interval=tf_slow)
        rt = raw_port["trades"]
        if len(rt) >= 60:
            t_col = pd.to_datetime(rt["exit_ts"], utc=True)
            cut_ts = t_col.quantile(1.0 - test_frac)
            in_t = rt[t_col < cut_ts].copy()
            # Reconstruir features por trade In-Sample
            feat_map = {}
            for p_name, (df_f, df_s) in frames.items():
                fm = build_features(p_name, df_f, df_s, cfg_raw, tf_fast, tf_slow)
                for idx_r in range(len(fm) - 1):
                    ts_next = str(fm.iloc[idx_r + 1]["datetime"])
                    row_r = fm.iloc[idx_r]
                    f_dict = {
                        "close": row_r["close"], "ema20": row_r["ema_fast"],
                        "ema200": row_r.get("ema200", row_r["close"]), "atr": row_r["atr"],
                        "atr_ratio": row_r.get("atr_ratio", 1.0), "adx": row_r.get("adx", 25.0),
                        "rsi": row_r["rsi"], "zscore": row_r.get("zscore", 0.0)
                    }
                    feat_map[(p_name, ts_next)] = f_dict
            rows_ml = []
            for _, tr in in_t.iterrows():
                fd = feat_map.get((tr["pair"], str(tr["entry_ts"])))
                if fd:
                    ex = extract_ml_features(fd, tr["direction"], tr["entry_ts"])
                    ex["pnl_mxn"] = float(tr["pnl_mxn"])
                    rows_ml.append(ex)
            if len(rows_ml) >= 40:
                clf = train_meta_model(pd.DataFrame(rows_ml), save=True)
                if clf is not None:
                    print("   [ML Meta-Labeling] Modelo Random Forest entrenado con " + str(len(rows_ml)) + " trades In-Sample.")

    portfolio = run_portfolio_backtest(
        list(frames.keys()), frames, usdmxn, cfg=cfg,
        fast_interval=tf_fast, slow_interval=tf_slow
    )'''
    val_code = val_code.replace(ml_hook, ml_replacement)
    p_val.write_text(val_code, encoding="utf-8")

# 5. Conectar filtro ML en backtest.py y main.py
p_bt = ROOT / "xm_forex" / "backtest.py"
bt_code = p_bt.read_text(encoding="utf-8")
if "predict_win_prob" not in bt_code:
    bt_code = bt_code.replace(
        "from .decide import decide",
        "from .decide import decide\nfrom .ml_filter import extract_ml_features, predict_win_prob"
    )
    old_sig = '''            sig = decide(pair, feats_row, cfg)
            stats["signals"] += 1

            if sig["direction"] not in ("BUY", "SELL") or sig["blocks"]:
                continue'''
    new_sig = '''            sig = decide(pair, feats_row, cfg)
            stats["signals"] += 1

            if sig["direction"] not in ("BUY", "SELL") or sig["blocks"]:
                continue

            if cfg.get("strategy", {}).get("use_ml_filter", False):
                prob = predict_win_prob(None, extract_ml_features(feats_row, sig["direction"], ts))
                if prob < float(cfg["strategy"].get("ml_min_prob", 0.44)):
                    continue'''
    bt_code = bt_code.replace(old_sig, new_sig)
    p_bt.write_text(bt_code, encoding="utf-8")

p_main = ROOT / "main.py"
m_code = p_main.read_text(encoding="utf-8")
if "predict_win_prob" not in m_code:
    m_code = m_code.replace(
        "from xm_forex import db, data, strategy, simulator, risk, notify, history",
        "from xm_forex import db, data, strategy, simulator, risk, notify, history\nfrom xm_forex.ml_filter import extract_ml_features, predict_win_prob"
    )
    old_m = '''        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"]:'''
    new_m = '''        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"] and CFG.get("strategy", {}).get("use_ml_filter", False):
            prob = predict_win_prob(None, extract_ml_features(sig, sig["direction"]))
            sig["reasons"].append("ML_prob=" + format(prob * 100.0, ".1f") + "%")
            if prob < float(CFG["strategy"].get("ml_min_prob", 0.44)):
                sig["blocks"].append("filtro IA probabilidad baja (" + format(prob * 100.0, ".1f") + "%)")

        if sig["direction"] in ("BUY", "SELL") and not sig["blocks"]:'''
    m_code = m_code.replace(old_m, new_m)
    p_main.write_text(m_code, encoding="utf-8")

print("FASE 3 INSTALADA: Filtro de Machine Learning (Meta-Labeling Random Forest) activo.")
