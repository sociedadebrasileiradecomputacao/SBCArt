#!/usr/bin/env python3
"""
Checagens de acessibilidade de um PDF gerado pelos templates SBCArt.

Uso:
    tools/a11y.py caminho/para/arquivo.pdf            # relatório legível
    tools/a11y.py caminho/para/arquivo.pdf --tsv      # uma linha por checagem
    tools/a11y.py caminho/para/arquivo.pdf --resumo   # "aprovadas/total"

O que isto é e o que não é
--------------------------
São verificações AUTOMÁTICAS, e acessibilidade não se verifica só por
automação. Um PDF pode passar em tudo aqui e ainda ser ruim de ler com leitor
de tela — ordem de leitura confusa, texto alternativo presente mas inútil,
tabela marcada sem cabeçalho semântico. O que estas checagens fazem bem é o
contrário: quando FALHAM, há um problema real e objetivo. Trate-as como piso,
não como teto, e não use "10/10" como prova de conformidade PDF/UA.
"""

import os
import re
import shutil
import subprocess
import sys
import zlib


def _poppler(cmd, pdf):
    """Roda um utilitário do poppler; devolve '' se ele não existir."""
    if not shutil.which(cmd):
        return ""
    try:
        return subprocess.run(
            [cmd, pdf], capture_output=True, text=True, timeout=120, errors="ignore"
        ).stdout
    except (subprocess.SubprocessError, OSError):
        return ""


def _corpo(pdf):
    """
    Devolve os bytes do PDF mais o conteúdo dos streams descomprimidos.
    """
    dados = open(pdf, "rb").read()
    partes = [dados]
    for m in re.finditer(rb"stream\r?\n", dados):
        ini = m.end()
        fim = dados.find(b"endstream", ini)
        if fim == -1:
            continue
        try:
            partes.append(zlib.decompress(dados[ini:fim]))
        except zlib.error:
            pass
    return dados, b"".join(partes)


