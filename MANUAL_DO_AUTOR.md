# Manual Definitivo do Autor — SBCArt
**Sociedade Brasileira de Computação (SBC)**  
*Diretoria de Tecnologia da Informação (DTI/SBC)*  

---

## 1. Apresentação e Boas-Vindas

Prezado(a) Autor(a),

Seja bem-vindo(a) ao **SBCArt**, o padrão oficial de publicação científica da Sociedade Brasileira de Computação (SBC). O SBCArt é utilizado em todos os anais de eventos (CSBC, SBSeg, SBBD, IHC, ERs, etc.), periódicos indexados na **SBC OpenLib (SOL)** e submissões gerenciadas pelo sistema **JEMS3**.

O SBCArt foi concebido para transformar a produção científica nacional em uma referência mundial de **Acessibilidade Digital**, **Modernidade Tipográfica** e **Eficiência Editorial**. Este manual tem como objetivo orientar você, autor(a) ou revisor(a), no preparo de artigos de alto rigor acadêmico que sejam plenamente usáveis e compreensíveis por qualquer pessoa, com ou sem deficiência, utilizando tecnologias assistivas modernas (como leitores de tela, ampliadores de texto e linhas braille).

---

## 2. Escolha do Ambiente de Autoria: LaTeX vs. Microsoft Word

O SBCArt foi projetado para oferecer **100% de paridade visual e funcional** entre duas ferramentas:

| Recurso | LaTeX (`latex/SBCArt.cls`) | Microsoft Word (`docx/SBCArt.docx`) |
| :--- | :--- | :--- |
| **Público-alvo** | Pesquisadores habituados a código e equações | Autores habituados a edição WYSIWYG |
| **Motor / Formato** | pdfLaTeX (TeX Live 2023+ recomendado) | Microsoft Word 2016+, Office 365, LibreOffice |
| **Acessibilidade de Imagens** | Macro obrigatória `\figuraacessivel` com hover | Texto alternativo no menu do Word |
| **Metadados JEMS3/SOL** | Injetados nativamente no cabeçalho PDF | Requer injeção pós-PDF via `tools/metadados-docx.py` |
| **Algoritmos / Código** | `algorithm` + `algpseudocode` | Estilo `SBCAlgoritmo` com numeração e fundo |
| **Matemática Assistiva** | Leitura fonética via `axessibility` | Equações nativas do Word (OMML/MathML) |
| **Compilação** | Ultrarrápida (<1s via pdfLaTeX) | Salvamento padrão do Word |

Ambos os ecossistemas atendem integralmente à legislação e aos padrões normativos. Escolha o ambiente com o qual você e seus coautores se sintam mais produtivos.

---

## 3. Matriz de Variações Parametrizada

O SBCArt unifica todas as variações editoriais em um único modelo paramétrico.

### 3.1 Sintaxe no LaTeX
No preâmbulo do seu arquivo `.tex`, configure as opções na chamada da classe `\documentclass`:

```latex
\documentclass[<opcoes>]{SBCArt}
```

As opções disponíveis são:

1. **Layout de Colunas**:
   - `onecolumn` ou `singlecolumn` (*Padrão recomendado para acessibilidade*): Diagramação em coluna simples. Elimina quebras de fluxo, facilita a ampliação em telas pequenas e leitura contínua por softwares de voz.
   - `twocolumn`: Diagramação clássica em duas colunas, com largura de coluna de 8,0 cm e separador de 0,8 cm.

2. **Modalidade de Avaliação**:
   - `singleblind` ou `notblind` (*Padrão*): Artigo aberto com nomes dos autores, filiações, e-mails e identificadores ORCID visíveis.
   - `doubleblind`, `blind` ou `anonymous`: Submissão anônima para revisão duplo-cega por pares. Os nomes dos autores, filiações, e-mails, badges ORCID e notas de financiamento são suprimidos automaticamente, sendo substituídos por tarjas de anonimização sem quebrar a paginação.

