# Manual Definitivo do Autor — SBCArt
**Sociedade Brasileira de Computação (SBC)**  
*Diretoria de Tecnologia da Informação (DTI/SBC)*  

---

## 1. Apresentação e Boas-Vindas

Prezado(a) Autor(a),

Seja bem-vindo(a) ao **SBCArt**, o padrão oficial unificado de publicação científica da **Sociedade Brasileira de Computação (SBC)**. O SBCArt é utilizado em todos os anais de eventos (CSBC, SBSeg, SBBD, IHC, ERs, SBRC, etc.), simpósios, conferências, periódicos indexados na biblioteca digital **SBC OpenLib (SOL)** e submissões gerenciadas pela plataforma **JEMS3**.

O SBCArt foi concebido para transformar a produção científica nacional em uma referência mundial de **Acessibilidade Digital**, **Modernidade Tipográfica** e **Eficiência Editorial**. Este manual tem como objetivo orientar autores, revisores e editores no preparo de artigos de alto rigor acadêmico que sejam plenamente usáveis e compreensíveis por qualquer pessoa, com ou sem deficiência, utilizando tecnologias assistivas modernas (como leitores de tela, ampliadores de texto, displays Braille e navegação por teclado).

---

## 2. Escolha do Ambiente de Autoria: LaTeX vs. Microsoft Word

O SBCArt foi projetado para oferecer **100% de paridade visual e funcional** entre dois ambientes de autoria:

| Recurso | LaTeX (`latex/SBCArt.cls`) | Microsoft Word (`docx/SBCArt.docx`) |
| :--- | :--- | :--- |
| **Público-alvo** | Pesquisadores habituados a código, equações e BibTeX | Autores habituados a edição visual WYSIWYG |
| **Motor / Formato** | pdfLaTeX (TeX Live 2023+ recomendado) | Microsoft Word 2016+, Office 365, LibreOffice |
| **Acessibilidade de Imagens** | Macros `\figuraacessivel` e `\accessiblefigure` com hover | Painel "Editar Texto Alt..." nativo do Word |
| **Múltiplas Figuras (Subfiguras)** | `minipage` acessível ou pacote `subcaption` | Tabelas invisíveis ou painéis com texto alt individual |
| **Tabelas Flexíveis / Largura Total** | `tabularx`, `adjustbox`, `table*` e `booktabs` | Tabelas nativas com cabeçalho repetido e auto-ajuste |
| **Pseudocódigo / Algoritmos** | `algorithm` + `algpseudocode` (numeração de linhas) | Estilo `SBCAlgoritmo` (fonte monoespaçada e fundo claro) |
| **Metadados JEMS3 / SOL** | Injetados nativamente no cabeçalho PDF (XMP / PDF/UA) | Requer injeção pós-PDF via `tools/metadados-docx.py` |
| **Matemática Assistiva** | Leitura fonética via `axessibility` | Equações nativas do Word (OMML/MathML) |
| **Compilação / Geração** | Ultrarrápida (<1s via pdfLaTeX, ideal para Overleaf) | Salvamento padrão do Word |

Ambos os ecossistemas atendem integralmente à legislação nacional e internacional. Escolha o ambiente com o qual você e seus coautores se sintam mais produtivos.

---

## 3. Matriz de Variações Parametrizada

O SBCArt unifica todas as variações editoriais em um único modelo paramétrico.

### 3.1 Sintaxe no LaTeX
No preâmbulo do seu arquivo `.tex`, configure as opções na chamada da classe `\documentclass`:

```latex
\documentclass[autoresTradicional]{SBCArt}
```

O modelo aceita opções em **Português** e **Inglês** de forma intercambiável:

1. **Layout de Colunas**:
   - `onecolumn`, `singlecolumn` ou `umacoluna` (*Padrão recomendado para acessibilidade*): Diagramação em coluna simples (largura de texto de 17,5 cm). Elimina quebras de fluxo, facilita a ampliação em telas pequenas e leitura contínua por sintetizadores de voz.
   - `twocolumn` ou `duascolunas`: Diagramação clássica em duas colunas (largura de coluna de 8,0 cm e separador de 0,8 cm). Elementos largos que precisam cruzar as duas colunas devem usar `figure*` e `table*`.

2. **Modalidade de Avaliação por Pares**:
   - `singleblind`, `notblind` ou `aberto` (*Padrão*): Artigo aberto com nomes dos autores, filiações, e-mails, badges ORCID interativos, agradecimentos e financiamentos visíveis.
   - `doubleblind`, `blind`, `anonymous` ou `duplocego`: Submissão anônima para avaliação duplo-cega. Os nomes dos autores, filiações, e-mails, identificadores ORCID, seção de agradecimentos e notas de financiamento são suprimidos automaticamente, sendo substituídos por tarjas de anonimização sem deslocar a paginação nem quebrar referências cruzadas.

3. **Disposição dos Autores**:
   - `autoresTradicional` ou `authorsTraditional` (*Padrão e base dos exemplos*): Cada autor em sua própria linha, acompanhado de sua respectiva instituição, e-mail e link ORCID. Elimina o desacoplamento cognitivo de índices sobrescritos e proporciona leitura auditiva direta e linear por tecnologias assistivas.
   - `autoresEmLinha` ou `authorsRunIn`: Alias mantido para compatibilidade.

4. **Idioma Primário do Documento**:
   - `portuguese` ou `portugues` (*Padrão*): Hifenização e rótulos em português ("Resumo", "Figura", "Tabela", "Algoritmo", "Referências").
   - `english` ou `ingles`: Hifenização e rótulos em inglês ("Abstract", "Figure", "Table", "Algorithm", "References").
   - `spanish` ou `espanhol`: Hifenização e rótulos em espanhol ("Resumen", "Figura", "Tabla", "Algoritmo", "Referencias").

