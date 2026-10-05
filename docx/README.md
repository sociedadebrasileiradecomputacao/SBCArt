# Modelos Microsoft Word (.docx) — SBCArt
**Sociedade Brasileira de Computação (SBC)**

Esta pasta contém os modelos oficiais pré-formatados em formato Microsoft Word (`.docx`) para autores que utilizam editores de texto WYSIWYG (Word 2016+, Office 365, LibreOffice).

---

## 📖 Manuais Dedicados
- **[Manual do Autor para Word (Português)](../MANUAL_WORD.md)**
- **[Microsoft Word Author Manual (English)](../WORD_MANUAL.md)**

---

## 📁 Modelos Disponíveis
- `SBCArt.docx` — Modelo padrão (coluna simples, aberto, português);
- `SBCArt_2col.docx` — Modelo em duas colunas (layout tradicional);
- `SBCArt_doubleblind.docx` — Modelo para avaliação duplo-cega por pares (anônimo);
- `SBCArt_en.docx` — Modelo em língua inglesa (coluna simples);
- `SBCArt_es.docx` — Modelo em língua espanhola (coluna simples);
- `figuras/` — Ilustrações e diagramas em formatos SVG e PNG.

---

## ⚠️ Passo Obrigatório ao Exportar para PDF
Ao salvar o arquivo como PDF no Microsoft Word, é **obrigatório** rodar o utilitário oficial de injeção de metadados:
```bash
python3 ../tools/metadados-docx.py meu_artigo.docx meu_artigo.pdf
```
Isso garante que o arquivo PDF resultante contenha os metadados XMP, título, autores e identificador PDF/UA-1 exigidos pela plataforma JEMS3 e pela SBC OpenLib (SOL).
