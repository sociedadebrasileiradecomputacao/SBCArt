# Microsoft Word (.docx) Author Manual — SBCArt
**Brazilian Computer Society (SBC)**  
*Information Technology Directorate (DTI/SBC)*  

---

## 1. Overview and Architecture

The **SBCArt** Microsoft Word templates provide researchers working in WYSIWYG environments with **100% aesthetic, structural, and digital accessibility parity** with the LaTeX version.

Official templates are located in the `docx/` folder:

| File | Editorial Purpose |
| :--- | :--- |
| **`docx/SBCArt.docx`** | Primary template: single column, in-line authors, Portuguese. |
| **`docx/SBCArt_2col.docx`** | Two-column template: traditional layout with stacked affiliations. |
| **`docx/SBCArt_doubleblind.docx`** | Anonymous template for double-blind peer review. |
| **`docx/SBCArt_en.docx`** | English language template (single column). |
| **`docx/SBCArt_es.docx`** | Spanish language template (single column). |

Compatible with Microsoft Word 2016+, Microsoft 365, and LibreOffice Writer.

---

## 2. Fundamental Rule: Strict Use of Named Styles

In accessible scientific document authoring, **manual formatting is strictly forbidden**:
- ❌ **Do not highlight text to manually apply bold, font size, or color from the toolbar.**
- ❌ **Do not hit Enter multiple times to create vertical whitespace or push headings to new pages.**
- ❌ **Do not simulate tables with spaces or tab keys.**

### Why This Is Essential
The **JEMS3** submission platform and the official metadata extraction script (`tools/metadados-docx.py`) inspect the underlying OpenXML semantic structure. Manually styled text loses semantic tagging, preventing automated indexing and disrupting screen reader navigation (NVDA, JAWS, VoiceOver).

---

## 3. Pre-Defined SBCArt Styles Reference

Format every document element **exclusively** with its corresponding style:

| Document Element | Word Style | Visual & Semantic Details |
| :--- | :--- | :--- |
| **Article Title** | `SBCTitulo` | 16.5pt bold, left-aligned. |
| **Subtitle** | `SBCTituloTraduzido` | 12.5pt bold, institutional gray `#6E6E6E`. |
| **Authors (per Line)** | `SBCAutorLinha` | 9.5pt, left-aligned. Author name bold, institution italic, email and ORCID link. |
| **Authors (Block / Notice)**| `SBCAutores` | 11.5pt bold, used for double-blind anonymization notice. |
| **Institutions** | `SBCInstituicoes` | 9.5pt italic centered (kept for backwards compatibility). |
| **Emails** | `SBCEmail` | 8.5pt monospace (`Courier New`) centered (kept for backwards compatibility). |
| **Abstract / Resumo** | `SBCResumo` | 9.5pt, blue left accent border `#1051C1` and soft `#F8FAFC` background. |
| **Keywords** | `SBCPalavrasChave` | 9.5pt, continuous with institutional abstract box. |
| **Callout Boxes** | `SBCDestaque` / `SBCDefinicao` | 9.5pt, blue border `#1051C1` and soft `#F8FAFC` background. |
| **Notes / Examples** | `SBCObservacao` / `SBCExemplo` | 9.5pt, slate `#475569` or green SBC `#0D856C` border, `#F8FAFC` background. |
| **Warnings / Ethics**| `SBCAviso` | 9.5pt, amber `#D97706` border, `#F8FAFC` background. |
| **Section Heading (Level 1)** | `Heading1` | 11.5pt bold, numbered (1, 2, 3...). |
| **Subsection (Level 2)** | `Heading2` | 10.5pt bold, numbered (1.1, 1.2...). |
| **Sub-subsection (Level 3)** | `Heading3` | 10.5pt italic, numbered (1.1.1...). |
| **Body Paragraph** | `SBCTexto` / `SBCTextoInicial` | 10.5pt, 13.5pt line spacing, justified. |
| **Figure / Table Caption** | `SBCLegenda` | 9.45pt serif, above tables and below figures. |
| **Algorithm / Pseudocode**| `SBCAlgoritmo` | Courier New 8.5pt, numbered lines. |
| **Hyperlinks** | `SBCLink` | Institutional blue `#1051C1` with permanent underlining. |
| **Bibliography Entry** | `SBCReferencia` | 8.5pt, hanging indent of 19.2pt. |

---

## 4. Registering Authors in Word

### 4.1 Author-per-Line Structure (Name, Institution, Email, and ORCID)
In SBCArt, **each author is presented on their own dedicated line**, containing their bold name, respective institution (in italic), hyperlinked email, and textual ORCID link:

> **João da Silva Exemplo** – *Universidade de Exemplo (UniExemplo) / Instituto Modelo de Tecnologia (IMT)* – joao@uniexemplo.edu.br – [iD: 0000-0002-1825-0097]  
> **Maria dos Santos Modelo** – *Instituto Modelo de Tecnologia (IMT)* – maria@instmodelo.org.br – [iD: 0000-0001-5109-3700]  
> **Carlos Eduardo Fictício** – *Faculdade Fictícia de Computação (FFC)* – carlos@facficticia.edu.br – [iD: 0000-0002-1694-233X]  
> **Ana Paula Demonstrativa** – *Centro de Pesquisa Demonstrativo (CPD) / Instituto Modelo de Tecnologia (IMT)* – ana@pesquisamodelo.org.br – [iD: 0000-0003-4567-8901]

- **Styles utilized**:
  - `SBCAutorLinha`: Paragraph style for each author line (9.5pt, left-aligned, line spacing 13pt, after spacing 2.5pt).
  - Character styles: Name in bold (`SBCNegrito`), Institution in italic (`SBCItalico`), email and ORCID with hyperlink style `SBCLink`.

### 4.2 Double-Blind Review Template (`SBCArt_doubleblind.docx`)
In double-blind peer review mode, author lines are replaced by the official anonymization notice styled with `SBCAutores`:
> `[Autores omitidos para avaliação double-blind]`

---

## 5. Accessible Figures and Images in Word

### 5.1 Image Layout Positioning
When inserting pictures (*Insert* $\rightarrow$ *Pictures*):
1. Click the image layout options button;
2. Select **In Line with Text**. **Never select floating modes like "Square", "Behind Text", or "In Front of Text"**, as they break linear assistive reading order.

### 5.2 Mandatory Alternative Text
Every image requires alternative text for screen reader users:
1. Right-click the image;
2. Select **Edit Alt Text...**;
3. Write a thorough description of the graphic content;
4. **Never check "Mark as decorative"** for scientific figures or diagrams.

### 5.3 Multiple Side-by-Side Images
1. Insert a **1-row, 2-column table**;
2. Remove all table borders (*No Border*);
3. Place one image in each cell;
4. Set individual alt text on each image;
5. Add the collective caption below the table formatted with `SBCArt_Legenda`.

---

## 6. Accessible Tables in Word

### 6.1 Semantic Table Construction
- Insert native tables (*Insert* $\rightarrow$ *Table*). **Never paste screenshots of tables**.
- Make sure the top row contains bold header cells.

### 6.2 Mandatory Setting: Repeat Header Rows
1. Select the top table header row;
2. Right-click $\rightarrow$ **Table Properties...**;
3. In the **Row** tab, check **Repeat as header row at the top of each page**;
4. Uncheck **Allow row to break across pages** for data rows.

### 6.3 No Vertical Borders
In accordance with SBC standards:
- **Do not use vertical borders** in any table.
- Use only horizontal borders at the top, bottom, and directly below the header row.

---

## 7. Semantic Callout Boxes in Word

The Word template provides ready-made paragraph styles that mirror LaTeX callout boxes:

| Element | Paragraph Style | Label Style | Visual Appearance |
| :--- | :--- | :--- | :--- |
| **Takeaway / Highlight** | `SBCDestaque` | `SBCRotuloDestaque` | Blue left border `#1051C1`, `#F8FAFC` background. |
| **Definition** | `SBCDefinicao` | `SBCRotuloDefinicao` | Blue left border `#1051C1`, `#F8FAFC` background. |
| **Technical Note** | `SBCObservacao` | `SBCRotuloObs` | Slate left border `#475569`, `#F8FAFC` background. |
| **Example** | `SBCExemplo` | `SBCRotuloExemplo` | Green SBC left border `#0D856C`, `#F8FAFC` background. |
| **Warning / Notice** | `SBCAviso` | `SBCRotuloAviso` | Amber left border `#D97706`, `#F8FAFC` background. |

**How to apply in Word:**
1. Select the paragraph containing your highlight or definition;
2. In the Styles gallery, click `SBCDestaque` (or `SBCDefinicao`, `SBCObservacao`, `SBCExemplo`, `SBCAviso`);
3. Type the label at the beginning (e.g. `Key Takeaway: `) and apply the corresponding character style (`SBCRotuloDestaque`, `SBCRotuloDefinicao`, etc.).

---

## 8. Mathematical Equations in Word

