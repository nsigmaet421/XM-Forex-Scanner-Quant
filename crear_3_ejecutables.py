from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 1. Crear orquestador multi-horizonte (escaner_multi.py) sin modificar main.py ni config.json
multi_code = '''# Orquestador Multi-Horizonte: Corto Plazo (1h/4h), Mediano Plazo (4h/1day) o Ambos.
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
        print("\\n==================== ESCANEO: SOLO CORTO PLAZO (1h / 4h) ====================")
        _apply_profile("corto_plazo")
        core_main.scan_once()
    elif modo == "mediano":
        print("\\n=================== ESCANEO: SOLO MEDIANO PLAZO (4h / 1day) ===================")
        _apply_profile("mediano_plazo")
        core_main.scan_once()
    elif modo == "ambos":
        print("\\n================ ESCANEO DUAL [1/2]: CORTO PLAZO (1h / 4h) ==================")
        _apply_profile("corto_plazo")
        core_main.scan_once()
        print("\\n================ ESCANEO DUAL [2/2]: MEDIANO PLAZO (4h / 1day) ==============")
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
            print("\\nMonitor detenido por el usuario.")
    else:
        run_cycle(args.modo)

if __name__ == "__main__":
    main()
'''
(ROOT / "escaner_multi.py").write_text(multi_code, encoding="utf-8")

# 2. Crear los 3 ejecutables (.bat) de doble clic en la carpeta raiz
bats = {
    "1_SOLO_CORTO_PLAZO.bat": '''@echo off
chcp 65001 >nul
cd /d "%~dp0"
title XM Scanner - SOLO CORTO PLAZO (1h / 4h)
echo ============================================================
echo   XM FOREX SCANNER - MODO: SOLO CORTO PLAZO (1h / 4h)
echo ============================================================
echo 1) Escaneo unico ahora mismo
echo 2) Monitor continuo (revisa cada 1 hora)
set /p op=Elige opcion (1 o 2): 
if "%op%"=="2" (
    py escaner_multi.py --modo corto --monitor
) else (
    py escaner_multi.py --modo corto --once
)
pause
''',
    "2_SOLO_MEDIANO_PLAZO.bat": '''@echo off
chcp 65001 >nul
cd /d "%~dp0"
title XM Scanner - SOLO MEDIANO PLAZO (4h / 1day)
echo ============================================================
echo   XM FOREX SCANNER - MODO: SOLO MEDIANO PLAZO (4h / 1day)
echo ============================================================
echo 1) Escaneo unico ahora mismo
echo 2) Monitor continuo (revisa cada 4 horas)
set /p op=Elige opcion (1 o 2): 
if "%op%"=="2" (
    py escaner_multi.py --modo mediano --monitor
) else (
    py escaner_multi.py --modo mediano --once
)
pause
''',
    "3_AMBOS_PLAZOS.bat": '''@echo off
chcp 65001 >nul
cd /d "%~dp0"
title XM Scanner - AMBOS PLAZOS (Corto + Mediano)
echo ============================================================
echo   XM FOREX SCANNER - MODO DUAL: CORTO + MEDIANO PLAZO
echo ============================================================
echo 1) Escaneo unico en ambos horizontes ahora mismo
echo 2) Monitor continuo dual (revisa cada 1 hora)
set /p op=Elige opcion (1 o 2): 
if "%op%"=="2" (
    py escaner_multi.py --modo ambos --monitor
) else (
    py escaner_multi.py --modo ambos --once
)
pause
'''
}

for fname, content in bats.items():
    (ROOT / fname).write_text(content, encoding="utf-8")
    print(f"Creado ejecutable: {fname}")

print("\nLISTO: Tus 3 ejecutables estan creados y config.json / main.py siguen intactos.")
