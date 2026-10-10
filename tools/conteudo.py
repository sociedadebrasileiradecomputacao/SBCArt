#!/usr/bin/env python3
"""
tools/conteudo.py - Repositório canônico de textos compartilhado pelos modelos.
Garante 100% de paridade textual e semântica entre LaTeX e Word.
Sociedade Brasileira de Computação (SBC).
"""

# Metadados e cabeçalho de publicação
PUBLICACAO_NOME = "Simpósio Brasileiro de Computação"
PUBLICACAO_SIGLA = "SBC 2026"
PUBLICACAO_ANO = "2026"
ID_JEMS = "12345"

# Autores e Filiações canônicas
AUTORES_DETALHADOS = [
    {
        "nome": "João da Silva Exemplo",
        "marca": "1,2",
        "inst": "Universidade de Exemplo (UniExemplo) / Instituto Modelo de Tecnologia (IMT)",
        "inst_en": "University of Example (UniExemplo) / Model Institute of Technology (IMT)",
        "inst_es": "Universidad de Ejemplo (UniExemplo) / Instituto Modelo de Tecnología (IMT)",
        "email": "joao@uniexemplo.edu.br",
        "orcid": "0000-0002-1825-0097",
    },
    {
        "nome": "Maria dos Santos Modelo",
        "marca": "2",
        "inst": "Instituto Modelo de Tecnologia (IMT)",
        "inst_en": "Model Institute of Technology (IMT)",
        "inst_es": "Instituto Modelo de Tecnología (IMT)",
        "email": "maria@instmodelo.org.br",
        "orcid": "0000-0001-5109-3700",
    },
    {
        "nome": "Carlos Eduardo Fictício",
        "marca": "3",
        "inst": "Faculdade Fictícia de Computação (FFC)",
        "inst_en": "Fictitious Faculty of Computing (FFC)",
        "inst_es": "Facultad Ficticia de Computación (FFC)",
        "email": "carlos@facficticia.edu.br",
        "orcid": "0000-0002-1694-233X",
    },
    {
        "nome": "Ana Paula Demonstrativa",
        "marca": "4,2",
        "inst": "Centro de Pesquisa Demonstrativo (CPD) / Instituto Modelo de Tecnologia (IMT)",
        "inst_en": "Demonstrative Research Center (CPD) / Model Institute of Technology (IMT)",
        "inst_es": "Centro de Investigación Demostrativo (CPD) / Instituto Modelo de Tecnología (IMT)",
        "email": "ana@pesquisamodelo.org.br",
        "orcid": "0000-0003-4567-8901",
    },
]

AUTORES = [(a["nome"], a["marca"]) for a in AUTORES_DETALHADOS]

INSTITUICOES = [
    "Universidade de Exemplo (UniExemplo)",
    "Instituto Modelo de Tecnologia (IMT)",
    "Faculdade Fictícia de Computação (FFC)",
    "Centro de Pesquisa Demonstrativo (CPD)",
]

# Textos em Português (Padrão)
TITULO_PT = "SBCArt: Diretrizes e Manual do Novo Modelo Oficial de Artigos da SBC"
TITULO_EN = "SBCArt: Guidelines and Manual for the New Official SBC Article Template"
TITULO_ES = "SBCArt: Directrices y Manual del Nuevo Modelo Oficial de Artículos de la SBC"

SHORTTITLE_PT = "Manual do Modelo SBCArt"
SHORTTITLE_EN = "SBCArt Template Manual"
SHORTTITLE_ES = "Manual del Modelo SBCArt"

SHORTAUTHOR = "Exemplo et al. (2026)"
SHORTAUTHOR_EN = "Example et al. (2026)"
SHORTAUTHOR_ES = "Ejemplo et al. (2026)"

RESUMO_PT = (
    "Este artigo apresenta o novo modelo oficial de artigos da Sociedade Brasileira de Computação (SBCArt), "
    "concebido para ser moderno, ultrarrápido na compilação e estritamente aderente às diretrizes de acessibilidade "
    "digital (PDF/UA e diretrizes de acessibilidade da SBC). O template unifica o suporte a coluna simples e dupla, "
    "modalidades de revisão aberta e duplo-cega, bem como operação multilíngue (Português, Inglês e Espanhol). "
    "Demonstram-se os padrões de contraste tipográfico, fórmulas matemáticas assistivas, imagens com descrição "
    "textual obrigatória e a preservação integral dos metadados para indexação automática na SBC OpenLib e submissão no JEMS3."
)

ABSTRACT_EN = (
    "This paper presents SBCArt, the new official article template of the Brazilian Computer Society (SBC). "
    "Designed for modern academic publishing, fast compilation, and strict digital accessibility compliance "
    "(PDF/UA and SBC accessibility guidelines), SBCArt provides unified support for single- and two-column layouts, "
    "single- and double-blind peer review, and multilingual capabilities (Portuguese, English, and Spanish). "
    "We describe typographic contrast requirements, assistive mathematical formulas, mandatory descriptive alternative "
    "text for graphics, and complete metadata interoperability with the JEMS3 submission platform and the SBC OpenLib digital repository."
)

