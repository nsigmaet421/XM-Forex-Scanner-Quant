import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Respaldo automatico de v11.0
ts_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_dir = ROOT / "backups" / f"v11.0_backup_{ts_tag}"
backup_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(ROOT / "escaner_multi.py", backup_dir / "escaner_multi.py")
shutil.copytree(ROOT / "xm_forex", backup_dir / "xm_forex", dirs_exist_ok=True)
print(f"[BACKUP OK] Version 11.0 guardada en: {backup_dir}")

# 2. Actualizar escaner_multi.py con Lazo Cerrado de Doble Frecuencia (Apertura 1h/4h + Vigilancia Activa 15 min)
multi_v12 = '''# Orquestador v12.0: Lazo Cerrado de Doble Frecuencia Sincronizada
# - Reloj 1 (Apertura): cada 1h (corto/ambos) o 4h (mediano) busca nuevas oportunidades.
# - Reloj 2 (Vigilancia Dinamica): cada 15 min re-evalua posiciones abiertas para modificar SL o cerrar por IA.
import argparse
import copy
import time
from xm_forex.settings import CFG, load_config
from xm_forex import db, data, strategy, simulator
from xm_forex.ml_exit import should_close_early
from xm_forex.mt5_bridge import export_close_to_mt5
import main as core_main

BASE_CFG = copy.deepcopy(load_config())
BEST_PAIRS = ["USD/JPY", "AUD/USD", "EUR/JPY"]

def _apply_profile(mode_name):
    cfg = copy.deepcopy(BASE_CFG)
    cfg["mode"] = mode_name
    prof = cfg.get("profiles", {}).get(mode_name, {})
    for sec in ("market", "risk", "strategy"):
        if sec in prof:
            cfg[sec].update(prof[sec])
    cfg["market"]["pairs"] = list(BEST_PAIRS)
    if mode_name == "corto_plazo":
        cfg["risk"]["max_open_positions"] = 1
        cfg["strategy"]["use_ml_filter"] = False
    else:
        cfg["risk"]["max_open_positions"] = 3
        cfg["strategy"]["use_ml_filter"] = True
    CFG.clear()
    CFG.update(cfg)

def run_full_scan(modo):
    if modo == "corto":
        print("\\n================ [RELOJ APERTURA] SOLO CORTO PLAZO (1h / 4h) ================")
        _apply_profile("corto_plazo")
        core_main.scan_once()
    elif modo == "mediano":
        print("\\n=============== [RELOJ APERTURA] SOLO MEDIANO PLAZO (4h / 1day) ===============")
        _apply_profile("mediano_plazo")
        core_main.scan_once()
    elif modo == "ambos":
        print("\\n============ [RELOJ APERTURA 1/2] CORTO PLAZO (1h / 4h) ==============")
        _apply_profile("corto_plazo")
        core_main.scan_once()
        print("\\n============ [RELOJ APERTURA 2/2] MEDIANO PLAZO (4h / 1day) ============")
        _apply_profile("mediano_plazo")
        core_main.scan_once()

def run_dynamic_reeval():
    # Re-evaluacion dinamica rapida cada 15 min sobre ordenes ya abiertas
    db.init_db()
    abiertas = db.open_trades()
    if not abiertas:
        return
    print(f"\\n--- [RELOJ DINAMICO 15m] Re-evaluando {len(abiertas)} posicion(es) abierta(s)... ---")
    for ot in abiertas:
        pair = ot["pair"]
        tf_f = ot.get("tf_fast") or "4h"
        tf_s = ot.get("tf_slow") or "1day"
        _apply_profile("corto_plazo" if tf_f == "1h" else "mediano_plazo")
        df_f = data.candles(pair, tf_f, 250)
        df_s = data.candles(pair, tf_s, 200)
        if len(df_f) < 60 or len(df_s) < 60:
            continue
        sig = strategy.analyze(pair, df_f, df_s, tf_f, tf_s)
        close_now, p_cont, r_m = should_close_early(ot, sig)
        c_px = float(sig.get("entry") or df_f["close"].iloc[-1])
        if close_now:
            simulator.close_trade(ot, c_px, f"ML_CLOSE_EARLY_15m (R={r_m:.2f}, prob={p_cont:.2f})")
            export_close_to_mt5(pair, ot["signal_id"])
            print(f"   [CAMBIO DE OPINION IA] {pair} cerrado en +{r_m:.2f}R (prob cont={p_cont*100:.1f}%) -> enviado a MT5")
        else:
            print(f"   [MANTENER] {pair} ({ot['direction']}) | Avance: {r_m:+.2f}R | Prob. continuacion IA: {p_cont*100:.1f}%")

def main():
    p = argparse.ArgumentParser(description="Escaner Multi-Plazo v12.0 Doble Frecuencia")
    p.add_argument("--modo", choices=["corto", "mediano", "ambos"], default="ambos")
    p.add_argument("--once", action="store_true")
    p.add_argument("--monitor", action="store_true")
    args = p.parse_args()

    open_interval = 3600 if args.modo in ("corto", "ambos") else 14400
    dyn_step = 900  # 15 minutos entre re-evaluaciones dinamicas

    if args.monitor:
        print(f"Monitor v12.0 activo [{args.modo.upper()}] | Apertura: {open_interval}s | Vigilancia Dinamica: 900s (15m)")
        last_open_scan = 0.0
        try:
            while True:
                now = time.time()
                if now - last_open_scan >= open_interval:
                    run_full_scan(args.modo)
                    last_open_scan = time.time()
                else:
                    run_dynamic_reeval()
                time.sleep(dyn_step)
        except KeyboardInterrupt:
            print("\\nMonitor detenido por el usuario.")
    else:
        run_full_scan(args.modo)
        run_dynamic_reeval()

if __name__ == "__main__":
    main()
'''
(ROOT / "escaner_multi.py").write_text(multi_v12, encoding="utf-8")
print("[v12.0 OK] Orquestador de Doble Frecuencia Sincronizada (Apertura 1h/4h + Vigilancia 15m) instalado.")
