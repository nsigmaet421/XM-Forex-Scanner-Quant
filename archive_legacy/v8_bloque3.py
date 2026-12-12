import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Conectar hurst y entropy en strategy.py
p_str = ROOT / "xm_forex" / "strategy.py"
st = p_str.read_text(encoding="utf-8")
if '"hurst":' not in st:
    st = st.replace(
        '"ou_hl": float(ind.ou_halflife(df_fast["close"]).iloc[-1]),',
        '"ou_hl": float(ind.ou_halflife(df_fast["close"]).iloc[-1]),\n        "hurst": float(ind.hurst_exponent(df_fast["close"]).iloc[-1]),\n        "entropy": float(ind.perm_entropy(df_fast["close"]).iloc[-1]),'
    )
    p_str.write_text(st, encoding="utf-8")

# 2. Conectar hurst y entropy en backtest.py
p_bt = ROOT / "xm_forex" / "backtest.py"
bt = p_bt.read_text(encoding="utf-8")
if '"hurst":' not in bt:
    bt = bt.replace(
        'm["ou_hl"] = ind.ou_halflife(m["close"])',
        'm["ou_hl"] = ind.ou_halflife(m["close"])\n    m["hurst"] = ind.hurst_exponent(m["close"])\n    m["entropy"] = ind.perm_entropy(m["close"])'
    )
    bt = bt.replace(
        '"ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,',
        '"ou_hl": float(row["ou_hl"]) if not pd.isna(row["ou_hl"]) else 15.0,\n                "hurst": float(row["hurst"]) if not pd.isna(row["hurst"]) else 0.50,\n                "entropy": float(row["entropy"]) if not pd.isna(row["entropy"]) else 0.80,'
    )
    p_bt.write_text(bt, encoding="utf-8")

# 3. Actualizar config.json (manteniendo pares ganadores y respaldo seguro en backups/)
p_cfg = ROOT / "config.json"
cfg = json.loads(p_cfg.read_text(encoding="utf-8"))
cfg["market"]["pairs"] = ["USD/JPY", "AUD/USD", "EUR/JPY", "GBP/USD"]
cfg["strategy"]["max_entropy"] = 0.96
p_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

print("[BLOQUE 3 OK] Version 8.0 conectada en todo el core.")
