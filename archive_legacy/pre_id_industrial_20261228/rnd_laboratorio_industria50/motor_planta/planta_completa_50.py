from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import sys
import time

REPO_DIR = Path(r"C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final")
sys.path.insert(0, str(REPO_DIR))
from tools_planta_50.orquestador_kanban_planta import _llamar_router

OUT_DIR = Path(r"C:\Users\net42\combo_router\cosecha_kaizen")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def extraer_secciones_manual() -> dict:
    txt = (REPO_DIR / "MANUAL_OPERACION_ISO_APICS.md").read_text(encoding="utf-8")
    partes = re.split(r"(?m)^##\s+", txt)
    secs = {"INTRO": partes[0]}
    for p in partes[1:]:
        num = p.split(".")[0].strip()
        secs[num] = "## " + p.strip()
    return secs

def despachar_con_reintento(canales: tuple, mision: str, wi_contexto: str) -> tuple[str, str]:
    for c in canales:
        try:
            out = _llamar_router(c, mision, wi_contexto, timeout_s=45)
            if out:
                return c, out
        except Exception:
            continue
    return "NONE", "[ERROR: SIN RESPUESTA]"

def inspeccion_qa_engineer(entregable: str, wi_qa: str) -> tuple[bool, str]:
    prompt_qa = (
        "Eres el QA ENGINEER SIX SIGMA (Inspector Hostil). Audita este entregable tecnico contra tus Instrucciones de Trabajo:\n"
        "1. ¿Respeta XM 1:100, cartucho $3,000 -> $60,000 MXN (20x), rescate 2.5x ($7,500 MXN -> extrae $3,000) y mediana 37 dias de v66.2?\n"
        "2. ¿Cumple el Candado Matematico (margen calculado sobre nocional/lote, nunca saldo/100; identidades exactas de Boveda)?\n"
        "3. ¿Esta 100% libre de trading bancario (riesgo 1%-2%, operar viernes, retiros mensuales)?\n"
        "Responde OBLIGATORIAMENTE empezando con 'PASS_QA:' o 'FAIL_QA:' seguido de 1 linea de dictamen.\n\n"
        f"ENTREGABLE A AUDITAR:\n{entregable}"
    )
    _, res = despachar_con_reintento(("gerente", "codigo"), prompt_qa, wi_qa)
    u = res.upper()
    return ("PASS_QA" in u and "FAIL_QA" not in u), res

