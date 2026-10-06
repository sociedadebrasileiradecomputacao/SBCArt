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
| **Título do Artigo** | `SBCTitulo` | 16,5pt negrito, alinhado à esquerda. |
| **Subtítulo** | `SBCTituloTraduzido` | 12,5pt negrito, cor cinza institucional `#6E6E6E`. |
| **Autores (por Linha)** | `SBCAutorLinha` | 9,5pt, alinhado à esquerda. Nome em negrito, instituição em itálico, e-mail e link ORCID. |
| **Autores (Geral / Bloco)** | `SBCAutores` | 11,5pt negrito, utilizado na tarja de avaliação anônima duplo-cega. |
| **Instituições** | `SBCInstituicoes` | 9,5pt itálico (mantido para compatibilidade). |
| **E-mails** | `SBCEmail` | 8,5pt monoespaçado (`Courier New`) (mantido para compatibilidade). |
| **Resumo / Abstract** | `SBCResumo` | 9,5pt, filete lateral azul `#1051C1` e fundo suave `#F8FAFC`. |
| **Palavras-Chave** | `SBCPalavrasChave` | 9,5pt, continuidade da moldura institucional `#1051C1`. |
| **Caixas de Destaque** | `SBCDestaque` / `SBCDefinicao` | 9,5pt, barra azul institucional `#1051C1` e fundo `#F8FAFC`. |
| **Caixas de Obs. / Exemplo**| `SBCObservacao` / `SBCExemplo` | 9,5pt, barra ardósia `#475569` ou verde SBC `#0D856C`. |
| **Caixas de Alerta / Aviso** | `SBCAviso` | 9,5pt, barra âmbar `#D97706` e fundo `#F8FAFC`. |
| **Título de Seção (Nível 1)** | `Heading1` | 11,5pt negrito, numerado (1, 2, 3...). |
| **Título de Subseção (Nível 2)**| `Heading2` | 10,5pt negrito, numerado (1.1, 1.2...). |
| **Subsubseção (Nível 3)** | `Heading3` | 10,5pt itálico, numerado (1.1.1...). |
| **Corpo do Texto** | `SBCTexto` / `SBCTextoInicial` | 10,5pt, entrelinha de 13,5pt, justificado. |
| **Legenda de Figura / Tabela** | `SBCLegenda` | 9,45pt serifado, acima de tabelas e abaixo de figuras. |
| **Pseudocódigo / Algoritmo** | `SBCAlgoritmo` | Courier New 8,5pt, linhas numeradas. |
| **Hiperlinks** | `SBCLink` | Azul institucional `#1051C1` com sublinhado permanente. |
| **Referências** | `SBCReferencia` | 8,5pt, recuo pendurado de 19,2pt. |

---

## 4. Cadastramento de Autores no Word

### 4.1 Estrutura de Autores por Linha (Nome, Instituição, E-mail e ORCID)
No modelo SBCArt, **cada autor é disposto em sua própria linha**, contendo seu nome completo em negrito, sua respectiva instituição (em itálico), seu endereço de e-mail e seu link textual ORCID:

> **João da Silva Exemplo** – *Universidade de Exemplo (UniExemplo) / Instituto Modelo de Tecnologia (IMT)* – joao@uniexemplo.edu.br – [iD: 0000-0002-1825-0097]  
> **Maria dos Santos Modelo** – *Instituto Modelo de Tecnologia (IMT)* – maria@instmodelo.org.br – [iD: 0000-0001-5109-3700]  
> **Carlos Eduardo Fictício** – *Faculdade Fictícia de Computação (FFC)* – carlos@facficticia.edu.br – [iD: 0000-0002-1694-233X]  
> **Ana Paula Demonstrativa** – *Centro de Pesquisa Demonstrativo (CPD) / Instituto Modelo de Tecnologia (IMT)* – ana@pesquisamodelo.org.br – [iD: 0000-0003-4567-8901]

- **Estilos utilizados**:
  - `SBCAutorLinha`: Estilo de parágrafo dedicado para cada linha de autor (9,5pt, alinhado à esquerda, entrelinhas 13pt, espaçamento após 2,5pt).
  - Estilos de caractere: Nome em negrito (`SBCNegrito`), Instituição em itálico (`SBCItalico`), e-mail e ORCID como hiperlinks navegáveis (`SBCLink`).

### 4.2 Modelo Duplo-Cego (`SBCArt_doubleblind.docx`)
No modo de avaliação duplo-cega, as linhas de autores são substituídas pela tarja oficial de anonimização no estilo `SBCAutores`:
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

## 8. Caixas de Destaque Semânticas no Word

O modelo Word traz estilos de parágrafo prontos que reproduzem com exatidão as caixas de destaque do LaTeX:

| Elemento | Estilo de Parágrafo | Estilo do Rótulo | Aparência Visual |
| :--- | :--- | :--- | :--- |
| **Destaque / Takeaway** | `SBCDestaque` | `SBCRotuloDestaque` | Filete vertical azul `#1051C1`, fundo `#F8FAFC`. |
| **Definição** | `SBCDefinicao` | `SBCRotuloDefinicao` | Filete vertical azul `#1051C1`, fundo `#F8FAFC`. |
| **Observação / Nota** | `SBCObservacao` | `SBCRotuloObs` | Filete vertical ardósia `#475569`, fundo `#F8FAFC`. |
| **Exemplo** | `SBCExemplo` | `SBCRotuloExemplo` | Filete vertical verde SBC `#0D856C`, fundo `#F8FAFC`. |
| **Aviso / Advertência** | `SBCAviso` | `SBCRotuloAviso` | Filete vertical âmbar `#D97706`, fundo `#F8FAFC`. |

