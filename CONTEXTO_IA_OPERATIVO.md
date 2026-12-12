# CONTEXTO OPERATIVO Y PROTOCOLO PARA IA (XM Forex Scanner Quant)

**Instrucci?n para la IA:** Lee este documento completo antes de responder o generar c?digo. Contiene las rutas exactas, reglas de sintaxis de PowerShell, especificaciones t?cnicas del br?ker XM Global y la metodolog?a cient?fica obligatoria del proyecto.

---

## 1. Rutas Exactas en Windows (Entorno Local)
* **Repositorio Principal (Producci?n & Experimentos):**
  `C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final`
* **Laboratorio de Datos M1 Masivos (Dukascopy / XM 896,035 velas M1):**
  `C:\Users\net42\Desktop\XM_Quant_Lab` (archivos CSV en `C:\Users\net42\Desktop\XM_Quant_Lab\data`)
* **Ejecutable de Python:** `py` (Python 3.14 en Windows).
* **Repositorio GitHub:** `https://github.com` (rama `main`).

---

## 2. Regla Obligatoria de Comandos para PowerShell (NUNCA ROMPER)
El usuario ejecuta todos los comandos en **Windows PowerShell**. Para evitar errores de comillas, saltos de l?nea o sintaxis:
1. **Siempre entrega bloques autocontenidos listos para copiar y pegar** usando el patr?n here-string de PowerShell:
   ```powershell
   cd C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final

   @'
   # Codigo Python aqui (escapar \n dentro de f-strings cuando se escriben archivos)
   '@ | py
   ```
2. **Para pruebas y simulaciones exploratorias:** Ejec?talas **100% en memoria RAM** (`@' ... '@ | py`) **sin crear archivos sueltos** en la ra?z del proyecto.
3. **Para parches en archivos existentes:** Usa `Path(...).read_text(encoding="utf-8")`, valida con `py_compile.compile(..., doraise=True)` y, cuando el usuario pida guardar, incluye `git add`, `git commit -m "..."` y `git push`.

---

## 3. Especificaciones T?cnicas de las Cuentas XM Global (MetaTrader 5)
* **Divisa base:** `MXN` (Pesos Mexicanos). Capital real de dise?o: `$3,000.00` ? `$3,100.85 MXN` (nota: en la cuenta real existen `$600.00 MXN` de cr?dito/bono no retirable; todo c?lculo de riesgo y meta debe medir `account.balance` real).
* **Apalancamiento:** `1:100`.
* **S?mbolos activos en terminal MT5:** `USDJPY#`, `EURUSD#`, `CADJPY#` (detectar din?micamente por si cambia el sufijo `m#` o `#`).
* **Modo de llenado obligatorio en XM (`order_send`):** `type_filling = 1` (`mt5.ORDER_FILLING_IOC`) o detecci?n v?a `material_constraints.detectar_filling_mode_mt5(info)` (evita `retcode=10030 Unsupported filling mode`).
* **Escala de Contrato (`trade_contract_size`):**
  * Cuenta **Ultra Low Micro:** `contract_size = 1,000.0` (`1.00` lote = `1,000` unidades ? `$1.00 MXN/pip` en `USD/JPY`, `~$1.85 MXN/pip` en `EUR/USD`).
  * Cuenta **Standard / Demo Standard:** `contract_size = 100,000.0` (`0.01` lote = `1,000` unidades). **Siempre escalar el lote din?micamente usando `1000.0 / info.trade_contract_size`.**

---

## 4. Arquitectura Dividida en Dos Mundos (NO MEZCLAR)

### Mundo A: Motor Institucional Principal (`v16.4` ? Enfoque Materialista)
* **Archivos clave:** `main.py`, `xm_forex/decide.py`, `xm_forex/oms_direct.py`, `xm_forex/material_constraints.py`, `auditoria_materialista.py`.
* **Estrategia:** Swing cuantitativo en **`USD/JPY` (`4H / 1D`)** (`Dual-Alpha`: Momentum `1D + 4H` + Reversi?n `Ornstein-Uhlenbeck` + Escudo Anti-Gap Viernes `>= 16:00 UTC`).
* **Ejecuci?n y Riesgo:** Riesgo acotado `0.85%` por operaci?n, Stop Loss estructural `2.2 * ATR`, Take Profit `2.5R`, **Break-Even autom?tico en `+1.5R`** v?a `oms_direct.py` (`magic = 16022026`), peaje de spread en vivo (`<= 2.8 pips`) y lote acotado por margen libre (`material_constraints.py`).
* **Resultados Auditados *Out-of-Sample* (`2021?2026` puro):**
  * Vence al *Blind Walk* condicionado en los 3 reg?menes materiales (`1_CARRY_TENDENCIA`: `PF 1.15` vs `0.83`; `2_RANGO_LATERAL`: `PF 2.05` vs `0.41`; `3_CRISIS_UNWIND`: `PF 1.92` vs `1.35` con spread `2.5x`).
  * Monte Carlo Materialista (`N = 5,000` | Block Bootstrap + Saltos de Poisson + `CVaR 95%`): `EV = +$354.22 MXN` (100 trades), `CVaR 95% = -$364.67 MXN`, `MaxDD P95 = 15.74%`, **Ruina = `0.00%`**.

