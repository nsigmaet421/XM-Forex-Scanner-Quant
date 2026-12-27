"""
PILOTO DE AUDITORIA Y CALIBRACION DE 1 DIA (INGENIERIA INDUSTRIAL + LOGISTICA + TOKENOMICS)
Ejecuta micro-ciclos instrumentados (4m T1 + 4m T2 + Jidoka + Ing. Industrial ISO) y registra metricas reales
para calcular el Punto Dulce de duracion de turnos, balanceo de carga y calidad.
"""
import csv, json, sys, time, urllib.request
from datetime import datetime
from pathlib import Path

sys.path.insert(0, r"C:\Users\net42\combo_router")
sys.path.insert(0, r"C:\Users\net42\combo_router\incubadora_gen2")

from planta_completa_50 import REPO_DIR, OUT_DIR, despachar_con_reintento
import fabrica_evolutiva_kaizen as turno1_teoria
import orquestador_incubadora_gen2 as turno2_mt5
from taller_tpm import procesar_taller_tpm
from ingenieria_industrial_iso import auditar_y_estandarizar_proceso, ejecutar_mejora_continua_jidoka

CSV_CALIB = OUT_DIR / "TELEMETRIA_CALIBRACION_1DIA.csv"

def _snapshot_health() -> dict:
    try:
        return json.loads(urllib.request.urlopen("http://" + "127.0.0.1" + ":8318/health", timeout=4).read().decode("utf-8"))
    except Exception:
        return {}

def correr_bloque_calibracion(bloques: int = 3, seg_t1: int = 240, seg_t2: int = 240):
    h0 = _snapshot_health()
    if not h0:
        print("[PARO ANDON] Router 8318 apagado. Enciende router_multi.py en la otra pestana primero.")
        return

    sumario = (REPO_DIR / "SUMARIO_ARQUITECTURA_KAIZEN.md").read_text(encoding="utf-8")
    nuevo_csv = not CSV_CALIB.exists()
    with CSV_CALIB.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nuevo_csv:
            w.writerow(["timestamp", "bloque", "dur_t1_s", "dur_t2_s", "rutas_verdes", "tpm_msg", "observacion"])

        for b in range(1, bloques + 1):
            print("\n" + "=" * 90)
            print(f" PILOTO CALIBRACION DIA 1 | BLOQUE #{b}/{bloques} | T1={seg_t1}s | T2={seg_t2}s")
            print("=" * 90)

            t_ini = time.perf_counter()
            turno1_teoria.DURACION_OLA_SEG = seg_t1
            turno1_teoria.ejecutar_piloto()
            dt1 = round(time.perf_counter() - t_ini, 1)

            t_ini2 = time.perf_counter()
            turno2_mt5.DURACION_SESION_SEG = seg_t2
            turno2_mt5.correr()
            dt2 = round(time.perf_counter() - t_ini2, 1)

            print("\n>>> [TURNO 3 - JIDOKA & TPM] Validando reparaciones...")
            msgs_tpm = []
            for _ in range(4):
                m = procesar_taller_tpm(despachar_con_reintento, sumario)
                print("   ", m)
                msgs_tpm.append(m)
                if "Cola limpia" in m: break

            h_now = _snapshot_health()
            verdes = sum(1 for r in h_now.get("rutas", {}).values() if r.get("estado") == "VERDE_ACTIVO")
            w.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), b, dt1, dt2, verdes, " | ".join(msgs_tpm), f"Rutas verdes={verdes}"])
            f.flush()

            print("\n>>> [TURNO 4 - AUDITORIA ING. INDUSTRIAL & LOGISTICA] Analizando telemetria del bloque...")
            ctx = f"Bloque {b}/{bloques}: T1 real={dt1}s, T2 real={dt2}s, Rutas verdes={verdes}, TPM={msgs_tpm}"
            dict_iso = auditar_y_estandarizar_proceso(despachar_con_reintento, f"CALIBRACION_BLOQUE_{b}", contexto_tecnico=ctx, sumario_planta=sumario)
            print("   ", ejecutar_mejora_continua_jidoka(despachar_con_reintento, dict_iso, sumario))

if __name__ == "__main__":
    correr_bloque_calibracion(bloques=1, seg_t1=540, seg_t2=500)
