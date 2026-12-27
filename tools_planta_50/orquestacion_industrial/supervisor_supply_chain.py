"""
SUPERVISOR DE CADENA DE SUMINISTRO, PRESUPUESTO DE TOKENS (MRP) Y CONTENCION DE SHOCKS (ISO 22301)
Controla el inventario de tokens por proveedor/bolsa, regula el ritmo diario segun ventanas de reinicio Puebla
y activa Paro de Linea Preventivo (Line-Stop) ante caida critica de proveedores o tope de presupuesto.
"""
import json, time, urllib.request
from datetime import datetime
from pathlib import Path

COMBO_DIR = Path(r"C:\Users\net42\combo_router")
ESTADO_MRP = COMBO_DIR / "estado_presupuesto_mps.json"
CFG_PROVS = COMBO_DIR / "proveedores_extra.json"

# Inventario maestro inicial (330M bolsas unicas + 20.5M/dia renovables)
PRESUPUESTO_INICIAL = {
    "fase_actual": "FASE_1_CONSTRUCCION",
    "dia_campana": 1,
    "bolsas_restantes": {
        "inferdex": 100_000_000,      # Promo eco gratis hoy domingo 27 Dic hasta 18:00 h Puebla
        "dahl": 100_000_000,          # Caduca tras 7 dias sin uso (latido obligatorio)
        "100milionseek": 100_000_000, # Sin caducidad
        "xkiro_bono": 30_000_000      # Bono + recarga cada 12h
    },
    "tope_diario_fase1": {
        "bolsas_100m": 6_100_000,     # ~55M en 9 dias -> conserva 275M intactos para Fase II
        "renovables": 10_500_000      # De 20.5M/dia disponibles (APIsFreeLLM + Nara + xKiro + Crow + Uno)
    },
    "tope_diario_fase2": {
        "bolsas_100m": 13_100_000,    # 275M / 21 dias
        "renovables": 20_500_000
    },
    "consumo_hoy": {"fecha": "", "bolsas_100m": 0, "renovables": 0, "llamadas": 0},
    "ultimo_latido_dahl": 0.0
}

def cargar_estado_mrp() -> dict:
    hoy = datetime.now().strftime("%Y-%m-%d")
    est = json.loads(ESTADO_MRP.read_text(encoding="utf-8")) if ESTADO_MRP.exists() else json.loads(json.dumps(PRESUPUESTO_INICIAL))
    if est.get("consumo_hoy", {}).get("fecha") != hoy:
        est["consumo_hoy"] = {"fecha": hoy, "bolsas_100m": 0, "renovables": 0, "llamadas": 0}
        guardar_estado_mrp(est)
    return est

def guardar_estado_mrp(est: dict):
    ESTADO_MRP.write_text(json.dumps(est, indent=2, ensure_ascii=False), encoding="utf-8")

def registrar_consumo(provider_id: str, tokens_est: int):
    est = cargar_estado_mrp()
    est["consumo_hoy"]["llamadas"] += 1
    ahora = datetime.now()
    es_promo_inferdex = (provider_id == "inferdex_eco" and ahora.strftime("%Y-%m-%d") == "2026-12-27" and ahora.hour < 18)

    if provider_id.startswith("dahl"):
        est["ultimo_latido_dahl"] = time.time()
        est["bolsas_restantes"]["dahl"] = max(0, est["bolsas_restantes"]["dahl"] - tokens_est)
        est["consumo_hoy"]["bolsas_100m"] += tokens_est
    elif provider_id == "100milionseek":
        est["bolsas_restantes"]["100milionseek"] = max(0, est["bolsas_restantes"]["100milionseek"] - tokens_est)
        est["consumo_hoy"]["bolsas_100m"] += tokens_est
    elif provider_id.startswith("inferdex") and not es_promo_inferdex:
        est["bolsas_restantes"]["inferdex"] = max(0, est["bolsas_restantes"]["inferdex"] - tokens_est)
        est["consumo_hoy"]["bolsas_100m"] += tokens_est
    else:
        est["consumo_hoy"]["renovables"] += tokens_est
    guardar_estado_mrp(est)

def verificar_salud_suministro(min_carriles_verdes: int = 8) -> tuple[bool, str]:
    """
    Audita disponibilidad del router, presupuesto diario MRP y shock externo de proveedores.
    Si los carriles verdes caen bajo el umbral o se agota el tope diario, ordena PARO DE LINEA PREVENTIVO.
    """
    est = cargar_estado_mrp()
    fase = est.get("fase_actual", "FASE_1_CONSTRUCCION")
    topes = est["tope_diario_fase1"] if fase == "FASE_1_CONSTRUCCION" else est["tope_diario_fase2"]
    hoy_c = est["consumo_hoy"]

    if hoy_c["bolsas_100m"] >= topes["bolsas_100m"] and hoy_c["renovables"] >= topes["renovables"]:
        return False, f"LINE_STOP_PRESUPUESTO: Tope diario alcanzado ({hoy_c['bolsas_100m']:,} bolsa / {hoy_c['renovables']:,} renovable). Esperar reinicio 18:00 h."

    try:
        h = json.loads(urllib.request.urlopen("http://" + "127.0.0.1" + ":8318/health", timeout=4).read().decode("utf-8"))
        rutas = h.get("rutas", {})
        verdes = [k for k, v in rutas.items() if v.get("estado") == "VERDE_ACTIVO"]
        if len(verdes) < min_carriles_verdes:
            return False, f"LINE_STOP_SHOCK_PROVEEDORES: Solo {len(verdes)}/{len(rutas)} carriles verdes (minimo {min_carriles_verdes}). Enfriamiento preventivo activo."
        return True, f"SUPPLY_OK ({len(verdes)}/{len(rutas)} verdes | Bolsa hoy: {hoy_c['bolsas_100m']:,}/{topes['bolsas_100m']:,})"
    except Exception as ex:
        return False, f"LINE_STOP_ROUTER_CAIDO: Puerto 8318 inaccesible ({ex})."

if __name__ == "__main__":
    print(verificar_salud_suministro())
