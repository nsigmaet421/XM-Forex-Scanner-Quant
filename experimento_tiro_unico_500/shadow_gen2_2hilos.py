import time
from datetime import datetime, timezone
import MetaTrader5 as mt5
from bot_sprint_20x_six_sigma import evaluar_celula_dual, evaluar_canales_m5_m30, MAGIC_20X

def correr_shadow_gen2():
    if not mt5.initialize():
        print("[SHADOW GEN-2] Error iniciando MT5")
        return
    print("=== SHADOW MODE GEN-2 (BOVEDA PARALELA 2-HILOS ORO || YEN) | SOLO LECTURA (0 ORDENES) ===")
    vistos = set()
    while True:
        try:
            pos = [p for p in (mt5.positions_get() or []) if p.magic == MAGIC_20X]
            activos_ocupados = {p.symbol for p in pos}
            for fn in (evaluar_celula_dual, evaluar_canales_m5_m30):
                sym, sig, motivo, atr, bar_ts, mult = fn()
                if sym and sig != 0 and (sym, bar_ts) not in vistos:
                    vistos.add((sym, bar_ts))
                    en_paralelo = (len(activos_ocupados) > 0 and sym not in activos_ocupados)
                    tag = "PARALELO_2DO_HILO" if en_paralelo else "HILO_PRIMARIO"
                    ts_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
                    print(f"[{ts_str}] [SHADOW GEN-2 | {tag}] {sym} dir={sig:+d} motivo={motivo} mult={mult:.2f}x")
            time.sleep(15)
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"[SHADOW ERR] {e}")
            time.sleep(15)
    mt5.shutdown()

if __name__ == "__main__":
    correr_shadow_gen2()
