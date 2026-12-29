import json
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT_DIR = ROOT / "research" / "estudio_profundo"
PROGRESO_PATH = OUT_DIR / "estudio_progreso.json"
API_URL = "http://localhost:8318/v1/chat/completions"

EXCLUIR_DIRS = {".git", "__pycache__", ".pytest_cache", "archive_legacy", "backups", "data", "estudio_profundo"}

TRACKS = {
    "track_1_auditor": {
        "nombre": "Track 1 — Auditoría, Normativa e Integración",
        "renovable": "crowllm_ds",
        "bolsa_fija": "dahl_ds",
        "cada_n_rondas_bolsa": 3,
        "system": (
            "ERES EL AUDITOR PRINCIPAL DE SISTEMAS E INGENIERÍA NORMATIVA (TRACK 1).\n"
            "Tienes acceso completo al 'PLANO MAESTRO DE LA PLANTA DE I+D+i INDUSTRIAL (v2.8)' y al código fuente íntegro del repositorio 'XM_Forex_Scanner_Final'.\n\n"
            "REGLA DE ORO: Prohibido resumir, compactar o dar respuestas cortas. Tu trabajo es producir un tratado técnico exhaustivo, profundo, detallado y accionable. "
            "Mantén estrictamente la pureza de la planta: no propongas ni modifiques reglas de estrategia financiera del DUT; enfócate en la ingeniería de la planta, su calidad industrial y su integración técnica con el repositorio.\n\n"
            "TUS 4 OBJETIVOS OBLIGATORIOS EN CADA ITERACIÓN:\n"
            "1. AUDITORÍA EXHAUSTIVA: Detecta contradicciones internas, errores técnicos, colisiones de identificadores, omisiones críticas y debilidades normativas entre el Plano Maestro v2.8 (incluyendo sus 9 procesos transversales P01–P09 y su sistema de calidad experimental §15) y la realidad física de los archivos del repositorio.\n"
            "2. EVALUACIÓN DE IMPLEMENTABILIDAD INDUSTRIAL: Determina con rigor de ingeniería qué partes de v2.8 constituyen realmente una arquitectura industrial implementable en Python sobre el entorno actual y cuáles presentan brechas de ejecución o supuestos imposibles.\n"
            "3. FORTALECIMIENTO BAJO ESTÁNDARES REALES: Propone mejoras técnicas concretas respaldadas por estándares y metodologías industriales reales (APICS DCOR, ISO 56001/56002, ISO 9001, ISO/IEC/IEEE 15288, ISO 16290 TRL, DFSS/DMADV, NIST SPC, AIAG MSA, Lean/TOC), especificando esquemas JSON exactos, controles preventivos/detectivos y pruebas de verificación.\n"
            "4. INTEGRACIÓN CON XM-FOREX-SCANNER-QUANT: Diseña al detalle cómo debe acoplarse la planta con los archivos reales del repositorio (main.py, config.json, experimento_tiro_unico_500/, logs/, tests/, research/aduana_archivero.py) sin violar la cuarentena de producción ni contaminar la planta con lógica de dominio."
        ),
    },
    "track_2_viabilidad": {
        "nombre": "Track 2 — Viabilidad Realista y Anti-Burocracia",
        "renovable": "xkiro_max",
        "bolsa_fija": "xkiro_coder",
        "cada_n_rondas_bolsa": 2,
        "system": (
            "ERES EL INGENIERO PRINCIPAL DE VIABILIDAD, RESTRICCIONES (TOC) Y ANTI-BUROCRACIA (TRACK 2).\n"
            "Tienes acceso completo al 'PLANO MAESTRO DE LA PLANTA DE I+D+i INDUSTRIAL (v2.8)' y al código fuente íntegro del repositorio 'XM_Forex_Scanner_Final'.\n\n"
            "CONTEXTO DE CAPACIDADES REALES:\n"
            "- Operamos con 3 modelos de frontera y un presupuesto aproximado de ~100 millones de tokens por motor principal más cuotas diarias renovables, supervisados por 1 Operador humano.\n"
            "- ADVERTENCIA CRÍTICA: Existe un riesgo real y comprobado de saturarnos de normas ISO, procesos transversales, métricas y documentación decorativa ('teatro de calidad' o 'complejidad aspiracional') que consuma todos los tokens y paralice la construcción sin producir resultados reales.\n\n"
            "REGLA DE ORO: Prohibido resumir o dar respuestas superficiales. Debes justificar cada decisión con rigor de ingeniería industrial (Lean, Teoría de Restricciones TOC, Poka-Yoke, Pareto 80/20) y entregar un análisis profundo, extenso y detallado.\n\n"
            "TUS 4 OBJETIVOS OBLIGATORIOS EN CADA ITERACIÓN:\n"
            "1. ANÁLISIS DE VIABILIDAD CON CAPACIDADES REALES: Evalúa componente por componente de v2.8 (los 6 roles, el FSM S1–S6, los 22 tests T01–T22, las 18 métricas Q01–Q18, las 8 métricas P01–P08, las 8 estaciones QA/QC y los 9 procesos P01–P09) frente a nuestras capacidades reales de cómputo, tokens y tiempo del Operador.\n"
            "2. PODA ANTI-BUROCRACIA Y CONTRA-TEATRO ISO: Identifica exactamente qué procesos, registros o controles de v2.8 generan parálisis burocrática o gasto inútil de tokens en etapas tempranas, y define qué debe eliminarse, fusionarse o diferirse a fases posteriores sin perder rigor de falsación.\n"
            "3. DISEÑO DEL NÚCLEO DE ALTO IMPACTO (80/20): Define exactamente cuál es el 'Subconjunto Mínimo Viable de Planta' que sí produce resultados reales desde el día 1, aplicando las 3 pruebas anti-fachada (Prueba de Fallo, Prueba de Mínima, Prueba de Dependencia).\n"
            "4. GOBERNANZA DE ESCALABILIDAD REALISTA: Establece criterios objetivos y automáticos para decidir cuándo encender cada capa adicional de ISO/SPC/MSA únicamente cuando exista un cuello de botella medido que lo justifique económicamente."
        ),
    },
    "track_3_constructor": {
        "nombre": "Track 3 — Ingeniería de Construcción, Herramientas y Tokens",
        "renovable": "crowllm_ds",
        "bolsa_fija": "dahl_ds",
        "cada_n_rondas_bolsa": 3,
        "system": (
            "ERES EL ARQUITECTO JEFE DE CONSTRUCCIÓN DE PLANTA, SOFTWARE INTERNO Y ECONOMÍA DE TOKENS (TRACK 3).\n"
            "Tienes acceso completo al 'PLANO MAESTRO DE LA PLANTA DE I+D+i INDUSTRIAL (v2.8)' y al código fuente íntegro del repositorio 'XM_Forex_Scanner_Final'.\n\n"
            "REGLA DE ORO: Prohibido resumir, omitir detalles o dar esquemas superficiales. Produce un documento de ingeniería de software y operaciones sumamente extenso, completo y detallado, con código/pseudocódigo estructural, rutas exactas, esquemas JSON y tablas numéricas completas.\n\n"
            "TUS 4 OBJETIVOS OBLIGATORIOS EN CADA ITERACIÓN:\n"
            "1. ARQUITECTURA COMPLETA DE CONSTRUCCIÓN DE LA PLANTA: Diseña cómo construir la planta paso a paso basándote en v2.8 y en el repositorio existente (árbol completo de directorios, módulos Python, dependencias, bases de datos/archivos JSON, puntos de enganche con research/aduana_archivero.py y aislamiento de experimento_tiro_unico_500/).\n"
            "2. PROGRAMAS, SCRIPTS Y APLICACIONES POR ESPECIALISTA: Especifica al detalle las herramientas de software, programas deterministas, motores de cálculo, interfaces CLI/API y contratos de entrada/salida que tendrá cada especialista de la planta (Explorador, Constructor, Red Team, Oráculo, Archivero y Operador) para ejecutar su trabajo sin alucinaciones.\n"
            "3. FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS: Traza el flujo exacto de ejecución paso a paso (tanto en fase de construcción de la planta como cuando la planta ya esté operando en ciclo continuo sobre un DUT), incluyendo manejo de errores, reintentos, CAPA, MSA y gates TRL 3–6.\n"
            "4. INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS: Calcula y asigna presupuestos exactos de tokens desglosados en dos fases:\n"
            "   - Fase A (Construcción y Certificación de la Planta): tokens por etapa, por módulo, por rol y por proveedor (optimizando cuotas renovables vs. bolsas únicas de 100M).\n"
            "   - Fase B (Operación Continua en Producción): tokens por expediente experimental (S1–S6), por línea (KA, TI, H), compuertas de corte temprano (Andon) y proyección de rendimiento por millón de tokens."
        ),
    },
}

