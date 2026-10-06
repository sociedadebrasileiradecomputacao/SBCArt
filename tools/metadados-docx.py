#!/usr/bin/env python3
"""
Põe no PDF exportado do Word os metadados que o Word joga fora.

    tools/metadados-docx.py artigo.docx artigo.pdf
    tools/metadados-docx.py artigo.docx artigo.pdf -o saida.pdf
    tools/metadados-docx.py artigo.docx artigo.pdf --extra dados.json

O PROBLEMA
----------
O Word para Mac exporta PDF pelo Quartz, que descarta propriedades
do documento (nem o título sobrevive). Esta ferramenta fecha essa
diferença: lê o .docx, extrai os campos estruturados e grava no PDF
em total conformidade com o JEMS3 e a SBC OpenLib (SOL).

DE ONDE VÊM OS DADOS
--------------------
Dos ESTILOS NOMEADOS do .docx — SBCTitulo, SBCAutores, SBCResumo e companhia.
Suporta tanto o formato linear acessível (recomendado para acessibilidade):
    Nome do Autor [Instituição | email@dominio.br]
quanto o formato clássico com sobrescritos vinculados a SBCInstituicoes.
"""
import argparse, json, os, re, sys, zipfile

VERSAO_TEMPLATE = "1.0"


def texto_dos_paragrafos(doc_xml, estilo):
    """Texto de cada parágrafo que usa o estilo, na ordem do documento."""
    saida = []
    for m in re.finditer(r"<w:p>(?:(?!</w:p>).)*?<w:pStyle w:val=\"" + estilo
                         + r"\"/>.*?</w:p>", doc_xml, re.S):
        t = "".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", m.group(0), re.S))
        t = (t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"))
        if t.strip():
            saida.append(re.sub(r"\s+", " ", t).strip())
    return saida


def sem_rotulo(texto, rotulos):
    """Tira o rótulo do começo do bloco ("Resumo.", "Keywords:"...)."""
    for r in rotulos:
        if texto.startswith(r):
            return texto[len(r):].strip()
    return texto


def separa_autores_linear(paragrafos):
    """Extrai autores no formato em linha acessível:
    Nome – Instituição – email – [iD: ORCID]
    ou
    Nome (ORCID: ...) [Instituição | email | ORCID: ...]"""
    autores = []
    for p in paragrafos:
        p = p.strip()
        if not p:
            continue
        orcid = ""
        m_orcid = re.search(r"[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]", p)
        if m_orcid:
            orcid = m_orcid.group(0)

        # Se usa o formato em linha: Nome – Instituição – email – [iD: ORCID]
        if "–" in p or " - " in p:
            p_limpo = re.sub(r"\[(?:iD|ORCID):\s*[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]\]", "", p).strip()
            p_limpo = re.sub(r"\((?:iD|ORCID):\s*[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]\)", "", p_limpo).strip()
            partes = [pt.strip() for pt in re.split(r"\s*[–-]\s*", p_limpo) if pt.strip()]
            nome = partes[0] if len(partes) > 0 else ""
            inst = partes[1] if len(partes) > 1 else ""
            email = partes[2] if len(partes) > 2 else ""
            autores.append((nome, inst, email, orcid))
            continue

        # Limpa eventuais marcadores [iD: ...] ou (ORCID: ...) para isolar o bloco de filiação
        p_limpo = re.sub(r"\[(?:iD|ORCID):\s*[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]\]", "", p).strip()
        p_limpo = re.sub(r"\((?:iD|ORCID):\s*[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]\)", "", p_limpo).strip()

        m = re.match(r"^(.*?)\s*\[(.*?)\]$", p_limpo)
        if m:
            nome = m.group(1).strip()
            partes = [pt.strip() for pt in m.group(2).split("|")]
            inst = partes[0] if len(partes) > 0 else ""
            email = partes[1] if len(partes) > 1 else ""
            for pt in partes[2:]:
                if "orcid" in pt.lower():
                    m_o = re.search(r"[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]", pt)
                    if m_o:
                        orcid = m_o.group(0)
            autores.append((nome, inst, email, orcid))
        else:
            autores.append((p_limpo, "", "", orcid))
    return autores


def separa_autores_tradicional(bloco):
    """Quebra "Fulano1,2, Beltrano3 e Sicrano4" em nomes e índices de filiação."""
    bloco = re.sub(r"\[(?:iD|ORCID):\s*[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]\]", "", bloco)
    bloco = re.sub(r"\((?:iD|ORCID):\s*[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]\)", "", bloco)
    bloco = re.split(r"\s+\be\b\s+|\s+\band\b\s+|\s+\by\b\s+", bloco)
    partes = []
    for p in bloco:
        partes.extend(x for x in p.split(",") if x.strip())
    autores = []
    for p in partes:
        p = p.strip()
        m = re.match(r"^(.*?)(\d[\d,\s]*)$", p)
        if autores and re.fullmatch(r"\d+", p):
            nome, afil = autores[-1]
            autores[-1] = (nome, (afil + "," + p) if afil else p)
        elif m and m.group(1).strip():
            autores.append((m.group(1).strip(), m.group(2).replace(" ", "")))
        elif p and not re.fullmatch(r"[\d,\s]+", p):
            autores.append((p, ""))
    return autores


def separa_nome(nome):
    """(primeiro, meio, último)"""
    toks = nome.split()
    if not toks:
        return "", "", ""
    if len(toks) == 1:
        return toks[0], "", ""
    return toks[0], " ".join(toks[1:-1]), toks[-1]


def extrai(caminho_docx):
    z = zipfile.ZipFile(caminho_docx)
    doc = z.read("word/document.xml").decode("utf-8")

    titulo    = (texto_dos_paragrafos(doc, "SBCTitulo") or [""])[0]
    traduzido = (texto_dos_paragrafos(doc, "SBCTituloTraduzido") or [""])[0]
    resumos   = texto_dos_paragrafos(doc, "SBCResumo")
    chaves    = texto_dos_paragrafos(doc, "SBCPalavrasChave")
    p_autores = texto_dos_paragrafos(doc, "SBCAutorLinha") or texto_dos_paragrafos(doc, "SBCAutores")

    # Verifica se os autores estão no formato linear/por linha ou tradicional
    eh_linear = any(("|" in p or "–" in p or " - " in p) for p in p_autores)
    emails = []

    orcids = []
    if eh_linear:
        autores_det = separa_autores_linear(p_autores)
        nomes = [n for n, _, _, _ in autores_det]
        afiliacoes = [inst for _, inst, _, _ in autores_det]
        emails = [em for _, _, em, _ in autores_det if em]
        orcids = [orc for _, _, _, orc in autores_det if orc]
    else:
        autores_raw = separa_autores_tradicional((p_autores or [""])[0])
        nomes = [n for n, _ in autores_raw]
        insts_txt = (texto_dos_paragrafos(doc, "SBCInstituicoes") or [""])[0]
        insts = {}
        for num, nome in re.findall(r"(\d+)\s*([^,]+)", insts_txt):
            insts[num] = nome.strip()
        afiliacoes = [", ".join(insts.get(i, "") for i in a.split(",") if i) for _, a in autores_raw]
        orcids = re.findall(r"([0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X])", (p_autores or [""])[0])
        emails_txt = (texto_dos_paragrafos(doc, "SBCEmail") or [""])[0]
        if emails_txt:
            emails = [em.strip() for em in emails_txt.split(",") if em.strip()]

    def por_rotulo(blocos, rotulos_pt, rotulos_en, rotulos_es):
        pt = en = es = ""
        for b in blocos:
            if any(b.startswith(r) for r in rotulos_es):
                es = sem_rotulo(b, rotulos_es)
            elif any(b.startswith(r) for r in rotulos_en):
                en = sem_rotulo(b, rotulos_en)
            elif any(b.startswith(r) for r in rotulos_pt):
                pt = sem_rotulo(b, rotulos_pt)
        return pt, en, es

    resumo_pt, abstract_en, resumen_es = por_rotulo(resumos, ["Resumo."], ["Abstract."], ["Resumen."])
    pchave_pt, keywords_en, palabras_es = por_rotulo(chaves, ["Palavras-chave:"], ["Keywords:"], ["Palabras clave:"])

    if resumen_es:
        lang = "es"
        orig_resumo = resumen_es
        orig_pchave = palabras_es
    elif not resumo_pt and abstract_en:
        lang = "en"
        orig_resumo = abstract_en
        orig_pchave = keywords_en
    else:
        lang = "pt"
        orig_resumo = resumo_pt
        orig_pchave = pchave_pt

    campos = {
        "templateVersion": VERSAO_TEMPLATE,
        "language": lang,
        "titleOrig": titulo,
        "titleEn": traduzido if lang != "en" else titulo,
        "abstractOrig": orig_resumo,
        "abstractEn": abstract_en,
        "keywordsOrig": orig_pchave,
        "keywordsEn": keywords_en,
        "authorListFirstName":  ";".join(separa_nome(n)[0] for n in nomes),
        "authorListMiddleName": ";".join(separa_nome(n)[1] for n in nomes),
        "authorListLastName":   ";".join(separa_nome(n)[2] for n in nomes),
        "authorAffiliation":    ";".join(afiliacoes),
    }

    if emails:
        campos["authorEmail"] = ";".join(emails)
    if orcids:
        campos["orcid"] = ";".join(orcids)

    return campos, nomes


def injeta(pdf_entrada, pdf_saida, campos, autores):
    """Grava os campos no PDF."""
    try:
        from pypdf import PdfReader, PdfWriter
        from pypdf.generic import NameObject, TextStringObject, BooleanObject
    except ImportError:
        print("Aviso: módulo 'pypdf' não encontrado. Execute 'pip install pypdf' para injetar metadados.", file=sys.stderr)
        return

    leitor = PdfReader(pdf_entrada)
    escritor = PdfWriter()
    for pagina in leitor.pages:
        escritor.add_page(pagina)

    info = {"/" + k: v for k, v in campos.items() if v}
    info["/Title"] = campos["titleOrig"]
    info["/Author"] = ", ".join(autores)
    info["/Subject"] = campos["abstractOrig"] or campos.get("abstractEn", "")
    info["/Keywords"] = campos["keywordsOrig"] or campos.get("keywordsEn", "")
    info["/Creator"] = f"Modelo .docx da SBC {VERSAO_TEMPLATE}"
    escritor.add_metadata(info)

    lang_code = "pt-BR" if campos["language"] == "pt" else ("es-ES" if campos["language"] == "es" else "en-US")
    escritor._root_object.update({
        NameObject("/Lang"): TextStringObject(lang_code),
    })

    prefs = escritor._root_object.setdefault(NameObject("/ViewerPreferences"), {})
    prefs.update({NameObject("/DisplayDocTitle"): BooleanObject(True)})

    with open(pdf_saida, "wb") as f:
        escritor.write(f)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("docx", help="Arquivo .docx de entrada")
    parser.add_argument("pdf", help="PDF exportado do Word")
    parser.add_argument("-o", "--saida", help="PDF de saída (padrão: sobrescreve a entrada)")
    parser.add_argument("--extra", help="JSON com campos extras (idjems, authorEmail, authorCountry)")
    args = parser.parse_args()

    campos, autores = extrai(args.docx)
    if args.extra:
        with open(args.extra, "r", encoding="utf-8") as f:
            campos.update(json.load(f))

    destino = args.saida or args.pdf
    injeta(args.pdf, destino, campos, autores)
    print(f"Metadados gravados com sucesso em {destino} (templateVersion {VERSAO_TEMPLATE})")


if __name__ == "__main__":
    main()
