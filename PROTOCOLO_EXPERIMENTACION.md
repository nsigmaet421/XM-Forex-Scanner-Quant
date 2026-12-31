# PROTOCOLO DE EXPERIMENTACIÓN ITERATIVA PARA DECISIONES DE TRADING (Poka-Yoke SR 11-7)

## Regla de Oro
La IA **NUNCA** fija `Stop Loss` o `Take Profit` por intuición. Todo nivel propuesto debe citar explícitamente la fórmula o herramienta determinista que lo respalda (`optimizador_frontera.py`, `mapa_liquidez.py`, `ATR`, `VWAP ±2σ`, `POC`).

## Bucle Científico de Decisión (Sin Límite de Iteraciones)
1. **Diagnóstico Inicial (`reporte_ia.py` v3.1 + `estado_planta.json`):** Evaluación de régimen, alineación `MTF`, liquidez horaria y radar multi-activo.
2. **Identificación de Gaps (Cuando falte evidencia decisiva):** La IA declara exactamente:
   * **Gap identificado:** Qué variable o comportamiento falta medir.
   * **Justificación:** Por qué es decisivo en el régimen actual.
   * **Experimento propuesto:** Script determinista o sonda en RAM exacta.
   * **Criterio binario:** Qué umbral numérico autoriza la orden y qué umbral decreta veto.
3. **Validación y Ejecución Determinista:** El operador ejecuta el experimento y entrega los resultados numéricos.
4. **Propuesta Estructurada (`BUY/SELL + Entry + SL + TP1/TP2 + Expiración`):** Solo si los datos superan el criterio binario y los filtros Six Sigma.
5. **Autorización y Cierre de Turno:** Ejecución vía `gestor_ordenes.py` (v2.1) y generación de relevo con `quant_lab/parte_diario.py`.