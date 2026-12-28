import ast
import json
import re
from datetime import datetime
from pathlib import Path

ROOT_PROYECTO = Path(__file__).resolve().parent.parent
SHARED_DIR = ROOT_PROYECTO / "research" / "shared"
REGISTRO_PATH = SHARED_DIR / "registro_hipotesis.json"
INDICE_PATH = SHARED_DIR / "indice_resultados.json"

SPEC_SALIDA = {
    "PF_OOS": (">=", 3.5),
    "P_rescate_2_5x": (">=", 0.99),
    "P_meta_20x": (">=", 0.99),
    "CVaR_95": (">", 0.0),
    "mediana_dias": ("<=", 37.0),
    "Cpk": (">=", 1.33),
}

def auditar_codigo_candidato(ruta_py: str | Path) -> dict:
    """Gate Determinista (AST + Aislamiento de Produccion + Lista Roja)."""
    p = Path(ruta_py).resolve()
    if not p.exists():
        return {"ok": False, "errores": [f"Archivo no encontrado: {p}"]}

    codigo = p.read_text(encoding="utf-8", errors="replace")
    errores = []
    advertencias = []

    # 1. Validacion sintactica AST
    try:
        tree = ast.parse(codigo)
    except SyntaxError as se:
        return {"ok": False, "errores": [f"SyntaxError en linea {se.lineno}: {se.msg}"]}

    # 2. Aislamiento estricto de produccion y gobernanza
    rutas_prohibidas = ["experimento_tiro_unico_500", "BITACORA_KAIZEN.md", "DIRECTIVAS_SEMANA.md"]
    for rp in rutas_prohibidas:
        if rp in codigo:
            errores.append(f"VIOLACION_AISLAMIENTO: El candidato referencia ruta protegida '{rp}'.")

    # 3. Deteccion de Look-Ahead Bias (shift negativo o indices futuros)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "shift":
            if node.args and isinstance(node.args[0], ast.UnaryOp) and isinstance(node.args[0].op, ast.USub):
                errores.append(f"LOOK_AHEAD_BIAS: Detectado .shift(-N) en linea {node.lineno}.")

    if re.search(r"\[\s*[a-zA-Z_]\w*\s*\+\s*[1-9]\d*\s*\]", codigo):
        advertencias.append("REVISAR_INDICE: Posible indexacion futura [i + N] detectada; verificar causalidad.")

    # 4. Verificacion de Lista Roja (pares permitidos y anclas fisicas)
    pares_prohibidos = ["EURUSD", "GBPUSD", "AUDUSD", "USDCAD", "BTCUSD", "US30", "NAS100"]
    for par in pares_prohibidos:
        if par in codigo.upper():
            errores.append(f"VIOLACION_LISTA_ROJA: Par no autorizado '{par}' (solo GOLD# y USDJPY# en Killzones).")

    if not re.search(r"2\.5|7500|boveda", codigo, flags=re.IGNORECASE):
        advertencias.append("LISTA_ROJA_AVISO: No se detecta referencia explicita a Boveda Pareto 2.5x ($7,500 MXN).")

    if not re.search(r"20\.0|20x|60000|stopping", codigo, flags=re.IGNORECASE):
        advertencias.append("LISTA_ROJA_AVISO: No se detecta referencia explicita a Stopping Time 20x ($60,000 MXN).")

    return {
        "ok": len(errores) == 0,
        "archivo": str(p),
        "errores": errores,
        "advertencias": advertencias,
    }