RESUMEN_ES = (
    "Este artículo presenta el nuevo modelo oficial de artículos de la Sociedad Brasileña de Computación (SBCArt), "
    "diseñado para ser moderno, ultrarrápido en su compilación y estrictamente adherido a las directrices de accesibilidad "
    "digital (PDF/UA y directrices de accesibilidad de la SBC). El modelo unifica el soporte a columna simple y doble, "
    "modalidades de revisión abierta y doble ciego, así como operación multilingüe (Portugués, Inglés y Español). "
    "Se demuestran los estándares de contraste tipográfico, fórmulas matemáticas asistivas, imágenes con descripción "
    "textual obligatoria y la preservación integral de metadatos para la indexación automática en la SBC OpenLib y el envío en JEMS3."
)

PCHAVE_PT = "SBCArt • Modelo de Artigo • Acessibilidade Digital • PDF/UA • JEMS3"
KEYWORDS_EN = "SBCArt • Article Template • Digital Accessibility • PDF/UA • JEMS3"
PCHAVE_ES = "SBCArt • Plantilla de Artículo • Accesibilidad Digital • PDF/UA • JEMS3"

# Notas de rodapé
NOTAS = {
    1: "<https://sol.sbc.org.br>",
}

# Seções do artigo principal (PT)
SECOES_PT = [
    ("1  Introdução", 1, [
        "A SBC OpenLib[^1] (SOL) é a biblioteca digital oficial da Sociedade Brasileira de Computação (SBC), "
        "abrigando os anais de simpósios, conferências, congressos, periódicos e livros de informática publicados no Brasil. "
        "O modelo SBCArt foi desenvolvido para modernizar essa infraestrutura editorial, garantindo documentos elegantes, "
        "inclusivos e de fácil manutenção por toda a comunidade acadêmica.",
        "O modelo existe em duas versões rigorosamente equivalentes: em LaTeX (classe SBCArt.cls) e em formato Microsoft Word (SBCArt.docx). "
        "Ambas as versões compartilham os mesmos princípios visuais, tipografia de alto contraste, ordem lógica de leitura assistiva e "
        "suporte à extração de metadados editoriais.",
    ]),
    ("2  A Matriz de Variações do SBCArt", 1, [
        "O SBCArt foi concebido para eliminar a proliferação de templates divergentes, consolidando em um único pacote as seguintes dimensões editoriais:",
    ]),
    ("3  Diretrizes e Normas de Acessibilidade Digital", 1, [
        "O SBCArt foi concebido em estrita concordância com o conjunto de normas e legislações nacionais e internacionais de acessibilidade em tecnologia e publicações científicas:",
    ]),
    ("3.1  Disposição dos Autores e Afiliações", 2, [
        "A leitura em coluna simples evita saltos transversais em softwares leitores de tela e dispensa a rolagem horizontal excessiva por pessoas usuárias de zoom. "
        "Além disso, os nomes dos autores são dispostos em sua própria linha de forma elegante, acompanhados de suas respectivas instituições, e-mails e identificadores ORCID, "
        "combinando harmonia visual e total acessibilidade sequencial.",
    ]),
    ("3.2  Cores e Contraste Tipográfico", 2, [
        "Todos os elementos de texto e gráficos atendem ou superam os critérios da norma ABNT NBR 17225 e das diretrizes internacionais WCAG 2.2:",
    ]),
    ("3.3  Fórmulas Matemáticas Assistivas", 2, [
        "Fórmulas matemáticas compiladas incorporam anotações de acessibilidade, permitindo que leitores de tela interpretem o código matemático subjacente de forma precisa. Por exemplo, a relação de equivalência massa-energia estendida:",
    ]),
    ("3.4  Mudança de Idioma no Texto", 2, [
        "Trechos em língua estrangeira devem ser semanticamente sinalizados no texto. Isso orienta os sintetizadores de voz a comutarem a pronúncia para o idioma correto, como na expressão computer science.",
    ]),
    ("3.5  Caixas de Destaque Semânticas", 2, [
        "Para destacar definições, exemplos, observações e conclusões-chave sem interromper a ordem linear de leitura assistiva, o modelo disponibiliza ambientes nativos de alto contraste com filete lateral institucional e fundo suave:",
    ]),
    ("4  Figuras com Hover e Tabelas Acessíveis", 1, [
        "Todas as figuras inseridas no artigo devem ser acompanhadas de texto alternativo conciso e significativo.",
        "Comportamento em Hover e Leitores de Tela: Além de prover o atributo acessível lido por sintetizadores de voz, o modelo exibe uma caixa flutuante informativa (hover tooltip) quando o usuário repousa o cursor do mouse sobre a imagem em visualizadores de PDF que suportam anotações.",
        "Caso o autor tente inserir uma figura sem descrição textual na versão LaTeX, a compilação emitirá um erro fatal, prevenindo a produção de documentos inacessíveis.",
    ]),
    ("5  Algoritmos e Pseudocódigo Acessível", 1, [
        "O SBCArt inclui suporte nativo a algoritmos estruturados, configurados para manter alto desempenho de compilação e adaptação automática ao idioma do documento.",
        "Para maximizar a acessibilidade cognitiva e a leitura sequencial por tecnologias assistivas, recomenda-se o uso de numeração de linhas explícita e palavras-chave estruturadas, como exemplificado no Algoritmo 1.",
    ]),
    ("6  Citações e Metadados do JEMS3", 1, [
        "O SBCArt adota por padrão o sistema de citação autor-data da ABNT, exemplificado por Knuth (1996), recomendado para reduzir o deslocamento contínuo entre o corpo do texto e a lista bibliográfica. Caso o comitê de programa exija o formato numérico, basta declarar bibstyle=sbc-num no comando de metadados.",
        "Exemplos de citações no texto: obras de referência (Knuth, 1996; Floats, 2014), artigos em anais de congressos (Alves, 2003) e capítulos temáticos (Babaoglu e Marzullo, 1993).",
        "Os metadados no padrão XMP são gravados com a versão de template 1.0, garantindo validação imediata no upload do JEMS3. O recorte automático de referências pela plataforma é assegurado por marcadores estruturais invisíveis gerados no início e no término da seção bibliográfica.",
    ]),
]