3. **Disposição dos Autores**:
   - `authorsRunIn` (*Padrão no modo onecolumn*): Autoria contínua em linha reta, com nome, filiação, e-mail e ORCID sem sobrecarga cognitiva de sobrescritos.
   - `authorsTraditional` (*Padrão no modo twocolumn*): Autoria tradicional com nomes agrupados e afiliações em bloco numeradas por sobrescritos.

4. **Idioma Primário**:
   - `portuguese` ou `brazilian` (*Padrão*): Hifenização e rótulos em português ("Resumo", "Figura", "Tabela", "Algoritmo", "Referências").
   - `english`: Hifenização e rótulos em inglês ("Abstract", "Figure", "Table", "Algorithm", "References").
   - `spanish`: Hifenização e rótulos em espanhol ("Resumen", "Figura", "Tabla", "Algoritmo", "Referencias").

5. **Família Tipográfica**:
   - `sans` (*Padrão*): Tipografia sem serifa (Nimbus Sans / Arial), recomendada por especialistas em acessibilidade para maior legibilidade na tela.
   - `serif`: Tipografia serifada clássica (Nimbus Roman / Times New Roman).

6. **Numeração de Páginas**:
   - Oculta (*Padrão* para versão *camera-ready* final, onde a numeração é gerida pelos anais).
   - `numeropaginas` ou `pagenumbers`: Exibe paginação no rodapé durante fases de rascunho ou revisão.

7. **Cores nos Hiperlinks**:
   - `colorlinks` (*Padrão*): Hiperlinks coloridos em azul institucional `#1051C1` com contraste 6.4:1 e sublinhado permanente.
   - `nocolorlinks`: Links monocromáticos para impressão física pura.

### 3.2 Modelos no Microsoft Word
Se você utiliza o Word, basta abrir diretamente o modelo `.docx` desejado dentro da pasta `docx/`:
- `docx/SBCArt.docx` — Coluna simples, em português, com identificação de autores;
- `docx/SBCArt_2col.docx` — Duas colunas, em português, tradicional;
- `docx/SBCArt_doubleblind.docx` — Submissão anônima em coluna simples;
- `docx/SBCArt_en.docx` — Coluna simples, em inglês;
- `docx/SBCArt_es.docx` — Coluna simples, em espanhol.

---

## 4. Preâmbulo, Título, Autores e Identificadores ORCID

### 4.1 Declaração de Título Flexível
O comando `\title` suporta tanto a sintaxe tradicional quanto a declaração bilíngue estruturada:

```latex
% Sintaxe direta tradicional:
\title{SBCArt: Diretrizes e Manual do Novo Modelo Oficial de Artigos da SBC}
\translatedtitle{SBCArt: Guidelines and Manual for the New Official SBC Article Template}

% Ou sintaxe estruturada por chaves:
\title
  {
    mainlanguagetitle={SBCArt: Diretrizes e Manual do Novo Modelo Oficial},
    translatedtitle={SBCArt: Guidelines and Manual for the New Official Model}
  }
```

### 4.2 Regra de Ouro: "Autoria em Linha" (*In-line Authors*)
Tradicionalmente, artigos científicos usavam índices sobrescritos sobre os nomes dos autores apontando para rodapés distantes. Esse modelo foi descontinuado no SBCArt porque quebrava a navegação sequencial em leitores de tela e obrigava pessoas com deficiência visual a memorizar números.

No layout de **coluna simples (padrão)**, todos os dados de cada autor são exibidos em uma única linha contínua:
$$\text{Nome do Autor } [\text{iD: ORCID}] \ [ \text{Instituição} \mid \text{email} \mid \text{ORCID: número} ]$$

### 4.3 Cadastramento de Autores no LaTeX
Cadastre cada autor separadamente usando o bloco `\author{...}`. O modelo aceita tanto chaves compactas (`first`, `last`, `institution`) quanto expandidas (`firstName`, `lastName`, `institutionID`):