5. **Família Tipográfica**:
   - `sans` ou `semserifa` (*Padrão*): Tipografia sem serifa (Nimbus Sans / Arial), recomendada por especialistas em acessibilidade para maior legibilidade na tela.
   - `serif` ou `comserifa`: Tipografia serifada clássica (Nimbus Roman / Times New Roman).

6. **Numeração de Páginas**:
   - Desligada por padrão (*Camera-ready* final para anais de eventos e periódicos da SBC).
   - `numeropaginas`, `numeracaopaginas` ou `pagenumbers`: Exibe paginação no rodapé durante fases de rascunho ou revisão.

7. **Cores nos Hiperlinks**:
   - `colorlinks` ou `linkscomcor` (*Padrão*): Hiperlinks coloridos em azul institucional `#1051C1` com contraste 6.4:1 e sublinhado permanente.
   - `nocolorlinks` ou `semlinkscomcor`: Links monocromáticos para impressão física pura.

### 3.2 Modelos no Microsoft Word
Dentro da pasta `docx/`, você encontra modelos prontos com os estilos correspondentes pré-configurados:
- `docx/SBCArt.docx` — Coluna simples, em português, com identificação de autores;
- `docx/SBCArt_2col.docx` — Duas colunas, em português, tradicional;
- `docx/SBCArt_doubleblind.docx` — Submissão anônima em coluna simples;
- `docx/SBCArt_en.docx` — Coluna simples, em inglês;
- `docx/SBCArt_es.docx` — Coluna simples, em espanhol.

---

## 4. Título, Autores, Instituições e Identificadores ORCID

### 4.1 Declaração de Título e Título Traduzido
O título deve ser declarado no preâmbulo. Artigos em português devem fornecer a versão traduzida do título em inglês (para compor o Abstract internacional exigido pela SBC e indexadores):

```latex
% Declaração direta em Português:
\titulo{SBCArt: Diretrizes e Manual do Novo Modelo Oficial de Artigos da SBC}
\titulotraduzido{SBCArt: Guidelines and Manual for the New Official SBC Article Template}

% Ou usando comandos equivalentes em Inglês:
\title{SBCArt: Guidelines and Manual for the New Official SBC Article Template}
\translatedtitle{SBCArt: Diretrizes e Manual do Novo Modelo Oficial de Artigos da SBC}

% Cabeçalhos correntes no topo da página:
\titulocurto{Manual do Modelo SBCArt} % ou \shorttitle{...}
\autorcurto{Exemplo et al. (2026)}    % ou \shortauthor{...}
```

### 4.2 Estrutura de Autores por Linha (Nome, Instituição, E-mail e ORCID)
No modelo SBCArt, **cada autor é disposto em sua própria linha**, contendo seu nome completo em negrito, sua respectiva instituição (em itálico), seu endereço de e-mail (em fonte monoespaçada) e seu link textual ORCID:

$$\text{\textbf{Nome do Autor}} \ \text{\textendash} \ \text{\textit{Instituição}} \ \text{\textendash} \ \text{\texttt{email@dominio.edu.br}} \ \text{\textendash} \ [\text{iD: ORCID}]$$

Essa organização direta elimina a sobrecarga cognitiva de índices sobrescritos distantes e assegura leitura auditiva sequencial perfeita em tecnologias assistivas (NVDA, JAWS, VoiceOver), conforme preconizado no relatório de acessibilidade da CEIHC (Sacramento, Rodrigues e Oliveira, 2026).

### 4.3 Cadastramento de Autores no LaTeX
Cadastre cada autor separadamente usando o comando `\autor{...}` ou `\author{...}`:

```latex
\autor
  {
    first=João,
    middle=da Silva,
    last=Exemplo,
    email=joao@uniexemplo.edu.br,
    institution={UniExemplo,IMT},
    country=Brasil,
    orcid=0000-0002-1825-0097,
  }

\autor
  {
    first=Maria,
    middle=dos Santos,
    last=Modelo,
    email=maria@instmodelo.org.br,
    institution={IMT},
    country=Brasil,
    orcid=0000-0001-5109-3700,
  }

% Cadastro de siglas e nomes institucionais:
\instituicao{UniExemplo}{Universidade de Exemplo (UniExemplo)}
\instituicao{IMT}{Instituto Modelo de Tecnologia (IMT)}

% Ou com comandos em inglês:
% \institution{UniExemplo}{Example University, Example St., 0, Example City, Brazil}
```

#### Recursos Automáticos do LaTeX:
- **Identificador ORCID Textual com Hiperlink e Paridade Total**: O identificador `[iD: 0000-...]` é impresso em texto com link clicável direto para o perfil oficial (`https://orcid.org/...`) com exata paridade entre o LaTeX e o Word, sem necessidade de ícones gráficos.
- **Anonimização no Modo Duplo-Cego**: Quando a opção `doubleblind` está ativa, os blocos de autores e afiliações são suprimidos e substituídos por um aviso discreto de avaliação anônima.

---

## 5. Resumo, Abstract, Resumen e Palavras-Chave

O SBCArt suporta resumos estruturados com correspondência internacional.

### 5.1 No LaTeX
Você pode declarar os resumos no preâmbulo (via macro) ou logo após o `\maketitle` (via ambiente):

```latex
%% Método 1: Declaração via macros no preâmbulo (recomendado):
\resumo{Este artigo apresenta o novo modelo oficial de artigos da SBC...}
\palavraschave{SBCArt \sep Acessibilidade Digital \sep PDF/UA \sep JEMS3}

\abstract{This paper presents the new official article template of the SBC...}
\keywords{SBCArt \sep Digital Accessibility \sep PDF/UA \sep JEMS3}

%% Método 2: Declaração via ambientes no corpo do documento:
\begin{resumo}
Este artigo descreve a arquitetura...
\end{resumo}

\begin{abstract}
This paper describes the architecture...
\end{abstract}
```

