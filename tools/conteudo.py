#!/usr/bin/env python3
"""
Texto do documento de exemplo, compartilhado pelos dois modelos.

O exemplo É O MANUAL. Em vez de texto de enchimento, ou de um texto que fala
de outra coisa, ele explica como usar o próprio modelo — e ao explicar,
demonstra: a seção que fala de figuras traz figuras, a que fala de citações
cita, a que fala de listas lista. Quem abre o exemplo para ver como o modelo
se parece acaba lendo como usá-lo. Decisão de 2026-08-19.

O `construir.py` do modelo .docx lê estes textos diretamente. O
`exemplo_latex.tex` continua escrito à mão, porque ele É o modelo que o autor
recebe e precisa ser legível — `verificar-textos.py` confere que os dois
seguem iguais.

O texto em INGLÊS ainda não está aqui: os dois exemplos em inglês usam este
mesmo corpo, e a tradução é o passo seguinte.
"""

TITULO = "Como usar o modelo da SBC para artigos publicados na SBC OpenLib"
TITULO_EN = "How to use the SBC template for papers published in the SBC OpenLib"

SHORTTITLE = "Como usar o modelo da SBC"
# usado pelo modelo em inglês, no cabeçalho das páginas 2 em diante
SHORTTITLE_EN = "How to use the SBC template"
SHORTAUTHOR = "Exemplo et al. 2026"

AUTORES = [("João da Silva Exemplo", "1,2"), ("Maria dos Santos Modelo", "2"),
           ("Carlos Eduardo Fictício", "3"), ("Ana Paula Demonstrativa", "4")]
AUTORES_DETALHADOS = [
    {
        "nome": "João da Silva Exemplo",
        "marca": "1,2",
        "inst": "Universidade de Exemplo, Instituto Modelo de Tecnologia",
        "email": "joao@uniexemplo.edu.br",
        "orcid": "0000-0002-1825-0097",
    },
    {
        "nome": "Maria dos Santos Modelo",
        "marca": "2",
        "inst": "Instituto Modelo de Tecnologia",
        "email": "maria@instmodelo.org.br",
        "orcid": "0000-0001-5109-3700",
    },
    {
        "nome": "Carlos Eduardo Fictício",
        "marca": "3",
        "inst": "Faculdade Fictícia de Computação",
        "email": "carlos@facficticia.edu.br",
        "orcid": "0000-0002-1694-233X",
    },
    {
        "nome": "Ana Paula Demonstrativa",
        "marca": "4",
        "inst": "Centro de Pesquisa Demonstrativo",
        "email": "ana@pesquisamodelo.org.br",
        "orcid": "0000-0003-4567-8901",
    },
]
INSTITUICOES = ["Universidade de Exemplo",
                "Instituto Modelo de Tecnologia",
                "Faculdade Fictícia de Computação",
                "Centro de Pesquisa Demonstrativo"]

RESUMO = ("Este artigo é o manual do modelo da SBC para trabalhos publicados "
    "na SBC OpenLib e, ao mesmo tempo, o exemplo dele: cada seção explica uma "
    "parte do modelo e a demonstra. O modelo existe em duas versões "
    "equivalentes, uma em LaTeX e outra em .docx, e o autor escolhe a "
    "ferramenta com que prefere escrever. Descrevemos como preencher os dados "
    "do artigo, como estruturar o texto, como incluir figuras, tabelas e "
    "referências, e o que é preciso fazer para que o PDF submetido leve os "
    "metadados que a biblioteca digital espera.")
ABSTRACT = ("This paper is the manual of the SBC template for works published "
    "in the SBC OpenLib and, at the same time, its example: each section "
    "explains one part of the template and demonstrates it. The template comes "
    "in two equivalent versions, one in LaTeX and one in .docx, and authors "
    "choose the tool they prefer to write with.")

PCHAVE = "Modelo de artigo • SBC OpenLib • LaTeX • Metadados"
KEYWORDS = "Paper template • SBC OpenLib • LaTeX • Metadata"

