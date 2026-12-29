import json, urllib.request
from pathlib import Path

def _key():
    for ln in Path(r"C:\Users\net42\combo_router\.env").read_text(encoding="utf-8", errors="replace").splitlines():
        if ln.strip().lstrip("\ufeff").startswith("ARTICUL8_KEY="):
            return ln.split("=", 1)[1].strip().strip('"').strip("'")
    return ""

BIVIA_BASE = "https://" + "api.articul8.ai/bivia"

def _post_bivia(endpoint: str, payload: dict) -> dict:
    if not isinstance(endpoint, str) or not endpoint.strip():
        return {}
    if not isinstance(payload, dict):
        return {}

    k = _key()
    if not k:
        return {}
    req = urllib.request.Request(
        BIVIA_BASE + endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {k}", "Content-Type": "application/json", "User-Agent": "plant-bivia-iqc/1.0"}
    )
    with urllib.request.urlopen(req, timeout=18) as r:
        return json.loads(r.read().decode("utf-8"))

def auditar_y_despachar_iqc(state: str, mode: str = "fast") -> dict:
    """Rol Industrial: Control de Calidad de Recepcion (IQC multi-criterio en /set) + Despachador (/choice)."""
    if not isinstance(state, str) or not state.strip():
        return {"aprobado": False, "depto": "descarte", "motivo": "Estado vacio o nulo: auditoria Bivia omitida"}

    if not isinstance(mode, str) or not mode.strip():
        return {"aprobado": False, "depto": "descarte", "motivo": "Modo vacio o nulo: auditoria Bivia omitida"}

    if not _key():
        return {"aprobado": True, "depto": "analisis", "motivo": "Sin llave Bivia (bypass)"}

    criterios = [
        "Riesgo estricto 1%-2% por operacion y margen seguro XM 1:100",
        "Reglas matematicas concretas sin sesgo de anticipacion (peeking)",
        "Implementable en MQL5 o Python soportando spread y comisiones"
    ]
    res_set = _post_bivia("/set", {
        "state": state[:12000],
        "question": "?Cuales de estos criterios industriales cumple solidamente esta propuesta?",
        "options": criterios,
        "mode": mode
    })

    scores = res_set.get("scores") or {}
    if isinstance(scores, dict) and scores:
        fallos = [k for k, v in scores.items() if float(v) < 0.35]
        if len(fallos) >= 2:
            return {
                "aprobado": False,
                "depto": "descarte",
                "motivo": f"IQC Bivia rechazo ({len(fallos)}/3 fallos: {fallos[0][:35]}..., 0 out tokens)"
            }

    res_choice = _post_bivia("/choice", {
        "state": state[:12000],
        "question": "?Que departamento especialista debe refinar esta propuesta?",
        "choices": ["codigo", "analisis", "gerente"],
        "mode": mode
    })
    depto = res_choice.get("value") or "analisis"
    return {"aprobado": True, "depto": depto, "motivo": f"IQC Bivia APROBADO -> Despachado a [{depto}]"}

if __name__ == "__main__":
    print(auditar_y_despachar_iqc("Regla: Entrada por ruptura de rango asiatico con filtro ATR(14), SL=1.5*ATR, lotaje fijo 1.5% capital, codigo MQL5 sin repintado."))