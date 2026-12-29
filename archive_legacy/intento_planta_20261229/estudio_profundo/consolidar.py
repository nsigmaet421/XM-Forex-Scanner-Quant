from datetime import datetime
from pathlib import Path

root = Path(r"C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final")
estudio_dir = root / "research" / "estudio_profundo"
out_repo = estudio_dir / "CONSOLIDADO_ESTUDIO_COMPLETO.md"
out_desk = Path(r"C:\Users\net42\Desktop\CONSOLIDADO_ESTUDIO_COMPLETO.md")

archivos = sorted(estudio_dir.rglob("iter_*.md"), key=lambda p: (p.name, p.parent.name))
if not archivos:
    raise SystemExit("No se encontraron archivos iter_*.md")

partes = [
    "# CONSOLIDADO INTEGRAL DEL ESTUDIO PROFUNDO DE PLANTA (3 TRACKS CRUZADOS)\n",
    f"- **Fecha de consolidación:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
    f"- **Total de documentos unificados:** {len(archivos)}\n\n---\n\n",
]

prog_file = estudio_dir / "estudio_progreso.json"
if prog_file.exists():
    partes.append("## RESUMEN DE EJECUCIÓN Y CONSUMO DE TOKENS\n\n```json\n")
    partes.append(prog_file.read_text(encoding="utf-8", errors="replace"))
    partes.append("\n```\n\n---\n\n")

rondas = sorted({p.name for p in archivos})
for r in rondas:
    partes.append("=" * 80 + f"\n# BLOQUE DE DEBATE: {r.upper()}\n" + "=" * 80 + "\n\n")
    for f in sorted([p for p in archivos if p.name == r], key=lambda p: p.parent.name):
        track = f.parent.name
        contenido = f.read_text(encoding="utf-8", errors="replace")
        partes.append(f"<!-- INICIO {track} / {f.name} -->\n{contenido}\n\n<!-- FIN {track} / {f.name} -->\n\n---\n\n")

texto_final = "".join(partes)
out_repo.write_text(texto_final, encoding="utf-8")
out_desk.write_text(texto_final, encoding="utf-8")

chars = len(texto_final)
kb = out_repo.stat().st_size / 1024
tokens_est = round(chars / 4)
print("=" * 72)
print("[OK] Archivo consolidado creado con exito:")
print(f"  - Repo:       {out_repo}")
print(f"  - Escritorio: {out_desk}")
print(f"  - Tamano:     {kb:,.1f} KB ({chars:,} caracteres)")
print(f"  - Tokens est: ~{tokens_est:,} tokens")
print("=" * 72)
