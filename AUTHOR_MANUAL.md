# Comprehensive Author Manual — SBCArt
**Brazilian Computer Society (SBC)**  
*Information Technology Directorate (DTI/SBC)*  

---

## 1. Introduction and Welcome

Dear Author,

Welcome to **SBCArt**, the unified official scientific publication standard of the **Brazilian Computer Society (SBC)**. SBCArt is the mandatory template for all conference proceedings (CSBC, SBSeg, SBBD, IHC, ERs, SBRC, etc.), symposiums, journals indexed in the **SBC OpenLib (SOL)** digital repository, and submissions managed via the **JEMS3** editorial system.

SBCArt was engineered to establish Brazilian scientific output as an international reference in **Digital Accessibility**, **Modern Typography**, and **Editorial Efficiency**. This manual provides detailed instructions for authors, reviewers, and editors to produce papers of the highest scholarly rigor that are completely usable and intelligible to everyone—with or without disabilities—leveraging modern assistive technologies (such as screen readers, screen magnifiers, refreshable Braille displays, and keyboard navigation).

---

## 2. Choosing Your Authoring Environment: LaTeX vs. Microsoft Word

SBCArt offers **100% visual and structural parity** between two supported environments:

| Feature | LaTeX (`latex/SBCArt.cls`) | Microsoft Word (`docx/SBCArt.docx`) |
| :--- | :--- | :--- |
| **Target Audience** | Authors familiar with code, equations, and BibTeX | Authors accustomed to WYSIWYG editing |
| **Engine / Format** | pdfLaTeX (TeX Live 2023+ recommended) | Microsoft Word 2016+, Office 365, LibreOffice |
| **Image Accessibility** | Mandatory `\accessiblefigure` / `\figuraacessivel` macros | Built-in "Edit Alt Text..." panel |
| **Multiple Images (Subfigures)** | Semantic `minipage` or `subcaption` package | Borderless tables or panels with individual alt text |
| **Flexible / Full-width Tables** | `tabularx`, `adjustbox`, `table*`, and `booktabs` | Native tables with repeated headers and auto-fit |
| **Pseudocode / Algorithms** | `algorithm` + `algpseudocode` (numbered lines) | `SBCAlgoritmo` style (monospace font & shaded background) |
| **JEMS3 / SOL Metadata** | Injected natively into PDF header (XMP / PDF/UA) | Requires post-processing via `tools/metadados-docx.py` |
| **Assistive Math** | Phonetic math reading via `axessibility` | Native Word equations (OMML/MathML) |
| **Compilation Speed** | Sub-second (<1s with pdfLaTeX, ideal for Overleaf) | Standard Word document saving |

Both ecosystems fully comply with national and international accessibility regulations. Choose the platform where you and your co-authors work most effectively.

---

## 3. Parametrized Options Matrix

SBCArt consolidates all editorial variations into a single class file.

### 3.1 LaTeX Syntax
In your `.tex` document preamble, configure desired options in the `\documentclass` declaration:

```latex
\documentclass[autoresTradicional]{SBCArt}
```

The template accepts options in **English** and **Portuguese** interchangeably:

1. **Column Layout**:
   - `onecolumn`, `singlecolumn`, or `umacoluna` (*Default, strongly recommended for accessibility*): Single-column formatting (17.5 cm text width). Eliminates layout reading order jumps, facilitates text zoom on small screens, and provides uninterrupted screen reader flow.
   - `twocolumn` or `duascolunas`: Traditional two-column layout (8.0 cm column width, 0.8 cm column separator). Broad floats spanning both columns must use `figure*` and `table*`.

2. **Peer Review Mode**:
   - `singleblind`, `notblind`, or `aberto` (*Default*): Open review with author names, affiliations, emails, interactive ORCID badges, acknowledgements, and funding information visible.
   - `doubleblind`, `blind`, `anonymous`, or `duplocego`: Anonymous submission for double-blind peer review. Author names, affiliations, emails, ORCID badges, acknowledgements, and funding sections are automatically suppressed and replaced with anonymization markers without disrupting pagination or cross-references.

3. **Author Disposition**:
   - `autoresTradicional` or `authorsTraditional` (*Canonical default and base of examples*): Each author is placed on their own dedicated line, followed by their respective institution, email, and ORCID link. Eliminates cognitive decoupling of distant superscripts and ensures seamless linear audio reading in assistive technologies.
   - `autoresEmLinha` or `authorsRunIn`: Maintained as an alias for backwards compatibility.

4. **Primary Document Language**:
   - `portuguese` or `portugues` (*Default*): Portuguese hyphenation and section labels ("Resumo", "Figura", "Tabela", "Algoritmo", "Referências").
   - `english` or `ingles`: English hyphenation and section labels ("Abstract", "Figure", "Table", "Algorithm", "References").
   - `spanish` or `espanhol`: Spanish hyphenation and section labels ("Resumen", "Figura", "Tabla", "Algoritmo", "Referencias").

