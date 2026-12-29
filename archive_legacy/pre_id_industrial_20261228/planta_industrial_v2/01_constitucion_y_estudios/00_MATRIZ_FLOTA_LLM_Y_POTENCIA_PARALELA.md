# 00. MATRIZ DE FLOTA LLM, ASIGNACION OPTIMA Y POTENCIA PARALELA
**Proyecto:** `planta_industrial_v2/` | **Ubicacion:** Puebla, Mexico (`America/Mexico_City`)
**Fecha:** 2026-12-27 | **Principio Operativo:** Toda la flota trabaja simultaneamente en paralelo

---

## 1. Principio de Potencia Total Sin Proveedores Ociosos
Ningun proveedor ni modelo queda apagado ni reservado en banca. **El 100% de los carriles activos (`14` motores LLM + `1` aduana determinista `Bivia`) opera simultaneamente en paralelo**, asignando a cada motor el tipo de tarea donde maximiza velocidad, profundidad y calidad, mientras un regulador proporcional dosifica las bolsas de `100M` (`6.1M` tokens/dia en Fase I; `13.1M` tokens/dia en Fase II) para conservar **`275,000,000` tokens (`83.3%`)** intactos para los 21 dias de produccion.

---

## 2. Inventario Real de la Flota Activa (`router_multi.py`)

| Proveedor / Carril | Hilos Paralelos | MIN_GAP (s) | Capacidad Sostenible | Tipo de Cuota |
|---|---|---|---|---|
| **`xkiro_397b`** *(Qwen3.5-397B)* | Activo | Bajo | Alta | Renovable cada `12h` |
| **`xkiro_max`** *(Qwen3-Max)* | Activo | Bajo | Alta | Renovable cada `12h` |
| **`xkiro_coder`** *(Qwen3-Coder)* | Activo | Bajo | Alta | Renovable cada `12h` |
| **`xkiro_omni`** *(Qwen3-Omni)* | Activo | Bajo | Alta | Renovable cada `12h` |
| **`100milionseek`** *(DeepSeek V4.1)* | `2` hilos | `12.1 s` | `~5.0 RPM` | Bolsa `100M` (dosificada) |
| **`dahl_minimax`** *(MiniMax M2.5)* | Activo | Bajo | Alta | Bolsa `100M` (rotacion `<7d`) |
| **`inferdex_1m`** *(Contexto 1M)* | `2` hilos | Bajo | Media-Alta | Bolsa `100M` (dosificada) |
| **`inferdex_eco`** *(DeepSeek-V3.2-Thinking)* | `1` hilo | Bajo | Variable | Gratuito hasta `18:00 h` / Bolsa |
| **`crowllm_ds`** *(DeepSeek)* | `1` hilo | `12.1 s` | `~5.0 RPM` | Renovable diaria |
| **`crowllm_glm`** *(GLM)* | `1` hilo | `12.1 s` | `~5.0 RPM` | Renovable diaria |
| **`crowllm_minimax`** *(MiniMax)* | `1` hilo | `12.1 s` | `~5.0 RPM` | Renovable diaria |
| **`unorouter_auto`** *(Auto-balanceador)* | `2` hilos | Bajo | Alta | Renovable diaria |
| **`nararouter_glm`** *(GLM rapido)* | `2` hilos | `6.1 s` | `~10.0 RPM` | Renovable `18:00 h` Puebla (`7M/dia` comp.) |
| **`nararouter_mistral`** *(Mistral rapido)* | `2` hilos | `6.1 s` | `~10.0 RPM` | Renovable `18:00 h` Puebla (`7M/dia` comp.) |
| **`apisfreellm`** *(Ultra-rapido)* | `2` hilos | `1.05 s` | `~55.0 RPM` | Renovable `18:00 h` Puebla (`10M/dia`) |
| **`Bivia IQC`** *(Probabilistico Determinista)* | Paralelo | `0.0 s` | `6,000` filtros/dia | `0` tokens de salida |

---

## 3. Matriz Optima de Asignacion por Puesto y Nivel de Carga (`Cross-Docking`)

1. **Linea de Construccion Pesada A ? Arquitectura, Estrategia e I+D Profundo (Ejecucion Paralela):**
   - **Motores:** `xkiro_397b`, `xkiro_max`, `100milionseek`, `crowllm_ds`, `inferdex_1m`.
   - **Mision:** Diseno arquitectonico, hipotesis matematicas (occidentales y escuela sovietica `Pontryagin`, `Kantorovich`, `Stratonovich`, `Shiryaev`, `GOST`), tablas `AMEF` y estudios de capacidad.
2. **Linea de Construccion Pesada B ? Codigo, Esquemas y Redaccion Tecnica Extensa (Ejecucion Paralela):**
   - **Motores:** `xkiro_coder`, `dahl_minimax`, `crowllm_minimax`, `crowllm_glm`, `unorouter_auto`, `xkiro_omni`.
   - **Mision:** Generacion de codigo Python/MQL5 (`max_tokens: 8192`), contratos de interfaz `JSON`, fichas de puesto y especificaciones de pruebas unitarias.
3. **Aduana Previa de Estructura y Filtrado Rapido (`<1.3s` ? Primera Compuerta):**
   - **Motores:** `apisfreellm` (`55 RPM`), `nararouter_mistral` (`10 RPM`), `nararouter_glm` (`10 RPM`) + `Bivia IQC` (`0` tokens).
   - **Mision:** Verificacion instantanea de formato, presencia de tablas/esquemas, deduplicacion y filtrado booleano de coherencia antes de pasar a inspeccion pesada.
4. **Inspeccion Cruzada Independiente (`Diversidad Heterogenea Obligatoria`):**
   - **Regla:** Ninguna pieza generada por familia `Qwen` (`xKiro`) puede ser aprobada por `Qwen`; pasa obligatoriamente por `DeepSeek` (`100milionseek` / `crowllm_ds`), `MiniMax` (`dahl_minimax` / `crowllm_minimax`) o `GLM` (`crowllm_glm`), y viceversa.

---

## 4. Ventanas Horarias de Reposicion (`Hora Puebla ? America/Mexico_City`)
- **`18:00 h` Puebla (`00:00 UTC`):** Reinicio global diario que libera **`17,000,000` tokens renovables frescos** (`APIsFreeLLM 10M` + `NaraRouter 7M`) + recarga `Bivia` (`6,000` filtros).
- **Cada `12 horas`:** Recarga automatica de la flota **`xKiro`** (`397B`, `Max`, `Coder`, `Omni`).
- **Rotacion `< 7 dias`:** Latido obligatorio de mantenimiento en **`Dahl` (`MiniMax M2.5`)** para evitar caducidad por inactividad.
