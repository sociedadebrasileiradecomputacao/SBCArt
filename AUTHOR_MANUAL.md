# Definitive Author Manual — SBCArt
**Brazilian Computer Society (SBC)**  
*Information Technology Directorate (DTI/SBC)*  

---

## 1. Welcome and Introduction

Dear Author,

Welcome to **SBCArt**, the official publishing standard of the Brazilian Computer Society (SBC). SBCArt is used across all proceedings of SBC events (CSBC, SBSeg, SBBD, IHC, ERs, etc.), journals indexed in **SBC OpenLib (SOL)**, and manuscript submissions managed by the **JEMS3** platform.

SBCArt was designed to transform national scientific publishing into a global benchmark of **Digital Accessibility**, **Typographic Modernity**, and **Editorial Efficiency**. This manual guides authors and reviewers in preparing high-impact papers that are fully accessible and comprehensible to all researchers, including individuals with disabilities using assistive technologies (such as screen readers, screen magnifiers, and braille displays).

---

## 2. Choosing Your Authoring Environment: LaTeX vs. Microsoft Word

SBCArt guarantees **100% architectural and structural parity** between two authoring tools:

| Feature / Requirement | LaTeX (`latex/SBCArt.cls`) | Microsoft Word (`docx/SBCArt.docx`) |
| :--- | :--- | :--- |
| **Engine / Compatibility** | pdfLaTeX (Type 1 fonts) | Microsoft Word 2016+ / Office 365 / LibreOffice |
| **Compilation Speed** | Sub-second (<1s) local & Overleaf | Immediate (WYSIWYG) |
| **Accessibility Marking** | Native `/StructTreeRoot`, `/MarkInfo`, `/TU` | Word accessibility checker & named XML styles |
| **Math Accessibility** | Native with `axessibility` (ActualText) | Native Word Equation editor (MathML) |
| **Image Descriptions** | Mandatory via `\accessiblefigure` / `\figuraacessivel` | Mandatory via Alt Text on Shapes/Images |
| **JEMS3 Reference Clipping** | Structural markers (`##init_bibliography##`) | Structured `SBCReferencia` style |

Both pipelines produce valid, compliant documents. Choose the environment that best fits your workflow.

---

## 3. LaTeX Class Options and Variation Matrix

To configure your LaTeX document, declare the class options in `\documentclass`:

```latex
\documentclass[<options>]{SBCArt}
```

The available options include both English terms and Portuguese aliases:

1. **Column Layout**:
   - `onecolumn` or `singlecolumn` (alias: `umacoluna`) (*Recommended default for accessibility*): Single-column layout. Eliminates flow breaks, simplifies screen magnification, and provides uninterrupted reading for screen readers.
   - `twocolumn` (alias: `duascolunas`): Classic two-column layout (8.0 cm columns, 0.8 cm gutter).

2. **Peer Review Mode**:
   - `singleblind` or `notblind` (alias: `revisaoaberta`, `aberto`) (*Default*): Open review with author names, affiliations, emails, and ORCID badges visible.
   - `doubleblind`, `blind`, or `anonymous` (alias: `duplocego`, `anonimo`): Anonymous submission for double-blind peer review. Author names, affiliations, emails, ORCID badges, and funding notes are automatically masked without breaking pagination.

3. **Author Block Layout**:
   - `authorsRunIn` or `authorsInParagraph` (alias: `autoresEmLinha`) (*Default in onecolumn*): Continuous linear authorship with name, affiliation, email, and ORCID without cognitive overhead of superscripts.
   - `authorsTraditional` (alias: `autoresTradicional`) (*Default in twocolumn*): Traditional grouped names with numbered superscript blocks.

4. **Document Language**:
   - `portuguese` or `brazilian` (alias: `portugues`) (*Default*)
   - `english` (alias: `ingles`)
   - `spanish` (alias: `espanhol`)

5. **Typography**:
   - `sans` or `sansserif` (alias: `semserifa`) (*Default*): Helvetica/Nimbus Sans for superior screen legibility and dyslexia support.
   - `serif` (alias: `comserifa`): Times-compatible typeface for classic print-oriented volumes.