# --- notas de rodapé ------------------------------------------------------
# A chamada aparece no texto como [^n]. Cada gerador traduz o marcador para o
# seu mecanismo: \footnote no LaTeX, footnoteReference no .docx.
NOTAS = {
    1: "<sol.sbc.org.br>",
}

# --- corpo, na ordem. (título, nível, parágrafos) -------------------------
SECOES = [
  ("1  Introdução", 1, [
    "A SBC OpenLib[^1] é a biblioteca digital da Sociedade Brasileira de "
    "Computação, e reúne em acesso aberto os anais dos eventos da SBC, "
    "periódicos, livros e capítulos. Este artigo é o manual do modelo usado "
    "nos trabalhos publicados nela, e é também o exemplo desse modelo: cada "
    "seção explica uma parte e a demonstra ao mesmo tempo.",
    "O modelo existe em duas versões equivalentes: uma em LaTeX e outra em "
    "formato .docx, para quem escreve no Word. As duas produzem artigos com a "
    "mesma aparência e os mesmos metadados, e o autor escolhe a que preferir. "
    "Onde uma instrução vale apenas para uma das versões, isso está dito.",
    "As seções seguintes tratam, nesta ordem: como começar, como preencher os "
    "dados do artigo, como se organiza a abertura, como estruturar o texto, "
    "como incluir figuras e tabelas, como citar e referenciar, quais "
    "declarações são obrigatórias no fim do artigo, e o que é preciso fazer "
    "para que o PDF submetido leve os metadados corretos.",
  ]),

  ("2  Como começar", 1, [
    "Comece pelo arquivo de exemplo, que é este mesmo documento: apague o "
    "texto e escreva o seu por cima. É mais seguro do que partir de um "
    "documento em branco, porque o exemplo já traz cada elemento no lugar.",
  ]),
  ("2.1  Na versão LaTeX", 2, [
    "Compile com pdfLaTeX. No Overleaf, a opção está em Menu, Compiler, "
    "pdfLaTeX. Não use LuaLaTeX nem XeLaTeX: o modelo foi feito para compilar "
    "depressa em conta gratuita do Overleaf, e essa rapidez vem justamente de "
    "usar pdfLaTeX com fontes Type 1. O mesmo documento em LuaLaTeX leva "
    "várias vezes mais tempo.",
    "Um artigo escrito em inglês declara a língua como opção da classe. Isso "
    "troca os rótulos que o modelo imprime, a hifenização, os nomes de Figura "
    "e Tabela e o idioma gravado no PDF.",
  ]),
  ("2.2  Na versão .docx", 2, [
    "Escreva aplicando os estilos do modelo, e não formatando com a barra de "
    "ferramentas. Cada parte do artigo tem o seu estilo: título, autores, "
    "resumo, texto e os estilos de seção. Aplique o estilo e não altere "
    "fonte, tamanho ou espaçamento à mão.",
    "Essa é a única regra que muda o modo de trabalhar, e existe por três "
    "razões. O artigo sai com a aparência certa sem que você calcule nada; se "
    "algo precisar mudar, muda num lugar só; e, principalmente, os metadados "
    "do seu artigo são extraídos desses estilos. Um texto formatado à mão "
    "fica igual na tela e não é reconhecido.",
  ]),

  ("3  Os dados do artigo", 1, [
    "O preâmbulo reúne os dados que identificam o trabalho: o título, os "
    "autores, as instituições e as informações da publicação. Eles aparecem "
    "impressos na abertura do artigo e são gravados como metadados no PDF, "
    "onde o sistema de submissão e a biblioteca digital os leem. Vale "
    "preenchê-los com cuidado.",
    "Na versão LaTeX, os dados da publicação ficam no comando de metadados, "
    "com as chaves publicationTitle (ou pubname), publicationAcronym (ou pubacron), "
    "idjems e publicationYear (ou copyrightyear): o nome do evento, a sigla, o "
    "número da sua submissão no JEMS e o ano da edição.",
    "Cada autor é declarado separadamente, com nome, sobrenome, e-mail, país, "
    "identificador ORCID e afiliação institucional. No modelo de coluna simples, "
    "os dados fluem em linha contínua, permitindo leitura sequencial direta por "
    "leitores de tela e tecnologias assistivas sem saltos espaciais.",
    "O primeiro nome e o sobrenome são pedidos em campos separados porque vão "
    "assim para os metadados do PDF. Não é possível adivinhar com segurança "
    "onde termina o nome e começa o sobrenome, e a forma correta importa para "
    "quem for citar o seu trabalho depois.",
  ]),

  ("4  A abertura do artigo", 1, [
    "A abertura reúne, entre as duas linhas horizontais, o título nas duas "
    "línguas, os autores, as afiliações, o resumo e as palavras-chave. Um "
    "artigo em português traz resumo e palavras-chave em português e em "
    "inglês; um artigo em inglês traz normalmente apenas a versão inglesa.",
    "Os rótulos são fixos: Resumo nomeia o texto em português e Abstract o "
    "texto em inglês, seja qual for a língua do artigo. O que muda com a "
    "língua é a ordem em que os blocos aparecem.",
    "Sugerimos que o resumo tenha entre 500 e 750 palavras, mas os "
    "organizadores de cada evento podem estabelecer outros limites, assim "
    "como definem o número máximo e mínimo de páginas de cada categoria de "
    "trabalho.",
  ]),

  ("5  A estrutura do texto", 1, [
    "O texto se organiza em seções numeradas, com até três níveis de "
    "subdivisão. Na versão LaTeX use os comandos de seção usuais; na versão "
    ".docx, os estilos de título correspondentes. A numeração é automática "
    "nos dois casos.",
    "Listas com marca e listas numeradas estão disponíveis, também em até "
    "três níveis, e podem ser usadas quando ajudarem a organizar o texto:",
    "Caixas de destaque semânticas com filete lateral institucional e fundo suave estão "
    "disponíveis para enfatizar definições, exemplos, observações e conclusões-chave sem "
    "interromper a ordem linear de leitura assistiva.",
  ]),

  ("6  Figuras e tabelas acessíveis", 1, [
    "Figuras vetoriais, como diagramas e gráficos, não devem ser convertidas "
    "para bitmap. Na versão LaTeX, mantenha-as em PDF; na versão .docx, use "
    "SVG, que o Word aceita e leva ao PDF final como vetor. Imagens "
    "fotográficas ou com textura devem ser JPEG, e imagens de cores sólidas, "
    "PNG.",
    "Todas as figuras devem possuir descrição textual alternativa significativa "
    "(via \\figuraacessivel ou \\sbcimage no LaTeX, e Texto Alternativo no Word). "
    "No PDF, repousar o ponteiro do mouse sobre a figura exibe um balão flutuante "
    "(hover tooltip via /TU) e informa a tecnologia assistiva.",
    "Gráficos científicos devem adotar redundância de canal: além de cores contrastantes, "
    "diferencie séries por traços (contínuos, tracejados, pontilhados) e marcadores "
    "geométricos (círculos, quadrados, triângulos).",
    "Tabelas devem ser estruturadas de forma limpa, com cabeçalhos destacados e "
    "sem linhas verticais divisórias.",
  ]),

  ("7  Citações e referências", 1, [
    "Citações e referências seguem o formato definido pela ABNT. Os "
    "organizadores de cada evento definem se as citações serão numéricas ou "
    "no formato autor-data; o modelo traz os dois estilos, e a escolha é "
    "feita num único lugar, sem que você precise alterar as citações do "
    "texto.",
    "Na versão LaTeX, use \\cite ou \\citeonline e deixe que o BibTeX "
    "monte a lista a partir do seu arquivo de referências com \\SBCprintbibliography "
    "ou \\bibliography{bibliografia}. Na versão .docx, as referências são digitadas "
    "pelo autor, aplicando o estilo SBCReferencia.",
  ]),

  ("8  Declarações complementares", 1, [
    "Ao fim do artigo, antes das referências, o modelo imprime as declarações "
    "complementares. Duas são obrigatórias: a de contribuições dos autores e "
    "a de disponibilidade de dados e materiais adicionais. As demais, como "
    "agradecimentos e financiamento, aparecem apenas se você as preencher.",
    "Você não precisa lembrar de chamá-las: basta preenchê-las no preâmbulo, "
    "e o modelo as imprime no lugar certo, na ordem certa.",
  ]),

  ("9  Metadados e submissão", 1, [
    "O PDF submetido carrega, além do texto, os metadados do trabalho: "
    "título, autores, afiliações, resumo e palavras-chave nas duas línguas, e "
    "o identificador da submissão. É por eles que o sistema de submissão e a "
    "biblioteca digital reconhecem o artigo, e é por isso que os campos do "
    "preâmbulo precisam estar corretos.",
    "Na versão LaTeX isso é automático: o próprio ato de compilar grava os "
    "metadados no PDF. Na versão .docx há um passo a mais, e ele não é "
    "opcional: o Word descarta as propriedades do documento ao exportar o "
    "PDF, e é preciso rodar a ferramenta que acompanha o modelo para "
    "gravá-las. Sem esse passo, o PDF chega à biblioteca sem metadado algum.",
  ]),

  ("10  Conclusão", 1, [
    "Este modelo foi escrito com dois objetivos. O primeiro é reduzir o tempo "
    "de compilação, que no modelo anterior impedia autores com conta gratuita "
    "no Overleaf de terminar a compilação. O segundo é manter equivalência "
    "entre as versões LaTeX e .docx, para que a escolha da ferramenta seja "
    "livre e não afete o resultado.",
    "Dúvidas sobre o uso do modelo, bem como problemas encontrados, devem ser "
    "encaminhadas aos organizadores do evento a que você submete o trabalho.",
  ]),
]

