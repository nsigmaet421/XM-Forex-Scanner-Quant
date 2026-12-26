# Laboratorio Cognitivo Industria 5.0 & Incubadora Disruptiva Gen-2+ (`rnd_laboratorio_industria50`)

> **Aviso de Gobernanza (`Zero-Bloat`):** Esta carpeta es un **módulo de I+D desacoplado** diseñado para exprimir pools de tokens promocionales (ej. promociones de 100M tokens) en paralelo al bot de producción (`experimento_tiro_unico_500/`), sin tocar jamás el servidor AWS Demo ni alterar la disciplina SDCA.

## 1. Arquitectura Corporativa (`APICS S&OP + Stage-Gate`)
1. **Motor Teórico y Meta-Kaizen (`motor_planta/fabrica_evolutiva_kaizen.py`):**
   - Enjambre de **10 Departamentos Científicos** (Econometría No-Lineal GARCH/Markov/Cópulas, Control Robusto H-Infinito, Termodinámica/Entropía, Teoría de Juegos, Neuro-Simbólico, Cibernética Soviética OGAS/Kantoróvich/Pontryagin, Sistemas Complejos Lyapunov/Hurst, Logística TOC, Estadística Wald/Shiryaev/Taguchi y AMEF).
   - Incluye **Aduana QA Six Sigma (`Corte >= 8/10`)**, **Bandido Multi-Brazo `UCB1`** y **Auto-Expansión de Puestos** (`MEJORAS_ESTRUCTURALES_FABRICA.md`).
2. **Incubadora Ciber-Física `Gen-2+` (`incubadora_gen2/orquestador_incubadora_gen2.py`):**
   - Unidad NPI (*New Product Introduction*) gobernada por **Gerente APICS → RR.HH. `UCB1` → Arquitecto TRIZ → Doble Aduana QA (`G1` y `G4`)**.
   - Se conecta en **modo solo lectura (`MT5 Read-Only`)** a MetaTrader 5 local (`motor_simulacion_gen2.py`) y somete cada candidato a **Monte Carlo finito (`$3,000 → $60,000 MXN`, `XM 1:100`, `np.floor`, rescate `2.5x`) + *Blind Walk* + Estrés `+35%`**.
3. **Director Corporativo Encadenado (`motor_planta/planta_corporativa_sop.py`):**
   - Ejecuta secuencialmente `Fase A (Teoría + Meta-Kaizen)` → `Fase B (Incubadora Gen-2+ MT5)` con pausa *Heijunka* para no saturar límites por minuto (`RPM/TPM`) de los proveedores gratuitos.

## 2. Cómo Reactivarlo en el Futuro
1. Encender el router local multi-proveedor en `127.0.0.1:8318` con departamentos `gerente`, `codigo`, `analisis` y `rapido`.
2. Tener abierto MetaTrader 5 local (opcional; si está cerrado usa respaldo estocástico de Lévy).
3. Ejecutar: `python rnd_laboratorio_industria50/motor_planta/planta_corporativa_sop.py`.