# Listas específicas da seção 2 e 3
ITENS_MATRIZ_PT = [
    ("Layout: Suporte a onecolumn (coluna simples, padrão recomendado para acessibilidade) e twocolumn (duas colunas tradicionais).", 0),
    ("Modalidade de Revisão: Suporte a singleblind (com nomes dos autores, afiliações e financiamentos) e doubleblind (avaliação anônima, suprimindo automaticamente nomes, afiliações, agradecimentos e metadados de autoria).", 0),
    ("Disposição de Autores: Opção autoresTradicional (base do modelo, com cada autor em sua linha com instituição, e-mail e ORCID) e autoresEmLinha (modo linear alternativo).", 0),
    ("Idiomas: Suporte nativo a Português (portuguese), Inglês (english) e Espanhol (spanish), com hifenização automática e termos pré-traduzidos.", 0),
    ("Tipografia Acessível: Família sem serifa (sans, padrão) baseada em Nimbus Sans / Helvetica (equivalente métrica da Arial), e família serifada (serif) baseada em Times.", 0),
]

ITENS_NORMAS_PT = [
    "Legislação Nacional: Lei Brasileira de Inclusão da Pessoa com Deficiência (LBI -- Lei nº 13.146/2015, Arts. 42 e 67), Decreto Federal nº 5.296/2004 e Modelo de Acessibilidade em Governo Eletrônico (eMAG -- Portaria SEDGGD/ME nº 5.801/2020);",
    "Normas Técnicas Brasileiras: ABNT NBR 17225 (Acessibilidade em Documentos Digitais -- Formato PDF) e ABNT NBR 9050 (Princípios de Desenho Universal);",
    "Padrões Internacionais: W3C Web Content Accessibility Guidelines (WCAG 2.2, critérios de sucesso Níveis AA e AAA), ISO 14289-1 (PDF/UA-1), ISO 32000-1 (PDF Specification), Section 508 do Rehabilitation Act (EUA) e Norma Europeia EN 301 549;",
    "Diretrizes da SBC: Recomendações e requisitos de acessibilidade digital para publicações científicas da Sociedade Brasileira de Computação.",
]

ITENS_CONTRASTE_PT = [
    "Subtítulos em cinza de alto contraste (#6E6E6E), com razão de contraste de 5.9:1 sobre fundo branco (superando o patamar mínimo de 4.5:1 da WCAG AA);",
    "Hiperlinks no padrão azul institucional (#1051C1), alcançando contraste de 6.4:1;",
    "Reforço visual duplo: todos os links são obrigatoriamente sublinhados, garantindo que a cor não seja a única pista semântica de interatividade.",
]

# Caixas Semânticas (PT)
CAIXAS_PT = [
    ("destaque", "Destaque: Inovação Editorial e Acessibilidade",
     "O modelo SBCArt combina modernidade editorial com conformidade rigorosa aos padrões WCAG 2.2 AAA e PDF/UA-1. Elementos como caixas de destaque semânticas e resumo com filete lateral institucional enriquecem a experiência de leitura em telas e impressões sem onerar a compilação."),
    ("definicao", "Definição: Acessibilidade Digital em Documentos Científicos",
     "Conjunto de práticas de diagramação, estruturação semântica e contraste que asseguram o acesso irrestrito ao conhecimento técnico por pessoas com deficiência visual, motora ou cognitiva, em conformidade com a ABNT NBR 17225 e ISO 14289-1."),
    ("exemplo", "Exemplo: Redundância Multicanal em Gráficos",
     "Conforme as recomendações da CEIHC (2026) e o guia de Oliveira, Cappelli e Oliveira (2023), dados quantitativos em figuras devem combinar cor com traços variados (sólido, tracejado) e marcadores geométricos distintos, assegurando compreensão imediata mesmo em impressão monocromática ou por pessoas com discromatopsia."),
    ("aviso", "Aviso: Avaliação e Ética",
     "Em submissões na modalidade doubleblind, certifique-se de omitir nomes de autores, agradecimentos a agências de fomento nominais e referências diretas em primeira pessoa, preservando o sigilo da revisão pelos pares."),
]

