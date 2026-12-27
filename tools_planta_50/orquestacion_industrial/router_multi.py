import threading as _thr, time as _tm
_CONC_SEMS = {
    "inferdex_eco": _thr.Semaphore(1), "inferdex_1m": _thr.Semaphore(3),
    "100milionseek": _thr.Semaphore(2), "apisfreellm": _thr.Semaphore(2),
    "nararouter_glm": _thr.Semaphore(2), "nararouter_mistral": _thr.Semaphore(2),
    "crowllm_ds": _thr.Semaphore(1), "crowllm_glm": _thr.Semaphore(1), "crowllm_minimax": _thr.Semaphore(1),
    "unorouter_auto": _thr.Semaphore(2),
}
_MIN_INTERVAL = {
    "100milionseek": 12.2, "nararouter_glm": 6.2, "nararouter_mistral": 6.2,
    "apisfreellm": 1.05, "crowllm_ds": 12.2, "crowllm_glm": 12.2, "crowllm_minimax": 12.2,
}
_LAST_CALL = {}
_PACE_LOCK = _thr.Lock()

def _pace_and_call(provider, base, key, model, body):
    sem = _CONC_SEMS.get(provider)
    if sem: sem.acquire()
    try:
        gap = _MIN_INTERVAL.get(provider, 0.0)
        if gap > 0:
            with _PACE_LOCK:
                now = _tm.monotonic()
                wait = (_LAST_CALL.get(provider, 0.0) + gap) - now
                if wait > 0: _tm.sleep(wait)
                _LAST_CALL[provider] = _tm.monotonic()
        return call_upstream(base, key, model, body)
    finally:
        if sem: sem.release()

import os
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Dict, List, Tuple

from pool_guards import PoolGuards

HOST = "127.0.0.1"
PORT = 8318
TELEMETRY_FILE = "pool_telemetria.jsonl"

# Carga opcional desde entorno para no fijar claves ni URLs sensibles en código.
# Si TOKENBOM_BASE / C100M_BASE no están definidas, esos proveedores se saltan limpio.

# Auto-carga de .env local para que el router siempre tenga sus llaves al reiniciar en segundo plano
for _ep in (os.path.join(os.path.dirname(__file__), ".env"), r"C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final\.env"):
    if os.path.exists(_ep):
        with open(_ep, "r", encoding="utf-8", errors="replace") as _ef:
            for _ln in _ef:
                _ln = _ln.strip()
                if _ln and not _ln.startswith("#") and "=" in _ln:
                    _k, _v = _ln.split("=", 1)
                    os.environ.setdefault(_k.strip().lstrip("\ufeff"), _v.strip().strip('"').strip("'"))

PROVIDER_URLS = {
    "tokenbom": os.getenv("TOKENBOM_BASE", "").rstrip("/"),
    "100m": os.getenv("C100M_BASE", "").rstrip("/"),
    "orcarouter": "https://api.orcarouter.ai/v1",
}

PROVIDER_KEYS = {
    "tokenbom": os.getenv("TOKENBOM_KEY", "").strip(),
    "100m": os.getenv("C100M_KEY", "").strip(),
    "orcarouter": os.getenv("ORCAROUTER_KEY", "").strip(),
}

# DEPT_CHAINS limpio: sin AIHubMix free (soft-blocks), sin Dahl (402), sin ModelScope (403)
DEPT_CHAINS: Dict[str, List[Tuple[str, str]]] = {
    "rapido": [
        ("tokenbom", os.getenv("TOKENBOM_MODEL_RAPIDO", "auto")),
        ("orcarouter", "deepseek/deepseek-v4.1-flash-1214-free"),
        ("orcarouter", "z-ai/glm-5.3-flash-free"),
    ],
    "codigo": [
        ("tokenbom", os.getenv("TOKENBOM_MODEL_CODIGO", "auto")),
        ("orcarouter", "deepseek/deepseek-v4.1-flash-1214-free"),
        ("100m", os.getenv("C100M_MODEL_CODIGO", "auto")),
        ("orcarouter", "z-ai/glm-5.3-flash-free"),
    ],
    "analisis": [
        ("100m", os.getenv("C100M_MODEL_ANALISIS", "auto")),
        ("orcarouter", "deepseek/deepseek-v4.1-flash-1214-free"),
        ("tokenbom", os.getenv("TOKENBOM_MODEL_ANALISIS", "auto")),
        ("orcarouter", "z-ai/glm-5.3-flash-free"),
    ],
    "gerente": [
        ("100m", os.getenv("C100M_MODEL_GERENTE", "auto")),
        ("orcarouter", "deepseek/deepseek-v4.1-flash-1214-free"),
        ("tokenbom", os.getenv("TOKENBOM_MODEL_GERENTE", "auto")),
    ],
}