```latex
\author
  {
    firstName=João da Silva,
    lastName=Exemplo,
    email=joao@uniexemplo.edu.br,
    institutionID={UniExemplo, IMT},
    country=Brasil,
    orcid=0000-0002-1825-0097,
  }

\author
  {
    first=Maria,
    middle=dos Santos,
    last=Modelo,
    email=maria@instmodelo.org.br,
    institution={IMT},
    country=Brasil,
    orcid=0000-0001-5109-3700,
  }

% Mapeamento de siglas institucionais (opcional, pode ser usado diretamente no autor):
\institution{UniExemplo}{Universidade de Exemplo, Rua dos Exemplos, 0, Cidade Exemplo, Brasil}
\institution{IMT}{Instituto Modelo de Tecnologia, Av. das Amostras, 100, Cidade Modelo, Brasil}

% Informações biográficas adicionais ou afiliações estendidas (opcional):
\extraAffiliationsLast{Pesquisadores associados aos programas de pesquisa demonstrativos.}
```

#### Recursos Automáticos do LaTeX:
- **Badge ORCID Interativo**: O ícone oficial do ORCID é impresso automaticamente ao lado do nome do autor. Ao passar o mouse, um *tooltip* nativo exibe `ORCID: 0000-0002-...` e, ao clicar, o navegador abre diretamente o perfil correspondente (`https://orcid.org/...`).
- **Desempenho Zero-Overhead**: O ícone utiliza vetor Type 1 pré-renderizado (`logos/orcid-icone.pdf`), compilando instantaneamente sem pacotes pesados como `academicons` ou TikZ.
- **Identificador Explicito**: Para leitores de tela que não leem URLs brutas, o número do ORCID é explicitamente anunciado no bloco de filiação.

### 4.4 Cadastramento no Microsoft Word
No arquivo `SBCArt.docx`, cada autor é formatado usando o estilo de parágrafo `SBCAfilLinear` com o hiperlink no estilo `SBCLink`. Exemplo visual:

> João da Silva Exemplo [iD: 0000-0002-1825-0097] [Universidade de Exemplo (UniExemplo) | joao@uniexemplo.edu.br | ORCID: 0000-0002-1825-0097]

---

## 5. Metadados e Integração JEMS3 / SBC OpenLib

Para que o artigo seja indexado com precisão e receba DOI oficial na SBC OpenLib (SOL), o cabeçalho PDF precisa carregar metadados estruturados XMP e PDF/UA-1.

### 5.1 Bloco `\metadata` (LaTeX)
Preencha os dados do evento e do artigo antes do `\begin{document}`. O SBCArt suporta tanto os nomes canônicos quanto as siglas clássicas:

```latex
\metadata
  {
    publicationTitle={Anais do Simpósio Brasileiro de Computação (SBC 2026)}, % ou pubname
    publicationAcronym={SBC 2026},                                           % ou pubacron
    idjems={45892},                                                          % ID do JEMS3
    publicationYear=2026,                                                    % ou copyrightyear
    category={Artigo Completo/Full Paper},                                   % Categoria
    bibstyle=sbc,                 % 'sbc' (autor-data) ou 'sbc-num' (numérico)
    authorcopyright=true          % Mantém os direitos autorais com os autores (CC-BY 4.0)
  }
```

### 5.2 Marcadores Ocultos de Bibliografia
Os sistemas automatizados da SBC localizam o início e o fim das referências bibliográficas por meio de delimitadores técnicos:
- `##init_bibliography##`
- `##end_bibliography##`

Tanto a classe `SBCArt.cls` quanto os estilos do `SBCArt.docx` inserem esses marcadores em tamanho microscópico (0,1pt). **Nunca delete nem altere esses marcadores**, pois sua presença é necessária para a extração correta de citações na plataforma JEMS3.

### 5.3 Injeção de Metadados no Microsoft Word
O motor gráfico do macOS (Quartz PDF) e algumas versões do Word para Windows descartam os metadados do documento ao exportar para PDF. Se você redigiu seu artigo no Microsoft Word, é **obrigatório** rodar o script oficial de injeção após salvar seu PDF:

```bash
python3 tools/metadados-docx.py docx/meu_artigo.docx docx/meu_artigo.pdf
```

Esse utilitário lê o arquivo Word original, extrai automaticamente título, autores, resumo, palavras-chave e filiações, e grava um PDF em conformidade com o padrão XMP exigido pelo JEMS3 e pela ISO 14289-1.

---

## 6. Diretrizes de Acessibilidade Digital (Passo a Passo)

