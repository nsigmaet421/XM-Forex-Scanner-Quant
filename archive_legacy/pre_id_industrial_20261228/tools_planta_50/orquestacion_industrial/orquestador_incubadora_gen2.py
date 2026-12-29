from jidoka_sandbox import construir_y_verificar_jidoka, SANDBOX_DIR
from taller_tpm import encolar_fallo_tpm
from datetime import datetime
import json, math, random, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, r"C:\Users\net42\combo_router")
from planta_completa_50 import REPO_DIR, extraer_secciones_manual, despachar_con_reintento

INC_DIR = Path(r"C:\Users\net42\combo_router\incubadora_gen2")
CAMP_DIR, CEM_FILE = INC_DIR / "campeones_gen2", INC_DIR / "04_CEMENTERIO_LECCIONES_TRIZ.md"
INDICE_FILE, GENOMA_GEN2 = INC_DIR / "00_INDICE_MAESTRO_GEN2.md", INC_DIR / "genoma_gen2.json"
ORO_FILE = Path(r"C:\Users\net42\combo_router\cosecha_kaizen\SOLO_10_DE_10_ORO.md")
DURACION_SESION_SEG, ACTIVOS_MT5 = 600, ["GOLD#", "USDJPY#", "SILVER#", "EURJPY#"]

ENFOQUES = [
    ("TRIZ-HMM", "Arquitecto TRIZ + Cadenas Markov", "Disena ruptura solo cuando regimen >= 0.55 Y compresion previa (ATR14 < 0.85*ATR60) seguida de expansion > 1.25*ATR60 con momentum de 3 velas."),
    ("TRIZ-LYAPUNOV", "Fisico Sistemas Complejos (Lyapunov/Hurst)", "Disena funcion usando eficiencia fractal KER > 0.35, persistencia tipo Hurst y ruptura de 24 velas con filtro RSI."),
    ("TRIZ-LIQUIDEZ", "Ing. Microestructura + Cibernetica OGAS", "Disena barrido de liquidez (Liquidity Sweep): ruptura falsa de extremo de 20 velas con cierre dentro del rango y vela > 1.4*ATR14."),
                ("TRIZ-MATERIAL-REFUGIO", "Economista Politico Cuantitativo (Choques Materiales & Refugio)", "Disena senal causal sin fetichismo grafico: detecta choques materiales de aversion al riesgo y expansion asimetrica de volatilidad real (rango verdadero vs mediana historica MAD) para capturar impulsos estructurales sin operar rangos muertos."),
    ("TRIZ-GOST-PONTRYAGIN", "Ing. Control Optimo Pontriaguin + Metrologia RDA", "Disena ley de control causal ultra-estricta usando filtracion de mediana robusta (metrologia RDA), eficiencia direccional KER > 0.40 y control de trayectoria de volatilidad sin mirar el futuro."),
    ("TRIZ-ECON-GARCH", "Econometrista No-Lineal (GARCH / Markov-Switching)", "Disena senal causal usando agrupamiento de volatilidad (ratio varianza corta 5v vs larga 40v + asimetria de retornos) para entrar solo en transicion a alta volatilidad direccional."),
    ("TRIZ-CONTROL-HINF", "Ing. Control Robusto H-Infinito", "Disena filtro causal robusto a ruido extremo usando mediana movil y desviacion absoluta mediana (MAD) en lugar de medias sensibles a outliers."),
    ("TRIZ-MULTI-TF", "Investigador Operaciones + Forecasting", "Disena alineacion multi-escala (tendencia 80 velas + aceleracion 20 velas + gatillo 5 velas) bajo regimen >= 0.50."),
]

def cargar_genoma() -> dict:
    if GENOMA_GEN2.exists():
        try: return json.loads(GENOMA_GEN2.read_text(encoding="utf-8"))
        except Exception: pass
    return {"sesion": 1, "directiva_triz": "Exige alta selectividad para maximizar Profit Factor (>3.87) y vencer Blind Walk.", "stats_ucb": {e[0]: {"n": 1, "score": 5.0} for e in ENFOQUES}, "campeones": 0}

def rrhh_ucb1(stats: dict) -> tuple:
    [stats.setdefault(e[0], {'n': 1, 'score': 6.0}) for e in ENFOQUES]
    tot = sum(v["n"] for v in stats.values())
    return max(ENFOQUES, key=lambda e: (stats[e[0]]["score"]/stats[e[0]]["n"]) + 1.3*math.sqrt(math.log(max(2, tot))/stats[e[0]]["n"]) + random.uniform(0, 0.15))

