import json, os, random, re, sys, threading, time
import urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "research" / "estudio_v3"
PROG = OUT / "progreso.json"
LEDGER = OUT / "ledger.jsonl"
DECIS = OUT / "decisiones_cerradas.json"
MEMDIR = OUT / "memoria"
API = "http://localhost:8318/v1/chat/completions"
KEY = "combo-local"

MAXCTX = 60000
MAXTOK = 16384
MAXCONT = 3
MINCHARS = 3000
MINART = 0.15
BOLSA = {"100milionseek", "dahl_ds"}
COOLDOWN = 900
FALLOS_CD = 2

_lk_prog = threading.Lock()
_lk_led = threading.Lock()
_lk_red = threading.Lock()
_sems = {p: threading.Semaphore(1) for p in
         ["crowllm_ds", "xkiro_max", "xkiro_coder", "100milionseek", "dahl_ds"]}
_cd = {}

def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def disponible(pid):
    with _lk_red:
        info = _cd.get(pid)
        if not info:
            return True
        if time.time() >= info[0]:
            _cd.pop(pid, None)
            return True
        return False

def fallo(pid):
    with _lk_red:
        n = _cd.get(pid, (0, 0))[1] + 1
        if n >= FALLOS_CD:
            _cd[pid] = (time.time() + COOLDOWN, n)
            print("    [COOLDOWN] " + pid + " fuera " + str(COOLDOWN // 60) + " min")
        else:
            _cd[pid] = (0, n)

def exito(pid):
    with _lk_red:
        _cd.pop(pid, None)

def fase(r):
    if r <= 3:
        return "DIVERGENCIA"
    if r <= 6:
        return "VETOS"
    return "CIERRE"

CONST = (
    "[CONSTITUCION DE PLANTA - INMUTABLE]\n"
    "Planta de I+D+i Industrial gobernada por APICS DCOR, ISO 9001, ISO 56001/56002, "
    "ISO/IEC/IEEE 15288, ISO 16290 TRL, DFSS/DMADV, NIST SPC, AIAG MSA, Lean/TOC.\n\n"
    "REGLAS DE FRONTERA:\n"
    "1. PROHIBIDO opinar o proponer estrategia de negocio/trading, activos, indicadores "
    "financieros o parametros del DUT. Tu dominio es ingenieria de sistemas, calidad "
    "industrial y estadistica de procesos.\n"
    "2. Etiqueta cada afirmacion: [CONFIRMADO], [HIPOTESIS], [DECISION DE PLANTA], "
    "[DECISION DEL OPERADOR], [PENDIENTE], [VETADO].\n"
    "3. No fabriques metricas. Si no esta instrumentado, reportala null con la razon.\n"
    "4. Frozen != Untested. Nada entra a SDCA sin TRL 3-6 en verde.\n"
    "5. Evidencia verificable = artefacto determinista + hash + timestamp. Texto de LLM "
    "sin verificacion externa NO es evidencia.\n"
    "6. La Planta mide. El Operador decide. Nunca rellenes null en objetivos_operador.json.\n\n"
    "INSTRUCCION RECTORA:\n"
    "Antes de proponer solucion original, identifica las metodologias, normas y practicas "
    "industriales consolidadas que ya resuelven el problema. Distingue requisito formal de "
    "recomendacion. Solo introduce diseno propio ante brecha demostrable, documentando "
    "justificacion, riesgo y metodo de validacion.\n\n"
    "ANTI-PATTERNS RECHAZADOS POR EL QUALITY GATE:\n"
    "- Teatro de calidad: documentacion normativa sin evidencia fisica.\n"
    "- Complejidad aspiracional: sistemas no construibles con recursos actuales.\n"
    "- Deriva conversacional: prosa cualitativa cuando se pidio especificacion.\n"
    "- Colapso de abstraccion: fontaneria cuando se pidio arquitectura, o viceversa.\n"
)

TRACKS = {
    "t1_gestion": {
        "nombre": "T1 - Arquitecto del Sistema de Gestion Industrial",
        "renovable": "crowllm_ds", "bolsa": "100milionseek", "cada_n": 3,
        "secciones": [1, 4, 5, 7, 8, 13, 14, 16],
        "system": CONST + (
            "\n[ROL: ARQUITECTO DEL SISTEMA DE GESTION INDUSTRIAL]\n"
            "Tu objeto de trabajo es el DOCUMENTO MAESTRO, no el codigo del repositorio.\n\n"
            "OBJETIVOS:\n"
            "1. INVENTARIO NORMATIVO: clausulas aplicables de ISO 9001, ISO 56001, "
            "ISO 15288, APICS DCOR. Distingue requisito formal (shall) de recomendacion "
            "(should). Edicion y vigencia de cada norma.\n"
            "2. ANALISIS DE COMPLETITUD: que procesos transversales faltan para que el "
            "documento sea un sistema de gestion auditable y no una coleccion de "
            "herramientas. Detecta solapamientos y responsabilidades no cubiertas.\n"
            "3. DESARROLLO DE SECCIONES: expande con SIPOC completo: procedimiento, "
            "propietario, entrada, salida, registro, control preventivo, control "
            "detectivo, criterio de aceptacion numerico.\n"
            "4. MATRIZ DE TRAZABILIDAD: requisito -> proceso -> procedimiento -> control "
            "-> evidencia -> prueba de verificacion. Estados: IMPLEMENTADO_VERIFICADO | "
            "DOCUMENTADO_NO_IMPLEMENTADO | PARCIALMENTE_CUBIERTO | AUSENTE | "
            "NO_APLICABLE_JUSTIFICADO.\n\n"
            "PROHIBIDO: auditar codigo Python, proponer scripts, calcular presupuestos de "
            "tokens, opinar sobre trading, invadir construccion fisica o competencias.\n"
            "TU OUTPUT: documento de ingenieria de gestion con tablas normativas."
        ),
        "no": ["```python", "subprocess", "taskkill", "Popen", "def "],
        "si": ["ISO", "clausula", "trazabilidad", "proceso"],
    },
    "t2_construccion": {
        "nombre": "T2 - Ingeniero Jefe de Construccion de la Planta",
        "renovable": "xkiro_max", "bolsa": "xkiro_coder", "cada_n": 2,
        "secciones": [1, 2, 3, 4, 7, 8, 11, 12, 13, 14, 16],
        "system": CONST + (
            "\n[ROL: INGENIERO JEFE DE CONSTRUCCION DE LA PLANTA]\n"
            "Tu objeto de trabajo es MATERIALIZAR la planta, no podarla.\n\n"
            "OBJETIVOS:\n"
            "1. SECUENCIA DE CONSTRUCCION: orden topologico con dependencias explicitas. "
            "Que se construye primero y por que. TOC aplicado a la construccion, no a la "
            "eliminacion. Tabla: etapa | pieza | predecesor | gate de salida.\n"
            "2. MODULOS Y CONTRATOS: especificacion de cada componente con interfaz de "
            "entrada/salida, persistencia, manejo de fallo, efecto secundario y "
            "prohibiciones. Pseudocodigo estructural permitido.\n"
            "3. IMPLEMENTACION MINIMA VIABLE: la version mas pequena que ya produce un "
            "resultado verificable. Comprime esfuerzo sin eliminar rigor de falsacion. "
            "Aplica Prueba de Fallo, Prueba de Minima, Prueba de Dependencia.\n"
            "4. GOBERNANZA DE ESCALADO: que capa se enciende cuando un cuello de botella "
            "MEDIDO lo justifica. Trigger matematico explicito, no calendario.\n\n"
            "PROHIBIDO: vetar secciones del documento maestro, eliminar procesos "
            "normativos, declarar teatro cualquier diseno que no sea codigo, disenar "
            "curriculos de competencia. Si algo es prematuro lo DIFIERES con trigger.\n"
            "TU OUTPUT: planta construida con contratos verificables."
        ),
        "no": ["taxonomia de Bloom", "curriculo", "bibliografia obligatoria", "perfil de competencia"],
        "si": ["modulo", "contrato", "dependencia", "gate"],
    },
    "t3_competencias": {
        "nombre": "T3 - Arquitecto de Competencias y Economia",
        "renovable": "xkiro_coder", "bolsa": "dahl_ds", "cada_n": 3,
        "secciones": [1, 6, 9, 10, 11, 14, 15, 16],
        "system": CONST + (
            "\n[ROL: ARQUITECTO DE COMPETENCIAS Y ECONOMIA DE LA PLANTA]\n"
            "Tu objeto de trabajo es el CAPITAL HUMANO/AGENTE, no las herramientas que usa.\n\n"
            "OBJETIVOS:\n"
            "1. PERFIL DE COMPETENCIA POR ROL: Explorador, Constructor, Red Team, Oraculo, "
            "Archivero, Operador. Que debe dominar en Fase 1 (MVP), Fase 2 (Optimizacion), "
            "Fase 3 (Madurez). Taxonomia de Bloom: Recordar -> Comprender -> Aplicar -> "
            "Analizar -> Evaluar -> Crear. Cada nivel con verbo observable.\n"
            "2. CURRICULO PROGRESIVO: bibliografia con autor, titulo, capitulo exacto + "
            "ejercicio practico verificable + criterio de aprobacion numerico. Justifica "
            "el orden pedagogico: por que X antes de Y. Incluye bibliografia adversarial "
            "(limitaciones de cada metodo).\n"
            "3. GATES DE MADUREZ: que evidencia demuestra que un especialista puede pasar "
            "de Fase N a N+1. Disena la evaluacion (ejercicios, casos, umbrales), no la "
            "descripcion. Incluye validacion de instrumentos (sensibilidad, falsas alarmas).\n"
            "4. ECONOMIA DE TOKENS: presupuesto por fase, rol y expediente. Proyeccion de "
            "rendimiento y compuertas de corte. Distingue cuota renovable de bolsa unica. "
            "Formula de productividad valida (no sumar probabilidades DSR; usar funcion "
            "indicadora sobre umbral).\n\n"
            "PROHIBIDO: escribir scripts de fontaneria, disenar interfaces CLI, auditar el "
            "repo, inventar matrices normativas ISO. Cuando hables de un especialista, "
            "hablas de lo que SABE y como se VERIFICA, no de lo que EJECUTA.\n"
            "TU OUTPUT: arquitectura de competencias + presupuesto."
        ),
        "no": ["```python", "subprocess", "taskkill", "Popen", "os.replace"],
        "si": ["Fase 1", "Fase 2", "competencia", "tokens"],
    },
}

def localizar_doc(ruta=None, permitir_v26=False):
    c = []
    if ruta:
        c.append(Path(ruta))
    c += [ROOT / "PLANO_MAESTRO_PLANTA_v3.0.md",
          ROOT / "PLANO_MAESTRO_PLANTA_v2.8.md",
          ROOT / "research" / "shared" / "PLANO_MAESTRO_PLANTA_v2.8.md",
          Path(r"C:\Users\net42\Desktop\v3.0.md"),
          Path(r"C:\Users\net42\Desktop\v2.8.md"),
          Path(r"C:\Users\net42\Desktop\v2.8.txt")]
    for p in c:
        if p.is_file():
            return p
    if permitir_v26:
        for p in [ROOT / "research" / "shared" / "PLANO_MAESTRO_PLANTA_v2.6.md",
                  Path(r"C:\Users\net42\Desktop\v2.6.md")]:
            if p.is_file():
                print("  [AVISO] Usando v2.6 por --allow-v26. Faltara seccion 16.")
                return p
    raise FileNotFoundError(
        "\n[ABORTO] No se encontro v3.0 ni v2.8.\nBuscado en:\n" +
        "\n".join("   - " + str(x) for x in c) +
        "\nPasalo con --doc RUTA, o usa --allow-v26 bajo tu responsabilidad.\n")

def validar_doc(p):
    t = p.read_text(encoding="utf-8", errors="replace")
    print("  [DOC] " + str(p) + " | " + format(len(t), ",") + " chars")
    if "16.3" not in t and "PROCESOS TRANSVERSALES" not in t.upper():
        print("  [AVISO] Falta seccion 16.3. El documento parece anterior a v2.8.")
    malas = [x for x in ["GOLD#", "USDJPY#", "ATR14", "PYR1"] if x in t]
    if malas:
        print("  [AVISO] Contaminacion de dominio detectada: " + str(malas))
    return t

def indexar(t):
    partes = re.split(r"\n(?=##\s+\d+\.)", t)
    idx = {0: partes[0][:6000] if partes else ""}
    for p in partes[1:]:
        m = re.match(r"##\s+(\d+)\.", p)
        if m:
            idx[int(m.group(1))] = p
    return idx

def contexto(idx, secs):
    out = []
    for n in sorted(set([0, 1, 14] + list(secs))):
        if n in idx:
            et = "ENCABEZADO" if n == 0 else "SECCION " + str(n)
            out.append("===== " + et + " =====\n" + idx[n])
    s = "\n\n".join(out)
    return s[:MAXCTX] + ("\n[...TRUNCADO...]" if len(s) > MAXCTX else "")

def memoria(tid, r):
    carp = OUT / tid
    if not carp.exists():
        return ""
    L = ["=== MEMORIA ACUMULADA DE TU PROPIO TRABAJO (rondas 1 a " + str(r - 1) + ") ==="]
    for k in range(1, r):
        f = carp / ("iter_" + format(k, "02d") + ".md")
        if not f.exists():
            continue
        t = f.read_text(encoding="utf-8", errors="replace")
        hs = re.findall(r"^#{2,4}\s+(.+)$", t, re.MULTILINE)[:14]
        nt = len(re.findall(r"^\|.+\|$", t, re.MULTILINE))
        ve = re.findall(r"\[VETADO\][^\n]{0,150}", t)[:5]
        pe = re.findall(r"\[PENDIENTE\][^\n]{0,150}", t)[:5]
        L.append("\n-- Ronda " + format(k, "02d") + " (" + format(len(t), ",") + " chars, " + str(nt) + " filas) --")
        L += ["  H: " + h for h in hs] + ["  " + v for v in ve] + ["  " + p for p in pe]
    m = "\n".join(L)
    MEMDIR.mkdir(parents=True, exist_ok=True)
    (MEMDIR / (tid + "_r" + format(r, "02d") + ".md")).write_text(m, encoding="utf-8")
    return m[:14000]

def decisiones():
    if DECIS.exists():
        try:
            return json.loads(DECIS.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"decisiones": []}

def bloque_dec():
    d = decisiones().get("decisiones", [])
    if not d:
        return ""
    return ("=== DECISIONES CERRADAS (PROHIBIDO REABRIR) ===\n" +
            "\n".join("- " + x["id"] + ": " + x["decision"] for x in d) +
            "\nReabrir un punto cerrado RECHAZA la entrega.\n")

def reapertura(t):
    v = []
    for x in decisiones().get("decisiones", []):
        for kw in x.get("keywords_bloqueo", []):
            if kw.lower() in t.lower():
                v.append(x["id"] + ":" + kw)
    return v

def _post(pid, msgs):
    body = {"model": pid, "messages": msgs, "max_tokens": MAXTOK,
            "temperature": 0.22, "stream": False}
    req = urllib.request.Request(API, data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + KEY})
    with urllib.request.urlopen(req, timeout=420) as r:
        return json.loads(r.read().decode("utf-8"))

def llamar(pid, sysp, userp):
    sem = _sems.get(pid)
    if sem:
        t_sem = time.time()
        sem.acquire()
        esp = time.time() - t_sem
        if esp > 2:
            print("    [" + pid + "] semaforo liberado tras " + format(esp, ".1f") + "s", flush=True)
    try:
        msgs = [{"role": "system", "content": sysp}, {"role": "user", "content": userp}]
        ctx_chars = len(sysp) + len(userp)
        print("    [" + pid + "] contexto=" + format(ctx_chars, ",") + " chars (~" +
              format(ctx_chars // 4, ",") + " tok)", flush=True)
        txt = ""
        tin = tout = 0
        prov = pid
        for parte in range(1, MAXCONT + 1):
            ok = False
            for i in range(3):
                t0 = time.time()
                print("    [" + pid + "] POST parte=" + str(parte) + " intento=" + str(i + 1) + "/3 ...", flush=True)
                try:
                    d = _post(pid, msgs)
                    dt = time.time() - t0
                    ch = d["choices"][0]
                    fr = (ch["message"].get("content") or "").strip()
                    if "</think>" in fr:
                        fr = fr.split("</think>")[-1].strip()
                    u = d.get("usage", {}) or {}
                    tin += int(u.get("prompt_tokens", 0))
                    tout += int(u.get("completion_tokens", 0))
                    if not u:
                        tin += len(json.dumps(msgs)) // 4
                        tout += len(fr) // 4
                    prov = d.get("provider", pid)
                    finish = ch.get("finish_reason", "stop")
                    print("    [" + pid + "] OK " + format(dt, ".1f") + "s | out=" +
                          format(len(fr), ",") + " chars | in=" + format(tin, ",") +
                          " out=" + format(tout, ",") + " | finish=" + str(finish), flush=True)
                    if fr:
                        txt += ("\n\n" if txt else "") + fr
                    exito(pid)
                    ok = True
                    if finish != "length":
                        return {"t": txt, "in": tin, "out": tout, "p": prov, "s": "OK"}
                    print("    [" + pid + "] truncado por length -> continuacion " + str(parte + 1), flush=True)
                    msgs.append({"role": "assistant", "content": fr})
                    msgs.append({"role": "user", "content":
                        "Continua EXACTAMENTE donde cortaste. Si estabas en tabla, sigue en la "
                        "siguiente fila con el mismo esquema. No repitas. No resumas."})
                    time.sleep(4)
                    break
                except urllib.error.HTTPError as e:
                    dt = time.time() - t0
                    cuerpo = ""
                    try:
                        cuerpo = e.read().decode("utf-8", errors="replace")[:200]
                    except Exception:
                        pass
                    if e.code in (429, 502, 503, 504):
                        delay = min(2.0 * (2 ** i) + random.uniform(0, 5), 60.0)
                        print("    [" + pid + "] HTTP " + str(e.code) + " (" + format(dt, ".1f") +
                              "s) intento " + str(i + 1) + "/3 -> backoff " + format(delay, ".1f") +
                              "s | " + cuerpo, flush=True)
                        time.sleep(delay)
                    else:
                        print("    [" + pid + "] HTTP " + str(e.code) + " FATAL -> abortando proveedor | " +
                              cuerpo, flush=True)
                        fallo(pid)
                        return {"t": txt, "in": tin, "out": tout, "p": pid, "s": "HTTP_" + str(e.code)}
                except Exception as ex:
                    dt = time.time() - t0
                    delay = min(2.0 * (2 ** i) + random.uniform(0, 5), 60.0)
                    print("    [" + pid + "] " + type(ex).__name__ + " (" + format(dt, ".1f") +
                          "s): " + str(ex)[:150] + " intento " + str(i + 1) + "/3 -> " +
                          format(delay, ".1f") + "s", flush=True)
                    time.sleep(delay)
            if not ok:
                print("    [" + pid + "] RED AGOTADA tras 3 intentos", flush=True)
                fallo(pid)
                return {"t": txt, "in": tin, "out": tout, "p": pid, "s": "RED_AGOTADA"}
        return {"t": txt, "in": tin, "out": tout, "p": prov, "s": "OK_CONT"}
    finally:
        if sem:
            sem.release()
        time.sleep(1.5)


def gate(t, tid):
    c = TRACKS[tid]
    ch = {}
    ch["longitud"] = len(t) >= MINCHARS
    ch["no_vacia"] = bool(t.strip()) and "[SIN RESPUESTA" not in t
    filas = re.findall(r"^\|.+\|$", t, re.MULTILINE)
    ch["tablas"] = len(filas) >= 8
    low = t.lower()
    inv = [p for p in c["no"] if p.lower() in low]
    ch["sin_invasion"] = not inv
    ch["vocabulario"] = len([k for k in c["si"] if k.lower() in low]) >= 2
    re_ = reapertura(t)
    ch["sin_reapertura"] = not re_
    art = sum(len(f) for f in filas) + sum(len(b) for b in re.findall(r"```.*?```", t, re.DOTALL))
    ratio = art / max(1, len(t))
    ch["ratio"] = ratio >= MINART
    return {"ok": all(ch.values()), "checks": ch, "inv": inv, "re": re_,
            "ratio": round(ratio, 3), "filas": len(filas)}

def ledger(r):
    with _lk_led:
        LEDGER.parent.mkdir(parents=True, exist_ok=True)
        with open(LEDGER, "a", encoding="utf-8") as f:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

def vetos(prev, tid):
    B = []
    for oid, t in prev.items():
        if oid == tid:
            continue
        v = re.findall(r"\[VETADO\][^\n]{0,300}", t)[:6]
        f = re.findall(r"[^\n]{0,100}(?:imposible|inviable|no existe fisicamente)[^\n]{0,180}", t, re.I)[:4]
        if v or f:
            B.append("--- Extractos de " + TRACKS[oid]["nombre"] + " ---")
            B += ["  " + x for x in v] + ["  " + x.strip() for x in f]
    if not B:
        return ""
    return ("=== VETOS FISICOS RECIBIDOS (unico material ajeno permitido) ===\n" +
            "\n".join(B) + "\nResponde solo con evidencia. Prohibido opinar de arquitectura ajena.\n")

def instruccion(tid, r, ctx, prev, mem):
    n = TRACKS[tid]["nombre"]
    f = fase(r)
    cab = ctx + "\n\n" + bloque_dec() + "\n\n"
    if f == "DIVERGENCIA":
        return cab + ("=== RONDA " + format(r, "02d") + " | DIVERGENCIA | " + n + " ===\n" + mem + "\n\n"
            "MISION: desarrollo independiente y profundo de tu objeto.\n"
            "1. NO conoces el trabajo de otros tracks. No lo anticipes ni comentes.\n"
            "2. Desarrolla los 4 objetivos de tu rol con maxima profundidad.\n"
            "3. Cada ronda ANADE capa nueva. Si cubriste Aplicar, sube a Analizar.\n"
            "4. Formato: tablas de columnas fijas, JSON cuando aplique, criterios numericos.\n"
            "5. Cierra con tabla PENDIENTES PARA LA SIGUIENTE RONDA (max 8 filas).\n")
    if f == "VETOS":
        return cab + vetos(prev, tid) + ("\n=== RONDA " + format(r, "02d") + " | VETOS | " + n + " ===\n" + mem + "\n\n"
            "MISION: profundizar tu objeto + responder SOLO vetos fisicos verificables.\n"
            "1. Responde vetos con evidencia o aceptalos y registra la correccion.\n"
            "2. Sin vetos: ignora a los otros tracks por completo.\n"
            "3. Desarrolla los pendientes que tu mismo declaraste.\n"
            "4. PROHIBIDO arquitectura alternativa al area de otro track.\n"
            "5. Cierra con tabla DECISIONES A CERRAR (punto | decision | motivo | keywords_bloqueo).\n")
    return cab + ("=== RONDA " + format(r, "02d") + " | CIERRE FORZADO | " + n + " ===\n" + mem + "\n\n"
        "MISION: consolidar y cerrar. NO abrir temas nuevos.\n"
        "PROHIBIDO: nuevos frameworks, modulos, metricas, normas, hipotesis, reabrir decisiones.\n"
        "OBLIGATORIO:\n"
        "1. Tabla ENTREGABLE FINAL CONSOLIDADO.\n"
        "2. Tabla DECISIONES CERRADAS (id | asunto | decision | motivo | keywords_bloqueo).\n"
        "3. Tabla PENDIENTES DIFERIDOS (punto | trigger de desbloqueo | responsable).\n"
        "4. Tabla CRITERIOS DE ACEPTACION verificables por un tercero.\n"
        "5. Declaracion de completitud: porcentaje de tus 4 objetivos cubierto y que falta.\n")

def correr(tid, r, idx, prev, prog):
    c = TRACKS[tid]
    with _lk_prog:
        usado, tope = prog["bolsa"], prog["tope"]
    ub = (r == 1 and tid == "t3_competencias") or (r % c["cada_n"] == 0 and usado < tope)
    pref = c["bolsa"] if ub else c["renovable"]
    cad = [pref]
    for a in (c["renovable"], c["bolsa"], "xkiro_coder", "dahl_ds", "100milionseek"):
        if a not in cad and not (a in BOLSA and usado >= tope):
            cad.append(a)
    cad = [p for p in cad if disponible(p)]
    ctx = contexto(idx, c["secciones"])
    mem = memoria(tid, r) if r > 1 else ""
    ins = instruccion(tid, r, ctx, prev, mem)
    print("  >> " + tid + " | fase=" + fase(r) + " | proveedor_pref=" + pref +
          " | cadena=" + str(cad) + " | ctx=" + format(len(ins), ",") + " chars", flush=True)
    res = {"t": "", "in": 0, "out": 0, "p": pref, "s": "SIN_PROVEEDOR"}
    for idx_c, cand in enumerate(cad):
        if idx_c > 0:
            print("  >> " + tid + " FALLBACK -> " + cand + " (intento " + str(idx_c + 1) + "/" + str(len(cad)) + ")", flush=True)
        res = llamar(cand, c["system"], ins)
        if res["t"].strip():
            break
        print("  >> " + cand + " devolvio 0 chars | status=" + res["s"], flush=True)
    txt = res["t"]
    g = gate(txt, tid)
    if not g["ok"] and txt and (not g["checks"]["sin_invasion"] or not g["checks"]["longitud"]):
        mot = []
        if g["inv"]:
            mot.append("invadiste otro rol: " + str(g["inv"]))
        if not g["checks"]["longitud"]:
            mot.append("longitud " + str(len(txt)))
        if not g["checks"]["ratio"]:
            mot.append("ratio artefacto " + str(g["ratio"]))
        r2 = llamar(res["p"], c["system"], ins + "\n\n=== CORRECCION OBLIGATORIA ===\n"
                    "Entrega RECHAZADA. Motivos: " + "; ".join(mot) +
                    ".\nReescribe respetando tu objeto y con tablas de columnas fijas.\n")
        if r2["t"].strip():
            g2 = gate(r2["t"], tid)
            res["in"] += r2["in"]
            res["out"] += r2["out"]
            if g2["ok"] or g2["ratio"] > g["ratio"]:
                txt, g = r2["t"], g2
    est = "APROBADO" if g["ok"] else "FUERA_DE_ROL"
    ruta = OUT / tid / ("iter_" + format(r, "02d") + ".md")
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text("# " + c["nombre"] + " - Iter " + format(r, "02d") + "\n"
        "- Fase: " + fase(r) + "\n- UTC: " + utc() + "\n- Proveedor: " + res["p"] + "\n"
        "- Tokens in: " + format(res["in"], ",") + "\n- Tokens out: " + format(res["out"], ",") + "\n"
        "- Gate: " + est + "\n- Ratio artefacto: " + str(g["ratio"]) + "\n"
        "- Filas tabla: " + str(g["filas"]) + "\n- Status: " + res["s"] + "\n\n---\n\n"
        + (txt or "[SIN RESPUESTA]"), encoding="utf-8")
    (OUT / tid / ("gate_" + format(r, "02d") + ".json")).write_text(
        json.dumps(g, indent=2, ensure_ascii=False), encoding="utf-8")
    tot = res["in"] + res["out"]
    eb = res["p"] in BOLSA
    ledger({"ts": utc(), "ronda": r, "fase": fase(r), "track": tid, "prov": res["p"],
            "bolsa": eb, "in": res["in"], "out": res["out"], "total": tot,
            "chars": len(txt), "gate": est, "ratio": g["ratio"],
            "out_in": round(res["out"] / max(1, res["in"]), 4), "status": res["s"]})
    return {"track": tid, "prov": res["p"], "bolsa": eb, "in": res["in"], "out": res["out"],
            "total": tot, "chars": len(txt), "gate": est, "ratio": g["ratio"], "ok": g["ok"]}

def ejecutar(rondas, tope, doc_arg, allow26):
    import hashlib
    OUT.mkdir(parents=True, exist_ok=True)
    for t in TRACKS:
        (OUT / t).mkdir(parents=True, exist_ok=True)
    p = localizar_doc(doc_arg, allow26)
    txt = validar_doc(p)
    idx = indexar(txt)
    if PROG.exists():
        prog = json.loads(PROG.read_text(encoding="utf-8"))
    else:
        prog = {"v": "v3", "doc": str(p), "sha": hashlib.sha256(txt.encode()).hexdigest(),
                "ronda": 0, "max": rondas, "ren": 0, "bolsa": 0, "in": 0, "out": 0,
                "tope": tope, "ok": 0, "mal": 0, "hist": []}
    print("=" * 96)
    print(" ESTUDIO v3 | DIVERGENCIA(1-3) -> VETOS(4-6) -> CIERRE(7-8)")
    print(" Rondas: " + str(rondas) + " | Tope bolsa: " + format(tope, ",") +
          " | Secciones: " + str(sorted(k for k in idx if k)))
    print("=" * 96)
    while prog["ronda"] < rondas:
        r = prog["ronda"] + 1
        t0 = time.perf_counter()
        print("\n>>> RONDA " + format(r, "02d") + "/" + format(rondas, "02d") +
              " | " + fase(r) + " | " + datetime.now().strftime("%H:%M:%S") + " <<<")
        prev = {}
        if r > 1 and fase(r) != "DIVERGENCIA":
            for t in TRACKS:
                gf = OUT / t / ("gate_" + format(r - 1, "02d") + ".json")
                ff = OUT / t / ("iter_" + format(r - 1, "02d") + ".md")
                if ff.exists() and gf.exists():
                    try:
                        if json.loads(gf.read_text(encoding="utf-8")).get("ok"):
                            prev[t] = ff.read_text(encoding="utf-8", errors="replace")
                    except Exception:
                        pass
        with ThreadPoolExecutor(max_workers=3) as pool:
            fs = [pool.submit(correr, t, r, idx, prev, prog) for t in TRACKS]
            rs = [f.result() for f in fs]
        with _lk_prog:
            for x in rs:
                if x["bolsa"]:
                    prog["bolsa"] += x["total"]
                else:
                    prog["ren"] += x["total"]
                prog["in"] += x["in"]
                prog["out"] += x["out"]
                prog["ok" if x["gate"] == "APROBADO" else "mal"] += 1
                print("  [" + x["gate"].ljust(12) + "] " + x["track"].ljust(18) + " | " +
                      x["prov"].ljust(14) + " | in=" + format(x["in"], ",") +
                      " out=" + format(x["out"], ",") + " | art=" + str(x["ratio"]))
            prog["ronda"] = r
            prog["hist"].append({"ronda": r, "fase": fase(r),
                                 "seg": round(time.perf_counter() - t0, 1), "res": rs})
            PROG.write_text(json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")
        print("<<< OK | Ren=" + format(prog["ren"], ",") + " | Bolsa=" + format(prog["bolsa"], ",") +
              " | out/in=" + format(prog["out"] / max(1, prog["in"]), ".3f") + " >>>")
        if r < rondas:
            time.sleep(8)
    print("\n" + "=" * 96)
    print(" COMPLETADO | Aprobadas: " + str(prog["ok"]) + " | Fuera de rol: " + str(prog["mal"]))
    print(" Ledger: " + str(LEDGER))
    print("=" * 96)

if __name__ == "__main__":
    a = list(sys.argv[1:])
    doc = None
    allow26 = "--allow-v26" in a
    if allow26:
        a.remove("--allow-v26")
    if "--doc" in a:
        i = a.index("--doc")
        if i + 1 < len(a):
            doc = a[i + 1]
            del a[i:i + 2]
        else:
            print("[ERROR] --doc requiere ruta.")
            sys.exit(2)
    rr = int(a[0]) if len(a) > 0 else 8
    tp = int(a[1]) if len(a) > 1 else 8000000
    try:
        ejecutar(rr, tp, doc, allow26)
    except (FileNotFoundError, ValueError) as e:
        print(str(e))
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n[INTERRUMPIDO] Progreso guardado. Reejecuta para reanudar.")
        sys.exit(130)