### 5.2 Ordem dos Resumos Conforme o Idioma
1. **Artigo em Português (`portuguese`)**:
   - `\resumo` com `\palavraschave` vem primeiro;
   - `\abstract` com `\keywords` vem em seguida, acompanhado do `\titulotraduzido` em inglês.
2. **Artigo em Inglês (`english`)**:
   - `\abstract` com `\keywords` vem primeiro;
   - `\resumo` com `\palavraschave` vem em seguida, acompanhado do `\titulotraduzido` em português.
3. **Artigo em Espanhol (`spanish`)**:
   - `\resumen` com `\palabrasclave` vem primeiro;
   - `\abstract` com `\keywords` vem em seguida, acompanhado do `\titulotraduzido` em inglês.

---

## 6. Avaliação por Pares: Double-blind vs. Single-blind

O processo editorial de conferências e periódicos da SBC adota políticas estritas de revisão:

### 6.1 Modo Aberto (Single-blind)
Configurado com `\documentclass[singleblind,autoresTradicional]{SBCArt}` ou `\documentclass[autoresTradicional]{SBCArt}`:
- Todos os autores, filiações, e-mails e identificadores ORCID são visíveis;
- Agradecimentos e declaração de agências de fomento (`\funding` / `\financiamento`) são impressos normalmente.

### 6.2 Modo Anônimo (Double-blind)
Configurado com `\documentclass[doubleblind,autoresTradicional]{SBCArt}` (ou `anonymous`):
- **O que a classe oculta automaticamente**:
  - Nomes de autores, e-mails, endereços, siglas institucionais e badges ORCID;
  - Seção de Agradecimentos (`\acknowledgements` / `\agradecimentos`);
  - Seção de Financiamento (`\funding` / `\financiamento`);
  - Metadados de autoria no catálogo do PDF e pacote XMP;
  - Substitui o bloco de autoria por um aviso semântico: `[Artigo submetido para avaliação anônima (Double-blind review)]`.
- **Cuidados Obrigatórios que o Autor Deve Tomar**:
  1. **Autocitações**: Nunca escreva *"Em nosso trabalho anterior [3], propusemos..."*. Escreva *"Em trabalho prévio, Silva et al. [3] propuseram..."*.
  2. **Repositórios de Código e Dados**: Não aponte para contas pessoais no GitHub/GitLab que contenham seu nome de usuário. Utilize serviços de anonimização temporária (como *Anonymous GitHub*) ou mencione que *"os dados e códigos serão disponibilizados na versão final após o término da avaliação"*.
  3. **Títulos de Projetos Concedidos**: Não cite nomes ou códigos de bolsas de pesquisa que permitam identificar o pesquisador em bases públicas como CNPq, FAPESP ou CAPES.

---

## 7. Diagramação de Colunas: Single-column vs. Double-column

### 7.1 Single-column (`onecolumn` ou `umacoluna`) — *Recomendação Prioritária da SBC*
- **Largura da mancha**: 17,5 cm de texto contínuo;
- **Vantagens de Acessibilidade**:
  - **Fluxo Linear**: A leitura por sintetizadores de voz e displays Braille ocorre de forma estritamente sequencial, sem saltos transversais;
  - **Refluxo e Zoom**: Leitores com baixa visão que aumentam o documento para 200% ou 300% conseguem rolar verticalmente sem necessidade de rolagem horizontal;
  - **Leitura em Dispositivos Móveis**: Renderização sem cortes em tablets e smartphones.

### 7.2 Double-column (`twocolumn` ou `duascolunas`) — *Layout Clássico*
- **Largura de cada coluna**: 8,0 cm, com espaçamento intercolunar de 0,8 cm;
- **Cuidados Especiais com Elementos Flutuantes**:
  - Figuras ou tabelas que caibam em uma única coluna utilizam os ambientes padrão `\begin{figure}` e `\begin{table}`;
  - Figuras ou tabelas largas que precisam ocupar a **largura total das duas colunas** devem utilizar os ambientes com asterisco: `\begin{figure*}` e `\begin{table*}`. Flutuantes com asterisco são posicionados no topo da página subsequente pelo LaTeX.

---

## 8. Inserção de Figuras e Imagens Acessíveis

Em conformidade com a norma **ABNT NBR 17225:2024** e as diretrizes de acessibilidade da SBC, **toda imagem deve possuir texto alternativo significativo**. Imagens sem descrição causam erro proposital de compilação na classe `SBCArt.cls`.

### 8.1 Macros Canônicas com Paridade Bilíngue
O modelo disponibiliza quatro variantes da macro de figura, todas equipadas com suporte nativo a *hover tooltip* (`/TU`) para tecnologias assistivas:

```latex
% Opção 1: Sintaxe canônica em Português
\begin{figure}[htbp]
  \centering
  \figuraacessivel{Texto alternativo detalhado para leitor de tela e hover}{width=0.85\linewidth}{figuras/meu_arquivo}
  \caption{Legenda impressa no documento.}
  \label{fig:exemplo1}
\end{figure}

% Opção 2: Sintaxe canônica em Inglês
\begin{figure}[htbp]
  \centering
  \accessiblefigure{Detailed alternative text for screen reader and hover tooltip}{width=0.85\linewidth}{figuras/meu_arquivo}
  \caption{Printed caption in the document.}
  \label{fig:exemplo2}
\end{figure}

% Opção 3: Sintaxe compacta alternativa em Português (\sbcfigura[opcoes]{arquivo}{descricao})
\begin{figure}[htbp]
  \centering
  \sbcfigura[width=\linewidth]{figuras/meu_arquivo}{Texto alternativo completo da figura.}
  \caption{Legenda impressa.}
  \label{fig:exemplo3}
\end{figure}

% Opção 4: Sintaxe compacta alternativa em Inglês (\sbcimage[options]{file}{description})
\begin{figure}[htbp]
  \centering
  \sbcimage[width=\linewidth]{figuras/meu_arquivo}{Complete alternative text of the graphic.}
  \caption{Printed caption.}
  \label{fig:exemplo4}
\end{figure}
```

