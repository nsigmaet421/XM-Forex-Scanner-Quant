# Laboratorio Aislado: Experimentos de Corto Plazo (`experimento_tiro_unico_500/`)

Este directorio es **100% independiente** del motor institucional principal (`v16.4` en `xm_forex/`).

## Reglas de Seguridad de esta Carpeta
1. **`base_tiro_unico.py` es inmutable:** Define la l?nea base oficial (`$3,000 -> $3,500 MXN` y retiro definitivo, `N = 10,000` Monte Carlo + `Blind Walk` placebo). Cualquier optimizaci?n nueva debe importarlo sin alterarlo.
2. **Bloqueo estricto solo para Demo (`ACCOUNT_TRADE_MODE_DEMO`):** Todos los bots en vivo de esta carpeta (`bot_regresion_alpha_beta_demo.py`, `bot_demo_m5_asimetrico.py`, `prototipo_m1_poisson.py`) verifican el modo de cuenta antes de enviar cualquier orden y tienen `magic` aislados (`202101`, `202105`, `202109`).