1. Use **only** Word's native equation editor (*Insert* $\rightarrow$ *Equation* or `Alt + =`).
2. The native editor saves math in OMML/MathML, which screen readers convert to phonetic speech.
3. **Never paste equations as images**.

---

## 9. Accessible Hyperlinks in Word

- ❌ **Forbidden:** Vague texts such as *"click here"*, *"link"*, or raw URLs in running text.
- ✔️ **Required:** Meaningful anchor text describing destination content:
  > *"Browse the complete catalog at the [SBC OpenLib (SOL)](https://sol.sbc.org.br)."*
- Apply the `SBCLink` character style to every hyperlink.

---

---

## 10. SBC Institutional Visual Identity and Accessibility in Word

The SBCArt Word templates strictly incorporate the official SBC Brand Usage Manual guidelines alongside CEIHC accessibility recommendations (2026):

### 10.1 Calibrated Institutional Palette in Word

| Visual Element | Official SBC Reference | Calibrated Hex Code | Contrast Ratio | Conformance Level | Word Style |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Institutional Blue** | Process Blue C/U (`#1479BE`) | `#1051C1` | **6.4:1** on white | WCAG 2.2 AAA | `SBCLink`, `SBCResumo` sidebar, `SBCDestaque`, `SBCDefinicao`. |
| **Institutional Green** | Pantone 3278 C/U (`#0A846C`) | `#0D856C` | **4.75:1** on white | WCAG 2.2 AA | `SBCExemplo` and technical graphics. |
| **Institutional Yellow**| Pantone 7548 C/U (`#F5C414`) | `#F6C61D` | Visual Accent | Brand Identity | Micro-accent in editorial rule. |
| **Warning Amber** | Accessible Amber Alert | `#D97706` | **4.8:1** on white | WCAG 2.2 AA | `SBCAviso` and ethics alerts. |
| **Dark Gray (Text)** | Pantone Cool Gray 11 (`#808184`) | `#6E6E6E` | **5.9:1** on white | WCAG 2.2 AA | `SBCTituloTraduzido` and `SBCObservacao`. |
| **Light Gray (Border)** | Pantone Cool Gray 4 (`#D1D3D4`) | `#CBD5E1` | Subtle Divider | Visual Comfort | Lower border of title block (`SBCRegua`). |
| **Soft Tint** | Slate 50 | `#F8FAFC` | **> 20:1** with black text | WCAG 2.2 AAA | Background fill for all callouts and abstract box. |

### 10.2 Multichannel Redundancy in Word Charts
When inserting charts from Excel or statistical packages:
1. **Never differentiate series by color alone**;
2. Configure distinct dash patterns (solid, dashed, dotted) and data markers (circles, diamonds, squares);
3. Add direct data labels beside series whenever layout permits.

---

## 11. Exporting PDF and Mandatory XMP Metadata Injection

Word's built-in PDF export (especially on macOS) often drops structured XMP metadata and PDF/UA-1 tags.

Therefore, for Word manuscripts, **running the post-processing script is mandatory**:

### Step-by-Step Finalization:
1. In Word, save your document as PDF:
   - *File* $\rightarrow$ *Save As...* $\rightarrow$ *PDF*.
2. Open terminal in the project root and run:
   ```bash
   python3 tools/metadados-docx.py docx/my_paper.docx docx/my_paper.pdf
   ```
3. This script parses Word styles, injects XMP title, author, abstract, and keyword metadata, and writes a compliant PDF/UA-ready document for **JEMS3**.

---

## 12. Pre-Submission Checklist for Word Authors

- [ ] All paragraphs use official styles (`SBCTitulo`, `Heading1`, `SBCTexto`, etc.).
- [ ] Authors formatted one per line (`SBCAutorLinha`) with name, respective institution, email, and ORCID link.
- [ ] Abstract block styled with `SBCResumo` and `SBCPalavrasChave`.
- [ ] Key takeaways, definitions, notes, examples, and warnings use `SBCDestaque`, `SBCDefinicao`, `SBCExemplo`, `SBCObservacao`, `SBCAviso`.
- [ ] No image is floating (all configured as "In Line with Text").
- [ ] All images have descriptive alternative text set in the "Edit Alt Text..." panel.
- [ ] All tables have "Repeat as header row" enabled and contain no vertical lines.
- [ ] All math equations were typed via native equation editor (`Alt + =`).
- [ ] All links have descriptive anchor text and `SBCLink` style applied.
- [ ] For double-blind submissions, `SBCArt_doubleblind.docx` was used with no author names.
- [ ] The `tools/metadados-docx.py` script was executed on the exported PDF.
- [ ] The resulting PDF passed automated validation via `python3 tools/a11y.py`.
