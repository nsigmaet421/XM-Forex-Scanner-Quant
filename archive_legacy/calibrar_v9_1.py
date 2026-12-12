from pathlib import Path

ROOT = Path(__file__).resolve().parent
p_dec = ROOT / "xm_forex" / "decide.py"
code = p_dec.read_text(encoding="utf-8")

# 1. Hacer que el Escudo de Caos (Hurst + Entropia) aplique SIEMPRE (sin excepcion en sweep)
old_chaos = '''    # Escudo Teoria del Caos (excepto cuando hay barrido de liquidez institucional claro)
    if sweep == 0.0:
        if 0.47 <= h_val <= 0.53:
            out["blocks"].append("ruido fractal aleatorio (H=" + format(h_val, ".2f") + ")")
            return out
        if ent_val > float(s.get("max_entropy", 0.96)):
            out["blocks"].append("caos / alta entropia (" + format(ent_val, ".2f") + ")")
            return out'''

new_chaos = '''    # Escudo Teoria del Caos obligatorio en todos los motores
    if 0.47 <= h_val <= 0.53:
        out["blocks"].append("ruido fractal aleatorio (H=" + format(h_val, ".2f") + ")")
        return out
    if ent_val > float(s.get("max_entropy", 0.96)):
        out["blocks"].append("caos / alta entropia (" + format(ent_val, ".2f") + ")")
        return out'''

# 2. Exigir que Motor C (Liquidity Sweep) solo entre en regimen antipersistente (H < 0.47) y extremo Z-Score
code = code.replace(old_chaos, new_chaos)
code = code.replace('if sweep == 1.0 and t_s != "BAJISTA" and r <= 55.0:', 'if sweep == 1.0 and h_val < 0.47 and z_val <= -1.2 and t_s != "BAJISTA" and r <= 42.0:')
code = code.replace('if sweep == -1.0 and t_s != "ALCISTA" and r >= 45.0:', 'if sweep == -1.0 and h_val < 0.47 and z_val >= 1.2 and t_s != "ALCISTA" and r >= 58.0:')

p_dec.write_text(code, encoding="utf-8")
print("[v9.1 OK] Motor C Anti-Stop-Hunt filtrado por Hurst + Entropia + Z-Score.")
