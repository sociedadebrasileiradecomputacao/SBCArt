# LaTeX Author Manual — SBCArt
**Brazilian Computer Society (SBC)**  
*Information Technology Directorate (DTI/SBC)*  

---

## 1. Overview and Architecture

**SBCArt** for LaTeX is distributed through the official `SBCArt.cls` class. It has been engineered to comply with SBC editorial and digital accessibility regulations while ensuring maximum **usability** and **sub-second compilation speed**:

- **Mandatory Engine:** **pdfLaTeX** (TeX Live 2023+ or standard Overleaf).
- **Sub-Second Compilation (<1s):** Powered by native Type 1 vector fonts (`txfonts` / Nimbus), pre-rendered PDF vector badges, and streamlined macros. Prevents timeouts and memory exhaustion on free Overleaf tiers.
- **Native Digital Accessibility (PDF/UA-1):** Seamless integration with `axessibility` (phonetic mathematical speech output), `hyperxmp` (XMP metadata schema), interactive image annotations with hover tooltips (`/TU`), and strict contrast ratios (WCAG 2.2 AA/AAA).

---

## 2. Directory Layout (`latex/`)

```text
latex/
├── SBCArt.cls                 # Primary class file (DO NOT MODIFY)
├── bibliografia.bib           # BibTeX bibliography database
├── sbc.bst                    # Official author-date BibTeX style (SBC / ABNT)
├── sbc-num.bst                # Official numerical BibTeX style
├── exemplo_SBCArt.tex         # Portuguese canonical example (1 column, open review)
├── exemplo_SBCArt_en.tex      # English official example
├── exemplo_SBCArt_es.tex      # Spanish official example
├── exemplo_SBCArt_2col.tex    # Two-column layout example
├── exemplo_SBCArt_doubleblind.tex # Double-blind anonymous review example
├── logos/
│   └── envelope.pdf           # Contact icon
└── figuras/                   # High-resolution vector (PDF) or bitmap (PNG) graphics
    ├── page-layout.pdf
    ├── graph-functions.pdf
    └── xkcd_552_correlation.png
```

---

## 3. Class Options Matrix (`\documentclass`)

Configure your manuscript directly in the document preamble:

```latex
\documentclass[autoresTradicional]{SBCArt}
```

The class supports equivalent options in **English** and **Portuguese**:

| Setting | English Options | Portuguese Options | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Columns** | `onecolumn`, `singlecolumn` | `umacoluna` | **Yes** | Single-column format (17.5 cm width). Recommended for accessibility and screen reading. |
| | `twocolumn` | `duascolunas` | No | Classic two-column format (8.0 cm columns, 0.8 cm gutter). |
| **Review** | `singleblind`, `notblind` | `aberto` | **Yes** | Open review with author names, affiliations, ORCIDs, and funding visible. |
| | `doubleblind`, `blind`, `anonymous` | `duplocego`, `anonimo` | No | Anonymous review. Suppresses names, emails, ORCID badges, and funding statements. |
| **Authorship**| `autoresTradicional` | `authorsTraditional` | **Yes** | **Base of examples**: Horizontal author names with ORCID links, followed by institutions and emails. |
| | `autoresEmLinha` | `authorsRunIn` | No | Alternative list format for authors. |
| **Language** | `english` | `ingles` | No | English labels and hyphenation ("Abstract", "Table", etc.). |
| | `portuguese`, `brazilian` | `portugues` | **Yes** | Portuguese labels and hyphenation ("Resumo", "Tabela", etc.). |
| | `spanish` | `espanhol` | No | Spanish labels and hyphenation ("Resumen", "Tabla", etc.). |
| **Typography**| `sans` | `semserifa` | **Yes** | Sans-serif family (Nimbus Sans / Arial). Optimal for screen legibility. |
| **Page Numbers**| `pagenumbers` | `numeropaginas` | No | Enables page numbers in footers for draft reviews. |
| **Links** | `colorlinks` | `linkscomcor` | **Yes** | Links in institutional blue `#1051C1` with permanent underlining. |

