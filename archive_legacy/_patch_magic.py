from pathlib import Path

# simulator.py
p = Path("xm_forex/simulator.py")
txt = p.read_text(encoding="utf-8")
old = """                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        if _tm > 0 and initial_risk_dist > 0:
                            current_sl = max(current_sl, float(b["high"]) - (_tm / 2.2) * initial_risk_dist)"""
new = """                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        _sl_mult = float(CFG["strategy"].get("sl_atr_multiplier", 2.2))
                        if _tm > 0 and initial_risk_dist > 0 and _sl_mult > 0:
                            current_sl = max(current_sl, float(b["high"]) - (_tm / _sl_mult) * initial_risk_dist)"""
txt = txt.replace(old, new)

old2 = """                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        if _tm > 0 and initial_risk_dist > 0:
                            current_sl = min(current_sl, float(b["low"]) + (_tm / 2.2) * initial_risk_dist)"""
new2 = """                        _tm = float(CFG["risk"].get("trailing_atr_mult", 2.0))
                        _sl_mult = float(CFG["strategy"].get("sl_atr_multiplier", 2.2))
                        if _tm > 0 and initial_risk_dist > 0 and _sl_mult > 0:
                            current_sl = min(current_sl, float(b["low"]) + (_tm / _sl_mult) * initial_risk_dist)"""
txt = txt.replace(old2, new2)
p.write_text(txt, encoding="utf-8")
print("[OK] simulator: 2.2 -> sl_atr_multiplier de config")

# ml_exit.py
p2 = Path("xm_forex/ml_exit.py")
txt2 = p2.read_text(encoding="utf-8")
if "from .settings import ROOT" in txt2 and "from .settings import CFG" not in txt2:
    txt2 = txt2.replace("from .settings import ROOT", "from .settings import ROOT, CFG")
    print("[OK] ml_exit: anadido import CFG")
txt2 = txt2.replace("init_r_dist = 2.2 * atr_v",
                    "init_r_dist = float(CFG['strategy'].get('sl_atr_multiplier', 2.2)) * atr_v")
p2.write_text(txt2, encoding="utf-8")
print("[OK] ml_exit: 2.2 -> sl_atr_multiplier de config")

import py_compile
py_compile.compile("xm_forex/simulator.py", doraise=True)
py_compile.compile("xm_forex/ml_exit.py", doraise=True)
print("[OK] compilan")