# Carga dinamica de promociones nuevas desde proveedores_extra.json (Hot-Plug APICS)
try:
    _ext_p = os.path.join(os.path.dirname(__file__), "proveedores_extra.json")
    if os.path.exists(_ext_p):
        with open(_ext_p, "r", encoding="utf-8") as _ef:
            for _pr in json.load(_ef).get("proveedores", []):
                if _pr.get("activo") and _pr.get("api_key") and _pr.get("base_url"):
                    _pid = _pr["id"]
                    PROVIDER_URLS[_pid] = _pr["base_url"].rstrip("/")
                    PROVIDER_KEYS[_pid] = _pr["api_key"].strip()
                    for _dep in _pr.get("departamentos", ["analisis", "codigo"]):
                        DEPT_CHAINS.setdefault(_dep, []).insert(0, (_pid, _pr["modelo"]))
except Exception:
    pass

GUARDS = PoolGuards(rpm_caps={"100m": 5})


def append_telemetry(event: dict) -> None:
    try:
        with open(TELEMETRY_FILE, "a", encoding="utf-8") as f:
            f.write(json.dumps(event, ensure_ascii=False) + "\n")
    except Exception:
        pass



def compactar_payload_lean(body: dict) -> dict:
    import re as _re
    out = dict(body)
    msgs = []
    for m in out.get("messages", []):
        mc = dict(m)
        if isinstance(mc.get("content"), str):
            txt = _re.sub(r"[=#-]{6,}", "---", mc["content"])
            txt = _re.sub(r"\n{3,}", "\n\n", txt)
            txt = _re.sub(r"[ \t]{2,}", " ", txt).strip()
            mc["content"] = txt
        msgs.append(mc)
    out["messages"] = msgs
    return out

def call_upstream(base_url: str, api_key: str, model: str, body: dict, timeout: int = 35) -> Tuple[int, str]:
    payload = compactar_payload_lean(body)
    payload["model"] = model
    payload.setdefault("max_tokens", 3072)
    payload.setdefault("temperature", 0)
    data = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=data,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "plant-router-multi/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")
    except Exception as e:
        return 599, json.dumps({"error": str(e)})


class RouterHandler(BaseHTTPRequestHandler):
    def _send_json(self, status: int, raw: str) -> None:
        encoded = raw.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def do_GET(self) -> None:
        if self.path == "/health":
            active = {
                p: bool(PROVIDER_URLS[p] and PROVIDER_KEYS[p])
                for p in PROVIDER_URLS
            }
            self._send_json(200, json.dumps({"status": "ok", "providers_configured": active, "blocked": sorted(GUARDS.state.blocked_session)}))
            return
        self._send_json(404, json.dumps({"error": "not_found"}))

    def do_POST(self) -> None:
        if self.path != "/v1/chat/completions":
            self._send_json(404, json.dumps({"error": "not_found"}))
            return

        length = int(self.headers.get("Content-Length", "0"))
        raw_in = self.rfile.read(length).decode("utf-8", errors="replace")
        try:
            body = json.loads(raw_in)
        except Exception:
            self._send_json(400, json.dumps({"error": "invalid_json"}))
            return

        # Permite pasar "model": "codigo" / "rapido" / "analisis" / "gerente"
        dept = str(body.get("model", "codigo")).lower()
        chain = DEPT_CHAINS.get(dept, DEPT_CHAINS["codigo"])
        t0 = time.perf_counter()
        attempts = []

        for provider, model in chain:
            base = PROVIDER_URLS.get(provider, "")
            key = PROVIDER_KEYS.get(provider, "")
            if not base or not key:
                attempts.append({"provider": provider, "model": model, "status": "SKIP_UNCONFIGURED"})
                continue

            ok_avail, avail_reason = GUARDS.is_available(provider, model)
            if not ok_avail:
                attempts.append({"provider": provider, "model": model, "status": avail_reason})
                continue

            for retry in range(2):
                GUARDS.record_dispatch(provider)
                c_t0 = time.perf_counter()
                _sem = _CONC_SEMS.get(provider)
                if _sem: _sem.acquire()
                try:
                    status, raw_out = _pace_and_call(provider, base, key, model, body)
                finally:
                    if _sem: _sem.release()
                c_ms = int((time.perf_counter() - c_t0) * 1000)

                valid, reason = GUARDS.validate_response(provider, model, status, raw_out)
                if valid: GUARDS.record_latency(provider, model, c_ms)
                attempts.append({
                    "provider": provider,
                    "model": model,
                    "retry": retry,
                    "http": status,
                    "ms": c_ms,
                    "valid": valid,
                    "reason": reason,
                })
                if valid:
                    append_telemetry({
                        "ts": time.time(),
                        "dept": dept,
                        "ok": True,
                        "provider": provider,
                        "model": model,
                        "total_ms": int((time.perf_counter() - t0) * 1000),
                        "attempts": attempts,
                    })
                    self._send_json(200, raw_out)
                    return
                if reason != "EMPTY_CONTENT":
                    break

        append_telemetry({
            "ts": time.time(),
            "dept": dept,
            "ok": False,
            "total_ms": int((time.perf_counter() - t0) * 1000),
            "attempts": attempts,
        })
        self._send_json(503, json.dumps({"error": "all_candidates_failed", "attempts": attempts}))

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), RouterHandler)
    print(f"router_multi activo en http://{HOST}:{PORT} (health: /health)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