### 8.2 Dimensionamento e Adaptação Automática à Largura
Para garantir que a figura nunca extrapole as margens:
- **Coluna simples ou dentro da coluna**: Use `width=\linewidth` ou frações como `width=0.8\linewidth`.
- **Adaptável ao contexto**: O uso de `\linewidth` ajusta a imagem automaticamente tanto em coluna simples (17,5 cm) quanto dentro de uma coluna em layout duplo (8,0 cm).
- **Proporção e Altura Máxima**: Para evitar que figuras muito altas estourem a página verticalmente, combine largura e altura com proporção travada:
  ```latex
  {width=0.85\linewidth, height=8cm, keepaspectratio}
  ```

### 8.3 Múltiplas Figuras Juntas (Subfiguras e Painéis Lado a Lado)
Quando você precisa exibir duas ou mais figuras comparativas lado a lado, é essencial que **cada subfigura tenha seu próprio texto alternativo individual**, além da legenda geral do conjunto.

#### Método 1: Usando `minipage` (100% universal e ultra-otimizado para Overleaf)
O uso de `minipage` não requer pacotes extras e funciona instantaneamente em qualquer compilador:

```latex
\begin{figure}[htbp]
  \centering
  % Primeira subfigura (48% da largura)
  \begin{minipage}[b]{0.48\linewidth}
    \centering
    \figuraacessivel{Gráfico de dispersão do Algoritmo A mostrando convergência rápida aos 50 ciclos.}{width=\linewidth}{figuras/grafico_a}
    \caption*{(a) Desempenho do Algoritmo A}
    \label{fig:sub_a}
  \end{minipage}
  \hfill
  % Segunda subfigura (48% da largura)
  \begin{minipage}[b]{0.48\linewidth}
    \centering
    \figuraacessivel{Gráfico de dispersão do Algoritmo B mostrando oscilações até atingir convergência aos 120 ciclos.}{width=\linewidth}{figuras/grafico_b}
    \caption*{(b) Desempenho do Algoritmo B}
    \label{fig:sub_b}
  \end{minipage}
  \caption{Comparação experimental entre os Algoritmos A e B: (a) rápida convergência de A; (b) oscilações transitórias de B.}
  \label{fig:comparacao_algoritmos}
\end{figure}
```

#### Método 2: Usando o pacote `subcaption`
Se você preferir numeração automática `(a)` e `(b)` gerenciada pelo LaTeX, adicione `\usepackage{subcaption}` no preâmbulo:

```latex
\begin{figure}[htbp]
  \centering
  \begin{subfigure}[b]{0.48\linewidth}
    \centering
    \figuraacessivel{Arquitetura do nó mestre com escalonador de tarefas e monitor de memória.}{width=\linewidth}{figuras/no_mestre}
    \caption{Componentes do Nó Mestre}
    \label{fig:mestre}
  \end{subfigure}
  \hfill
  \begin{subfigure}[b]{0.48\linewidth}
    \centering
    \figuraacessivel{Arquitetura do nó operário executando contêineres de cálculo vetorial.}{width=\linewidth}{figuras/no_operario}
    \caption{Componentes do Nó Operário}
    \label{fig:operario}
  \end{subfigure}
  \caption{Arquitetura distribuída do cluster computacional proposto.}
  \label{fig:cluster}
\end{figure}
```

### 8.4 Redundância Multicanal em Gráficos
Pessoas com daltonismo (protanopia, deuteranopia, tritanopia ou acromatopsia) não conseguem distinguir séries baseadas unicamente em matizes de cor. Toda distinção visual em gráficos deve ter **redundância multicanal**:
1. **Canal de Cor**: Paleta com alto contraste (ex.: *Viridis*, *ColorBrewer* ou tons saturados distintos);
2. **Canal de Estilo de Linha**: Linhas contínuas, tracejadas (*dashed*), pontilhadas (*dotted*) ou traço-ponto;
3. **Canal de Marcador Geométrico**: Símbolos distintos em cada série (círculos $\bullet$, quadrados $\blacksquare$, triângulos $\blacktriangle$, losangos $\blacklozenge$);
4. **Rotulagem Direta**: Sempre que viável, coloque o rótulo do dado próximo à curva, evitando que o usuário precise alternar entre o gráfico e uma legenda distante.

---

## 9. Tabelas Acessíveis e Redimensionamento

Tabelas devem ser estruturadas exclusivamente para dados tabulares, jamais para diagramação de layout.

### 9.1 Regras de Acessibilidade para Tabelas
- **Cabeçalhos Semânticos**: A primeira linha deve conter as células de cabeçalho destacadas (`\textbf{...}`). Leitores de tela associam cada célula de dados ao seu cabeçalho correspondente.
- **Linhas Horizontais Claras (`booktabs`)**: Utilize `\toprule` no topo, `\midrule` após os cabeçalhos e `\bottomrule` no rodapé.
- **Proibição de Linhas Verticais**: O SBCArt proíbe o uso de linhas verticais `|` no alinhamento das colunas (use `{llr}`, nunca `{|l|l|r|}`). Linhas verticais poluem o visual e prejudicam pessoas com baixa visão ou dislexia.
- **Alinhamento Numérico**: Números devem ser alinhados à direita (`r`) para manter casas decimais e ordens de grandeza alinhadas verticalmente.

