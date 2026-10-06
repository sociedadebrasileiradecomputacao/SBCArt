# SBCArt — Modelo Oficial de Artigos da Sociedade Brasileira de Computação (SBC)

**Sociedade Brasileira de Computação (SBC)**  
*Diretoria de Tecnologia da Informação (DTI/SBC)*  

---

## 1. Visão Geral e Apresentação Institucional

O **SBCArt** é o novo modelo oficial unificado para submissão e publicação de artigos científicos em todos os eventos, simpósios, conferências, periódicos e livros da **Sociedade Brasileira de Computação (SBC)**, catalogados na biblioteca digital **SBC OpenLib (SOL)** e processados pela plataforma **JEMS3**.

Desenvolvido para modernizar a infraestrutura de publicação científica brasileira, o SBCArt unifica anos de modelos legados divergentes em uma arquitetura limpa, estritamente acessível, visualmente elegante e com **100% de paridade** entre duas ferramentas de autoria:
- **LaTeX** (classe `SBCArt.cls`) — projetada para compilação ultrarrápida (<1s via pdfLaTeX) com fontes Type 1 vetoriais nativas;
- **Microsoft Word** (arquivos `.docx`) — estruturado inteiramente com base em estilos nomeados e OpenXML sem formatação manual espúria.

O modelo atende integralmente às exigências da **Lei Brasileira de Inclusão da Pessoa com Deficiência (LBI — Lei Federal nº 13.146/2015)**, às diretrizes de acessibilidade digital da **SBC**, às normas técnicas brasileiras (**ABNT NBR 17225** e **ABNT NBR 9050**) e às normas internacionais (**W3C WCAG 2.2 Níveis AA/AAA**, **ISO 14289-1 PDF/UA-1**, **US Section 508** e **Norma Europeia EN 301 549**).

### 📚 Escolha seu Formato e Consulte o Manual Dedicado

Para facilitar a consulta dos autores conforme a ferramenta de preferência, os manuais estão separados por tecnologia e idioma:

- **Para Autores LaTeX:**
  - 🇧🇷 **[Manual do Autor para LaTeX (Português)](MANUAL_LATEX.md)** — Opções da classe, preâmbulo, Overleaf, figuras com hover, tabelas e equações.
  - 🇺🇸 **[LaTeX Author Manual (English)](LATEX_MANUAL.md)** — Complete English guide for LaTeX authors.
- **Para Autores Microsoft Word (.docx):**
  - 🇧🇷 **[Manual do Autor para Word (Português)](MANUAL_WORD.md)** — Catálogo de estilos, texto alt em imagens, tabelas e injeção de metadados XMP.
  - 🇺🇸 **[Microsoft Word Author Manual (English)](WORD_MANUAL.md)** — Complete English guide for Word authors.
- **Manuais Gerais e Normas de Acessibilidade:**
  - 🇧🇷 **[Manual Geral de Acessibilidade (Português)](MANUAL_DO_AUTOR.md)** — Diretrizes completas LBI, WCAG 2.2, PDF/UA-1 e checklist.
  - 🇺🇸 **[Comprehensive Author Manual (English)](AUTHOR_MANUAL.md)** — Comprehensive guidelines, standards, and submission checklist.

---

## 2. Estrutura Modular de Diretórios

O repositório é rigorosamente organizado em pastas dedicadas, separando o ecossistema LaTeX dos modelos Word e das ferramentas de automação:

```text
sbc_template/
├── README.md                      # Manual completo de arquitetura, normas e referência técnica (este arquivo)
├── MANUAL_LATEX.md                # Manual do autor dedicado ao LaTeX (Português)
├── LATEX_MANUAL.md                # Dedicated LaTeX author manual (English)
├── MANUAL_WORD.md                 # Manual do autor dedicado ao Microsoft Word (Português)
├── WORD_MANUAL.md                 # Dedicated Microsoft Word author manual (English)
├── MANUAL_DO_AUTOR.md             # Manual geral de acessibilidade e escrita científica (Português)
├── AUTHOR_MANUAL.md               # Comprehensive accessibility & scientific writing manual (English)
├── build.sh                       # Script mestre de automação (compilação, geração DOCX e checagem a11y)
├── .gitignore                     # Filtros de exclusão para arquivos auxiliares e logs de compilação
│
├── latex/                         # Infraestrutura completa do ecossistema LaTeX
│   ├── README.md                  # Guia de início rápido na pasta LaTeX
│   ├── SBCArt.cls                 # Classe principal do template SBCArt
│   ├── bibliografia.bib           # Base bibliográfica de demonstração
│   ├── sbc.bst                    # Estilo BibTeX oficial autor-data (ABNT / SBC padrão)
│   ├── sbc-num.bst                # Estilo BibTeX oficial numérico
│   ├── exemplo_SBCArt.tex         # Artigo de exemplo canônico e manual em LaTeX (1 col, PT)
│   ├── exemplo_SBCArt_en.tex      # Exemplo e manual em língua inglesa (LaTeX, EN)
│   ├── exemplo_SBCArt_es.tex      # Exemplo e manual em língua espanhola (LaTeX, ES)
│   ├── exemplo_SBCArt_2col.tex    # Exemplo em diagramação de duas colunas (LaTeX, 2col)
│   ├── exemplo_SBCArt_doubleblind.tex # Exemplo para avaliação por pares duplo-cega (LaTeX, anônimo)
│   ├── logos/                     # Badges e ícones vetoriais
│   │   └── envelope.pdf           # Ícone de contato para correspondência
│   └── figuras/                   # Ilustrações e diagramas do modelo LaTeX (PDF)
│       ├── page-layout.pdf        # Diagrama de geometria de página A4
│       ├── graph-functions.pdf    # Gráfico com redundância de canal
│       └── xkcd_552_correlation.png # Ilustração bitmap
│
├── docx/                          # Modelos oficiais para Microsoft Word (.docx)
│   ├── README.md                  # Guia de início rápido na pasta Word
│   ├── SBCArt.docx                # Modelo principal (coluna simples, aberto, português)
│   ├── SBCArt_2col.docx           # Modelo em duas colunas (layout tradicional)
│   ├── SBCArt_doubleblind.docx    # Modelo anônimo para avaliação duplo-cega
│   ├── SBCArt_en.docx             # Modelo oficial em inglês
│   ├── SBCArt_es.docx             # Modelo oficial em espanhol
│   └── figuras/                   # Vetores e imagens para integração no Word (SVG + PNG)
│       ├── page-layout.svg        # Vetor SVG para Word 2016+ / 365
│       ├── page-layout.png        # Fallback PNG em 300 dpi
│       ├── graph-functions.svg    # Vetor SVG com redundância visual
│       ├── graph-functions.png    # Fallback PNG em 300 dpi
│       └── xkcd_552_correlation.png # Imagem rasterizada
│
└── tools/                         # Suíte de engenharia, extração de metadados e validação
    ├── construir_SBCArt.py        # Compilador de templates .docx via OpenXML direto
    ├── conteudo.py                # Repositório canônico de textos para paridade LaTeX/Word
    ├── metadados-docx.py          # Extrator e injetor de metadados JEMS3/SOL para PDFs do Word
    ├── a11y.py                    # Validador automatizado de conformidade de acessibilidade digital
    └── verificar-textos.py        # Inspetor de integridade textual e semântica cruzada
```

---

## 3. Matriz de Variações Parametrizada

O **SBCArt** elimina a necessidade de múltiplos templates independentes. Ele consolida uma matriz paramétrica abrangente que pode ser configurada diretamente na chamada da classe LaTeX ou ao selecionar o arquivo `.docx` correspondente:

| Dimensão Editorial | Opção Padrão (*Default*) | Opções Alternativas e Aliases | Sintaxe no LaTeX | Arquivo DOCX Equivalente |
| :--- | :--- | :--- | :--- | :--- |
| **Layout de Colunas** | Coluna simples (`onecolumn`) | Duas colunas (`twocolumn`, `2col`), `singlecolumn`, `1col` | `\documentclass[twocolumn]{SBCArt}` | `docx/SBCArt_2col.docx` |
| **Modalidade de Revisão**| Aberta com autores (`singleblind`, `notblind`) | Duplo-cega anônima (`doubleblind`, `blind`, `anonymous`) | `\documentclass[doubleblind]{SBCArt}` | `docx/SBCArt_doubleblind.docx` |
| **Disposição de Autores**| Autoria por linha (`autoresTradicional`, `authorsTraditional`) | Alias mantido (`autoresEmLinha`, `authorsRunIn`) | `\documentclass[autoresTradicional]{SBCArt}` | Estilo `SBCAutorLinha` |
| **Idioma Primário** | Português (`portuguese`, `brazilian`) | Inglês (`english`), Espanhol (`spanish`) | `\documentclass[english]{SBCArt}` | `docx/SBCArt_en.docx` |
| **Família Tipográfica** | Sem serifa (`sans` / Nimbus / Arial) | Serifada (`serif` / Times) | `\documentclass[serif]{SBCArt}` | Estilos com base Serif |
| **Estilo Bibliográfico**| Autor-data (`sbc.bst`) | Numérico (`sbc-num.bst`) | `bibstyle=sbc-num` em `\metadata` | Estilo SBCReferencia |
| **Numeração de Página** | Desativada (*camera-ready*) | Ativada (`numeropaginas`, `pagenumbers`) | `\documentclass[numeropaginas]{SBCArt}` | Campo de rodapé do Word |
| **Cores nos Hiperlinks**| Colorido institucional (`colorlinks`) | Monocromático (`nocolorlinks`) | `\documentclass[colorlinks]{SBCArt}` | Estilo SBCLink |

### Exemplos de Configuração Combinada em LaTeX:
```latex
% Artigo base oficial (português, coluna simples, autoria por linha):
\documentclass[autoresTradicional]{SBCArt}

% Artigo em inglês, coluna simples, avaliação duplo-cega:
\documentclass[english,onecolumn,doubleblind,autoresTradicional]{SBCArt}

% Artigo em português, duas colunas, com autores identificados:
\documentclass[portuguese,twocolumn,singleblind,autoresTradicional]{SBCArt}

% Artigo em espanhol, coluna simples, tipografia serifada:
\documentclass[spanish,serif,autoresTradicional]{SBCArt}
```

---

## 4. Marco Legal e Normas de Acessibilidade Digital

O modelo SBCArt foi projetado em estrita concordância com as legislações nacionais e normas técnicas internacionais de Tecnologia da Informação e Inclusão:

### 4.1 Legislação Nacional Brasileira
- **Lei nº 13.146/2015 (Lei Brasileira de Inclusão da Pessoa com Deficiência — LBI)**:
  - *Artigo 42*: Garante à pessoa com deficiência o direito ao acesso a produtos, formatos e canais de informação e comunicação acessíveis;
  - *Artigo 67*: Obriga editoras e instituições a disponibilizarem recursos em formatos digitais acessíveis.
- **Decreto Federal nº 5.296/2004**: Estabelece normas gerais e critérios básicos para a promoção da acessibilidade na administração pública e na difusão de serviços e tecnologias.
- **eMAG (Modelo de Acessibilidade em Governo Eletrônico — Portaria SEDGGD/ME nº 5.801/2020)**: Padrão nacional para estruturação e semântica de documentos digitais e plataformas públicas.

### 4.2 Normas Técnicas Brasileiras (ABNT)
- **ABNT NBR 17225:2024 (*Acessibilidade em Documentos Digitais — Formato PDF*)**: Define requisitos técnicos essenciais para arquivos PDF acessíveis, incluindo marcação semântica (*Tagged PDF*), descrições de imagens e ordem de leitura linear.
- **ABNT NBR 9050**: Princípios de Desenho Universal aplicados à percepção de cores, contrastes e símbolos visuais.
- **Diretrizes de Acessibilidade da SBC (2026)**: Recomendações e requisitos de acessibilidade digital adotados pela Sociedade Brasileira de Computação.

### 4.3 Padrões Internacionais
- **W3C WCAG 2.2 (Web Content Accessibility Guidelines)**: Critérios de sucesso Níveis AA e AAA para percepção, operabilidade, compreensão e robustez.
- **ISO 14289-1:2014 (PDF/UA-1 — *Universal Accessibility*)**: Norma internacional para formato de documento portável acessível.
- **ISO 32000-1 (PDF 1.7 Specification)**: Suporte a dicionários `/MarkInfo`, `/StructTreeRoot` e XMP Extension Schemas.
- **US Section 508 do Rehabilitation Act (29 U.S.C. 794d)**: Requisitos para tecnologias de informação acessíveis.
- **Norma Europeia EN 301 549**: Requisitos de acessibilidade para produtos e serviços de TIC na União Europeia.
- **W3C WAI-ARIA 1.2 e W3C MathML**: Representação semântica e leitura assistiva de componentes complexos e fórmulas matemáticas.

