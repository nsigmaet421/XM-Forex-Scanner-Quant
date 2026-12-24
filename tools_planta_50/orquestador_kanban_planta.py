"""
ORQUESTADOR KANBAN INDUSTRIA 5.0 (PUENTE PLANT MANAGER -> REPO GEN-1 v66.2)
Conecta el Pool LLM local (127.0.0.1:8318, WIP=3) con el Gemelo Digital ISO/APICS
sin interferir con experimento_tiro_unico_500/ (congelado en SDCA).
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import time
import urllib.request

ROUTER_URL = "http://127.0.0.1:8318/v1/chat/completions"
API_KEY_LOCAL = "combo-local"
REPO_DIR = Path(r"C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final")

def cargar_constitucion_corta() -> str:
    p_mando = REPO_DIR / "PROMPT_GERENTE_PLANTA_ISO.md"
    p_sum = REPO_DIR / "SUMARIO_ARQUITECTURA_KAIZEN.md"
    txt = ""
    if p_mando.exists():
        txt += p_mando.read_text(encoding="utf-8")[:3500] + "\n\n"
    if p_sum.exists():
        txt += p_sum.read_text(encoding="utf-8")[:2500]
    return txt

def despachar_tarjeta_kanban(tarjeta: dict, contexto_planta: str) -> dict:
    depto = tarjeta.get("departamento", "rapido")
    mision = tarjeta.get("mision", "")
    tid = tarjeta.get("id", "T-00")
    t0 = time.perf_counter()

    payload = {
        "model": depto,
        "messages": [
            {"role": "system", "content": f"Eres un especialista del departamento '{depto}' bajo este Contrato de Planta ISO/APICS:\n{contexto_planta}\nResponde de forma ultra-concisa (maximo 8 lineas) sin sugerir trading bancario ni tocar codigo en SDCA."},
            {"role": "user", "content": mision},
        ],
        "temperature": 0.1,
    }
    req = urllib.request.Request(
        ROUTER_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY_LOCAL}", "X-Department": depto},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            out = data["choices"][0]["message"]["content"].strip()
            ms = round((time.perf_counter() - t0) * 1000, 1)
            return {"id": tid, "depto": depto, "ok": bool(out), "ms": ms, "salida": out or "[VACIO]"}
    except Exception as exc:
        ms = round((time.perf_counter() - t0) * 1000, 1)
        return {"id": tid, "depto": depto, "ok": False, "ms": ms, "salida": f"[ERROR: {exc}]"}

def ejecutar_lote_kanban(tarjetas: list, wip_max: int = 3) -> list:
    ctx = cargar_constitucion_corta()
    resultados = []
    with ThreadPoolExecutor(max_workers=wip_max) as pool:
        futuros = {pool.submit(despachar_tarjeta_kanban, t, ctx): t for t in tarjetas}
        for fut in as_completed(futuros):
            resultados.append(fut.result())
    resultados.sort(key=lambda x: x["id"])
    return resultados

if __name__ == "__main__":
    lote_prueba = [
        {"id": "K-01", "departamento": "rapido", "mision": "Confirma en 1 linea la version activa, apalancamiento XM y mediana a 20x."},
        {"id": "K-02", "departamento": "analisis", "mision": "Evalua bajo las 5 Cicatrices Empiricas por que esta prohibido operar los viernes."},
        {"id": "K-03", "departamento": "codigo", "mision": "Escribe solo la formula Python de normalizar_lote con truncamiento floor."},
    ]
    print("=== PRUEBA PILOTO PUENTE KANBAN INDUSTRIA 5.0 (WIP=3) ===")
    for r in ejecutar_lote_kanban(lote_prueba, wip_max=3):
        print(f"[{r['id']} | {r['depto']} | ok={r['ok']} | {r['ms']}ms] -> {r['salida'][:140]}...")