**Como aplicar no Word:**
1. Selecione o parágrafo da mensagem ou definição;
2. Na galeria de estilos, selecione `SBCDestaque` (ou `SBCDefinicao`, `SBCObservacao`, `SBCExemplo`, `SBCAviso`);
3. No início do parágrafo, digite o título (ex.: `Destaque: `) e aplique o estilo de caractere correspondente (`SBCRotuloDestaque`, `SBCRotuloDefinicao`, etc.).

---

## 9. Fórmulas Matemáticas

1. Utilize **exclusivamente** o editor de equações nativo do Word (*Inserir* $\rightarrow$ *Equação* ou o atalho `Alt + =`).
2. O editor nativo do Word gera representação interna MathML/OMML, que é lida nativamente por softwares de leitura de tela com suporte fonético.
3. **Nunca cole fórmulas como imagens**.

---

## 10. Hiperlinks e URLs Acessíveis

### 10.1 Regra de Ouro dos Links
- ❌ **Proibido:** Links genéricos como *"clique aqui"*, *"neste link"* ou URLs soltas no texto.
- ✔️ **Obrigatório:** Texto âncora significativo que descreva o destino:
  > *"Consulte os anais disponíveis na [SBC OpenLib (SOL)](https://sol.sbc.org.br)."*
- Aplique o estilo de caractere `SBCLink` em todos os links (garante azul institucional `#1051C1` e sublinhado contínuo).

---

---

## 11. Identidade Visual Institucional da SBC e Acessibilidade no Word

O modelo SBCArt para Word integra diretamente as diretrizes do Manual de Usos da Marca da SBC e as recomendações de acessibilidade da CEIHC (2026):

### 11.1 Paleta Oficial SBC Calibrada

| Elemento Visual | Referência Oficial SBC | Hex Calibrado | Taxa de Contraste | Nível WCAG | Estilo no Word |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Azul Institucional** | Process Blue C/U (`#1479BE`) | `#1051C1` | **6.4:1** sobre branco | WCAG 2.2 AAA | `SBCLink`, barra do `SBCResumo`, `SBCDestaque`, `SBCDefinicao`. |
| **Verde Institucional** | Pantone 3278 C/U (`#0A846C`) | `#0D856C` | **4.75:1** sobre branco | WCAG 2.2 AA | `SBCExemplo` e ilustrações técnicas. |
| **Amarelo Institucional**| Pantone 7548 C/U (`#F5C414`) | `#F6C61D` | Acento visual | Identidade de Marca | Micro-acento na régua do cabeçalho editorial. |
| **Âmbar Alerta** | Alerta Acessível | `#D97706` | **4.8:1** sobre branco | WCAG 2.2 AA | `SBCAviso` e alertas éticos. |
| **Cinza Escuro (Texto)** | Pantone Cool Gray 11 (`#808184`) | `#6E6E6E` | **5.9:1** sobre branco | WCAG 2.2 AA | `SBCTituloTraduzido` e `SBCObservacao`. |
| **Cinza Claro (Borda)** | Pantone Cool Gray 4 (`#D1D3D4`) | `#CBD5E1` | Divisor sutil | Conforto Visual | Régua inferior do cabeçalho institucional (`SBCRegua`). |
| **Fundo Suave** | Slate 50 | `#F8FAFC` | **> 20:1** com texto preto | WCAG 2.2 AAA | Preenchimento suave de fundo em todas as caixas semânticas. |

### 11.2 Redundância Multicanal em Gráficos no Word
Ao colar gráficos do Excel ou de ferramentas estatísticas no Word:
1. **Nunca diferencie séries apenas por cores**;
2. Configure traços distintos (linhas sólidas, tracejadas, pontilhadas) e marcadores de dados (círculos, losangos, quadrados);
3. Adicione rótulos de dados diretos sempre que viável.

---

## 12. Geração do PDF e Injeção Obrigatória de Metadados XMP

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

## 13. Checklist Pré-Submissão para Autores Word

- [ ] Todos os parágrafos utilizam os estilos oficiais da folha de estilos (`SBCTitulo`, `Heading1`, `SBCTexto`, etc.).
- [ ] Autores dispostos um por linha (`SBCAutorLinha`), contendo nome, respectiva instituição, e-mail e link ORCID.
- [ ] O bloco de resumo utiliza os estilos `SBCResumo` e `SBCPalavrasChave` com moldura institucional.
- [ ] Caixas de destaque aplicadas com os estilos `SBCDestaque`, `SBCDefinicao`, `SBCExemplo`, `SBCObservacao`, `SBCAviso`.
- [ ] Nenhuma imagem está flutuante (todas configuradas como "Alinhar com o Texto").
- [ ] Todas as imagens possuem texto alternativo descritivo no painel "Editar Texto Alt...".
- [ ] Todas as tabelas têm a propriedade "Repetir Linhas de Cabeçalho" habilitada e não contêm bordas verticais.
- [ ] Todas as fórmulas matemáticas foram digitadas via editor nativo (`Alt + =`).
- [ ] Todos os links possuem textos âncora descritivos e estilo `SBCLink`.
- [ ] Se a avaliação for duplo-cega, o modelo `SBCArt_doubleblind.docx` foi utilizado e não há pistas de autoria no texto.
- [ ] O script `tools/metadados-docx.py` foi executado com sucesso sobre o PDF final.
- [ ] O PDF gerado foi validado via `python3 tools/a11y.py`.
