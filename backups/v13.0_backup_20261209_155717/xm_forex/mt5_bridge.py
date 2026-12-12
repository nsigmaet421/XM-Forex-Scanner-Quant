import json
import os
import time
from pathlib import Path

COMMON_DIR = Path(os.environ.get("APPDATA", "")) / "MetaQuotes" / "Terminal" / "Common" / "Files"
ORDER_FILE = COMMON_DIR / "xm_ordenes.json"

def export_order_to_mt5(sig, signal_id, demo_scale=0.01):
    COMMON_DIR.mkdir(parents=True, exist_ok=True)
    lot_mt5 = max(0.01, round(float(sig["lot"]) * float(demo_scale), 2))
    payload = {
        "id": int(signal_id),
        "action": "OPEN",
        "symbol_base": sig["pair"].replace("/", ""),
        "direction": sig["direction"],
        "lot": lot_mt5,
        "sl": round(float(sig["sl"]), 5),
        "tp": round(float(sig["tp1"]), 5),
        "comment": f"XM_Scanner_{signal_id}"
    }
    ORDER_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(ORDER_FILE), lot_mt5

def export_close_to_mt5(pair, signal_id):
    COMMON_DIR.mkdir(parents=True, exist_ok=True)
    cmd_id = int(time.time())
    payload = {
        "id": cmd_id,
        "action": "CLOSE_EARLY",
        "symbol_base": pair.replace("/", ""),
        "direction": "CLOSE",
        "lot": 0.0,
        "sl": 0.0,
        "tp": 0.0,
        "comment": f"XM_Scanner_{signal_id}"
    }
    ORDER_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(ORDER_FILE)
