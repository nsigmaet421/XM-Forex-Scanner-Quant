import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Respaldo automatico de v8.2 antes de instalar v10.0
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v8.2_backup_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(ROOT / "config.json", backup_dir / "config.json")
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Version 8.2 asegurada en: {backup_dir}")

# 2. Integrar Piramidacion Antifragil vela por vela (sin look-ahead) en xm_forex/backtest.py
p_bt = ROOT / "xm_forex" / "backtest.py"
bt = p_bt.read_text(encoding="utf-8")

if "pyramided" not in bt:
    old_block = '''        # 1. Cerrar posiciones abiertas que toquen SL, TP1 o tiempo maximo.
        for pair in list(open_pos.keys()):
            pos = open_pos[pair]'''

    new_block = '''        # 1. Cerrar o piramidar posiciones abiertas (v10.0 Antifragil vela por vela)
        for pair in list(open_pos.keys()):
            pos = open_pos[pair]
            # Piramidacion Antifragil: si la orden ya supero +1.5x riesgo (en Break-Even) y sigue tendencia fractal
            if not pos.get("pyramided", False) and pos.get("init_risk", 0) > 0:
                hi_b = float(bar["high"])
                lo_b = float(bar["low"])
                k_v = float(bar.get("kalman_vel", 0.0)) if "kalman_vel" in bar and not pd.isna(bar["kalman_vel"]) else 0.0
                h_v = float(bar.get("hurst", 0.5)) if "hurst" in bar and not pd.isna(bar["hurst"]) else 0.5
                if pos["direction"] == "BUY" and hi_b >= pos["entry"] + 1.5 * pos["init_risk"] and k_v > 0 and h_v > 0.53:
                    pos["pyramided"] = True
                    pos["lot"] = round(pos["lot"] * 1.65, 2)
                    pos["sl"] = max(pos["sl"], pos["entry"] + 0.15 * pos["init_risk"])
                elif pos["direction"] == "SELL" and lo_b <= pos["entry"] - 1.5 * pos["init_risk"] and k_v < 0 and h_v > 0.53:
                    pos["pyramided"] = True
                    pos["lot"] = round(pos["lot"] * 1.65, 2)
                    pos["sl"] = min(pos["sl"], pos["entry"] - 0.15 * pos["init_risk"])'''

    bt = bt.replace(old_block, new_block)
    p_bt.write_text(bt, encoding="utf-8")
    print("[v10.0 OK] Piramidacion Antifragil sin look-ahead instalada en backtest.py.")
