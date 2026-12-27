"""
TALLER DE MANTENIMIENTO PRODUCTIVO TOTAL (TPM + JIDOKA CARRIL PROFUNDO 9x + ANDON GERENCIA)
"""
import json
from pathlib import Path
from jidoka_sandbox import construir_y_verificar_jidoka, COLA_PROFUNDA

TPM_QUEUE = Path(r"C:\Users\net42\combo_router\cola_reparacion_tpm.json")

def encolar_fallo_tpm(cid: str, simbolo: str, codigo: str, error_msg: str):
    cola = json.loads(TPM_QUEUE.read_text(encoding="utf-8")) if TPM_QUEUE.exists() else []
    cola.append({"cid": cid, "simbolo": simbolo, "codigo": codigo, "error": error_msg[:400], "intentos": 0})
    TPM_QUEUE.write_text(json.dumps(cola[-25:], indent=2, ensure_ascii=False), encoding="utf-8")

def procesar_taller_tpm(despachar_fn, sumario: str) -> str:
    # 1. Procesar primero la cola profunda de Jidoka (parches de construccion/mejora continua)
    if COLA_PROFUNDA.exists():
        c_prof = json.loads(COLA_PROFUNDA.read_text(encoding="utf-8"))
        if c_prof:
            tarea = c_prof.pop(0)
            COLA_PROFUNDA.write_text(json.dumps(c_prof, indent=2, ensure_ascii=False), encoding="utf-8")
            ok, msg = construir_y_verificar_jidoka(
                tarea_id=tarea["tarea_id"],
                codigo_inicial=tarea["codigo"],
                destino_final=Path(tarea["destino"]),
                despachar_fn=despachar_fn,
                contexto_ing=sumario,
                smoke_code=tarea.get("smoke_code", ""),
                es_carril_profundo=True
            )
            return f"TPM-JIDOKA PROFUNDO -> {msg}"

    # 2. Procesar cola de estrategias MT5 fallidas con ejecucion real en Sandbox
    if not TPM_QUEUE.exists(): return "TPM: Cola limpia (0 fallos pendientes)."
    cola = json.loads(TPM_QUEUE.read_text(encoding="utf-8"))
    if not cola: return "TPM: Cola limpia (0 fallos pendientes)."

    item = cola.pop(0)
    TPM_QUEUE.write_text(json.dumps(cola, indent=2, ensure_ascii=False), encoding="utf-8")
    fix_dir = Path(r"C:\Users\net42\combo_router\incubadora_gen2\reparados_tpm")
    smoke = "assert callable(getattr(mod, 'generar_senal', None)), 'Falta funcion generar_senal'"
    ok, msg = construir_y_verificar_jidoka(
        tarea_id=f"{item['cid']}_{item['simbolo'].replace('#','')}",
        codigo_inicial=item["codigo"],
        destino_final=fix_dir / f"{item['cid']}_fix.py",
        despachar_fn=despachar_fn,
        contexto_ing=f"Error original en {item['simbolo']}: {item['error']}\n{sumario}",
        smoke_code=smoke,
        es_carril_profundo=True
    )
    return f"TPM-MT5 -> {msg}"
