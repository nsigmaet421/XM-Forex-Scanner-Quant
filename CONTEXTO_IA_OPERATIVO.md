# CONSTITUCION OPERATIVA PARA AUDITORES Y MODELOS LLM (`CONTEXTO_IA_OPERATIVO.md`)

> **ADVERTENCIA OBLIGATORIA PARA CUALQUIER IA / AUDITOR:**
> Lee este documento completo antes de analizar, criticar o sugerir cambios en este repositorio. **Este proyecto NO es trading institucional tradicional ni un fondo perpetuo.** Intentar convertirlo en un sistema de riesgo `0.5%` con rendimiento `3%` mensual destruye su diseño físico y matemático.

---

## 1. Tesis Física del Capital Minorista Invisible vs. Banca Institucional

1. **Por qué un banco arriesga `0.5%`:** Un fondo institucional mueve cientos de millones de dólares; si arriesga `25%` en una operación, su volumen rompe el libro de liquidez y sufre deslizamiento masivo.
2. **La ventaja asimétrica del minorista (`$3,000 MXN` en `XM 1:100` con nano-lotes `0.001`):** Una orden minorista es **invisible para la liquidez interbancaria** (`impacto de mercado = 0`). Esto permite explotar una dinámica de escalada rápida (`20x` en ~2 a 3 meses) imposible para un banco.
3. **La Paradoja 80/20 y cómo se resuelve sin ruina:**
   - Una escalada rápida tiene `~80%` de rutas ganadoras y `~20%` de eventos adversos de cola. Si mantienes el 100% expuesto dentro del bróker hasta el final, ese `20%` liquida la cuenta una sola vez.
   - **Solución Industrial (`Pareto + Six Sigma + Lean + TOC + APICS/SCOR`):**
     1. **Pareto del Tiempo (`Six Sigma`):** Abstención total durante el ~80% de horarios laterales; disparo concentrado en 2 ventanas de alta liquidez (`GOLD#` y `USDJPY#` en `M15`, horario Puebla).
     2. **Piramidación Asimétrica:** Protección rápida en *Break-Even* (`+0.20R`) y refuerzos escalonados (`+1.35R`, `+2.75R`, `+4.00R`) solo cuando el impulso ya está confirmado.
     3. **Bóveda Pareto (`Cross-Docking 2.5x`) + Parada Terminal (`Stopping Time 20x`):** Al cruzar **`2.5x` (`$7,500 MXN`)**, se retiran de inmediato los **`$3,000 MXN` iniciales** al banco (**riesgo de bolsillo = `$0.00 MXN`**). A partir de ahí se compone únicamente dinero ganado hasta coronar **`20x` (`$60,000 MXN`)**, momento en el que **se liquida todo y se detiene el sistema**.

---

## 2. Reglas Inviolables para Cualquier LLM que Audite Este Repositorio

1. **Prohibido evaluar en horizonte infinito (`1,000+ trades`):** Este sistema tiene parada obligatoria en `20x` (`$60,000 MXN`, ~40–65 trades). Simular años continuos sin retiro terminal falsea la probabilidad real de choque extremo.
2. **Prohibido sugerir parámetros de banca tradicional:** No proponer riesgo fijo `0.5%–2%`, ni diversificación de 20 pares, ni eliminar la piramidación escalonada.
3. **Respetar el Producto Único Activo:** La única línea de producción oficial es `experimento_tiro_unico_500/` (congelada en fase **SDCA** en el servidor Demo AWS `i-01616ca1ab4159717` bajo `Gen-1 Evolution v66.2` / `v50.0`). No revivir carpetas experimentales descartadas ni sobre-ingenierizar con capas redundantes.
4. **Prohibido romper el congelamiento SDCA sin evidencia empírica de ejecución:** Ningún parámetro se toca mientras no se audite el cierre semanal real del Demo en MetaTrader 5 (`spread` y `slippage` reales de XM frente al modelo).

---

## 3. Arquitectura Activa y Protocolo Reproducible (`Local + AWS EC2 + CloudShell`)

- **Motor Principal de Escalada 20x:** `experimento_tiro_unico_500/bot_sprint_20x_six_sigma.py` (lanzador `ARRANCAR_SPRINT_20X.bat`).
- **Vigilancia Estadística SDCA (`SPC I-MR` + `OEE`):** `experimento_tiro_unico_500/auditoria_sdca_control.py`.
- **Célula Dual Secuencial (`M15`, Horario Puebla):**
  - `GOLD#`: Martes a Jueves `00:00–04:59 AM` (`06:00–10:59 UTC`) + Viernes Elite `00:00–03:59 AM` (`SNR >= 1.15`).
  - `USDJPY#`: Martes a Jueves `06:00–09:59 AM` (`12:00–15:59 UTC`) + Viernes Elite `06:00–08:59 AM` (`SNR >= 1.15`).