5. **Typographic Family**:
   - `sans` or `semserifa` (*Default*): Sans-serif font (Nimbus Sans / Arial), recommended by accessibility specialists for superior screen legibility.
   - `serif` or `comserifa`: Classical serif font (Nimbus Roman / Times New Roman).

6. **Page Numbering**:
   - Disabled by default (*Final camera-ready manuscripts for SBC proceedings and journals*).
   - `pagenumbers`, `numeropaginas`, or `numeracaopaginas`: Displays footer page numbering during drafts or review rounds.

7. **Hyperlink Colors**:
   - `colorlinks` or `linkscomcor` (*Default*): Hyperlinks colored in institutional blue `#1051C1` (6.4:1 contrast ratio) with permanent underlining.
   - `nocolorlinks` or `semlinkscomcor`: Monochromatic links for pure black-and-white physical printing.

### 3.2 Microsoft Word Templates
Pre-configured templates are available in the `docx/` folder:
- `docx/SBCArt.docx` — Single column, Portuguese, named authors;
- `docx/SBCArt_2col.docx` — Two columns, Portuguese, traditional layout;
- `docx/SBCArt_doubleblind.docx` — Anonymous single-column submission;
- `docx/SBCArt_en.docx` — Single column, English;
- `docx/SBCArt_es.docx` — Single column, Spanish.

---

## 4. Title, Authors, Institutions, and ORCID Identifiers

### 4.1 Title and Translated Title
Declare the title in the preamble. Non-English articles must supply an English translated title for international indexing:

```latex
% English primary title with Portuguese translation:
\title{SBCArt: Guidelines and Manual for the New Official SBC Article Template}
\translatedtitle{SBCArt: Diretrizes e Manual do Novo Modelo Oficial de Artigos da SBC}

% Or using Portuguese commands:
% \titulo{...}
% \titulotraduzido{...}

% Running headers:
\shorttitle{SBCArt Template Manual} % or \titulocurto{...}
\shortauthor{Example et al. (2026)} % or \autorcurto{...}
```

### 4.2 Author-per-Line Structure (Name, Institution, Email, and ORCID)
In SBCArt, **each author is displayed on their own dedicated line**, containing their bold name, respective institution (in italic), hyperlinked email, and textual ORCID link:

$$\text{\textbf{Author Name}} \ \text{\textendash} \ \text{\textit{Institution}} \ \text{\textendash} \ \text{\texttt{email@domain.edu}} \ \text{\textendash} \ [\text{iD: ORCID}]$$

This direct arrangement removes the cognitive overhead of resolving distant superscript numbers and guarantees uninterrupted sequential listening in assistive technologies (NVDA, JAWS, VoiceOver), adhering to the CEIHC accessibility recommendations (Sacramento, Rodrigues and Oliveira, 2026).

### 4.3 Registering Authors in LaTeX
Register each author individually using `\author{...}` or `\autor{...}`:

```latex
\author
  {
    first=João,
    middle=da Silva,
    last=Exemplo,
    email=joao@uniexemplo.edu.br,
    institution={UniExemplo,IMT},
    country=Brazil,
    orcid=0000-0002-1825-0097,
  }

\author
  {
    first=Maria,
    middle=dos Santos,
    last=Modelo,
    email=maria@instmodelo.org.br,
    institution={IMT},
    country=Brazil,
    orcid=0000-0001-5109-3700,
  }

% Institutional mappings:
\institution{UniExemplo}{Universidade de Exemplo (UniExemplo)}
\institution{IMT}{Instituto Modelo de Tecnologia (IMT)}
```

#### Automated Features in LaTeX:
- **Textual In-line ORCID Hyperlink & Full Parity**: The `[iD: 0000-...]` identifier is rendered as hyperlinked text linking directly to the verified profile (`https://orcid.org/...`), maintaining 100% parity between LaTeX and Word without graphic icons.
- **Double-Blind Anonymization**: When `doubleblind` mode is enabled, author information is completely suppressed and replaced by an anonymous review notice.

---

## 5. Abstract, Resumo, Resumen, and Keywords

SBCArt natively supports bilingual abstracts adhering to international publishing standards.

### 5.1 LaTeX Syntax
You can declare abstracts in the preamble (via macro) or immediately following `\maketitle` (via environment):

```latex
%% Method 1: Preamble macros (recommended):
\abstract{This paper presents SBCArt, the new official article template of the SBC...}
\keywords{SBCArt \sep Digital Accessibility \sep PDF/UA \sep JEMS3}

\resumo{Este artigo apresenta o novo modelo oficial de artigos da SBC...}
\palavraschave{SBCArt \sep Acessibilidade Digital \sep PDF/UA \sep JEMS3}

%% Method 2: Document body environments:
\begin{abstract}
This paper outlines the architecture...
\end{abstract}

\begin{resumo}
Este artigo descreve a arquitetura...
\end{resumo}
```

