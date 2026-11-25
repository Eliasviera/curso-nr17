# -*- coding: utf-8 -*-
"""Resume a carga real por módulo a partir dos tempos do roteiro.md.

    python resumo-carga.py

Lê os cabeçalhos "## Tela N.N — Título · M:SS" (já atualizados pela duração
real do áudio por medir-duracoes.py) e soma por módulo.
"""
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

RAIZ = os.path.dirname(os.path.abspath(__file__))
texto = open(os.path.join(RAIZ, "roteiro.md"), encoding="utf-8").read()


def hhmm(s):
    return f"{s // 60}:{s % 60:02d}"


def telas_de(parte):
    return [int(a) * 60 + int(b) for a, b in
            re.findall(r"## Tela \d+\.\d+\s*—\s*.+?\s*·\s*(\d+):(\d\d)", parte)]


ma = re.search(r"\n# ABERTURA\s*—\s*(.+?)\n(.*?)(?=\n# MÓDULO )", texto, re.S)
abertura = telas_de(ma.group(2)) if ma else []

total = 0
linhas = []
if abertura:
    s = sum(abertura)
    total += s
    linhas.append(("Abertura", len(abertura), s, 0))
for parte in re.split(r"\n# MÓDULO ", texto)[1:]:
    cab = parte.split("\n", 1)[0].strip()
    m = re.match(r"(\d+)\s*—\s*(.+)", cab)
    if not m:
        continue
    ts = telas_de(parte)
    quiz = len(re.findall(r"\n\*\*\d+\.\s+", parte.split("### Quiz")[1])) if "### Quiz" in parte else 0
    s = sum(ts)
    total += s
    linhas.append((m.group(2).strip(), len(ts), s, quiz))

for titulo, n, s, q in linhas:
    print(f"{titulo:<55} telas={n:>2}  {hhmm(s):>6}  quiz={q}")
print(f"{'TOTAL':<55} telas={sum(l[1] for l in linhas):>2}  {hhmm(total):>6}")
