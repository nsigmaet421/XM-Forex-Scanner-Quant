# 03. ESTATUTO DE GOBERNANZA DE AGENTES LLM Y AUTO-MEJORA CONTROLADA
**Version:** 1.0 (Protocolo Interno de Control de Agentes)

---

## 1. Principio Rector
Los trabajadores de esta planta son **agentes LLM sin estado (`stateless`)**, no trabajadores humanos. Por lo tanto, no se gobiernan mediante instrucciones abiertas, sino mediante **rieles deterministicos externos** controlados por el orquestador.

## 2. Las 5 Leyes Operativas de la Planta
1. **Puestos como Cajas Cerradas (`Rieles Fijos`):**
   - Ningun agente tiene acceso libre al sistema de archivos ni puede decidir donde guardar su trabajo. Recibe una entrada acotada (`JSON`/plantilla), ejecuta una sola funcion de puesto y entrega una salida bajo esquema estricto.
2. **Los LLMs Proponen; las Maquinas Deterministas Juzgan:**
   - Ningun agente LLM tiene autoridad para declarar rentable una estrategia o libre de errores un codigo. Esa validacion corresponde exclusivamente a programas deterministicos en Python y MetaTrader 5.
3. **Diversidad Heterogenea en Auditorias (`Nunca Auto-Aprobacion`):**
   - Toda revision semantica o critica Red Team debe ser ejecutada por un modelo de **familia distinta** a la del agente que genero la pieza.
4. **Auto-Mejora Controlada por Banco de Pruebas Fijo (`Golden Benchmark` A/B):**
   - Ningun agente modifica codigo libremente. La evolucion ocurre versionando su **Ficha de Especificacion (`Spec v1.0 -> v1.1`)** y sometiendola a un banco fijo de casos reales. Solo se promueve una nueva version si supera objetivamente la calificacion de la anterior sin degradar eficiencia.
5. **Memoria Colectiva de Fallos (`Failure Ledger`):**
   - Todo rechazo en cualquier compuerta (`Gate 1` a `Gate 4`) registra su causa tecnica exacta y se inyecta automaticamente como restriccion preventiva en los turnos siguientes para evitar repetir errores.
