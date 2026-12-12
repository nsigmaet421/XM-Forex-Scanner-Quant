from pathlib import Path
from xm_forex.settings import load_config
from xm_forex import data, history, backtest
from xm_forex.ml_exit import train_exit_model

ROOT = Path(__file__).resolve().parent

# 1. Actualizar mt5_bridge.py para soportar ordenes de apertura ("OPEN") y cierre anticipado ("CLOSE_EARLY")
bridge_v11 = '''import json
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
'''
(ROOT / "xm_forex" / "mt5_bridge.py").write_text(bridge_v11, encoding="utf-8")

# 2. Conectar should_close_early en main.py cuando escanea posiciones abiertas
p_main = ROOT / "main.py"
m_code = p_main.read_text(encoding="utf-8")
if "should_close_early" not in m_code:
    m_code = m_code.replace(
        "from xm_forex.mt5_bridge import export_order_to_mt5",
        "from xm_forex.mt5_bridge import export_order_to_mt5, export_close_to_mt5\nfrom xm_forex.ml_exit import should_close_early"
    )
    old_loop = "        sig = strategy.analyze(pair, df_f, df_s, tf_fast, tf_slow)"
    new_loop = '''        sig = strategy.analyze(pair, df_f, df_s, tf_fast, tf_slow)
        for ot in db.open_trades():
            if ot["pair"] == pair:
                close_now, p_cont, r_m = should_close_early(ot, sig)
                if close_now:
                    c_px = float(sig.get("entry") or df_f["close"].iloc[-1])
                    simulator.close_trade(ot, c_px, f"ML_CLOSE_EARLY (R={r_m:.2f}, prob={p_cont:.2f})")
                    export_close_to_mt5(pair, ot["signal_id"])
                    print(f"   [ML Salida Anticipada] {pair} cerrado en +{r_m:.2f}R (prob cont={p_cont*100:.1f}%) -> enviado a MT5")'''
    m_code = m_code.replace(old_loop, new_loop, 1)
    p_main.write_text(m_code, encoding="utf-8")

# 3. Entrenar y guardar el modelo ml_exit_model.joblib con los 3 pares ganadores
cfg = load_config()
pairs = ["USD/JPY", "AUD/USD", "EUR/JPY"]
usdmxn, _ = data.usd_mxn()
frames = {p: (history.load_history(p, "4h"), history.load_history(p, "1day")) for p in pairs}
port = backtest.run_portfolio_backtest(pairs, frames, usdmxn, cfg=cfg, fast_interval="4h", slow_interval="1day")
feat_map = {p: backtest.build_features(p, frames[p][0], frames[p][1], cfg, "4h", "1day") for p in pairs}
clf = train_exit_model(port["trades"], feat_map)
print("[BLOQUE 2 v11.0 OK] Modelo ML de Salidas Dinamicas entrenado y conectado a main.py + puente MT5.")
