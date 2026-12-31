import ast, io, contextlib
from datetime import datetime
from pathlib import Path
import pandas as pd

import tests.test_gemelo_digital_v23 as t_gemelo
import tests.test_relojeria_multinucleo as t_reloj

def main() -> None:
    print("=" * 98)
    print(f" TABLERO ANDON DE SALUD DE PLANTA (TPM & QA/QC) | {datetime.now().strftime('%Y-%m-%d %H:%M:%S Puebla')}")
    print("=" * 98)

    root = Path(".")
    ignorar = {"archive_legacy", "backups", ".git", "__pycache__", "venv", ".venv"}
    py_activos = [p for p in root.rglob("*.py") if not any(part in ignorar for part in p.parts)]
    err_ast, err_bom = 0, 0
    for p in py_activos:
        raw = p.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            err_bom += 1
        try:
            ast.parse(raw.decode("utf-8"), filename=str(p))
        except SyntaxError:
            err_ast += 1

    ok_cod = (err_ast == 0 and err_bom == 0)
    print(f"  1. [CODIGO & SINTAXIS AST]  Scripts activos: {len(py_activos):3d} | Errores AST: {err_ast} | BOM: {err_bom} -> {'[VERDE / PASS]' if ok_cod else '[ROJO / FAIL]'}")

    buf1 = io.StringIO()
    with contextlib.redirect_stdout(buf1):
        t_gemelo.main()
    out1 = buf1.getvalue()
    p1, f1 = out1.count("[PASS]"), out1.count("[FAIL]")
    print(f"  2. [GEMELO DIGITAL v2.3]    Pruebas End-to-End: {p1} PASS / {f1} FAIL           -> {'[VERDE / PASS]' if f1 == 0 and p1 == 7 else '[ROJO / FAIL]'}")

    buf2 = io.StringIO()
    with contextlib.redirect_stdout(buf2):
        t_reloj.main()
    out2 = buf2.getvalue()
    p2, f2 = out2.count("[PASS]"), out2.count("[FAIL]")
    print(f"  3. [RELOJERIA 6 NUCLEOS]    Pruebas Matematicas: {p2} PASS / {f2} FAIL          -> {'[VERDE / PASS]' if f2 == 0 and p2 == 6 else '[ROJO / FAIL]'}")

    csv_cache = list(Path("quant_lab/data_cache").glob("*.csv")) if Path("quant_lab/data_cache").exists() else []
    p_bit = Path("quant_lab/bitacora_ia.csv")
    n_filas, n_etq = 0, 0
    if p_bit.exists():
        df_b = pd.read_csv(p_bit)
        n_filas = len(df_b)
        n_etq = int(df_b["meta_label"].notna().sum()) if "meta_label" in df_b.columns else 0

    print(f"  4. [DATOS & BITACORA ML]    Cache CSV: {len(csv_cache)} archivos | Bitacora: {n_filas} fotos ({n_etq}/50 etiquetas ML)")
    print("=" * 98)
    todo_ok = ok_cod and (f1 == 0 and p1 == 7) and (f2 == 0 and p2 == 6) and (len(csv_cache) >= 60)
    print(f" DICTAMEN GLOBAL DE PLANTA: {'[LUZ VERDE - APTA PARA OPERAR]' if todo_ok else '[PARO ANDON - REVISAR ALERTAS]'}")
    print("=" * 98)

if __name__ == "__main__":
    main()