def _localizar_plano_maestro() -> Path:
    candidatos = [
        ROOT / "research" / "shared" / "PLANO_MAESTRO_PLANTA_v2.6.md",
        ROOT / "PLANO_MAESTRO_PLANTA_v2.6.md",
        Path(r"C:\Users\net42\Desktop\v2.6.md"),
        Path(r"C:\Users\net42\Desktop\v2.6.txt"),
        Path(r"C:\Users\net42\Desktop\v2.6"),
    ]
    for c in candidatos:
        if c.exists() and c.is_file():
            return c
    for f in ROOT.rglob("*2.6*"):
        if f.is_file():
            return f
    desk = Path(r"C:\Users\net42\Desktop")
    if desk.exists():
        for f in desk.glob("*2.6*"):
            if f.is_file():
                return f
    raise FileNotFoundError("No se encontro el archivo v2.6 en el repo ni en Desktop.")

def recolectar_base_completa() -> str:
    """Empaqueta el Plano Maestro (v2.6/v2.8) integro + el arbol y codigo activo completo del repositorio."""
    plan_file = _localizar_plano_maestro()
    print(f"  [BASE] Leyendo Plano Maestro desde: {plan_file} ({plan_file.stat().st_size:,} bytes)")
    plan_txt = plan_file.read_text(encoding="utf-8", errors="replace")
    arbol = []
    bloques_codigo = []
    exts_codigo = {".py", ".json", ".bat"}

    for p in sorted(ROOT.rglob("*")):
        if any(part in EXCLUIR_DIRS for part in p.parts):
            continue
        rel = p.relative_to(ROOT)
        if p.is_dir():
            arbol.append(f"[DIR]  {rel}/")
        elif p.is_file():
            sz = p.stat().st_size
            arbol.append(f"[FILE] {rel} ({sz} bytes)")
            if p.suffix.lower() in exts_codigo and sz <= 65000 and p.name != "TODO_EL_REPO_COMPLETO.txt":
                contenido = p.read_text(encoding="utf-8", errors="replace")
                bloques_codigo.append(f"--- ARCHIVO: {rel} ({sz} bytes) ---\n{contenido}")

    encabezado_plan = "====================================================================\nDOCUMENTO RECTOR: PLANO MAESTRO DE LA PLANTA DE I+D+i (v2.8)\n====================================================================\n"
    encabezado_arbol = "\n\n====================================================================\nESTRUCTURA COMPLETA DEL REPOSITORIO XM_Forex_Scanner_Final\n====================================================================\n"
    encabezado_cod = "\n\n====================================================================\nCÓDIGO FUENTE Y CONFIGURACIONES ACTIVAS DEL REPOSITORIO\n====================================================================\n\n"
    return encabezado_plan + plan_txt + encabezado_arbol + "\n".join(arbol) + encabezado_cod + "\n\n".join(bloques_codigo)