O SBCArt atende rigorosamente à **Lei Federal nº 13.146/2015 (LBI)**, às diretrizes de acessibilidade digital da **SBC (2026)**, à norma **ABNT NBR 17225:2024** e aos padrões internacionais **W3C WCAG 2.2** e **ISO 14289-1 (PDF/UA-1)**. Siga as instruções abaixo para garantir que seu manuscrito atinja 100% de conformidade.

### 6.1 Estrutura e Hierarquia de Seções
- Utilize sempre comandos de seção semânticos (`\section`, `\subsection`, `\subsubsection` no LaTeX; estilos `SBCArt_Secao`, `SBCArt_Subsecao` no Word).
- **Nunca pule níveis**: não passe diretamente de um Título 1 (`\section`) para um Título 3 (`\subsubsection`). Leitores de tela usam a hierarquia de cabeçalhos como índice de navegação rápida (tecla `H` no NVDA/JAWS).
- **Não use formatação manual para simular títulos**: nunca use parágrafos em negrito para fingir que são títulos de seção.

### 6.2 Imagens e Figuras: Macros `\figuraacessivel` e `\sbcimage`
Em conformidade com as diretrizes de acessibilidade da SBC, **todas as imagens devem possuir descrição alternativa significativa**. Figuras sem texto alternativo causam erro de compilação proposital na classe `SBCArt.cls`.

O modelo oferece macros intercambiáveis com paridade completa em Português e Inglês:

```latex
% Forma canônica em Português (ou \accessiblefigure em Inglês):
\begin{figure}[htbp]
  \centering
  \figuraacessivel
    {Descrição acessível da imagem detalhando o conteúdo visual e conclusões para tecnologias assistivas.}
    {width=0.85\linewidth}
    {figuras/nome_do_arquivo}
  \caption{Legenda concisa impressa visualmente no documento.}
  \label{fig:meu_diagrama}
\end{figure}

% Forma canônica em Inglês (ou \sbcfigura em Português):
\begin{figure}[htbp]
  \centering
  \accessiblefigure
    {Detailed accessible description of graphic for assistive technologies.}
    {width=0.85\linewidth}
    {figuras/nome_do_arquivo}
  \caption{Concise caption printed on the document.}
  \label{fig:meu_diagrama_en}
\end{figure}

% Ou as macros compactas equivalentes: \sbcimage (EN) e \sbcfigura (PT):
\begin{figure}[htbp]
  \centering
  \sbcimage[width=0.85\linewidth]{figuras/nome_do_arquivo}{Descrição acessível detalhada da imagem.}
  \caption{Legenda concisa impressa visualmente no documento.}
  \label{fig:meu_grafico}
\end{figure}
```

> **Nota de Compatibilidade Bilíngue**: Todos os comandos principais do SBCArt possuem sinônimos nativos em Português e Inglês (`\figuraacessivel` / `\accessiblefigure`, `\sbcfigura` / `\sbcimage`, `\autor` / `\author`, `\instituicao` / `\institution`, `\metadados` / `\metadata`, `\contribuicoes` / `\contributeinfo` / `\authorcontributions`, `\agradecimentos` / `\acknowledgements`, `\financiamento` / `\funding`, `\disponibilidadedados` / `\datainfo` / `\dataavailability`, `\SBCimprimirbibliografia` / `\SBCprintbibliography`).

#### Hover e Tooltip Interativo:
Ambas as macros injetam um campo interativo invisível com a chave PDF `/TU` (Text Tooltip). Quando um leitor visual passa o ponteiro do mouse sobre a figura, o texto explicativo aparece flutuando em um *tooltip*. Usuários de leitores de tela ouvem a descrição imediatamente ao focar a imagem.

#### Como Escrever um Bom Texto Alternativo:
- **Evite frases redundantes**: não inicie com "Imagem de..." ou "Gráfico mostrando...".
- **Foque na informação transmitida**: se a figura for um diagrama de blocos de uma arquitetura, descreva os componentes principais e o sentido do fluxo de dados.
- **Se for um gráfico quantitativo**: mencione os eixos, a tendência geral e os valores dos pontos máximos ou mínimos mais relevantes.

