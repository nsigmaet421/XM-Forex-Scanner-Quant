# ARCHIVO HISTÓRICO (LEGADO): Era Gen-1 (1 – 66.2) — Bot Desatendido en VM y Fábrica Virtual

> **NOTA DE ARCHIVO:** Este documento conserva la documentación histórica de la primera generación del proyecto (bot automatizado en Máquina Virtual en la nube, retos *semi-single-shot* 20x y fábrica virtual).  
> **Para conocer la arquitectura vigente actual (Gen-4 — Co-Piloto Humano + IA en Tiempo Real), consulta el [README.md](./README.md) principal.**

---
# XM Forex Scanner & Copiloto Cuantitativo en Tiempo Real (`Gen-4`)

> **NUEVA ARQUITECTURA OPERATIVA (`Gen-4` — Dic 2026):** Este proyecto evolucionó desde un bot desatendido en VM (`Gen-1 v66.2`) hacia un **Co-Piloto Cuantitativo en Tiempo Real (Humano + IA)** para **Day Trading Intradía (`<= 3 horas`)** ejecutado localmente sobre MetaTrader 5 (**100% Solo Lectura / Candado `SOLO DEMO`**).  
> **[Lee aquí la Historia Completa del Cono de Probabilidades, la Evidencia en 55 Años (1971–2026) y el Plan de Ingeniería Gen-4](./ARQUITECTURA_Y_HISTORIA_CONO_GEN4.md)**

---

### Lanzadores en Vivo en Tu PC (Modo Solo Señales + Alerta Sonora)
* **`INICIAR_GEN4_CONOS.bat` (`copiloto_gen4_conos.py` — Motor Puro de Conos `v2.0`):** `0` EMAs, `0` RSI. Combina **`GJR-GARCH(1,1)` + `HAR-RV` + `Cono EWMA` + `Entropía` + `Skewness` + `Monte Carlo t-Student` + `Kelly Bayesiano`** sobre **`USDJPY#` (`PF 1.31`, `57.5%` WR)** y **`BTCUSD#` 24/7 (`PF 1.22`, `56.0%` WR)** con cierre intradía `<= 3 horas` y alerta de retiro **Bóveda Pareto `$3,000 MXN`**.
* **`INICIAR_COPILOTO.bat` (`copiloto_tiempo_real_v67.py` — Multi-Cono `v68.2`):** Monitor intradía sobre **`EURJPY#` (`PF 1.70`, `68.4%` WR)**, **`CADJPY#` (`PF 2.14`, `60.9%` WR)**, **`USDJPY#`** y **`GOLD# H1`** con **3 Conos Empíricos (`D1 + H1 + M15`)** y **Reloj de Aceleración Weibull**.

---
> **[CONTRATO DE GOBERNANZA PARA AUDITORES E IA]** Antes de analizar o proponer cambios en este repositorio, consulta el **Manual Maestro** [`MANUAL_OPERACION_ISO_APICS.md`](MANUAL_OPERACION_ISO_APICS.md), el **Contrato de Mando** [`PROMPT_GERENTE_PLANTA_ISO.md`](PROMPT_GERENTE_PLANTA_ISO.md) y [`CONTEXTO_IA_OPERATIVO.md`](CONTEXTO_IA_OPERATIVO.md).
> **ESTADO OPERATIVO VIGENTE (`ANDON`):** **CONGELADO EN `SDCA`** — `Gen-1 Evolution v66.2` (`experimento_tiro_unico_500/bot_gen1_fusion_v61.py`, `MAGIC_GEN1 = 66202600`) operando en **AWS Demo (`i-01616ca1ab4159717`)**. Prohibido modificar parámetros en vivo hasta auditar `reporte_gen1.zip`.

# XM Forex Scanner Quant — Escalada Industrial 20x (`Gen-1 Evolution v66.2`)

Sistema cuantitativo de **Escalada Acelerada de Capital Minorista (`$3,000.00 MXN → $60,000.00 MXN`, `20x`)** bajo restricción física real **XM `1:100`**, diseñado mediante **Ingeniería Industrial (`APICS SCOR`, `Six Sigma`, `Lean Manufacturing`, `TOC` e `ISO 9001:2015`)** con extracción temprana del capital propio (`2.5x = $7,500 MXN` en `7–12 días`) y parada terminal (`Stopping Time`) al coronar `20x` (**Mediana: `37 días` / `~1.2 meses`**).

---

## 1. Benchmarks Oficiales Auditados (`Gen-1 Evolution v66.2` | `N = 10,000` + `+35%` Estrés)