### 5.2 Abstract Ordering by Language
1. **English Manuscript (`english`)**:
   - `\abstract` with `\keywords` comes first;
   - `\resumo` with `\palavraschave` comes next, preceded by the Portuguese `\translatedtitle`.
2. **Portuguese Manuscript (`portuguese`)**:
   - `\resumo` with `\palavraschave` comes first;
   - `\abstract` with `\keywords` comes next, preceded by the English `\translatedtitle`.
3. **Spanish Manuscript (`spanish`)**:
   - `\resumen` with `\palabrasclave` comes first;
   - `\abstract` with `\keywords` comes next, preceded by the English `\translatedtitle`.

---

## 6. Peer Review: Double-blind vs. Single-blind

The SBC editorial process adheres to strict peer review policies:

### 6.1 Open Review (Single-blind)
Configured with `\documentclass[singleblind,autoresTradicional]{SBCArt}` or `\documentclass[autoresTradicional]{SBCArt}`:
- All author names, affiliations, emails, and ORCID badges are displayed;
- Acknowledgements (`\acknowledgements`) and funding statements (`\funding`) are printed normally.

### 6.2 Anonymous Submission (Double-blind)
Configured with `\documentclass[doubleblind,autoresTradicional]{SBCArt}` (or `anonymous`):
- **Automatically suppressed by the template**:
  - Author names, affiliations, emails, and ORCID badges;
  - Acknowledgements and funding sections;
  - Document author metadata in PDF catalog and XMP schema;
  - Replaced by a clean notice: `[Paper submitted for anonymous evaluation (Double-blind review)]`.
- **Mandatory Author Guidelines**:
  1. **Self-Citations**: Never write *"In our previous paper [3], we proved..."*. Write *"In prior work, Silva et al. [3] proved..."*.
  2. **Code & Data Repositories**: Do not link personal GitHub/GitLab accounts that include user identity in the URL. Use anonymous services (such as *Anonymous GitHub*) or state that *"data and code will be made available upon publication"*.
  3. **Grant Names / Numbers**: Do not disclose identifiable funding agency grant titles or numbers that can be looked up in public research databases.

---

## 7. Column Formatting: Single-column vs. Double-column

### 7.1 Single-column (`onecolumn` or `singlecolumn`) — *SBC Recommended Standard*
- **Text Width**: 17.5 cm continuous line width;
- **Accessibility Advantages**:
  - **Linear Flow**: Reading via screen readers and Braille displays proceeds strictly sequentially without jarring jumps;
  - **Reflow & Magnification**: Low-vision users magnifying the text to 200% or 300% can scroll vertically without horizontal panning;
  - **Mobile Readability**: Renders cleanly on tablets and mobile screens.

### 7.2 Double-column (`twocolumn`) — *Classic Layout*
- **Column Dimensions**: 8.0 cm width per column, 0.8 cm column separator;
- **Float Management**:
  - Floats fitting within a single column use standard `\begin{figure}` and `\begin{table}`;
  - Wide floats spanning **both columns** must use starred environments: `\begin{figure*}` and `\begin{table*}`. Starred floats are placed at the top of the next page by LaTeX.

---

## 8. Accessible Figures and Images

Under standard **ABNT NBR 17225:2024** and SBC accessibility regulations, **every image must have meaningful alternative text**. Images lacking descriptions will trigger an intentional compile error in `SBCArt.cls`.

### 8.1 Canonical Bilingual Macros
SBCArt provides four equivalent macros, all equipped with native interactive hover tooltip (`/TU`) support for assistive technology:

```latex
% Option 1: Canonical English syntax
\begin{figure}[htbp]
  \centering
  \accessiblefigure{Detailed alternative text describing visual findings for screen readers}{width=0.85\linewidth}{figuras/my_graphic}
  \caption{Printed caption in the document.}
  \label{fig:example1}
\end{figure}

% Option 2: Canonical Portuguese syntax
\begin{figure}[htbp]
  \centering
  \figuraacessivel{Texto alternativo detalhado para leitor de tela}{width=0.85\linewidth}{figuras/meu_grafico}
  \caption{Legenda impressa no documento.}
  \label{fig:example2}
\end{figure}

% Option 3: Compact English syntax (\sbcimage[options]{file}{alt})
\begin{figure}[htbp]
  \centering
  \sbcimage[width=\linewidth]{figuras/my_graphic}{Comprehensive alternative description of figure.}
  \caption{Printed caption.}
  \label{fig:example3}
\end{figure}

% Option 4: Compact Portuguese syntax (\sbcfigura[opcoes]{arquivo}{alt})
\begin{figure}[htbp]
  \centering
  \sbcfigura[width=\linewidth]{figuras/meu_grafico}{Texto alternativo completo da imagem.}
  \caption{Legenda impressa.}
  \label{fig:example4}
\end{figure}
```

