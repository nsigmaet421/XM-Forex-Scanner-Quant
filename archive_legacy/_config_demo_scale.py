import json
from pathlib import Path

p = Path("config.json")
cfg = json.loads(p.read_text(encoding="utf-8"))

print("=== ESTADO ACTUAL DE demo_scale ===")
if "mt5" in cfg:
    print("CFG['mt5'] existe: " + str(cfg["mt5"]))
    print("demo_scale actual: " + str(cfg["mt5"].get("demo_scale", "NO DEFINIDO (default=0.01)")))
else:
    print("CFG['mt5'] NO EXISTE. El parche usa default=0.01 (lote minimo).")

print("")
print("=== QUE DEBERIA SER PARA FORWARD TEST REAL ===")
print("Para auditar el lote real de v15.1 en Demo: demo_scale = 1.0")
print("Para prueba minima (0.01 Micro): demo_scale = 0.01")
print("")
print("Recomendacion: 1.0 para ver el tamano de posicion real que v15.1 calcula.")
print("")
print("=== APLICAR CAMBIO (1.0) ===")
resp = input("Escribir 'SI' para poner demo_scale=1.0, o Enter para dejar como esta: ")
if resp.strip().upper() == "SI":
    if "mt5" not in cfg:
        cfg["mt5"] = {}
    cfg["mt5"]["demo_scale"] = 1.0
    cfg["mt5"]["note"] = "1.0 = lote real de v15.1 en Demo. 0.01 = prueba minima."
    p.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    print("[OK] demo_scale = 1.0 aplicado. v15.1 enviara el lote real a MT5.")
else:
    print("[SIN CAMBIO] demo_scale queda como esta.")
