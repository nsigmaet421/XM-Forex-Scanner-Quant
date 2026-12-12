import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent

bridge_code = '''# Puente MQL5: Exporta senales ACTIONABLE a la carpeta Common/Files de MetaTrader 5
import json
import os
from pathlib import Path

COMMON_DIR = Path(os.environ.get("APPDATA", "")) / "MetaQuotes" / "Terminal" / "Common" / "Files"
ORDER_FILE = COMMON_DIR / "xm_ordenes.json"

def export_order_to_mt5(sig, signal_id, demo_scale=0.01):
    # demo_scale=0.01 convierte lotes Micro (1,000) a Standard Demo (100,000)
    # Cambia demo_scale=1.0 cuando operes en cuenta Real Ultra Low Micro
    COMMON_DIR.mkdir(parents=True, exist_ok=True)
    lot_mt5 = max(0.01, round(float(sig["lot"]) * float(demo_scale), 2))
    payload = {
        "id": int(signal_id),
        "symbol_base": sig["pair"].replace("/", ""),
        "direction": sig["direction"],
        "lot": lot_mt5,
        "sl": round(float(sig["sl"]), 5),
        "tp": round(float(sig["tp1"]), 5),
        "comment": f"XM_Scanner_{signal_id}"
    }
    ORDER_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(ORDER_FILE), lot_mt5
'''
(ROOT / "xm_forex" / "mt5_bridge.py").write_text(bridge_code, encoding="utf-8")

p_main = ROOT / "main.py"
m_code = p_main.read_text(encoding="utf-8")
if "mt5_bridge" not in m_code:
    m_code = m_code.replace(
        "from xm_forex.news_shield import check_news_block",
        "from xm_forex.news_shield import check_news_block\nfrom xm_forex.mt5_bridge import export_order_to_mt5"
    )
    old_open = "            simulator.open_trade(sig, sid)"
    new_open = "            simulator.open_trade(sig, sid)\n            b_path, b_lot = export_order_to_mt5(sig, sid, demo_scale=0.01)\n            print(f'   [Puente MT5] Orden exportada ({b_lot} lotes Demo) -> {b_path}')"
    m_code = m_code.replace(old_open, new_open)
    p_main.write_text(m_code, encoding="utf-8")

print("OK Puente Python -> MetaTrader 5 (Common/Files/xm_ordenes.json) instalado.")