---

## 5. Recursos de Acessibilidade Implementados no SBCArt

### 5.1 Estrutura de Autores por Linha (Nome, Instituição, E-mail e ORCID)
No SBCArt, **cada autor é disposto em sua própria linha**, contendo seu nome completo em negrito, sua respectiva instituição (em itálico), seu endereço de e-mail (em fonte monoespaçada) e seu identificador textual ORCID interativo:

$$\text{\textbf{Nome do Autor}} \ \text{\textendash} \ \text{\textit{Instituição}} \ \text{\textendash} \ \text{\texttt{email@dominio.edu.br}} \ \text{\textendash} \ [\text{iD: ORCID}]$$

Essa organização direta elimina a sobrecarga cognitiva de índices sobrescritos remotos e assegura leitura auditiva sequencial perfeita em tecnologias assistivas (NVDA, JAWS, VoiceOver), conforme preconizado pelo relatório de acessibilidade da CEIHC (Sacramento, Rodrigues e Oliveira, 2026).

### 5.2 Identificadores ORCID Integrados e Ultraleves
Cada autor possui seu identificador ORCID registrado no preâmbulo:
```latex
\author
  {
    first=João,
    middle=da Silva,
    last=Exemplo,
    email=joao@uniexemplo.edu.br,
    institution={UniExemplo,IMT},
    country=Brasil,
    orcid=0000-0002-1825-0097,
  }
```
- **Paridade Total e Acessibilidade**: O identificador textual `[iD: 0000-...]` é renderizado como link direto para o perfil do autor (`https://orcid.org/...`) de forma idêntica no LaTeX e no Word, sem depender de imagens ou ícones adicionais;

### 5.3 Identidade Visual Oficial da SBC e Contraste Acessível
O padrão cromático do SBCArt deriva diretamente do *Manual de Usos da Identidade Visual da Sociedade Brasileira de Computação (SBC)*, com calibração digital rigorosa baseada no relatório técnico da CEIHC (Sacramento, Rodrigues e Oliveira, 2026) e na norma ABNT NBR 17225:

| Elemento | Hex | Relação de Contraste | Nível WCAG 2.2 | Aplicação Principal no Template |
| :--- | :--- | :--- | :--- | :--- |
| **Texto de Corpo** | `#000000` | **21.0:1** | AAA (Excede 7.0:1) | Máximo contraste e legibilidade de leitura. |
| **Azul Institucional SBC** | `#1051C1` | **6.4:1** | AAA / AA (Excede 4.5:1)| Hiperlinks com sublinhado permanente, filete de resumo, caixas `destaque` e `definicao`. |
| **Verde Institucional SBC**| `#0D856C` | **4.75:1** | AA (Excede 4.5:1) | Pantone 3278 C/U oficial: caixas de exemplo (`exemplo`) e segmento da régua do cabeçalho. |
| **Amarelo Institucional** | `#F6C61D` | Acento visual | Identidade Gráfica | Pantone 7548 C/U oficial: segmento da régua do cabeçalho. |
| **Âmbar de Aviso** | `#D97706` | **4.8:1** | AA (Excede 4.5:1) | Caixas de aviso editorial, ética e acessibilidade (`aviso`). |
| **Subtítulos e Metadados** | `#6E6E6E` | **5.9:1** | AA (Excede 4.5:1) | Pantone Cool Gray 11 calibrado: subtítulos traduzidos, caixas `observacao` e segmento cinza da régua. |
| **Filetes e Réguas** | `#CBD5E1` | Divisória suave | Conforto Visual | Linhas divisórias estruturais de transição. |
| **Fundo de Destaque** | `#F8FAFC` | **> 20:1** | AAA | Fundo suave de alto conforto visual das caixas semânticas e do resumo. |

**Duplo Reforço Perceptivo**: Todos os links no documento recebem sublinhado tipográfico permanente (`\uline`), cumprindo a exigência de que a cor **nunca** seja o único meio de transmitir informação ou identificar elementos clicáveis.

### 5.4 Régua Institucional Colorida no Cabeçalho
No topo da primeira página, sob a linha de licença Creative Commons CC BY 4.0, o SBCArt exibe uma elegante régua institucional com as quatro cores oficiais da SBC distribuídas de forma perfeitamente balanceada (25% cada):
$$\text{Azul (25\%)} \quad \mid \quad \text{Amarelo (25\%)} \quad \mid \quad \text{Verde (25\%)} \quad \mid \quad \text{Cinza (25\%)}$$
Essa assinatura gráfica assegura identificação institucional imediata da SBC sem o custo computacional ou de acessibilidade de carregar imagens externas no cabeçalho.

