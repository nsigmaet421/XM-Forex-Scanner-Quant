"""
DIRECTOR CORPORATIVO APICS S&OP (FLUJO ENCADENADO ZERO-BLOAT)
Fase A: Fabrica Teorica & Meta-Kaizen (10 min) -> Fase B: Incubadora Ciber-Fisica MT5 (10 min)
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, r"C:\Users\net42\combo_router")
sys.path.insert(0, r"C:\Users\net42\combo_router\incubadora_gen2")

import fabrica_evolutiva_kaizen as fab_teoria
import orquestador_incubadora_gen2 as inc_gen2
from destilador_ejecutivo_sop import destilar_boletin_unico

def ejecutar_turno_corporativo(ciclos: int = 1):
    for c in range(1, ciclos + 1):
        print("\n" + "#" * 95)
        print(f" TURNO CORPORATIVO S&OP #{c}/{ciclos} — FLUJO ENCADENADO (TEORIA -> INCUBADORA MT5)")
        print("#" * 95)

        # Fase A: 10 minutos de Mineria Cientifica + Auto-Kaizen Estructural
        fab_teoria.DURACION_OLA_SEG = 600
        fab_teoria.ejecutar_piloto()

        time.sleep(3.0)  # Pausa de enfriamiento Heijunka antes de cambiar de celula

        # Fase B: 10 minutos de Incubacion Disruptiva Gen-2+ contra Velas Reales MT5
        inc_gen2.DURACION_SESION_SEG = 600
        inc_gen2.correr()
        destilar_boletin_unico()

if __name__ == "__main__":
    ejecutar_turno_corporativo(ciclos=1)