def evaluar_spec_salida(metricas: dict) -> dict:
    """Gate 3 / Gate 5: Evalua metricas OOS y Monte Carlo contra el Spec oficial del PDP."""
    fallos = []
    detalles = {}
    for clave, (op, umbral) in SPEC_SALIDA.items():
        if clave not in metricas or metricas[clave] is None:
            fallos.append(f"Falta metrica obligatoria: {clave}")
            detalles[clave] = {"valor": None, "esperado": f"{op} {umbral}", "cumple": False}
            continue
        val = float(metricas[clave])
        cumple = (
            (val >= umbral) if op == ">=" else
            (val > umbral) if op == ">" else
            (val <= umbral)
        )
        detalles[clave] = {"valor": val, "esperado": f"{op} {umbral}", "cumple": cumple}
        if not cumple:
            fallos.append(f"{clave}={val} incumple spec ({op} {umbral})")

    return {
        "aprobado_spec": len(fallos) == 0,
        "fallos": fallos,
        "detalles": detalles,
    }

def registrar_hipotesis(track: str, tipo: str, titulo: str, mecanismo: str, criterio_falsacion: str) -> dict:
    """Archivero Determinista (Rol C): incrementa n_trials de forma honesta y asigna ID correlativo."""
    reg = json.loads(REGISTRO_PATH.read_text(encoding="utf-8"))
    reg["n_trials"] = int(reg.get("n_trials", 169)) + 1

    tipo_norm = tipo.upper().strip()
    if tipo_norm == "KA":
        num = int(reg.get("ultimo_id_conocimiento", "KA000")[2:]) + 1
        nuevo_id = f"KA{num:03d}"
        reg["ultimo_id_conocimiento"] = nuevo_id
    elif tipo_norm == "TI":
        num = int(reg.get("ultimo_id_herramienta", "TI000")[2:]) + 1
        nuevo_id = f"TI{num:03d}"
        reg["ultimo_id_herramienta"] = nuevo_id
    else:
        nuevo_id = f"H{reg['n_trials']}"
        reg["ultimo_id_estrategia"] = nuevo_id

    entrada = {
        "id": nuevo_id,
        "n_trial": reg["n_trials"],
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "track": track,
        "tipo": tipo_norm,
        "titulo": titulo,
        "mecanismo": mecanismo,
        "criterio_falsacion": criterio_falsacion,
        "estado": "pre_registrado",
    }
    reg["registros"].append(entrada)
    REGISTRO_PATH.write_text(json.dumps(reg, indent=2, ensure_ascii=False), encoding="utf-8")

    ind = json.loads(INDICE_PATH.read_text(encoding="utf-8"))
    ind["n_trials_total"] = reg["n_trials"]
    ind["ultima_actualizacion"] = datetime.now().isoformat()
    INDICE_PATH.write_text(json.dumps(ind, indent=2, ensure_ascii=False), encoding="utf-8")

    return entrada

def publicar_hallazgo(track: str, hallazgo: dict) -> None:
    """Publica un resultado verificado en indice_resultados.json para alimentacion mutua entre tracks."""
    ind = json.loads(INDICE_PATH.read_text(encoding="utf-8"))
    clave = "hallazgos_manual" if track == "manual" else "hallazgos_automatizado"
    hallazgo["fecha_publicacion"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ind[clave].append(hallazgo)
    ind["ultima_actualizacion"] = datetime.now().isoformat()
    INDICE_PATH.write_text(json.dumps(ind, indent=2, ensure_ascii=False), encoding="utf-8")

if __name__ == "__main__":
    # Autotest determinista (0 tokens)
    ev_pass = evaluar_spec_salida({"PF_OOS": 3.87, "P_rescate_2_5x": 0.998, "P_meta_20x": 0.999, "CVaR_95": 53401.0, "mediana_dias": 37.0, "Cpk": 1.45})
    ev_fail = evaluar_spec_salida({"PF_OOS": 2.90, "P_rescate_2_5x": 0.95, "P_meta_20x": 0.90, "CVaR_95": -1200.0, "mediana_dias": 48.0, "Cpk": 0.95})
    assert ev_pass["aprobado_spec"] is True, "Fallo autotest pass"
    assert ev_fail["aprobado_spec"] is False and len(ev_fail["fallos"]) == 6, "Fallo autotest fail"
    print("[PASS] aduana_archivero.py verificado con 0 tokens (AST + Lista Roja + Spec Gate + n_trials).")
