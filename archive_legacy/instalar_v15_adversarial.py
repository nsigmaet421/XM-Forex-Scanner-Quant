import json, shutil, py_compile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Respaldo automatico previo
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v14_pre_v15_adversarial_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(ROOT / "config.json", backup_dir / "config.json")
shutil.copy2(ROOT / "escaner_multi.py", backup_dir / "escaner_multi.py")
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Respaldo v14.2 guardado en: {backup_dir}")

# 2. Actualizar config.json: ["USD/JPY", "USD/CHF"] + riesgo 0.85% + escudo viernes 16:00 UTC
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["market"]["pairs"] = ["USD/JPY", "USD/CHF"]
cfg["risk"]["risk_per_trade_pct"] = 0.85
cfg["risk"]["friday_cutoff_utc"] = 16
cfg["profiles"]["mediano_plazo"]["risk"]["risk_per_trade_pct"] = 0.85
cfg["profiles"]["corto_plazo"]["risk"]["risk_per_trade_pct"] = 0.65
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

# 3. Actualizar escaner_multi.py y auditoria_cientifica.py con ["USD/JPY", "USD/CHF"]
for fname in ("escaner_multi.py", "auditoria_cientifica.py"):
    fp = ROOT / fname
    if fp.exists():
        txt = fp.read_text(encoding="utf-8")
        txt = txt.replace('["USD/JPY", "CAD/JPY"]', '["USD/JPY", "USD/CHF"]')
        fp.write_text(txt, encoding="utf-8")

# 4. Inyectar Escudo Anti-Gap de Viernes (>= 16:00 UTC) en xm_forex/strategy.py
p_str = ROOT / "xm_forex" / "strategy.py"
st_txt = p_str.read_text(encoding="utf-8")
if "friday_cutoff_utc" not in st_txt:
    target = 'out = decide(pair, feats, cfg)'
    guard = '''# Escudo Anti-Gap de Fin de Semana (Viernes >= 16:00 UTC)
    cut_hr = int(cfg.get("risk", {}).get("friday_cutoff_utc", 16))
    last_dt = pd.to_datetime(df_fast["datetime"].iloc[-1], utc=True)
    out = decide(pair, feats, cfg)
    if last_dt.dayofweek == 4 and last_dt.hour >= cut_hr and out["direction"] in ("BUY", "SELL"):
        out["blocks"].append(f"Escudo Anti-Gap Viernes (>={cut_hr}:00 UTC)")'''
    st_txt = st_txt.replace(target, guard, 1)
    p_str.write_text(st_txt, encoding="utf-8")
py_compile.compile(str(p_str), doraise=True)
print("[v15.0 ADVERSARIAL-HARDENED OK] Cartera USD/JPY + USD/CHF, Riesgo 0.85% y Escudo Anti-Gap Viernes activos.")
