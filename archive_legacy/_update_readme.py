# Añadir sección al README.md con el cierre de la fase de sizing

readme_add = """

## Cierre de la fase de investigación del sizing (motor 3H)

Fecha: 2026-12-11
Dataset: XM MT5, 90,000 velas M1, 3 meses (sep-dic 2026), 487 ventanas de 180m.

### Comparación de 3 métodos para predecir toque de SL de 30 pips en 180m

| Dirección | Método | Err (pp) | Brier | LogLoss | AUC | Veredicto |
|---|---|---|---|---|---|---|
| LONG | Poisson Condicional (m=5) | 1.33 | 0.1132 | 0.3853 | 0.5569 | Calibración precisa, AUC débil |
| LONG | safety_10m (9 features) | 3.96 | 0.1019 | 0.3514 | **0.7155** | **Mejor en LONG** |
| LONG | mc_robust (corregido) | 4.79 | 0.1909 | 0.7127 | 0.5310 | Descalibrado |
| SHORT | Poisson Condicional (m=5) | 6.40 | 0.0710 | 0.2672 | **0.7089** | **Mejor en SHORT** |
| SHORT | safety_10m (9 features) | 7.75 | 0.0762 | 0.2940 | 0.4840 | Azar en SHORT |
| SHORT | mc_robust (corregido) | 10.23 | 0.1611 | 0.6124 | 0.3700 | Peor que azar |

### Regla operativa final

- **LONG**: usar `safety_10m` (9 features) como filtro de entrada y sizing base.
- **SHORT**: usar `Poisson Condicional` (m=5) como sizing base.
- **`mc_robust`**: descartado del sizing. No usar sus probabilidades crudas para clasificación binaria.
- **No promover el motor 3H a producción** con N=147. Mantener en demo con sizing conservador.

### Limitaciones

- N=147 ventanas de test. IC95% del AUC es amplio (~0.60-0.80). No es concluyente al 95%.
- La asimetría LONG/SHORT es consistente con Dukascopy, pero requiere más datos (6-12 meses de XM MT5) para confirmar.
- El spread de XM MT5 (1.0-1.4 pips) degrada la calibración vs. Dukascopy (sin spread real).

### Conclusión

La fase de investigación del sizing para el motor 3H está cerrada. Ningún método tiene edge concluyente con N=147. La compuerta de producción sigue cerrada. El motor 3H se queda en demo con la regla asimétrica (safety para LONG, Poisson para SHORT) y sizing conservador, mientras se acumulan más datos.

"""

from pathlib import Path
p = Path("README.md")
txt = p.read_text(encoding="utf-8")
if "Cierre de la fase de investigación del sizing" not in txt:
    txt += readme_add
    p.write_text(txt, encoding="utf-8")
    print("[OK] README actualizado con cierre de fase de sizing")
else:
    print("[SKIP] README ya tiene la sección de cierre")
