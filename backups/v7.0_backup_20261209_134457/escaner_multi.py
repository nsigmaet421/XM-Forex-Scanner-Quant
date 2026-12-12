# Orquestador Multi-Horizonte: Corto Plazo (1h/4h), Mediano Plazo (4h/1day) o Ambos.
# Deja intactos config.json y main.py.
import argparse
import copy
import time
from xm_forex.settings import CFG, load_config
import main as core_main

BASE_CFG = copy.deepcopy(load_config())

def _apply_profile(mode_name):
    cfg = copy.deepcopy(BASE_CFG)
    cfg["mode"] = mode_name
    prof = cfg.get("profiles", {}).get(mode_name, {})
    for sec in ("market", "risk", "strategy"):
        if sec in prof:
            cfg[sec].update(prof[sec])

    if mode_name == "corto_plazo":
        # El modelo ML actual fue entrenado en 4h/1day; se apaga en 1h/4h para no distorsionar
        cfg["strategy"]["use_ml_filter"] = False
        cfg["market"]["scan_interval_seconds"] = 3600  # Escaneo cada 1 hora

    # Actualizar CFG en memoria para todos los modulos sin tocar config.json
    CFG.clear()
    CFG.update(cfg)

def run_cycle(modo):
    if modo == "corto":
        print("\n==================== ESCANEO: SOLO CORTO PLAZO (1h / 4h) ====================")
        _apply_profile("corto_plazo")
        core_main.scan_once()
    elif modo == "mediano":
        print("\n=================== ESCANEO: SOLO MEDIANO PLAZO (4h / 1day) ===================")
        _apply_profile("mediano_plazo")
        core_main.scan_once()
    elif modo == "ambos":
        print("\n================ ESCANEO DUAL [1/2]: CORTO PLAZO (1h / 4h) ==================")
        _apply_profile("corto_plazo")
        core_main.scan_once()
        print("\n================ ESCANEO DUAL [2/2]: MEDIANO PLAZO (4h / 1day) ==============")
        _apply_profile("mediano_plazo")
        core_main.scan_once()

def main():
    p = argparse.ArgumentParser(description="Escaner Multi-Plazo XM")
    p.add_argument("--modo", choices=["corto", "mediano", "ambos"], default="ambos")
    p.add_argument("--once", action="store_true", help="Un solo escaneo")
    p.add_argument("--monitor", action="store_true", help="Monitor continuo")
    args = p.parse_args()

    # Intervalo: 1 hora (3600s) si incluye corto plazo, 4 horas (14400s) si es solo mediano
    intervalo = 3600 if args.modo in ("corto", "ambos") else 14400

    if args.monitor:
        print(f"Monitor activo en modo [{args.modo.upper()}] cada {intervalo} s (Ctrl+C para detener)")
        try:
            while True:
                run_cycle(args.modo)
                time.sleep(intervalo)
        except KeyboardInterrupt:
            print("\nMonitor detenido por el usuario.")
    else:
        run_cycle(args.modo)

if __name__ == "__main__":
    main()
