import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Agregar umbral de correlacion maxima en config.json
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["risk"]["max_pair_correlation"] = 0.75
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

# 2. Agregar calculo de correlacion dinamica en xm_forex/risk.py
p_risk = ROOT / "xm_forex" / "risk.py"
risk_code = p_risk.read_text(encoding="utf-8")
if "def check_correlation(" not in risk_code:
    risk_code += '''

def check_correlation(pair, open_pairs, frames_dict, window=50):
    import numpy as np
    if not open_pairs or pair not in frames_dict:
        return False, 0.0, None
    df_new = frames_dict[pair][0] if isinstance(frames_dict[pair], tuple) else frames_dict[pair]
    if df_new is None or len(df_new) < window + 2:
        return False, 0.0, None
    ret_new = df_new["close"].pct_change().dropna().tail(window).to_numpy(dtype=float)
    max_corr = 0.0
    worst_pair = None
    max_allowed = float(CFG.get("risk", {}).get("max_pair_correlation", 0.75))
    for op in open_pairs:
        if op == pair or op not in frames_dict:
            continue
        df_op = frames_dict[op][0] if isinstance(frames_dict[op], tuple) else frames_dict[op]
        if df_op is None or len(df_op) < window + 2:
            continue
        ret_op = df_op["close"].pct_change().dropna().tail(window).to_numpy(dtype=float)
        n = min(len(ret_new), len(ret_op))
        if n >= 20:
            c = abs(float(np.corrcoef(ret_new[-n:], ret_op[-n:])[0, 1]))
            if c > max_corr:
                max_corr = c
                worst_pair = op
    if max_corr > max_allowed:
        return True, max_corr, worst_pair
    return False, max_corr, worst_pair
'''
    p_risk.write_text(risk_code, encoding="utf-8")

# 3. Conectar check_correlation en main.py
p_main = ROOT / "main.py"
m_code = p_main.read_text(encoding="utf-8")
if "check_correlation" not in m_code:
    old_can = '''                    sig["blocks"] += simulator.can_open(pair, pos["margin_mxn"])'''
    new_can = '''                    sig["blocks"] += simulator.can_open(pair, pos["margin_mxn"])
                    open_p = [t["pair"] for t in db.open_trades()]
                    corr_blk, corr_val, corr_other = risk.check_correlation(pair, open_p, frames)
                    if corr_blk:
                        sig["blocks"].append(f"alta correlacion con {corr_other} (r={corr_val:.2f})")'''
    m_code = m_code.replace(old_can, new_can)
    p_main.write_text(m_code, encoding="utf-8")

print("OK Matriz de Correlacion Dinamica (Pearson 50 velas) instalada.")