### 8.2 Sizing and Responsive Width Adaptation
To ensure figures never overflow text margins:
- **Single-column or within-column**: Use `width=\linewidth` or fractions like `width=0.85\linewidth`.
- **Responsive Context**: `\linewidth` adapts automatically to both single-column (17.5 cm) and double-column (8.0 cm) dimensions.
- **Aspect Ratio & Height Constraining**: To prevent overly tall images from breaking vertical page boundaries, lock aspect ratio:
  ```latex
  {width=0.85\linewidth, height=8cm, keepaspectratio}
  ```

### 8.3 Multiple Figures Side by Side (Subfigures and Panels)
When displaying multiple comparative panels side by side, **each subfigure must have its own individual alternative text**, in addition to the overall group caption.

#### Method 1: Using `minipage` (100% universal and ultra-fast on Overleaf)
Using `minipage` requires no extra packages and compiles instantly:

```latex
\begin{figure}[htbp]
  \centering
  % First subfigure (48% width)
  \begin{minipage}[b]{0.48\linewidth}
    \centering
    \accessiblefigure{Scatter plot of Algorithm A showing fast convergence at 50 epochs.}{width=\linewidth}{figuras/plot_a}
    \caption*{(a) Algorithm A Performance}
    \label{fig:sub_a}
  \end{minipage}
  \hfill
  % Second subfigure (48% width)
  \begin{minipage}[b]{0.48\linewidth}
    \centering
    \accessiblefigure{Scatter plot of Algorithm B showing oscillations until convergence at 120 epochs.}{width=\linewidth}{figuras/plot_b}
    \caption*{(b) Algorithm B Performance}
    \label{fig:sub_b}
  \end{minipage}
  \caption{Experimental comparison between Algorithms A and B: (a) fast convergence of A; (b) transient oscillations of B.}
  \label{fig:comparison}
\end{figure}
```

#### Method 2: Using the `subcaption` Package
If you prefer automatic LaTeX-managed `(a)` and `(b)` numbering, add `\usepackage{subcaption}` to your preamble:

```latex
\begin{figure}[htbp]
  \centering
  \begin{subfigure}[b]{0.48\linewidth}
    \centering
    \accessiblefigure{Master node architecture including scheduler and memory monitor.}{width=\linewidth}{figuras/master_node}
    \caption{Master Node Architecture}
    \label{fig:master}
  \end{subfigure}
  \hfill
  \begin{subfigure}[b]{0.48\linewidth}
    \centering
    \accessiblefigure{Worker node architecture running containerized vector calculations.}{width=\linewidth}{figuras/worker_node}
    \caption{Worker Node Architecture}
    \label{fig:worker}
  \end{subfigure}
  \caption{Distributed computing cluster architecture.}
  \label{fig:cluster}
\end{figure}
```

### 8.4 Multichannel Redundancy in Charts
Colorblind individuals (protanopia, deuteranopia, tritanopia, or monochromacy) cannot distinguish data series based solely on color hue. Every visual distinction in charts must possess **multichannel redundancy**:
1. **Color Channel**: High-contrast accessible palette (e.g., *Viridis*, *ColorBrewer*);
2. **Stroke Style Channel**: Solid, dashed, dotted, or dash-dot line styles;
3. **Geometric Marker Channel**: Distinct symbols on each series (circles $\bullet$, squares $\blacksquare$, triangles $\blacktriangle$, diamonds $\blacklozenge$);
4. **Direct Labeling**: Place data labels directly adjacent to curves whenever possible, avoiding distant legend lookups.

---

## 9. Accessible Tables and Table Resizing

Tables must be structured exclusively for tabular data, never for page layout.

### 9.1 Table Accessibility Rules
- **Semantic Headers**: The top row must contain distinct header cells (`\textbf{...}`). Screen readers associate data cells with their respective column header.
- **Clean Horizontal Rules (`booktabs`)**: Use `\toprule` at the top, `\midrule` below headers, and `\bottomrule` at the base.
- **No Vertical Lines**: SBCArt strictly prohibits vertical column separators `|` (use `{llr}`, never `{|l|l|r|}`). Vertical lines clutter the layout and hinder users with low vision or dyslexia.
- **Right Alignment for Numbers**: Align numerical data to the right (`r`) to maintain decimal alignment.

### 9.2 Standard Table (Natural Width)
```latex
\begin{table}[htbp]
  \caption{Performance metrics of evaluated models.}
  \label{tab:performance}
  \centering
  \begin{tabular}{llrr}
    \toprule
    \textbf{Model} & \textbf{Paradigm} & \textbf{Accuracy (\%)} & \textbf{Latency (ms)} \\
    \midrule
    SBC-Linear     & Heuristic         & 94.8                   & 12.4                  \\
    SBC-DeepNet    & Neural            & 98.2                   & 45.8                  \\
    \bottomrule
  \end{tabular}
\end{table}
```