# --- elementos que as seções demonstram -----------------------------------
ITENS_MARCA = [
  ("os títulos de seção são numerados automaticamente, em até três níveis;", 0),
  ("listas podem ser aninhadas, como esta;", 0),
  ("e chegam a três níveis de profundidade.", 1),
]
ITENS_NUMERO = [
  "aplique o estilo ou o comando correspondente a cada elemento;",
  "não formate à mão o que o modelo já formata;",
  "confira o PDF antes de submeter.",
]
TEXTO_ANTES_NUMERADA = ("Quando a ordem importar, use uma lista numerada. Ao "
    "escrever o seu artigo, lembre-se de que:")

TEXTO_ANTES_FORMULA = ("Fórmulas são numeradas automaticamente. As raízes de "
    "uma equação de segundo grau, por exemplo, são dadas pela fórmula de "
    "Bháskara, e o discriminante determina quantas delas são reais:")

TEXTO_CITACOES = ("As citações saem entre parênteses: um livro, um artigo de "
    "periódico, um trabalho em anais, um capítulo de coletânea, uma tese e "
    "uma dissertação.")

TEXTO_APOS_FORMULA = ("Fórmulas podem ser escritas no corpo do texto ou "
    "destacadas em linha própria, com numeração à direita, como acima.")

ALGORITMO_BFS = [
    "Algoritmo 1: Busca em Largura com Gravação de Predecessores (BFS)",
    "Entrada: Grafo G = (V, E), vértice raiz s em V",
    "Saída: Vetor de distâncias d e árvore de predecessores π",
    "  1: para cada v em V \\ {s} faça",
    "  2:   d[v] ← ∞, π[v] ← NULO",
    "  3: d[s] ← 0, π[s] ← NULO",
    "  4: Q ← fila vazia; Enfileirar(Q, s)",
    "  5: enquanto Q não estiver vazia faça",
    "  6:   u ← Desenfileirar(Q)",
    "  7:   para cada vizinho v em Adj[u] faça",
    "  8:     se d[v] = ∞ então",
    "  9:       d[v] ← d[u] + 1; π[v] ← u",
    " 10:       Enfileirar(Q, v)",
    " 11: retorna d, π",
]

