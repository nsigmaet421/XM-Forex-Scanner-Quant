# XM Forex, Indices & Crypto Quantitative Plant — Desk Híbrido (Python/MT5 + IA)

Planta cuantitativa de grado institucional construida bajo disciplina **Lean Six Sigma / Kaizen** y fundamentada en la literatura de **Marcos López de Prado** (*AFML*, *MLAM*, *Deflated Sharpe Ratio*). Combina un núcleo determinista calibrado en **Python + MetaTrader 5** con una capa cognitiva de **IA Econométrica (*Testing Vertical* / SR 11-7)**.

---

## 1. Arquitectura de la Planta (`quant_lab/` + Ejecución Autónoma)

| Módulo | Función Cuantitativa / Industrial | Calibración Kaizen en RAM |
| :--- | :--- | :--- |
| **`quant_lab/reporte_ia.py` (v2.3)** | **Sensor Maestro JSON:** Auto-sincroniza velas MT5, mide regímenes (`Hurst DFA-1`), memoria fraccionaria (`FFD d=0.40`), rupturas estructurales (`CUSUM Jidoka`), liquidez (`VWAP ±2σ`, `Order Flow`, `POC 6h`, `Absorción M5`) y probabilidades `Monte Carlo First-Passage` (`3,000` rutas). | `DFA_RW ≈ 0.50`, `Parkinson_GBM ≈ 1.00`, `VWAP`, `M5_Wick`, `CUSUM` |
| **`quant_lab/hrp_portafolio.py`** | **Hierarchical Risk Parity (HRP):** Clustering jerárquico de riesgo con filtro Six Sigma (`Peaje <= 7%`) para evitar exposición duplicada en el mismo clúster. | Validación sintética de clústeres y varianza inversa |
| **`quant_lab/lead_lag_granger.py`** | **Causalidad de Granger (`M15`):** Detecta qué activo lidera el movimiento global con 15 a 30 minutos de anticipación (`p < 0.025`). | Prueba F sintética con rezago conocido (`p < 0.01`) |
| **`quant_lab/estres_cisne_negro.py`** | **Teoría de Valores Extremos (EVT):** Simula 5,000 escenarios de crisis con colas pesadas (`t-Student df=2.5`) y deslizamiento de liquidez en Stop Loss. | Verificación de cuantiles extremos (`0.1% > 2.5x Normal`) |
| **`quant_lab/entropia_shannon.py`** | **Entropía de Permutación (Bandt & Pompe):** Mide el grado de orden algorítmico vs. ruido térmico (`[0, 1]`) por activo. | Contraste ruido blanco (`> 0.98`) vs. señal ordenada (`< 0.92`) |
| **`quant_lab/viabilidad_cuenta_real.py`** | **Filtro Poka-Yoke de Capital Real (`$3,000 MXN`):** Calcula el costo exacto en MXN de `1.2x ATR` al lote mínimo de XM en `M5`, `M15` y `H1`. | Verificación analítica de riesgo MXN y tipo de cambio en vivo |
| **`quant_lab/auditoria_six_sigma.py`** | **Control Estadístico de Procesos (SPC):** Audita capacidad de costos (`Cpk`), cobertura real de Conos EWMA y *Deflated Sharpe Ratio* (`DSR`). | Validación de cobertura nominal `68% / 95%` |
| **`quant_lab/test_overfitting.py`** | **Testing Vertical (*Walk-Forward* Ciego):** Separa muestra *In-Sample (60%)* vs. *Out-of-Sample (40%)* para rechazar reglas sobreajustadas. | Validación temporal estricta sin *look-ahead bias* |
| **`gestor_ordenes.py`** | **Ejecutor Universal en Nube XM:** Coloca, modifica o cancela órdenes divididas (`TP1` + `TP2`) directamente en el servidor XM con candado Demo. | Protección en servidor sin depender de PC encendida |
| **`post_mortem_edge.py`** | **Auditoría Forense en Vivo:** Monitorea posiciones abiertas, órdenes pendientes y métricas históricas cerradas (`PF`, `Win Rate`, `Payoff`). | Lectura directa de historial y libro de órdenes MT5 |

---

## 2. Flujo Operativo Dinámico (Bucle Cognitivo-Determinista)

1. **Capa No Determinista (IA + Búsqueda Web):** Escaneo de calendario macroeconómico, eventos de alto impacto y narrativa institucional del día.
2. **Sonda Determinista Maestra:** Ejecución de `py quant_lab\reporte_ia.py` (v2.3) para obtener la radiografía JSON completa y verificar alertas *Jidoka* (`CUSUM`).
3. **Investigación Dinámica Bajo Demanda:** Según las anomalías detectadas, la IA invoca herramientas especializadas (`auditor_profundo.py`, `hrp_portafolio.py`, `lead_lag_granger.py`, `entropia_shannon.py`, `estres_cisne_negro.py`) o sondas en RAM.
4. **Ejecución Autónoma & Post-Mortem:** Envío parametrizado mediante `py gestor_ordenes.py` y seguimiento continuo con `py post_mortem_edge.py`.