6. **Page Numbering**:
   - Omitted (*Default*): Page numbers suppressed for proceedings integration.
   - `pagenumbers` (alias: `numeropaginas`, `numeracaopaginas`): Page numbers displayed in the footer.

7. **Hyperlink Colors**:
   - `colorlinks` (alias: `linkscomcor`) (*Default*): High-contrast blue (`#1051C1`, 6.4:1 contrast ratio against white) with mandatory visual underline.
   - `nocolorlinks` (alias: `semlinkscomcor`): Black text links.

---

## 4. Metadata and Preamble Configuration

All commands are fully bilingual, supporting both English and Portuguese syntax.

```latex
\documentclass[english]{SBCArt}

\title{SBCArt: Guidelines and Manual for the New Official SBC Article Template}
\translatedtitle{SBCArt: Diretrizes e Manual do Novo Modelo Oficial de Artigos da SBC}

\shorttitle{SBCArt Author Manual}
\shortauthor{Example et al. 2026}

\metadata
  {
    publicationTitle   = {Anais do XLIV Congresso da SBC},
    publicationAcronym = {CSBC 2026},
    year               = {2026},
    bibstyle           = {sbc}, % sbc (author-date, default) or sbc-num (numerical)
    category           = {Full Paper},
  }
```

### 4.1 Author and Affiliation Registration

Register each author using an `\author{...}` block (or `\autor{...}`):

```latex
\author
  {
    firstName      = João da Silva,
    lastName       = Exemplo,
    email          = joao@uniexemplo.edu.br,
    institutionID  = {UniExemplo, IMT},
    country        = Brazil,
    orcid          = 0000-0002-1825-0097,
  }

\author
  {
    first          = Maria,
    middle         = dos Santos,
    last           = Modelo,
    email          = maria@instmodelo.org.br,
    institution    = {IMT},
    country        = Brazil,
    orcid          = 0000-0001-5109-3700,
  }

% Institutional mappings (name and address):
\institution{UniExemplo}{University of Example, 0 Example Street, Example City, Brazil}
\institution{IMT}{Model Institute of Technology, 100 Sample Ave, Model City, Brazil}

% Extended notes or additional affiliations (optional):
\extraAffiliationsLast{Researchers associated with demonstrative scientific programs.}
```

#### Automatic Features:
- **Interactive ORCID Badge**: The official Type 1 vector ORCID icon (`logos/orcid-icone.pdf`) is rendered beside each author name with zero compilation overhead. Hovering displays a native tooltip `ORCID: 0000-...`, and clicking directly opens `https://orcid.org/...`.
- **Screen Reader Announcements**: The ORCID number is also announced in text for screen readers that do not parse raw link annotations.

---

## 5. Article Structure and Bilingual Commands

The table below summarizes the bilingual command equivalents provided by `SBCArt.cls`:

| Purpose | English Command | Portuguese Alias |
| :--- | :--- | :--- |
| Title | `\title{...}` | `\titulo{...}` |
| Translated Title | `\translatedtitle{...}` | `\titulotraduzido{...}` |
| Short Title (header) | `\shorttitle{...}` | `\titulocurto{...}` |
| Short Author (header) | `\shortauthor{...}` | `\autorcurto{...}` |
| Author Block | `\author{...}` | `\autor{...}` |
| Institution | `\institution{id}{name}` | `\instituicao{id}{nome}` |
| Publication Metadata | `\metadata{...}` | `\metadados{...}` |
| Accessible Figure | `\accessiblefigure{alt}[opt]{file}` | `\figuraacessivel{alt}{opt}{file}` |
| Compact Image | `\sbcimage[opt]{file}{alt}` | `\sbcfigura[opt]{file}{alt}` |
| Abstract / Resumo | `\abstract{...}` | `\resumo{...}` (or `\resumen{...}`) |
| Keywords | `\keywords{...}` | `\palavraschave{...}` (or `\palabrasclave{...}`) |
| Author Contributions | `\authorcontributions{...}` / `\contributeinfo{...}` | `\contribuicoes{...}` |
| Acknowledgements | `\acknowledgements{...}` | `\agradecimentos{...}` |
| Funding | `\funding{...}` | `\financiamento{...}` |
| Data Availability | `\dataavailability{...}` / `\datainfo{...}` | `\disponibilidadedados{...}` / `\dados{...}` |
| Additional Information | `\furtherinfo{...}` | `\informacoesadicionais{...}` |
| About the Authors | `\aboutauthors{...}` | `\sobreosautores{...}` |
| Print Bibliography | `\SBCprintbibliography[file]` | `\SBCimprimirbibliografia[file]` |
| Textual Citation | `\textcite{key}` | `\citeonline{key}` |