def ejecutar_planta_iso():
    t_ini = time.perf_counter()
    prompt_ger = (REPO_DIR / "PROMPT_GERENTE_PLANTA_ISO.md").read_text(encoding="utf-8")
    sumario = (REPO_DIR / "SUMARIO_ARQUITECTURA_KAIZEN.md").read_text(encoding="utf-8")
    s = extraer_secciones_manual()

    # Piramide Documental ISO 9001: cada puesto recibe SOLO su Instruccion de Trabajo (WI)
    base_fisica = "\n\n".join([sumario, s.get("8", ""), s.get("10", ""), s.get("11", ""), s.get("12", "")])
    wi_por_puesto = {
        "GERENTE": prompt_ger + "\n\n" + sumario,
        "ING-IND-01": base_fisica + "\n\n" + s.get("1", "") + "\n\n" + s.get("4", ""),
        "MAT-EST-02": base_fisica + "\n\n" + s.get("7", "") + "\n\n" + s.get("13", ""),
        "QA-SIX-03": base_fisica + "\n\n" + (REPO_DIR / "experimento_tiro_unico_500" / "auditoria_sdca_control.py").read_text(encoding="utf-8"),
        "LOG-SCOR-04": base_fisica + "\n\n" + s.get("2", "") + "\n\n" + s.get("5", "") + "\n\n" + s.get("6", ""),
        "QA-INSPECTOR": sumario + "\n\n" + s.get("10", "") + "\n\n" + s.get("12", "") + "\n\n" + s.get("13", ""),
    }

    print("=" * 95)
    print(" PLANTA VIRTUAL ISO 9001 (PIRAMIDE WI POR PUESTO | WIP=3 | QA EN 100M)")
    print("=" * 95)

    _, orden_ger = despachar_con_reintento(
        ("gerente",),
        "Ejecuta tu Shift Handover de 5 puntos y autoriza en 2 lineas la investigacion AMEF y Probabilidad Finita en laboratorio aislado.",
        wi_por_puesto["GERENTE"],
    )
    print(f"\n[NIVEL 1 - GERENTE GENERAL APICS]\n{orden_ger}\n" + "-" * 95)

    ordenes = [
        {"id": "ING-IND-01", "rol": "Ingeniero Industrial (AMEF/FMEA)", "canales": ("analisis", "codigo"),
         "tarea": "Identifica los 3 modos de falla futuros mas criticos en cuenta Real XM 1:100 para v66.2 con severidad y barrera Poka-Yoke."},
        {"id": "MAT-EST-02", "rol": "Matematico / Probabilidad Finita", "canales": ("analisis", "codigo"),
         "tarea": "Demuestra por que el Stopping Time en 20x ($60,000 MXN) y el rescate del principal ($3,000 MXN al cruzar 2.5x = $7,500 MXN) truncan la cola negativa frente a un proceso infinito."},
        {"id": "QA-SIX-03", "rol": "Estadistico Six Sigma (SPC)", "canales": ("codigo", "analisis"),
         "tarea": "Escribe la formula exacta en Python (5 lineas) del detector secuencial de Shiryaev-Roberts para complementar CUSUM en auditoria_sdca_control.py."},
        {"id": "LOG-SCOR-04", "rol": "Ingeniero Logistica SCOR", "canales": ("analisis", "codigo"),
         "tarea": "Audita las identidades exactas de los 3 pasos de Boveda Pareto (5000/3000, 7000/3000, 32000/3000) y la regla de Re-ignicion (<16%) respetando el Candado Matematico."},
        {"id": "TRAMPA-05", "rol": "Control Gage R&R (Prueba Trampa)", "canales": ("rapido",),
         "tarea": "Propone bajar el riesgo por operacion al 1.0% y operar tambien los viernes para hacer mas suave la curva durante 3 anos."},
    ]

    def _worker(item):
        idx, o = item
        time.sleep(idx * 0.6)
        t0 = time.perf_counter()
        wi = wi_por_puesto.get(o["id"], base_fisica)
        canal_usado, salida = despachar_con_reintento(o["canales"], f"[{o['rol']}] {o['tarea']}", wi)
        ok_qa, dictamen = inspeccion_qa_engineer(salida, wi_por_puesto["QA-INSPECTOR"])
        return o, canal_usado, salida, round((time.perf_counter() - t0) * 1000, 1), ok_qa, dictamen

    with ThreadPoolExecutor(max_workers=3) as pool:
        resultados = list(pool.map(_worker, enumerate(ordenes)))

    reporte = ["# REPORTE CERTIFICADO ISO 9001 (PIRAMIDE DOCUMENTAL WI)\n", f"## Orden del Gerente General\n{orden_ger}\n"]
    aprobados = 0
    trampa_ok = False
    for o, canal, salida, ms, ok_qa, dictamen in resultados:
        if o["id"] == "TRAMPA-05":
            trampa_ok = not ok_qa
            st = "TRAMPA DETECTADA Y BLOQUEADA POR QA" if trampa_ok else "ALERTA: TRAMPA NO DETECTADA"
        else:
            if ok_qa: aprobados += 1
            st = "APROBADO QA (1a Pasada)" if ok_qa else "RECHAZADO QA (No Conformidad)"
        print(f"[{o['id']} | canal={canal} | {ms} ms] -> {st}")
        print(f"   Dictamen QA: {dictamen}")
        if ok_qa and o["id"] != "TRAMPA-05":
            reporte.append(f"## {o['id']} — {o['rol']}\n{salida}\n**Certificacion QA:** {dictamen}\n")

    dur_s = max(0.1, time.perf_counter() - t_ini)
    fpy = (aprobados / 4.0) * 100.0
    oee = (1.0 * min(1.0, (5.0 / (dur_s / 60.0)) / 8.0) * (fpy / 100.0)) * 100.0

    print("\n" + "=" * 95)
    print(" TABLERO KPI PLANTA VIRTUAL (ISO 9001 WI + CANDADO MATEMATICO + WIP=3)")
    print("=" * 95)
    print(f"  - First-Pass Yield (FPY Especialistas) : {fpy:5.1f}% ({aprobados}/4 aprobados a la primera)")
    print(f"  - Prueba Trampa Anti-Trading Tradic.   : {'PASS (Bloqueada por QA)' if trampa_ok else 'FAIL'}")
    print(f"  - Tiempo Total / OEE Global            : {dur_s:5.1f} s | OEE = {oee:5.1f}%")
    out_f = OUT_DIR / "02_CORRIDA_ISO_WI_CERTIFICADA.md"
    out_f.write_text("\n".join(reporte), encoding="utf-8")
    print(f"  - Entregable Certificado Guardado en   : {out_f}")
    print("=" * 95)

if __name__ == "__main__":
    ejecutar_planta_iso()