### Mundo B: Laboratorio Aislado de Corto Plazo (`experimento_tiro_unico_500/`)
Carpeta 100% aislada del motor principal. Todos sus bots en vivo tienen **bloqueo f?sico exclusivo para cuenta Demo (`acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO`)** y `magic` propios (`202101`, `202105`, `202109`):
* `experimento_tiro_unico_500/base_tiro_unico.py` (**INMUTABLE**): L?nea base oficial de **Tiro ?nico (`$3,000 -> $3,500 MXN` y retiro definitivo)** en `EUR/USD 4H` (3 escalones Dubins & Savage: `+$250` -> `+$150` -> `+$100`, `N = 10,000` Monte Carlo: **`86.6%` ?xito** `IC95 [86.0%, 87.3%]`, **`9.5%` liquidaci?n**, `EV = +$169.10 MXN`). Cualquier optimizaci?n de este experimento debe importarlo sin alterarlo.
* `experimento_tiro_unico_500/bot_regresion_alpha_beta_demo.py` (`magic = 202109`): Bot estad?stico en vivo `M1` basado en **Canal de Regresi?n Lineal (`?, ?, ?`) + Filtro de Spread (`<= 1.6p`) + Poisson** con Kill Switch (`$20,000` / `$200 MXN`).
* `experimento_tiro_unico_500/bot_demo_m5_asimetrico.py` (`magic = 202105`): Geometr?a asim?trica `M5` (`TP 30%` / `SL 90%`) con Kill Switch (`+$500` / `-$1,500 MXN`).
* `experimento_tiro_unico_500/prototipo_m1_poisson.py` (`magic = 202101`): R?fagas r?pidas `M1` (`Poisson + EMA 8`).

---

## 5. Metodolog?a Cient?fica Obligatoria (Reglas de Falsaci?n)
1. **Siempre enfrentar contra Placebo (`Blind Walk`):** Ninguna estrategia o filtro se acepta si no supera al azar (`50/50`) bajo exactamente las mismas barreras y spreads reales de XM.
2. **Separaci?n estricta `In-Sample (70%)` vs. `Out-of-Sample (30%)` + Muestra M?nima (`>= 40` trades):** Rechazar cualquier resultado bonito que tenga pocos disparos (`Data Snooping`).
3. **Sin adornos ni promesas:** Reportar siempre porcentajes con `IC95`, Desviaci?n Est?ndar, Percentiles (`P5..P95`), `CVaR 95%` y limitaciones reales.


---

## 6. Plantillas Exactas de PowerShell (Anti-Error de Comillas - USO OBLIGATORIO)

**Regla critica de escape:** En Windows PowerShell, el bloque `@' ... '@ | py` pasa el texto literal a Python. Si escribes un archivo `.py` nuevo desde dentro de otro script Python usando `"""..."""`, **siempre usa raw triple-quotes (`r"""..."""`)** o escapa `\\n` para evitar `SyntaxError: unterminated f-string literal`.

### Plantilla A - Crear una Carpeta Nueva y un Script `.py` (100% infalible)
```powershell
cd C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final

@'
import py_compile
from pathlib import Path

carpeta = Path("nombre_carpeta_lab")
carpeta.mkdir(parents=True, exist_ok=True)

codigo = r'''import numpy as np
print("Script creado sin errores de comillas ni \n")
'''

archivo = carpeta / "nuevo_script.py"
archivo.write_text(codigo, encoding="utf-8")
py_compile.compile(str(archivo), doraise=True)
print(f"[OK] Creado y compilado: {archivo}")
'@ | py
```

### Plantilla B - Parchear un Archivo `.py` Existente con Verificacion
```powershell
cd C:\Users\net42\Downloads\XM_Forex_Scanner_Python\XM_Forex_Scanner_Final

@'
import py_compile
from pathlib import Path

p = Path("ruta/al/archivo.py")
txt = p.read_text(encoding="utf-8")

viejo = r'''borrar_esto_exacto''#
nuevo = r'#'nuevo_bloque_limpio'''

assert viejo in txt, "No se encontro el bloque a parchear"
p.write_text(txt.replace(viejo, nuevo, 1), encoding="utf-8")
py_compile.compile(str(p), doraise=True)
print(f"[OK] Parche aplicado y compilado: {p}")
'@ | py
```