| Métrica Industrial / Financiera | Valor Verificado | Significado Operativo |
| :--- | :---: | :--- |
| **Rescate 100% Capital Inicial (`2.5x = $7,500 MXN`)** | **`7–12 días`** (`99.8%` prob.) | Extrae `$3,000 MXN` al banco; riesgo patrimonial propio pasa a **`$0.00 MXN`**. |
| **Coronación Meta Terminal (`20x = $60,000 MXN`)** | **`37 días` Mediana** (`99.6%` prob.) | `P25: 19 días` \| `P50: 37 días` \| `P75: 65 días` (**Stopping Time** obligatorio). |
| **Profit Factor Out-of-Sample (`OOS`)** | **`3.87`** (`PBO = 0.0%`) | Validado con *Walk-Forward* y prueba placebo *Blind Walk*. |
| **Valor Esperado Neto (`EV`) / `CVaR 95%`** | **`+$115,387.53 MXN`** / **`+$53,401.00 MXN`** | Asimetría positiva por piramidación atómica Jidoka (`PYR1/2/3`) tras Break-Even. |
| **Supervivencia / Racha Negativa Máxima** | **`97.8%`** / **`< 4` trades** | Blindada por freno diario `"Dos golpes y fuera"`, `CUSUM < 4.0` y apagado de viernes. |

---

## 2. Arquitectura Corporativa (`Layout Lean 5S` de 4 Células Desacopladas)

```text
XM_Forex_Scanner_Final/
├── experimento_tiro_unico_500/       # [LÍNEA 1: PRODUCCIÓN SDCA] Bot v66.2, cierre_viernes.py y SPC
├── xm_forex/                         # [CORE TÉCNICO] Motores matemáticos, indicadores e ingesta MT5
├── MANUAL_OPERACION_ISO_APICS.md     # [GOBERNANZA] Manual Maestro (16 Secciones: SIPOC, AMEF, Poka-Yoke)
├── PROMPT_GERENTE_PLANTA_ISO.md      # [MANDO] Protocolo Shift Handover, Matriz RACI y Lista Roja
├── CONTEXTO_IA_OPERATIVO.md          # [INDUCCIÓN] Reglas de contexto y protocolo Zero-Bloat
├── SUMARIO_ARQUITECTURA_KAIZEN.md    # [VERDAD FÍSICA] Las 3 Columnas Físicas y las 5 Cicatrices Empíricas
├── HISTORIAL_EVOLUCION_KAIZEN.md     # [TRAZABILIDAD] Evolución completa v1.0 -> v66.2
├── rnd_laboratorio_industria50/      # [LÍNEA 2 & 3: I+D AISLADO] Fábrica Evolutiva + Incubadora Gen-2+ MT5
└── archive_legacy/                   # [ARCHIVO 5S] Versiones históricas y residuos retirados de raíz
```

---

## 3. Las 3 Columnas Físicas y Escalera de Bóveda Pareto (`XM 1:100`)
1. **Granularidad Discreta (`np.floor`):** Todo lotaje en cuentas Micro/Standard (`XM 1:100`) se trunca estrictamente hacia abajo; jamás se redondea al alza.
2. **Escalera de Bóveda Pareto (Cero Retiros Intermedios):**
   - **Paso 1 (`$5,000 MXN` = `1.67x`):** Rescate parcial de **`$1,500 MXN`** (`50%` del capital inicial).
   - **Paso 2 (`$7,000–$7,500 MXN` = `2.33x–2.5x`):** Rescate total de **`$3,000 MXN`** (`100%` del capital propio recuperado; riesgo de bolsillo = `$0`).
   - **Paso 3 (`$32,000 MXN` = `10.67x`):** Extracción adicional de **`+$6,000 MXN`** (`$9,000 MXN` acumulados en banco).
   - **Meta Terminal (`$60,000 MXN` = `20x`):** Cierre completo de campaña (**Stopping Time**) y reinicio con nuevo cartucho de `$3,000 MXN`.
3. **Disciplina Horaria y de Correlación:** Operación exclusiva **Lunes a Jueves (`0 <= dow <= 3`)**, aduana endurecida los lunes (`SNR >= 0.98`), cupo único en Nueva York (`ok_polca`) y reducción por correlación cruzada (`0.65x` metales `GOLD#/SILVER#`, `0.45x` cruces `JPY`).

---

## 4. Protocolo de Auditoría Semanal (`SDCA` — AWS CloudShell)
Cada **viernes después de las 10:30 AM (hora Puebla)** se audita la instancia Demo ejecutando `cierre_viernes.py` + `auditoria_sdca_control.py` para descargar `reporte_gen1.zip` y verificar cartas **I-MR**, **EWMA**, **CUSUM (`< 4.0`)** y **OEE (`>= 65%`)** antes de autorizar cualquier transición `DEMO → REAL`.

