# -*- coding: utf-8 -*-
"""Gera a narração das 68 telas do NR-17 com voz neural pt-BR (edge-tts).

Voz pt-BR-FranciscaNeural, ritmo -6%, pitch +0Hz, saída em audio/<tela>.mp3.

A narração é sintetizada TRECHO A TRECHO, quebrada na pontuação, e os trechos
são unidos com silêncios de tamanhos diferentes, imitando a leitura do
português: vírgula = respiro curto (0,22 s), dois pontos e ponto e vírgula =
pausa intermediária (0,45 s), ponto/interrogação/exclamação = pausa normal
(0,55 s). O travessão é tratado como pausa intermediária. Cortar também nas
vírgulas resolve a voz que atropelava orações longas e emendava
"primeirodegrau"/"segundodegrau".

    python gerar-voz-local.py                  gera as telas que ainda não têm áudio
    python gerar-voz-local.py --forcar         regera tudo
    python gerar-voz-local.py --somente 2.1,2.3  só essas telas
    python gerar-voz-local.py --voz pt-BR-ThalitaMultilingualNeural --rate -6%
    python gerar-voz-local.py --listar         mostra as vozes pt-BR disponíveis
"""
import asyncio
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import edge_tts
import imageio_ffmpeg

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

RAIZ = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.path.join(RAIZ, "audio")
VOZ_PADRAO = "pt-BR-FranciscaNeural"
RATE_PADRAO = "-6%"   # mais calmo que o padrão: a frase longa não atropela
PITCH_PADRAO = "+0Hz"
PULAR = set()         # no NR-17 nenhuma tela tem vídeo próprio

PAUSA_VIRGULA = 0.30  # respiro curto na vírgula
PAUSA_MEIO = 0.45     # dois pontos, ponto e vírgula e travessão
PAUSA_FRASE = 0.55    # pausa normal do português (ponto, interrogação, exclamação)
FIM_FRASE = ".!?"
MEIO_FRASE = ";:"

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

UNI = ["zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove",
       "dez", "onze", "doze", "treze", "quatorze", "quinze", "dezesseis", "dezessete",
       "dezoito", "dezenove"]