- **Métricas Auditadas de Referencia (`169 Iteraciones Kaizen-M15` | `XM 1:100` | `$3,000 -> $60,000 MXN`):**
  - **Recuperación Principal (`$3,000 MXN` al banco en `2.5x`):** `100.0%` (Mediana: `1.2 meses` / `~36 días`).
  - **Probabilidad Meta `20x` (`$60,000 MXN`):** `99.9%` (`P25: 2.0 meses` | `Mediana P50: 3.1 meses`).
  - **Profit Factor Out-of-Sample:** `3.84` | **EV Neto:** `+$115,205.21 MXN` | **CVaR 95%:** `+$57,055.27 MXN`.
- **Protocolo Semanal de Auditoría (Viernes > 10:30 AM Puebla, en AWS CloudShell):**
  1. Ejecutar `python3 cierre_viernes.py` para empaquetar bitácoras reales de ejecución MT5.
  2. Descargar `reporte_gen1.zip` (`Actions -> Download file`) y verificar `spread` efectivo, `slippage` en puntos y capacidad real $C_{pk}$ antes de habilitar cuenta Real XM Ultra Low Micro (`1:100`).


---

## 6. Trabajo Estandar del Operador (`TWI` ? Como Trabajamos en Esta Planta)
> **Guia de Induccion Para Cualquier LLM Nuevo:** Lee esta seccion para operar con la misma precision, ergonomia y disciplina que el equipo titular sin perder contexto.

### A. Mapa Fisico de los 3 Entornos Operativos
1. **Produccion Demo (AWS EC2 Windows ? `i-01616ca1ab4159717`):**
   - Acceso exclusivo via **AWS CloudShell / SSM (`aws ssm send-command`)**.
   - Ruta en servidor: `C:\Users\Administrator\Desktop\XM_Forex_Scanner_Final\experimento_tiro_unico_500\`.
   - Proceso activo: `bot_gen1_fusion_v61.py` (`MAGIC_GEN1 = 66202600`, `$150.00 USD` Demo equivalentes a `$3,000 MXN`).
   - **Auditoria Semanal:** Cada viernes despues de las **10:30 AM (hora Puebla, Mexico)** ejecutando `cierre_viernes.py` + `auditoria_sdca_control.py` para descargar `reporte_gen1.zip`.
2. **Estacion Local Windows del Titular:**
   - Repositorio Git: `C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final`.
   - **Interprete Principal (`py`):** Python 3.14 con `numpy`, `scipy`, `pandas` y `MetaTrader5` instalados (usar `py` para simulaciones, parches y acceso MT5 Read-Only).
   - **Interprete Router (`C:\Users\net42\.venv_freellmpool\Scripts\python.exe`):** Entorno ligero exclusivo para el router HTTP local (`localhost:8318`).
3. **Laboratorio I+D Desacoplado (`Zero-Bloat`):**
   - Directorio activo local: `C:\Users\net42\combo_router\` (Fabrica Evolutiva de 10 Departamentos + Incubadora Ciber-Fisica `Gen-2+`).
   - Archivo historico en Git: `rnd_laboratorio_industria50/` (aislado de produccion y excluido de `TODO_EL_REPO_COMPLETO.txt`).

### B. Ergonomia de Comandos y Parches en PowerShell (`Poka-Yoke Anti-Error`)
- **Bloques Cortos y Atomicos:** Toda instruccion de PowerShell o AWS SSM debe entregarse en bloques compactos (`<= 35 lineas` por bloque) para evitar truncamientos al copiar/pegar.
- **Parches Python Seguros:** Para editar archivos en Windows desde PowerShell, usar siempre tuberias `@' ... '@ | py -` (evitando declarar variables `$var` en PowerShell que puedan escaparse al copiarse y evitando comillas anidadas en `py -c "..."`).
- **Aislamiento RAM (`$env:TEMP`):** Todo experimento exploratorio, Monte Carlo o *Blind Walk* se escribe y ejecuta en `$env:TEMP` (`C:\Users\net42\AppData\Local\Temp\`), dejando `git status -s` completamente limpio.