### 3.1 Practical Configuration Examples

The `autoresTradicional` parameter is adopted as the canonical base in all example manuscripts:

```latex
% Official base example (single column, open review, Portuguese, traditional horizontal authors):
\documentclass[autoresTradicional]{SBCArt}

% Two-column manuscript with traditional authorship:
\documentclass[twocolumn,autoresTradicional]{SBCArt}

% Anonymous double-blind review submission:
\documentclass[doubleblind,autoresTradicional]{SBCArt}

% English language article with traditional authorship:
\documentclass[english,autoresTradicional]{SBCArt}

% Spanish language article with serif typography:
\documentclass[spanish,serif,autoresTradicional]{SBCArt}
```

---

## 4. Preamble: Title, Authors, Institutions, and Metadata

### 4.1 Title and Translated Title
```latex
\title{SBCArt: Guidelines and Manual for the New Official SBC Article Template}
\translatedtitle{SBCArt: Diretrizes e Manual do Novo Modelo Oficial de Artigos da SBC}

% Running headers:
\shorttitle{SBCArt Template Manual} % or \titulocurto{...}
\shortauthor{Example et al. (2026)} % or \autorcurto{...}
```

### 4.2 Horizontal Author Arrangement, Affiliations, and Emails
Author names are arranged **horizontally** in a clean, unified line, accompanied by textual ORCID links and affiliation superscripts. Immediately below, the respective institutions (in italic) and emails (in monospace font with clickable links) are presented:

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

% Institutional mappings and physical addresses:
\institution{UniExemplo}{Universidade de Exemplo, Rua dos Exemplos, 0, Cidade Exemplo, Brazil}
\institution{IMT}{Instituto Modelo de Tecnologia, Av. das Amostras, 100, Cidade Modelo, Brazil}
```

### 4.3 Publication Metadata for JEMS3 and SBC OpenLib (SOL)
```latex
\metadata
  {
    publicationTitle={Brazilian Symposium on Computing (SBC 2026)},
    publicationAcronym={SBC 2026},
    idjems={12345},
    publicationYear=2026,
    bibstyle=sbc, % 'sbc' (author-date) or 'sbc-num' (numerical)
  }
```

---

## 5. Abstract, Resumo, and Keywords

Declare in the preamble:

```latex
\abstract{This paper presents the digital accessibility scientific guidelines...}
\keywords{SBCArt \sep Digital Accessibility \sep PDF/UA \sep JEMS3}

\resumo{Este artigo apresenta as diretrizes de escrita científica acessível...}
\palavraschave{SBCArt \sep Acessibilidade Digital \sep PDF/UA \sep JEMS3}
```

**Modern Editorial Design:**
The Abstract block is rendered automatically inside an institutional frame featuring a 2.5pt left accent bar in SBC blue (`#1051C1`) and a soft ice-gray background tint (`#F8FAFC`, black text contrast ratio 20.4:1, exceeding WCAG 2.2 AAA), followed by a subtle transition rule.

---

## 6. Accessible Figures

The `SBCArt.cls` class **mandates** meaningful alternative text for all figures. Figures without descriptions will trigger compile errors.

### 6.1 Basic Figure with Hover Tooltip
`\accessiblefigure` automatically injects a PDF `/TU` tooltip visible when hovering over the image in supported PDF viewers:

```latex
\begin{figure}[htbp]
  \centering
  \accessiblefigure
    {Block diagram illustrating three tiers: ingestion, distributed processing with load balancing, and persistence in relational storage.}
    {width=0.85\linewidth}
    {figuras/my_graphic}
  \caption{Modular architecture of proposed system (hover mouse to inspect alt text).}
  \label{fig:architecture}
\end{figure}
```

### 6.2 Aspect Ratio and Constrained Height
```latex
\accessiblefigure{Descriptive text}{width=0.8\linewidth, height=8cm, keepaspectratio}{figuras/flow}
```

### 6.3 Side-by-Side Subfigures (with `minipage`)
The `minipage` approach is the most stable and lightweight choice for Overleaf:

```latex
\begin{figure}[htbp]
  \centering
  % First subfigure (48% width)
  \begin{minipage}[b]{0.48\linewidth}
    \centering
    \accessiblefigure{Scatter plot of Algorithm A showing rapid convergence in 50 iterations.}{width=\linewidth}{figuras/plot_a}
    \caption*{(a) Algorithm A Performance}
    \label{fig:sub_a}
  \end{minipage}
  \hfill
  % Second subfigure (48% width)
  \begin{minipage}[b]{0.48\linewidth}
    \centering
    \accessiblefigure{Scatter plot of Algorithm B showing transient oscillations before stabilizing at 120 iterations.}{width=\linewidth}{figuras/plot_b}
    \caption*{(b) Algorithm B Performance}
    \label{fig:sub_b}
  \end{minipage}
  \caption{Experimental comparison: (a) rapid convergence of A; (b) transient oscillations of B.}
  \label{fig:comparison}
\end{figure}
```

### 6.4 Double-Column Floats
In two-column mode, use `figure*` to span across both columns:
```latex
\begin{figure*}[t]
  \centering
  \accessiblefigure{Wide view of deep neural network architecture.}{width=0.9\textwidth}{figuras/wide_network}
  \caption{Complete neural network pipeline.}
  \label{fig:pipeline}
\end{figure*}
```

---

## 7. Accessible Tables

### 7.1 Accessibility Rules
- Use clean horizontal rules (`booktabs`): `\toprule`, `\midrule`, and `\bottomrule`.
- **Never use vertical lines `|`** in column alignments (use `{llr}`, never `{|l|l|r|}`).
- Right-align numerical data (`r`).

### 7.2 Full-Width Table with Auto-Wrapping (`tabularx`)
```latex
% In preamble: \usepackage{tabularx}
\begin{table}[htbp]
  \caption{Functional comparison of evaluated architectures.}
  \label{tab:functional}
  \centering
  \begin{tabularx}{\linewidth}{lXrr}
    \toprule
    \textbf{Approach} & \textbf{Accessibility Mechanism Description} & \textbf{Complexity} & \textbf{Score} \\
    \midrule
    Legacy            & Detached numerical footnotes with distant references. & $O(n^2)$ & 4.2 \\
    SBCArt In-Line    & Authors, institutions, and ORCIDs in continuous flow. & $O(n)$   & 9.8 \\
    \bottomrule
  \end{tabularx}
\end{table}
```

### 7.3 Resizing with `adjustbox`
```latex
% In preamble: \usepackage{adjustbox}
\begin{table}[htbp]
  \caption{Consolidated latency benchmark matrix.}
  \label{tab:benchmark}
  \centering
  \begin{adjustbox}{width=\linewidth}
  \begin{tabular}{lcccccc}
    \toprule
    \textbf{Scenario} & \textbf{T1} & \textbf{T2} & \textbf{T3} & \textbf{T4} & \textbf{T5} & \textbf{Mean} \\
    \midrule
    Alpha & 12.3 & 14.1 & 11.8 & 12.0 & 13.5 & 12.74 \\
    Beta  & 45.0 & 42.8 & 44.1 & 43.9 & 46.2 & 44.40 \\
    \bottomrule
  \end{tabular}
  \end{adjustbox}
\end{table}
```

---

---

## 8. Semantic Callout Boxes

SBCArt provides five lightweight native environments for highlighting key findings, definitions, notes, practical examples, and warnings without the performance overhead of packages like `tcolorbox`. All callouts feature a soft background tint (`#F8FAFC`, contrast ratio > 20:1) and a 2.5pt vertical accent rule:

| Portuguese Environment | English Alias | Border Color | Typical Use |
| :--- | :--- | :--- | :--- |
| `\begin{destaque}[Title]` | `\begin{takeaway}[Title]` | Blue SBC `#1051C1` | Core findings, key takeaways, and conclusions. |
| `\begin{definicao}[Title]` | `\begin{definition}[Title]` | Blue SBC `#1051C1` | Formal definitions, theorems, and concepts. |
| `\begin{observacao}[Title]` | `\begin{note}[Title]` | Slate `#475569` | Technical notes, caveats, and methodological notes. |
| `\begin{exemplo}[Title]` | `\begin{example}[Title]` | Green SBC `#0D856C` | Practical examples, test cases, and empirical illustrations. |
| `\begin{aviso}[Title]` | `\begin{warning}[Title]` | Amber `#D97706` | Ethical considerations, anonymization alerts, and warnings. |

### Usage Example:
```latex
\begin{destaque}[Central Research Takeaway]
Adhering to digital accessibility standards broadens scientific reach and ensures legal compliance with universal design mandates.
\end{destaque}

\begin{definicao}[Accessible Scientific Publishing]
Practices of layout, structure, and contrast that ensure unrestricted access to technical knowledge for people with disabilities.
\end{definicao}

\begin{example}[Multichannel Redundancy in Visualizations]
In line charts, combine distinct stroke patterns and geometric markers with color to ensure readability in black-and-white print.
\end{example}

\begin{warning}[Double-Blind Evaluation Notice]
Omit author names, affiliations, and grant acknowledgments in the initial submission copy.
\end{warning}

\begin{observacao}
The bracketed title is optional; if omitted, the template prints the default localized label.
\end{observacao}
```

---

## 9. Pseudocode and Algorithms

