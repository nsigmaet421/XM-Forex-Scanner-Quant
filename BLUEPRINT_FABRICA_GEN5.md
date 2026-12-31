# BLUEPRINT: FÁBRICA CUANTITATIVA HÍBRIDA (GEN-5 — ARQUITECTURA DE 7 ESTACIONES)

## 1. Mapeo Industrial SCOR DS + Marcos López de Prado
* **Estación 1 (Data Curation - Source):** `quant_lab/information_bars.py` (*Tick Imbalance Bars* AFML Cap. 2) + bloqueos *Poka-Yoke* de datos congelados y spreads.
* **Estación 2 (Feature Analysis - Make):** `FFD (d=0.40)`, `Hurst DFA-1`, `Entropía de Shannon`, `MTF Fractal Alignment` y `Order Flow Delta`.
* **Estación 3 (Strategy Development - Puerta Causal):** `quant_lab/causal_validator.py` (*Anti-Factor Mirage 2026* — detección y veto automático de colisionadores).
* **Estación 4 (Testing - Validation):** `quant_lab/uniqueness_weights.py` (`Average Uniqueness` AFML Cap. 4 + `Purged CV` con embargo de 3 barras) y `DSR` sobre **N Efectivo**.
* **Estación 5 (Deployment - Deliver):** `quant_lab/reporte_ia.py` (`v3.3`), `check_planta.py` (Tablero Andon TPM) y `quant_lab/parte_diario.py` (`estado_planta.json`).
* **Estación 6 (Portfolio Oversight - Plan):** `Hierarchical Risk Parity (HRP)`, `Causalidad de Granger M15` y `Estrés Cisne Negro EVT (nu MLE)`.
* **Estación 7 (Portfolio Implementation - Deliver/Return):** `quant_lab/dynamic_sizing.py` (AFML Cap. 10), `optimizador_frontera.py`, `fill_probability.py`, `gestor_ordenes.py` (`v2.1` con `PROTEGER`) y `sincronizar_bitacora_ml.py`.

## 2. Las 5 Reglas de Oro y Poka-Yokes
1. **La Cerca de Chesterton (ISO 8.5.6):** No eliminar ningún candado de código sin demostrar antes que se resuelve su causa raíz.
2. **Ley 1/e (DSR 2014):** Detener la exploración tras probar el 37% de variantes justificables y aceptar la primera que supere a todas las anteriores.
3. **Anti-Factor Mirage:** Veto inmediato a cualquier variable identificada como *Collider* por independencia marginal vs. dependencia condicional.
4. **Relevo de Turno sin Amnesia (ISO 7.5):** Todo turno inicia leyendo `estado_planta.json` y sus 5 cicatrices empíricas.
5. **Andon de Ruptura (CUSUM Jidoka):** Ante ruptura estructural o rollover bancario, bloqueo automático de entradas nuevas.