### 9.3 Table Auto-Fitting Text Width (`tabularx`)
When a table contains lengthy descriptive text and needs to fit exactly within the text margins, use `tabularx` with `X` columns:

```latex
% In preamble: \usepackage{tabularx}
\begin{table}[htbp]
  \caption{Detailed comparison of proposed architectural approaches.}
  \label{tab:comparative}
  \centering
  \begin{tabularx}{\linewidth}{lXrr}
    \toprule
    \textbf{Method} & \textbf{Functional Description and Access Characteristics} & \textbf{Complexity} & \textbf{Score} \\
    \midrule
    Traditional     & Uses disconnected superscripts linking to distant footnotes. & $O(n^2)$ & 4.2 \\
    SBCArt Linear   & In-line sequential authors, institutions, and verified links. & $O(n)$ & 9.8 \\
    \bottomrule
  \end{tabularx}
\end{table}
```

### 9.4 Resizing with `adjustbox` or `\resizebox`
When a technical table has many numerical columns slightly exceeding the column width, you can resize the table block:

```latex
% Using adjustbox (in preamble: \usepackage{adjustbox}):
\begin{table}[htbp]
  \caption{Consolidated benchmark evaluation matrix.}
  \label{tab:benchmark}
  \centering
  \begin{adjustbox}{width=\linewidth}
  \begin{tabular}{lcccccc}
    \toprule
    \textbf{Benchmark} & \textbf{T1} & \textbf{T2} & \textbf{T3} & \textbf{T4} & \textbf{T5} & \textbf{Mean} \\
    \midrule
    Scenario Alpha     & 12.3        & 14.1        & 11.8        & 12.0        & 13.5        & 12.74         \\
    Scenario Beta      & 45.0        & 42.8        & 44.1        & 43.9        & 46.2        & 44.40         \\
    \bottomrule
  \end{tabular}
  \end{adjustbox}
\end{table}
```

> **Accessibility Note**: Avoid shrinking tables excessively (fonts smaller than 8pt become illegible to low-vision readers). If a table is excessively wide in two-column mode, use `\begin{table*} ... \end{table*}` across both columns rather than compressing it.

---

## 10. Pseudocode and Accessible Algorithms

SBCArt includes native support for `algorithm` and `algpseudocode`, configured for screen reader phonetic reading and fast compilation.

### 10.1 Complete Structured Algorithm Example
```latex
\begin{algorithm}[htbp]
  \caption{Breadth-First Search with Predecessor Recording (BFS)}\label{alg:bfs}
  \begin{algorithmic}[1]
    \Require Graph $G = (V, E)$, source vertex $s \in V$
    \Ensure Distance array $d$ and predecessor tree $\pi$
    \Statex \Comment{\emph{Initialization of distances and predecessors}}
    \ForAll{$v \in V \setminus \{s\}$}
      \State $d[v] \gets \infty$, $\pi[v] \gets \text{NIL}$
    \EndFor
    \State $d[s] \gets 0$, $\pi[s] \gets \text{NIL}$
    \State $Q \gets \text{empty queue}$; \Call{Enqueue}{$Q, s$}
    \While{$Q \neq \emptyset$}
      \State $u \gets$ \Call{Dequeue}{$Q$}
      \ForAll{neighbor $v \in \text{Adj}[u]$}
        \If{$d[v] = \infty$}
          \State $d[v] \gets d[u] + 1$
          \State $\pi[v] \gets u$
          \State \Call{Enqueue}{$Q, v$}
        \EndIf
      \EndFor
    \EndWhile
    \State \Return $d, \pi$
  \end{algorithmic}
\end{algorithm}
```

### 10.2 Algorithm Best Practices
- **Line Numbering (`[1]`)**: Always enable line numbering so you can cite specific statements in prose (e.g., *"as shown in line 7 of Algorithm~\ref{alg:bfs}"*).
- **Clear Inputs and Outputs**: Always specify `\Require` (Inputs) and `\Ensure` (Outputs).
- **Standard Mathematical Operators**: Avoid ambiguous characters; use standard symbols that screen readers verbalize correctly.

---

## 11. Accessible URLs and Hyperlinks

### 11.1 The Golden Rule of Hyperlink Accessibility
Standard **ABNT NBR 17225** and **WCAG 2.2** Success Criterion 2.4.4 (*Link Purpose in Context*) mandate:

> **FORBIDDEN**: Never write vague, uninformative link texts such as:
> - ❌ *"click here"*
> - ❌ *"in this link"*
> - ❌ *"visit"*
> - ❌ *"more info"*
> - ❌ A raw URL in the middle of a sentence like *"see https://sol.sbc.org.br for details"*