### 9.2 Tabela Padrão (Largura Natural)
```latex
\begin{table}[htbp]
  \caption{Métricas de desempenho dos modelos avaliados.}
  \label{tab:desempenho}
  \centering
  \begin{tabular}{llrr}
    \toprule
    \textbf{Modelo} & \textbf{Paradigma} & \textbf{Acurácia (\%)} & \textbf{Tempo (ms)} \\
    \midrule
    SBC-Linear      & Heurístico         & 94,8                   & 12,4                \\
    SBC-DeepNet     & Neural             & 98,2                   & 45,8                \\
    \bottomrule
  \end{tabular}
\end{table}
```

### 9.3 Tabela com Adaptação Automática à Largura do Texto (`tabularx`)
Quando uma tabela contém descrições textuais longas e precisa preencher exatamente a largura da página sem estourar as margens, utilize o pacote `tabularx` com colunas do tipo `X` (que calculam a quebra de texto automaticamente):

```latex
% No preâmbulo: \usepackage{tabularx}
\begin{table}[htbp]
  \caption{Comparativo detalhado das abordagens arquiteturais propostas.}
  \label{tab:comparativo}
  \centering
  \begin{tabularx}{\linewidth}{lXrr}
    \toprule
    \textbf{Método} & \textbf{Descrição Funcional e Características de Acesso} & \textbf{Complexidade} & \textbf{Score} \\
    \midrule
    Tradicional     & Utiliza índices sobrescritos acoplados com números de rodapé distantes. & $O(n^2)$ & 4.2 \\
    SBCArt Linear   & Posiciona autores, instituições e links em linha direta sequencial acessível. & $O(n)$ & 9.8 \\
    \bottomrule
  \end{tabularx}
\end{table}
```

### 9.4 Redimensionamento com `adjustbox` ou `\resizebox`
Quando uma tabela técnica possui muitas colunas numéricas que excedem levemente a largura da coluna, você pode ajustar o bloco:

```latex
% Usando adjustbox (preâmbulo: \usepackage{adjustbox}):
\begin{table}[htbp]
  \caption{Matriz consolidada de benchmarks.}
  \label{tab:benchmark}
  \centering
  \begin{adjustbox}{width=\linewidth}
  \begin{tabular}{lcccccc}
    \toprule
    \textbf{Caso de Teste} & \textbf{T1} & \textbf{T2} & \textbf{T3} & \textbf{T4} & \textbf{T5} & \textbf{Média} \\
    \midrule
    Cenário Alfa & 12,3 & 14,1 & 11,8 & 12,0 & 13,5 & 12,74 \\
    Cenário Beta & 45,0 & 42,8 & 44,1 & 43,9 & 46,2 & 44,40 \\
    \bottomrule
  \end{tabular}
  \end{adjustbox}
\end{table}
```

> **Atenção à Acessibilidade**: Não reduza a tabela excessivamente (fontes aparentes abaixo de 8pt tornam-se ilegíveis para pessoas com baixa visão). Se a tabela for muito ampla no modo de duas colunas, prefira torná-la de largura total com `\begin{table*} ... \end{table*}` em vez de encolhê-la.

---

## 10. Pseudocódigo e Algoritmos Acessíveis

O SBCArt carrega nativamente os pacotes `algorithm` e `algpseudocode`, configurados para garantir compatibilidade com sintetizadores de voz e compilação rápida.