### 6.3 Gráficos com Redundância Visual de Canal
Pessoas com daltonismo (protanopia, deuteranopia, tritanopia ou acromatopsia) não conseguem distinguir séries de dados baseadas apenas em matizes de cor.

**Regra Obrigatória**: Toda distinção visual em gráficos deve ter **redundância multicanal**:
1. **Canal de Cor**: Paleta com contraste suficiente (ex.: paletas *ColorBrewer*, *Viridis*, ou cores contrastantes);
2. **Canal de Estilo de Linha**: Linhas contínuas, tracejadas (*dashed*), pontilhadas (*dotted*) ou traço-ponto;
3. **Canal de Marcador Geométrico**: Símbolos distintos em cada série (círculos $\bullet$, quadrados $\blacksquare$, triângulos $\blacktriangle$, losangos $\blacklozenge$);
4. **Rotulagem Direta**: Sempre que viável, coloque o nome da série próximo à curva, evitando que o leitor precise alternar entre o gráfico e uma legenda distante.

### 6.4 Tabelas Acessíveis
Tabelas devem ser estruturadas exclusivamente para dados tabulares, jamais para diagramação de layout.

- **Cabeçalhos Semânticos**: A primeira linha deve conter as células de cabeçalho (`\thead` ou `\textbf` na primeira linha da tabela). Leitores de tela associam cada célula de dados ao seu cabeçalho de coluna.
- **Linhas Horizontais Claras**: Utilize o pacote `booktabs` (`\toprule`, `\midrule`, `\bottomrule`).
- **Proibição de Linhas Verticais**: Linhas verticais poluem visualmente e dificultam a leitura por pessoas com baixa visão. O SBCArt proíbe o uso de `|` no alinhamento das colunas (use `{llr}`, nunca `{|l|l|r|}`).
- **Sem Mesclagens Verticais Caóticas**: Evite `\multirow` excessivo que impeça a leitura linear linha a linha.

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

### 6.5 Algoritmos e Listagens de Código
Para apresentar pseudocódigo e código-fonte de maneira legível e acessível:

#### Pseudocódigo com `algorithm` + `algpseudocode`:
- **Localização Automática**: Palavras-chave adaptadas ao idioma (`\Require` -> Entrada / Input, `\Ensure` -> Saída / Output, `while`, `for`, `procedure`);
- **Numeração de Linhas**: Ativada via `[1]`, permitindo referência exata de cada instrução;
- **Desempenho**: Compilação ultraleve (<0,05s) no pdfLaTeX.

```latex
\begin{algorithm}[htbp]
  \caption{Busca em Largura (\foreignlanguage{english}{Breadth-First Search} -- BFS)}
  \label{alg:bfs}
  \begin{algorithmic}[1]
    \Procedure{BuscaLargura}{$G, s$}
      \State $Fila \gets \emptyset$
      \State $\Call{Inserir}{Fila, s}$
      \State $Visitados \gets \{s\}$
      \While{$Fila \neq \emptyset$}
        \State $u \gets \Call{Remover}{Fila}$
        \For{\textbf{cada} vizinho $v \in \Call{Vizinhos}{G, u}$}
          \If{$v \notin Visitados$}
            \State $Visitados \gets Visitados \cup \{v\}$
            \State $\Call{Inserir}{Fila, v}$
          \EndIf
        \EndFor
      \EndWhile
      \State \Return $Visitados$
    \EndProcedure
  \end{algorithmic}
\end{algorithm}
```

#### Listagens de Código-Fonte (`listings`):
Para trechos de código em linguagens como Python, C ou Java, use o pacote padrão `listings`. A classe `SBCArt.cls` já calibra automaticamente contraste e quebra de linhas:

```latex
\usepackage{listings}
...
\begin{lstlisting}[language=Python, caption={Script de pré-processamento acessível.}, label={lst:python}]
def processar_dados(amostras):
    """Calcula estatísticas de latência."""
    return [x * 1.5 for x in amostras if x > 0]
\end{lstlisting}
```

