import json
import re
from pathlib import Path
from datetime import datetime

OUT_DIR = Path("research/estudio_v3")
REPORT_PATH = OUT_DIR / "AUDITORIA_CONSOLIDADA_V3.md"
PROG_FILE = OUT_DIR / "progreso.json"
LEDGER_FILE = OUT_DIR / "ledger.jsonl"

def get_stats():
    if PROG_FILE.exists():
        prog = json.loads(PROG_FILE.read_text(encoding="utf-8"))
        return {
            "rondas": prog.get("ronda", 0),
            "tokens_renovables": prog.get("ren", 0),
            "tokens_bolsa": prog.get("bolsa", 0),
            "aprobadas": prog.get("ok", 0),
            "fuera_de_rol": prog.get("mal", 0)
        }
    return {}

def analyze_track(track_name):
    track_dir = OUT_DIR / track_name
    if not track_dir.exists():
        return {"error": "Directorio no encontrado"}
    
    files = sorted(track_dir.glob("iter_*.md"))
    if not files:
        return {"error": "Sin entregas"}
    
    total_chars = 0
    total_tables = 0
    keywords_found = set()
    last_delivery_content = ""
    
    # Analizar última entrega en detalle
    last_file = files[-1]
    content = last_file.read_text(encoding="utf-8", errors="replace")
    last_delivery_content = content
    
    # Extraer metadatos del header de la última entrega
    meta = {}
    for line in content.split("\n")[:15]:
        if "- Proveedor:" in line: meta["proveedor"] = line.split(": ")[1].strip().strip("`")
        if "- Gate:" in line: meta["gate"] = line.split(": ")[1].strip().strip("`")
        if "- Ratio artefacto:" in line: meta["ratio"] = line.split(": ")[1].strip()
        
    # Contar estadísticas globales del track
    for f in files:
        c = f.read_text(encoding="utf-8", errors="replace")
        total_chars += len(c)
        tables = len(re.findall(r"^\|.+\|$", c, re.MULTILINE))
        total_tables += tables
        
        # Detectar palabras clave de rol
        low_c = c.lower()
        if track_name == "t1_gestion":
            if "iso 9001" in low_c or "trazabilidad" in low_c: keywords_found.add("ISO/Trazabilidad")
            if "subprocess" in low_c or "def " in low_c: keywords_found.add("CODIGO_PYTHON_PROHIBIDO")
        elif track_name == "t2_construccion":
            if "módulo" in low_c or "contrato" in low_c: keywords_found.add("Módulos/Contratos")
            if "curriculo" in low_c or "bloom" in low_c: keywords_found.add("COMPETENCIAS_PROHIBIDAS")
        elif track_name == "t3_competencias":
            if "fase 1" in low_c or "competencia" in low_c: keywords_found.add("Competencias/Fases")
            if "subprocess" in low_c or "taskkill" in low_c: keywords_found.add("FONTANERIA_PROHIBIDA")

    return {
        "nombre": track_name,
        "entregas": len(files),
        "chars_totales": total_chars,
        "tablas_totales": total_tables,
        "keywords": list(keywords_found),
        "ultima_entrega_meta": meta,
        "ultima_entrega_preview": last_delivery_content[:2000] + "\n...[TRUNCADO PARA PREVIEW]..."
    }

def main():
    stats = get_stats()
    t1 = analyze_track("t1_gestion")
    t2 = analyze_track("t2_construccion")
    t3 = analyze_track("t3_competencias")
    
    report = []
    report.append(f"# INFORME DE AUDITORÍA ESTUDIO v3\n")
    report.append(f"**Fecha:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
    report.append(f"**Rondas Completadas:** {stats.get('rondas', '?')}/8\n")
    report.append(f"**Consumo Tokens:** Renovables={stats.get('tokens_renovables', 0):,} | Bolsa Fija={stats.get('tokens_bolsa', 0):,}/{10000000:,}\n")
    report.append(f"**Calidad Global:** Aprobadas={stats.get('aprobadas', 0)} | Fuera de Rol={stats.get('fuera_de_rol', 0)}\n")
    report.append("---\n")
    
    for label, data in [("TRACK 1: GESTIÓN NORMATIVA", t1), ("TRACK 2: CONSTRUCCIÓN PLANTA", t2), ("TRACK 3: COMPETENCIAS/ECONOMÍA", t3)]:
        report.append(f"\n## {label}\n")
        if "error" in data:
            report.append(f"> ⚠️ ERROR: {data['error']}\n")
            continue
            
        report.append(f"- **Entregas:** {data['entregas']}\n")
        report.append(f"- **Caracteres Totales:** {data['chars_totales']:,}\n")
        report.append(f"- **Filas de Tabla:** {data['tablas_totales']}\n")
        report.append(f"- **Palabras Clave Detectadas:** {', '.join(data['keywords']) if data['keywords'] else 'Ninguna'}\n")
        
        if data['ultima_entrega_meta']:
            report.append(f"- **Última Entrega ({data['ultima_entrega_meta'].get('proveedor', '?')}):**\n")
            report.append(f"  - Gate: `{data['ultima_entrega_meta'].get('gate', '?')}`\n")
            report.append(f"  - Ratio Artefacto: `{data['ultima_entrega_meta'].get('ratio', '?')}`\n")
            
        report.append(f"\n### Preview Última Entrega:\n```\n{data['ultima_entrega_preview']}\n```\n")
        report.append("-" * 40 + "\n")

    REPORT_PATH.write_text("".join(report), encoding="utf-8")
    print(f"[OK] Informe generado en: {REPORT_PATH}")
    print(f"Tamaño: {REPORT_PATH.stat().st_size:,} bytes")

if __name__ == "__main__":
    main()