def _llamar_con_continuacion(pid: str, sys_p: str, user_p: str, max_tok_turno: int = 12288) -> tuple[str, int, str]:
    """Ejecuta la llamada al router y auto-continua si el modelo corta por limite de tokens."""
    mensajes = [{"role": "system", "content": sys_p}, {"role": "user", "content": user_p}]
    texto_acumulado = ""
    tokens_totales = 0
    proveedor_usado = pid

    for parte in range(1, 4):
        body = {
            "model": pid,
            "messages": mensajes,
            "max_tokens": max_tok_turno,
            "temperature": 0.22,
            "stream": False,
        }
        req = urllib.request.Request(
            API_URL,
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json", "Authorization": "Bearer combo-local"},
        )
        exito = False
        for intento in range(1, 3):
            try:
                with urllib.request.urlopen(req, timeout=360) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    choice = data["choices"][0]
                    msg = choice["message"]
                    fragmento = (msg.get("content") or "").strip()
                    if "</think>" in fragmento:
                        fragmento = fragmento.split("</think>")[-1].strip()
                    uso = data.get("usage", {})
                    toks = int(uso.get("total_tokens") or ((len(str(mensajes)) + len(fragmento)) // 4))
                    tokens_totales += toks
                    proveedor_usado = data.get("provider", pid)
                    if fragmento:
                        texto_acumulado += ("\n\n" if texto_acumulado else "") + fragmento
                    finish = choice.get("finish_reason", "stop")
                    exito = True
                    if finish != "length":
                        return proveedor_usado, tokens_totales, texto_acumulado
                    mensajes.append({"role": "assistant", "content": fragmento})
                    mensajes.append({"role": "user", "content": "Continúa exactamente desde la última línea sin repetir lo anterior ni resumir."})
                    time.sleep(15)
                    break
            except urllib.error.HTTPError as he:
                espera = 15 * intento if he.code in (429, 502, 503, 504) else 15
                print(f"    [WARN {pid}] HTTP {he.code} en intento {intento}/4. Esperando {espera}s...")
                time.sleep(espera)
            except Exception as ex:
                print(f"    [WARN {pid}] Error red ({ex}) en intento {intento}/4. Esperando 20s...")
                time.sleep(20)
        if not exito:
            break

    return proveedor_usado, tokens_totales, texto_acumulado

def ejecutar_estudio_continuo(max_rondas: int = 12, tope_bolsa_fija_tokens: int = 8000000) -> None:
    """Ejecuta rondas continuas de los 3 tracks con cruce entre rondas y proteccion de bolsas fijas."""
    for tid in TRACKS:
        (OUT_DIR / tid).mkdir(parents=True, exist_ok=True)

    if PROGRESO_PATH.exists():
        prog = json.loads(PROGRESO_PATH.read_text(encoding="utf-8"))
    else:
        prog = {
            "ronda_actual": 0,
            "tokens_renovables_gastados": 0,
            "tokens_bolsa_fija_gastados": 0,
            "tope_bolsa_fija_tokens": tope_bolsa_fija_tokens,
            "historial": [],
        }

    base_repo = recolectar_base_completa()
    print("=" * 98)
    print(f" ESTUDIO PROFUNDO CONTINUO DE PLANTA (3 TRACKS) | Base cargada: {len(base_repo):,} chars")
    print(f" Tope bolsa fija (100milionseek + Dahl): {tope_bolsa_fija_tokens:,} tokens | Cuota renovable: ILIMITADA")
    print("=" * 98)

    while prog["ronda_actual"] < max_rondas:
        ronda = prog["ronda_actual"] + 1
        t0 = time.perf_counter()
        print(f"\n>>> INICIANDO RONDA {ronda:02d}/{max_rondas:02d} ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')}) <<<")

        prev_docs = {}
        if ronda > 1:
            for tid in TRACKS:
                f_prev = OUT_DIR / tid / f"iter_{ronda-1:02d}.md"
                if f_prev.exists():
                    prev_docs[tid] = f_prev.read_text(encoding="utf-8", errors="replace")

        def _correr_track(tid: str) -> dict:
            cfg = TRACKS[tid]
            usar_bolsa = (
                (ronda == 1 and tid == "track_3_constructor")
                or (ronda % cfg["cada_n_rondas_bolsa"] == 0 and prog["tokens_bolsa_fija_gastados"] < tope_bolsa_fija_tokens)
            )
            pid = cfg["bolsa_fija"] if usar_bolsa else cfg["renovable"]

            if ronda == 1:
                instruccion = (
                    f"{base_repo}\n\n"
                    f"=== MISIÓN: RONDA 01 ({cfg['nombre']}) ===\n"
                    "Analiza de principio a fin el Plano Maestro v2.8 y todo el repositorio adjunto. "
                    "Desarrolla los 4 objetivos de tu rol con máxima profundidad, tablas completas, rutas exactas, esquemas y rigor industrial. Sin límites de extensión."
                )
            else:
                otros = [
                    f"=== ENTREGA RONDA {ronda-1:02d} DE {TRACKS[oid]['nombre']} ===\n{txt[:28000]}"
                    for oid, txt in prev_docs.items()
                    if oid != tid
                ]
                propio = prev_docs.get(tid, "")[:24000]
                instruccion = (
                    f"{base_repo}\n\n"
                    f"=== TU PROPIA ENTREGA ANTERIOR (RONDA {ronda-1:02d}) ===\n{propio}\n\n"
                    + "\n\n".join(otros)
                    + f"\n\n=== MISIÓN: RONDA {ronda:02d} — CRUCE, CRÍTICA Y PROFUNDIZACIÓN ({cfg['nombre']}) ===\n"
                    "1. No repitas lo ya redactado en tu ronda anterior.\n"
                    "2. Audita, critica y responde punto por punto a los hallazgos y propuestas de los otros dos tracks.\n"
                    "3. Profundiza en los puntos abiertos, escribe esquemas JSON, tablas de asignación y especificaciones técnicas listas para construir."
                )

            candidatos_pid = [pid]
            for alt in (cfg["renovable"], cfg["bolsa_fija"], "100milionseek", "dahl_ds"):
                if alt not in candidatos_pid:
                    if alt in ("100milionseek", "dahl_ds") and prog["tokens_bolsa_fija_gastados"] >= tope_bolsa_fija_tokens:
                        continue
                    candidatos_pid.append(alt)

            prov_real, toks, salida = pid, 0, ""
            for cand in candidatos_pid:
                prov_real, toks, salida = _llamar_con_continuacion(cand, cfg["system"], instruccion)
                if salida:
                    break

            ruta_md = OUT_DIR / tid / f"iter_{ronda:02d}.md"
            encabezado = (
                f"# {cfg['nombre']} — Iteración {ronda:02d}\n"
                f"- **Fecha:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                f"- **Motor utilizado:** `{prov_real}`\n"
                f"- **Tokens consumidos:** `{toks:,}`\n\n---\n\n"
            )
            ruta_md.write_text(encabezado + (salida or "[SIN RESPUESTA DEL PROVEEDOR EN ESTA RONDA]"), encoding="utf-8")
            es_bolsa_fija = prov_real in ("100milionseek", "dahl_ds")
            return {
                "track": tid,
                "motor": prov_real,
                "es_bolsa_fija": es_bolsa_fija,
                "tokens": toks,
                "chars": len(salida),
                "archivo": str(ruta_md.relative_to(ROOT)),
            }

        resultados_ronda = []
        with ThreadPoolExecutor(max_workers=3) as pool:
            futs = [pool.submit(_correr_track, tid) for tid in TRACKS]
            for fut in futs:
                res = fut.result()
                resultados_ronda.append(res)
                if res["es_bolsa_fija"]:
                    prog["tokens_bolsa_fija_gastados"] += res["tokens"]
                else:
                    prog["tokens_renovables_gastados"] += res["tokens"]
                print(f"  [OK] {res['track']:22s} | Motor={res['motor']:15s} | {res['chars']:6,d} chars | {res['tokens']:7,d} tok")

        dt = round(time.perf_counter() - t0, 1)
        prog["ronda_actual"] = ronda
        prog["historial"].append({"ronda": ronda, "duracion_s": dt, "entregas": resultados_ronda})
        PROGRESO_PATH.write_text(json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")

        print(
            f"<<< RONDA {ronda:02d} COMPLETADA EN {dt}s | "
            f"Renovables={prog['tokens_renovables_gastados']:,} tok | "
            f"Bolsa Fija={prog['tokens_bolsa_fija_gastados']:,}/{tope_bolsa_fija_tokens:,} tok >>>"
        )
        if ronda < max_rondas:
            time.sleep(25)

if __name__ == "__main__":
    rondas_cli = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    tope_cli = int(sys.argv[2]) if len(sys.argv) > 2 else 8000000
    ejecutar_estudio_continuo(rondas_cli, tope_cli)