### 10.1 Exemplo Completo de Algoritmo Estruturado
```latex
\begin{algorithm}[htbp]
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

### 10.2 Boas Práticas para Pseudocódigo
- **Numeração de Linhas (`[1]`)**: Sempre habilite a numeração de linhas para que você possa citar instruções exatas no texto (ex.: *"conforme verificado na linha 7 do Algoritmo~\ref{alg:bfs}"*).
- **Entradas e Saídas Claras**: Use sempre `\Require` (Entrada) e `\Ensure` (Saída).
- **Sem Símbolos Gráficos Obscuros**: Utilize palavras legíveis ou operadores matemáticos padronizados para que softwares leitores de tela os pronunciem corretamente.

---

## 11. URLs, Links e Hiperlinks Acessíveis

### 11.1 A Regra de Ouro da Acessibilidade em Hiperlinks
A norma **ABNT NBR 17225** e o Critério de Sucesso 2.4.4 da **WCAG 2.2** (*Propósito do Link em Contexto*) determinam:

> **PROIBIDO**: Nunca crie hiperlinks com textos genéricos ou desprovidos de sentido isolado, como:
> - ❌ *"clique aqui"*
> - ❌ *"neste link"*
> - ❌ *"acesse"*
> - ❌ *"saiba mais"*
> - ❌ Uma URL crua no meio da frase como *"veja em https://sol.sbc.org.br como fazer"*

> **OBRIGATÓRIO**: O texto do link deve descrever claramente o **destino e o conteúdo** da página apontada:
> - ✔️ *"Consulte o catálogo da \href{https://sol.sbc.org.br}{SBC OpenLib (SOL)} para maiores detalhes."*
> - ✔️ *"O código-fonte e dados abertos foram depositados no \href{https://zenodo.org}{repositório Zenodo}."*

### 11.2 Por Que Isso é Vital para Pessoas Cegas?
Softwares leitores de tela (como NVDA, JAWS e VoiceOver) possuem teclas de atalho que abrem a **Lista de Hiperlinks da Página** (ex.: `Insert + F7` no NVDA). Usuários com deficiência visual costumam navegar pelo documento saltando apenas de link em link. Se o seu artigo tiver dez links com o texto *"clique aqui"*, a pessoa cega ouvirá apenas *"clique aqui, clique aqui, clique aqui"*, sem saber para onde nenhum deles aponta.

### 11.3 URLs Longas e Quebra de Linha
Para endereços em notas de rodapé ou nas referências bibliográficas, use o comando `\url{...}`:
```latex
\footnote{Disponível no portal da biblioteca: \url{https://sol.sbc.org.br/index.php/anais}}
```
O pacote `hyperref` do SBCArt ajusta as quebras de linha para que a URL nunca transpasse a margem direita da página.

### 11.4 Sublinhado Permanente
Em conformidade com a WCAG 2.2 (Critério 1.4.1 — *Uso da Cor*), links no SBCArt não dependem apenas da cor azul (`#1051C1`), mas possuem **sublinhado permanente** (`\uline`), permitindo que pessoas daltônicas ou monocromáticas identifiquem a interatividade imediatamente.

---

## 12. Seções Pós-Texto: Contribuições, Agradecimentos e Financiamento

O SBCArt introduz declarações estruturadas para atender às normas internacionais de ciência aberta (taxonomia CRediT):

```latex
%% Declarações no Preâmbulo:
\contribuicoes{J.S.E. concebeu o modelo e a metodologia. M.S.M. e C.E.F. conduziram os experimentos. A.P.D. realizou a revisão do manuscrito.}
% Ou em inglês: \authorcontributions{...}

\agradecimentos{Agradecemos ao Comitê de Acessibilidade da SBC pelo suporte técnico.}
% Ou em inglês: \acknowledgements{...}

\financiamento{Este trabalho foi financiado pela CAPES (Código de Financiamento 001) e pelo CNPq (Processo 300000/2026-0).}
% Ou em inglês: \funding{...}

\disponibilidadedados{Os dados experimentais e scripts de validação estão disponíveis sob licença aberta no repositório Zenodo.}
% Ou em inglês: \dataavailability{...}
```

### Comportamento no Modo Duplo-Cego:
Quando a opção `doubleblind` estiver ativada, os campos `\agradecimentos` e `\financiamento` são **ocultados automaticamente**, evitando vazamento inadvertido de identidade durante a fase de revisão por pares.

---

## 13. Apêndices e Anexos

O SBCArt fornece comandos semânticos para inclusão de material suplementar ao final do artigo:

```latex
%% Para incluir Apêndices (material complementar elaborado pelos PRÓPRIOS autores):
\apendice % ou \appendix
\section{Demonstração Formal dos Teoremas}
Apresentamos aqui as provas analíticas de convergência assintótica...

\section{Configuração Detalhada do Ambiente Experimental}
Listagem de parâmetros de hardware e versões das bibliotecas utilizadas...

%% Para incluir Anexos (documentos de TERCEIROS ou fontes externas):
\anexo
\section{Termo de Consentimento Livre e Esclarecido (TCLE)}
Transcrição integral do formulário submetido ao Comitê de Ética em Pesquisa...
```

- **Diferença Conceitual**:
  - **Apêndice (`\apendice`)**: Elaborado pelo próprio autor do artigo (ex.: códigos-fonte estendidos, demonstrações matemáticas longas, tabelas secundárias);
  - **Anexo (`\anexo`)**: Documento não elaborado pelo autor (ex.: certidões, formulários de ética, leis, questionários oficiais de terceiros).

---

## 14. Identidade Visual Institucional da SBC e Princípios de Design

O modelo SBCArt foi concebido integrando de forma autêntica o Manual de Usos da Marca da SBC e as diretrizes do relatório de acessibilidade da Comissão Especial de Interação Humano-Computador (CEIHC, 2026), unindo inovação editorial e rigorosa utilidade sem onerar o tempo de compilação ou a acessibilidade digital:

### 14.1 Paleta Oficial SBC Calibrada para Acessibilidade Digital

| Elemento Visual | Referência Oficial SBC | Código Hex Calibrado | Razão de Contraste | Nível de Conformidade | Aplicação Primária no Modelo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Azul Institucional** | Process Blue C/U (`#1479BE` / `#1A79BF`) | `#1051C1` | **6.4:1** sobre branco | WCAG 2.2 AAA | Hiperlinks com sublinhado permanente, filete lateral do resumo, caixas `destaque` e `definicao`. |
| **Verde Institucional** | Pantone 3278 C/U (`#0A846C` / `#0D856C`) | `#0D856C` | **4.75:1** sobre branco | WCAG 2.2 AA | Caixas de exemplo (`exemplo`), ilustrações técnicas e segmento da régua do cabeçalho. |
| **Amarelo Institucional**| Pantone 7548 C/U (`#F5C414` / `#F6C61D`) | `#F6C61D` | Acento Visual | Identidade de Marca | Segmento da régua do cabeçalho institucional. |
| **Âmbar Alerta** | Alerta Acessível | `#D97706` | **4.8:1** sobre branco | WCAG 2.2 AA | Caixas de advertência, anonimização e aspectos éticos (`aviso` / `warning`). |
| **Cinza Escuro (Texto)** | Pantone Cool Gray 11 C/U (`#808184`) | `#6E6E6E` | **5.9:1** sobre branco | WCAG 2.2 AA | Subtítulos traduzidos, linha de licença, caixas `observacao` e segmento cinza da régua. |
| **Cinza Claro (Borda)** | Pantone Cool Gray 4 C/U (`#D1D3D4`) | `#CBD5E1` | Divisor Sutil | Conforto Visual | Filetes divisórios finos e transições estruturais. |
| **Fundo Suave** | Slate 50 | `#F8FAFC` | **> 20:1** com texto preto | WCAG 2.2 AAA | Fundo suave de baixo cansaço visual para caixas de destaque e bloco de resumo. |

> [!NOTE]
> **Racional Científico da Calibração:** O azul original da marca para mídia impressa (`#1479BE`) apresenta taxa de contraste de 3,6:1 sobre fundo branco, ficando abaixo do limiar de 4,5:1 preconizado pela WCAG AA e pela norma ABNT NBR 17225. A calibração para `#1051C1` mantém a autenticidade cromática da SBC alcançando 6,4:1 (nível AAA). De forma análoga, `#6E6E6E` garante 5,9:1 para subtítulos e metadados secundários.

### 14.2 Caixas de Destaque Semânticas Nativas
Para enfatizar conclusões, ressalvas técnicas, exemplos práticos e definições formais sem recorrer a pacotes lentos como `tcolorbox`, o SBCArt disponibiliza cinco ambientes ultraleves:

- `\begin{destaque}[Título]` / `\begin{takeaway}[Title]` (Azul SBC `#1051C1`): Conclusões centrais e mensagens fundamentais.
- `\begin{definicao}[Título]` / `\begin{definition}[Title]` (Azul SBC `#1051C1`): Definições formais, teoremas e conceitos teóricos.
- `\begin{observacao}[Título]` / `\begin{note}[Title]` (Ardósia `#475569`): Ressalvas técnicas e considerações metodológicas.
- `\begin{exemplo}[Título]` / `\begin{example}[Title]` (Verde SBC `#0D856C`): Demonstrações empíricas e casos de teste.
- `\begin{aviso}[Título]` / `\begin{warning}[Title]` (Âmbar `#D97706`): Alertas de anonimização, ética e acessibilidade.

*No Microsoft Word*, utilize os estilos correspondentes: `SBCDestaque`, `SBCDefinicao`, `SBCObservacao`, `SBCExemplo` e `SBCAviso`.

### 14.3 Régua Institucional Colorida no Cabeçalho
Abaixo da linha de licença Creative Commons CC BY 4.0 na primeira página, o modelo exibe uma elegante régua institucional com as quatro cores oficiais da SBC distribuídas de forma perfeitamente balanceada (25% cada): uma barra em azul institucional (`#1051C1`), uma barra em amarelo (`#F6C61D`), uma barra em verde (`#0D856C`) e uma barra em cinza (`#6E6E6E`), separadas por micro-espaços de 2pt. Esse toque confere distinção visual imediata com peso gráfico zero.

### 14.4 Redundância Multicanal em Gráficos
Em estrito cumprimento ao *Guia de Gráficos em Linguagem Simples* da SBC (Oliveira, Cappelli e Oliveira, 2023) e ao parecer da CEIHC (2026):
1. **Nunca dependa exclusivamente da cor** para transmitir informações ou diferenciar séries de dados.
2. Em gráficos de linhas, associe cores contrastantes a padrões de traço (contínuo, tracejado, pontilhado) e marcadores geométricos (círculos, triângulos, quadrados).
3. Insira rótulos textuais diretos sobre os pontos ou barras sempre que a mancha gráfica permitir, reduzindo o esforço cognitivo.

---

## 15. Referências Bibliográficas e Citações

O SBCArt utiliza o BibTeX com dois estilos oficiais disponibilizados na pasta `latex/`:
- `sbc.bst`: Sistema de citação autor-data da ABNT (*Padrão recomendado pela SBC*);
- `sbc-num.bst`: Sistema de citação numérico.

### 15.1 Citações no Texto
- **Citação Indireta / Entre Parênteses**: Use `\cite{chave}`:
  ```latex
  Modelos de acessibilidade foram formalizados em estudos prévios~\cite{Knuth:96,floats2014}.
  ```
  *Resultado visual*: `(Knuth, 1996; Floats, 2014)`.
- **Citação Direta / Autor no Texto**: Use `\citeonline{chave}` (ou `\textcite{chave}`):
  ```latex
  Como demonstrado por \citeonline{Knuth:96}, a tipografia digital exige...
  ```
  *Resultado visual*: `Knuth (1996)`.

### 15.2 Impressão da Bibliografia e Marcadores JEMS3
No local onde a bibliografia deve ser impressa (geralmente antes dos apêndices), utilize:
```latex
\SBCprintbibliography % ou \SBCimprimirbibliografia
```
Esse comando insere de forma invisível os delimitadores técnicos `##init_bibliography##` e `##end_bibliography##`, necessários para a extração automática de referências na plataforma JEMS3.

---

## 16. Guia de Otimização para o Overleaf

O Overleaf é a plataforma mais utilizada pela comunidade acadêmica brasileira, mas impõe limites severos de memória e tempo máximo de compilação (geralmente 1 a 2 minutos em contas gratuitas).

O SBCArt foi rigorosamente otimizado para o Overleaf:
1. **Compilador Obrigatório**: Defina sempre o compilador como **pdfLaTeX** (*Menu* $\rightarrow$ *Compiler* $\rightarrow$ *pdfLaTeX*). Não selecione LuaLaTeX ou XeLaTeX. O pdfLaTeX com fontes Type 1 vetoriais compila em menos de 1 segundo.
2. **Tipografia Pura Sem Pacotes Pesados**: O modelo utiliza fontes vetoriais Type 1 nativas e links textuais diretos, dispensando pacotes lentos baseados em TikZ ou imagens desnecessárias que causavam estouro de memória no Overleaf.
3. **Sem Warnings Cíclicos**: A classe foi depurada para não gerar referências circulares no `latexmk`, evitando ciclos repetitivos de compilação.
4. **Como Submeter o Projeto no Overleaf**:
   - Faça o download da pasta `latex/` do repositório;
   - Compacte os arquivos em um `.zip`;
   - No Overleaf, clique em **New Project** $\rightarrow$ **Upload Project**;
   - Abra o `exemplo_SBCArt.tex` e clique em **Recompile**.

---

## 17. Instruções Específicas para o Microsoft Word

Se você utiliza o Microsoft Word, utilize o modelo `docx/SBCArt.docx`:

1. **Uso Estrito dos Estilos Nomeados**:
   - `SBCAutorLinha`: Nomes dos autores por linha com nome em negrito, instituição em itálico, e-mail e identificador ORCID textual;
   - `SBCAutores`: Utilizado na tarja de avaliação duplo-cega ou cabeçalho agrupado legado;
   - `SBCInstituicoes`: Instituições em itálico (mantido para compatibilidade);
   - `SBCEmail`: Lista de e-mails em fonte monoespaçada com hiperlinks (mantido para compatibilidade);
   - `SBCLink`: Hiperlinks com cor `#1051C1` e sublinhado permanente;
   - `SBCResumo` e `SBCPalavrasChave`: Texto do Resumo e Palavras-chave com filete institucional azul e fundo suave;
   - `Heading1`, `Heading2`, `Heading3`: Títulos e subtítulos de seção numerados;
   - `SBCTexto` e `SBCTextoInicial`: Texto corrido normal (10,5pt, entrelinha 13,5pt);
   - `SBCDestaque`, `SBCDefinicao`, `SBCExemplo`, `SBCObservacao`, `SBCAviso`: Caixas de destaque semânticas;
   - `SBCAlgoritmo`: Pseudocódigo e algoritmos com fonte monoespaçada;
   - `SBCReferencia`: Itens da bibliografia.
2. **Texto Alternativo em Figuras**:
   - Clique com o botão direito na imagem $\rightarrow$ **Editar Texto Alt...** (*Edit Alt Text*);
   - Redija a descrição completa do conteúdo visual.
3. **Tabelas no Word**:
   - Ative a opção **Repetir Linhas de Cabeçalho** no menu de propriedades da tabela;
   - Não use linhas divisórias verticais;
   - Aplique o estilo `SBCLegenda` na legenda da tabela.
4. **Injeção Obrigatória de Metadados XMP**:
   - Após salvar o PDF no Word, execute no terminal:
     ```bash
     python3 tools/metadados-docx.py docx/meu_artigo.docx docx/meu_artigo.pdf
     ```
   - Isso garante a gravação correta de título, autores e tags PDF/UA para submissão no JEMS3.

---

## 18. Checklist Interativo Pré-Submissão

Antes de enviar o manuscrito final pelo sistema JEMS3, valide cada um dos seguintes itens:

- [ ] **Compilação Sem Erros**: O documento compila perfeitamente sem erros e sem avisos de referências indefinidas (`LaTeX Warning: Reference undefined`).
- [ ] **Autores e Afiliações por Linha**: Cada autor disposto em sua própria linha, acompanhado de sua respectiva instituição, e-mail e ORCID.
- [ ] **Imagens com Hover**: Todas as imagens usam `\figuraacessivel` (ou `\accessiblefigure`) com descrição textual rica.
- [ ] **Múltiplas Figuras com Alt Individual**: Subfiguras e painéis comparativos possuem descrições acessíveis individuais para cada painel.
- [ ] **Redundância Multicanal em Gráficos**: Gráficos não dependem exclusivamente da cor para distinguir curvas ou categorias (possuem traços, marcadores ou rótulos diretos).
- [ ] **Tabelas Sem Linhas Verticais**: Tabelas utilizam `booktabs`, sem linhas verticais `|`, e tabelas largas utilizam `tabularx`, `adjustbox` ou `table*`.
- [ ] **Caixas de Destaque Semânticas**: Caixas semânticas aplicadas com ambientes/estilos oficiais (`destaque`, `definicao`, `exemplo`, `observacao`, `aviso`).
- [ ] **Algoritmos Numerados**: Pseudocódigos utilizam `algorithm` e `algpseudocode` com linhas numeradas (`[1]`).
- [ ] **Links Acessíveis**: Nenhum link utiliza texto vago como "clique aqui" ou URLs descontextualizadas no texto. Todos possuem texto âncora significativo e sublinhado permanente.
- [ ] **Avaliação Duplo-Cega (se aplicável)**: A opção `doubleblind` foi ativada, e não há referências em primeira pessoa ou nomes de projetos revelados.
- [ ] **Metadados JEMS3 Atualizados**: Os campos `publicationTitle`, `publicationAcronym`, `idjems` e `publicationYear` no comando `\metadata` foram preenchidos.
- [ ] **Injeção de Metadados (se originado do Word)**: O utilitário `tools/metadados-docx.py` foi executado sobre o PDF gerado pelo Word.
- [ ] **Validação com `tools/a11y.py`**: O teste automático de acessibilidade foi executado com pontuação mínima de 9/11 a 11/11.

---

## 19. Suporte e Contato Institucional

Em caso de dúvidas técnicas, sugestões ou relatos de inconsistência no template SBCArt, entre em contato:

- **Diretoria de Tecnologia da Informação (DTI/SBC)**: [dti@sbc.org.br](mailto:dti@sbc.org.br)
- **Diretoria de Publicações da SBC**: [publicacoes@sbc.org.br](mailto:publicacoes@sbc.org.br)
- **Repositório Oficial no GitHub**: [https://github.com/sociedadebrasileiradecomputacao/SBCArt](https://github.com/sociedadebrasileiradecomputacao/SBCArt)

*A Sociedade Brasileira de Computação agradece a sua colaboração para uma ciência brasileira de excelência, universalmente acessível e inclusiva!*

