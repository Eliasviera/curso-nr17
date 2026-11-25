# -*- coding: utf-8 -*-
"""Mede a duração real de audio/<tela>.mp3 e atualiza os tempos no roteiro.md.

Os tempos do cabeçalho ("## Tela 2.1 — Título · 3:50") foram estimados a
130 palavras/min. Depois da narração gerada, a duração real passa a mandar:
o build.py soma esses valores e o player usa o tempo como referência.

    python medir-duracoes.py            mede, reescreve o roteiro e mostra o total
    python medir-duracoes.py --seco     só mede (não grava nada)
    python medir-duracoes.py --rebuild  mede, reescreve e roda o build.py
"""
import os
import re
import subprocess
import sys

import imageio_ffmpeg

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

RAIZ = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.path.join(RAIZ, "audio")
ROTEIRO = os.path.join(RAIZ, "roteiro.md")
HEADER = re.compile(r"(## Tela (\d+\.\d+)\s*—\s*.+?\s*·\s*)(\d+):(\d\d)")


def duracao(arquivo):
    saida = subprocess.run(
        [imageio_ffmpeg.get_ffmpeg_exe(), "-i", arquivo],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stderr
    achado = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", saida)
    if not achado:
        raise RuntimeError("sem duração em " + arquivo)
    h, m, s = achado.groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def main():
    seco = "--seco" in sys.argv
    texto = open(ROTEIRO, encoding="utf-8").read()
    medidas = {}
    faltando = []
    for n in re.findall(r"## Tela (\d+\.\d+)", texto):
        caminho = os.path.join(AUDIO, n + ".mp3")
        if not os.path.exists(caminho):
            faltando.append(n)
            continue
        medidas[n] = duracao(caminho)

    antigos = {n: int(a) * 60 + int(b) for n, a, b in
               re.findall(r"## Tela (\d+\.\d+)\s*—\s*.+?\s*·\s*(\d+):(\d\d)", texto)}

    def troca(m):
        n = m.group(2)
        if n not in medidas:
            return m.group(0)
        s = int(round(medidas[n]))
        return f"{m.group(1)}{s // 60}:{s % 60:02d}"

    novo = HEADER.sub(troca, texto)

    total_antigo = sum(antigos.values())
    total_novo = sum(int(round(v)) for v in medidas.values())
    if faltando:
        print(f"atenção: {len(faltando)} telas sem mp3 ({', '.join(faltando[:8])}{'…' if len(faltando) > 8 else ''})")
    for n in sorted(medidas, key=lambda x: tuple(map(int, x.split(".")))):
        s = int(round(medidas[n]))
        a = antigos.get(n, 0)
        dif = s - a
        marca = f"{dif:+d}s" if dif else "—"
        print(f"  {n:>4}  {a//60}:{a%60:02d} → {s//60}:{s%60:02d}  ({marca})")
    print(f"total estimado {total_antigo // 60}:{total_antigo % 60:02d} → "
          f"real {total_novo // 60}:{total_novo % 60:02d} ({total_novo}s)")

    if seco:
        print("modo --seco: nada gravado")
        return
    if novo != texto:
        open(ROTEIRO, "w", encoding="utf-8", newline="").write(novo)
        print("roteiro.md atualizado")
    if "--rebuild" in sys.argv:
        subprocess.run([sys.executable, os.path.join(RAIZ, "build.py")], check=True, cwd=RAIZ)


if __name__ == "__main__":
    main()
