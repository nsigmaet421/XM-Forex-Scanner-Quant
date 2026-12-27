"""
ROUTER MULTI-PROVEEDOR INDUSTRIAL (LIMPIO v3.0 - ZERO BLOAT)
Enruta por especialidad departamental usando proveedores_extra.json con sem?foros RPM/RPS y cooldown autom?tico.
"""
import json, os, threading, time, urllib.error, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
PORT = 8318
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CFG_FILE = os.path.join(BASE_DIR, "proveedores_extra.json")
TEL_FILE = os.path.join(BASE_DIR, "pool_telemetria.jsonl")

SEMS = {
    "inferdex_eco": threading.Semaphore(1), "inferdex_1m": threading.Semaphore(2),
    "100milionseek": threading.Semaphore(2), "apisfreellm": threading.Semaphore(2),
    "nararouter_glm": threading.Semaphore(2), "nararouter_mistral": threading.Semaphore(2),
    "crowllm_ds": threading.Semaphore(1), "crowllm_glm": threading.Semaphore(1),
    "crowllm_minimax": threading.Semaphore(1), "unorouter_auto": threading.Semaphore(2),
}
MIN_GAP = {
    "100milionseek": 12.1, "nararouter_glm": 6.1, "nararouter_mistral": 6.1,
    "apisfreellm": 1.05, "crowllm_ds": 12.1, "crowllm_glm": 12.1, "crowllm_minimax": 12.1,
}
LAST_CALL = {}
COOLDOWN_UNTIL = {}
LOCK = threading.Lock()

def cargar_proveedores() -> list:
    if not os.path.exists(CFG_FILE):
        return []
    with open(CFG_FILE, "r", encoding="utf-8") as f:
        return [p for p in json.load(f).get("proveedores", []) if p.get("activo") and p.get("api_key") and p.get("base_url")]

def llamar_proveedor(pr: dict, body: dict) -> tuple[int, str]:
    pid = pr["id"]
    sem = SEMS.get(pid)
    if sem: sem.acquire()
    try:
        gap = MIN_GAP.get(pid, 0.0)
        if gap > 0:
            with LOCK:
                now = time.monotonic()
                wait = (LAST_CALL.get(pid, 0.0) + gap) - now
                if wait > 0: time.sleep(wait)
                LAST_CALL[pid] = time.monotonic()

        payload = {
            "model": pr["modelo"],
            "messages": body.get("messages", []),
            "max_tokens": min(int(body.get("max_tokens", 2048)), 4096),
            "temperature": body.get("temperature", 0.15),
        }
        req = urllib.request.Request(
            pr["base_url"].rstrip("/") + "/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            method="POST",
            headers={
                "Authorization": f"Bearer {pr['api_key'].strip()}",
                "Content-Type": "application/json; charset=utf-8",
                "User-Agent": "plant-router-v3/1.0",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")
    except Exception as ex:
        return 599, json.dumps({"error": str(ex)})
    finally:
        if sem: sem.release()

class Handler(BaseHTTPRequestHandler):
    def _json(self, code: int, txt: str):
        b = txt.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if self.path == "/health":
            provs = cargar_proveedores()
            rutas = {}
            now = time.time()
            for p in provs:
                cd = max(0, int(COOLDOWN_UNTIL.get(p["id"], 0) - now))
                rutas[p["id"]] = {"estado": "COOLDOWN" if cd > 0 else "VERDE_ACTIVO", "cooldown_s": cd, "rpm_aimd": 12.0}
            self._json(200, json.dumps({"status": "ok", "carriles_activos": len(provs), "rutas": rutas}))
            return
        self._json(404, '{"error":"not_found"}')

    def do_POST(self):
        if self.path != "/v1/chat/completions":
            self._json(404, '{"error":"not_found"}')
            return
        try:
            n = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(n).decode("utf-8", errors="replace"))
            dept = str(body.get("model", "analisis")).lower()
            provs = [p for p in cargar_proveedores() if dept in p.get("departamentos", [])]
            if not provs:
                provs = cargar_proveedores()

            now = time.time()
            attempts = []
            for pr in provs:
                pid = pr["id"]
                if COOLDOWN_UNTIL.get(pid, 0) > now:
                    attempts.append({"provider": pid, "status": "SKIP_COOLDOWN"})
                    continue
                t0 = time.perf_counter()
                st, raw = llamar_proveedor(pr, body)
                ms = int((time.perf_counter() - t0) * 1000)
                if st == 200:
                    try:
                        d = json.loads(raw)
                        msg = d["choices"][0]["message"]
                        txt = (msg.get("content") or msg.get("reasoning_content") or "").strip()
                        if txt:
                            if not msg.get("content"):
                                d["choices"][0]["message"]["content"] = txt
                                raw = json.dumps(d, ensure_ascii=False)
                            self._json(200, raw)
                            return
                    except Exception:
                        pass
                if st in (429, 502, 503, 599):
                    COOLDOWN_UNTIL[pid] = time.time() + (45 if st == 429 else 20)
                attempts.append({"provider": pid, "http": st, "ms": ms})

            self._json(503, json.dumps({"error": "all_candidates_failed", "attempts": attempts}))
        except Exception as e:
            self._json(500, json.dumps({"error": str(e)}))

    def log_message(self, fmt, *args):
        return

if __name__ == "__main__":
    srv = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"router_multi v3.0 LIMPIO activo en http://{HOST}:{PORT} (health: /health)", flush=True)
    srv.serve_forever()
