#!/usr/bin/env python3
# Gera curso.html do NR-17 a partir de roteiro.md e rodada.json.
# Base: curso-nr-01/build.py, com duas diferencas:
#   1) FILES = roteiro.md (um arquivo unico)
#   2) a secao "# ABERTURA" (telas 0.x) entra como inicio do modulo 1, porque o
#      template exige prova para liberar o modulo seguinte.
import json
import re
import pathlib

HERE = pathlib.Path(__file__).parent
FILES = ["roteiro.md"]


def clean_caption(s):
    s = s.strip()
    s = re.sub(r'\s*\([^()]*(?:entra após|sai antes)[^()]*\)\.?$', '', s).strip()
    if len(s) > 1 and s[0] == '"' and s[-1] == '"':
        s = s[1:-1].strip()
    return s


def one(pattern, text, flags=0):
    m = re.search(pattern, text, flags)
    return m.group(1).strip() if m else ""


def parse_quiz(part):
    m = re.search(r"\n### (?:Quiz do Módulo \d+|Avaliação final)[^\n]*\n", part)
    if not m:
        return []
    sec = part[m.end():]
    sec = re.split(r"\n---\n\n## ", sec)[0]
    items = []
    chunks = re.split(r"\n\*\*(\d+)\.\s+", sec)
    for i in range(1, len(chunks), 2):
        body = chunks[i + 1]
        head = body.split("**")[0].strip()
        rest = body.split("**", 1)[1] if "**" in body else ""
        if "**Correta:**" in rest:
            opts_part, corr_part = rest.split("**Correta:**", 1)
        else:
            continue
        corr = re.search(r"([a-e])", corr_part)
        fb = re.search(r'\*Feedback:\*\s*"(.*?)"', corr_part, re.S) or re.search(
            r"\*Feedback:\*\s*(.+)", corr_part
        )
        raw_opts = re.sub(r"\s*\n\s*", " ", opts_part).strip()
        opts = [re.sub(r"^[a-e]\)\s*", "", o).strip() for o in re.split(r"\s·\s", raw_opts)]
        opts = [o for o in opts if o]
        if not opts or not corr:
            continue
        items.append(
            {
                "q": head,
                "opts": opts,
                "correct": ord(corr.group(1)) - ord("a"),
                "feedback": re.sub(r"\s+", " ", fb.group(1)).strip() if fb else "",
            }
        )
    return items


def parse_cena(txt):
    """Lê a linha "**Cena:** aproxima · texto em 0:26".

    Devolve {"mov": ..., "textoEm": segundos} ou None quando a tela não declara
    cena: sem declaração, o player mantém o comportamento antigo.
    """
    if not txt:
        return None
    mov = re.search(r"\b(aproxima|afasta|direita|esquerda)\b", txt, re.I)
    quando = re.search(r"(\d+):(\d\d)", txt)
    if not mov and not quando:
        return None
    return {
        "mov": mov.group(1).lower() if mov else "",
        "textoEm": int(quando.group(1)) * 60 + int(quando.group(2)) if quando else None,
    }


def parse_telas(part):
    telas = []
    for tb in re.split(r"\n## Tela ", part)[1:]:
        first = tb.split("\n", 1)[0].strip()
        tm = re.match(r"(\d+\.\d+)\s*—\s*(.+?)\s*·\s*(\d+):(\d\d)$", first)
        if not tm:
            continue
        telas.append(
            {
                "n": tm.group(1),
                "title": tm.group(2).strip(),
                "dur": int(tm.group(3)) * 60 + int(tm.group(4)),
                "narracao": clean_caption(
                    re.sub(
                        r"\s*\n\s*",
                        " ",
                        one(r"\*\*Narração \(voz\):\*\*\n(.*?)\n\n", tb, re.S),
                    )
                ),
                "imagem": one(r"\*\*Imagem(?: \(IA\))?:\*\*\s*(.+)", tb),
                "animacao": one(r"\*\*Animação:\*\*\s*(.+)", tb),
                "cena": parse_cena(one(r"\*\*Cena[^:]*:\*\*\s*(.+)", tb)),
                "texto": clean_caption(one(r"\*\*Texto na tela[^:]*:\*\*\s*(.+)", tb)),
                "acessibilidade": one(r"\*\*Acessibilidade:\*\*\s*(.+)", tb),
            }
        )
    return telas