```latex
\begin{algorithm}[htbp]
  \caption{Breadth-First Search with Predecessors (BFS)}\label{alg:bfs}
  \begin{algorithmic}[1]
    \Require Graph $G = (V, E)$, root vertex $s \in V$
    \Ensure Distance array $d$ and predecessor tree $\pi$
    \Statex \Comment{\emph{Initialization}}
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

---

## 10. Accessible Hyperlinks and URLs

- ❌ **Forbidden:** Vague texts such as *"click here"*, *"link"*, or raw URLs in sentences.
- ✔️ **Required:** Explicit descriptive anchor text:
  ```latex
  Full proceedings are accessible via the \href{https://sol.sbc.org.br}{SBC OpenLib (SOL)}.
  ```
- Long URLs in footnotes:
  ```latex
  \footnote{Available in the repository: \url{https://sol.sbc.org.br/index.php/anais}}
  ```

---

## 11. End-Matter, Appendices, and References

### 11.1 CRediT Statements and Funding
```latex
\authorcontributions{J.S.E. conceived the methodology. M.S.M. conducted experiments.}
\acknowledgements{We thank the reviewers for valuable feedback.}
\funding{Funded by CAPES (Code 001) and CNPq.}
\dataavailability{Replication artifacts are deposited on Zenodo.}
```
> Under `doubleblind` mode, `\acknowledgements` and `\funding` are **automatically hidden**.

### 11.2 Appendices and Annexes
```latex
% Appendices (authored by the researchers):
\appendix % or \apendice
\section{Extended Mathematical Proofs}
...

% Annexes (third-party or official instruments):
\anexo
\section{Institutional Review Board Approval}
...
```

### 11.3 Bibliography
- **In-text Author Citation:** `\textcite{key}` $\rightarrow$ `Silva et al. (2026)`
- **Parenthetical Citation:** `\cite{key}` $\rightarrow$ `(Silva et al., 2026)`
- **Print References:**
  ```latex
  \SBCprintbibliography
  ```

---

## 12. SBC Institutional Visual Identity and Accessibility

The visual design of SBCArt is directly grounded in the official SBC Brand Usage Manual and accessibility recommendations from the Special Committee on Human-Computer Interaction (CEIHC, 2026), uniting institutional elegance with strict WCAG 2.2 AAA and ABNT NBR 17225 compliance:

### 12.1 Calibrated Institutional Palette

| Visual Element | Official SBC Reference | Calibrated Hex Code | Contrast Ratio | Conformance Level | Primary Usage |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Institutional Blue** | Process Blue C/U (`#1479BE`) | `#1051C1` | **6.4:1** on white | WCAG 2.2 AAA | Underlined hyperlinks, abstract frame rule, `destaque`/`definicao` boxes. |
| **Institutional Green** | Pantone 3278 C/U (`#0A846C`) | `#0D856C` | **4.75:1** on white | WCAG 2.2 AA | `exemplo` boxes, technical diagrams, and header rule segment. |
| **Institutional Yellow**| Pantone 7548 C/U (`#F5C414`) | `#F6C61D` | Visual Accent | Brand Identity | Header rule segment. |
| **Warning Amber** | Accessible Amber Alert | `#D97706` | **4.8:1** on white | WCAG 2.2 AA | Warning and ethical alert boxes (`aviso` / `warning`). |
| **Dark Gray (Text)** | Pantone Cool Gray 11 (`#808184`) | `#6E6E6E` | **5.9:1** on white | WCAG 2.2 AA | Subtitles, secondary metadata, `observacao` callouts, and gray header rule segment. |
| **Light Gray (Border)** | Pantone Cool Gray 4 (`#D1D3D4`) | `#CBD5E1` | Subtle Divider | Visual Comfort | Subtle dividing rules and structural borders. |
| **Soft Tint** | Slate 50 | `#F8FAFC` | **> 20:1** with black text | WCAG 2.2 AAA | Low eye-strain background fill for callouts and abstract. |

> [!NOTE]
> **Scientific Rationale for Calibration:** The original print logo blue (`#1479BE`) yields a 3.6:1 contrast ratio against white, below the 4.5:1 minimum required by WCAG AA. Calibrating to `#1051C1` preserves SBC's authentic blue identity while achieving 6.4:1 contrast (WCAG AAA). Similarly, `#6E6E6E` ensures 5.9:1 contrast for secondary headers.

### 12.2 Balanced Four-Color Header Stripe
Beneath the Creative Commons CC BY 4.0 license line on page 1, SBCArt features an institutional colored rule showcasing SBC's four official colors in perfectly balanced proportions (25% each): Blue (`#1051C1`), Yellow (`#F6C61D`), Green (`#0D856C`), and Gray (`#6E6E6E`), separated by clean 2pt micro-spaces. This delivers instant visual branding without raster image overhead.

### 12.3 Redundant Channel Encoding in Figures
In accordance with SBC's *Plain Language Data Visualizations Guide* (Oliveira, Cappelli & Oliveira, 2023) and CEIHC recommendations:
1. **Never encode series by color alone**;
2. In line charts, combine distinct stroke patterns (solid, dashed, dotted) and geometric markers (circles, triangles, squares);
3. Place direct text labels beside lines or bars when layout allows, reducing lookup friction.

---

## 13. Overleaf Quickstart

1. Compress the `latex/` folder into a `.zip` archive.
2. In Overleaf, click **New Project** $\rightarrow$ **Upload Project**.
3. Select **pdfLaTeX** as Compiler (*Menu* $\rightarrow$ *Compiler* $\rightarrow$ *pdfLaTeX*). **Do not use LuaLaTeX or XeLaTeX**.
4. Click **Recompile**.

---

## 14. Pre-Submission Checklist for LaTeX Authors

- [ ] Clean compilation with **pdfLaTeX** without undefined references.
- [ ] Author names displayed horizontally, followed by institutions and emails.
- [ ] All figures inserted via `\figuraacessivel` (or `\accessiblefigure`) with descriptive alt text.
- [ ] Subfigures built with `minipage` or `subcaption` featuring individual alt text for each panel.
- [ ] Data graphics employ multichannel redundancy (distinct dashes, markers, or labels in addition to color).
- [ ] Tables formatted with `booktabs` without vertical rules `|`.
- [ ] Semantic callouts applied where appropriate (`destaque`, `definicao`, `exemplo`, `observacao`, `aviso`).
- [ ] Pseudocode formatted with `algorithm` and explicit line numbering `[1]`.
- [ ] No hyperlinks use generic text like "click here" or raw URLs in running text.
- [ ] If under double-blind review, the `doubleblind` option is active and all author details are removed.
- [ ] Bibliography printed via `\SBCprintbibliography`.