# Tabela 1: Matriz de parametrização
TABELA_MATRIZ_PT = [
    [("Recurso Editorial", "left"), ("Opção SBCArt", "left"), ("Padrão", "left")],
    [("Layout de Colunas", "left"), ("onecolumn / twocolumn", "left"), ("onecolumn", "left")],
    [("Modalidade de Avaliação", "left"), ("singleblind / doubleblind", "left"), ("singleblind", "left")],
    [("Idioma Primário", "left"), ("portuguese / english / spanish", "left"), ("portuguese", "left")],
    [("Família Tipográfica", "left"), ("sans / serif", "left"), ("sans", "left")],
]
LEGENDA_TAB1_PT = "Resumo da matriz de parametrização da classe SBCArt."

LEGENDA_FIG1_PT = "Esquema visual da geometria de página do modelo SBCArt (passe o mouse para ver o texto alternativo)."
LEGENDA_FIG2_PT = "Demonstração de gráfico acessível com traços e marcadores geométricos distintos para cada série, além do uso de cor (inserido via \\sbcimage)."

# Pseudocódigo BFS
ALGORITMO_BFS = [
    "1:  Require: Grafo G = (V, E), vértice raiz s ∈ V",
    "2:  Ensure: Vetor de distâncias d e árvore de predecessores π",
    "3:  // Inicialização de distâncias e predecessores",
    "4:  para cada vértice v ∈ V \\ {s} faça",
    "5:      d[v] ← ∞; π[v] ← NULO",
    "6:  d[s] ← 0; π[s] ← NULO",
    "7:  Fila Q ← fila vazia; Enfileirar(Q, s)",
    "8:  enquanto Q não estiver vazia faça",
    "9:      u ← Desenfileirar(Q)",
    "10:     para cada vizinho v ∈ Adj[u] faça",
    "11:         se d[v] == ∞ então",
    "12:             d[v] ← d[u] + 1",
    "13:             π[v] ← u",
    "14:             Enfileirar(Q, v)",
    "15: retorne d, π"
]

# Declarações complementares
DECLARACOES_PT = [
    ("Contribuição dos Autores:", "J.S.E. e M.S.M. conceberam a proposta e a metodologia. C.E.F. e A.P.D. implementaram os algoritmos e realizaram a validação experimental. A Diretoria de Tecnologia da Informação (DTI/SBC) integrou as diretrizes de acessibilidade e a matriz de variações."),
    ("Agradecimentos:", "Agradecemos à comunidade da SBC e a todos os colaboradores pelas contribuições fundamentais sobre acessibilidade digital."),
    ("Financiamento / Apoio Institucional:", "Este projeto foi desenvolvido no âmbito da Sociedade Brasileira de Computação (SBC) com apoio institucional da comunidade científica."),
    ("Disponibilidade de Dados e Código:", "Os códigos-fonte, ferramentas de compilação e amostras estão disponíveis no repositório oficial da SBC."),
]

# Referências Bibliográficas Canônicas
REFERENCIAS = [
    "Alves, V. (2003). Implementing software product line adoption strategies. In **Proceedings of the 17th Brazilian Symposium on Software Engineering**, pages 100–115.",
    "Babaoglu, O. and Marzullo, K. (1993). Consistent global states of distributed systems: Fundamental concepts and mechanisms. In **Distributed Systems**, pages 55–96. ACM Press & Addison-Wesley.",
    "Floats, F. (2014). **Guidelines for Academic Floating Bodies**. SBC Press, Porto Alegre.",
    "Knuth, D. E. (1996). **The TeXbook**. Addison-Wesley, Reading, Massachusetts, 15th edition.",
]

APENDICE_TITULO_PT = "Apêndice: Diretrizes Complementares e Documentos Adicionais"
APENDICE_TEXTO_PT = (
    "Informações complementares, detalhamentos de rotinas analíticas e provas matemáticas elaboradas pelos próprios autores "
    "podem ser organizados em seções de apêndice. Caso o artigo inclua instrumentos de coleta, pareceres de comitês de ética "
    "ou documentos oficiais de terceiros, deve-se utilizar a denominação de Anexo."
)

