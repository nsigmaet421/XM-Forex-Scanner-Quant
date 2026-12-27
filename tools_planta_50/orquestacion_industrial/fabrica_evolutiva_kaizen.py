from jidoka_sandbox import construir_y_verificar_jidoka, SANDBOX_DIR
from bivia_gate import auditar_y_despachar_iqc
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
from pathlib import Path
import random
import sys
import time

sys.path.insert(0, r"C:\Users\net42\combo_router")
from planta_completa_50 import REPO_DIR, OUT_DIR, extraer_secciones_manual, despachar_con_reintento

DURACION_OLA_SEG = 900
OUT_TOP = OUT_DIR / "TOP_EVOLUCION_CERTIFICADA.md"
GENOMA_FILE = Path(r"C:\Users\net42\combo_router\genoma_evolutivo.json")

BLOQUES_INTEGRADOS = [
    ("B1-AMEF-OGAS", "Ing. Industrial AMEF + Cibernetica OGAS",
     "BLOQUE 1 (AMEF Real XM 1:100): Analiza fallas extremas (rollover 22:00 UTC, NFP, rechazo parcial PYR1/2/3, caida VPS) usando retroalimentacion jerarquica OGAS y Buffer Management TOC para blindar Margin Level >= 250%."),
    ("B2-SPC-WALD", "Estadistico Six Sigma + Calidad Extrema (Wald / Shiryaev / Taguchi)",
     "BLOQUE 2 (SPC Avanzado): Disena en Python (<=12 lineas) un sensor secuencial (Wald SPRT, Shiryaev-Roberts, Page-Hinkley o Taguchi Cpm) para detectar deriva de slippage o win-rate en auditoria_sdca_control.py."),
    ("B3-PROB-PONTRYAGIN", "Matematico Estocastico + Control Optimo Sovietico (Pontryagin / Fokker-Planck)",
     "BLOQUE 3 (Probabilidad Finita 20x): Usa Fokker-Planck, saltos de Levy o Principio del Maximo de Pontryagin para modelar tiempos de primer paso a 2.5x (7-12d) y 20x (37d) bajo friccion +35% y +50%."),
    ("B4-DOE-CAOS", "Ingeniero Taguchi (DOE) + Fisica Sistemas Complejos (Lyapunov / Hurst / Decoherencia)",
     "BLOQUE 4 (Hipotesis Kaizen DOE): Formula 1 hipotesis de VARIABLE UNICA usando exponente de Lyapunov local, Hurst o decoherencia de senal para mejorar filtros de entrada o time-stops sin violar Lista Roja ni viernes."),
                ("B12-ECON-POLITICA-MATERIAL", "Economista Politico Cuantitativo (Analisis Materialista & Estructural)",
     "BLOQUE 12 (Economia Politica Cuantitativa y Desfetichizacion): Despoja el mercado de fetichismo grafico; modela las fuerzas materiales subyacentes (huida a activos reales GOLD#/SILVER# ante tension geopolitica/inflacionaria, choques de liquidez institucional y asimetria estructural) traduciendolas a indices numericos [0..1] y filtros no-lineales bajo XM 1:100 y np.floor."),
    ("B11-NII-GOST-BLOC", "Instituto NII-PLAN-GOS (URSS TsEMI/Saratov + Hungria Renyi + Polonia Banach + RDA Metrologia)",
     "BLOQUE 11 (WI-NII-11 ? Canon Expandido URSS/Este): Aplica teoremas y herramientas de Andronov/Arnold/Sinai (bifurcaciones), Stratonovich/Tikhonov/Shiryaev (filtracion no-lineal y stopping time), Kantorovich/Pontriaguin/Gnedenko/Saratov (control optimo y cero defectos), Renyi/Kornai (entropia de colas pesadas), Banach/Neyman (contraccion y potencia estadistica) y metrologia RDA bajo XM 1:100, np.floor, rescate 2.5x y Stopping Time 20x."),
    ("B6-ECON-NOLINEAL", "Econometrista No-Lineal (GARCH / Markov-Switching / Copulas)",
     "BLOQUE 6 (Econometria No-Lineal): Modela heterocedasticidad condicional (GARCH/EGARCH), cambios de regimen de Markov-Switching o dependencia de cola (Copulas) entre GOLD#/SILVER#/JPY para blindar XM 1:100."),
    ("B7-CONTROL-HINF", "Ingeniero Control Robusto (H-Infinito / Filtro Kalman)",
     "BLOQUE 7 (Control Robusto H-Infinito): Disena leyes de control de riesgo y trailing stop inmunes a perturbaciones acotadas y errores de estimacion bajo margen 1:100."),
    ("B8-TERMO-ENTROPIA", "Fisico Termodinamica No-Equilibrio (Entropia Tsallis / Disipacion)",
     "BLOQUE 8 (Termodinamica y Entropia): Cuantifica la disipacion de impulso direccional y transiciones orden-desorden en M15 para optimizar time-stops sin operar viernes."),
    ("B9-JUEGOS-SUBASTAS", "Especialista Teoria de Juegos y Microestructura de Subastas",
     "BLOQUE 9 (Teoria de Juegos): Modela la interaccion estrategica frente a barridos de liquidez institucional en aperturas Londres/NY y rollover 22:00 UTC."),
    ("B10-NEURO-SIMBOLICO", "Arquitecto Neuro-Simbolico (Reglas Duras + Umbrales Adaptativos)",
     "BLOQUE 10 (Neuro-Simbolico): Fusiona compuertas logicas inviolables (Poka-Yoke) con funciones no-lineales suaves para adaptar filtros KER/SNR al regimen vivo."),
    ("B5-ANSI-KANTOROVICH", "Auditor Calidad ISO + Programacion Lineal Sovietica (Kantorovich / ANSI Z1.4)",
     "BLOQUE 5 (Transicion DEMO -> REAL): Define criterios numericos exactos de muestreo ANSI/ASQ Z1.4 y asignacion optima de recursos escasos (Kantorovich) para auditar reporte_gen1.zip en enero y liberar $3,000 MXN."),
]

