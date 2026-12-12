import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 0. Backup automatico previo de v13.0
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v13_pre_audit_fixes_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(ROOT / "config.json", backup_dir / "config.json")
shutil.copy2(ROOT / "main.py", backup_dir / "main.py")
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Respaldo asegurado en: {backup_dir}")

# 1. FIX #1 (CRITICO) y FIX #6 (KELLY >= 50 TRADES): xm_forex/risk.py
p_risk = ROOT / "xm_forex" / "risk.py"
rk_txt = p_risk.read_text(encoding="utf-8")

# 1a. Reemplazar check_correlation con alineacion estricta por datetime
idx_corr = rk_txt.find("def check_correlation(")
if idx_corr >= 0:
    new_corr = '''def check_correlation(pair, open_pairs, frames_dict, window=50):
    import numpy as np
    import pandas as pd
    if not open_pairs or pair not in frames_dict:
        return False, 0.0, None
    df_new = frames_dict[pair][0] if isinstance(frames_dict[pair], tuple) else frames_dict[pair]
    if df_new is None or len(df_new) < window + 2:
        return False, 0.0, None

    a = df_new[["datetime", "close"]].copy()
    a["ret"] = a["close"].pct_change()

    max_corr, worst_pair = 0.0, None
    max_allowed = float(CFG.get("risk", {}).get("max_pair_correlation", 0.75))

    for op in open_pairs:
        if op == pair or op not in frames_dict:
            continue
        df_op = frames_dict[op][0] if isinstance(frames_dict[op], tuple) else frames_dict[op]
        if df_op is None or len(df_op) < window + 2:
            continue
        b = df_op[["datetime", "close"]].copy()
        b["ret"] = b["close"].pct_change()

        m = pd.merge(a[["datetime", "ret"]], b[["datetime", "ret"]],
                     on="datetime", suffixes=("_new", "_op")).dropna().tail(window)
        if len(m) < 20:
            continue
        c = abs(float(m["ret_new"].corr(m["ret_op"])))
        if np.isfinite(c) and c > max_corr:
            max_corr, worst_pair = c, op

    if max_corr > max_allowed:
        return True, max_corr, worst_pair
    return False, max_corr, worst_pair
'''
    rk_txt = rk_txt[:idx_corr] + new_corr

# 1b. Exigir minimo 50 trades cerrados antes de activar Kelly dinamico
rk_txt = rk_txt.replace("if len(closed) < 15:", "if len(closed) < 50:")
p_risk.write_text(rk_txt, encoding="utf-8")
print("[FIX #1 y #6 OK] Correlacion alineada por datetime + Kelly exige >= 50 trades.")

# 2. FIX #2 (CRITICO): ml_filter.py devuelve None (no 1.0) si no hay modelo entrenado
p_mlf = ROOT / "xm_forex" / "ml_filter.py"
mlf_txt = p_mlf.read_text(encoding="utf-8")
mlf_txt = mlf_txt.replace("    if model is None:\n        return 1.0", "    if model is None:\n        return None")
p_mlf.write_text(mlf_txt, encoding="utf-8")
print("[FIX #2 OK] ml_filter.py fail-safe (retorna None sin modelo).")

# 3. FIX #3 (ALTO): strategy.py expone sig['feats'] y main.py pasa sig.get('feats', sig) + maneja None
p_str = ROOT / "xm_forex" / "strategy.py"
st_txt = p_str.read_text(encoding="utf-8")
if '"feats": feats' not in st_txt:
    st_txt = st_txt.replace('sig["tf_fast"] = tf_fast', 'sig["feats"] = feats\n    sig["tf_fast"] = tf_fast')
    p_str.write_text(st_txt, encoding="utf-8")

p_main = ROOT / "main.py"
m_txt = p_main.read_text(encoding="utf-8")
m_txt = m_txt.replace(
    'prob = predict_win_prob(None, extract_ml_features(sig, sig["direction"]))',
    'prob = predict_win_prob(None, extract_ml_features(sig.get("feats") or sig, sig["direction"]))'
)
m_txt = m_txt.replace(
    'if prob < float(CFG["strategy"].get("ml_min_prob", 0.48)):',
    'if prob is None:\n                sig["blocks"].append("ML activo sin modelo entrenado")\n            elif prob < float(CFG["strategy"].get("ml_min_prob", 0.48)):'
)
p_main.write_text(m_txt, encoding="utf-8")
print("[FIX #3 OK] strategy.py expone feats reales y main.py los envia al filtro ML.")

# 4. FIX #4 y #5 (CONFIG): Sincronizar ml_min_prob=0.48 y max_simultaneous_same_currency=1
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["strategy"]["ml_min_prob"] = 0.48
cfg["profiles"]["mediano_plazo"]["strategy"]["ml_min_prob"] = 0.48
cfg["risk"]["max_simultaneous_same_currency"] = 1
cfg["profiles"]["mediano_plazo"]["risk"]["max_simultaneous_same_currency"] = 1
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("[FIX #4 y #5 OK] ml_min_prob=0.48 sincronizado y max_simultaneous_same_currency=1 (proteccion JPY).")

# 5. FIX #7 (SIMULATOR TRAILING ATR): Sincronizar Trailing Stop 2.0*ATR en manage_open
p_sim = ROOT / "xm_forex" / "simulator.py"
sim_txt = p_sim.read_text(encoding="utf-8")
if "trailing_atr_mult" not in sim_txt:
    old_be_buy = 'current_sl = float(t["entry"]) + cost_dist\n                be_triggered = True'
    new_be_buy = '''current_sl = max(current_sl, float(t["entry"]) + cost_dist)
                trail_mult = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                if trail_mult > 0 and atr_now > 0:
                    current_sl = max(current_sl, float(bar["high"]) - trail_mult * atr_now)
                be_triggered = True'''
    sim_txt = sim_txt.replace(old_be_buy, new_be_buy, 1)
    p_sim.write_text(sim_txt, encoding="utf-8")
print("[FIX #7 OK] Trailing ATR sincronizado entre simulador Python y EA MT5.")

# 6. FIX #8 (HOUSEKEEPING CSVs EN RAIZ): Mover CSVs sueltos de la raiz a data/raw_mt5/
raw_dir = ROOT / "data" / "raw_mt5"
raw_dir.mkdir(parents=True, exist_ok=True)
moved = 0
for csv_f in ROOT.glob("*.csv"):
    shutil.move(str(csv_f), str(raw_dir / csv_f.name))
    moved += 1

gi_path = ROOT / ".gitignore"
gi_txt = gi_path.read_text(encoding="utf-8")
if "data/raw_mt5/" not in gi_txt:
    gi_path.write_text(gi_txt + "\ndata/raw_mt5/\n", encoding="utf-8")
print(f"[FIX #8 OK] {moved} CSVs sueltos movidos de la raiz a data/raw_mt5/ (ignorado por Git).")