# --- Inglês ---
SECOES_EN = [
    ("1  Introduction", 1, [
        "The SBC OpenLib[^1] (SOL) is the official digital library of the Brazilian Computer Society (SBC), "
        "hosting proceedings, journals, and books published in Brazil. The **SBCArt** template was developed to modernize "
        "this editorial infrastructure, providing accessible, elegant, and maintainable documents for the scientific community.",
        "The template is provided in two strictly equivalent formats: in LaTeX (SBCArt.cls) and Microsoft Word (SBCArt.docx). "
        "Both formats share the same visual standards, high-contrast palette, accessible reading order, and automated metadata extraction.",
    ]),
    ("2  The SBCArt Variation Matrix", 1, [
        "SBCArt eliminates the proliferation of divergent templates by consolidating all editorial dimensions into a single configurable class:",
    ]),
    ("3  Digital Accessibility Guidelines and Legal Standards", 1, [
        "SBCArt is designed in strict compliance with Brazilian and international accessibility legislation and standards:",
    ]),
    ("3.1  Author Arrangement and Affiliations", 2, [
        "Single-column reading eliminates multi-column disorientation for screen-reader users and reduces excessive horizontal panning for zoomed displays. "
        "Furthermore, author names are arranged horizontally in an elegant layout, followed directly by their respective institutions and emails, "
        "combining visual harmony with full academic traceability.",
    ]),
    ("3.2  Colors and Contrast Ratios", 2, [
        "All typography and graphic elements satisfy WCAG 2.2 Level AA criteria:",
    ]),
    ("3.3  Assistive Mathematical Formulas", 2, [
        "Formulas compiled via LaTeX incorporate accessibility annotations using the axessibility package, enabling screen readers to vocalize mathematical structures properly:",
    ]),
    ("3.4  Language Switching in Text", 2, [
        "Text passages in foreign languages must be semantically tagged in the document. This instructs voice synthesizers to switch pronunciation to the correct language, as in computação científica.",
    ]),
    ("3.5  Semantic Callout Boxes", 2, [
        "To emphasize core findings, definitions, examples, and warnings without breaking the assistive linear reading flow, "
        "SBCArt provides lightweight native callout environments featuring institutional sidebars and soft background shading:",
    ]),
    ("4  Accessible Graphics with Hover Tooltips and Tables", 1, [
        "All figures must include concise and descriptive alternative text via \\figuraacessivel:",
        "Hover Tooltip Behavior: In addition to embedding the accessible /TU (Text/Tooltip) attribute read by screen synthesizers, "
        "\\figuraacessivel renders a floating hover popup in compliant PDF readers (Adobe Acrobat, PDF-XChange, and modern web browsers) when the pointer rests over the image.",
    ]),
    ("5  Accessible Algorithms and Pseudocode", 1, [
        "SBCArt natively bundles algorithm and algpseudocode, optimized for zero-overhead compilation and automated localization. "
        "Algorithms should provide line numbering and semantic keywords to maximize screen-reader navigation, as illustrated in Algorithm 1.",
    ]),
    ("6  Citations and JEMS3 Metadata", 1, [
        "SBCArt adopts the ABNT author-date citation format by default, exemplified by Knuth (1996), recommended to minimize continuous eye fatigue between text body and references. If the program committee requires numerical citations, set bibstyle=sbc-num in the metadata declaration.",
        "In-text citation examples: foundational references (Knuth, 1996; Floats, 2014), conference proceedings (Alves, 2003), and topical book chapters (Babaoglu and Marzullo, 1993).",
        "XMP metadata is encoded with template version 1.0, ensuring immediate validation on JEMS3 upload. Automated reference extraction by the platform is guaranteed by invisible structural markers at the beginning and end of the bibliography section.",
    ]),
]

ITENS_MATRIZ_EN = [
    ("Layout: Support for onecolumn (single column, recommended default for accessibility) and twocolumn (traditional two-column layout).", 0),
    ("Review Mode: Support for singleblind (with author names, affiliations, and funding) and doubleblind (anonymous review, automatically stripping author names, affiliations, acknowledgments, and XMP metadata).", 0),
    ("Authorship: Support for traditional horizontal author arrangement (autoresTradicional / authorsTraditional, recommended base) with text ORCID links, numbered superscripts, and block affiliations.", 0),
    ("Languages: Native support for English (english), Portuguese (portuguese), and Spanish (spanish), adjusting hyphenation, section labels, and license notices.", 0),
    ("Typography: Accessible sans-serif family (sans, default) based on Nimbus Sans / Helvetica, and serif family (serif) based on Times.", 0),
]

ITENS_NORMAS_EN = [
    "Brazilian National Legislation: Brazilian Inclusion Law (LBI -- Law No. 13.146/2015, Arts. 42 and 67), Federal Decree No. 5.296/2004, and Electronic Government Accessibility Model (eMAG -- Ordinance SEDGGD/ME No. 5.801/2020);",
    "Brazilian Technical Standards: ABNT NBR 17225 (Accessibility in Digital Documents -- PDF Format) and ABNT NBR 9050 (Universal Design Principles);",
    "International Standards: W3C Web Content Accessibility Guidelines (WCAG 2.2, Levels AA and AAA success criteria), ISO 14289-1 (PDF/UA-1), ISO 32000-1 (PDF), US Section 508 of the Rehabilitation Act, and European Standard EN 301 549;",
    "SBC Accessibility Guidelines: Digital accessibility recommendations and requirements established by the Brazilian Computer Society.",
]

ITENS_CONTRASTE_EN = [
    "Subtitles in high-contrast gray (#6E6E6E), with a 5.9:1 contrast ratio against white (exceeding WCAG AA 4.5:1 minimum);",
    "Hyperlinks in institutional blue (#1051C1), achieving a 6.4:1 contrast ratio;",
    "Redundant visual cues: all hyperlinks are mandatorily underlined, ensuring that color is never the sole visual differentiator.",
]

