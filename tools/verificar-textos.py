#!/usr/bin/env python3
"""
Confere que os dois exemplos têm o MESMO texto.

O exemplo .docx é gerado a partir de conteudo.py, então não pode divergir. O
exemplo_latex.tex é escrito à mão de propósito — ele É o modelo que o autor
recebe e precisa ser legível —, e por isso pode divergir sem que ninguém
perceba. Este script compara o texto extraído dos DOIS PDFs, que é o que o
leitor de fato vê, e não os fontes.

A comparação é de CONJUNTO de palavras, não de sequência: os flutuantes do
LaTeX sobem para o topo da página e mudam a ordem de leitura, então comparar
sequência acusaria diferença em documentos de conteúdo idêntico. O que
interessa aqui é se algum texto falta ou sobra.

    ./verificar-textos.py

Sai com código 1 se houver diferença, para poder entrar numa verificação
automática depois.
"""
import re, subprocess, sys, unicodedata

# Um PAR por língua. Cada par é comparado consigo mesmo: o modelo em inglês
# não tem por que dizer o mesmo que o em português — o que ele precisa é dizer
# o mesmo que o SEU par no outro formato.
PARES = [("pt", ("LaTeX", "latex/exemplo_SBCArt.pdf"),
                ("Word",  "docx/SBCArt.pdf")),
         ("en", ("LaTeX", "latex/exemplo_SBCArt_en.pdf"),
                ("Word",  "docx/SBCArt_en.pdf"))]

# Ruído que não é conteúdo: cabeçalho corrente, linha de publicação e licença
# aparecem em toda página e não fazem parte do texto do artigo.
# O texto DENTRO da figura graph-functions é extraível no PDF do LaTeX, onde
# ela é vetorial, e não no do Word, onde virou bitmap porque o Word não aceita
# PDF como imagem. Não é divergência de conteúdo: é consequência do formato.
CONHECIDAS = {"linear", "quadratic", "logarithmic", "log"}

# Cabeçalho corrente, linha de publicação e licença aparecem em toda página e
# não são conteúdo do artigo. Os dois primeiros vêm de conteudo.py, para o
# filtro não envelhecer quando o exemplo mudar.
import conteudo as _C
# Os títulos correntes das DUAS línguas, e as duas versões da linha de
# licença: o modelo em inglês imprime "Licensed under the...", que o filtro
# antigo não conhecia, e a licença aparecia como diferença de conteúdo.
IGNORAR = re.compile("|".join(re.escape(t) for t in (
    _C.SHORTTITLE, _C.SHORTTITLE_EN, _C.SHORTAUTHOR,
    "Simpósio Brasileiro de Alguma",
    "Licenciado sob a Creative", "Licensed under the Creative")))

def palavras(pdf):
    txt = subprocess.run(["pdftotext", pdf, "-"], capture_output=True,
                         text=True).stdout
    txt = "\n".join(l for l in txt.split("\n") if not IGNORAR.search(l))
    txt = unicodedata.normalize("NFC", txt)

    # NOTAS DE RODAPÉ. O pdftotext emite a nota na altura em que ela aparece na
    # página, o que cai no meio do parágrafo — e no .docx isso calhou de ser no
    # meio de uma palavra hifenizada no fim da coluna. A extração deu
    #
    #     ...descrevemos os de1 <sol.sbc.org.br>\n\ntalhes da abertura...
    #
    # sem o hífen, que o pdftotext engoliu junto (o hífen ESTÁ no PDF: com
    # pdftotext -bbox a palavra "de-" aparece em x=275,3). O dígito colado em
    # "de1" é a assinatura desse caso: número de chamada grudado na palavra
    # anterior. Onde ele aparece, a nota sai e as duas metades se juntam; onde o
    # número vem solto (o LaTeX extrai assim), a nota sai e fica o espaço.
    notas = []
    for texto_nota in _C.NOTAS.values():
        alvo = re.escape(texto_nota)
        for padrao, troca in ((r"(\w)\d+\s*" + alvo + r"\s*", r"\1"),
                              (r"\s\d*\s*" + alvo + r"\s*",   " ")):
            notas += [texto_nota] * len(re.findall(padrao, txt))
            txt = re.sub(padrao, troca, txt)
    txt += "\n" + "\n".join(notas)
    # hifenização de fim de linha é decisão do compositor, não conteúdo
    # Hifenização: o hífen de fim de linha some, e o de fim de COLUNA também,
    # onde o pdftotext costuma inserir linhas em branco entre as partes.
    txt = re.sub(r"-\s*\n\s*", "", txt)
    # Só palavras de três letras ou mais. Fica de fora o que não é comparável
    # entre os dois: os glifos da fórmula (Cambria Math contra txfonts), os
    # números de afiliação, que o Word cola no nome da instituição, e os
    # números de figura e tabela.
    return [p for p in re.findall(r"[^\W\d_]+", txt.lower(), re.UNICODE)
            if len(p) >= 3]

def casar_fragmentos(orfas, outras):
    """Cancela as diferenças que são só uma palavra PARTIDA de um lado.

    Quando o pdftotext quebra uma palavra hifenizada e a continuação cai noutra
    coluna, ele reordena e as duas metades ficam soltas: no exemplo em inglês o
    LaTeX rendia "palavras" e "chave" onde o Word rendia "palavraschave". Não é
    diferença de conteúdo, é da extração.

    Em vez de listar as palavras afetadas — que mudariam a cada mexida no
    layout —, procura-se o caso geral: DUAS órfãs deste lado que, concatenadas,
    formam UMA órfã do outro. Achando, as três se cancelam."""
    for inteira in list(outras):
        for a in list(orfas):
            if not inteira.startswith(a) or a == inteira: continue
            b = inteira[len(a):]
            if orfas.get(a) and orfas.get(b) and outras.get(inteira):
                orfas[a] -= 1;  orfas[b] -= 1;  outras[inteira] -= 1
                for c, k in ((orfas, a), (orfas, b), (outras, inteira)):
                    if c[k] <= 0: del c[k]


def confere(lingua, a, b):
    """Compara um par. Devolve 0 se os dois dizem a mesma coisa."""
    import os
    from collections import Counter
    faltando = [p for _, p in (a, b) if not os.path.exists(p)]
    if faltando:
        print(f"  {lingua}: erro — não encontrei " + ", ".join(faltando))
        return 2

    ca, cb = Counter(palavras(a[1])), Counter(palavras(b[1]))
    so_a, so_b = ca - cb, cb - ca
    casar_fragmentos(so_a, so_b)
    casar_fragmentos(so_b, so_a)
    for c in (so_a, so_b):
        for p in list(c):
            if p in CONHECIDAS: del c[p]
    if not so_a and not so_b:
        print(f"  {lingua}: conteúdo idêntico ({sum(ca.values())} palavras"
              f" comparadas; {len(CONHECIDAS)} diferenças conhecidas ignoradas)")
        return 0

    print(f"  {lingua}: DIFEREM ({sum(ca.values())} contra {sum(cb.values())}"
          " palavras)")
    for (rotulo, _), conta in ((a, so_a), (b, so_b)):
        if conta:
            itens = ", ".join(f"{p}×{n}" if n > 1 else p
                              for p, n in sorted(conta.items())[:25])
            print(f"    só no {rotulo}: {itens}")
    return 1


def main():
    return max(confere(lingua, a, b) for lingua, a, b in PARES)

if __name__ == "__main__":
    sys.exit(main())