def cargar_genoma() -> dict:
    if GENOMA_FILE.exists():
        try: return json.loads(GENOMA_FILE.read_text(encoding="utf-8"))
        except Exception: pass
    return {
        "ola": 1,
        "directiva_producto": "Combina rigor industrial (AMEF, SPC, DOE, ANSI Z1.4) con ecuaciones verificables o codigo Python aplicable a XM 1:100, floor, rescate 2.5x y Stopping Time 20x.",
        "directiva_proceso": "Exige traduccion operativa concreta (formula, umbral o algoritmo); rechaza teoria abstracta sin aplicacion fisica.",
        "mejores": [], "bloques_dinamicos": [],
        "tokens_est": 0,
    }

def guardar_genoma(g: dict):
    GENOMA_FILE.write_text(json.dumps(g, indent=2, ensure_ascii=False), encoding="utf-8")

def aduana_determinista_pre_qa(txt: str) -> tuple[bool, str]:
    if "[ERROR:" in txt or len(txt.strip()) < 220:
        return False, "PRE_QA_FAIL: Entrega vacia o muy corta"
    anclas = ("1:100", "floor", "atr", "2.5x", "20x", "3,000", "3000", "60,000", "60000", "def ", "margin", "slippage")
    low = txt.lower()
    hits = sum(1 for a in anclas if a in low)
    if hits < 2:
        return False, f"PRE_QA_FAIL: Solo {hits} anclas fisicas (posible humo teorico)"
    return True, "PRE_QA_OK"

def qa_scoring_strict(entregable: str, dir_proceso: str, wi_qa: str) -> tuple[int, str, int]:
    p_qa = (
        "Eres el QA ENGINEER SIX SIGMA. Califica de 1 a 10 este entregable:\n"
        "- 1 a 6: Teoria decorativa sin ecuacion/algoritmo, o viola XM 1:100 / Candado Matematico / Lista Roja -> RECHAZADO.\n"
        "- 7: Correcto pero estandar.\n"
        "- 8 a 10: Integracion rigurosa de disciplina industrial + teoria avanzada con formula/codigo verificable -> CERTIFICADO.\n"
        f"CRITERIO DE PROCESO ACTIVO: {dir_proceso}\n"
        "Responde OBLIGATORIAMENTE empezando con 'NOTA: X/10 |' seguido de 1 linea de dictamen.\n\n"
        f"ENTREGABLE:\n{entregable}"
    )
    _, res = despachar_con_reintento(("gerente", "codigo"), p_qa, wi_qa)
    tok = int((len(wi_qa) + len(p_qa) + len(res)) / 3.8)
    nota = 0
    for n in range(10, 0, -1):
        if f"NOTA: {n}/10" in res.upper() or f"NOTA:{n}/10" in res.upper():
            nota = n
            break
    return nota, res, tok