def qa_g1(codigo: str, wi_qa: str) -> tuple[bool, str]:
    import ast
    if "def generar_senal" not in codigo or "order_send" in codigo: return False, "FAIL_QA_G1: Sin def generar_senal."
    try:
        ast.parse(codigo)
    except SyntaxError as e:
        return False, f"FAIL_AST_DETERMINISTA: {e}"
    p = f"Eres QA SIX SIGMA (Aduana G1). Verifica calculo puro numpy sin look-ahead bias (i+1). Responde 'PASS_QA:' o 'FAIL_QA:' + 1 linea:\n```python\n{codigo}\n```"
    _, res = despachar_con_reintento(("gerente", "codigo"), p, wi_qa)
    return ("PASS_QA" in res.upper() and "FAIL_QA" not in res.upper()), res

def probar_mt5(codigo_fn: str, simbolo: str) -> dict:
    tmp = Path(r"C:\Users\net42\AppData\Local\Temp\eval_candidato_gen2.py")
    tmp.write_text(f"import json, sys, math\nimport numpy as np\nsys.path.insert(0, r'{INC_DIR}')\nfrom motor_simulacion_gen2 import evaluar_estrategia_gen2\n{codigo_fn}\nprint('JSON_RES::' + json.dumps(evaluar_estrategia_gen2(generar_senal, simbolo='{simbolo}', n_mc=400, estres_friccion=1.35)))", encoding="utf-8")
    try:
        proc = subprocess.run(["py", str(tmp)], capture_output=True, text=True, timeout=25)
        for ln in proc.stdout.splitlines():
            if ln.startswith("JSON_RES::"): return json.loads(ln.split("JSON_RES::", 1)[1])
        return {"veredicto": "ERROR_EXEC", "detalle": (proc.stderr or proc.stdout)[-180:]}
    except Exception as ex:
        return {"veredicto": "ERROR_TIMEOUT", "detalle": str(ex)}