def main():
    modules = []
    abertura = []
    for fn in FILES:
        txt = (HERE / fn).read_text(encoding="utf-8")

        ma = re.search(r"\n# ABERTURA\s*—\s*(.+?)\n(.*?)(?=\n# MÓDULO )", txt, re.S)
        if ma:
            abertura = parse_telas(ma.group(2))

        for part in re.split(r"\n# MÓDULO ", txt)[1:]:
            head = part.split("\n", 1)[0].strip()
            m = re.match(r"(\d+)\s*—\s*(.+)", head)
            if not m:
                continue
            num, title = int(m.group(1)), m.group(2).strip()
            modules.append(
                {
                    "num": num,
                    "title": title,
                    "base": one(r"\*\*Base:\*\*\s*(.+)", part),
                    "objetivo": one(r"\*\*Objetivo:\*\*\s*(.+)", part),
                    "telas": parse_telas(part),
                    "quiz": parse_quiz(part),
                }
            )

    modules.sort(key=lambda x: x["num"])
    if abertura:
        modules[0]["telas"] = abertura + modules[0]["telas"]

    # prova final: banco de 20 questões (3 por módulo, 2 no último); sorteio de 10
    banco_final = []
    n_mod = len(modules)
    base_q, sobra_q = divmod(20, n_mod)
    quantas = [base_q + (1 if i < sobra_q else 0) for i in range(n_mod)]
    for mod, q in zip(modules, quantas):
        banco_final.extend(mod["quiz"][:q])
    if len(banco_final) != 20:
        raise SystemExit(f"banco da prova final com {len(banco_final)} questões (esperado 20)")
    modules.append(
        {
            "num": len(modules) + 1,
            "title": "Avaliação final",
            f"base": f"Banco de 20 questões dos {len(modules)} módulos · sorteio de 10 por tentativa · 1 ponto por acerto · aprovação com 8 pontos de 10",
            "objetivo": "fechar o curso com dez questões sorteadas do banco de vinte; cada tentativa embaralha perguntas e alternativas.",
            "telas": [],
            "quiz": banco_final,
            "final": True,
        }
    )

    total = sum(t["dur"] for mod in modules for t in mod["telas"])
    data = {"modules": modules, "totalSeconds": total, "screens": sum(len(m["telas"]) for m in modules)}

    for mod in modules:
        if not mod.get("final"):
            assert mod["telas"], f"módulo {mod['num']} sem telas"
        assert mod["quiz"], f"módulo {mod['num']} sem quiz"
        for t in mod["telas"]:
            assert t["narracao"], f"tela {t['n']} sem narração"

    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

    rodada = json.loads((HERE / "rodada.json").read_text(encoding="utf-8"))
    for mod in modules:
        chave = str(mod["num"])
        banco = rodada.get(chave)
        if not banco:
            continue
        assert len(banco["perguntas"]) == 5, f"rodada do módulo {mod['num']} precisa de 5 questões"
        assert banco["reflexao"], f"módulo {mod['num']} sem pergunta de reflexão"
        for q in banco["perguntas"]:
            assert len(q["opts"]) == 4, f"questão da rodada {mod['num']} sem 4 alternativas: {q['q'][:40]}"
            assert 0 <= q["correct"] < 4, f"gabarito inválido na rodada {mod['num']}"
    rodada_js = json.dumps(rodada, ensure_ascii=False).replace("</", "<\\/")

    # mapa das ilustracoes: uma imagem por tela, nome = numero da tela.
    # o ?v=<mtime> troca a URL quando a imagem e refeita: sem isso o navegador
    # reaproveita o jpg antigo e a revisao mostra a cena que ja foi corrigida.
    def url_img(n):
        arq = HERE / "img" / f"{n}.jpg"
        if not arq.exists():
            return f"img/{n}.jpg"
        return f"img/{n}.jpg?v={int(arq.stat().st_mtime)}"

    mapa = {t["n"]: url_img(t["n"]) for mod in modules for t in mod["telas"]}
    mapa_js = json.dumps(mapa, ensure_ascii=False, indent=2)
    (HERE / "img-mapa.js").write_text("const IMG_TELAS = " + mapa_js + ";\n", encoding="utf-8")

    html = (HERE / "template.html").read_text(encoding="utf-8")
    html = (
        html.replace("__DATA__", payload)
        .replace("__RODADA__", rodada_js)
        .replace("__IMG_TELAS__", mapa_js)
    )
    (HERE / "curso.html").write_text(html, encoding="utf-8")
    print(
        f"ok: {len(modules)} módulos, {data['screens']} telas, "
        f"{total // 60}:{total % 60:02d} de narração, "
        f"{sum(len(m['quiz']) for m in modules if not m.get('final'))} questões de módulo "
        f"+ {len(banco_final)} no banco da prova final, "
        f"{sum(len(v['perguntas']) for v in rodada.values())} na Rodada de Ouro, "
        f"{len(mapa)} imagens mapeadas"
    )


if __name__ == "__main__":
    main()