> **MANDATORY**: Link text must explicitly describe the **target and content** of the linked destination:
> - ✔️ *"Browse the \href{https://sol.sbc.org.br}{SBC OpenLib (SOL) Digital Repository} for full access."*
> - ✔️ *"Source code and replication artifacts are available on the \href{https://zenodo.org}{Zenodo Archive}."*

### 11.2 Why This Matters for Blind Users
Screen reading software (NVDA, JAWS, VoiceOver) features dedicated shortcut keys to open a **Links List Dialog** (e.g., `Insert + F7` in NVDA). Blind researchers often navigate documents by scanning this list. If your paper contains ten links reading *"click here"*, a screen reader announces *"click here, click here, click here"*, leaving the user with zero indication of where each link leads.

### 11.3 Long URLs in Footnotes
For bibliography citations or supplementary links, use `\url{...}`:
```latex
\footnote{Available on the proceedings portal: \url{https://sol.sbc.org.br/index.php/anais}}
```
SBCArt's `hyperref` setup automatically breaks long URLs cleanly across lines without overflowing margins.

### 11.4 Permanent Underlining
In accordance with WCAG 2.2 Criterion 1.4.1 (*Use of Color*), links in SBCArt do not rely solely on color (`#1051C1`), but feature **permanent underlining** (`\uline`), allowing colorblind individuals to recognize interactive elements immediately.

---

## 12. Post-Text Sections: Contributions, Acknowledgements, and Funding

SBCArt introduces structured statements aligning with international Open Science standards (CRediT taxonomy):

```latex
%% Preamble Declarations:
\authorcontributions{J.S.E. conceived the model and methodology. M.S.M. and C.E.F. conducted the experiments. A.P.D. performed manuscript review.}
% Or in Portuguese: \contribuicoes{...}

\acknowledgements{We thank the SBC Accessibility Committee for technical guidance.}
% Or in Portuguese: \agradecimentos{...}

\funding{This research was funded by CAPES (Finance Code 001) and CNPq (Grant 300000/2026-0).}
% Or in Portuguese: \financiamento{...}

\dataavailability{Experimental datasets and replication scripts are openly available on Zenodo.}
% Or in Portuguese: \disponibilidadedados{...}
```

### Double-blind Behavior:
When `doubleblind` mode is enabled, `\acknowledgements` and `\funding` are **automatically hidden**, preventing inadvertent author identification during review.

---

## 13. Appendices and Annexes

SBCArt provides semantic commands for supplementary materials at the end of the manuscript:

```latex
%% To include Appendices (supplementary material authored by the RESEARCHERS THEMSELVES):
\appendix % or \apendice
\section{Formal Proofs of Convergence}
We present here the analytic proofs of asymptotic convergence...

\section{Detailed Experimental Configuration}
Complete hardware configurations and software library versions...

%% To include Annexes (material from THIRD PARTIES or external documents):
\anexo
\section{Informed Consent Form}
Full transcription of the document submitted to the Institutional Ethics Review Board...
```

- **Conceptual Difference**:
  - **Appendix (`\appendix` / `\apendice`)**: Created by the paper authors (extended code, mathematical proofs, supplementary figures);
  - **Annex (`\anexo`)**: Third-party material not authored by the researchers (official forms, legal texts, standardized questionnaires).

---

## 14. SBC Official Visual Identity, Institutional Palette, and Semantic Callouts

SBCArt combines rigorous academic formatting with the official visual identity of the Brazilian Computer Society (SBC). The visual specifications are derived from the *SBC Visual Identity Usage Manual* and calibrated according to the *CEIHC/SBC Digital Accessibility Technical Report* (Sacramento, Rodrigues & Oliveira, 2026), ensuring aesthetic harmony without sacrificing compilation speed or digital accessibility (WCAG 2.2 AAA and ABNT NBR 17225).

### 14.1 Institutional Color Palette and Calibrated Contrast

| Visual Element | Official SBC Reference | Calibrated Hex Code | Contrast Ratio | Conformance Level | Primary Usage |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Institutional Blue** | Process Blue C/U (`#1479BE` / `#1A79BF`) | `#1051C1` | **6.4:1** on white | WCAG 2.2 AAA | Permanently underlined hyperlinks, abstract sidebar, `destaque` and `definicao` boxes. |
| **Institutional Green** | Pantone 3278 C/U (`#0A846C` / `#0D856C`) | `#0D856C` | **4.75:1** on white | WCAG 2.2 AA | Example boxes (`exemplo`), technical illustrations, and header rule segment. |
| **Institutional Yellow**| Pantone 7548 C/U (`#F5C414` / `#F6C61D`) | `#F6C61D` | Visual Accent | Brand Identity | Header rule segment. |
| **Warning Amber** | Accessible Amber Alert | `#D97706` | **4.8:1** on white | WCAG 2.2 AA | Warning and ethical consideration boxes (`aviso` / `warning`). |
| **Dark Gray (Text)** | Pantone Cool Gray 11 C/U (`#808184`) | `#6E6E6E` | **5.9:1** on white | WCAG 2.2 AA | Translated subtitles, license text, note boxes, and gray header rule segment. |
| **Light Gray (Border)** | Pantone Cool Gray 4 C/U (`#D1D3D4`) | `#CBD5E1` | Subtle Divider | Visual Comfort | Subtle dividing rules and structural transition borders. |
| **Soft Callout Tint** | Slate 50 | `#F8FAFC` | **> 20:1** with black text | WCAG 2.2 AAA | Low eye-strain background shading for callouts and abstract box. |