def correr():
    t0 = time.perf_counter()
    p_ger = (REPO_DIR / "PROMPT_GERENTE_PLANTA_ISO.md").read_text(encoding="utf-8")
    sumario = (REPO_DIR / "SUMARIO_ARQUITECTURA_KAIZEN.md").read_text(encoding="utf-8")
    s = extraer_secciones_manual()
    wi_qa = "\n\n".join([sumario, s.get("10", ""), s.get("12", ""), s.get("16", "")])
    joyas = ORO_FILE.read_text(encoding="utf-8")[:5500] if ORO_FILE.exists() else ""
    g = cargar_genoma()
    ses = g["sesion"]

    print("=" * 95 + f"\n INCUBADORA GEN-2+ (FASE B S&OP | GERENTE -> RR.HH. UCB1 -> TRIZ -> QA -> MT5)\n" + "=" * 95)
    _, o_ger = despachar_con_reintento(("gerente",), f"Ejecuta Shift Handover de 5 puntos y autoriza Sesion #{ses} Incubadora Gen-2+ (AWS Demo intocable). Directiva: {g['directiva_triz']}", p_ger + "\n" + sumario)
    print(f"[GERENTE APICS]\n{o_ger}\n" + "-" * 95)

    it, camp, desc, fallos = 0, 0, 0, []
    while (time.perf_counter() - t0) < DURACION_SESION_SEG:
        it += 1
        cid, sim = f"GEN2-S{ses}-{it:02d}", random.choice(ACTIVOS_MT5)
        enf_id, rol, m_base = rrhh_ucb1(g["stats_ucb"])
        cem = CEM_FILE.read_text(encoding="utf-8")[-2000:] if CEM_FILE.exists() else ""
        p_g0 = f"Eres {rol}. Disena {cid} para {sim} (M15) buscando PF > 3.87 y Mediana <= 37d.\nENFOQUE: {m_base}\nDIRECTIVA: {g['directiva_triz']}\nJOYAS: {joyas}\nCEMENTERIO: {cem}\nEntrega SOLO ```python ... ``` con `def generar_senal(close, high, low, open_p, regimen):` usando SOLO arrays causales (bucles o slicing pasado i-k:i, NUNCA mode=same). Ejemplo: sig = np.zeros(len(close))"
        _, resp = despachar_con_reintento(("codigo", "analisis", "rapido", "gerente"), p_g0, sumario)
        cod = resp.split("```python", 1)[1].split("```", 1)[0].strip() if "```python" in resp else ""
        if cod:
            smoke_mt5 = (
                "import numpy as np\n"
                "c1 = np.linspace(100.0, 105.0, 120)\n"
                "s1 = np.asarray(mod.generar_senal(c1, c1+0.5, c1-0.5, c1, np.ones(120, dtype=int)))\n"
                "assert len(s1) == 120, f'Longitud invalida: {len(s1)}'\n"
                "c2 = c1.copy(); c2[80:] *= 1.5\n"
                "s2 = np.asarray(mod.generar_senal(c2, c2+0.5, c2-0.5, c2, np.ones(120, dtype=int)))\n"
                "assert np.allclose(s1[:81], s2[:81], equal_nan=True), 'LOOK-AHEAD BIAS DETECTADO: la senal pasada cambio al alterar velas futuras [80:]'\n"
            )
            dest_sbx = SANDBOX_DIR / f"validado_{cid}_{sim.replace('#','')}.py"
            ok_j, msg_j = construir_y_verificar_jidoka(cid, cod, dest_sbx, despachar_con_reintento, sumario, smoke_code=smoke_mt5, max_rapido=3)
            if ok_j and dest_sbx.exists():
                cod = dest_sbx.read_text(encoding="utf-8")

        ok1, d1 = qa_g1(cod, wi_qa)
        if "[ERROR:" in resp: time.sleep(15.0)
        if not ok1:
            desc += 1; g["stats_ucb"][enf_id]["n"] += 1; g["stats_ucb"][enf_id]["score"] += 1.0
            if "FAIL_AST" in d1 and not ok_j: encolar_fallo_tpm(cid, sim, cod, d1)
            print(f"[{cid} | {enf_id} | {sim}] -> RECHAZADO QA-G1 ({d1[:70]})", flush=True); continue

        res = probar_mt5(cod, sim)
        ver, pf = res.get("veredicto", "ERR"), float(res.get("pf_oos", 0.0) or 0.0)
        g["stats_ucb"][enf_id]["n"] += 1; g["stats_ucb"][enf_id]["score"] += min(10.0, max(1.0, pf * 2.5))

        if ver == "CAMPEON_STAGE_GATE":
            camp += 1; g["campeones"] += 1
            (CAMP_DIR / f"{cid}_{sim.replace('#','')}.py").write_text(cod, encoding="utf-8")
            with INDICE_FILE.open("a", encoding="utf-8") as f: f.write(f"| {cid} | {enf_id} ({sim}) | {pf} | {res['mediana_20x_dias']} | {res['supervivencia_pct']}% | BW={res['pf_blind_walk']} | **CAMPEON G4** |\n")
            print(f"[{cid} | {enf_id} | {sim}] -> *** CAMPEON QA-G4 *** (PF={pf} | Med20x={res['mediana_20x_dias']}d)", flush=True)
        else:
            desc += 1; mot = f"PF={pf} vs BW={res.get('pf_blind_walk','?')} | Med20x={res.get('mediana_20x_dias','?')}d | Sup={res.get('supervivencia_pct','?')}%"
            fallos.append(f"{enf_id}({sim}): {mot}")
            with CEM_FILE.open("a", encoding="utf-8") as f: f.write(f"- **{cid} ({enf_id}/{sim}):** {ver} -> {mot}\n")
            print(f"[{cid} | {enf_id} | {sim}] -> DESCARTADO ({mot})", flush=True)
        time.sleep(6.0)

    _, n_dir = despachar_con_reintento(("gerente",), f"Como Auto-Kaizen, audita Sesion #{ses} (Campeones={camp}, Fallos={fallos[-4:]}) y escribe en 1 linea la NUEVA DIRECTIVA TRIZ:", sumario)
    g["directiva_triz"], g["sesion"] = n_dir.strip(), ses + 1
    GENOMA_GEN2.write_text(json.dumps(g, indent=2, ensure_ascii=False), encoding="utf-8")
    print("=" * 95 + f"\n CIERRE S&OP SESION #{ses} | Evaluados={it} | Campeones={camp} | Nueva Directiva: {g['directiva_triz']}\n" + "=" * 95)

if __name__ == "__main__":
    correr()
