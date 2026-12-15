import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
import csv, time
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd
import MetaTrader5 as mt5
from bot_sprint_20x_six_sigma import evaluar_celula_dual, evaluar_canales_m5_m30, MAGIC_20X

def evaluar_canales_gen2_015():
    ahora = datetime.now(timezone.utc)
    if not (1 <= ahora.isoweekday() <= 3):
        return None, 0, "", 0.0, 0, 1.0
    # Canal H1 Complementario (11-17 UTC Oro, 07-12 UTC Yen)
    for sym_b, h_ini, h_fin, min_atr_p, sp_base in [("GOLD#", 11, 17, 30.0, 2.00), ("USDJPY#", 7, 12, 18.0, 1.25)]:
        if not (h_ini <= ahora.hour < h_fin):
            continue
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        info = mt5.symbol_info(sym)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 1, 220)
        if not info or rates is None or len(rates) < 210:
            continue
        df = pd.DataFrame(rates)
        cl, hi, lo = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float)
        pip_sz = float(info.point) * 10.0
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        if (atr14 / pip_sz) < min_atr_p or (sp_base * pip_sz) / max(1e-9, atr14) > 0.11 or (atr14 / max(1e-9, atr60)) <= 1.15:
            continue
        ef, es, e200 = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1]), float(cl.ewm(span=200).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        ker = float((cl - cl.shift(10)).abs().iloc[-1] / max(1e-9, (cl - cl.shift(1)).abs().rolling(10).sum().iloc[-1]))
        if snr < 0.85 or ker < 0.30:
            continue
        max_24h, min_24h = float(hi.iloc[-25:-1].max()), float(lo.iloc[-25:-1].min())
        c_last = float(cl.iloc[-1])
        sig = 1 if (ef > es and c_last > e200 and c_last > max_24h) else (-1 if (ef < es and c_last < e200 and c_last < min_24h) else 0)
        if sig != 0:
            return sym, sig, "GEN2_015_H1_COMP", atr14, int(df["time"].iloc[-1]), 1.35

    # Canal M5 Continuacion Six Sigma (08-11 UTC Oro, 14-16 UTC Yen, KER>=0.50, SNR>=1.25)
    for sym_b, h_ini, h_fin, min_atr_p, sp_base in [("GOLD#", 8, 11, 9.0, 2.00), ("USDJPY#", 14, 16, 5.5, 1.25)]:
        if not (h_ini <= ahora.hour < h_fin):
            continue
        sym = sym_b if mt5.symbol_info(sym_b) else sym_b.replace("#", "")
        info = mt5.symbol_info(sym)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M5, 1, 620)
        if not info or rates is None or len(rates) < 610:
            continue
        df = pd.DataFrame(rates)
        cl, hi, lo = df["close"].astype(float), df["high"].astype(float), df["low"].astype(float)
        pip_sz = float(info.point) * 10.0
        tr = np.maximum(hi - lo, np.maximum((hi - cl.shift(1)).abs(), (lo - cl.shift(1)).abs()))
        atr14 = float(tr.rolling(14).mean().iloc[-1])
        atr60 = float(tr.rolling(60).mean().iloc[-1])
        if (atr14 / pip_sz) < min_atr_p or (sp_base * pip_sz) / max(1e-9, atr14) > 0.13 or (atr14 / max(1e-9, atr60)) <= 1.25:
            continue
        ef, es = float(cl.ewm(span=20).mean().iloc[-1]), float(cl.ewm(span=50).mean().iloc[-1])
        e60, e150, e600 = float(cl.ewm(span=60).mean().iloc[-1]), float(cl.ewm(span=150).mean().iloc[-1]), float(cl.ewm(span=600).mean().iloc[-1])
        snr = abs(ef - es) / max(1e-9, float(cl.diff().rolling(20).std().iloc[-1]))
        ker = float((cl - cl.shift(10)).abs().iloc[-1] / max(1e-9, (cl - cl.shift(1)).abs().rolling(10).sum().iloc[-1]))
        if snr < 1.25 or ker < 0.50:
            continue
        max_2h, min_2h = float(hi.iloc[-25:-1].max()), float(lo.iloc[-25:-1].min())
        c_last = float(cl.iloc[-1])
        sig = 1 if (ef > es and e60 > e150 > e600 and c_last > max_2h) else (-1 if (ef < es and e60 < e150 < e600 and c_last < min_2h) else 0)
        if sig != 0:
            return sym, sig, "GEN2_015_M5_CONT_SS", atr14, int(df["time"].iloc[-1]), 1.68
    return None, 0, "", 0.0, 0, 1.0

def correr_shadow_gen2():
    if not mt5.initialize():
        print("[SHADOW GEN-2 015] Error iniciando MT5")
        return
    print("=== SHADOW MODE GEN-2 FUSION #015 (5-CANALES PARALELOS ORO || YEN) | SOLO LECTURA (0 ORDENES) ===")
    vistos = set()
    while True:
        try:
            pos = [p for p in (mt5.positions_get() or []) if p.magic == MAGIC_20X]
            activos_ocupados = {p.symbol for p in pos}
            for fn in (evaluar_celula_dual, evaluar_canales_m5_m30, evaluar_canales_gen2_015):
                sym, sig, motivo, atr, bar_ts, mult = fn()
                if sym and sig != 0 and (sym, bar_ts) not in vistos:
                    vistos.add((sym, bar_ts))
                    en_paralelo = (len(activos_ocupados) > 0 and sym not in activos_ocupados)
                    tag = "PARALELO_2DO_HILO" if en_paralelo else "HILO_PRIMARIO"
                    ts_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
                    print(f"[{ts_str}] [SHADOW GEN-2 #015 | {tag}] {sym} dir={sig:+d} motivo={motivo} mult={mult:.2f}x")
                    csv_p = Path("experimento_tiro_unico_500/bitacora_shadow_gen2.csv")
                    nuevo = not csv_p.exists()
                    with csv_p.open("a", newline="", encoding="utf-8") as f:
                        w = csv.writer(f)
                        if nuevo: w.writerow(["timestamp_utc", "hilo", "simbolo", "direccion", "motivo", "multiplicador"])
                        w.writerow([ts_str, tag, sym, sig, motivo, f"{mult:.2f}"])
            time.sleep(15)
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"[SHADOW ERR] {e}")
            time.sleep(15)
    mt5.shutdown()

if __name__ == "__main__":
    correr_shadow_gen2()
