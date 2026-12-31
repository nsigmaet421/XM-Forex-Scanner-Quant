import sys
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

CSV_TRIALS = Path(__file__).resolve().parent / "registro_ensayos.csv"

def registrar_ensayo(hipotesis: str, activo: str, pf_oos: float, ev_r: float, veredicto: str) -> None:
    fila = pd.DataFrame([{
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "hipotesis": hipotesis,
        "activo": activo,
        "pf_oos": round(pf_oos, 3),
        "ev_r": round(ev_r, 4),
        "veredicto": veredicto.upper(),
    }])
    if CSV_TRIALS.exists():
        df = pd.concat([pd.read_csv(CSV_TRIALS), fila], ignore_index=True)
    else:
        df = fila
    df.to_csv(CSV_TRIALS, index=False)
    print(f"[TRIAL REGISTRY] Ensayo #{len(df)} registrado | {activo} | {hipotesis} -> {veredicto.upper()}")

def main() -> None:
    if len(sys.argv) >= 6:
        registrar_ensayo(sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
    elif CSV_TRIALS.exists():
        df = pd.read_csv(CSV_TRIALS)
        print(f"Total Ensayos Historicos Registrados (M): {len(df)} | Aprobados: {(df['veredicto']=='APROBADO').sum()} | Vetados: {(df['veredicto']=='VETADO').sum()}")
    else:
        print("Uso: py quant_lab/trial_registry.py <HIPOTESIS> <ACTIVO> <PF_OOS> <EV_R> <APROBADO|VETADO>")

if __name__ == "__main__":
    main()