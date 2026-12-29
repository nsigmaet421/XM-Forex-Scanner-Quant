import hashlib, json
from pathlib import Path
_CACHE_F = Path(r"C:\Users\net42\combo_router\cache_sha256_pool.json")
def _norm_hash(txt: str) -> str:
    return hashlib.sha256(' '.join(txt.lower().split()).encode('utf-8')).hexdigest()
def _cache_get(k):
    if _CACHE_F.exists():
        try: return json.loads(_CACHE_F.read_text(encoding="utf-8")).get(k)
        except Exception: pass
    return None
def _cache_set(k, v):
    d = {}
    if _CACHE_F.exists():
        try: d = json.loads(_CACHE_F.read_text(encoding="utf-8"))
        except Exception: pass
    d[k] = v
    if len(d) > 500: d = dict(list(d.items())[-400:])
    _CACHE_F.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")

from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import time
import urllib.request

ROUTER_URL = "http://" + "127.0.0.1" + chr(58) + "8318/v1/chat/completions"
API_KEY_LOCAL = "combo-local"
REPO_DIR = Path(r"C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final")

def cargar_constitucion_corta() -> str:
    partes = []
    for nombre, lim in [("PROMPT_GERENTE_PLANTA_ISO.md", 2600), ("MANUAL_OPERACION_ISO_APICS.md", 14000), ("SUMARIO_ARQUITECTURA_KAIZEN.md", 1800)]:
        p = REPO_DIR / nombre
        if p.exists():
            partes.append(p.read_text(encoding="utf-8")[:lim])
    return "\n\n".join(partes)

def _llamar_router(depto: str, mision: str, ctx: str, timeout_s: int = 35) -> str:
    payload = {
        "model": depto,
        "messages": [
            {"role": "system", "content": f"Eres especialista del departamento '{depto}' bajo este Contrato ISO/APICS:\n{ctx}\nNO intentes leer archivos de disco ni uses ingles; toda la verdad esta en el texto anterior. Si escribes codigo Python entrega el bloque completo sin truncar; si es analisis responde en espanol directo (maximo 8 lineas)."},
            {"role": "user", "content": mision},
        ],
        "temperature": 0.15,
    }
    req = urllib.request.Request(
        ROUTER_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY_LOCAL}", "X-Department": depto},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        msg = data.get("choices", [{}])[0].get("message", {})
        txt = (msg.get("content") or msg.get("reasoning_content") or "").strip()
        return txt

def despachar_tarjeta_kanban(tarjeta: dict, contexto_planta: str) -> dict:
    depto = tarjeta.get("departamento", "rapido")
    mision = tarjeta.get("mision", "")
    tid = tarjeta.get("id", "T-00")
    t0 = time.perf_counter()

    # Intento 1 en departamento asignado; si devuelve vacio/null o timeout, fallback inmediato a 'rapido' (tokenbom)
    for canal in (depto, "rapido"):
        try:
            out = _llamar_router(canal, mision, contexto_planta, timeout_s=30)
            if out:
                ms = round((time.perf_counter() - t0) * 1000, 1)
                tag = canal if canal == depto else f"{depto}->fallback:{canal}"
                return {"id": tid, "depto": tag, "ok": True, "ms": ms, "salida": out}
        except Exception:
            continue

    ms = round((time.perf_counter() - t0) * 1000, 1)
    return {"id": tid, "depto": depto, "ok": False, "ms": ms, "salida": "[FALLO TRAS REINTENTO]"}

def ejecutar_lote_kanban(tarjetas: list, wip_max: int = 2) -> list:
    ctx = cargar_constitucion_corta()
    resultados = []
    with ThreadPoolExecutor(max_workers=wip_max) as pool:
        futuros = {pool.submit(despachar_tarjeta_kanban, t, ctx): t for t in tarjetas}
        for fut in as_completed(futuros):
            resultados.append(fut.result())
    resultados.sort(key=lambda x: x["id"])
    return resultados



