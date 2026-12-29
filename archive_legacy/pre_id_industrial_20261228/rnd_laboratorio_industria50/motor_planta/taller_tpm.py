"""
TALLER DE MANTENIMIENTO PRODUCTIVO TOTAL (TPM ? PREVENTIVO, PREDICTIVO Y AUTO-REPARACION)
"""
import ast, json
from pathlib import Path

TPM_QUEUE = Path(r"C:\Users\net42\combo_router\cola_reparacion_tpm.json")

def encolar_fallo_tpm(cid: str, simbolo: str, codigo: str, error_msg: str):
    cola = json.loads(TPM_QUEUE.read_text(encoding="utf-8")) if TPM_QUEUE.exists() else []
    cola.append({"cid": cid, "simbolo": simbolo, "codigo": codigo, "error": error_msg[:300], "intentos": 0})
    TPM_QUEUE.write_text(json.dumps(cola[-20:], indent=2, ensure_ascii=False), encoding="utf-8")

def procesar_taller_tpm(despachar_fn, sumario: str) -> str:
    if not TPM_QUEUE.exists(): return "TPM: Cola limpia (0 fallos pendientes)."
    cola = json.loads(TPM_QUEUE.read_text(encoding="utf-8"))
    if not cola: return "TPM: Cola limpia (0 fallos pendientes)."
    item = cola.pop(0)
    item["intentos"] += 1
    p_rep = (
        f"Eres el INGENIERO DE MANTENIMIENTO TPM. Corrige este codigo ({item['cid']} para {item['simbolo']}, intento {item['intentos']}/3).\n"
        f"ERROR:\n{item['error']}\n\nCODIGO:\n```python\n{item['codigo']}\n```\n"
        "Devuelve SOLO el bloque ```python ... ``` corregido."
    )
    _, resp = despachar_fn(("codigo", "analisis"), p_rep, sumario)
    cod_fix = resp.split("```python", 1)[1].split("```", 1)[0].strip() if "```python" in resp else ""
    try:
        if "def generar_senal" not in cod_fix: raise ValueError("Falta def generar_senal")
        ast.parse(cod_fix)
        fix_dir = Path(r"C:\Users\net42\combo_router\incubadora_gen2\reparados_tpm")
        fix_dir.mkdir(parents=True, exist_ok=True)
        (fix_dir / f"{item['cid']}_fix.py").write_text(cod_fix, encoding="utf-8")
        TPM_QUEUE.write_text(json.dumps(cola, indent=2, ensure_ascii=False), encoding="utf-8")
        return f"TPM REPARADO OK: {item['cid']} tras {item['intentos']} intento(s)."
    except Exception as ex:
        item["error"] = str(ex)
        if item["intentos"] < 3:
            cola.append(item)
            res_msg = f"TPM RE-ENCOLADO: {item['cid']} ({item['intentos']}/3: {str(ex)[:60]})"
        else:
            res_msg = f"TPM SCRAP: {item['cid']} dado de baja tras 3 fallos."
        TPM_QUEUE.write_text(json.dumps(cola, indent=2, ensure_ascii=False), encoding="utf-8")
        return res_msg
