"""
AUDITOR DE CAPITAL HUMANO SINTETICO ? INDUSTRIA 6.5 (HR ANALYTICS + SIX SIGMA + APICS)
Evalua FPY, ROI de Tokens y Ranking UCB1 de cada departamento sin gastar tokens de API.
"""
from collections import defaultdict
import json
from pathlib import Path
import re

COMBO = Path(r"C:\Users\net42\combo_router")
GEN_F = COMBO / "genoma_evolutivo.json"
TOP_F = COMBO / "cosecha_kaizen" / "TOP_EVOLUCION_CERTIFICADA.md"

def auditar_capital_humano():
    print("=" * 95)
    print(" AUDITORIA DE CAPITAL HUMANO SINTETICO (INDUSTRIA 6.5 | HR ANALYTICS & SIX SIGMA)")
    print("=" * 95)
    if GEN_F.exists():
        g = json.loads(GEN_F.read_text(encoding="utf-8"))
        stats = g.get("stats_ucb", {})
        ranking = sorted(stats.items(), key=lambda x: x[1]["score"] / max(1, x[1]["n"]), reverse=True)
        print(f"  Ola Actual: #{g.get('ola', 1)} | Tokens Totales Est.: {g.get('tokens_est', 0):,}")
        print("
  [RANKING DE DESEMPENO POR PUESTO (UCB1 SCORE PROMEDIO)]")
        for cid, st in ranking:
            prom = st["score"] / max(1, st["n"])
            estado = "ESTRELLAS (ASCENDER)" if prom >= 8.5 else ("ESTANDAR" if prom >= 7.0 else "REQUIERE RE-ENTRENAMIENTO")
            print(f"   - {cid:<22} | Turnos={st['n']:<3} | Nota Prom={prom:4.2f}/10 | {estado}")

    if TOP_F.exists():
        txt = TOP_F.read_text(encoding="utf-8")
        headers = [l for l in txt.splitlines() if l.startswith("### [")]
        por_dept = defaultdict(list)
        for h in headers:
            m_id = re.search(r"\|\s*(B\d+-[A-Z0-9-]+)", h)
            m_nt = re.search(r"NOTA:\s*(\d+)/10", h)
            if m_id and m_nt:
                por_dept[m_id.group(1)].append(int(m_nt.group(1)))
        print("
  [PRODUCCION ELITE CERTIFICADA (>=8/10) POR DEPARTAMENTO]")
        for d, notas in sorted(por_dept.items(), key=lambda x: -len(x[1])):
            dieces = sum(1 for n in notas if n == 10)
            print(f"   - {d:<22} | Joyas={len(notas):<3} | Perfectas(10/10)={dieces:<2} | Media={sum(notas)/len(notas):.2f}")

if __name__ == "__main__":
    auditar_capital_humano()