### 5.5 Imagens com Hover Tooltip e Texto Alternativo Obrigatório
No SBCArt, todas as figuras devem ser inseridas exclusivamente pelo comando semântico `\figuraacessivel`:
```latex
\figuraacessivel{Descrição textual rica da imagem}{largura}{arquivo}
```

- **Verificação Fatal em Compilação**: Se o autor tentar passar uma descrição vazia (`{}`), o compilador interrompe o processo emitindo um erro explícito `Figura sem texto alternativo`, impedindo a produção de PDFs inacessíveis.
- **Hover Tooltip Interativo (`/TU`)**: Em visualizadores de PDF modernos (Adobe Acrobat, PDF-XChange, navegadores web), quando o usuário repousa o cursor do mouse sobre a imagem, uma janela flutuante (*hover popup*) exibe instantaneamente o texto alternativo da figura.
- **Leitores de Tela**: O leitor de tela anuncia a figura utilizando a anotação `/TU` e o atributo de acessibilidade como etiqueta verbal da imagem.

### 5.6 Gráficos com Redundância Multicanal
O modelo instrui e exemplifica que gráficos de dados nunca devem codificar séries apenas por cor. É mandatória a aplicação de:
1. Traços distintos (linhas sólidas, tracejadas, pontilhadas);
2. Marcadores geométricos diferenciados em cada série (círculos, triângulos, quadrados);
3. Rótulos textuais diretos sobre as linhas ou barras sempre que o espaço permitir.

### 5.7 Algoritmos e Pseudocódigo Acessível
O modelo inclui suporte nativo aos pacotes `algorithm` e `algpseudocode` (`algorithmicx`), configurados com desempenho imediato (sem sobrecarga de compilação):
- **Tradução Automática de Termos**: Rótulos `Algoritmo`, `Entrada:`, `Saída:` são localizados dinamicamente de acordo com o idioma (`portuguese`, `english` ou `spanish`);
- **Numeração de Linhas Explícita**: Permite que leitores de tela e tecnologias assistivas identifiquem a sequência exata de execução dos passos;
- **Palavras-chave Estruturadas**: Uso de comandos semânticos (`\ForAll`, `\While`, `\If`, `\Call`, `\Return`).

Exemplo prático de Algoritmo em Pseudocódigo (Busca em Largura — BFS):
```latex
\begin{algorithm}[H]
  \caption{Busca em Largura com Gravação de Predecessores (BFS)}\label{alg:bfs}
  \begin{algorithmic}[1]
    \Require Grafo $G = (V, E)$, vértice raiz $s \in V$
    \Ensure Vetor de distâncias $d$ e árvore de predecessores $\pi$
    \Statex \Comment{\emph{Inicialização de distâncias e predecessores}}
    \ForAll{$v \in V \setminus \{s\}$}
      \State $d[v] \gets \infty$, $\pi[v] \gets \text{NULO}$
    \EndFor
    \State $d[s] \gets 0$, $\pi[s] \gets \text{NULO}$
    \State $Q \gets \text{fila vazia}$; \Call{Enfileirar}{$Q, s$}
    \While{$Q$ não estiver vazia}
      \State $u \gets$ \Call{Desenfileirar}{$Q$}
      \ForAll{vizinho $v \in \text{Adj}[u]$}
        \If{$d[v] = \infty$}
          \State $d[v] \gets d[u] + 1$
          \State $\pi[v] \gets u$
          \State \Call{Enfileirar}{$Q, v$}
        \EndIf
      \EndFor
    \EndWhile
    \State \Return $d, \pi$
  \end{algorithmic}
\end{algorithm}
```

### 5.8 Fórmulas Matemáticas Assistivas
Fórmulas matemáticas compiladas incorporam anotações de acessibilidade via pacote `axessibility` com `accsupp`, gerando anotações `ActualText` legíveis por softwares de leitura de tela para sintetizar expressões como:
$$E = m c^2 + \int_{0}^{\infty} \psi(x) \, dx$$

