import concurrent.futures
import json
import os
import statistics
import time
import urllib.error
import urllib.request
from typing import Dict, List, Tuple

from pool_guards import PoolGuards

# AIHubMix free queda fuera de cadenas activas tras agotar el pool en WIP=3.
CANDIDATES: Dict[str, List[Tuple[str, str, str, str]]] = {
    "rapido": [
        ("orcarouter", "https://api.orcarouter.ai/v1/chat/completions", "ORCAROUTER_KEY", "deepseek/deepseek-v4.1-flash-1214-free"),
        ("orcarouter", "https://api.orcarouter.ai/v1/chat/completions", "ORCAROUTER_KEY", "z-ai/glm-5.3-flash-free"),
    ],
    "codigo": [
        ("orcarouter", "https://api.orcarouter.ai/v1/chat/completions", "ORCAROUTER_KEY", "deepseek/deepseek-v4.1-flash-1214-free"),
        ("orcarouter", "https://api.orcarouter.ai/v1/chat/completions", "ORCAROUTER_KEY", "z-ai/glm-5.3-flash-free"),
    ],
    "analisis": [
        ("orcarouter", "https://api.orcarouter.ai/v1/chat/completions", "ORCAROUTER_KEY", "deepseek/deepseek-v4.1-flash-1214-free"),
        ("orcarouter", "https://api.orcarouter.ai/v1/chat/completions", "ORCAROUTER_KEY", "z-ai/glm-5.3-flash-free"),
    ],
}

TASKS = [
    ("rapido",   f"Tarea {i}: responde en 3 palabras si EURUSD es par mayor.") for i in range(1, 6)
] + [
    ("codigo",   f"Tarea {i}: escribe una funcion Python pura de 3 lineas para calcular spread en pips.") for i in range(6, 11)
] + [
    ("analisis", f"Tarea {i}: resume en 1 frase el riesgo de operar noticias con SL ajustado.") for i in range(11, 16)
]


def call_candidate(url: str, key: str, model: str, prompt: str, timeout: int = 35) -> Tuple[int, str]:
    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 384,
        "temperature": 0,
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "plant-bench-wip3/1.1",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")
    except Exception as e:
        return 599, json.dumps({"error": str(e)})


def run_task(idx: int, dept: str, prompt: str, guards: PoolGuards) -> Dict:
    chain = CANDIDATES[dept]
    attempts = []
    t0 = time.perf_counter()

    for provider, url, env_key, model in chain:
        api_key = os.getenv(env_key, "").strip()
        if not api_key:
            attempts.append({"provider": provider, "model": model, "status": "SKIP_NO_KEY"})
            continue

        ok_avail, avail_reason = guards.is_available(provider, model)
        if not ok_avail:
            attempts.append({"provider": provider, "model": model, "status": avail_reason})
            continue

        # Hasta 2 intentos cortos para absorber EMPTY_CONTENT transitorio en modelos con razonamiento
        for retry in range(2):
            guards.record_dispatch(provider)
            c_t0 = time.perf_counter()
            status, raw = call_candidate(url, api_key, model, prompt)
            c_ms = int((time.perf_counter() - c_t0) * 1000)

            valid, reason = guards.validate_response(provider, model, status, raw)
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
                data = json.loads(raw)
                txt = (((data.get("choices") or [{}])[0].get("message") or {}).get("content") or "").strip()
                total_ms = int((time.perf_counter() - t0) * 1000)
                return {
                    "task": idx,
                    "dept": dept,
                    "ok": True,
                    "provider": provider,
                    "model": model,
                    "chars": len(txt),
                    "total_ms": total_ms,
                    "attempts": attempts,
                }
            if reason != "EMPTY_CONTENT":
                break

    total_ms = int((time.perf_counter() - t0) * 1000)
    return {
        "task": idx,
        "dept": dept,
        "ok": False,
        "chars": 0,
        "total_ms": total_ms,
        "attempts": attempts,
    }


def main() -> None:
    guards = PoolGuards(rpm_caps={"100m": 5})
    out_path = "pool_telemetria.jsonl"
    results: List[Dict] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futs = [
            pool.submit(run_task, i + 1, dept, prompt, guards)
            for i, (dept, prompt) in enumerate(TASKS)
        ]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            results.append(res)
            with open(out_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(res, ensure_ascii=False) + "\n")
            print(
                f"T{res['task']:02d} [{res['dept']:<8}] "
                f"{'OK ' if res['ok'] else 'ERR'} | {res['total_ms']:>5} ms | chars={res['chars']}"
            )

    ok_count = sum(1 for r in results if r["ok"])
    soft_blocks = sum(
        1 for r in results for a in r["attempts"] if a.get("reason") == "SOFT_QUOTA_BLOCK"
    )
    empty_cnt = sum(
        1 for r in results for a in r["attempts"] if a.get("reason") == "EMPTY_CONTENT"
    )
    latencies = sorted(r["total_ms"] for r in results)
    p95 = latencies[int(0.95 * (len(latencies) - 1))] if latencies else 0
    med = statistics.median(latencies) if latencies else 0

    print("\n--- RESUMEN WIP=3 (15 TAREAS) ---")
    print(f"OK rate          : {ok_count}/{len(results)} ({ok_count * 100 / len(results):.1f}%)")
    print(f"Soft-blocks caught: {soft_blocks}")
    print(f"Empty contents   : {empty_cnt}")
    print(f"Median / p95 ms  : {med:.0f} / {p95} ms")
    print(f"Session blocked  : {sorted(guards.state.blocked_session)}")


if __name__ == "__main__":
    main()
