from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT_REPO = ROOT / "REPOSITORIO_COMPLETO_ORDENADO.md"
OUT_DESK = Path(r"C:\Users\net42\Desktop\REPOSITORIO_COMPLETO_ORDENADO.md")

EXCLUIR_DIRS = {
    ".git", "__pycache__", ".pytest_cache", "archive_legacy",
    "backups", "data", ".venv", "venv", "env"
}
EXTS_VALIDAS = {".md", ".py", ".json", ".bat", ".txt", ".yaml", ".yml", ".ini", ".csv"}
MAX_BYTES = 180_000

def clasificar(rel: Path) -> str:
    s = rel.as_posix().lower()
    if rel.suffix.lower() == ".md":
        return "1_DOCUMENTACION"
    if s.startswith("experimento_tiro_unico_500/") or rel.name in {"main.py", "config.json", "requirements.txt", "ARRANCAR_GEN1_FUSION.bat"}:
        return "2_PRODUCCION_Y_BOT"
    return "3_LABORATORIO_RAM_Y_TESTS"

def main() -> None:
    arbol = []
    grupos = {
        "1_DOCUMENTACION": [],
        "2_PRODUCCION_Y_BOT": [],
        "3_LABORATORIO_RAM_Y_TESTS": [],
    }

    for p in sorted(ROOT.rglob("*")):
        if any(part in EXCLUIR_DIRS for part in p.parts):
            continue
        rel = p.relative_to(ROOT)
        if p.name in {OUT_REPO.name, "empaquetar_repo_ordenado.py", "TODO_EL_REPO_COMPLETO.txt"}:
            continue
        if p.is_dir():
            arbol.append(f"📁 {rel.as_posix()}/")
        elif p.is_file():
            sz = p.stat().st_size
            arbol.append(f"📄 {rel.as_posix()} ({sz:,} bytes)")
            if p.suffix.lower() in EXTS_VALIDAS and sz <= MAX_BYTES:
                contenido = p.read_text(encoding="utf-8", errors="replace").strip()
                lang = p.suffix.lstrip(".").lower()
                if lang == "txt":
                    lang = "text"
                bloque = (
                    f"### 📄 `{rel.as_posix()}` *({sz:,} bytes)*\n\n"
                    f"```{lang}\n{contenido}\n```\n\n---\n"
                )
                grupos[clasificar(rel)].append((rel.as_posix(), bloque))

    titulos = {
        "1_DOCUMENTACION": "## 2. DOCUMENTACIÓN RECTORA Y BITÁCORAS KAIZEN",
        "2_PRODUCCION_Y_BOT": "## 3. CÓDIGO DE PRODUCCIÓN, CONFIGURACIÓN Y EJECUCIÓN",
        "3_LABORATORIO_RAM_Y_TESTS": "## 4. MOTORES DE SIMULACIÓN EN RAM, ANÁLISIS Y TESTS",
    }

    partes = [
        "# REPOSITORIO COMPLETO ORDENADO: XM_Forex_Scanner_Final\n",
        f"- **Fecha de generación:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
        f"- **Total de archivos incluidos:** {sum(len(v) for v in grupos.values())}\n\n",
        "## ÍNDICE GENERAL\n",
        "1. [Mapa de Estructura del Repositorio](#1-mapa-de-estructura-del-repositorio)\n",
        "2. [Documentación Rectora y Bitácoras Kaizen](#2-documentación-rectora-y-bitácoras-kaizen)\n",
        "3. [Código de Producción, Configuración y Ejecución](#3-código-de-producción-configuración-y-ejecución)\n",
        "4. [Motores de Simulación en RAM, Análisis y Tests](#4-motores-de-simulación-en-ram-análisis-y-tests)\n\n---\n\n",
        "## 1. MAPA DE ESTRUCTURA DEL REPOSITORIO\n\n```text\n",
        "\n".join(arbol),
        "\n```\n\n---\n\n",
    ]

    for clave in ["1_DOCUMENTACION", "2_PRODUCCION_Y_BOT", "3_LABORATORIO_RAM_Y_TESTS"]:
        partes.append(f"{titulos[clave]}\n\n")
        for ruta, _ in grupos[clave]:
            partes.append(f"- `{ruta}`\n")
        partes.append("\n---\n\n")
        for _, bloque in grupos[clave]:
            partes.append(bloque + "\n")

    salida = "".join(partes)
    OUT_REPO.write_text(salida, encoding="utf-8")
    OUT_DESK.write_text(salida, encoding="utf-8")

    kb = OUT_REPO.stat().st_size / 1024
    tokens_est = round(len(salida) / 4)
    print("=" * 72)
    print("[OK] Repositorio empaquetado y ordenado con exito:")
    print(f"  - En Repo:       {OUT_REPO}")
    print(f"  - En Escritorio: {OUT_DESK}")
    print(f"  - Tamano total:  {kb:,.1f} KB ({len(salida):,} caracteres)")
    print(f"  - Tokens est.:   ~{tokens_est:,} tokens")
    print("=" * 72)

if __name__ == "__main__":
    main()