def checar(pdf):
    """Devolve (lista de checagens, dicionário de informações)."""
    dados, corpo = _corpo(pdf)
    info_txt = _poppler("pdfinfo", pdf)
    fontes_txt = _poppler("pdffonts", pdf)

    info = {}
    for linha in info_txt.splitlines():
        if ":" in linha:
            k, _, v = linha.partition(":")
            info[k.strip()] = v.strip()

    tem = lambda marcador: marcador in corpo

    # Fallbacks puros em Python quando poppler não está no PATH
    if not info.get("Title"):
        m_xmp = re.search(rb'<dc:title>.*?<rdf:li[^>]*>(.*?)</rdf:li>', corpo, re.S)
        if m_xmp:
            info["Title"] = m_xmp.group(1).decode("utf-8", "ignore").strip()
        else:
            m_t = re.search(rb'/Title\s*(\([^\)]+\)|<[^>]+>)', corpo)
            if m_t:
                raw = m_t.group(1)
                if raw.startswith(b'(') and raw.endswith(b')'):
                    raw = raw[1:-1]
                if b'\xfe\xff' in raw or b'\\376\\377' in raw:
                    clean_str = re.sub(rb'\\([0-7]{1,3})', lambda m: bytes([int(m.group(1), 8)]), raw)
                    if clean_str.startswith(b'\xfe\xff'):
                        clean_str = clean_str[2:]
                    try:
                        info["Title"] = clean_str.decode("utf-16-be", "ignore").strip()
                    except Exception:
                        info["Title"] = clean_str.decode("latin-1", "ignore").strip()
                else:
                    info["Title"] = raw.decode("latin-1", "ignore").strip()

    if not info.get("Encrypted"):
        info["Encrypted"] = "no" if not tem(b"/Encrypt") else "yes"

    # --- fontes: sem ToUnicode, o texto não é copiável nem legível por leitor
    linhas_fonte = [
        l for l in fontes_txt.splitlines()[2:] if l.strip() and not l.startswith("---")
    ]
    total_fontes = len(linhas_fonte)
    com_unicode = sum(1 for l in linhas_fonte if re.search(r"\byes\s+\d+\s+\d+\s*$", l))
    nao_embutidas = sum(1 for l in linhas_fonte if re.search(r"\sno\s+(yes|no)\s+(yes|no)\s+\d+", l))

    if total_fontes == 0:
        fontes_obj = re.findall(rb'/Type\s*/Font\b', corpo)
        tounicode_obj = len(re.findall(rb'/ToUnicode\b', corpo))
        if fontes_obj:
            total_fontes = len(fontes_obj)
            com_unicode = tounicode_obj
            nao_embutidas = 0

    # --- texto extraível
    texto = ""
    if shutil.which("pdftotext"):
        try:
            texto = subprocess.run(
                ["pdftotext", pdf, "-"], capture_output=True, text=True,
                timeout=120, errors="ignore",
            ).stdout
        except (subprocess.SubprocessError, OSError):
            texto = ""
    chars = len(re.sub(r"\s+", "", texto))
    if chars == 0:
        tj_matches = re.findall(rb'\((.*?)\)\s*Tj', corpo) + re.findall(rb'\[(.*?)\]\s*TJ', corpo)
        chars = sum(len(x) for x in tj_matches)

    imagens = len(re.findall(rb"/Subtype\s*/Image", corpo))
    alts = (len(re.findall(rb"/Alt\s*[(<]", corpo))
            + len(re.findall(rb"/TU\s*[(<]", corpo)))
    actual = len(re.findall(rb"/ActualText\s*[(<]", corpo))

    marcado = info.get("Tagged", "").lower() == "yes" or tem(b"/MarkInfo")
    idioma = re.search(rb"/Lang\s*[(<]([^)>]{2,})", corpo)
    pdfua = bool(re.search(rb"pdfuaid:part\s*[=>]", corpo)) or bool(
        re.search(rb"/pdfuaid:part", corpo)
    )

    checagens = [
        ("PDF marcado (tagged)", marcado,
         info.get("Tagged", "sim" if marcado else "não"),
         "sem marcação não há estrutura semântica; é o alicerce do PDF/UA"),

        ("Árvore de estrutura", tem(b"/StructTreeRoot"),
         "presente" if tem(b"/StructTreeRoot") else "ausente",
         "define a ordem de leitura e a hierarquia de títulos"),

        ("Idioma do documento", bool(idioma),
         idioma.group(1).decode("latin-1", "replace") if idioma else "ausente",
         "leitor de tela precisa saber o idioma para pronunciar corretamente"),

        ("Título nos metadados", bool(info.get("Title")),
         (info.get("Title", "")[:40] + "…") if len(info.get("Title", "")) > 40
         else info.get("Title", "ausente"),
         "é como o documento se anuncia; sem ele o leitor lê o nome do arquivo"),

        ("Exibir título, não arquivo", tem(b"/DisplayDocTitle"),
         "sim" if tem(b"/DisplayDocTitle") else "não",
         "faz o visualizador mostrar o título em vez de nome-do-arquivo.pdf"),

        ("Fontes com ToUnicode", total_fontes > 0 and com_unicode == total_fontes,
         f"{com_unicode}/{total_fontes}" if total_fontes else "sem fontes",
         "sem ToUnicode o texto não é copiável nem legível por leitor de tela"),

        ("Fontes embutidas", total_fontes > 0 and nao_embutidas == 0,
         f"{total_fontes - nao_embutidas}/{total_fontes}" if total_fontes else "-",
         "fonte ausente vira substituição, e a substituição erra caracteres"),

        ("Texto alternativo", imagens == 0 or (alts + actual) > 0,
         f"{alts + actual} para {imagens} imagem(ns)",
         "figura sem alt é invisível para quem usa leitor de tela"),

        ("Texto extraível", chars > 500,
         f"{chars} caracteres",
         "PDF que não devolve texto é ilegível por qualquer tecnologia assistiva"),

        ("Não encriptado", info.get("Encrypted", "no").lower().startswith("no"),
         info.get("Encrypted", "no"),
         "encriptação pode bloquear a extração de texto por leitor de tela"),

        ("Identificador PDF/UA", pdfua,
         "presente" if pdfua else "ausente",
         "declara conformidade; sua ausência não impede acessibilidade real"),
    ]
    return checagens, info


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if not args:
        print(__doc__.strip())
        return 2
    pdf = args[0]
    if not os.path.exists(pdf):
        print(f"erro: não encontrei {pdf}", file=sys.stderr)
        return 1

    checagens, info = checar(pdf)
    aprovadas = sum(1 for _, ok, _, _ in checagens if ok)
    total = len(checagens)

    if "--resumo" in flags:
        print(f"{aprovadas}/{total}")
        return 0

    if "--tsv" in flags:
        for rotulo, ok, det, _ in checagens:
            print(f"{rotulo}\t{'ok' if ok else 'falha'}\t{det}")
        return 0

    print(f"Acessibilidade: {os.path.basename(pdf)}   ({aprovadas}/{total})\n")
    for rotulo, ok, det, por_que in checagens:
        status = "ok   " if ok else "FALHA"
        print(f"  {status}  {rotulo:<28} {det}")
        if not ok and por_que:
            print(f"                                    ↳ {por_que}")
    print("\n  Estas checagens são um piso automático, não prova de conformidade")
    print("  PDF/UA. Para validação formal, use o veraPDF (https://verapdf.org).\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