---

## 6. Digital Accessibility Guidelines

SBCArt strictly adheres to the **Brazilian Inclusion Law (LBI — Federal Law No. 13.146/2015)**, the **SBC Accessibility Guidelines (2026)**, the **ABNT NBR 17225:2024** standard, and international accessibility standards (**W3C WCAG 2.2 Levels AA/AAA**, **ISO 14289-1 PDF/UA-1**, **US Section 508**, and **European Standard EN 301 549**).

### 6.1 Semantic Heading Hierarchy
- Always use semantic headings (`\section`, `\subsection`, `\subsubsection` in LaTeX; `SBCArt_Secao`, `SBCArt_Subsecao` in Word).
- **Never skip heading levels**: do not jump directly from Level 1 (`\section`) to Level 3 (`\subsubsection`). Screen readers use headings as quick navigation landmarks.
- **Never simulate headings**: do not use bold body text to imitate a section title.

### 6.2 Images and Figures: Alternative Text and Hover Tooltips
In compliance with SBC accessibility guidelines, **all images must include meaningful alternative text**. Figures lacking alternative text trigger an intentional fatal compilation error in `SBCArt.cls`.

```latex
% English canonical syntax:
\begin{figure}[htbp]
  \centering
  \accessiblefigure
    {Detailed alternative description explaining graphic components and trends for assistive tech.}
    [width=0.85\linewidth]
    {figuras/sample_diagram}
  \caption{Visual caption printed in the document.}
  \label{fig:sample}
\end{figure}

% Or using the compact syntax:
\begin{figure}[htbp]
  \centering
  \sbcimage[width=0.85\linewidth]{figuras/sample_diagram}{Detailed alternative description.}
  \caption{Visual caption printed in the document.}
  \label{fig:sample2}
\end{figure}
```

#### How to Write Effective Alternative Text:
- **Avoid redundancy**: do not begin with "Image of..." or "Figure showing...".
- **Focus on the information conveyed**: describe the core purpose, system components, or relationship shown in the graphic.
- **For quantitative charts**: specify the axes, primary trend, and key data points.

### 6.3 Multichannel Visual Redundancy in Plots
Users with color-vision deficiencies (protanopia, deuteranopia, tritanopia, monochromacy) cannot differentiate series identified solely by color hues.
- **Line plots**: differentiate curves using distinct stroke dash patterns (`solid`, `dashed`, `dotted`) and markers (`circle`, `square`, `triangle`), in addition to color.
- **Bar charts**: use textured hatch fills or explicit direct numerical labels.
- **Colormaps**: use perceptually uniform, colorblind-safe palettes (e.g., Viridis, Cividis, Okabe-Ito).

### 6.4 Accessible Data Tables
- Always provide a header row with clear column labels.
- Do not use merged cells across irregular coordinates that disrupt screen-reader row/column tracking.
- Include a descriptive `\caption` and refer to the table explicitly in the main text.

### 6.5 Assistive Mathematical Formulas
Equations compiled with `SBCArt.cls` automatically incorporate LaTeX ActualText annotations via the `axessibility` package:

```latex
\begin{equation}
  E = m c^2 + \int_{0}^{\infty} \psi(x) \, dx
  \label{eq:energy}
\end{equation}
```

Screen readers announce the mathematical formula correctly, and assistive software can copy the underlying LaTeX syntax directly.

### 6.6 Language Changes in Running Text
Foreign-language words or phrases embedded in the text must be semantically tagged with Babel's `\foreignlanguage{<language>}{...}`:

```latex
The design adopts the \foreignlanguage{english}{design pattern} standard.
```

This instructs text-to-speech synthesizers to switch pronunciation models automatically.

---

