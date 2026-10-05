# Manual do Autor para Microsoft Word (.docx) — SBCArt
**Sociedade Brasileira de Computação (SBC)**  
*Diretoria de Tecnologia da Informação (DTI/SBC)*  

---

## 1. Visão Geral e Filosofia do Modelo Word

O **SBCArt** para Microsoft Word foi desenvolvido para proporcionar aos pesquisadores que preferem ambientes visuais (WYSIWYG) **100% de paridade estética, estrutural e de acessibilidade** com a versão LaTeX.

Os modelos oficiais estão disponíveis na pasta `docx/`:

| Arquivo | Finalidade Editorial |
| :--- | :--- |
| **`docx/SBCArt.docx`** | Modelo principal: coluna simples, autores identificados em linha, português. |
| **`docx/SBCArt_2col.docx`** | Modelo em duas colunas: layout clássico com afiliações tradicionais. |
| **`docx/SBCArt_doubleblind.docx`** | Modelo anônimo para avaliação duplo-cega por pares. |
| **`docx/SBCArt_en.docx`** | Modelo em língua inglesa (coluna simples). |
| **`docx/SBCArt_es.docx`** | Modelo em língua espanhola (coluna simples). |

Os modelos são compatíveis com Microsoft Word 2016+, Microsoft 365 e LibreOffice Writer.

---

## 2. A Regra de Ouro do Word: Uso Exclusivo de Estilos Nomeados

Em documentos científicos acessíveis, **a formatação manual avulsa é estritamente proibida**:
- ❌ **Não selecione texto para aplicar negrito, tamanho de fonte ou cores pela barra de ferramentas.**
- ❌ **Não insira múltiplos "Enters" vazios para empurrar parágrafos para a página seguinte.**
- ❌ **Não crie tabelas falsas usando espaços ou tabulações.**

### Por Que Isso é Crucial?
A plataforma **JEMS3** e o utilitário oficial de injeção de metadados (`tools/metadados-docx.py`) analisam a árvore XML semântica do arquivo Word. Textos formatados manualmente perdem suas etiquetas semânticas, quebrando a extração de dados e impedindo a navegação por softwares leitores de tela (NVDA, JAWS, VoiceOver).

---

## 3. Catálogo de Estilos Pré-Definidos do SBCArt

Ao redigir seu texto, aplique **exclusivamente** os estilos da folha de estilos do SBCArt:

| Elemento do Artigo | Estilo no Word | Descrição Visual e Semântica |
| :--- | :--- | :--- |
| **Título do Artigo** | `SBCArt_Titulo` | 24pt negrito, alinhado à esquerda. |
| **Subtítulo** | `SBCArt_Subtitulo` | 14pt, cor cinza institucional `#6E6E6E`. |
| **Autores em Linha** | `SBCAfilLinear` | 9,5pt, com separador `\|` e hiperlink no estilo `SBCLink`. |
| **Resumo / Abstract** | `SBCArt_Resumo` | 10pt, recuo lateral de 0,8 cm, justificado. |
| **Título de Seção (Nível 1)** | `SBCArt_Secao` | 16pt negrito, numerado (1, 2, 3...). |
| **Título de Subseção (Nível 2)**| `SBCArt_Subsecao` | 13pt negrito, numerado (1.1, 1.2...). |
| **Subsubseção (Nível 3)** | `SBCArt_Subsubsecao` | 11pt negrito, numerado (1.1.1...). |
| **Corpo do Texto** | `SBCArt_Corpo` | 10,5pt, entrelinha simples, justificado. |
| **Legenda de Figura / Tabela** | `SBCArt_Legenda` | 9,5pt centralizado, acima de tabelas e abaixo de figuras. |
| **Pseudocódigo / Algoritmo** | `SBCAlgoritmo` | Fonte monoespaçada 9pt, fundo sombreado e linhas numeradas. |
| **Hiperlinks** | `SBCLink` | Azul institucional `#1051C1` com sublinhado permanente. |
| **Referências** | `SBCReferencia` | 9pt, alinhado à esquerda, espaçamento pós-parágrafo de 3pt. |

---

## 4. Cadastramento de Autores no Word

### 4.1 Modelo de Coluna Simples (`SBCArt.docx`)
Os autores fluem em linha contínua logo abaixo do subtítulo, utilizando o estilo `SBCAfilLinear`:

> **João da Silva Exemplo** [iD: 0000-0002-1825-0097] [Universidade de Exemplo | joao@uniexemplo.edu.br | ORCID: 0000-0002-1825-0097]  
> **Maria dos Santos Modelo** [iD: 0000-0001-5109-3700] [Instituto Modelo de Tecnologia | maria@instmodelo.org.br | ORCID: 0000-0001-5109-3700]

### 4.2 Modelo Duplo-Cego (`SBCArt_doubleblind.docx`)
No modo de avaliação duplo-cega, o bloco de autores é substituído pela tarja oficial de anonimização:
> `[Autores omitidos para avaliação double-blind]`

---

## 5. Inserção de Figuras e Imagens Acessíveis

### 5.1 Disposição da Imagem
Ao inserir uma imagem no Word (*Inserir* $\rightarrow$ *Imagens*):
1. Clique no ícone de opções de layout da imagem;
2. Selecione **Alinhar com o Texto** (*In Line with Text*). **Nunca utilize opções flutuantes como "Quadrado", "Atrás do Texto" ou "Em Frente ao Texto"**, pois elas quebram a ordem linear de leitura de tecnologias assistivas.