### 6.6 Fórmulas Matemáticas e Notação Científica
O SBCArt incorpora nativamente o suporte ao pacote `axessibility`. Ele captura a representação matemática do código LaTeX e gera marcação textual associada no PDF, permitindo que leitores de tela verbalizem as fórmulas foneticamente (ex.: "fração de x sobre y" em vez de emitir silêncio ou símbolos desconexos).

- Use sempre ambientes matemáticos semânticos: `equation`, `align`, `gather` ou `$ ... $` para fórmulas no corpo do texto.
- Evite imagens de fórmulas matemáticas. Sempre escreva fórmulas em texto/LaTeX real.
- Em equações complexas, forneça no texto adjacente uma breve explicação discursiva das variáveis envolvidas.

### 6.7 Cores, Contraste e Hiperlinks (WCAG 2.2 / ABNT NBR 17225)
- **Taxa de Contraste**: Todos os textos e elementos gráficos do SBCArt foram calibrados para atender a uma taxa de contraste mínima de **4.5:1** (critério WCAG Nível AA) e de **7:1** para textos principais (Nível AAA).
  - Títulos e subtítulos: `#6E6E6E` sobre fundo branco (contraste 5.9:1);
  - Hiperlinks e referências: Azul institucional SBC `#1051C1` (contraste 6.4:1).
- **Sublinhado Permanente (`\uline`)**: Em cumprimento ao Critério de Sucesso 1.4.1 da WCAG (*Uso da Cor*), nenhum hiperlink depende apenas da cor para ser identificado como clicável. Todo link é automaticamente sublinhado no documento.

### 6.8 Mudança de Idioma no Texto (`\foreignlanguage`)
Quando seu artigo estiver escrito em português e você inserir expressões, citações ou nomes próprios em inglês ou outro idioma estrangeiro, envolva o trecho no comando `\foreignlanguage{idioma}{...}`:

```latex
...adotamos a abordagem de \foreignlanguage{english}{deep learning} para o treinamento...
```

### 6.9 Citações no Texto e Impressão da Bibliografia
- **Citação Direta**: Use `\cite{chave}` para citações entre parênteses, ex.: `(Knuth et al., 1996)` ou `[1]`.
- **Citação com Autor no Texto**: Use `\citeonline{chave}` para mencionar autores naturalmente no texto, ex.: `Knuth et al. (1996)` ou `Knuth et al. [1]`.
- **Impressão da Bibliografia**: Utilize convenientemente `\SBCprintbibliography` (ou `\bibliography{bibliografia}`). A classe gerencia os marcadores ocultos do JEMS3 (`##init_bibliography##` e `##end_bibliography##`) de forma 100% transparente.

---

## 7. Instruções Específicas para LaTeX

### 7.1 Estrutura de Arquivos Recomendada
Mantenha seus arquivos organizados dentro da pasta `latex/`:
- `SBCArt.cls` — Não altere este arquivo de classe;
- `meu_artigo.tex` — Seu documento principal;
- `bibliografia.bib` — Base de dados BibTeX;
- `sbc.bst` ou `sbc-num.bst` — Estilo de citação oficial da SBC;
- `logos/` — Contém `orcid-icone.pdf` e `envelope.pdf`;
- `figuras/` — Imagens do artigo em formato vetorial (PDF) ou rasterizado de alta resolução (PNG 300 dpi).

### 7.2 Compilação Local
Execute a sequência clássica no terminal:
```bash
pdflatex meu_artigo
bibtex meu_artigo
pdflatex meu_artigo
pdflatex meu_artigo
```
A compilação do SBCArt é otimizada para durar menos de 1 segundo por ciclo no TeX Live.

### 7.3 Guia Definitivo e Otimização para o Overleaf
O **Overleaf** impõe limites rígidos de tempo de compilação (geralmente timeouts de 1 a 2 minutos em contas gratuitas) e cotas de memória RAM. O SBCArt foi **especificamente otimizado para o Overleaf**:

1. **Compilador Obrigatório**: Defina o compilador do projeto como **pdfLaTeX** (*Menu* $\rightarrow$ *Compiler* $\rightarrow$ *pdfLaTeX*). **Não utilize LuaLaTeX ou XeLaTeX**: testes comparativos demonstraram que pdfLaTeX com fontes Type 1 vetoriais (`txfonts`) compila até 4x mais rápido, garantindo que mesmo artigos extensos com dezenas de referências e figuras compilem em 2 a 3 segundos no Overleaf.
2. **Ícones Vetoriais Otimizados**: O SBCArt utiliza badges pré-renderizados Type 1 em `logos/orcid-icone.pdf`, eliminando o carregamento de pacotes pesados como `academicons` ou macros lentas em TikZ que esgotavam a memória no Overleaf.
3. **Estabilidade com `latexmk`**: O SBCArt não gera advertências cíclicas de referências ou marcadores instáveis, prevenindo loops de compilação repetitiva no `latexmk` do Overleaf.
4. **Como Criar o Projeto**:
   - Compacte a pasta `latex/` em um arquivo `.zip`;
   - No Overleaf, clique em **New Project** $\rightarrow$ **Upload Project** e selecione o arquivo;
   - Defina o documento principal (ex.: `exemplo_SBCArt.tex`) e compile imediatamente.

---

## 8. Instruções Específicas para Microsoft Word

Se você utiliza o Microsoft Word, o maior perigo para a acessibilidade é o uso de "formatação manual solta" (clicar em negrito, tamanho de fonte ou dar múltiplos *Enter* vazios para afastar elementos).

### 8.1 Catálogo de Estilos Oficiais do SBCArt
Use **exclusivamente** os estilos de parágrafo e de caractere pré-definidos no modelo `.docx`:
- `SBCArt_Titulo`: Título principal do artigo (24pt negrito, `#000000`);
- `SBCArt_Subtitulo`: Subtítulo descritivo (14pt, cinza institucional `#6E6E6E`);
- `SBCAfilLinear`: Parágrafo de autores e filiações em linha com separador `|`;
- `SBCLink`: Estilo de hiperlink com cor `#1051C1` e sublinhado;
- `SBCArt_Resumo`: Texto do Resumo e Abstract (10pt, justificado);
- `SBCArt_Secao`: Título de Seção Primária (16pt negrito);
- `SBCArt_Subsecao`: Título de Subseção Secundária (13pt negrito);
- `SBCArt_Subsubsecao`: Título de Subseção Terciária (11pt negrito);
- `SBCArt_Corpo`: Parágrafo padrão de texto corrido (10,5pt, entrelinha simples);
- `SBCArt_Legenda`: Legenda de figuras e tabelas;
- `SBCAlgoritmo`: Pseudocódigo e algoritmos com fonte monoespaçada e espaçamento compacto;
- `SBCReferencia`: Itens da lista de referências bibliográficas.

### 8.2 Inserção de Texto Alternativo no Word
Ao inserir uma imagem no Word:
1. Clique com o botão direito sobre a imagem e selecione **Editar Texto Alt...** (*Edit Alt Text*);
2. Redija a descrição detalhada do conteúdo da imagem;
3. Nunca marque a imagem como "Decorativa", a menos que seja um elemento puramente estético sem nenhum valor científico.

### 8.3 Injeção Obrigatória de Metadados XMP
Conforme detalhado na Seção 5.3, após exportar o arquivo para PDF no Word:
```bash
python3 tools/metadados-docx.py docx/SBCArt.docx docx/SBCArt.pdf
```
Isso garante a extração automatizada de autores e referências pelo JEMS3 sem erros cadastrais.

---

## 9. Validação e Testes de Acessibilidade

Antes de efetuar a submissão, recomendamos que os autores executem dois tipos de testes:

### 9.1 Validador Automatizado Integrado (`tools/a11y.py`)
O repositório inclui um verificador que inspeciona o arquivo PDF compilado segundo 11 critérios fundamentais:
```bash
python3 tools/a11y.py latex/exemplo_SBCArt.pdf
```
O script verifica:
1. Marcação semântica de PDF etiquetado (`/Marked true`);
2. Título de documento declarado no catálogo;
3. Idioma principal do documento definido (`/Lang (pt-BR)`);
4. Metadados XMP presentes e válidos;
5. Declaração do perfil PDF/UA-1 (`pdfaid:part = 1`);
6. Mapeamento Unicode de fontes vetoriais (ToUnicode CMap);
7. Ausência de fontes bitmap obsoletas (Type 3);
8. Presença de textos alternativos nas anotações de imagens;
9. Marcações técnicas de bibliografia JEMS3;
10. Contraste cromático nos links e cabeçalhos;
11. Metadados completos de autoria e filiação.