CAIXAS_EN = [
    ("destaque", "Key Takeaway: Editorial Design and Accessibility",
     "The SBCArt template combines modern editorial design with strict WCAG 2.2 AAA and PDF/UA-1 compliance. Semantic callout boxes and the institutional abstract frame enhance the reading experience without affecting compilation speed."),
    ("definicao", "Definition: Digital Accessibility in Scientific Documents",
     "A set of layout, semantic structuring, and contrast practices ensuring unrestricted access to technical knowledge for people with visual, motor, or cognitive disabilities, adhering to ABNT NBR 17225 and ISO 14289-1."),
    ("exemplo", "Multichannel Redundancy in Data Visualizations",
     "In line charts, combine distinct stroke styles (solid, dashed, dotted) and geometric markers (circles, triangles, squares) with color, ensuring clarity in grayscale print or for readers with color vision deficiencies."),
    ("aviso", "Double-Blind Evaluation Notice",
     "When preparing papers under the doubleblind option, authors must omit their names, direct affiliations, acknowledgments to identified grants, and self-identifying first-person citations."),
]

TABELA_MATRIZ_EN = [
    [("Editorial Feature", "left"), ("SBCArt Option", "left"), ("Default", "left")],
    [("Column Layout", "left"), ("onecolumn / twocolumn", "left"), ("onecolumn", "left")],
    [("Review Mode", "left"), ("singleblind / doubleblind", "left"), ("singleblind", "left")],
    [("Primary Language", "left"), ("portuguese / english / spanish", "left"), ("portuguese", "left")],
    [("Typographic Family", "left"), ("sans / serif", "left"), ("sans", "left")],
]
TABELA_EN = TABELA_MATRIZ_EN
LEGENDA_TAB1_EN = "Summary of the parameterization matrix for the SBCArt class."
LEGENDA_FIG1_EN = "SBCArt page layout and dimension specification (hover pointer to view alternative text)."
LEGENDA_FIG2_EN = "Mathematical complexity functions with redundant visual encoding (inserted via \\sbcimage)."

ALGORITMO_BFS_EN = [
    "1:  Require: Graph G = (V, E), root vertex s ∈ V",
    "2:  Ensure: Distance array d and predecessor tree π",
    "3:  // Initialization of distances and predecessor tree",
    "4:  for each vertex v ∈ V \\ {s} do",
    "5:      d[v] ← ∞, π[v] ← NIL",
    "6:  d[s] ← 0, π[s] ← NIL",
    "7:  Queue Q ← empty queue; Enqueue(Q, s)",
    "8:  while Q is not empty do",
    "9:      u ← Dequeue(Q)",
    "10:     for each neighbor v ∈ Adj[u] do",
    "11:         if d[v] == ∞ then",
    "12:             d[v] ← d[u] + 1",
    "13:             π[v] ← u",
    "14:             Enqueue(Q, v)",
    "15: return d, π"
]
TITULO_ALG_EN = "Breadth-First Search with Predecessor Tracking (BFS)"

DECLARACOES_EN = [
    ("Author Contributions:", "J.S.E. and M.S.M. conceived the editorial framework and methodology. C.E.F. and A.P.D. engineered the technical components and experimental validation. The SBC IT Directorate integrated accessibility guidelines and matrix variations."),
    ("Acknowledgements:", "We thank the SBC community and all contributors for their fundamental support on digital accessibility."),
    ("Funding:", "This project was developed under the auspices of the Brazilian Computer Society (SBC) with institutional support from the scientific community."),
    ("Data Availability:", "Source code, compilation tools, and sample documents are available in the official SBC repository."),
]

APENDICE_TITULO_EN = "Appendix: Supplementary Submission Guidelines"
APENDICE_TEXTO_EN = (
    "Supplementary documentation, detailed replication protocols, and mathematical proofs developed by the authors "
    "may be organized in appendix sections. For third-party official instruments, institutional review board approvals, "
    "or survey questionnaires, use Anexo."
)

