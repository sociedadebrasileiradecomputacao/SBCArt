# Manual do Usuário / User Manual — Template LaTeX SBC 
> **Sociedade Brasileira de Computação (SBC)**  
> Versão Oficial / Official Release: **2026**  
> Conformidade com Acessibilidade Universal / Universal Accessibility Compliance: **WCAG 2.2 Nível AA & ABNT NBR 17225**

---

## 🌐 Sumário / Table of Contents

- [🇧🇷 Manual em Português](#-manual-em-português)
  1. [Visão Geral e Novidades (2026)](#1-visão-geral-e-novidades-2026)
  2. [Início Rápido (O Mínimo Necessário)](#2-início-rápido-o-mínimo-necessário)
  3. [Compilação: Overleaf e Local](#3-compilação-overleaf-e-local)
  4. [Opções da Classe (`SBCart.cls`)](#4-opções-da-classe-sbcartcls)
  5. [Metadados do Artigo e do Veículo](#5-metadados-do-artigo-e-do-veículo)
  6. [Autores, Afiliações e ORCID](#6-autores-afiliações-e-orcid)
  7. [Estrutura do Texto: Título, Resumo e Seções](#7-estrutura-do-texto-título-resumo-e-seções)
  8. [Figuras, Imagens e Gráficos](#8-figuras-imagens-e-gráficos)
  9. [Tabelas](#9-tabelas)
  10. [Algoritmos e Listagens de Código](#10-algoritmos-e-listagens-de-código)
  11. [Equações e Fórmulas Matemáticas](#11-equações-e-fórmulas-matemáticas)
  12. [Referências Bibliográficas (BibTeX e Direto no Documento)](#12-referências-bibliográficas-bibtex-e-direto-no-documento)
  13. [Acrônimos e Abreviaturas](#13-acrônimos-e-abreviaturas)
  14. [Seções Finais e Declarações](#14-seções-finais-e-declarações)
  15. [Acessibilidade Digital Universal: Decisões de Projeto](#15-acessibilidade-digital-universal-decisões-de-projeto)
  16. [Licença e Direitos Autorais](#16-licença-e-direitos-autorais)
- [🇺🇸 English Manual](#-english-manual)
  1. [Overview & What's New (2026)](#1-overview--whats-new-2026)
  2. [Quick Start (The Bare Minimum)](#2-quick-start-the-bare-minimum)
  3. [Compilation: Overleaf & Local](#3-compilation-overleaf--local)
  4. [Class Options (`SBCart.cls`)](#4-class-options-sbcartcls)
  5. [Article and Publication Metadata](#5-article-and-publication-metadata)
  6. [Authors, Affiliations, and ORCID](#6-authors-affiliations-and-orcid)
  7. [Document Structure: Title, Abstract, and Sections](#7-document-structure-title-abstract-and-sections)
  8. [Figures, Images, and Graphics](#8-figures-images-and-graphics)
  9. [Tables](#9-tables)
  10. [Algorithms and Code Listings](#10-algorithms-and-code-listings)
  11. [Equations and Mathematical Formulas](#11-equations-and-mathematical-formulas)
  12. [Bibliographic References (BibTeX & In-Document)](#12-bibliographic-references-bibtex--in-document)
  13. [Acronyms and Abbreviations](#13-acronyms-and-abbreviations)
  14. [End Sections and Declarations](#14-end-sections-and-declarations)
  15. [Universal Digital Accessibility: Design Decisions](#15-universal-digital-accessibility-design-decisions)
  16. [License and Copyright](#16-license-and-copyright)

---

# 🇧🇷 Manual em Português

## 1. Visão Geral e Novidades (2026)

O modelo de documento da SBC (**SBCart**, disponibilizado no arquivo `SBCart.cls` de forma análoga a padrões internacionais consagrados como *IEEEtran* e *acmart*) foi refatorado pela Diretoria de TI da SBC para atender às exigências editoriais modernas e às normas internacionais de **Acessibilidade Digital**. Ele é projetado para artigos submetidos aos anais de eventos (SOL - SBC OpenLib) e periódicos da SBC (como JBCS).

Principais características:
- **Suporte Nativo a Uma Coluna (`onecolumn`) e Duas Colunas (`twocolumn`)**.
- **Acessibilidade Universal**: Audiodescrição de figuras (`\sbcimage`), equações vocalizáveis (`axessibility`), vocalização limpa de ORCID e conformidade estrita de contraste de cores (WCAG 2.2 AA / ABNT NBR 17225).
- **Pacote Enxuto e Auto-contido**: Sem dependências mortas de biblatex antigo ou scripts secundários. Pronto para importação direta no Overleaf.

### 📄 Estrutura de Arquivos e Modelos Prontos para Uso:

O modelo padrão e universalmente acessível em língua inglesa encontra-se diretamente na raiz do projeto (**`sbc-template-accessible.tex`**), permitindo que plataformas como o Overleaf o reconheçam e compilem imediatamente como documento principal.

A pasta **`examples/`** contém modelos pré-configurados para os demais cenários de publicação e as versões já compiladas em PDF de cada modelo:

```text
SBCArt/
├── SBCart.cls                     # Classe oficial SBC (Release 2026)
├── sbc-template-accessible.tex    # Modelo padrão na raiz (coluna simples, acessível)
├── README.md                      # Manual completo bilíngue (Português/Inglês)
├── bibliografia.bib               # Base de dados bibliográfica BibTeX
├── abntex2-num.bst                # Estilo bibliográfico ABNT numérico (Português)
├── abntex2-num-en.bst             # Estilo bibliográfico ABNT numérico (Inglês)
├── figures/                       # Figuras e ilustrações de exemplo
└── examples/                      # Modelos alternativos e PDFs compilados de demonstração
    ├── sbc-template-accessible.pdf               # PDF do modelo acessível da raiz
    ├── sbc-template-two-columns.tex / .pdf       # Inglês, duas colunas
    ├── sbc-template-pt-BR-acessivel.tex / .pdf   # Português, coluna simples
    ├── sbc-template-pt-BR-duas-colunas.tex / .pdf# Português, duas colunas
    └── sbc-template-double-blind.tex / .pdf      # Avaliação duplo-cega
```

| Arquivo Fonte (`.tex`) | PDF de Demonstração | Idioma | Layout | Avaliação | Finalidade Principal |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`sbc-template-accessible.tex`** *(raiz)* | `examples/sbc-template-accessible.pdf` | Inglês | Simples (`onecolumn`) | Identificada (`notblind`) | Relatórios técnicos, periódicos e leitura acessível em telas digitais (modelo padrão). |
| **`examples/sbc-template-two-columns.tex`** | `examples/sbc-template-two-columns.pdf` | Inglês | Dupla (`twocolumn`) | Identificada (`notblind`) | Anais de conferências internacionais da SBC (versão final / *camera-ready*). |
| **`examples/sbc-template-pt-BR-acessivel.tex`** | `examples/sbc-template-pt-BR-acessivel.pdf` | Português | Simples (`onecolumn`) | Identificada (`notblind`) | Monografias, teses, relatórios e periódicos em língua portuguesa. |
| **`examples/sbc-template-pt-BR-duas-colunas.tex`** | `examples/sbc-template-pt-BR-duas-colunas.pdf` | Português | Dupla (`twocolumn`) | Identificada (`notblind`) | Anais de conferências nacionais da SBC (CSBC, SBRC, SBBD, SBSeg, etc.). |
| **`examples/sbc-template-double-blind.tex`** | `examples/sbc-template-double-blind.pdf` | Inglês | Dupla (`twocolumn`) | Anônima (`blind`) | Submissão inicial para revisão duplo-cega (*double-blind review*). |

---

## 2. Início Rápido (O Mínimo Necessário)

Abaixo está o esqueleto mínimo funcional para escrever um artigo com o template:

```latex
\documentclass[english,notblind]{SBCart} 
% Para português, use: \documentclass[brazilian,notblind]{SBCart}
% Para submissão anônima, remova "notblind": \documentclass[brazilian]{SBCart}

\metadata{
  pubname={Simpósio Brasileiro de Computação},
  pubacron={SBC-EVENTO},
  copyrightyear=2026,
  category={Artigo Completo/Full Paper},
  idjems={12345},
}

\title{
  mainlanguagetitle={Título do Trabalho em Português},
  translatedtitle={Title of the Paper in English},
}

\author{
  firstName={Nome},
  lastName={Sobrenome},
  email={autor@instituicao.br},
  orcid={0000-0000-0000-0000},
  institutionID={INST},
  country={BR}
}

\institution{INST}{Universidade ou Instituição de Pesquisa}

\resumo{Texto do resumo em português (150 a 250 palavras).}
\abstract{Text of the abstract in English.}

\palavraschave{Computação \sep Redes \sep Inteligência Artificial}
\keywords{Computing \sep Networks \sep Artificial Intelligence}

\begin{document}
\maketitle

\section{Introdução}
Texto da introdução com citação \cite{exemplo}.

\section{Conclusão}
Texto da conclusão.

\SBCprintbibliography
\end{document}
```

---

## 3. Compilação: Overleaf e Local

### No Overleaf (Recomendado)

Você pode utilizar o template no Overleaf de forma imediata através de duas maneiras:

#### Método A: Download do ZIP diretamente do GitHub
1. No topo da página do repositório no GitHub, clique no botão verde **`<> Code`** e selecione **`Download ZIP`** (ou use o link direto [**`SBCArt-main.zip`**](https://github.com/sociedadebrasileiradecomputacao/SBCArt/archive/refs/heads/main.zip)).
2. No Overleaf, clique em **"New Project" $\rightarrow$ "Upload Project"** e envie o arquivo `.zip` baixado.
3. O Overleaf descompactará o repositório e detectará automaticamente o arquivo **`sbc-template-accessible.tex`** na raiz como o documento principal (*Main Document*).
4. Caso deseje utilizar outro modelo (por exemplo, `examples/sbc-template-pt-BR-duas-colunas.tex`), basta abrir o **Menu** no canto superior esquerdo do Overleaf e alterar o campo **"Main Document"** para o arquivo desejado, ou copiar o conteúdo do modelo escolhido substituindo `sbc-template-accessible.tex`.
5. Verifique se o **Compiler** nas configurações do Overleaf está definido como **pdfLaTeX** (padrão).

#### Método B: Importação Direta do Repositório (Overleaf com GitHub)
1. No Overleaf, selecione **"New Project" $\rightarrow$ "Import from GitHub"**.
2. Escolha o repositório `sociedadebrasileiradecomputacao/SBCArt`.
3. O projeto será sincronizado e estará pronto para edição e compilação imediata.

### Compilação Local via Linha de Comando

Clone o repositório em sua máquina:

```bash
git clone https://github.com/sociedadebrasileiradecomputacao/SBCArt.git
cd SBCArt
```

Com uma distribuição TeX Live, MacTeX ou MiKTeX instalada:

```bash
# Método automatizado via latexmk:
latexmk -pdf sbc-template-accessible.tex

# Método clássico passo a passo:
pdflatex sbc-template-accessible.tex
bibtex sbc-template-accessible
pdflatex sbc-template-accessible.tex
pdflatex sbc-template-accessible.tex
```

---

## 4. Opções da Classe (`SBCart.cls`)

As opções são passadas diretamente em `\documentclass[opções]{SBCart}`:

| Opção | Descrição | Padrão |
| :--- | :--- | :--- |
| `twocolumn` | Formato clássico em **duas colunas** (padrão dos anais e simpósios da SBC). | **Sim** |
| `onecolumn` / `singlecolumn` | Formato em **coluna única** (usado em relatórios técnicos, teses, periódicos ou conforme CFP). | Não |
| `notblind` | Exibe os nomes, e-mails, afiliações e ORCID dos autores (versão final / *camera-ready*). | Não |
| `blind` | Oculta dados dos autores e afiliações para avaliação duplo-cega (*double-blind review*). | **Sim** |
| `brazilian` / `portuguese` | Idioma principal do documento em Português do Brasil. | Não |
| `english` | Idioma principal do documento em Inglês. | Não |
| `spanish` | Idioma principal do documento em Espanhol. | Não |
| `colorlinks` | Links coloridos acessíveis com alto contraste (#1051C1). | **Sim** |
| `nocolorlinks` | Links em preto (ideal para impressões em tons de cinza). | Não |
| `pagenumbers` | Numera as páginas (recomendado durante a fase de rascunho/revisão). | Não |

### Opções de Layout dos Autores e Instituições:
- `authorsRunIn` (**Padrão da classe em `onecolumn` e `twocolumn` para acessibilidade universal**): Cada autor ocupa uma **linha única compacta**, unindo Nome, ORCID, Instituição e E-mail com separadores elegantes (`—`, `·`). Elimina o desperdício de espaço vertical e oferece a máxima clareza e linearidade auditiva para leitores de tela (relação direta 1:1).
- `authorsTraditional`: Formato clássico de conferências da SBC, com nomes em linha horizontal com números sobrescritos ($^1, ^2$) e afiliações listadas em bloco abaixo (disponível como opção de compatibilidade).
- `authorsInParagraph`: Autores e instituições dispostos sequencialmente em um único parágrafo contínuo.
- `institutionsInBlock`: Instituições agrupadas em bloco abaixo dos nomes dos autores.
- `institutionsInFootnotes`: Instituições apresentadas como notas de rodapé na página inicial.
- `institutionsAtEnd`: Instituições exibidas ao final do artigo, logo antes da bibliografia.

---

## 5. Metadados do Artigo e do Veículo

O comando `\metadata{...}` deve ser incluído no preâmbulo:

```latex
\metadata{
  pubname={XXX Simpósio Brasileiro de Informática}, % Nome completo do evento/revista
  pubacron={SBI 2026},                              % Sigla do veículo
  copyrightyear=2026,                               % Ano de copyright
  category={Artigo Completo/Full Paper},             % Categoria (Artigo Curto, Minicurso, etc.)
  idjems={12345},                                   % ID do artigo no sistema JEMS/SOL
}
```

O DOI oficial é gerado automaticamente na barra lateral/rodapé pelo padrão da SBC OpenLib: `10.5753/{pubacron}.{copyrightyear}.{idjems}`.

---

## 6. Autores, Afiliações e ORCID

Cada autor é declarado individualmente com o comando `\author{...}`:

```latex
\author{
  firstName={Maria Alice},
  lastName={Silva},
  email={maria.silva@universidade.edu.br},
  orcid={0000-0002-1825-0097},   % Apenas os 16 dígitos com hífens
  institutionID={UFXX, SBC},      % Siglas das instituições correspondentes
  country={BR}                    % Código ISO de 2 letras (BR, US, PT, etc.)
}
```

### Cadastro das Instituições:
Declare as instituições com `\institution{SIGLA}{Nome Completo da Instituição}`:

```latex
\institution{UFXX}{Universidade Federal de Exemplo}
\institution{SBC}{Sociedade Brasileira de Computação}
```

### Detalhes Adicionais (Departamentos, Cargos, Bolsas):
Para informações detalhadas como laboratórios, cargos ou programas de pós-graduação, utilize:
```latex
\extraAffiliationsLast{Maria Alice Silva é professora associada no Departamento de Ciência da Computação da UFXX e bolsista de produtividade do CNPq.}
```

### Formato de Apresentação dos Autores:
- **Formato Acessível Compacto (`authorsRunIn` — padrão universal em `onecolumn` e `twocolumn`)**: Cada autor é renderizado em uma **linha única contínua**, com seu nome em negrito, ícone ORCID vocalizável, instituição associada, país e e-mail com hiperlink acessível:
  > **Maria Alice Silva** [iD] — *Universidade Federal de Exemplo (UFXX)* (BR) • `maria.silva@universidade.edu.br`
  Em caso de quebra de linha por instituições extensas, a classe aplica automaticamente um recuo francês (*hanging indent*) para manter o nome do autor em destaque no alinhamento à esquerda.
- **Coluna Dupla Tradicional com Sobrescritos (`authorsTraditional`)**: Os autores são dispostos horizontalmente com marcadores numéricos ($^1, ^2$) e o bloco de afiliações é impresso abaixo, preservando o layout clássico anterior caso solicitado por um evento específico.
- **Parágrafo Contínuo (`authorsInParagraph`)**: Todos os autores e instituições são dispostos sequencialmente em um único parágrafo contínuo com separadores visuais (`•`).

---

## 7. Estrutura do Texto: Título, Resumo e Seções

### Título do Artigo e Cabeçalhos
```latex
\title{
  mainlanguagetitle={Título Completo do Artigo no Idioma Principal},
  translatedtitle={Translated Title of the Paper in English}
}

% Cabeçalhos curtos para as páginas pares e ímpares (a partir da página 2):
\shortauthor{Silva et al.}
\shorttitle{Título Curto do Artigo para Cabeçalho}
```

### Resumo e Palavras-chave
- Em artigos em **Português**, inclua `\resumo{...}` e `\abstract{...}`, além de `\palavraschave{...}` e `\keywords{...}`.
- O separador padrão entre palavras-chave é o comando `\sep`.
```latex
\resumo{O resumo em língua vernácula deve conter de 150 a 250 palavras...}
\abstract{The abstract in English must faithfully reflect the Portuguese version...}

\palavraschave{Redes de Computadores \sep Acessibilidade Digital \sep LaTeX}
\keywords{Computer Networks \sep Digital Accessibility \sep LaTeX}
```

### Seções
```latex
\section{Introdução}
\subsection{Trabalhos Relacionados}
\subsubsection{Modelos Anteriores}
```

---

## 8. Figuras, Imagens e Gráficos

### Figura em Uma Coluna com Acessibilidade Universal
Utilize a macro `\sbcimage` para garantir a inserção de **texto alternativo (alt-text)** e *tooltip* para leitores de tela:

```latex
\begin{figure}[htbp]
  \centering
  \sbcimage[width=0.85\columnwidth]{figures/grafico.pdf}{Gráfico de dispersão comparando tempo de resposta em milissegundos versus número de clientes simultâneos. O algoritmo A mantém latência estável abaixo de 50ms, enquanto o algoritmo B sofre degradação após 1000 clientes.}
  \caption{Desempenho comparativo entre os algoritmos A e B sob carga crescente.}
  \label{fig:desempenho}
\end{figure}
```

### Figura Larga Ocupando as Duas Colunas (`figure*`)
```latex
\begin{figure*}[t]
  \centering
  \sbcimage[width=0.9\textwidth]{figures/arquitetura-completa.pdf}{Diagrama arquitetural em blocos exibindo três camadas: camada de apresentação em React, camada intermediária de microsserviços em Go e banco de dados distribuído.}
  \caption{Visão geral da arquitetura distribuída proposta.}
  \label{fig:arquitetura}
\end{figure*}
```

---

## 9. Tabelas

Sempre posicione a legenda (`\caption`) **acima** da tabela. Recomenda-se o uso do pacote `booktabs` para linhas horizontais elegantes (`\toprule`, `\midrule`, `\bottomrule`):

### Tabela em Uma Coluna
```latex
\begin{table}[htbp]
  \centering
  \caption{Métricas de latência e vazão observadas nos experimentos.}
  \label{tab:metricas}
  \begin{tabular}{lrr}
    \toprule
    \textbf{Configuração} & \textbf{Vazão (req/s)} & \textbf{Latência P99 (ms)} \\
    \midrule
    Baseline & 1.250 & 142,5 \\
    Otimizado (SBC) & 3.840 & 18,2 \\
    \bottomrule
  \end{tabular}
\end{table}
```

### Tabela Larga em Duas Colunas (`table*`)
```latex
\begin{table*}[t]
  \centering
  \caption{Comparativo detalhado de funcionalidades e conformidade normativa.}
  \label{tab:comparativo}
  \begin{tabular}{lcccc}
    \toprule
    \textbf{Ferramenta} & \textbf{Suporte PDF/UA} & \textbf{WCAG 2.2 AA} & \textbf{Vocalização ORCID} & \textbf{Tempo Médio (s)} \\
    \midrule
    Template SBC Legado & Não & Não & Não & 4,8 \\
    Template SBC 2026   & Sim & Sim & Sim & 2,1 \\
    \bottomrule
  \end{tabular}
\end{table*}
```

---

## 10. Algoritmos e Listagens de Código

Para inclusão de algoritmos em pseudocódigo com máxima velocidade de compilação, compatibilidade e sem perda de desempenho, recomenda-se a combinação dos pacotes **`algorithm`** e **`algpseudocode`** (padrão internacional em conferências e periódicos):

```latex
% No preâmbulo (em artigos em português):
\usepackage{algorithm}
\usepackage{algpseudocode}
\floatname{algorithm}{Algoritmo}
\renewcommand{\algorithmicrequire}{\textbf{Entrada:}}
\renewcommand{\algorithmicensure}{\textbf{Saída:}}

% No corpo do documento:
\begin{algorithm}[htbp]
  \caption{Algoritmo de Euclides para o Máximo Divisor Comum}\label{alg:mdc}
  \begin{algorithmic}[1]
    \Require Dois números inteiros $a, b \geq 0$ com $a + b > 0$
    \Ensure $\text{mdc}(a, b)$
    \While{$b \neq 0$}
      \State $r \gets a \bmod b$
      \State $a \gets b$
      \State $b \gets r$
    \EndWhile
    \State \Return $a$
  \end{algorithmic}
\end{algorithm}
```

Para código-fonte formatado (listings):
```latex
\usepackage{listings}
\begin{lstlisting}[language=Python, caption={Exemplo de script de processamento.}, label={lst:script}]
def calcular_metricas(dados):
    media = sum(dados) / len(dados)
    return {"media": media, "amostras": len(dados)}
\end{lstlisting}
```

---

## 11. Equações e Fórmulas Matemáticas

Com o pacote `axessibility` já integrado ao `SBCart.cls`, todas as fórmulas matemáticas compiladas via pdfLaTeX geram anotações de acessibilidade para que leitores de tela vocalizem a expressão exata em LaTeX:

```latex
\begin{equation}
  \label{eq:bhaskara}
  x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
\end{equation}
```
No texto corrente, utilize `$E = mc^2$` para fórmulas na linha do parágrafo.

---

## 12. Referências Bibliográficas (BibTeX e Direto no Documento)

### Opção A: Utilizando arquivo `.bib` (Recomendado)
O template utiliza as normas da ABNT NBR 6023 (estilo numérico).

1. Mantenha suas referências no arquivo `bibliografia.bib`:
```bibtex
@article{silva2026,
  author  = {Maria Silva and João Santos},
  title   = {Avanços em Sistemas Distribuídos e Acessibilidade},
  journal = {Revista Brasileira de Computação},
  volume  = {14},
  number  = {2},
  pages   = {100--115},
  year    = {2026},
  doi     = {10.5753/rbc.2026.123}
}
```
2. Ao final do documento, chame o comando institucional da SBC:
```latex
\SBCprintbibliography
```
3. Citações no texto:
   - Citação numérica padrão: `\cite{silva2026}` $\rightarrow$ `[1]`.
   - Citação com autor no texto: `\citeonline{silva2026}` $\rightarrow$ `Silva e Santos [1]`.

### Opção B: Referências Manuais Diretamente no Documento
Se o evento não utilizar arquivo `.bib` separado, você pode usar o ambiente nativo:

```latex
\begin{thebibliography}{99}
  \bibitem{silva2026}
  SILVA, M.; SANTOS, J. Avanços em Sistemas Distribuídos e Acessibilidade. 
  \textbf{Revista Brasileira de Computação}, v.~14, n.~2, p.~100--115, 2026.
\end{thebibliography}
```

---

## 13. Acrônimos e Abreviaturas

Para garantir a melhor experiência para leitores de tela e clareza científica:
1. **Defina por extenso na primeira menção**: Exemplo: "Sociedade Brasileira de Computação (SBC)".
2. Utilize o pacote `acronym` para gerenciar automaticamente abreviações:
```latex
\usepackage{acronym}
...
\begin{acronym}
  \acro{SBC}{Sociedade Brasileira de Computação}
  \acro{SOL}{SBC OpenLib}
  \acro{WCAG}{Web Content Accessibility Guidelines}
\end{acronym}

% No texto:
O portal da \ac{SOL} é mantido pela \ac{SBC}.
```

---

## 14. Seções Finais e Declarações

As declarações pós-textuais (agradecimentos, financiamento, disponibilidade de dados/código e biografia) devem ser definidas **no preâmbulo** (antes de `\begin{document}`). Elas são impressas automaticamente pela classe na ordem e formatação adequadas imediatamente antes da bibliografia:

```latex
% No preâmbulo:
\acknowledgements{Os autores agradecem ao CNPq e à CAPES pelo financiamento parcial da pesquisa.}
\funding{Este trabalho foi financiado pelo projeto CNPq nº 400123/2025-0.}
\datainfo{Os conjuntos de dados e códigos-fonte estão publicamente disponíveis em https://github.com/exemplo/projeto.}
\furtherinfo{Informações suplementares e apêndices podem ser acessados no repositório institucional.}
\aboutauthors{Breve biografia dos pesquisadores...}
```

---

## 15. Acessibilidade Digital Universal: Decisões de Projeto

A classe `SBCart.cls` (2026) incorpora avanços essenciais para tornar a literatura científica brasileira universalmente acessível:

1. **Associação Linear e Imediata entre Autor e Instituição (`authorsRunIn`)**:
   - *Problema:* No modelo tradicional com sobrescritos ($^1, ^2$), tecnologias assistivas e leitores de tela precisavam navegar de forma fragmentada entre nomes no topo e notas inferiores distantes para correlacionar pesquisadores e universidades. Em contrapartida, listar cada instituição em linhas verticais separadas consumia metade da primeira página.
   - *Solução:* A nova opção padrão em coluna simples (`authorsRunIn`) une autor, ORCID, instituição adjacente e e-mail em uma única linha com recuo francês pendente (*hanging indent*). Garante relação 1:1 direta, leitura auditiva 100% linear e economia rigorosa de espaço vertical.
2. **Vocalização Limpa do ORCID**:
   - *Problema:* Leitores de tela soletravam o caminho vetorial da imagem SVG ou ignoravam o link do autor.
   - *Solução:* Foi adicionada uma camada `/ActualText` universal que instrui sintetizadores de voz a pronunciarem `"ORCID: 0000-0002-..."`, mantendo a renderização gráfica idêntica.
3. **Neutralização de Marcadores de Scraping**:
   - *Problema:* O template inseria tags editoriais invisíveis de 0.1pt em branco (`##init_bibliography##`, `[begin-ref-item]`), que softwares como NVDA e VoiceOver vocalizavam como ruído incompreensível.
   - *Solução:* Esses marcadores agora contam com proteção de `/ActualText` vazio, preservando a indexação algorítmica sem poluir a leitura assistiva.
4. **Contraste em Conformidade com WCAG 2.2 AA / ABNT NBR 17225**:
   - Cores de subtítulos ajustadas para cinza `#6E6E6E` (taxa de 5.9:1 sobre o fundo branco, superando os 4.5:1 exigidos).
   - Links hipertextuais calibrados para o azul `#1051C1` (> 4.5:1), eliminando a fadiga visual e garantindo legibilidade para pessoas com baixa visão ou daltonismo.
5. **Descrição Alternativa em Imagens (`\sbcimage`)**:
   - Integra anotações nativas de tooltip em nível de PDF combinadas com a camada `/ActualText`, permitindo que figuras científicas tenham descrições acessíveis integradas com altíssimo desempenho e sem dependências pesadas.
6. **Leitura Sonora de Matemática (`axessibility`)**:
   - Gera marcações na estrutura do documento para que expressões matemáticas complexas sejam lidas auditivamente como expressões estruturadas.
7. **Metadados de Linguagem (BCP 47)**:
   - Parâmetro `pdflang` configurado automaticamente para `pt-BR` ou `en-US`, permitindo que sintetizadores de voz selecionem o dicionário fonético e a entonação corretos.

---

## 16. Licença e Direitos Autorais

- **Classe LaTeX (`SBCart.cls`)**: Licenciada sob a [LaTeX Project Public License (LPPL 1.3c)](http://www.latex-project.org/lppl.txt).
- **Modelos de Documento**: Licenciados sob [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- Direitos autorais mantidos pela Sociedade Brasileira de Computação (SBC) — `publicacoes@sbc.org.br`.

---
---

# 🇺🇸 English Manual

## 1. Overview & What's New (2026)

The official Brazilian Computer Society (SBC) LaTeX document class (**SBCart**, provided in `SBCart.cls`, analogous to established international standards such as *IEEEtran* and *acmart*) has been updated and modernized by the SBC IT Board to adhere to current editorial best practices and international **Digital Accessibility** standards. It is designed for papers submitted to conference proceedings (SOL - SBC OpenLib) and SBC journals (such as JBCS).

Key features:
- **Native Support for Single Column (`onecolumn`) and Double Column (`twocolumn`)**.
- **Universal Digital Accessibility**: Descriptive figure alt-text (`\sbcimage`), voice-accessible math (`axessibility`), clean voice synthesis for ORCID, and strict color contrast compliance (WCAG 2.2 Level AA & ABNT NBR 17225).
- **Streamlined, Self-Contained Package**: Cleaned of obsolete biblatex dependencies and secondary scripts. Ready for instant import into Overleaf.

### 📄 File Structure & Ready-to-Use Templates:

The default, universally accessible single-column template in English is located directly at the project root (**`sbc-template-accessible.tex`**), ensuring platforms such as Overleaf automatically detect and compile it as the main document.

The **`examples/`** folder contains pre-configured templates for other publication workflows and pre-compiled demonstration PDFs for every template:

```text
SBCArt/
├── SBCart.cls                     # Official SBC document class (Release 2026)
├── sbc-template-accessible.tex    # Default template at root (single-column, accessible)
├── README.md                      # Full bilingual user manual (Portuguese/English)
├── bibliografia.bib               # BibTeX bibliography database
├── abntex2-num.bst                # ABNT numerical citation style (Portuguese)
├── abntex2-num-en.bst             # ABNT numerical citation style (English)
├── figures/                       # Sample illustrations and charts
└── examples/                      # Alternative templates and compiled preview PDFs
    ├── sbc-template-accessible.pdf               # Compiled preview of root template
    ├── sbc-template-two-columns.tex / .pdf       # English, double-column
    ├── sbc-template-pt-BR-acessivel.tex / .pdf   # Portuguese, single-column
    ├── sbc-template-pt-BR-duas-colunas.tex / .pdf# Portuguese, double-column
    └── sbc-template-double-blind.tex / .pdf      # Double-blind peer review
```

| Source File (`.tex`) | Pre-compiled PDF | Language | Columns | Review Mode | Primary Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`sbc-template-accessible.tex`** *(root)* | `examples/sbc-template-accessible.pdf` | English | Single (`onecolumn`) | Identified (`notblind`) | Technical reports, journals, and accessible reading on electronic devices (default template). |
| **`examples/sbc-template-two-columns.tex`** | `examples/sbc-template-two-columns.pdf` | English | Double (`twocolumn`) | Identified (`notblind`) | SBC international conference proceedings (final / *camera-ready* version). |
| **`examples/sbc-template-pt-BR-acessivel.tex`** | `examples/sbc-template-pt-BR-acessivel.pdf` | Portuguese | Single (`onecolumn`) | Identified (`notblind`) | Monographs, dissertations, technical reports, and Brazilian journals. |
| **`examples/sbc-template-pt-BR-duas-colunas.tex`** | `examples/sbc-template-pt-BR-duas-colunas.pdf` | Portuguese | Double (`twocolumn`) | Identified (`notblind`) | SBC national conference proceedings (CSBC, SBRC, SBBD, SBSeg, etc.). |
| **`examples/sbc-template-double-blind.tex`** | `examples/sbc-template-double-blind.pdf` | English | Double (`twocolumn`) | Anonymous (`blind`) | Initial paper submission for double-blind peer review. |

---

## 2. Quick Start (The Bare Minimum)

Below is the minimal functional skeleton to start writing an English paper with the SBC template:

```latex
\documentclass[english,notblind]{SBCart} 
% For Portuguese, use: \documentclass[brazilian,notblind]{SBCart}
% For anonymous double-blind review, remove "notblind": \documentclass[english]{SBCart}

\metadata{
  pubname={Brazilian Symposium on Computing},
  pubacron={SBC-EVENT},
  copyrightyear=2026,
  category={Full Paper},
  idjems={12345},
}

\title{
  mainlanguagetitle={Full Paper Title in English},
}

\author{
  firstName={John},
  lastName={Doe},
  email={john.doe@university.edu},
  orcid={0000-0000-0000-0000},
  institutionID={UNIV},
  country={US}
}

\institution{UNIV}{University or Research Institute}

\abstract{Text of the abstract in English (between 150 and 250 words).}
\keywords{Computing \sep Computer Networks \sep Artificial Intelligence}

\begin{document}
\maketitle

\section{Introduction}
Introduction text with a bibliographic reference \cite{example}.

\section{Conclusion}
Concluding remarks.

\SBCprintbibliography
\end{document}
```

---

## 3. Compilation: Overleaf & Local

### On Overleaf (Recommended)

You can use this template on Overleaf right away using either of two methods:

#### Method A: Download Repository ZIP from GitHub
1. At the top of this GitHub repository page, click the green **`<> Code`** button and select **`Download ZIP`** (or use the direct link [**`SBCArt-main.zip`**](https://github.com/sociedadebrasileiradecomputacao/SBCArt/archive/refs/heads/main.zip)).
2. On Overleaf, click **"New Project" $\rightarrow$ "Upload Project"** and upload the downloaded `.zip` file.
3. Overleaf will unpack the repository and automatically detect **`sbc-template-accessible.tex`** at the root as the **Main Document**.
4. To switch to another template (e.g., `examples/sbc-template-two-columns.tex`), open the **Menu** at the top-left of Overleaf and select the file in the **"Main Document"** dropdown, or copy its contents into `sbc-template-accessible.tex`.
5. Ensure that the **Compiler** in the Overleaf settings is set to **pdfLaTeX** (default).

#### Method B: Direct GitHub Import (Overleaf + GitHub Integration)
1. In Overleaf, select **"New Project" $\rightarrow$ "Import from GitHub"**.
2. Select the repository `sociedadebrasileiradecomputacao/SBCArt`.
3. The project will be imported and ready for immediate writing and compilation.

### Local Command-Line Compilation

Clone the repository to your machine:

```bash
git clone https://github.com/sociedadebrasileiradecomputacao/SBCArt.git
cd SBCArt
```

With TeX Live, MacTeX, or MiKTeX installed:

```bash
# Automated build via latexmk:
latexmk -pdf sbc-template-accessible.tex

# Classic step-by-step CLI:
pdflatex sbc-template-accessible.tex
bibtex sbc-template-accessible
pdflatex sbc-template-accessible.tex
pdflatex sbc-template-accessible.tex
```

---

## 4. Class Options (`SBCart.cls`)

Options are specified in `\documentclass[options]{SBCart}`:

| Option | Description | Default |
| :--- | :--- | :--- |
| `twocolumn` | Standard SBC **two-column** layout (proceedings and conference papers). | **Yes** |
| `onecolumn` / `singlecolumn` | **Single-column** layout (used for technical reports, monographs, journals, or CFP requirements). | No |
| `notblind` | Displays author names, emails, affiliations, and ORCID icons (camera-ready version). | No |
| `blind` | Masks author identities and affiliations for double-blind peer review. | **Yes** |
| `english` | Sets the main document language to English. | No |
| `brazilian` / `portuguese` | Sets the main document language to Brazilian Portuguese. | No |
| `spanish` | Sets the main document language to Spanish. | No |
| `colorlinks` | Enables accessible high-contrast colored hyperlinks (#1051C1). | **Yes** |
| `nocolorlinks` | Black text hyperlinks (ideal for grayscale printing). | No |
| `pagenumbers` | Displays page numbers (useful during drafting and review). | No |

### Author and Institution Layout Options:
- `authorsRunIn` (**Class default in `onecolumn` and `twocolumn` for universal accessibility**): Each author is formatted on a **compact single line** with Name, ORCID icon, Affiliation(s), Country, and Email using elegant inline separators (`—`, `·`). Eliminates vertical whitespace waste while providing 1:1 linear reading order for screen readers and assistive devices.
- `authorsTraditional`: Classic SBC conference format with horizontal author names with superscript markers ($^1, ^2$) and affiliations grouped below (available as a legacy compatibility option).
- `authorsInParagraph`: Authors and institutions listed sequentially within a single running paragraph.
- `institutionsInBlock`: Affiliations grouped in a structured block below author names.
- `institutionsInFootnotes`: Affiliations placed in the first-page footnote apparatus.
- `institutionsAtEnd`: Affiliations placed at the end of the paper right before references.

---

## 5. Article and Publication Metadata

Use `\metadata{...}` in the preamble:

```latex
\metadata{
  pubname={XXX Brazilian Symposium on Computer Science}, % Full conference or journal title
  pubacron={BSCS 2026},                                 % Acronym
  copyrightyear=2026,                                   % Publication year
  category={Full Paper},                                % Paper category
  idjems={12345},                                       % Submission ID in JEMS/SOL
}
```

The paper's official DOI is automatically generated as `10.5753/{pubacron}.{copyrightyear}.{idjems}`.

---

## 6. Authors, Affiliations, and ORCID

Each author is defined individually using `\author{...}`:

```latex
\author{
  firstName={Alice},
  lastName={Smith},
  email={alice.smith@university.edu},
  orcid={0000-0002-1825-0097},   % 16-digit ORCID code
  institutionID={UNIV, SBC},      % Acronyms of matching institutions
  country={US}                    % 2-letter ISO country code
}
```

### Declaring Institutions:
Use `\institution{ACRONYM}{Full Name of Institution}`:

```latex
\institution{UNIV}{University of Example}
\institution{SBC}{Brazilian Computer Society}
```

### Extra Affiliation Details (Departments, Chairs, Grants):
Use `\extraAffiliationsLast{...}` to provide additional institutional information:
```latex
\extraAffiliationsLast{Alice Smith is an Associate Professor in the Computer Science Department at the University of Example.}
```

### Author Presentation Formats:
- **Accessible Compact Format (`authorsRunIn` — universal default in `onecolumn` and `twocolumn`)**: Each author is rendered in a **single continuous line**, with their bold name, vocalizable ORCID icon, directly associated institution, country, and accessible hyperlinked email:
  > **Alice Smith** [iD] — *University of Example (UNIV)* (US) • `alice.smith@university.edu`
  If an author line wraps due to long institutional names, a French hanging indent (`hangindent`) is automatically applied, preserving the visual prominence of author names on the left margin.
- **Traditional Double-Column with Superscripts (`authorsTraditional`)**: Authors are arranged horizontally with numeric superscript markers ($^1, ^2$) and affiliations printed in a separate block below, preserving the classic layout if required by a specific event.
- **Continuous Paragraph (`authorsInParagraph`)**: Authors and affiliations are presented sequentially in a single flowing paragraph separated by visual bullets (`•`).

---

## 7. Document Structure: Title, Abstract, and Sections

### Titles and Headers
```latex
\title{
  mainlanguagetitle={Full Paper Title in English},
}

% Running headers from page 2 onward:
\shortauthor{Smith et al.}
\shorttitle{Short Title for Header}
```

### Abstract and Keywords
```latex
\abstract{The abstract should concisely present the context, problem, methodology, results, and conclusions (150 to 250 words).}
\keywords{Computer Networks \sep Digital Accessibility \sep LaTeX}
```

### Sections
```latex
\section{Introduction}
\subsection{Related Work}
\subsubsection{Baseline Evaluation}
```

---

## 8. Figures, Images, and Graphics

### Single-Column Accessible Figure
Always use `\sbcimage` to attach **alternative textual descriptions (alt-text)** and tooltips for screen readers:

```latex
\begin{figure}[htbp]
  \centering
  \sbcimage[width=0.85\columnwidth]{figures/graph.pdf}{Scatter plot comparing response latency in milliseconds against number of concurrent clients. Algorithm A maintains stable latency below 50ms, while Algorithm B degrades after 1000 clients.}
  \caption{Performance comparison between Algorithm A and Algorithm B under increasing load.}
  \label{fig:performance}
\end{figure}
```

### Two-Column Wide Figure (`figure*`)
```latex
\begin{figure*}[t]
  \centering
  \sbcimage[width=0.9\textwidth]{figures/architecture.pdf}{System architecture diagram showing three tiers: React presentation layer, microservices tier in Go, and distributed database cluster.}
  \caption{Overview of the proposed distributed architecture.}
  \label{fig:arch}
\end{figure*}
```

---

## 9. Tables

Place the `\caption` **above** the table. Use the `booktabs` package (`\toprule`, `\midrule`, `\bottomrule`) for clean publication-quality horizontal rules:

### Single-Column Table
```latex
\begin{table}[htbp]
  \centering
  \caption{Latency and throughput metrics observed in experiments.}
  \label{tab:metrics}
  \begin{tabular}{lrr}
    \toprule
    \textbf{Configuration} & \textbf{Throughput (req/s)} & \textbf{P99 Latency (ms)} \\
    \midrule
    Baseline & 1,250 & 142.5 \\
    Optimized & 3,840 & 18.2 \\
    \bottomrule
  \end{tabular}
\end{table}
```

### Two-Column Wide Table (`table*`)
```latex
\begin{table*}[t]
  \centering
  \caption{Feature comparison and accessibility standard compliance.}
  \label{tab:compare}
  \begin{tabular}{lcccc}
    \toprule
    \textbf{Framework} & \textbf{PDF/UA Ready} & \textbf{WCAG 2.2 AA} & \textbf{ORCID Voiceover} & \textbf{Compile Time (s)} \\
    \midrule
    Legacy SBC Template & No  & No  & No  & 4.8 \\
    SBC 2026 Template   & Yes & Yes & Yes & 2.1 \\
    \bottomrule
  \end{tabular}
\end{table*}
```

---

## 10. Algorithms and Code Listings

To include pseudocode algorithms with optimal compilation performance, broad compatibility, and standard academic layout, the combination of **`algorithm`** and **`algpseudocode`** is recommended:

```latex
% In the preamble:
\usepackage{algorithm}
\usepackage{algpseudocode}

% In the document body:
\begin{algorithm}[htbp]
  \caption{Euclidean Algorithm for Greatest Common Divisor}\label{alg:gcd}
  \begin{algorithmic}[1]
    \Require Integers $a, b \geq 0$ with $a + b > 0$
    \Ensure $\gcd(a, b)$
    \While{$b \neq 0$}
      \State $r \gets a \bmod b$
      \State $a \gets b$
      \State $b \gets r$
    \EndWhile
    \State \Return $a$
  \end{algorithmic}
\end{algorithm}
```

For source code syntax highlighting:
```latex
\usepackage{listings}
\begin{lstlisting}[language=Python, caption={Sample processing script.}, label={lst:script}]
def process_data(samples):
    avg = sum(samples) / len(samples)
    return {"average": avg, "count": len(samples)}
\end{lstlisting}
```

---

## 11. Equations and Mathematical Formulas

The `axessibility` package is pre-configured in `SBCart.cls`. Mathematical formulas compiled with pdfLaTeX embed structured LaTeX source code directly into the PDF accessibility tree for vocalization by screen readers (JAWS, NVDA, VoiceOver):

```latex
\begin{equation}
  \label{eq:quadratic}
  x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
\end{equation}
```
Use `$E = mc^2$` for inline math expressions.

---

## 12. Bibliographic References (BibTeX & In-Document)

### Option A: Using a `.bib` file (Recommended)
The template uses ABNT NBR 6023 (numerical citation order).

1. Add your entries to `bibliografia.bib`:
```bibtex
@article{smith2026,
  author  = {Alice Smith and Bob Jones},
  title   = {Scalable Architectures and Accessible Scientific Publishing},
  journal = {Journal of the Brazilian Computer Society},
  volume  = {32},
  number  = {1},
  pages   = {45--60},
  year    = {2026},
  doi     = {10.5753/jbcs.2026.789}
}
```
2. At the end of your document, print the bibliography:
```latex
\SBCprintbibliography
```
3. In-text citations:
   - Numerical citation: `\cite{smith2026}` $\rightarrow$ `[1]`.
   - Author in running sentence: `\citeonline{smith2026}` $\rightarrow$ `Smith and Jones [1]`.

### Option B: Direct In-Document Bibliography
If not using an external `.bib` database, use the manual `thebibliography` environment:

```latex
\begin{thebibliography}{99}
  \bibitem{smith2026}
  SMITH, A.; JONES, B. Scalable Architectures and Accessible Scientific Publishing. 
  \textbf{Journal of the Brazilian Computer Society}, v.~32, n.~1, p.~45--60, 2026.
\end{thebibliography}
```

---

## 13. Acronyms and Abbreviations

For optimal accessibility and readability:
1. Always define abbreviations on first mention in text: e.g., "Brazilian Computer Society (SBC)".
2. Use the `acronym` package for automated management:
```latex
\usepackage{acronym}
...
\begin{acronym}
  \acro{SBC}{Brazilian Computer Society}
  \acro{SOL}{SBC OpenLib}
  \acro{WCAG}{Web Content Accessibility Guidelines}
\end{acronym}

% In text:
The \ac{SOL} repository is curated by the \ac{SBC}.
```

---

## 14. End Sections and Declarations

Back-matter declarations (acknowledgements, funding, data and code availability, further info, and author bios) must be declared **in the preamble** (before `\begin{document}`). They are automatically formatted and printed by the class in the proper order immediately before the bibliography:

```latex
% In the preamble:
\acknowledgements{This research was partially funded by NSF grant No. 1234567.}
\funding{Supported by Grant Agency under Project ABC-2026.}
\datainfo{Artifacts, datasets, and benchmark scripts are available at https://github.com/example/repo.}
\furtherinfo{Supplementary materials and appendices are available in the institutional repository.}
\aboutauthors{Brief author bios...}
```

---

## 15. Universal Digital Accessibility: Design Decisions

The `SBCart.cls` class (2026) incorporates essential breakthroughs for digital accessibility:

1. **Direct Linear Author-Institution Association (`authorsRunIn`)**:
   - *Problem:* In the traditional model with superscript numbers ($^1, ^2$), assistive technologies and screen readers had to jump back and forth between author names at the top and distant footnote blocks at the bottom to correlate researchers with their institutions. Conversely, listing each author and institution on separate vertical lines consumed half of the first page.
   - *Solution:* The new default single-column option (`authorsRunIn`) connects each author, ORCID, affiliated institution, country, and contact email into a single line with a hanging indent. It provides a direct 1:1 relationship, 100% linear acoustic reading flow, and significant vertical space savings.
2. **Clean ORCID Vocalization**:
   - *Problem:* Screen readers previously pronounced raw SVG paths or skipped the icon entirely.
   - *Solution:* A universal `/ActualText (ORCID: 0000-...)` layer instructs text-to-speech synthesizers to read the author's ORCID number clearly.
3. **Scraping Marker Neutralization**:
   - *Problem:* Legacy harvesting tags (`##init_bibliography##`, `[begin-ref-item]`) were vocalized as confusing noise.
   - *Solution:* Protected with empty `/ActualText`, keeping indexing tags intact for web crawlers while remaining invisible to assistive tech.
4. **WCAG 2.2 AA & ABNT NBR 17225 Color Contrast**:
   - Subtitle gray calibrated to `#6E6E6E` (5.9:1 contrast ratio against white background, exceeding the 4.5:1 minimum).
   - Link blue calibrated to `#1051C1` (> 4.5:1), ensuring readability for low-vision and color-blind readers.
5. **Alternative Descriptions for Figures (`\sbcimage`)**:
   - Injects high-performance native PDF tooltips combined with structural `/ActualText`, guaranteeing accessible alt-text without third-party package overhead.
6. **Vocalized Math (`axessibility`)**:
   - Injects LaTeX source code into the PDF structure tree, enabling screen readers (NVDA, JAWS, VoiceOver) to read formulas aloud.
7. **Language Tagging (BCP 47)**:
   - Configures `pdflang` to `pt-BR` or `en-US`, directing screen readers to use the proper voice engine and pronunciation rules.

---

## 16. License and Copyright

- **LaTeX Class (`SBCart.cls`)**: Distributed under the [LaTeX Project Public License (LPPL 1.3c)](http://www.latex-project.org/lppl.txt).
- **Document Templates**: Distributed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- Copyright 2020--2026 Sociedade Brasileira de Computação (SBC) — `publicacoes@sbc.org.br`.
