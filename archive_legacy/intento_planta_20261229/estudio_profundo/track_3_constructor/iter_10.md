# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 10
- **Fecha:** 2026-12-28 17:39:14
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `189,043`

---

")[-1].strip()
                    uso = d.get("usage", {})
                    toks = int(uso.get("total_tokens") or (len(sys_prompt + user_prompt + txt) // 4))
                    
                    # 3. Validar límite antes de aceptar
                    if usado + toks > limite:
                        self._activar_andon(gov, f"Límite de cuota excedido para {proveedor_id}")
                        raise RuntimeError("Cuota de tokens agotada.")

                    self._registrar_gasto(proveedor_id, toks, gov)
                    return proveedor_id, toks, txt
                    
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    time.sleep(10 * (intento + 1))
                    continue
                raise
            except Exception as e:
                time.sleep(2)
                
        self._activar_andon(gov, f"Fallo de conexión tras 3 reintentos con {proveedor_id}")
        return proveedor_id, 0, ""

    def _registrar_gasto(self, proveedor_id: str, tokens: int, gov: dict):
        gov["cuotas_proveedor"][proveedor_id]["usado"] = gov["cuotas_proveedor"][proveedor_id].get("usado", 0) + tokens
        self._guardar_gobernanza(gov)

    def _activar_andon(self, gov: dict, motivo: str):
        gov["circuit_breaker_activo"] = True
        gov["ultimo_andon_motivo"] = motivo
        gov["ultimo_andon_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        self._guardar_gobernanza(gov)

    def _guardar_gobernanza(self, gov: dict):
        tmp = self.ruta_gobernanza.with_suffix(".tmp")
        tmp.write_text(json.dumps(gov, indent=2), encoding="utf-8")
        import os
        os.replace(str(tmp), str(self.ruta_gobernanza))
```

### 2.3 Contratos de Entrada/Salida Detallados por Especialista (Tabla Numérica Completa)

| Rol | Interfaz | Módulo/Script | Input (Contrato JSON) | Output (Contrato JSON) | Presupuesto Tokens/Ciclo | Proveedor | Anti-Alucinación / Gate |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Archivero** | Python CLI | `ejecutar_fase_f0.py` (Handler S1) | `orden_trabajo.json` | `expediente_ciclo.json` | 0 (Determinista) | N/A | Validación JSON Schema Draft-07 |
| **Explorador** | API LLM | `llm_router.py` (Rol EXPLORADOR) | `expediente_ciclo.json` + `registro_hipotesis.json` | `01_investigacion_preregistro.json` | 4,500 | Proveedor C (crowllm_ds) | Schema tipado obligatorio (variable_dependiente, direccion_efecto, umbral_minimo) |
| **Constructor** | API LLM | `llm_router.py` (Rol CONSTRUCTOR) | `01_investigacion_preregistro.json` + `lista_roja_operador.json` | `02_diseno_codigo.py` + `dfmea_doe.json` | 8,000 | Proveedor A (100milionseek) | AST Parseable + Ratio Doc/Code < 0.15 |
| **Red Team** | API LLM | `llm_router.py` (Rol RED_TEAM) | `01_investigacion_preregistro.json` + `02_diseno_codigo.py` | `03_auditoria_redteam.json` | 4,000 | Proveedor D (xkiro_max) | Debe contener "VEREDICTO: APROBADO" o "RECHAZADO" |
| **Oráculo** | Python CLI | `pre_deployment_checklist.py` | `02_diseno_codigo.py` + `registro_instancias.json` | `04_evidencia_oraculo.json` | 0 (Determinista) | N/A | Exit Code 0 + T01-T22 Pass |
| **Operador** | Humano | Revisión Manual | `04_evidencia_oraculo.json` + `baseline_inmutable.json` | Decisión Promoción/Rechazo | 0 | N/A | Firma en `logs/revision_direccion/` |

---

## OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

### 3.1 Fase A: Construcción y Certificación de la Planta (Etapa 0 → 1.5)

Este flujo ataca la restricción TOC (Defectos C1-C4, C7, C8) utilizando el SMVP definido en Ronda 08 y profundizado en Ronda 10.

| Paso | Estado FSM | Acción Física | Responsable | Artefacto Generado | Gate de Salida | Manejo de Errores / Reintentos |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | S1_PLAN | Crear directorios `planta_core/`, `config_producto/`, `logs/evidencias/` | Operador | Sistema de Archivos | Existen rutas físicas | N/A |
| 2 | S1_PLAN | Poblar `registro_instancias.json`, `catalogo_filtros_dut.json`, `gobernanza_tokens.json` | Archivero | `config_producto/*.json` | Validez Schema Draft-07 | Si falla schema, abortar ciclo |
| 3 | S1_PLAN | Sobrescribir `requirements.txt` con dependencias reales | Constructor | `requirements.txt` | Test T02 pasa al 100% | Reintentar pip install 3 veces |
| 4 | S1_PLAN | Ejecutar inyección de `[EVAL_CANDIDATO]` en rama `cuarentena_f0_eval` | Constructor | `bot_gen1_fusion_v61.py` modificado | Test T23_causalidad_eval pasa | Si altera PnL, revertir commit |
| 5 | S4_INTEGRATE | Implementar `atomic_writer.py`, `rejection_logger.py` | Constructor | `planta_core/*.py` | Tests unitarios locales | N/A |
| 6 | S4_INTEGRATE | Implementar `pre_deployment_checklist.py` (T01-T04 definitivos con `taskkill /T`) | Constructor | `planta_core/pre_deployment_checklist.py` | Compila sin errores | N/A |
| 7 | S4_INTEGRATE | Implementar `orquestador_sidecar.py` (lectura iterativa + conteo dual) | Constructor | `planta_core/orquestador_sidecar.py` | Compila sin errores | N/A |
| 8 | S4_INTEGRATE | Dry Run: Ejecutar Sidecar 1 hora sobre DUT Gen1 (Magic 66202600) | Oráculo | `logs/rechazos_magic_66202600.csv` | T03 OK (Supervivencia 60s) | Si T03 falla (crash), capturar stderr, abrir CAPA append-only |
| 9 | S4_INTEGRATE | Ejecutar T04 sobre `ARRANCAR_GEN1_FUSION.bat` | Oráculo | `04_evidencia_oraculo.json` | T04 OK (Reintentos <= 3) | Si T04 falla (Watchdog infinito), `taskkill /T` automático |
| 10 | S6_CERRADO | Ejecutar `archivero_consolidador.py` y validar `rechazos.csv` | Archivero | `logs/rechazos.csv` + `.marker` | Q05 calculable (denominador > 0) | Si PermissionError, reintentar en 5s |
| 11 | S6_CERRADO | Actualizar `tokens_gastados.json` y verificar Circuit Breaker | Gobernanza | `logs/tokens_gastados.json` | Tokens < 50,000 | Si >= 50,000, ANDON_BLOQUEO_TOTAL |

### 3.2 Fase B: Operación Continua en Producción (Ciclo S1-S6 sobre DUT)

Una vez superada Fase A (TRL 4 alcanzado), la planta entra en ciclo continuo. Se aplican correcciones DSR/PBO y Golden Set Virgen.

| Paso | Estado FSM | Acción | Input | Output | Gate / Andon | CAPA / MSA | Tokens Estimados |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | S1_PLAN | Archivero lee `orden_trabajo.json` y genera expediente | `orden_trabajo.json` | `expediente_ciclo.json` | Schema válido | N/A | 0 |
| 2 | S2_RESEARCH | Explorador (Proveedor C) investiga teoría y pre-registra hipótesis | `expediente_ciclo.json` | `01_investigacion_preregistro.json` | Criterio numérico falsable + mecanismo_cientifico | N/A | 4,500 |
| 3 | S3_DESIGN | Constructor (Proveedor A) escribe código challenger + DFMEA | `01_investigacion_preregistro.json` | `02_diseno_codigo.py` | AST limpio + `[EVAL_CANDIDATO]` inyectado | N/A | 8,000 |
| 4 | S3_DESIGN | Red Team (Proveedor D) audita a ciegas | `02_diseno_codigo.py` | `03_auditoria_redteam.json` | VEREDICTO: APROBADO | Si RECHAZADO, vuelve a S3 (Máx 2 ciclos S5) | 4,000 |
| 5 | S4_INTEGRATE | Oráculo ejecuta Regression Suite TRL 3-6 (T01-T22) | `02_diseno_codigo.py` | `04_evidencia_oraculo.json` | Exit code 0 + 22/22 PASS | Si falla T01-T04: CAPA Clase C2. Si falla T15-T22: CAPA Clase C1 | 0 |
| 6 | S4_INTEGRATE | Oráculo ejecuta Backtest sobre Golden Set Virgen | `02_diseno_codigo.py` | `04b_regression_report.json` | DSR < 0.05, PBO < 10% | Si PBO > 10%, rechazo por sobreajuste | 0 |
| 7 | S5_AMEND | Constructor corrige si S4 falló parcialmente | `04_evidencia_oraculo.json` | Código actualizado | Máximo 2 iteraciones | Si > 2, ANDON_BLOQUEO | 5,000 |
| 8 | S6_CERRADO | Archivero consolida logs, compara baseline, actualiza BITACORA | Todos | `BITACORA_KAIZEN.md`, `indice_resultados.json` | `baseline_comparison.py` direction-aware PASS | N/A | 0 |
| 9 | S6_CERRADO | Monitor Agotamiento evalúa generación | `indice_resultados.json` | Alerta Operador | 4 indicadores §B.15 convergen | N/A | 0 |

**Manejo de Errores y Andon en Fase B:**
- **Andon de Silencio (§B.23):** Si `evaluaciones_totales > 0` y `eventos_ejecutados == 0` durante 5 días hábiles, el `ejecutar_fase_f0.py` transiciona a `ANDON_BLOQUEO` y alerta al Operador.
- **Circuit Breaker Financiero:** Si `token_accounting.py` detecta que el ciclo supera 25,000 tokens, aborta S3 y fuerza cierre S6 con estado "RECHAZADO_POR_COSTO".
- **MSA (TRL 5+):** Cada 10 ciclos, el Oráculo inyecta un defecto conocido (ej. look-ahead bias simulado) en un challenger dummy para verificar que el Red Team y la Regression Suite lo detectan. Si Sensibilidad < 90%, abre CAPA Clase C0.

---

## OBJETIVO 4: INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS (Corrección Matemática DSR/PBO)

### 4.1 Fase A: Construcción y Certificación de la Planta (Presupuesto Único)

La Fase A consume exclusivamente de la Bolsa Única (Proveedor A/B) para construcción de fontanería, y cero tokens de Explorador/Red Team hasta que T01-T04 pasen.

| Etapa | Módulo / Actividad | Rol | Proveedor | Tokens Input | Tokens Output | Total Estimado | Acumulado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| F0.1 | Diseño `registro_instancias.json` + `catalogo_filtros.json` | Constructor | A | 1,500 | 1,000 | 2,500 | 2,500 |
| F0.2 | Diseño `gobernanza_tokens.json` + `proveedores_llm.json` | Constructor | A | 1,000 | 800 | 1,800 | 4,300 |
| F0.3 | Implementación `atomic_writer.py` + `rejection_logger.py` | Constructor | A | 2,000 | 1,500 | 3,500 | 7,800 |
| F0.4 | Implementación `archivero_consolidador.py` (Patrón Marker) | Constructor | A | 2,500 | 1,800 | 4,300 | 12,100 |
| F0.5 | Implementación `pre_deployment_checklist.py` (T01-T04 + taskkill) | Constructor | A | 4,000 | 3,000 | 7,000 | 19,100 |
| F0.6 | Implementación `orquestador_sidecar.py` (Conteo Dual) | Constructor | A | 3,500 | 2,500 | 6,000 | 25,100 |
| F0.7 | Implementación `ejecutar_fase_f0.py` (SMVP Lineal) | Constructor | A | 3,000 | 2,000 | 5,000 | 30,100 |
| F0.8 | Implementación `llm_router.py` + `token_accounting.py` | Constructor | A | 2,500 | 1,500 | 4,000 | 34,100 |
| F0.9 | Refactor `aduana_archivero.py` (Regex \b + Lista Roja dinámica) | Constructor | A | 1,500 | 1,000 | 2,500 | 36,600 |
| F0.10 | Documentación Técnica Mínima (Ratio < 0.15) | Constructor | A | 3,000 | 2,000 | 5,000 | 41,600 |
| F0.11 | Debugging y Corrección de Errores de Integración | Constructor | B | 4,000 | 3,000 | 7,000 | 48,600 |
| **TOTAL** | **Fase A (Construcción SMVP)** | | | | | **48,600** | **< 50,000** |

**Nota de Optimización:** Se utiliza Proveedor A para la masa crítica y Proveedor B como fallback si A retorna HTTP 429. El límite de 50,000 tokens es inviolable (Circuit Breaker).

### 4.2 Fase B: Operación Continua en Producción (Por Expediente Experimental)

La Fase B aplica el presupuesto definido en `gobernanza_tokens.json` por cada ciclo S1-S6. Se desglosa por línea de investigación (KA = Conocimiento, TI = Herramienta, H = Hipótesis Estratégica).

| Estado FSM | Línea | Rol | Proveedor | Tokens Input (Contexto) | Tokens Output (Generación) | Total/Ciclo | Notas de Optimización |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1_PLAN | KA/TI/H | Archivero | N/A | 0 | 0 | 0 | Determinista puro |
| S2_RESEARCH | KA | Explorador | C (Renovable) | 2,500 | 2,000 | 4,500 | Temp 0.15. Solo teoría estadística |
| S2_RESEARCH | TI | Explorador | C (Renovable) | 2,500 | 2,000 | 4,500 | Enfocado en mejora de herramientas |
| S2_RESEARCH | H | Explorador | C (Renovable) | 3,000 | 1,500 | 4,500 | Pre-registro estricto |
| S3_DESIGN | KA/TI/H | Constructor | A (Bolsa Única) | 5,000 | 3,000 | 8,000 | Temp 0.10. Genera código + DFMEA |
| S3_DESIGN | KA/TI/H | Red Team | D (Renovable) | 3,000 | 1,000 | 4,000 | Temp 0.10. Auditoría adversaria |
| S4_INTEGRATE | KA/TI/H | Oráculo | N/A | 0 | 0 | 0 | Determinista (AST + PyTest) |
| S5_AMEND | KA/TI/H | Constructor | A (Bolsa Única) | 3,500 | 1,500 | 5,000 | Máximo 2 ciclos. Si falla, ANDON |
| S6_CERRADO | KA/TI/H | Archivero | N/A | 0 | 0 | 0 | Determinista (Consolidación + Baseline) |
| **TOTAL** | **H (Estrategia)** | | | | | **21,500** | Por expediente experimental |
| **TOTAL** | **KA/TI (Infraestructura)** | | | | | **21,500** | Por expediente experimental |

### 4.3 Compuertas de Corte Temprano (Andon Financiero)

Para proteger la bolsa de 100M de tokens, el `llm_router.py` y `token_accounting.py` aplican cortes deterministas:

| Trigger | Condición Matemática | Acción Automática | Impacto en FSM |
| :--- | :--- | :--- | :--- |
| **Andon S2** | Explorador genera > 4,500 tokens sin emitir JSON válido | Abortar S2, transicionar a S6 con estado "RECHAZADO_FORMATO" | Ahorra tokens de S3/S4 |
| **Andon S3 (Red Team)** | Red Team rechaza 3 hipótesis consecutivas del mismo Constructor | Pausar Constructor, alertar Operador | Evita bucles de diseño infinito |
| **Andon S5 (Amend)** | Constructor requiere > 2 ciclos de Amend para pasar T01-T04 | Abortar S5, transicionar a S6 con estado "RECHAZADO_INViable" | Protege contra deuda técnica |
| **Circuit Breaker Diario** | Suma de tokens Proveedor C + D > 700,000 en 24h | Bloquear nuevas invocaciones hasta reset UTC | Respeta límites RPM/Diarios |
| **Circuit Breaker Fase** | Tokens acumulados Fase A > 50,000 | Bloqueo total de construcción | Fuerza SMVP mínimo |

### 4.4 Corrección Matemática de Rendimiento: Integración de DSR y PBO en el Costo por Token

[CONFIRMADO] La métrica P08 (Productividad Científica) definida en Ronda 09 carecía de la corrección por selección múltiple exigida por §B.12. Calcular Iteraciones/Mtoken sin penalizar el sobreajuste institucionaliza el desperdicio de tokens en hipótesis espurias.

**Fórmula de Productividad Corregida (P08_DSR):**

Sea $N$ el número de hipótesis evaluadas en un periodo, $N_{validas}$ las que pasan el gate estadístico, $T_{total}$ los tokens consumidos, y $DSR_i$ el Deflated Sharpe Ratio de la hipótesis $i$.

$$P08\_DSR = \frac{\sum_{i=1}^{N_{validas}} DSR_i}{T_{total} / 1,000,000}$$

Si una hipótesis pasa el gate empírico pero tiene un $DSR < 0.05$ (indicando que su Sharpe Ratio observado es explicable puramente por el número de intentos previos $n\_trials$), su contribución al numerador es prácticamente cero. Esto significa que gastar 21,500 tokens en un ciclo que produce un descubrimiento espurio degrada la productividad global de la planta.

**Implementación en `planta_core/token_accounting.py`:**

```python
import math
from scipy.stats import norm

def calcular_dsr(sharpe_observado: float, n_trials: int, varianza_sharpe: float, skewness: float = 0.0, kurtosis: float = 3.0) -> float:
    """
    Calcula el Deflated Sharpe Ratio (Bailey & López de Prado).
    Penaliza matemáticamente el costo de tokens si el hallazgo es producto de selección múltiple.
    """
    if n_trials < 2:
        return 1.0 if sharpe_observado > 0 else 0.0
        
    gamma = 0.5772156649 # Constante Euler-Mascheroni
    e_max = (1.0 - gamma) * norm.ppf(1.0 - 1.0 / n_trials) + gamma * norm.ppf(1.0 - 1.0 / (n_trials * math.e))
    
    # Varianza del estimador de Sharpe
    se = math.sqrt((1.0 - skewness * sharpe_observado + (kurtosis - 1.0) / 4.0 * sharpe_observado**2) / max(1, varianza_sharpe))
    
    threshold = e_max * se
    dsr = norm.cdf((sharpe_observado - threshold) / max(1e-9, se))
    return float(dsr)

def registrar_ciclo_productividad(tokens_consumidos: int, paso_gate: bool, sharpe: float, n_trials: int, var_sr: float, ruta_json: Path):
    """Actualiza tokens_gastados.json ponderando por DSR."""
    data = json.loads(ruta_json.read_text(encoding="utf-8"))
    
    peso_cientifico = 0.0
    if paso_gate:
        peso_cientifico = calcular_dsr(sharpe, n_trials, var_sr)
        
    entrada = {
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "tokens_consumidos": tokens_consumidos,
        "paso_gate_empirico": paso_gate,
        "dsr_calculado": round(peso_cientifico, 4),
        "tokens_ponderados_por_dsr": round(tokens_consumidos * max(0.01, peso_cientifico), 2)
    }
    data["historial_ciclos"].append(entrada)
    
    # Recalcular P08 global
    total_tokens = sum(c["tokens_consumidos"] for c in data["historial_ciclos"])
    total_dsr = sum(c["dsr_calculado"] for c in data["historial_ciclos"] if c["paso_gate_empirico"])
    data["metricas_globales"]["P08_DSR_por_Mtoken"] = (total_dsr / (total_tokens / 1_000_000)) if total_tokens > 0 else 0.0
    
    atomic_write(ruta_json, json.dumps(data, indent=2))
```

### 4.5 Proyección de Rendimiento por Millón de Tokens (Tabla Numérica Completa)

Basado en los umbrales de referencia (§B.17) y la corrección DSR integrada:

| Métrica | Fórmula | Valor Esperado (MVP TRL 4) | Valor Esperado (Maduro TRL 7+) | Unidad |
| :--- | :--- | :--- | :--- | :--- |
| **Iteraciones Iniciadas/Mtoken** | 1,000,000 / 21,500 | ~46.5 | ~46.5 | Ciclos / Mtok |
| **Iteraciones Promovidas/Mtoken** | (Ciclos que pasan S6) / (Tokens/1M) | ~4.6 (Asumiendo 10% éxito) | ~23.2 (Asumiendo 50% éxito) | Promociones / Mtok |
| **Costo Bruto/Hipótesis Válida** | 21,500 / (Tasa de éxito) | ~215,000 tokens | ~43,000 tokens | Tokens / Hipótesis |
| **Costo Ponderado por DSR** | Tokens / DSR_promedio | ~430,000 tokens (si DSR=0.5) | ~43,000 tokens (si DSR=1.0) | Tokens / Hallazgo Real |
| **P08_DSR (Productividad)** | Σ(DSR) / (Tokens/1M) | ~23.2 | ~232.0 | ΣDSR / Mtok |
| **Tasa Rechazos Explicados** | Q05 | 100% (Post-Fase A) | 100% | % |

**Proyección de Consumo para 100M de Tokens (Bolsa Única Proveedor A):**
- Si cada ciclo S3+S5 consume ~13,000 tokens de Proveedor A.
- 100,000,000 / 13,000 = **7,692 ciclos de construcción** disponibles antes de agotar la bolsa principal.
- Los Proveedores C y D (renovables) soportarán ~33 ciclos diarios (700,000 tokens/día / 21,500 tokens/ciclo).
- **Conclusión Económica Terminal:** La restricción real no es la bolsa de 100M, sino el límite diario renovable de los proveedores de Exploración y Red Team, y fundamentalmente, la tasa de degradación del DSR. Si la planta itera rápidamente sobre el mismo espacio de búsqueda (incrementando $n\_trials$), el DSR caerá exponencialmente, haciendo que el costo ponderado por hallazgo real tienda a infinito. La optimización no es comprimir prompts; es garantizar que el Explorador proponga hipótesis ortogonales para mantener $n\_trials$ efectivo bajo control.

---

## VEREDICTO FINAL Y PRÓXIMO PASO INMEDIATO

[DECISIÓN DE PLANTA]

1. **Síntesis Arquitectónica Terminal Ronda 10:** Se fusiona el rigor normativo de Track 1 (schemas JSON, validación AST, consolidación `.marker`) con la viabilidad TOC de Track 2 (intercepción de árbol de procesos, circuit breakers, fusión de stubs en `ejecutar_fase_f0.py`), añadiendo la capa operativa completa de Track 3 (FSM S1-S6, Router LLM, Conteo Dual de Telemetría, Presupuesto Tokenizado corregido por DSR).
2. **Resolución de Inyección de Telemetría:** Se prohíbe modificar DUTs legacy en cuarentena. Se implementa conteo dual basado en logs existentes para Fase A, y exigencia AST de `[EVAL_CANDIDATO]` para Challengers en Fase B, verificada dinámicamente por T23.
3. **Colisión de Magic Numbers Resuelta:** `registro_instancias.json` aísla físicamente la telemetría. El consolidador opera por offset de bytes.
4. **Economía de Tokens Definida Matemáticamente:** Se establece el límite inviolable de 48,600 tokens para Fase A y 21,500 tokens por ciclo en Fase B. Se integra la fórmula de Deflated Sharpe Ratio en la contabilidad de tokens (`token_accounting.py`), garantizando que la métrica P08 refleje productividad científica real y no volumen de iteraciones espurias.
5. **Próximo Paso Físico Inmediato:** El Operador debe ejecutar los Pasos 1 a 4 de la Sección 3.1 (Crear directorios, poblar JSONs, sobrescribir `requirements.txt`, inyectar parche en rama cuarentena). Una vez completado, el Constructor generará `atomic_writer.py` y `rejection_logger.py` consumiendo los primeros 3,500 tokens de la bolsa.