# --- Espanhol ---
SECOES_ES = [
    ("1  Introducción", 1, [
        "La SBC OpenLib[^1] (SOL) es la biblioteca digital oficial de la Sociedad Brasileña de Computación (SBC), "
        "que alberga las actas de conferencias, revistas y libros publicados en Brasil. El modelo **SBCArt** fue desarrollado "
        "para modernizar esta infraestructura editorial, garantizando documentos inclusivos, elegantes y mantenibles.",
        "El modelo se distribuye en dos versiones rigurosamente equivalentes: en LaTeX (SBCArt.cls) y en Microsoft Word (SBCArt.docx). "
        "Ambas versiones comparten los mismos principios visuales, tipografía de alto contraste, orden lógico de lectura asistiva y "
        "soporte para la extracción de metadatos editoriales.",
    ]),
    ("2  La Matriz de Variaciones del SBCArt", 1, [
        "SBCArt consolida en un único paquete las siguientes dimensiones editoriales:",
    ]),
    ("3  Pautas y Normas de Accesibilidad Digital", 1, [
        "El modelo SBCArt fue concebido en estricta conformidad con las normas y legislaciones nacionales e internacionales de accesibilidad:",
    ]),
    ("3.1  Disposición de Autores y Afiliaciones", 2, [
        "La lectura en columna simple evita saltos visuales confusos en lectores de pantalla. "
        "Los nombres de los autores se disponen horizontalmente de forma elegante, seguidos directamente de sus respectivas instituciones y correos electrónicos, "
        "combinando armonía visual y trazabilidad académica completa.",
    ]),
    ("3.2  Colores y Contraste Tipográfico", 2, [
        "Subtítulos en gris (#6E6E6E, 5.9:1) y enlaces en azul institucional (#1051C1, 6.4:1) con subrayado obligatorio.",
    ]),
    ("3.3  Fórmulas Matemáticas Asistivas", 2, [
        "Las fórmulas matemáticas incorporan anotaciones accesibles mediante axessibility:",
    ]),
    ("3.4  Cambio de Idioma en el Texto", 2, [
        "Los fragmentos en idioma extranjero deben señalarse semánticamente en el texto. Esto orienta a los sintetizadores de voz para cambiar la pronunciación al idioma correcto, como en la expresión computação científica.",
    ]),
    ("3.5  Cajas de Destacado Semánticas", 2, [
        "Para resaltar definiciones, ejemplos, advertencias y conclusiones clave manteniendo la fluidez de lectura asistiva, "
        "el modelo ofrece cajas semánticas de alto contraste:",
    ]),
    ("4  Figuras con Hover y Tablas Accesibles", 1, [
        "Todas las figuras requieren texto alternativo conciso mediante \\figuraacessivel:",
        "Comportamiento Hover: Además del atributo accesible /TU (Text/Tooltip) leído por sintetizadores de voz, "
        "\\figuraacessivel genera un cuadro informativo flotante (hover tooltip) al pasar el cursor sobre la figura en visores de PDF compatibles.",
    ]),
    ("5  Algoritmos y Pseudocódigo Accesible", 1, [
        "El modelo incluye soporte nativo a los paquetes algorithm y algpseudocode, configurados para alto rendimiento y localización automática. "
        "Para optimizar la navegación con lectores de pantalla, se recomienda la numeración de líneas y palabras clave estructuradas, como en el Algoritmo 1.",
    ]),
    ("6  Citas y Metadatos de JEMS3", 1, [
        "El modelo SBCArt adopta por defecto el sistema de citación autor-fecha de la ABNT, ejemplificado por Knuth (1996), recomendado para reducir el desplazamiento visual continuo. Si el comité exige formato numérico, basta declarar bibstyle=sbc-num en los metadatos.",
        "Ejemplos de citas en el texto: obras de referencia (Knuth, 1996; Floats, 2014), artículos en congresos (Alves, 2003) y capítulos de libros (Babaoglu y Marzullo, 1993).",
        "Los metadados en formato XMP se guardan con la versión de plantilla 1.0, garantizando validación inmediata en JEMS3. La extracción automática de referencias por la plataforma está asegurada mediante marcadores estructurales invisibles generados al inicio y al final de la sección bibliográfica.",
    ]),
]

ITENS_MATRIZ_ES = [
    ("Diseño: Columna simple (onecolumn, recomendado por accesibilidad) y doble columna (twocolumn).", 0),
    ("Modalidad de Revisión: singleblind (con autores) e doubleblind (anónimo para revisión doble ciego).", 0),
    ("Disposición de Autores: Formato autoresTradicional (base recomendada, autores horizontales con enlaces de texto ORCID, seguidos de afiliaciones y correos) y autoresEmLinha (modo lineal).", 0),
    ("Idiomas: Español (spanish), Portugués (portuguese) e Inglés (english).", 0),
    ("Tipografía: Familia sin serifas (sans, por defecto) y con serifas (serif).", 0),
]

ITENS_NORMAS_ES = [
    "Legislación Brasileña: Ley Brasileña de Inclusión (LBI -- Ley Nº 13.146/2015, Arts. 42 y 67), Decreto Federal Nº 5.296/2004 y Modelo de Accesibilidad del Gobierno Electrónico (eMAG -- Ordenanza SEDGGD/ME Nº 5.801/2020);",
    "Normas Técnicas Brasileñas: ABNT NBR 17225 (Accesibilidad en Documentos Digitales -- Formato PDF) y ABNT NBR 9050 (Diseño Universal);",
    "Estándares Internacionales: W3C Web Content Accessibility Guidelines (WCAG 2.2, Niveles AA y AAA), ISO 14289-1 (PDF/UA-1), ISO 32000-1 (PDF), US Section 508 y Norma Europea EN 301 549;",
    "Directrices de la SBC: Recomendaciones y directrices de accesibilidad digital de la Sociedad Brasileña de Computación.",
]

ITENS_CONTRASTE_ES = [
    "Subtítulos en gris de alto contraste (#6E6E6E), con razón de contraste de 5.9:1 sobre fondo blanco;",
    "Hiperenlaces en azul institucional (#1051C1), alcanzando contraste de 6.4:1;",
    "Refuerzo visual doble: todos los enlaces son obligatoriamente subrayados.",
]

