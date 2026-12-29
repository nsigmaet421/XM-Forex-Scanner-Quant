# Track 3 — Ingeniería de Construcción, Herramientas y Tokens — Iteración 11
- **Fecha:** 2026-12-28 17:42:44
- **Motor utilizado:** `xkiro_coder`
- **Tokens consumidos:** `200,541`

---

")[-1].strip()
                    uso = d.get("usage", {})
                    toks = int(uso.get("total_tokens") or (len(sys_prompt + user_prompt + txt) // 4))
                    
                    if usado + toks > limite:
                        self._activar_andon(gov, f"Límite de cuota excedido para {proveedor_id}")
                        raise RuntimeError("Cuota de tokens agotada.")

                    gov["cuotas_proveedor"][proveedor_id]["usado"] = usado + toks
                    self._guardar_gobernanza(gov)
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

    def extraer_bloque_json(self, texto: str) -> dict:
        """Anti-alucinación: Extrae estrictamente el primer bloque JSON válido."""
        match = re.search(r"```json\s*(.*?)\s*```", texto, re.DOTALL | re.IGNORECASE)
        raw = match.group(1) if match else texto
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return None

    def _activar_andon(self, gov: dict, motivo: str):
        gov["circuit_breaker_activo"] = True
        gov["ultimo_andon_motivo"] = motivo
        gov["ultimo_andon_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        self._guardar_gobernanza(gov)

    def _guardar_gobernanza(self, gov: dict):
        atomic_write(self.ruta_gobernanza, json.dumps(gov, indent=2))
```

---

## OBJETIVO 3: FLUJO DE TRABAJO OPERATIVO DE EXTREMOS A EXTREMOS

### 3.1 Fase A: Construcción y Certificación (Etapa 0 → 1.5)

[DECISIÓN DE PLANTA] Este flujo integra el parcheo reversible de Track 3, el wrapper T04 de Track 2 y la validación de schemas de Track 1.

| Paso | Estado FSM | Acción Física | Responsable | Artefacto Generado | Gate de Salida | Manejo de Errores / Reintentos |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | S1_PLAN | Crear `planta_core/`, `config_producto/`, `logs/capa/`, `logs/msa/` | Operador | Sistema de Archivos | `Path.exists() == True` | N/A |
| 2 | S1_PLAN | Poblar `registro_instancias.json`, `catalogo_filtros_dut.json`, `gobernanza_tokens.json`, `lista_roja_operador.json` | Archivero | `config_producto/*.json` | Validación JSON Schema Draft-07 | Si falla schema, abortar ciclo |
| 3 | S1_PLAN | Ejecutar `generador_requirements.py` sobre el repo | Constructor | `requirements.txt` (sobrescrito) | Test T02 pasa al 100% | Reintentar pip install 3 veces |
| 4 | S1_PLAN | Ejecutar `parcheo_reversible.py` sobre `bot_gen1_fusion_v61.py` | Constructor | `registro_patches.json` actualizado | SHA-256 original guardado | Si ancla no existe, ANDON |
| 5 | S4_INTEGRATE | Implementar `atomic_writer.py`, `rejection_logger.py`, `llm_router.py`, `token_accounting.py` | Constructor | `planta_core/*.py` | Compila sin errores (AST check) | N/A |
| 6 | S4_INTEGRATE | Implementar `pre_deployment_checklist.py` (T01-T03) | Constructor | `planta_core/pre_deployment_checklist.py` | Compila sin errores | N/A |
| 7 | S4_INTEGRATE | Implementar `t04_watchdog_wrapper.py` | Constructor | `planta_core/t04_watchdog_wrapper.py` | Compila sin errores | N/A |
| 8 | S4_INTEGRATE | Implementar `orquestador_sidecar.py` | Constructor | `planta_core/orquestador_sidecar.py` | Compila sin errores | N/A |
| 9 | S4_INTEGRATE | Dry Run: Ejecutar Sidecar 1 hora sobre DUT Gen1 | Oráculo | `logs/rechazos_magic_99000001.csv` | T03 OK (Supervivencia 60s) | Si crash, capturar stderr, abrir CAPA append-only |
| 10 | S4_INTEGRATE | Ejecutar T04 sobre DUT envuelto | Oráculo | `04_evidencia_oraculo.json` | T04 OK (Reintentos <= 3) | Si Watchdog infinito, `taskkill /T` automático |
| 11 | S6_CERRADO | Ejecutar `archivero_consolidador.py` | Archivero | `logs/rechazos.csv` + `.marker` | Q05 calculable (denominador > 0) | Si PermissionError, reintentar en 5s |
| 12 | S6_CERRADO | Ejecutar `revertir_parche()` para devolver DUT a estado original | Archivero | `bot_gen1_fusion_v61.py` limpio | SHA-256 coincide con original | Si falla, alerta crítica Operador |
| 13 | S6_CERRADO | Actualizar `tokens_gastados.json` y verificar Circuit Breaker | Gobernanza | `logs/tokens_gastados.json` | Tokens < 75,000 | Si >= 75,000, ANDON_BLOQUEO_TOTAL |

### 3.2 Fase B: Operación Continua (Ciclo S1-S6 sobre DUT)

| Paso | Estado FSM | Acción | Input | Output | Gate / Andon | CAPA / MSA | Tokens Estimados |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | S1_PLAN | Archivero lee `orden_trabajo.json` | `orden_trabajo.json` | `expediente_ciclo.json` | Schema válido | N/A | 0 |
| 2 | S2_RESEARCH | Explorador investiga teoría y pre-registra | `expediente_ciclo.json` | `01_investigacion_preregistro.json` | Criterio numérico falsable | N/A | 4,500 |
| 3 | S3_DESIGN | Constructor escribe código challenger + DFMEA | `01_investigacion...` | `02_diseno_codigo.py` | AST limpio + Admisión `aduana_archivero.py` | N/A | 8,000 |
| 4 | S3_DESIGN | Red Team audita a ciegas | `02_diseno_codigo.py` | `03_auditoria_redteam.json` | VEREDICTO: APROBADO | Si RECHAZADO, vuelve a S3 (Máx 2 ciclos S5) | 4,000 |
| 5 | S4_INTEGRATE | Oráculo ejecuta Regression Suite TRL 3-6 | `02_diseno_codigo.py` | `04_evidencia_oraculo.json` | Exit code 0 + 22/22 PASS | Si falla T01-T04: CAPA Clase C2 | 0 |
| 6 | S4_INTEGRATE | Oráculo ejecuta Backtest sobre Golden Set Virgen | `02_diseno_codigo.py` | `04b_regression_report.json` | DSR < 0.05, PBO < 10% | Si PBO > 10%, rechazo por sobreajuste | 0 |
| 7 | S5_AMEND | Constructor corrige si S4 falló parcialmente | `04_evidencia_oraculo.json` | Código actualizado | Máximo 2 iteraciones | Si > 2, ANDON_BLOQUEO | 5,000 |
| 8 | S6_CERRADO | Archivero consolida logs, compara baseline | Todos | `BITACORA_KAIZEN.md`, `indice_resultados.json` | `baseline_comparison.py` PASS | N/A | 0 |
| 9 | S6_CERRADO | Monitor Agotamiento evalúa generación | `indice_resultados.json` | Alerta Operador | 4 indicadores §B.15 convergen | N/A | 0 |

**Manejo de Errores, CAPA y MSA Integrados:**
- **CAPA (P01):** Si T01-T22 falla, `pre_deployment_checklist.py` escribe automáticamente una línea JSON en `logs/capa/ORD-{id}.jsonl` con clase C2 (defecto técnico corregible).
- **MSA (P02):** Cada 10 ciclos en Fase B, el Oráculo inyecta un defecto conocido (look-ahead bias simulado) en un challenger dummy. Si el Red Team no lo detecta (Sensibilidad < 90%), abre CAPA Clase C0 y pausa S3.
- **Andon de Silencio (§B.23):** Si `evaluaciones_totales > 0` y `eventos_ejecutados == 0` durante 5 días hábiles, transición a `ANDON_BLOQUEO`.

---

## OBJETIVO 4: INGENIERÍA Y PRESUPUESTO DETALLADO DE TOKENS

### 4.1 Corrección Matemática del Presupuesto Fase A (Respuesta a Track 2)

[DECISIÓN DE PLANTA] Track 2 elevó el presupuesto a 75,000 tokens argumentando que los LLMs requieren depuración. Track 3 acepta el límite superior de 75,000 como Circuit Breaker absoluto, pero establece un **Presupuesto Base de 48,600 tokens** y una **Reserva de Contingencia de 26,400 tokens**. La reserva solo se desbloquea si `pre_deployment_checklist.py` retorna fallos en T01-T04.

| Etapa | Módulo / Actividad | Rol | Proveedor | Tokens Input | Tokens Output | Total Base | Reserva Depuración | Total Máximo |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| F0.1 | Diseño JSONs (Instancias, Filtros, Gobernanza) | Constructor | A | 1,500 | 1,000 | 2,500 | 1,500 | 4,000 |
| F0.2 | Implementación `atomic_writer.py` + `rejection_logger.py` | Constructor | A | 2,000 | 1,500 | 3,500 | 2,000 | 5,500 |
| F0.3 | Implementación `parcheo_reversible.py` | Constructor | A | 1,000 | 800 | 1,800 | 1,000 | 2,800 |
| F0.4 | Implementación `archivero_consolidador.py` | Constructor | A | 2,500 | 1,800 | 4,300 | 2,500 | 6,800 |
| F0.5 | Implementación `t04_watchdog_wrapper.py` | Constructor | A | 3,000 | 2,000 | 5,000 | 4,000 | 9,000 |
| F0.6 | Implementación `orquestador_sidecar.py` | Constructor | A | 3,500 | 2,500 | 6,000 | 4,000 | 10,000 |
| F0.7 | Implementación `llm_router.py` + `token_accounting.py` | Constructor | A | 2,500 | 1,500 | 4,000 | 3,000 | 7,000 |
| F0.8 | Refactor `aduana_archivero.py` (Regex \b) | Constructor | A | 1,500 | 1,000 | 2,500 | 1,500 | 4,000 |
| F0.9 | Implementación `generador_requirements.py` | Constructor | A | 1,000 | 800 | 1,800 | 1,000 | 2,800 |
| F0.10 | Documentación Técnica Mínima | Constructor | A | 3,000 | 2,000 | 5,000 | 2,000 | 7,000 |
| F0.11 | Debugging Cruzado (Fallback Proveedor B) | Constructor | B | 4,000 | 3,000 | 7,000 | 3,900 | 10,900 |
| **TOTAL** | **Fase A (Construcción SMVP)** | | | | | **43,400** | **26,400** | **69,800** |

*Nota: El máximo teórico es 69,800. El Circuit Breaker financiero absoluto de Track 2 (75,000) protege contra desbordamientos imprevistos.*

### 4.2 Fase B: Operación Continua (Por Expediente Experimental S1–S6)

Desglose exacto por línea de investigación (KA = Conocimiento, TI = Herramienta, H = Hipótesis Estratégica).

| Estado FSM | Línea | Rol | Proveedor | Tokens Input (Contexto) | Tokens Output (Generación) | Total/Ciclo | Notas de Optimización |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1_PLAN | KA/TI/H | Archivero | N/A | 0 | 0 | 0 | Determinista puro |
| S2_RESEARCH | KA | Explorador | C (Renovable) | 2,500 | 2,000 | 4,500 | Temp 0.15. Prohibido citar normas ISO. Solo estadística. |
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

| Trigger | Condición Matemática | Acción Automática | Impacto en FSM |
| :--- | :--- | :--- | :--- |
| **Andon S2** | Explorador genera > 4,500 tokens sin emitir JSON válido (falla `extraer_bloque_json`) | Abortar S2, transicionar a S6 con estado "RECHAZADO_FORMATO" | Ahorra tokens de S3/S4 |
| **Andon S3 (Red Team)** | Red Team rechaza 3 hipótesis consecutivas del mismo Constructor | Pausar Constructor, alertar Operador | Evita bucles de diseño infinito |
| **Andon S5 (Amend)** | Constructor requiere > 2 ciclos de Amend para pasar T01-T04 | Abortar S5, transicionar a S6 con estado "RECHAZADO_INViable" | Protege contra deuda técnica |
| **Circuit Breaker Diario** | Suma de tokens Proveedor C + D > 700,000 en 24h | Bloquear nuevas invocaciones hasta reset UTC | Respeta límites RPM/Diarios |
| **Circuit Breaker Fase A** | Tokens acumulados Fase A > 75,000 | Bloqueo total de construcción | Fuerza SMVP mínimo realista |

### 4.4 Proyección de Rendimiento por Millón de Tokens (Tabla Numérica Completa)

Basado en los umbrales de referencia (§B.17) y la corrección DSR integrada en `token_accounting.py`:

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

1. **Síntesis Arquitectónica Terminal Ronda 11:** Se fusiona el rigor normativo de Track 1 (schemas JSON, validación AST, consolidación `.marker`) con la viabilidad TOC de Track 2 (intercepción de árbol de procesos, circuit breakers, fusión de stubs en `ejecutar_fase_f0.py`), añadiendo la capa operativa completa de Track 3 (FSM S1-S6, Router LLM, Conteo Dual de Telemetría, Presupuesto Tokenizado corregido por DSR).
2. **Resolución de Inyección de Telemetría:** Se prohíbe modificar DUTs legacy en cuarentena de forma irreversible. Se implementa `parcheo_reversible.py` que inyecta `[EVAL_CANDIDATO]` con garantía criptográfica de reversión (SHA-256), resolviendo tanto la necesidad matemática de Track 2 (Q05) como la pureza de proceso exigida por Track 1.
3. **Colisión de Magic Numbers Resuelta:** `registro_instancias.json` aísla físicamente la telemetría asignando rangos 99XXXXXX. El consolidador opera por offset de bytes.
4. **Economía de Tokens Definida Matemáticamente:** Se establece el límite base de 48,600 tokens (con reserva hasta 75,000) para Fase A y 21,500 tokens por ciclo en Fase B. Se integra la fórmula de Deflated Sharpe Ratio en la contabilidad de tokens (`token_accounting.py`), garantizando que la métrica P08 refleje productividad científica real y no volumen de iteraciones espurias.
5. **Próximo Paso Físico Inmediato:** El Operador debe ejecutar los Pasos 1 a 4 de la Sección 3.1 (Crear directorios, poblar JSONs, sobrescribir `requirements.txt` usando `generador_requirements.py`, aplicar parcheo reversible en rama cuarentena). Una vez completado, el Constructor generará `atomic_writer.py` y `rejection_logger.py` consumiendo los primeros 3,500 tokens de la bolsa.