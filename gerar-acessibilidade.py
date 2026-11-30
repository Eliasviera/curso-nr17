# -*- coding: utf-8 -*-
"""Gera as legendas .vtt de cada tela e a transcrição do curso em HTML.

    python gerar-acessibilidade.py

Lê roteiro.md (fonte única: número, título, duração medida e narração) e:
  - escreve legendas/<tela>.vtt, com cues distribuídos pela duração real do mp3;
  - escreve transcricao.html, com uma seção por módulo e âncora por tela.

O VTT usa a mesma divisão de frases do gerador de voz e desconta as pausas de
pontuação (0,30 / 0,45 / 0,55 s), para o texto acompanhar o áudio.
"""
import html
import os
import re
import sys
import textwrap

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

RAIZ = os.path.dirname(os.path.abspath(__file__))
ROTEIRO = os.path.join(RAIZ, "roteiro.md")
LEGENDAS = os.path.join(RAIZ, "legendas")
TRANSCRICAO = os.path.join(RAIZ, "transcricao.html")

PAUSA = {".": 0.55, "!": 0.55, "?": 0.55, ":": 0.45, ";": 0.45, ",": 0.30}


def stamp(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    return f"{h:02d}:{m:02d}:{s % 60:06.3f}"


def divide(narracao, dur):
    narracao = " ".join(narracao.split())
    if not narracao:
        return []
    trechos = [t.strip() for t in re.split(r"(?<=[.!?;:])\s+", narracao) if t.strip()]
    finais = []
    for t in trechos:
        if len(t) > 110:
            grupo = ""
            for p in [x.strip() for x in re.split(r"(?<=,)\s+", t) if x.strip()]:
                if len(grupo) + len(p) < 90:
                    grupo = (grupo + " " + p).strip()
                else:
                    finais.append(grupo)
                    grupo = p
            if grupo:
                finais.append(grupo)
        else:
            finais.append(t)
    finais = [f for f in finais if f.strip()]
    if not finais:
        return []

    pausas = [PAUSA.get(t[-1], 0.25) for t in finais]
    pausas[-1] = 0.0
    falado = max(dur - sum(pausas), dur * 0.5)
    pesos = [max(len(t.split()), 1) for t in finais]
    soma = sum(pesos)

    cues, t0 = [], 0.0
    for t, pausa, peso in zip(finais, pausas, pesos):
        t1 = t0 + falado * peso / soma
        cues.append((t0, t1, "\n".join(textwrap.wrap(t, 42))))
        t0 = t1 + pausa
    return cues


def vtt(cues):
    out = ["WEBVTT", "Kind: captions", "Language: pt-BR", ""]
    for i, (a, b, texto) in enumerate(cues, 1):
        out += [str(i), f"{stamp(a)} --> {stamp(max(b, a + 0.4))}", texto, ""]
    return "\n".join(out)


def main():
    texto = open(ROTEIRO, encoding="utf-8").read()

    ma = re.search(r"\n# ABERTURA\s*—\s*(.+?)\n(.*?)(?=\n# MÓDULO )", texto, re.S)
    blocos = [("Abertura", "O olhar de quem é da área", ma.group(2))] if ma else []
    for parte in re.split(r"\n# MÓDULO ", texto)[1:]:
        cab = parte.split("\n", 1)[0].strip()
        m = re.match(r"(\d+)\s*—\s*(.+)", cab)
        if m:
            blocos.append((f"Módulo {m.group(1)}", m.group(2).strip(), parte))

    os.makedirs(LEGENDAS, exist_ok=True)
    for antigo in os.listdir(LEGENDAS):
        if antigo.endswith(".vtt"):
            os.remove(os.path.join(LEGENDAS, antigo))

    modulos, total, segundos = [], 0, 0
    for rotulo, titulo, parte in blocos:
        base = re.search(r"\*\*Base:\*\*\s*(.+)", parte)
        obj = re.search(r"\*\*Objetivo:\*\*\s*(.+)", parte)
        lista = []
        for tb in re.split(r"\n## Tela ", parte)[1:]:
            first = tb.split("\n", 1)[0].strip()
            tm = re.match(r"(\d+\.\d+)\s*—\s*(.+?)\s*·\s*(\d+):(\d\d)$", first)
            if not tm:
                continue
            n, dur = tm.group(1), int(tm.group(3)) * 60 + int(tm.group(4))
            mn = re.search(r"\*\*Narração \(voz\):\*\*\n(.*?)\n\n", tb, re.S)
            narr = " ".join(mn.group(1).split()).strip().strip('"') if mn else ""
            mt = re.search(r"\*\*Texto na tela[^:]*:\*\*\s*(.+)", tb)
            txt = mt.group(1).strip().strip('"') if mt else ""
            cues = divide(narr, dur)
            if cues:
                open(os.path.join(LEGENDAS, f"{n}.vtt"), "w", encoding="utf-8",
                     newline="\n").write(vtt(cues))
            lista.append({"n": n, "id": "tela-" + n.replace(".", "-"),
                          "titulo": tm.group(2).strip(), "dur": dur,
                          "narr": narr, "texto": txt})
            total += 1
            segundos += dur
        modulos.append({"rotulo": rotulo, "titulo": titulo,
                        "base": base.group(1).strip() if base else "",
                        "obj": obj.group(1).strip() if obj else "", "telas": lista})

    print(f"legendas: {total} arquivos .vtt ({segundos // 60}:{segundos % 60:02d})")

    css = """
    :root{--verde:#1F4D3A;--areia:#F5F1E8;--alerta:#C2410C}
    body{font-family:Georgia,'Times New Roman',serif;max-width:860px;margin:0 auto;padding:32px 22px 80px;color:#1b1b1b;line-height:1.5;background:#fff}
    h1{font-size:1.7rem;color:var(--verde);margin:0 0 4px}
    h2{font-size:1.15rem;color:var(--verde);margin:34px 0 8px;border-bottom:1px solid #e3e3e3;padding-bottom:4px}
    h3{font-size:1rem;color:var(--alerta);margin:18px 0 3px;scroll-margin-top:16px}
    .meta{color:#666;font-size:.82rem;margin:0 0 4px}
    .narr{margin:0 0 4px;text-align:justify}
    .txt{font-size:.85rem;color:#555;font-style:italic;margin:0 0 6px}
    .sumario a{display:block;padding:3px 0;color:var(--verde);text-decoration:none}
    .sumario a:hover{text-decoration:underline}
    .voltar{position:fixed;right:16px;bottom:16px;background:var(--verde);color:#fff;padding:10px 14px;border-radius:99px;text-decoration:none;font-family:sans-serif;font-size:.8rem}
    @media print{.voltar{display:none}body{padding:0}h3{page-break-after:avoid}}
    """

    partes = [
        "<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'>",
        "<meta name='viewport' content='width=device-width,initial-scale=1'>",
        "<title>Transcrição — Curso NR-17</title>",
        f"<style>{css}</style></head><body>",
        "<h1>Curso NR-17 — Ergonomia e Riscos Psicossociais</h1>",
        f"<p class='meta'>Transcrição integral da narração · {total} telas · "
        f"{segundos // 60} min · 8 módulos</p>",
        "<p>Este documento reproduz, tela por tela, a narração do curso, para leitura, "
        "impressão e uso por leitores de tela. As legendas de cada tela estão em "
        "<code>legendas/&lt;tela&gt;.vtt</code>. Para salvar em PDF, use "
        "Imprimir → Salvar como PDF no navegador.</p>",
        "<p class='meta'>Conteúdo educativo. Não substitui a norma, o PGR do estabelecimento "
        "nem avaliação de profissional de saúde.</p>",
        "<div class='sumario'><h2>Sumário</h2>",
    ]
    for m in modulos:
        partes.append(f"<p><b>{html.escape(m['rotulo'])} — {html.escape(m['titulo'])}</b></p>")
        partes.append("".join(
            f"<a href='#{t['id']}'>Tela {t['n']} — {html.escape(t['titulo'])}</a>"
            for t in m["telas"]))
    partes.append("</div>")

    for m in modulos:
        partes.append(f"<h2>{html.escape(m['rotulo'])} — {html.escape(m['titulo'])}</h2>")
        if m["base"]:
            partes.append(f"<p class='meta'><b>Base normativa:</b> {html.escape(m['base'])}</p>")
        if m["obj"]:
            partes.append(f"<p class='meta'><b>Objetivo:</b> {html.escape(m['obj'])}</p>")
        for t in m["telas"]:
            partes.append(f"<h3 id='{t['id']}'>Tela {t['n']} — {html.escape(t['titulo'])}</h3>")
            partes.append(f"<p class='meta'>Duração: {t['dur'] // 60}:{t['dur'] % 60:02d}</p>")
            partes.append(f"<p class='narr'>{html.escape(t['narr'])}</p>")
            if t["texto"]:
                partes.append(f"<p class='txt'>Texto na tela: {html.escape(t['texto'])}</p>")

    partes.append("<a class='voltar' href='curso.html'>Voltar ao curso</a>")
    partes.append("</body></html>")
    open(TRANSCRICAO, "w", encoding="utf-8", newline="\n").write("\n".join(partes))
    print(f"transcrição: {TRANSCRICAO} ({os.path.getsize(TRANSCRICAO) // 1024} KB)")


if __name__ == "__main__":
    main()