DEZ = ["", "", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa"]


def por_extenso(n):
    if n < 20:
        return UNI[n]
    return DEZ[n // 10] + (" e " + UNI[n % 10] if n % 10 else "")


LEX = [
    # norma: "NR-17" → "ene erre dezessete"
    (r"\bNR-0*(\d+)\b", lambda m: "ene erre " + por_extenso(int(m.group(1)))),
    (r"\bAEP\b", "a e pê"),
    (r"\bAET\b", "a e tê"),
    (r"\bGRO\b", "gê erre ô"),
    (r"\bPGR\b", "pê gê erre"),
    (r"\bPCMSO\b", "pê cê ême ésse ô"),
    (r"\bEPI\b", "ê pê i"),
    (r"\bEPCs?\b", "ê pê cê"),
    (r"\bSESMT\b", "sésmite"),
    (r"\bCIPA\b", "cipa"),
    (r"\bSIPAT\b", "sipáti"),
    (r"\bCAPS\b", "cáps"),
    (r"\bCVV\b", "cê vê vê"),
    (r"\bUBS\b", "u bê ésse"),
    (r"\bSUS\b", "sús"),
    (r"\bRH\b", "erre agá"),
    (r"\bASO\b", "á ésse ô"),
    (r"\bLTCAT\b", "éle tê cê a tê"),
    (r"\bPPP\b", "pê pê pê"),
    (r"\bLER\b", "ler"),
    (r"\bDORT\b", "dórti"),
    # estrangeirismos e palavras de pronúncia aberta
    (r"\b[Cc]hecklists?\b", lambda m: "cheque liste" + ("s" if m.group(0).lower().endswith("s") else "")),
    # "meta" com E fechado soa "mêta"; aqui forçamos o E aberto (méta)
    (r"\bmetas?\b", lambda m: "méta" + ("s" if m.group(0).lower().endswith("s") else "")),
    (r"\bCO₂", "gás carbônico"),
    (r"\bdB\b", "decibéis"),
    (r"\b(\d+)\s*%", r"\1 por cento"),
    (r"\b(\d+)\s*h\b", lambda m: por_extenso(int(m.group(1))) + (" hora" if m.group(1) == "1" else " horas")),
    (r"\b(\d+)\s*min\b", lambda m: por_extenso(int(m.group(1))) + " minutos"),
    (r"\b(\d+)\s*m³\b", r"\1 metros cúbicos"),
    (r"\b(\d+)\s*°C\b", r"\1 graus"),
    (r"\b(\d+)\s*kg\b", r"\1 quilos"),
    (r"\b(\d+)\s*m/s\b", r"\1 metros por segundo"),
    (r"\b(\d)\s*,\s*(\d)", r"\1 vírgula \2"),
    (r"\b(\d)\s*\.\s*(\d)\b", lambda m: por_extenso(int(m.group(1))) + " ponto " + por_extenso(int(m.group(2)))),
]

# ajustes de superfície: travessão e espaços (a pontuação que vira pausa é
# tratada em partes(), porque ali a frase é sintetizada separada)
PAUSAS = [
    (r"\s*—\s*", " — "),
    (r"\s{2,}", " "),
]


def spoken(texto):
    for padrao, troca in LEX:
        texto = re.sub(padrao, troca, texto)
    for padrao, troca in PAUSAS:
        texto = re.sub(padrao, troca, texto)
    return texto.strip()


def partes(texto):
    """Divide a narração nos trechos que ficam entre pausas.

    Devolve pares (trecho, pausa_depois). A pontuação fica no fim do trecho,
    porque é ela que dá à voz a entonação certa; o silêncio é inserido depois.
    """
    t = spoken(texto)
    t = re.sub(r"\s*—\s*,?\s*", "; ", t)     # travessão = pausa intermediária
    t = re.sub(r"\s+", " ", t).strip()
    trechos = [c.strip() for c in re.split(r"(?<=[,;:.!?])\s+", t)
               # só pontuação ("—," vira ",") não gera áudio e quebra a tela
               if c.strip() and re.search(r"[0-9A-Za-z\u00c0-\u024f]", c)]
    saida = []
    for c in trechos:
        fim = c[-1]
        if fim in FIM_FRASE:
            pausa = PAUSA_FRASE
        elif fim in MEIO_FRASE:
            pausa = PAUSA_MEIO
        elif fim == ",":
            pausa = PAUSA_VIRGULA
        else:
            pausa = PAUSA_VIRGULA
        saida.append((c, pausa))
    return saida


def ler_telas():
    html = open(os.path.join(RAIZ, "curso.html"), encoding="utf-8").read()
    i = html.index("const DATA = ") + len("const DATA = ")
    prof, dentro, esc, fim = 0, False, False, -1
    for j in range(i, len(html)):
        c = html[j]
        if dentro:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                dentro = False
            continue
        if c == '"':
            dentro = True
        elif c == "{":
            prof += 1
        elif c == "}":
            prof -= 1
            if prof == 0:
                fim = j + 1
                break
    data = json.loads(html[i:fim])
    return [t for m in data["modules"] for t in m["telas"]]


async def listar():
    for v in await edge_tts.list_voices():
        if v["Locale"].startswith("pt-BR"):
            print(v["ShortName"], "·", v["Gender"])


async def sintetiza(texto, voz, destino, rate, pitch):
    for tentativa in range(4):
        try:
            await edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch).save(destino)
            if os.path.getsize(destino) > 300:
                return
            raise RuntimeError("arquivo vazio")
        except Exception as e:
            if tentativa == 3:
                raise
            print(f"  ({e}) tentando de novo…")
            await asyncio.sleep(3 * (tentativa + 1))


def limpa_silencio(arquivo):
    """O edge-tts devolve ~1,1 s de silêncio em cada requisição; aqui sobra só o áudio."""
    tmp = arquivo + ".limpo.mp3"
    subprocess.run(
        [FFMPEG, "-y", "-i", arquivo, "-af",
         "silenceremove=start_periods=1:start_duration=0:start_threshold=-45dB,"
         "areverse,silenceremove=start_periods=1:start_duration=0:start_threshold=-45dB,areverse",
         "-c:a", "libmp3lame", "-b:a", "48k", "-ar", "24000", tmp],
        check=True, capture_output=True,
    )
    os.replace(tmp, arquivo)


def gera_silencio(segundos, destino):
    subprocess.run(
        [FFMPEG, "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
         "-t", f"{segundos:.2f}", "-c:a", "libmp3lame", "-b:a", "48k", destino],
        check=True, capture_output=True,
    )


SILENCIOS = {}


def silencio(segundos, tmp_base):
    """Um mp3 de silêncio por duração, reaproveitado em todas as telas."""
    chave = round(segundos, 2)
    if chave not in SILENCIOS:
        arq = os.path.join(tmp_base, f"silencio-{chave:.2f}.mp3")
        gera_silencio(chave, arq)
        SILENCIOS[chave] = arq
    return SILENCIOS[chave]


def concatena(arquivos, destino, tmp):
    lista = os.path.join(tmp, "lista.txt")
    with open(lista, "w", encoding="utf-8") as f:
        for a in arquivos:
            f.write("file '" + a.replace("\\", "/").replace("'", "'\\''") + "'\n")
    copia = subprocess.run(
        [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", destino],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if copia.returncode != 0 or not os.path.exists(destino) or os.path.getsize(destino) < 2000:
        subprocess.run(
            [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", lista,
             "-c:a", "libmp3lame", "-b:a", "48k", "-ar", "24000", destino],
            check=True, capture_output=True,
        )


async def sintetiza_tela(narracao, voz, destino, rate, pitch, tmp_base):
    trechos = partes(narracao)
    if not trechos:
        raise RuntimeError("narração vazia")
    tmp = tempfile.mkdtemp(prefix="voz-nr17-")
    try:
        arquivos = []
        for i, (trecho, pausa) in enumerate(trechos):
            arq = os.path.join(tmp, f"{i:04d}.mp3")
            await sintetiza(trecho, voz, arq, rate, pitch)
            limpa_silencio(arq)
            arquivos.append(arq)
            if i < len(trechos) - 1:
                arquivos.append(silencio(pausa, tmp_base))
        concatena(arquivos, destino, tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def arg(args, nome, padrao):
    return args[args.index(nome) + 1] if nome in args else padrao


async def main():
    args = sys.argv[1:]
    if "--listar" in args:
        return await listar()
    voz = arg(args, "--voz", VOZ_PADRAO)
    rate = arg(args, "--rate", RATE_PADRAO)
    pitch = arg(args, "--pitch", PITCH_PADRAO)
    forcar = "--forcar" in args
    somente = {s.strip() for s in arg(args, "--somente", "").split(",") if s.strip()}
    os.makedirs(AUDIO, exist_ok=True)

    telas = [t for t in ler_telas() if t["n"] not in PULAR]
    if somente:
        telas = [t for t in telas if t["n"] in somente]
    fila = [t for t in telas if forcar or not os.path.exists(os.path.join(AUDIO, t["n"] + ".mp3"))]
    paralelo = max(1, int(arg(args, "--paralelo", "1")))
    print(f"{len(telas)} telas · {len(fila)} a gerar · voz {voz} · ritmo {rate} · "
          f"pausas {PAUSA_VIRGULA}/{PAUSA_MEIO}/{PAUSA_FRASE}s · {paralelo} em paralelo", flush=True)
    falhas = []
    sem = asyncio.Semaphore(paralelo)
    tmp_base = tempfile.mkdtemp(prefix="voz-nr17-silencio-")

    async def tela(i, t):
        destino = os.path.join(AUDIO, t["n"] + ".mp3")
        async with sem:
            try:
                await sintetiza_tela(t["narracao"], voz, destino, rate, pitch, tmp_base)
            except Exception as e:
                falhas.append((t["n"], str(e)))
                print(f"[{i}/{len(fila)}] {t['n']} FALHOU: {e}", flush=True)
                return
        print(f"[{i}/{len(fila)}] {t['n']} ok ({os.path.getsize(destino)//1024} KB)", flush=True)

    await asyncio.gather(*(tela(i, t) for i, t in enumerate(fila, 1)))
    shutil.rmtree(tmp_base, ignore_errors=True)
    print("fim. Arquivos em audio/", flush=True)
    if falhas:
        print("falhas:", ", ".join(n for n, _ in falhas), flush=True)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