def ejecutar_piloto():
    t0 = time.perf_counter()
    sumario = (REPO_DIR / "SUMARIO_ARQUITECTURA_KAIZEN.md").read_text(encoding="utf-8")
    s = extraer_secciones_manual()
    wi_esp = "\n\n".join([sumario, s.get("6", ""), s.get("8", ""), s.get("10", ""), s.get("12", "")])
    wi_qa = "\n\n".join([sumario, s.get("10", ""), s.get("12", ""), s.get("13", "")])

    g = cargar_genoma()
    ola = g["ola"]
    if not OUT_TOP.exists():
        OUT_TOP.write_text("# ENCICLOPEDIA INTEGRADA >=8/10 (KAIZEN GRADUAL v2.1)\n\n", encoding="utf-8")

    print("=" * 95)
    print(f" FABRICA EVOLUTIVA KAIZEN v2.2 (15 MIN + UCB1) — OLA #{ola} (2 MINUTOS DE CALIBRACION | CORTE >= 8.5/10)")
    print("=" * 95)

    ronda, elite_n, desc_n, tok_ola = 0, 0, 0, 0
    hallazgos_ola, rechazos_ola = [], []

    while (time.perf_counter() - t0) < DURACION_OLA_SEG:
        ronda += 1
        TODOS_BLOQUES = BLOQUES_INTEGRADOS + [tuple(x) for x in g.get("bloques_dinamicos", [])]; stats = g.setdefault("stats_ucb", {}); [stats.setdefault(b[0], {"n": 1, "score": 8.0}) for b in TODOS_BLOQUES]; tot_n = sum(v["n"] for v in stats.values()); import math; lote = [x[1] for x in sorted([((stats[b[0]]["score"]/stats[b[0]]["n"]) + 1.4*math.sqrt(math.log(max(2, tot_n))/stats[b[0]]["n"]) + random.uniform(0,0.2), b) for b in TODOS_BLOQUES], key=lambda z: -z[0])[:6]]
        cruce = f"HALLAZGO PREVIO A COMBINAR (NO REPETIR): {random.choice(g['mejores'])}" if g["mejores"] else ""

        def _celula(item):
            idx, (cid, rol, base_m) = item
            time.sleep(idx * 1.4)
            mision = f"[{rol}] Ola #{ola} R{ronda}. {base_m}\n{g['directiva_producto']}\n{cruce}\nEntrega ecuacion/algoritmo + impacto fisico en maximo 9 lineas."
            _, prop = despachar_con_reintento(("analisis", "codigo"), mision, wi_esp)
            _, ataque = despachar_con_reintento(("analisis", "codigo"), f"[RED TEAM] Señala en 3 lineas cualquier falla fisica en XM 1:100 o humo teorico:\n{prop}", wi_qa)
            _, final = despachar_con_reintento(("analisis", "codigo"), f"[{rol}] Blinda la formula/regla final frente al ataque en 8 lineas exactas:\nPROPUESTA: {prop}\nATAQUE: {ataque}", wi_esp)
            if "```python" in final:
                cod_k = final.split("```python", 1)[1].split("```", 1)[0].strip()
                dest_k = SANDBOX_DIR / f"kaizen_{cid}.py"
                ok_k, _ = construir_y_verificar_jidoka(f"KZN_{cid}", cod_k, dest_k, despachar_con_reintento, wi_esp, max_rapido=3)
                if ok_k and dest_k.exists():
                    cod_fix = dest_k.read_text(encoding="utf-8")
                    final = final.split("```python", 1)[0] + f"```python\n{cod_fix}\n```"
            tok_cel = int((len(wi_esp)*2 + len(wi_qa) + len(mision) + len(prop)*2 + len(ataque)*2 + len(final)) / 3.8)
            ok_pre, msg_pre = aduana_determinista_pre_qa(final)
            if not ok_pre: return cid, rol, final, 0, msg_pre, tok_cel
            biv = {}
            try:
                biv = bivia_boolean(final, "?Esta propuesta de trading XM 1:100 define reglas matematicas concretas, control de riesgo 1%-2% y cero humo teorico?")
            except Exception:
                biv = {}
            if biv.get("status") == "answered" and biv.get("value") == "no" and float(biv.get("probability", 0)) >= 0.78:
                nota, dictamen, tok_q = 4, f"Poka-Yoke Bivia (p_no={biv.get('probability'):.2f}, 0 out tokens): descartado sin gastar LLM QA.", 0
            else:
                try:
                iqc = auditar_y_despachar_iqc(final)
            except Exception:
                iqc = {"aprobado": True, "depto": "analisis", "motivo": "Bypass"}
            if not iqc.get("aprobado", True):
                nota, dictamen, tok_q = 4, iqc["motivo"], 0
            else:
                nota, dictamen, tok_q = qa_scoring_strict(final, g["directiva_proceso"], wi_qa)
                dictamen = f"{iqc['motivo']} | {dictamen}"
            return cid, rol, final, nota, dictamen, tok_cel + tok_q

        with ThreadPoolExecutor(max_workers=3) as pool:
            res = list(pool.map(_celula, enumerate(lote)))

        for cid, rol, final, nota, dictamen, tk in res:
            tok_ola += tk
            if nota > 0: st = g["stats_ucb"][cid]; st["n"] += 1; st["score"] += float(nota)
            if nota >= 8.5:
                elite_n += 1
                resumen_corto = f"[{cid} | {nota}/10] {final.splitlines()[0][:85]}"
                g["mejores"] = (g["mejores"] + [resumen_corto])[-18:]
                hallazgos_ola.append(f"### [Ola {ola} | R{ronda} | {cid} — {rol} | NOTA: {nota}/10]\n{final}\n\n> **Dictamen QA:** {dictamen}\n\n---\n")
            else:
                desc_n += 1
                rechazos_ola.append(f"{cid} ({nota}/10): {dictamen[:70]}")

        seg_t = time.perf_counter() - t0
        tok_joya = int(tok_ola / max(1, elite_n)); print(f"[Ola {ola} | {seg_t:4.0f}s | R{ronda:02d}] Elite={elite_n} | Desc={desc_n} | Tok~={tok_ola:,} | KPI={tok_joya:,} tok/joya", flush=True)

    p_kaizen = (
        f"Como Gerente General de Auto-Kaizen, evalua el piloto Ola #{ola}:\n"
        f"EXITOS (>=8/10): {g['mejores'][-6:]}\nRECHAZOS: {rechazos_ola[-5:]}\n"
        "Responde en 2 lineas:\nPRODUCTO: <mejora tecnica para Ola +1>\nPROCESO: <mejora de calidad para Ola +1>"
    )
    _, evo_txt = despachar_con_reintento(("gerente",), p_kaizen, sumario)
    for linea in evo_txt.splitlines():
        if linea.upper().startswith("PRODUCTO:"): g["directiva_producto"] = linea.split(":", 1)[1].strip()
        elif linea.upper().startswith("PROCESO:"): g["directiva_proceso"] = linea.split(":", 1)[1].strip()

    if hallazgos_ola:
        with OUT_TOP.open("a", encoding="utf-8") as f:
            f.write(f"\n## PILOTO OLA #{ola} ({datetime.now().strftime('%Y-%m-%d %H:%M')})\n\n" + "\n".join(hallazgos_ola))

    g["ola"] = ola + 1
    g["tokens_est"] += tok_ola
    guardar_genoma(g)
    print(f"\nPILOTO OLA #{ola} CERRADO | Elite(>=8.5/10)={elite_n} | Descartados={desc_n} | Tokens~={tok_ola:,}")
    print(f"AUTO-KAIZEN PRODUCTO: {g['directiva_producto']}")
    print(f"AUTO-KAIZEN PROCESO : {g['directiva_proceso']}")

if __name__ == "__main__":
    ejecutar_piloto()




