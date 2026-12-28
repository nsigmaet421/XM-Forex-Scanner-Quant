# CAPA 1: MARCO NORMATIVO, MADUREZ TECNOLOGICA (TRL) Y SUPUESTOS ESTRUCTURALES DEL DEPARTAMENTO DE I+D INDUSTRIAL
**Fecha:** 2026-12-28
**Sistema Base:** XM-Forex-Scanner-Quant (`v66.2` congelado en SDCA)
**Estado:** Aprobado como cimiento normativo previo al estudio de procesos APICS DCOR.

---

## 1. Arquitectura Normativa de 4 Capas Armonizadas

El Departamento de I+D Industrial opera bajo cuatro estandares internacionales que cubren dimensiones distintas y complementarias:

| Estandar Industrial | Dominio que Gobierna | Aplicacion Exacta en el Departamento de I+D |
| :--- | :--- | :--- |
| **APICS DCOR** *(Design Chain Operations Reference)* | Estructura los procesos operativos de la cadena de diseno en 5 bloques: **Plan, Research, Design, Integrate y Amend**. | Define el flujo operativo diario entre exploracion de teorias (`Research`), diseno de prototipos/herramientas (`Design`), integracion (`Integrate`) y correccion tras fallos (`Amend`). |
| **ISO 56002** *(Sistema de Gestion de la Innovacion)* | Establece la gobernanza organizacional bajo ciclo **PDCA** (contexto, liderazgo, planificacion, soporte, operaciones, evaluacion y mejora). | Gobierna la **Doble Via** (`Track Manual` + `Track Automatizado`), la asignacion de presupuesto de tokens por linea y el arbitraje del Operador. |
| **ISO 16290 / TRL** *(Technology Readiness Levels 1–9)* | Mide la madurez real de una tecnologia desde **TRL 1** (principio teorico) hasta **TRL 9** (sistema probado en entorno operativo real). | Obliga a que toda teoria (`KA-xxx`), mejora de herramienta (`TI-xxx`) o hipotesis (`Hxxx`) escale nivel por nivel desde simulacion aislada (`TRL 3-4`) hasta Demo AWS (`TRL 7-8`) y Real (`TRL 9`). |
| **DFSS / DMADV** *(Design for Six Sigma)* | Metodologia estadistica (**Define, Measure, Analyze, Design, Verify**) para disenar prototipos con capacidad `Cpk >= 1.33` y control de riesgos (`DFMEA`). | Prohibitivo optimizar a ciegas: exige pre-registro, `DFMEA` (`RPN <= 100`), `DoE Taguchi` de 3 niveles y falsacion adversaria (*Red Team*). |

---

## 2. Escala de Madurez Tecnologica (ISO 16290 / TRL) Aplicada al I+D

Ningun artefacto puede saltar niveles TRL ni pasar directo a produccion:

* **TRL 1 – 2 (Observacion y Formulacion):** Revision teorica (`KA-xxx`), identificacion de mecanismo fisico/estadistico y pre-registro formal (`Hxxx` / `TIxxx`).
* **TRL 3 (Prueba de Concepto Analitica):** Validacion matematica aislada sobre datos historicos sin acoplar al bot completo; verificacion `AST` anti-leakage.
* **TRL 4 (Validacion en Laboratorio):** Ejecucion en entorno de simulacion local con fisica exacta `XM 1:100` (nano-lotes `0.001`, `DoE Taguchi` de 3 niveles y `Monte Carlo`).
* **TRL 5 – 6 (Integracion en Prototipo Challenger):** Ensamblaje dentro de `research/track_automatizado/bots/` o `track_manual/bots/` y evaluacion contra el Spec completo (`PF >= 3.5`, `Cpk >= 1.33`, `P(20x) >= 99%`).
* **TRL 7 – 8 (Demostracion en Entorno Operativo Real — SDCA):** Aprobacion exclusiva del Operador para ejecucion congelada en AWS Demo (`spread` y `slippage` reales auditados cada viernes).
* **TRL 9 (Operacion Real):** Despliegue autorizado por el Operador tras superar SDCA.

---

## 3. Los 6 Supuestos Estructurales Inamovibles

1. **Asimetria Cognitivo-Determinista (Regla Jidoka):** Un LLM jamas mide ni certifica su propia exactitud. El **Plano Cognitivo** (LLMs) propone, deduce y ataca disenos; el **Plano Fisico-Determinista** (Python auditado) calcula metricas, aplica Lista Roja y bloquea cualquier desvio.
2. **Granularidad de Prototipo Unico (NPI):** Todo hallazgo (`KA-xxx`), mejora (`TI-xxx`) o hipotesis (`Hxxx`) converge hacia la evolucion controlada de una unica linea maestra de prototipo (`v66.2 -> v66.3 -> v66.x`).
3. **Cuarentena Absoluta de Produccion:** El departamento de I+D tiene lectura sobre telemetria de SDCA, pero **cero permisos de escritura** sobre `experimento_tiro_unico_500/` ni credenciales operativas.
4. **Doble Via con Foco Ortogonal (Industria 5.0):** El `Track Manual` (Operador + IA) y el `Track Automatizado` (Pool Elite) trabajan en paralelo con focos diferenciados y polinizacion cruzada via `indice_resultados.json`, conservando el Operador el 100% de la autoridad final.
5. **Trazabilidad Acumulativa Honesta (`n_trials`):** Todo experimento registrado suma al contador global `n_trials` (base `169`), obligando a penalizar el *data snooping* conforme crece el numero de pruebas.
6. **Presupuesto de Tokens como Activo Finito (Regla 20/80):** Maximo 20% del presupuesto se invierte en construir y calibrar el departamento; el 80% restante se destina a produccion de I+D bajo compuertas de corte temprano (*Andon*), reservando las bolsas unicas (`100milionseek` y `Dahl`) para candidatos que ya superaron el filtro inicial en cuota renovable (`CrowLLM` / `xKiro`).
