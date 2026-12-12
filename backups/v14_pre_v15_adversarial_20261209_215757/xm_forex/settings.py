# Rutas absolutas: escaner, backtest y panel usan EXACTAMENTE la misma DB.
# Soporta perfiles: mode = corto_plazo o mediano_plazo.
import json
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "config.json"
DB_PATH = ROOT / "data" / "forex_simulator.db"
HISTORY_DIR = ROOT / "data" / "history"
REPORTS_DIR = ROOT / "data" / "reports"
load_dotenv(ROOT / ".env")


def _clean(obj):
    # Sanea espacios en claves y valores (bug del config.json original).
    if isinstance(obj, dict):
        return {str(k).strip(): _clean(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_clean(v) for v in obj]
    if isinstance(obj, str):
        return obj.strip()
    return obj


def _deep_merge(base, overlay):
    for k, v in overlay.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _deep_merge(base[k], v)
        else:
            base[k] = v
    return base


def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = _clean(json.load(f))

    mode = cfg.get("mode", "mediano_plazo")
    profiles = cfg.get("profiles", {}) or {}
    if mode in profiles:
        _deep_merge(cfg, profiles[mode])

    cfg["mode"] = mode
    return cfg


CFG = load_config()
