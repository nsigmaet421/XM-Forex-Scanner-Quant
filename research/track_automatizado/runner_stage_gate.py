import json
import re
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT_PROYECTO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_PROYECTO / "research"))

import aduana_archivero as aduana

API_URL = "http://localhost:8318/v1/chat/completions"
AUTO_DIR = ROOT_PROYECTO / "research" / "track_automatizado"
SHARED_DIR = ROOT_PROYECTO / "research" / "shared"

def _cargar_constitucion() -> str:
    """Carga los documentos oficiales para evitar deriva hacia trading institucional o ciencia academica."""
    archivos = [
        ROOT_PROYECTO / "CONTEXTO_IA_OPERATIVO.md",
        ROOT_PROYECTO / "SUMARIO_ARQUITECTURA_KAIZEN.md",
        SHARED_DIR / "directivas" / "DIRECTIVAS_SEMANA.md",
        SHARED_DIR / "indice_resultados.json",
    ]
    partes = []
    for f in archivos:
        if f.exists():
            partes.append(f"=== {f.name} ===\n{f.read_text(encoding='utf-8', errors='replace')[:3500]}")
    return "\n\n".join(partes)

def _invocar_proveedor(pid: str, sys_p: str, user_p: str, max_tok: int = 8192, temp: float = 0.15) -> tuple[str, int, str]:
    """Llama a un proveedor del Pool Elite via router_multi y contabiliza tokens aproximados."""
    body = {
        "model": pid,
        "messages": [{"role": "system", "content": sys_p}, {"role": "user", "content": user_p}],
        "max_tokens": max_tok,
        "temperature": temp,
        "stream": False,
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": "Bearer combo-local"},
    )
    for _ in range(2):
        try:
            with urllib.request.urlopen(req, timeout=240) as r:
                d = json.loads(r.read().decode("utf-8"))
                msg = d["choices"][0]["message"]
                txt = (msg.get("content") or "").strip()
                if "</think>" in txt:
                    txt = txt.split("</think>")[-1].strip()
                uso = d.get("usage", {})
                toks = int(uso.get("total_tokens") or (len(sys_p + user_p + txt) // 4))
                if txt:
                    return d.get("provider", pid), toks, txt
        except Exception:
            time.sleep(2)
    return pid, 0, ""

def _extraer_bloque(txt: str, lang: str = "") -> str:
    if lang:
        m = re.search(rf"```{lang}\s*(.*?)```", txt, flags=re.DOTALL | re.IGNORECASE)
        if m:
            return m.group(1).strip()
    bloques = re.findall(r"```(?:[a-zA-Z0-9_+-]*)\s*(.*?)```", txt, flags=re.DOTALL)
    return max(bloques, key=len).strip() if bloques else txt.strip()

def ejecutar_ciclo_stage_gate(tipo_investigacion: str = "H", turno_constructor: int = 0, presupuesto_max_tokens: int = 120000) -> dict:
    """
    Ejecuta 1 ciclo completo APICS DCOR / Stage-Gate en track_automatizado/:
    Gate 0 (CrowLLM :free) -> Gate 1 (Constructor + Red Team xKiro) -> Gate 2-3 (Bot + Aduana AST) -> Gate 4-5 (Publicacion).
    """
    t0 = time.perf_counter()
    tokens_gastados = 0
    constitucion = _cargar_constitucion()
    constructor_pid = ["100milionseek", "dahl_ds"][turno_constructor % 2]
    red_team_pid = "xkiro_max"
    explorador_pid = "crowllm_ds"

    print("=" * 96)
    print(f" TRACK AUTOMATIZADO I+D (STAGE-GATE) | Constructor={constructor_pid} | RedTeam={red_team_pid}")
    print("=" * 96)

    # GATE 0: Exploracion y Pre-registro (CrowLLM :free para proteger bolsas)
    print("\n[GATE 0] Formulando hipotesis falsable y pre-registro (CrowLLM :free)...")
    sys_g0 = (
        "Eres Investigador de I+D Industrial bajo APICS DCOR e ISO 56002. "
        "Respeta estrictamente las 3 Columnas Fisicas y la Lista Roja. "
        "Devuelve EXCLUSIVAMENTE un bloque ```json con las claves: "
        '{"titulo": "...", "mecanismo": "...", "criterio_falsacion": "...", "adopta_de_manual": ""}'
    )
    _, tok0, raw0 = _invocar_proveedor(
        explorador_pid,
        sys_g0,
        f"{constitucion}\n\nPropone UNA hipotesis nueva tipo '{tipo_investigacion}' alineada a DIRECTIVAS_SEMANA.md.",
        max_tok=1500,
    )
    tokens_gastados += tok0
    try:
        prop = json.loads(_extraer_bloque(raw0, "json"))
    except Exception:
        print("  [ANDON GATE 0] No se obtuvo propuesta JSON valida. Linea detenida.")
        return {"ok": False, "gate_detenido": 0, "tokens": tokens_gastados}

    reg = aduana.registrar_hipotesis(
        track="automatizado",
        tipo=tipo_investigacion,
        titulo=prop.get("titulo", "Hipotesis sin titulo"),
        mecanismo=prop.get("mecanismo", ""),
        criterio_falsacion=prop.get("criterio_falsacion", ""),
    )
    hid = reg["id"]
    print(f"  [PASS GATE 0] Registrada {hid} (n_trial={reg['n_trial']}) | {reg['titulo']} | Tokens={tokens_gastados}")

    # GATE 1: DFMEA + Revision Adversaria Red Team (xKiro Qwen 3.8 Max) ANTES de programar
    print(f"\n[GATE 1] Disenando DFMEA + DoE Taguchi ({constructor_pid}) y auditoria Red Team ({red_team_pid})...")
    _, tok1a, dfmea_txt = _invocar_proveedor(
        constructor_pid,
        "Eres Constructor Principal (Rol A). Redacta el DFMEA (Severidad x Probabilidad x Deteccion = RPN) y el diseno DoE Taguchi de 3 niveles para esta hipotesis.",
        f"{constitucion}\n\(\nHIPOTESIS {hid}:\\)n{json.dumps(reg, ensure_ascii=False)}",
        max_tok=3000,
    )
    tokens_gastados += tok1a
    (AUTO_DIR / "reportes" / f"DFMEA_DOE_{hid}.md").write_text(dfmea_txt, encoding="utf-8")

    _, tok1b, rt_pre = _invocar_proveedor(
        red_team_pid,
        "Eres Red Team Adversario (Rol B, familia Qwen). Busca violaciones a la Lista Roja, sesgo de corpus institucional o fallos logicos graves. Responde al final con VEREDICTO: APROBADO o VEREDICTO: RECHAZADO.",
        f"{constitucion}\n\(\nHIPOTESIS {hid}:\\)n{json.dumps(reg, ensure_ascii=False)}\n\nDFMEA Y DOE:\n{dfmea_txt[:3500]}",
        max_tok=1800,
        temp=0.1,
    )
    tokens_gastados += tok1b
    (AUTO_DIR / "auditoria" / f"REDTEAM_GATE1_{hid}.md").write_text(rt_pre, encoding="utf-8")

    if "VEREDICTO: RECHAZADO" in rt_pre.upper() or tokens_gastados > presupuesto_max_tokens:
        print(f"  [ANDON GATE 1] Hipotesis {hid} bloqueada por Red Team o presupuesto ({tokens_gastados} tok).")
        return {"ok": False, "id": hid, "gate_detenido": 1, "tokens": tokens_gastados}
    print(f"  [PASS GATE 1] DFMEA/DoE aprobados por Red Team | Tokens acumulados={tokens_gastados}")

    # GATE 2 y 3: Construccion del Challenger aislado + Aduana Determinista (0 tokens)
    print(f"\n[GATE 2-3] Construyendo modulo challenger aislado ({constructor_pid}) y pasando Aduana AST/Lista Roja...")
    bot_dir = AUTO_DIR / "bots" / f"challenger_{hid}"
    bot_dir.mkdir(parents=True, exist_ok=True)
    ruta_bot = bot_dir / f"bot_{hid}.py"

    _, tok2, raw_code = _invocar_proveedor(
        constructor_pid,
        "Eres Constructor Principal (Rol A). Escribe el modulo Python autocontenido del challenger. PROHIBIDO tocar experimento_tiro_unico_500, usar pares fuera de GOLD#/USDJPY# o introducir look-ahead bias. Devuelve solo un bloque ```python ... ```.",
        f"{constitucion}\n\nHIPOTESIS {hid}:\n{json.dumps(reg, ensure_ascii=False)}\n\nDFMEA/DOE:\n{dfmea_txt[:3000]}",
        max_tok=8192,
    )
    tokens_gastados += tok2
    codigo_bot = _extraer_bloque(raw_code, "python")
    ruta_bot.write_text(codigo_bot, encoding="utf-8")

    aud = aduana.auditar_codigo_candidato(ruta_bot)
    if not aud["ok"]:
        print(f"  [ANDON GATE 3] Aduana Determinista rechazo {hid}: {aud['errores']}")
        return {"ok": False, "id": hid, "gate_detenido": 3, "errores": aud["errores"], "tokens": tokens_gastados}
    print(f"  [PASS GATE 3] Aduana AST y Lista Roja aprobadas ({len(codigo_bot)} chars) | Tokens={tokens_gastados}")

    # GATE 4 y 5: Reporte de Falsacion Red Team + Publicacion en Indice Compartido
    print(f"\n[GATE 4-5] Reporte final de falsacion ({red_team_pid}) y publicacion en indice_resultados.json...")
    _, tok4, falsacion_txt = _invocar_proveedor(
        red_team_pid,
        "Eres Red Team Adversario (Rol B). Audita el codigo construido buscando overfitting, fugas de datos o incumplimiento del pre-registro.",
        f"PRE-REGISTRO {hid}:\n{json.dumps(reg, ensure_ascii=False)}\n\nCODIGO:\n{codigo_bot[:5500]}",
        max_tok=2000,
        temp=0.1,
    )
    tokens_gastados += tok4
    (AUTO_DIR / "auditoria" / f"FALSACION_{hid}.md").write_text(falsacion_txt, encoding="utf-8")

    aduana.publicar_hallazgo(
        track="automatizado",
        hallazgo={
            "id": hid,
            "n_trial": reg["n_trial"],
            "track": "automatizado",
            "tipo": tipo_investigacion,
            "titulo": reg["titulo"],
            "bot_resultante": str(ruta_bot.relative_to(ROOT_PROYECTO)),
            "tokens_invertidos": tokens_gastados,
            "estado": "listo_para_backtest_y_revision_operador",
        },
    )

    dt = round(time.perf_counter() - t0, 2)
    print("=" * 96)
    print(f" CICLO COMPLETADO EN {dt}s | {hid} PUBLICADO EN indice_resultados.json | Tokens={tokens_gastados}")
    print("=" * 96)
    return {"ok": True, "id": hid, "ruta_bot": str(ruta_bot), "tokens": tokens_gastados}

if __name__ == "__main__":
    tipo_cli = sys.argv[1] if len(sys.argv) > 1 else "H"
    turno_cli = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    ejecutar_ciclo_stage_gate(tipo_cli, turno_cli)