> [!NOTE]
> **Scientific Rationale for Calibration:** The raw print logo blue (`#1479BE`) provides a 3.6:1 contrast ratio on white, below the 4.5:1 threshold required by WCAG AA and ABNT NBR 17225. Calibrating to `#1051C1` preserves SBC's authentic blue identity while achieving 6.4:1 contrast (WCAG AAA). Similarly, `#6E6E6E` guarantees 5.9:1 contrast for subtitles and secondary metadata.

### 14.2 Semantic Callout Boxes
To highlight core findings, technical caveats, practical examples, and formal definitions without performance penalties, SBCArt provides five lightweight native environments:

- `\begin{destaque}[Title]` / `\begin{takeaway}[Title]` (SBC Blue `#1051C1`): Key takeaways and core conclusions.
- `\begin{definicao}[Title]` / `\begin{definition}[Title]` (SBC Blue `#1051C1`): Formal definitions and theorems.
- `\begin{observacao}[Title]` / `\begin{note}[Title]` (Slate `#475569`): Methodological considerations and technical notes.
- `\begin{exemplo}[Title]` / `\begin{example}[Title]` (SBC Green `#0D856C`): Empirical demonstrations and test cases.
- `\begin{aviso}[Title]` / `\begin{warning}[Title]` (Amber `#D97706`): Anonymization, ethics, and accessibility warnings.

*In Microsoft Word*, apply the corresponding styles: `SBCDestaque`, `SBCDefinicao`, `SBCObservacao`, `SBCExemplo`, and `SBCAviso`.

### 14.3 Balanced Four-Color Header Stripe
Beneath the Creative Commons CC BY 4.0 license line on the first page, SBCArt features an institutional colored rule showcasing SBC's four official colors in perfectly balanced proportions (25% each): Blue (`#1051C1`), Yellow (`#F6C61D`), Green (`#0D856C`), and Gray (`#6E6E6E`), separated by clean 2pt micro-spaces. This delivers instant visual distinction without raster image overhead.

### 14.4 Redundant Channel Encoding in Figures
In accordance with SBC's *Plain Language Data Visualizations Guide* (Oliveira, Cappelli & Oliveira, 2023) and CEIHC recommendations (2026):
1. **Never rely on color alone** to convey information or distinguish series.
2. In line charts, combine line colors with distinct patterns (solid, dashed, dotted) and unique geometric markers (circles, triangles, squares).
3. Place direct labels beside data points whenever layout allows, reducing memory load.

---

## 15. References and Citations

SBCArt relies on BibTeX with two official styles located in `latex/`:
- `sbc.bst`: Author-date citation system (*Standard recommended by SBC*);
- `sbc-num.bst`: Numerical citation system.

### 15.1 In-text Citations
- **Parenthetical Citation**: Use `\cite{key}`:
  ```latex
  Digital accessibility frameworks were formalized in previous studies~\cite{Knuth:96,floats2014}.
  ```
  *Rendered output*: `(Knuth, 1996; Floats, 2014)`.
- **In-text Author Citation**: Use `\textcite{key}` (or `\citeonline{key}`):
  ```latex
  As demonstrated by \textcite{Knuth:96}, digital typography requires...
  ```
  *Rendered output*: `Knuth (1996)`.

### 15.2 Printing the Bibliography and JEMS3 Markers
Where references should appear (typically before appendices):
```latex
\SBCprintbibliography % or \SBCimprimirbibliografia
```
This command automatically inserts invisible technical markers (`##init_bibliography##` and `##end_bibliography##`), ensuring accurate automatic reference parsing in JEMS3.

---

## 16. Overleaf Optimization Guide

Overleaf imposes hard memory limits and compilation timeouts (typically 1–2 minutes on standard accounts). SBCArt has been specially optimized for Overleaf:

1. **Mandatory Compiler**: Set the project compiler to **pdfLaTeX** (*Menu* $\rightarrow$ *Compiler* $\rightarrow$ *pdfLaTeX*). Do not select LuaLaTeX or XeLaTeX. pdfLaTeX with native Type 1 vector fonts compiles in under 1 second.
2. **Pure Typography Without Heavy Packages**: The template uses native Type 1 vector fonts and clean textual links, avoiding slow TikZ-based macros or extra images that exhaust Overleaf memory.
3. **No Cyclic Warnings**: The class was audited to avoid cyclic reference warnings in Overleaf's `latexmk` daemon.
4. **Submitting to Overleaf**:
   - Download the `latex/` folder from the repository;
   - Zip the contents into a single `.zip` file;
   - On Overleaf, select **New Project** $\rightarrow$ **Upload Project**;
   - Open `exemplo_SBCArt.tex` and click **Recompile**.

---

## 17. Microsoft Word Instructions

When using Microsoft Word, open `docx/SBCArt.docx`:

1. **Strict Use of Named Styles**:
   - `SBCAutorLinha`: Dedicated style for each author line (bold name, italic institution, email and ORCID links);
   - `SBCAutores`: Used for double-blind anonymization notice or legacy block;
   - `SBCInstituicoes`: Affiliations in italic (kept for compatibility);
   - `SBCEmail`: Monospace list of hyperlinked emails (kept for compatibility);
   - `SBCLink`: Hyperlink style with `#1051C1` color and underline;
   - `SBCResumo` and `SBCPalavrasChave`: Abstract and keywords with institutional blue sidebar and soft tint;
   - `Heading1`, `Heading2`, `Heading3`: Section and subsection headings;
   - `SBCTexto` and `SBCTextoInicial`: Body paragraphs (10.5pt, 13.5pt line spacing);
   - `SBCDestaque`, `SBCDefinicao`, `SBCExemplo`, `SBCObservacao`, `SBCAviso`: Semantic callout boxes;
   - `SBCAlgoritmo`: Pseudocode with monospace font and shaded background;
   - `SBCReferencia`: Bibliography entries.
2. **Alt Text in Word**:
   - Right-click image $\rightarrow$ **Edit Alt Text...**;
   - Write a complete description of visual findings.
3. **Tables in Word**:
   - Check **Repeat Header Rows** in table properties;
   - Avoid complex vertical cell merging;
   - Apply `SBCLegenda` style to table captions.
4. **Mandatory XMP Metadata Injection**:
   - After exporting PDF from Word, run in terminal:
     ```bash
     python3 tools/metadados-docx.py docx/my_paper.docx docx/my_paper.pdf
     ```
   - This records authors, title, and PDF/UA tags for JEMS3 submission.

---

## 18. Pre-Submission Interactive Checklist

Before submitting your final PDF to JEMS3, verify every item below:

- [ ] **Clean Compilation**: Compiles without errors or undefined reference warnings (`LaTeX Warning: Reference undefined`).
- [ ] **Authors & Affiliations per Line**: Each author is formatted on their own dedicated line with respective institution, email, and ORCID link.
- [ ] **Hover-Enabled Figures**: All graphics use `\accessiblefigure` (or `\figuraacessivel`) with descriptive alternative text.
- [ ] **Subfigures with Individual Alt**: Multi-panel figures include individual alternative text for every panel.
- [ ] **Multichannel Charts**: Data series do not rely solely on color (they use line styles, geometric markers, or direct labels).
- [ ] **Accessible Tables**: Tables use `booktabs`, contain no vertical lines `|`, and wide tables use `tabularx`, `adjustbox`, or `table*`.
- [ ] **Semantic Callouts Applied**: Key takeaways, definitions, notes, examples, or warnings use official environments (`destaque`, `definicao`, `exemplo`, `observacao`, `aviso`).
- [ ] **Numbered Algorithms**: Pseudocode uses `algorithm` and `algpseudocode` with line numbers (`[1]`).
- [ ] **Accessible Hyperlinks**: No link uses vague text like "click here" or raw URLs in running text. All links have meaningful anchor text and underlines.
- [ ] **Double-Blind Review (if required)**: The `doubleblind` option is active, and no first-person self-citations or grant names are disclosed.
- [ ] **JEMS3 Metadata Filled**: Fields in `\metadata` (`publicationTitle`, `publicationAcronym`, `idjems`, `publicationYear`) are completed.
- [ ] **Metadata Injected (if Word)**: The `tools/metadados-docx.py` script was run on the Word-generated PDF.
- [ ] **A11y Test Validated**: Automated test `python3 tools/a11y.py` achieved a score of 9/11 to 11/11.

---

## 19. Institutional Support and Contact

For technical questions, suggestions, or template inquiries:

- **Information Technology Directorate (DTI/SBC)**: [dti@sbc.org.br](mailto:dti@sbc.org.br)
- **SBC Publications Directorate**: [publicacoes@sbc.org.br](mailto:publicacoes@sbc.org.br)
- **Official GitHub Repository**: [https://github.com/sociedadebrasileiradecomputacao/SBCArt](https://github.com/sociedadebrasileiradecomputacao/SBCArt)

*The Brazilian Computer Society thanks you for advancing open, universally accessible, and inclusive computer science!*

