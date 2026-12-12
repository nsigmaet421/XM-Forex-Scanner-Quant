from pathlib import Path

# Fix BGK: usar sqrt(horizon_min) no sqrt(horizon_min/60)
bgk_path = Path("xm_forex/first_passage_discrete.py")
bgk = bgk_path.read_text(encoding="utf-8")
bgk = bgk.replace(
    "    t = float(horizon_min) / 60.0\n    sigma_t = sigma_pips * np.sqrt(t)",
    "    t = float(horizon_min)\n    sigma_t = sigma_pips * np.sqrt(t)"
)
bgk = bgk.replace(
    "    z1 = (-sl_pips - mu_pips * t) / sigma_t\n    z2 = (-sl_pips + mu_pips * t) / sigma_t",
    "    z1 = (-sl_pips - mu_pips * t) / sigma_t\n    z2 = (-sl_pips + mu_pips * t) / sigma_t"
)
bgk_path.write_text(bgk, encoding="utf-8")

# Fix 3-estados: quitar multi_class
comp_path = Path("xm_forex/competing_risks.py")
comp = comp_path.read_text(encoding="utf-8")
comp = comp.replace(
    'LogisticRegression(C=0.2, max_iter=500, multi_class="multinomial")',
    'LogisticRegression(C=0.2, max_iter=500)'
)
comp_path.write_text(comp, encoding="utf-8")

import py_compile
py_compile.compile("xm_forex/first_passage_discrete.py", doraise=True)
py_compile.compile("xm_forex/competing_risks.py", doraise=True)
print("[OK] BGK y 3-estados corregidos")
