from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Agregar Criterio de Kelly Fraccionario (0.25x Kelly acotado entre 0.5% y 1.5%) en risk.py
p_risk = ROOT / "xm_forex" / "risk.py"
r_code = p_risk.read_text(encoding="utf-8")
if "def kelly_risk_pct(" not in r_code:
    kelly_fn = '''

def kelly_risk_pct(default_pct=1.0):
    from . import db
    closed = db.closed_trades(limit=40)
    if len(closed) < 15:
        return float(default_pct)
    pnls = [float(t["pnl_mxn"] or 0.0) for t in closed]
    wins = [x for x in pnls if x > 0]
    losses = [-x for x in pnls if x < 0]
    if not wins or not losses:
        return float(default_pct)
    w = len(wins) / len(pnls)
    r_ratio = (sum(wins) / len(wins)) / (sum(losses) / len(losses))
    kelly = w - ((1.0 - w) / max(0.1, r_ratio))
    # Kelly fraccionario (25%) acotado entre 0.5% y 1.5%
    frac_kelly_pct = (kelly * 0.25) * 100.0
    return max(0.5, min(1.5, frac_kelly_pct))
'''
    r_code = r_code.replace(
        'risk_mxn = float(balance) * float(r["risk_per_trade_pct"]) / 100.0',
        'eff_pct = kelly_risk_pct(float(r["risk_per_trade_pct"]))\n    risk_mxn = float(balance) * eff_pct / 100.0'
    ) + kelly_fn
    p_risk.write_text(r_code, encoding="utf-8")

# 2. Agregar Reentrenamiento Automatico de ML en main.py cada 30 dias
p_main = ROOT / "main.py"
m_code = p_main.read_text(encoding="utf-8")
if "MODEL_PATH" not in m_code:
    retrain_hook = '''    from xm_forex.ml_filter import MODEL_PATH
    if CFG.get("strategy", {}).get("use_ml_filter", False):
        need_retrain = (not MODEL_PATH.exists()) or ((pd.Timestamp.now(tz="UTC").timestamp() - MODEL_PATH.stat().st_mtime) > 30 * 86400)
        if need_retrain:
            import subprocess, sys
            print("[ML Online] Reentrenando modelo con historial reciente...")
            subprocess.run([sys.executable, "run_etapa5.py", "--no-report", "--paths", "100"], check=False)
'''
    m_code = m_code.replace("    db.init_db()\n", "    db.init_db()\n" + retrain_hook)
    p_main.write_text(m_code, encoding="utf-8")

print("OK Criterio de Kelly Fraccionario + Reentrenamiento Rodante ML instalados.")
