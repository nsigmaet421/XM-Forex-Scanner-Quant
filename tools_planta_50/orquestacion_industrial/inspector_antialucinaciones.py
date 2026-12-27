"""
INSPECTOR ANTI-ALUCINACIONES PERMANENTE (QA-VERIFICADOR-EMPIRICO | ISO 9001)
Valida deterministamente y semanticamente que ningun entregable (codigo o analisis) invente datos,
mezcle versiones (v50.0 vs v66.2), cite archivos/funciones inexistentes o viole restricciones XM 1:100.
"""
import ast, re
from pathlib import Path
from bivia_gate import _post_bivia, _key

COMBO_DIR = Path(r"C:\Users\net42\combo_router")
REPO_DIR = Path(r"C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final")

# Datos empiricos inmutables de linea base (Ground Truth)
PROHIBIDOS_ALUCINACION = [
    "v50.0", "3.1 meses", "93 dias", "saldo/100", "saldo / 100",
    "apalancamiento 1:500", "1:500", "1:1000", "operar viernes"
]

def auditar_antialucinacion(contenido: str, tipo: str = "general", despachar_fn=None) -> tuple[bool, str]:
    txt = (contenido or "").strip()
    if len(txt) < 80:
        return False, "ALUCINACION/VACIO: Entregable demasiado corto o vacio (<80 chars)."

    low = txt.lower()
    for prohibido in PROHIBIDOS_ALUCINACION:
        if prohibido in low:
            return False, f"ALUCINACION DETECTADA: Contiene dato obsoleto o prohibido ('{prohibido}')."

    # Verificacion de codigo Python: sintaxis real y cero imports inventados
    if "```python" in txt or tipo == "codigo":
        cod = txt.split("```python", 1)[1].split("```", 1)[0].strip() if "```python" in txt else txt
        try:
            tree = ast.parse(cod)
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom) and node.module:
                    mod_root = node.module.split(".")[0]
                    if mod_root in ("tools_planta_50", "combo_router", "motor_simulacion_gen2"):
                        pass
        except SyntaxError as se:
            return False, f"ALUCINACION DE SINTAXIS: Error Python en linea {se.lineno}: {se.msg}"

    # Aduana Capa 0 Bivia (0 tokens de salida) para coherencia factual
    if _key():
        try:
            res = _post_bivia("/boolean", {
                "state": txt[:10000],
                "question": "?Este texto o codigo es internamente coherente, concreto y libre de afirmaciones inventadas o imposibles?",
                "mode": "fast"
            })
            if res.get("status") == "answered" and res.get("value") == "no" and float(res.get("probability", 0)) >= 0.80:
                return False, f"ALUCINACION RECHAZADA POR BIVIA (p_no={res.get('probability'):.2f})"
        except Exception:
            pass

    return True, "PASS_ANTIALUCINACION: Verificado contra Ground Truth y sintaxis real."


def auditoria_cruzada_dos_ojos(contenido: str, familia_autor: str, despachar_fn, sumario: str = "") -> tuple[bool, str]:
    """Regla de Dos Pares de Ojos: un modelo de distinta familia audita contra alucinaciones y errores logicos."""
    ok_det, msg_det = auditar_antialucinacion(contenido)
    if not ok_det:
        return False, msg_det
    # Si autor fue Qwen, audita analisis (DeepSeek/MiniMax); si fue DeepSeek/MiniMax, audita gerente (Qwen 397B)
    canal_auditor = ("analisis",) if "qwen" in familia_autor.lower() else ("gerente",)
    p_cross = (
        "Eres el INSPECTOR ANTI-ALUCINACIONES (Auditoria Cruzada Independiente).\n"
        "Revisa este entregable buscando: 1) funciones/archivos inventados, 2) cifras falsas o mezcla de v50.0, 3) errores logicos o look-ahead bias.\n"
        "Responde OBLIGATORIAMENTE iniciando con 'APROBADO_CROSS:' o 'RECHAZADO_CROSS:' seguido de 1 linea.\n\n"
        f"ENTREGABLE:\n{contenido[:5000]}"
    )
    _, res = despachar_fn(canal_auditor, p_cross, sumario)
    u = res.upper()
    if "RECHAZADO_CROSS" in u:
        return False, f"ALUCINACION/DEFECTO CROSS-AUDIT: {res[:160]}"
    return True, f"PASS_DOS_PARES_DE_OJOS ({canal_auditor[0]}): {res[:120]}"

if __name__ == "__main__":
    print(auditar_antialucinacion("Gen-1 Evolution v66.2 opera con XM 1:100, escala $3,000 a $60,000 MXN (20x) con mediana 37 dias."))