### 5.9 Marcação de Idioma Estrangeiro
Trechos ou termos em línguas estrangeiras (ex.: citações em inglês dentro de artigo em português) devem ser encapsulados com `\foreignlanguage{english}{...}` para alternar dinamicamente a pronúncia dos sintetizadores de voz.

### 5.10 Design Editorial Moderno e Caixas de Destaque Semânticas
O modelo incorpora inovações de diagramação editorial de alto padrão, combinando apuro visual com rigorosa utilidade e acessibilidade:
- **Banner Editorial no Topo da Página 1**: Apresenta a identificação da publicação à esquerda, o selo `SBC OpenLib • Acesso Aberto` à direita, a licença CC-BY 4.0 hiperlinkada e a régua colorida institucional SBC balanceada em quatro cores (Azul, Amarelo, Verde e Cinza);
- **Bloco de Resumo Institucional**: Moldura estilizada com filete vertical em azul SBC de 2.5pt e fundo suave em cinza-gelo (`#F8FAFC`, contraste com o texto preto > 20:1, atendendo ao nível AAA da WCAG 2.2);
- **Caixas de Destaque Semânticas**: Ambientes nativos de alta performance (`destaque`, `definicao`, `observacao`, `exemplo`, `aviso`, com aliases `takeaway`, `definition`, `note`, `example`, `warning`) para realçar mensagens centrais, definições, advertências e casos de uso sem a sobrecarga de pacotes pesados como `tcolorbox`;
- **Paridade Total no Word**: Estilos equivalentes (`SBCResumo`, `SBCDestaque`, `SBCDefinicao`, `SBCObservacao`, `SBCExemplo`, `SBCAviso`) integrados nativamente aos arquivos `.docx` através de bordas e sombreamento OpenXML.

---

## 6. Interoperabilidade com JEMS3 e SBC OpenLib (SOL)

O SBCArt foi meticulosamente adaptado aos sistemas de ingestão e indexação automática da SBC:

1. **Validação de Template (`templateVersion`)**:
   - O campo `templateVersion = "1.0"` é gravado no esquema de metadados XMP, garantindo aprovação imediata no validador do JEMS3.
2. **Recorte Automático de Referências**:
   - Marcadores semânticos invisíveis (`##init_bibliography##` e `##end_bibliography##`) impressos a 0,1pt em branco delimitam a bibliografia, permitindo que a rotina de parser do JEMS3 extraia e indexe a lista de referências perfeitamente.
3. **Pacote de 15 Metadados XMP Embutidos**:
   - `titleOrig`, `titleEn`, `abstractOrig`, `abstractEn`, `keywordsOrig`, `keywordsEn`, `authorListFirstName`, `authorListMiddleName`, `authorListLastName`, `authorAffiliation`, `authorEmail`, `authorCountry`, `orcid`, `idjems`, `language`.
4. **Exibição do Título do Artigo na Janela**:
   - O PDF gerado ativa o parâmetro `/DisplayDocTitle true`, fazendo com que os visualizadores exibam o título do artigo em vez do nome do arquivo (requisito essencial da ISO 14289-1).

---

## 7. Instruções Passo a Passo para Autores

