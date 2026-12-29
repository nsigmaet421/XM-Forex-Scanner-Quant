"""
DESTILADOR EJECUTIVO POST-TURNO (FILTRO JACCARD ANTI-DUPLICADOS | ZERO-API-TOKENS)
"""
from datetime import datetime
from pathlib import Path
import re

OUT_DIR = Path(r"C:\Users\net42\combo_router\cosecha_kaizen")
INC_DIR = Path(r"C:\Users\net42\combo_router\incubadora_gen2")

def _tokens_set(txt: str) -> set:
    return set(re.findall(r"[a-z0-9_]{4,}", txt.lower()))

def jaccard(a: set, b: set) -> float:
    if not a or not b: return 0.0
    return len(a & b) / len(a | b)

def destilar_boletin_unico():
    src = OUT_DIR / "TOP_EVOLUCION_CERTIFICADA.md"
    if not src.exists(): return
    bloques = re.split(r"(?m)^###\s+", src.read_text(encoding="utf-8"))[1:]
    seleccionados, sets_vistos = [], []
    # Priorizar 10/10 y 9/10 primero
    ordenados = sorted(bloques, key=lambda b: (0 if "10/10" in b[:120] else (1 if "9/10" in b[:120] else 2)))
    for b in ordenados:
        s = _tokens_set(b)
        if all(jaccard(s, prev) < 0.45 for prev in sets_vistos):
            sets_vistos.append(s)
            seleccionados.append("### " + b.strip())

    boletin = OUT_DIR / "BOLETIN_EJECUTIVO_CONSOLIDADO.md"
    cab = f"# BOLETIN EJECUTIVO CONSOLIDADO (DEDUPLICACION JACCARD < 0.45)\nActualizado: {datetime.now().strftime('%Y-%m-%d %H:%M')}\nTotal Unicos de Alta Densidad: {len(seleccionados)} de {len(bloques)}\n\n"
    boletin.write_text(cab + "\n\n---\n\n".join(seleccionados[:35]), encoding="utf-8")
    print(f"  [DESTILADOR JACCARD] {len(seleccionados)} joyas unicas destiladas (de {len(bloques)}) -> {boletin.name}")

if __name__ == "__main__":
    destilar_boletin_unico()