TABELA = [["Modelo antigo", "Este modelo"],
          ["4", "3"], ["6", "4"], ["8", "6"], ["12", "8"]]
LEGENDA_TAB1 = ("Correspondência entre o número de páginas do modelo antigo de "
    "artigos da SBC e deste modelo.")

LEGENDA_FIG1 = ("Layout da página. O tamanho é A4 (210 x 297 mm); a mancha de "
    "texto (1 e 2) mede 175 x 246 mm; a margem superior (3) é 27 mm e a "
    "inferior (4) é 24 mm; as margens esquerda (5) e direita (6) medem "
    "17,5 mm; o espaço entre o cabeçalho e o texto (7) é 10 pt; a distância "
    "entre o final do texto e o final do rodapé (8) é 18 pt; o espaço entre as "
    "colunas, não mostrado, é 18 pt.")
LEGENDA_FIG2 = "Uma figura em bitmap (de xkcd.com/552)."
LEGENDA_FIG3 = "Uma figura vetorial ocupando a largura das duas colunas."

TEXTO_APOS_FIGURAS = ("A Figura 2 ocupa uma coluna e a Figura 3 ocupa as duas, "
    "o que só é permitido no início ou no fim da página.")

ENCHIMENTO = ""

# --- referências -----------------------------------------------------------
# No LaTeX quem monta esta lista é o BibTeX, a partir de bibliografia.bib e do
# estilo sbc-num. No .docx não há BibTeX: o autor digita, e o modelo lhe dá o
# estilo. O texto abaixo é o que o BibTeX produziu, copiado do PDF do LaTeX
# para que os dois documentos digam exatamente a mesma coisa.
#
# O que vai entre ** ** é o destaque do título da obra, em negrito nos dois.
REF_TITULO = "Referências"
REFERENCIAS = [
    "KNUTH, D. E.; LARRABEE, T.; ROBERTS, P. M. **Mathematical Writing**. "
    "[S.l.]: The Mathematical Association of America, 1996.",

    "MITTELBACH, F. How to influence the position of float environments like "
    "figure and table in LaTeX? **TUGboat**, TeX Users Group, Portland (OR), "
    "USA, v. 35, n. 3, 2014. Disponível em: "
    "<tug.org/TUGboat/tb35-3/tb111mitt-float.pdf>.",

    "ALVES, C. E. R. et al. A parallel wavefront algorithm for efficient "
    "biological sequence comparison. In: **ICCSA'03: The 2003 International "
    "Conference on Computational Science and its Applications**. [S.l.]: "
    "Springer-Verlag, 2003. p. 249–258.",

    "BABAOGLU, O.; MARZULLO, K. Consistent global states of distributed "
    "systems: Fundamental concepts and mechanisms. In: MULLENDER, S. (Ed.). "
    "**Distributed Systems**. 2. ed. [S.l.: s.n.], 1993. p. 55–96.",

    "GARCIA, I. C. **Visões Progressivas de Computações Distribuídas**. Tese "
    "(Doutorado) — Instituto de Computação, Universidade de Campinas, "
    "Campinas, Brasil, dez. 2001.",

    "SCHMIDT, R. M. **Coleta de Lixo para Protocolos de Checkpointing**. "
    "Dissertação (Mestrado) — Instituto de Computação, Universidade de "
    "Campinas, Campinas, Brasil, out. 2003.",
]

# --- declarações complementares -------------------------------------------
# O rótulo de cada declaração vem em PT e EN. É a mesma lista de rótulos do
# bloco bilíngue do sbc.cls (\contributename, \ackname, \dataname) — se um
# mudar lá, muda aqui.
DECL_TITULO = "Declarações complementares"
DECLARACOES = [
  (("Contribuições dos autores", "Author contributions"),
   "JSE e MSM conceberam a proposta e a metodologia. CEF e APD "
   "implementaram os algoritmos e realizaram os experimentos."),
  (("Agradecimentos", "Acknowledgements"),
   "Agradecimentos a colegas e colaboradores que contribuíram para o trabalho "
   "sem serem autores."),
  (("Disponibilidade de dados e materiais adicionais",
    "Availability of data and additional materials"),
   "Os dados e materiais adicionais poderão ser disponibilizados mediante "
   "solicitação."),
]