## 7. Algorithms and Source Code Listings

Algorithms should be formatted using `algorithm` and `algpseudocode`:

```latex
\begin{algorithm}[htbp]
  \caption{Breadth-First Search (BFS)}
  \label{alg:bfs}
  \begin{algorithmic}[1]
    \Require Graph $G = (V, E)$, source vertex $s \in V$
    \Ensure Distances $d$ and predecessor pointers $\pi$
    \State Initialize all vertices $u \in V \setminus \{s\}$ with $d[u] \gets \infty, \pi[u] \gets \text{NIL}$
    \State $d[s] \gets 0, \pi[s] \gets \text{NIL}$
    \State Initialize empty queue $Q$ and \Call{Enqueue}{$Q, s$}
    \While{$Q$ is not empty}
      \State $u \gets$ \Call{Dequeue}{$Q$}
      \For{\textbf{each} $v \in \text{Adj}[u]$}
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

## 8. Citations, Bibliographies, and JEMS3/SOL Integration

### 8.1 Author-Date vs. Numerical Citations
- **Author-Date** (`bibstyle=sbc`, default): Recommended for digital reading. In-text mentions use `\textcite{key}` (or `\citeonline{key}`), and parenthetical citations use `\cite{key}`:
  ```latex
  As demonstrated by \textcite{Knuth:96}, asymptotic analysis is fundamental.
  Traditional analyses~\cite{Knuth:96,floats2014} confirm these bounds.
  ```
- **Numerical** (`bibstyle=sbc-num`): In-text citations use `[1]`, `[2, 3]`.

### 8.2 Printing the Bibliography
Use the unified macro:
```latex
\SBCprintbibliography[bibliografia]
% Or Portuguese alias: \SBCimprimirbibliografia[bibliografia]
```

This macro automatically inserts the required structural delimiters (`##init_bibliography##` and `##end_bibliography##`) used by JEMS3 for automated reference harvesting.

---

## 9. Preparing for Double-Blind Review

For anonymous peer review:
1. Declare `\documentclass[doubleblind]{SBCArt}` (or use `docx/SBCArt_doubleblind.docx`).
2. Keep your author declarations in the LaTeX preamble—the class will automatically suppress them from the generated PDF and strip the XMP metadata.
3. Remove self-identifying statements in the body text (e.g., replace "in our previous work [1]" with "as shown in [1]").
4. For camera-ready submission, simply remove the `doubleblind` option.

---

## 10. Pre-Submission Checklist

Before uploading your PDF to JEMS3, verify that:

- [ ] **Document Title**: Configured in `\title{...}` and matches submission form.
- [ ] **Fictitious Names Removed**: Replaced all placeholder names with actual co-author information.
- [ ] **ORCID Identifiers**: Formatted as 16 digits (`0000-000X-XXXX-XXXX`) and valid.
- [ ] **Image Descriptions**: Every graphic has a meaningful `\accessiblefigure` alternative text.
- [ ] **Color Contrast**: All text and custom diagrams meet WCAG 2.2 AA (4.5:1 ratio).
- [ ] **Heading Order**: Sections follow a strict sequential hierarchy (`\section` $\to$ `\subsection` $\to$ `\subsubsection`).
- [ ] **Language Tagging**: Foreign terms wrapped in `\foreignlanguage{...}`.
- [ ] **Complementary Declarations**: `\contributeinfo`, `\acknowledgements`, `\funding`, and `\datainfo` included.
- [ ] **Double-Blind**: Verified that author identities and affiliations are masked if submitting to an anonymous review track.

---

## 11. Institutional Support and Contact

For technical questions, suggestions, or issues regarding the SBCArt template:

- **Information Technology Directorate (DTI/SBC)**: [dti@sbc.org.br](mailto:dti@sbc.org.br)
- **Publications Directorate (SBC)**: [publicacoes@sbc.org.br](mailto:publicacoes@sbc.org.br)
- **Official GitHub Repository**: [https://github.com/sociedadebrasileiradecomputacao/SBCArt](https://github.com/sociedadebrasileiradecomputacao/SBCArt)

*The Brazilian Computer Society thanks you for your commitment to open, inclusive, and universally accessible science!*