CAIXAS_ES = [
    ("destaque", "Destacado: Diseño Editorial y Accesibilidad",
     "El modelo SBCArt combina elegancia visual con estricto cumplimiento de WCAG 2.2 AAA y PDF/UA-1. Cajas de destacado semánticas y el resumen institucional enriquecen la lectura sin afectar la compilación."),
    ("definicao", "Definición: Accesibilidad Digital en Documentos Científicos",
     "Conjunto de prácticas de diagramación, estructuración semántica y contraste que aseguran el acceso irrestrito al conocimiento técnico para personas con discapacidad visual, motora o cognitiva, en conformidad con ABNT NBR 17225 e ISO 14289-1."),
    ("exemplo", "Redundancia Multicanal en Gráficos",
     "En gráficos de líneas y dispersión, combine color con patrones de trazo (continuo, punteado) y marcadores geométricos, garantizando legibilidad en blanco y negro o para personas con daltonismo."),
    ("aviso", "Aviso de Evaluación Ética",
     "En envíos bajo la modalidad doubleblind, omita los nombres de los autores, instituciones, agradecimientos específicos y citas en primera persona para preservar el anonimato."),
]

TABELA_MATRIZ_ES = [
    [("Recurso Editorial", "left"), ("Opción SBCArt", "left"), ("Por Defecto", "left")],
    [("Diseño de Columnas", "left"), ("onecolumn / twocolumn", "left"), ("onecolumn", "left")],
    [("Modalidad de Evaluación", "left"), ("singleblind / doubleblind", "left"), ("singleblind", "left")],
    [("Idioma Primario", "left"), ("portuguese / english / spanish", "left"), ("spanish", "left")],
    [("Familia Tipográfica", "left"), ("sans / serif", "left"), ("sans", "left")],
]
TABELA_ES = TABELA_MATRIZ_ES
LEGENDA_TAB1_ES = "Resumen de la matriz de parametrización de la clase SBCArt."
LEGENDA_FIG1_ES = "Diseño y márgenes de página del modelo SBCArt (pase el cursor para ver el texto alternativo)."
LEGENDA_FIG2_ES = "Demostración de gráfico accesible con codificación redundante en trazos y marcadores (insertado mediante \\sbcimage)."

ALGORITMO_BFS_ES = [
    "1:  Require: Grafo G = (V, E), vértice raíz s ∈ V",
    "2:  Ensure: Vector de distancias d y árbol de predecesores π",
    "3:  // Inicialización de distancias y predecesores",
    "4:  para cada vértice v ∈ V \\ {s} hacer",
    "5:      d[v] ← ∞, π[v] ← NULO",
    "6:  d[s] ← 0, π[s] ← NULO",
    "7:  Cola Q ← cola vacía; Encolar(Q, s)",
    "8:  mientras Q no esté vacía hacer",
    "9:      u ← Desencolar(Q)",
    "10:     para cada vecino v ∈ Adj[u] hacer",
    "11:         si d[v] == ∞ entonces",
    "12:             d[v] ← d[u] + 1",
    "13:             π[v] ← u",
    "14:             Encolar(Q, v)",
    "15: retorne d, π"
]
TITULO_ALG_ES = "Búsqueda en Anchura con Registro de Predecesores (BFS)"

DECLARACOES_ES = [
    ("Contribución de los Autores:", "J.S.E. y M.S.M. concibieron la propuesta y la metodología. C.E.F. y A.P.D. implementaron los algoritmos y realizaron la validación experimental. La Dirección de TI de la SBC integró las pautas de accesibilidad."),
    ("Agradecimientos:", "Agradecemos a la comunidad de la SBC por sus valiosas contribuciones sobre accesibilidad."),
    ("Financiamiento:", "Proyecto desarrollado en el ámbito de la Sociedad Brasileña de Computación (SBC)."),
    ("Disponibilidad de Datos y Código:", "El código fuente y las herramientas están disponibles en el repositorio oficial de la SBC."),
]

APENDICE_TITULO_ES = "Apéndice: Directrices Complementarias y Documentos Adicionales"
APENDICE_TEXTO_ES = (
    "Información complementaria, detalles de rutinas analíticas y pruebas matemáticas elaboradas por los propios autores "
    "pueden organizarse en secciones de apéndice. Para instrumentos de recolección de datos, dictámenes de comités de ética "
    "o documentos oficiales de terceros, utilice la denominación de Anexo."
)

# Textos para suporte a compatibilidade retroativa
TITULO = TITULO_PT
RESUMO = RESUMO_PT
ABSTRACT = ABSTRACT_EN
PCHAVE = PCHAVE_PT
KEYWORDS = KEYWORDS_EN
SHORTTITLE = SHORTTITLE_PT
SECOES = SECOES_PT
LEGENDA_FIG1 = LEGENDA_FIG1_PT
LEGENDA_FIG2 = LEGENDA_FIG2_PT
LEGENDA_FIG3 = LEGENDA_FIG2_PT
LEGENDA_TAB1 = LEGENDA_TAB1_PT
TABELA = TABELA_MATRIZ_PT
DECL_TITULO = "Declarações Obrigatórias e Ética"
DECLARACOES = [((k, k), v) for k, v in DECLARACOES_PT]
REF_TITULO = "Referências"
ENCHIMENTO = ""
ITENS_MARCA = [(it, 0) for it in ITENS_CONTRASTE_PT]
ITENS_NUMERO = [it for it, _ in ITENS_MATRIZ_PT]
TEXTO_ANTES_NUMERADA = ""
TEXTO_ANTES_FORMULA = ""
TEXTO_APOS_FORMULA = ""
TEXTO_CITACOES = ""
TEXTO_APOS_FIGURAS = ""