A pontuação esperada para um artigo em conformidade é de **9/11 a 11/11**.

### 9.2 Teste com Leitores de Tela Livres
Para experimentar a vivência de um usuário cego ao ler seu artigo:
- **Windows**: Utilize o **NVDA** (gratuito e de código aberto). Teclas de atalho: `Insert + Baixo` (ler continuamente), `H` (pular entre seções), `T` (pular entre tabelas), `K` (pular entre links).
- **macOS / iOS**: Ative o **VoiceOver** (`Cmd + F5`). Navegue com `Control + Option + Setas`.
- **Linux**: Utilize o leitor **Orca** (`Alt + Super + S`).

Observe se o leitor pronuncia seu texto de forma fluida, se o nome dos autores e instituições são fáceis de entender e se as imagens possuem descrição compreensível.

---

## 10. Checklist Interativo Pré-Submissão (JEMS3 / SOL)

Antes de realizar o *upload* do seu PDF final no JEMS3, confira cada um dos itens abaixo:

- [ ] **Compilação Limpa**: O documento compila sem avisos de erro de compilação ou de pacotes ausentes.
- [ ] **Autoria em Linha**: No modo coluna simples, os nomes, filiações, e-mails e identificadores ORCID estão organizados sequencialmente na mesma linha (`\author{...}`).
- [ ] **Imagens com Hover**: Todas as figuras utilizam `\figuraacessivel` com texto alternativo explicativo e *tooltip* ativo.
- [ ] **Redundância em Gráficos**: Nenhuma curva ou barra de gráfico depende exclusivamente da cor para ser diferenciada (há marcadores, traços diferenciados ou rótulos diretos).
- [ ] **Tabelas Sem Linhas Verticais**: As tabelas usam linhas horizontais limpas (`booktabs`), possuem linha de cabeçalho destacada e não contêm colunas verticais com `|`.
- [ ] **Algoritmos Localizados**: Algoritmos e pseudocódigos utilizam os ambientes `algorithm` e `algpseudocode`, com numeração de linhas e palavras-chave corretas.
- [ ] **Expressões Estrangeiras**: Termos em outros idiomas (como inglês em artigos em português) estão envolvidos por `\foreignlanguage{english}{...}`.
- [ ] **Submissão Duplo-Cega (se exigida)**: Se a chamada de trabalhos do evento exigir *Double-Blind Review*, a opção `doubleblind` foi habilitada e não há agradecimentos ou pistas de autoria no texto.
- [ ] **Bloco de Metadados Preenchido**: Os campos `publicationTitle`, `publicationAcronym`, `idjems` e `publicationYear` no comando `\metadata` estão atualizados.
- [ ] **Injeção de Metadados (se originado do Word)**: Se o PDF foi gerado a partir do Microsoft Word, o script `tools/metadados-docx.py` foi executado com sucesso sobre o arquivo final.
- [ ] **Validador de Acessibilidade**: O script `python3 tools/a11y.py` foi executado e não reportou violações críticas.

---

## 11. Suporte e Contato Institucional

Em caso de dúvidas técnicas, sugestões de aprimoramento ou relatos de inconsistência no template SBCArt, entre em contato:

- **Diretoria de Tecnologia da Informação (DTI/SBC)**: [dti@sbc.org.br](mailto:dti@sbc.org.br)
- **Diretoria de Publicações da SBC**: [publicacoes@sbc.org.br](mailto:publicacoes@sbc.org.br)
- **Repositório Oficial no GitHub**: [https://github.com/sociedadebrasileiradecomputacao/SBCArt](https://github.com/sociedadebrasileiradecomputacao/SBCArt)

*A Sociedade Brasileira de Computação agradece o seu compromisso com a ciência aberta, inclusiva e universalmente acessível!*
