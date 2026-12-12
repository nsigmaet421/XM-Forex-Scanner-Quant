import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Respaldo automatico de v13.0
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v13.0_backup_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)

# 2. Agregar filtro de horas toxicas (00, 16, 20, 22 UTC) en decide.py y backtest.py
p_dec = ROOT / "xm_forex" / "decide.py"
dec = p_dec.read_text(encoding="utf-8")
if "blocked_hours_utc" not in dec:
    hook = '''    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out

    # Filtro Microestructura Horaria (Mapa de Calor Lab Final: evita rollover 00/20/22 y London Fix 16 UTC)
    hr_utc = feats.get("hour", None)
    if hr_utc is not None and int(hr_utc) in set(s.get("blocked_hours_utc", [0, 16, 20, 22])):
        out["blocks"].append("hora toxica / baja eficiencia UTC (" + str(int(hr_utc)) + ":00)")
        return out'''
    dec = dec.replace('''    if a <= 0 or c <= 0:
        out["blocks"].append("ATR o precio invalido")
        return out''', hook, 1)
    p_dec.write_text(dec, encoding="utf-8")

# 3. Asegurar que strategy.py y backtest.py pasen "hour" en feats
p_str = ROOT / "xm_forex" / "strategy.py"
st = p_str.read_text(encoding="utf-8")
if '"hour":' not in st:
    st = st.replace(
        '"liq_sweep": float(ind.liquidity_sweep(df_fast, int(s.get("swing_lookback", 20))).iloc[-1]),',
        '"liq_sweep": float(ind.liquidity_sweep(df_fast, int(s.get("swing_lookback", 20))).iloc[-1]),\n        "hour": int(pd.to_datetime(df_fast["datetime"].iloc[-1]).hour),'
    )
    p_str.write_text(st, encoding="utf-8")

p_bt = ROOT / "xm_forex" / "backtest.py"
bt = p_bt.read_text(encoding="utf-8")
if '"hour":' not in bt:
    bt = bt.replace(
        '"liq_sweep": float(row["liq_sweep"]) if not pd.isna(row["liq_sweep"]) else 0.0,',
        '"liq_sweep": float(row["liq_sweep"]) if not pd.isna(row["liq_sweep"]) else 0.0,\n                "hour": int(pd.to_datetime(row["datetime"]).hour),'
    )
    p_bt.write_text(bt, encoding="utf-8")

print("[v13.1 OK] Filtro de Horas Toxicas (00, 16, 20, 22 UTC) instalado con backup.")