### 5.2 Texto Alternativo Obrigatório
Toda imagem precisa de descrição alternativa para usuários de leitores de tela:
1. Clique com o botão direito sobre a imagem;
2. Selecione **Editar Texto Alt...** (*Edit Alt Text*);
3. Redija a descrição detalhada da imagem;
4. **Nunca marque a opção "Marcar como decorativo"** em gráficos, diagramas ou ilustrações com conteúdo técnico.

### 5.3 Múltiplas Figuras Lado a Lado
Para posicionar duas figuras comparativas lado a lado com segurança:
1. Insira uma tabela de **1 linha e 2 colunas**;
2. Remova todas as bordas da tabela (*Sem Borda*);
3. Insira uma imagem em cada célula;
4. Adicione o texto alternativo individual em cada uma das imagens;
5. Insira a legenda geral no parágrafo abaixo da tabela aplicando o estilo `SBCArt_Legenda`.

---

## 6. Construção de Tabelas Acessíveis

### 6.1 Estrutura Semântica
- Insira tabelas nativas (*Inserir* $\rightarrow$ *Tabela*). **Jamais cole tabelas como capturas de tela (imagens)**.
- A primeira linha deve conter os cabeçalhos das colunas em negrito.

### 6.2 Propriedade Obrigatória: Repetição de Cabeçalho
Para que leitores de tela e usuários de baixa visão não se percam quando a tabela ultrapassar uma página:
1. Selecione a linha de cabeçalho da tabela;
2. Clique com o botão direito $\rightarrow$ **Propriedades da Tabela...**;
3. Na aba **Linha**, marque a opção **Repetir como linha de cabeçalho no início de cada página**;
4. Desmarque a opção **Permitir que a linha seja dividida entre páginas** nas linhas de dados.

### 6.3 Proibição de Linhas Verticais
Em conformidade com o padrão visual da SBC e a norma ABNT NBR 17225:
- **Não use linhas verticais** em nenhuma tabela.
- Aplique apenas linhas horizontais no topo, abaixo do cabeçalho e na base da tabela.

---

## 7. Pseudocódigo e Algoritmos

1. Aplique o estilo de parágrafo `SBCAlgoritmo`.
2. O estilo já vem pré-configurado com fonte monoespaçada, entrelinha compacta e fundo cinza claro.
3. Insira numeração de linhas explícita para facilitar citações no texto (ex.: *"conforme instrução na linha 4 do algoritmo"*).

---

## 8. Fórmulas Matemáticas

1. Utilize **exclusivamente** o editor de equações nativo do Word (*Inserir* $\rightarrow$ *Equação* ou o atalho `Alt + =`).
2. O editor nativo do Word gera representação interna MathML/OMML, que é lida nativamente por softwares de leitura de tela com suporte fonético.
3. **Nunca cole fórmulas como imagens**.

---

## 9. Hiperlinks e URLs Acessíveis

### 9.1 Regra de Ouro dos Links
- ❌ **Proibido:** Links genéricos como *"clique aqui"*, *"neste link"* ou URLs soltas no texto.
- ✔️ **Obrigatório:** Texto âncora significativo que descreva o destino:
  > *"Consulte os anais disponíveis na [SBC OpenLib (SOL)](https://sol.sbc.org.br)."*
- Aplique o estilo de caractere `SBCLink` em todos os links (garante azul institucional `#1051C1` e sublinhado contínuo).

---

## 10. Geração do PDF e Injeção Obrigatória de Metadados XMP

O motor de exportação PDF de algumas versões do Word (especialmente no macOS e versões mais antigas do Windows) descarta metadados estruturados XMP e etiquetas PDF/UA.

Por essa razão, para artigos escritos no Word, **é obrigatório executar o utilitário oficial de injeção após salvar o PDF**:

### Passo a Passo de Finalização:
1. No Word, salve seu artigo como PDF:
   - *Arquivo* $\rightarrow$ *Salvar Como...* $\rightarrow$ Formato: *PDF* (ou *Exportar* $\rightarrow$ *Criar PDF*).
2. Abra o terminal na pasta do projeto e execute:
   ```bash
   python3 tools/metadados-docx.py docx/meu_artigo.docx docx/meu_artigo.pdf
   ```
3. O script lê a árvore semântica do Word, extrai o título, autores, resumo, palavras-chave e filiações, e grava um PDF em estrita conformidade com as exigências da plataforma **JEMS3** e da norma **ISO 14289-1 (PDF/UA-1)**.

---

## 11. Checklist Pré-Submissão para Autores Word

- [ ] Todos os parágrafos utilizam os estilos oficiais da folha de estilos (`SBCArt_Titulo`, `SBCArt_Secao`, `SBCArt_Corpo`, etc.).
- [ ] Nenhuma imagem está flutuante (todas configuradas como "Alinhar com o Texto").
- [ ] Todas as imagens possuem texto alternativo descritivo no painel "Editar Texto Alt...".
- [ ] Todas as tabelas têm a propriedade "Repetir Linhas de Cabeçalho" habilitada e não contêm bordas verticais.
- [ ] Todas as fórmulas matemáticas foram digitadas via editor nativo (`Alt + =`).
- [ ] Todos os links possuem textos âncora descritivos e estilo `SBCLink`.
- [ ] Se a avaliação for duplo-cega, o modelo `SBCArt_doubleblind.docx` foi utilizado e não há pistas de autoria no texto.
- [ ] O script `tools/metadados-docx.py` foi executado com sucesso sobre o PDF final.
- [ ] O PDF gerado foi validado via `python3 tools/a11y.py`.