### 7.1 Escrevendo no Overleaf
1. Crie um novo projeto no [Overleaf](https://www.overleaf.com) e faça o upload do conteúdo da pasta `latex/`;
2. No menu do Overleaf (canto superior esquerdo), selecione:
   - **Compiler**: `pdfLaTeX`
   - **TeX Live version**: `2023` ou mais recente
   - **Main document**: `exemplo_SBCArt.tex` (ou renomeie para seu arquivo principal)
3. Preencha os campos `\title`, `\metadata`, `\author`, `\institution`, `\resumo` e `\abstract`;
4. Redija seu trabalho utilizando `\figuraacessivel` para todas as imagens.

### 7.2 Compilação Local via Terminal (TeX Live / MiKTeX)
Para compilar seu documento manualmente com resolução de citações e referências cruzadas:
```bash
cd latex
pdflatex -interaction=nonstopmode meu_artigo.tex
bibtex meu_artigo
pdflatex -interaction=nonstopmode meu_artigo.tex
pdflatex -interaction=nonstopmode meu_artigo.tex
```

### 7.3 Escrevendo no Microsoft Word (.docx)
1. Abra um dos modelos na pasta `docx/` (ex.: `docx/SBCArt.docx`);
2. **Regra de Ouro**: Redija aplicando estritamente os estilos da galeria de estilos (`SBCTitulo`, `SBCAutores`, `SBCResumo`, `SBCTextoInicial`, `SBCTexto`, `Heading 1`, `Heading 2`, `Heading 3`, `SBCLista`, `SBCAlgoritmo`, `SBCReferencia`). **Não formate manualmente fontes, tamanhos ou espaçamentos pela barra de ferramentas**;
3. Para figuras, clique com o botão direito na imagem, vá em *Editar Texto Alt* e forneça uma descrição significativa para tecnologias assistivas;
4. Ao salvar ou exportar para PDF, os metadados do documento podem ser descartados pelo sistema operacional (especialmente no macOS via Quartz). **Execute o utilitário de injeção de metadados**:
```bash
python3 tools/metadados-docx.py docx/SBCArt.docx meu_artigo.pdf
```

---

## 8. Suíte de Ferramentas e Automação

O diretório `tools/` oferece utilitários em Python para garantir conformidade e qualidade:

### 8.1 Script Mestre `build.sh`
Executa o fluxo completo do repositório em um comando:
```bash
./build.sh
```
1. Gera todos os 5 modelos Word `.docx` diretamente via OpenXML;
2. Compila todos os 5 documentos de exemplo LaTeX com `pdflatex` + `bibtex`;
3. Executa a checagem automática de acessibilidade em cada PDF gerado.

### 8.2 Validador de Acessibilidade Digital (`tools/a11y.py`)
Inspeciona as propriedades de acessibilidade e estrutura de um arquivo PDF:
```bash
python3 tools/a11y.py latex/exemplo_SBCArt.pdf
```
Saída esperada:
- PDF marcado (*Tagged PDF*)
- Idioma do documento (`pt-BR`, `en`, `es`)
- Título nos metadados
- `/DisplayDocTitle` ativado
- Fontes embutidas e com mapeamento ToUnicode
- Textos alternativos (`/Alt` e `/TU`)
- Identificador de conformidade PDF/UA-1

### 8.3 Injetor de Metadados Word (`tools/metadados-docx.py`)
Lê a árvore OpenXML de um `.docx`, extrai os estilos estruturados e grava no PDF os 15 metadados oficiais do JEMS3/SOL:
```bash
python3 tools/metadados-docx.py docx/meu_artigo.docx meu_artigo.pdf -o meu_artigo_final.pdf
```

---

## 9. Perguntas Frequentes (FAQ) & Solução de Problemas

#### P: Por que usar pdfLaTeX em vez de LuaLaTeX ou XeLaTeX?
**R:** A classe `SBCArt.cls` foi otimizada para compilação rápida em contas gratuitas do Overleaf (<1s com fontes Type 1 `txfonts`). Motores como LuaLaTeX ou XeLaTeX carregam fontes OpenType com tempo de compilação 5x a 10x superior, frequentemente atingindo o tempo limite (*timeout*) do Overleaf.

#### P: O que fazer se o compilador emitir `Figura sem texto alternativo`?
**R:** O comando `\figuraacessivel` exige o primeiro argumento preenchido com uma descrição significativa da imagem para tecnologias assistivas. Forneça o texto explicativo no primeiro parâmetro.

#### P: Como suprimir a identificação dos autores para revisão duplo-cega?
**R:** Basta declarar `\documentclass[doubleblind,autoresTradicional]{SBCArt}` no LaTeX ou utilizar o arquivo `docx/SBCArt_doubleblind.docx`. O modelo substituirá automaticamente o bloco de autoria por um aviso formal padronizado, removerá agradecimentos e limpará os metadados XMP de autoria. Para a versão final (*camera-ready*), basta usar `\documentclass[autoresTradicional]{SBCArt}` (removendo a opção `doubleblind`).

#### P: Onde encontro suporte e como reportar melhorias?
**R:** Abra uma *Issue* no repositório oficial da SBC no GitHub ou entre em contato com a Diretoria de Tecnologia da Informação (DTI/SBC).

---

## 10. Licença e Créditos

O modelo **SBCArt** é desenvolvido e mantido pela **Sociedade Brasileira de Computação (SBC)** e disponibilizado sob a licença [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

**Agradecimentos Institucionais:**
- Diretoria da Sociedade Brasileira de Computação (SBC)
- Diretoria de Tecnologia da Informação (DTI/SBC)
