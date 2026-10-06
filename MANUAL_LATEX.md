# Manual do Autor para LaTeX — SBCArt
**Sociedade Brasileira de Computação (SBC)**  
*Diretoria de Tecnologia da Informação (DTI/SBC)*  

---

## 1. Visão Geral e Filosofia do Template LaTeX

O **SBCArt** para LaTeX é fornecido através da classe oficial `SBCArt.cls`. Ele foi concebido para atender às mais rigorosas exigências editoriais e de acessibilidade da SBC, mantendo como prioridade absoluta a **facilidade de uso** e o **alto desempenho de compilação**:

- **Compilador Obrigatório:** **pdfLaTeX** (distribuição TeX Live 2023+ ou Overleaf padrão).
- **Compilação Sub-Segundo (<1s):** Utiliza fontes vetoriais nativas Type 1 (`txfonts` / Nimbus), badges pré-renderizados em PDF e macros enxutas, garantindo que o documento compile em frações de segundo sem estourar limites de memória ou tempo no Overleaf.
- **Acessibilidade Nativa (PDF/UA-1):** Integração transparente dos pacotes `axessibility` (fórmulas matemáticas com representação fonética), `hyperxmp` (metadados estruturados XMP), anotações interativas com *hover tooltip* (`/TU`) para imagens e contraste cromático estrito (WCAG 2.2 AA/AAA).

---

## 2. Estrutura de Arquivos da Pasta `latex/`

Ao baixar ou clonar o template, mantenha a seguinte estrutura:

```text
latex/
├── SBCArt.cls                 # Classe principal do template (NÃO ALTERAR)
├── bibliografia.bib           # Base de dados bibliográfica BibTeX
├── sbc.bst                    # Estilo BibTeX oficial autor-data (padrão SBC / ABNT)
├── sbc-num.bst                # Estilo BibTeX oficial numérico
├── exemplo_SBCArt.tex         # Exemplo canônico (coluna simples, aberto, português)
├── exemplo_SBCArt_en.tex      # Exemplo oficial em inglês
├── exemplo_SBCArt_es.tex      # Exemplo oficial em espanhol
├── exemplo_SBCArt_2col.tex    # Exemplo em duas colunas (layout tradicional)
├── exemplo_SBCArt_doubleblind.tex # Exemplo para avaliação duplo-cega (anônimo)
├── logos/
│   └── envelope.pdf           # Ícone de correspondência
└── figuras/                   # Imagens e ilustrações em PDF ou PNG
    ├── page-layout.pdf
    ├── graph-functions.pdf
    └── xkcd_552_correlation.png
```

---

## 3. Matriz de Parâmetros da Classe `\documentclass`

Todas as variações editoriais são controladas diretamente na chamada da classe no início do arquivo `.tex`:

```latex
\documentclass[autoresTradicional]{SBCArt}
```

O modelo aceita parâmetros equivalentes em **Português** e **Inglês**:

| Configuração | Opções em Português | Opções em Inglês | Padrão | Descrição |
| :--- | :--- | :--- | :--- | :--- |
| **Colunas** | `umacoluna` | `onecolumn`, `singlecolumn` | **Sim** | Coluna simples (17,5 cm de largura). Ideal para acessibilidade e telas. |
| | `duascolunas` | `twocolumn` | Não | Duas colunas clássicas (8,0 cm por coluna, separador de 0,8 cm). |
| **Revisão** | `aberto` | `singleblind`, `notblind` | **Sim** | Nomes, afiliações, ORCIDs, agradecimentos e financiamento visíveis. |
| | `duplocego`, `anonimo` | `doubleblind`, `blind`, `anonymous` | Não | Avaliação anônima. Suprime dados de autores, e-mails, ORCIDs e fomento. |
| **Autoria** | `autoresTradicional` | `authorsTraditional` | **Sim** | **Base dos exemplos**: Nomes dos autores dispostos horizontalmente com ORCID, seguidos das instituições e e-mails. |
| | `autoresEmLinha` | `authorsRunIn` | Não | Modo alternativo de autores em lista direta. |
| **Idioma** | `portugues` | `portuguese`, `brazilian` | **Sim** | Rótulos e hifenização em português ("Resumo", "Tabela", etc.). |
| | `ingles` | `english` | Não | Rótulos e hifenização em inglês ("Abstract", "Table", etc.). |
| | `espanhol` | `spanish` | Não | Rótulos e hifenização em espanhol ("Resumen", "Tabla", etc.). |
| **Tipografia** | `semserifa` | `sans` | **Sim** | Família sem serifa (Nimbus Sans / Arial). Recomendada para telas. |
| **Paginação** | `numeropaginas` | `pagenumbers` | Não | Exibe número de página no rodapé (para rascunhos de revisão). |
| **Links** | `linkscomcor` | `colorlinks` | **Sim** | Links em azul `#1051C1` com sublinhado permanente. |

### 3.1 Exemplos Práticos de Configuração da Classe

O parâmetro `autoresTradicional` é adotado como base oficial em todos os modelos de exemplo:

```latex
% Exemplo base oficial (coluna simples, aberto, português, autoria tradicional horizontal):
\documentclass[autoresTradicional]{SBCArt}

% Artigo em duas colunas com autoria tradicional:
\documentclass[twocolumn,autoresTradicional]{SBCArt}

% Submissão anônima para avaliação duplo-cega:
\documentclass[doubleblind,autoresTradicional]{SBCArt}

% Artigo em língua inglesa com autoria tradicional:
\documentclass[english,autoresTradicional]{SBCArt}

% Artigo em língua espanhola com tipografia serifada:
\documentclass[spanish,serif,autoresTradicional]{SBCArt}
```

---

## 4. Preâmbulo: Título, Autores, Instituições e Metadados

### 4.1 Título e Título Traduzido
```latex
\titulo{SBCArt: Diretrizes e Manual do Novo Modelo Oficial de Artigos da SBC}
\titulotraduzido{SBCArt: Guidelines and Manual for the New Official SBC Article Template}

% Cabeçalhos correntes no topo da página:
\titulocurto{Manual do Modelo SBCArt} % ou \shorttitle{...}
\autorcurto{Exemplo et al. (2026)}    % ou \shortauthor{...}
```

### 4.2 Disposição Horizontal de Autores, Instituições e E-mails
Os nomes dos autores são dispostos **horizontalmente** em linha contínua, com links textuais ORCID e marcadores sobrescritos vinculados às suas instituições. Imediatamente abaixo, apresentam-se as respectivas instituições (em itálico) e os e-mails (em fonte monoespaçada com hiperlinks diretos):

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

% Cadastro de siglas institucionais e endereços físicos:
\instituicao{UniExemplo}{Universidade de Exemplo, Rua dos Exemplos, 0, Cidade Exemplo, Brasil}
\instituicao{IMT}{Instituto Modelo de Tecnologia, Av. das Amostras, 100, Cidade Modelo, Brasil}
```
*Equivalentes em inglês:* `\author{...}` e `\institution{...}`.

### 4.3 Metadados do Evento para JEMS3 e SBC OpenLib (SOL)
```latex
\metadata
  {
    publicationTitle={Simpósio Brasileiro de Computação (SBC 2026)},
    publicationAcronym={SBC 2026},
    idjems={12345},
    publicationYear=2026,
    bibstyle=sbc, % 'sbc' (autor-data) ou 'sbc-num' (numérico)
  }
```

---

## 5. Resumos, Abstract e Palavras-Chave

Declare no preâmbulo:

```latex
\resumo{Este artigo apresenta as diretrizes de escrita científica acessível...}
\palavraschave{SBCArt \sep Acessibilidade Digital \sep PDF/UA \sep JEMS3}

\abstract{This paper presents the digital accessibility scientific guidelines...}
\keywords{SBCArt \sep Digital Accessibility \sep PDF/UA \sep JEMS3}
```

**Ordem dos Resumos:**
- Artigo em Português: Resumo primeiro $\to$ Abstract em seguida com o `\titulotraduzido` em inglês.
- Artigo em Inglês: Abstract primeiro $\to$ Resumo em seguida com o `\titulotraduzido` em português.
- Artigo em Espanhol: Resumen primeiro $\to$ Abstract em seguida com o `\titulotraduzido` em inglês.

**Design Editorial Moderno:**
O bloco de Resumo e Abstract é composto automaticamente em uma moldura institucional estilizada com filete vertical à esquerda em azul institucional SBC (`#1051C1`) e fundo suave em cinza-gelo (`#F8FAFC`, contraste com o texto preto de 20.4:1, atendendo ao nível AAA da WCAG 2.2), seguido por um filete sutil de transição para a primeira seção.

---

## 6. Inserção de Figuras Acessíveis

A classe `SBCArt.cls` **exige** que toda imagem possua texto alternativo explicativo. Imagens sem descrição geram erro de compilação.

### 6.1 Inserção Básica com Hover Tooltip
O comando `\figuraacessivel` gera automaticamente uma anotação PDF `/TU` que exibe um *tooltip* flutuante ao passar o mouse:

```latex
\begin{figure}[htbp]
  \centering
  \figuraacessivel
    {Diagrama de blocos com três módulos: ingestão de dados, processamento distribuído com balanceamento de carga e persistência em banco relacional.}
    {width=0.85\linewidth}
    {figuras/minha_figura}
  \caption{Arquitetura modular do sistema proposto (passe o mouse para ler a descrição).}
  \label{fig:arquitetura}
\end{figure}
```
*Comando equivalente em inglês:*
```latex
\accessiblefigure{Detailed alternative text}{width=0.85\linewidth}{figuras/my_graphic}
```

### 6.2 Ajuste Proporcional e Altura Máxima
Para imagens altas que não devem exceder a altura da mancha:
```latex
\figuraacessivel{Texto descritivo}{width=0.8\linewidth, height=8cm, keepaspectratio}{figuras/fluxo}
```

### 6.3 Múltiplas Figuras Lado a Lado (Subfiguras com `minipage`)
Usar `minipage` é a solução mais recomendada para o Overleaf, pois não exige pacotes adicionais e compila instantaneamente:

```latex
\begin{figure}[htbp]
  \centering
  % Primeira subfigura (48% da largura da linha)
  \begin{minipage}[b]{0.48\linewidth}
    \centering
    \figuraacessivel{Gráfico de dispersão do Algoritmo A com convergência rápida em 50 iterações.}{width=\linewidth}{figuras/grafico_a}
    \caption*{(a) Desempenho do Algoritmo A}
    \label{fig:sub_a}
  \end{minipage}
  \hfill
  % Segunda subfigura (48% da largura da linha)
  \begin{minipage}[b]{0.48\linewidth}
    \centering
    \figuraacessivel{Gráfico de dispersão do Algoritmo B apresentando oscilações até a convergência em 120 iterações.}{width=\linewidth}{figuras/grafico_b}
    \caption*{(b) Desempenho do Algoritmo B}
    \label{fig:sub_b}
  \end{minipage}
  \caption{Comparativo experimental: (a) rápida estabilização de A; (b) oscilações transitórias de B.}
  \label{fig:comparativo}
\end{figure}
```

### 6.4 Figuras em Largura Dupla no Modo Duas Colunas
No modo `twocolumn`, figuras que precisam cruzar as duas colunas devem usar `figure*`:
```latex
\begin{figure*}[t]
  \centering
  \figuraacessivel{Diagrama abrangente da rede neural convolucional.}{width=0.9\textwidth}{figuras/rede_ampla}
  \caption{Visão panorâmica da arquitetura neural profunda.}
  \label{fig:rede_completa}
\end{figure*}
```

---

## 7. Tabelas Acessíveis e Redimensionamento

### 7.1 Regras de Acessibilidade
- Utilize linhas horizontais limpas (`booktabs`): `\toprule`, `\midrule` e `\bottomrule`.
- **Nunca use linhas verticais `|`** no alinhamento das colunas (use `{llr}`, jamais `{|l|l|r|}`).
- Alinhe dados numéricos à direita (`r`).

### 7.2 Tabela Auto-Ajustável à Largura da Página (`tabularx`)
Para tabelas com texto descritivo longo:

```latex
% No preâmbulo: \usepackage{tabularx}
\begin{table}[htbp]
  \caption{Comparação funcional das arquiteturas avaliadas.}
  \label{tab:funcional}
  \centering
  \begin{tabularx}{\linewidth}{lXrr}
    \toprule
    \textbf{Abordagem} & \textbf{Descrição do Mecanismo de Acessibilidade} & \textbf{Complexidade} & \textbf{Score} \\
    \midrule
    Legada             & Notas de rodapé numéricas com referências distantes. & $O(n^2)$ & 4.2 \\
    SBCArt In-Line     & Autores, afiliações e ORCIDs em linha contínua acessível. & $O(n)$ & 9.8 \\
    \bottomrule
  \end{tabularx}
\end{table}
```

### 7.3 Redimensionamento com `adjustbox`
Quando uma tabela técnica possui muitas colunas numéricas:

```latex
% No preâmbulo: \usepackage{adjustbox}
\begin{table}[htbp]
  \caption{Matriz consolidada de benchmarks de latência.}
  \label{tab:benchmark}
  \centering
  \begin{adjustbox}{width=\linewidth}
  \begin{tabular}{lcccccc}
    \toprule
    \textbf{Cenário} & \textbf{T1} & \textbf{T2} & \textbf{T3} & \textbf{T4} & \textbf{T5} & \textbf{Média} \\
    \midrule
    Alfa & 12,3 & 14,1 & 11,8 & 12,0 & 13,5 & 12,74 \\
    Beta & 45,0 & 42,8 & 44,1 & 43,9 & 46,2 & 44,40 \\
    \bottomrule
  \end{tabular}
  \end{adjustbox}
\end{table}
```

---

---

## 8. Caixas de Destaque Semânticas (Callout Boxes)

O SBCArt oferece cinco ambientes nativos de alta performance para realçar conclusões, definições, advertências e exemplos sem a sobrecarga de pacotes pesados como `tcolorbox`. Todas as caixas possuem fundo suave (`#F8FAFC`, contraste com texto preto > 20:1) e barra lateral colorida de 2.5pt:

| Ambiente em Português | Alias em Inglês | Cor da Borda | Finalidade Típica |
| :--- | :--- | :--- | :--- |
| `\begin{destaque}[Título]` | `\begin{takeaway}[Title]` | Azul SBC `#1051C1` | Conclusões fundamentais, principais achados e mensagens centrais. |
| `\begin{definicao}[Título]` | `\begin{definition}[Title]` | Azul SBC `#1051C1` | Definições formais, teoremas e conceitos teóricos. |
| `\begin{observacao}[Título]` | `\begin{note}[Title]` | Ardósia `#475569` | Notas técnicas, considerações metodológicas e ressalvas. |
| `\begin{exemplo}[Título]` | `\begin{example}[Title]` | Verde SBC `#0D856C` | Casos de uso práticos, instâncias de teste e ilustrações. |
| `\begin{aviso}[Título]` | `\begin{warning}[Title]` | Âmbar `#D97706` | Advertências éticas, alertas de anonimização e conformidade. |

### Exemplo de Uso:
```latex
\begin{destaque}[Mensagem Central do Artigo]
A conformidade rigorosa com normas de acessibilidade digital amplia o alcance da publicação científica e assegura o direito de acesso ao conhecimento.
\end{destaque}

\begin{definicao}[Acessibilidade Digital em Artigos Científicos]
Práticas de diagramação, estruturação semântica e contraste que asseguram o acesso irrestrito ao conhecimento técnico por pessoas com deficiência.
\end{definicao}

\begin{exemplo}[Redundância Multicanal em Gráficos]
Combine cores com traços variados e marcadores geométricos para garantir legibilidade mesmo em impressão monocromática.
\end{exemplo}

\begin{aviso}[Alerta de Avaliação Double-Blind]
Omitir nomes dos autores, afiliações e financiamentos identificáveis na versão inicial de submissão.
\end{aviso}

\begin{observacao}
O título entre colchetes é opcional; quando omitido, a classe imprime o rótulo padrão correspondente ao idioma ativo.
\end{observacao}
```

---

## 9. Pseudocódigo e Algoritmos

A classe carrega nativamente os pacotes `algorithm` e `algpseudocode`:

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

---

## 10. Hiperlinks e URLs Acessíveis

### 10.1 Regra de Ouro da Acessibilidade
- ❌ **Proibido:** Textos genéricos como *"clique aqui"*, *"neste link"* ou URLs soltas no texto. Leitores de tela listam links fora de contexto (ex.: `Insert + F7` no NVDA); links genéricos impedem a navegação de usuários cegos.
- ✔️ **Obrigatório:** Texto âncora descritivo com destino claro:
  ```latex
  Os anais completos estão disponíveis na \href{https://sol.sbc.org.br}{SBC OpenLib (SOL)}.
  ```
- URLs longas em notas de rodapé:
  ```latex
  \footnote{Disponível no repositório oficial: \url{https://sol.sbc.org.br/index.php/anais}}
  ```

---

## 11. Seções Pós-Texto, Apêndices e Referências

### 11.1 Declarações CRediT, Agradecimentos e Financiamento
Declare no preâmbulo:
```latex
\contribuicoes{J.S.E. concebeu a metodologia. M.S.M. realizou os experimentos.}
\agradecimentos{Agradecemos aos revisores pelas sugestões valiosas.}
\financiamento{Financiado pela CAPES (Código 001) e CNPq.}
\disponibilidadedados{Os dados estão disponíveis publicamente no repositório Zenodo.}
```
> No modo `doubleblind`, `\agradecimentos` e `\financiamento` são **ocultados automaticamente**.

### 11.2 Apêndices e Anexos
Inseridos após a bibliografia:
```latex
% Apêndices (produção dos próprios autores):
\apendice % ou \appendix
\section{Demonstrações Matemáticas Estendidas}
...

% Anexos (documentos de terceiros ou oficiais):
\anexo
\section{Parecer do Comitê de Ética em Pesquisa}
...
```

### 11.3 Citações e Impressão da Bibliografia
- **Citação Indireta:** `\cite{chave}` $\rightarrow$ `(Silva et al., 2026)`
- **Citação Direta no Texto:** `\citeonline{chave}` (ou `\textcite{chave}`) $\rightarrow$ `Silva et al. (2026)`
- **Impressão da Bibliografia:**
  ```latex
  \SBCprintbibliography % ou \SBCimprimirbibliografia
  ```

---

## 12. Identidade Visual Institucional da SBC e Acessibilidade

O design visual do modelo SBCArt baseia-se no Manual de Usos da Marca da SBC e nas recomendações de acessibilidade digital da Comissão Especial de Interação Humano-Computador (CEIHC, 2026), combinando elegância institucional com rigor técnico (WCAG 2.2 AAA e ABNT NBR 17225):

### 12.1 Paleta Institucional Calibrada para Acessibilidade

| Elemento Visual | Referência Oficial SBC | Hex Calibrado | Taxa de Contraste | Nível WCAG | Aplicação Primária |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Azul Institucional** | Process Blue C/U (`#1479BE`) | `#1051C1` | **6.4:1** sobre branco | WCAG 2.2 AAA | Links sublinhados, barra do resumo e caixas de `destaque`/`definicao`. |
| **Verde Institucional** | Pantone 3278 C/U (`#0A846C`) | `#0D856C` | **4.75:1** sobre branco | WCAG 2.2 AA | Caixas de `exemplo`, ilustrações técnicas e segmento da régua do cabeçalho. |
| **Amarelo Institucional**| Pantone 7548 C/U (`#F5C414`) | `#F6C61D` | Acento visual | Identidade de Marca | Segmento da régua do cabeçalho institucional. |
| **Âmbar Alerta** | Alerta Acessível | `#D97706` | **4.8:1** sobre branco | WCAG 2.2 AA | Caixas de advertência (`aviso` / `warning`) e considerações éticas. |
| **Cinza Escuro (Texto)** | Pantone Cool Gray 11 (`#808184`) | `#6E6E6E` | **5.9:1** sobre branco | WCAG 2.2 AA | Subtítulos traduzidos, metadados, caixas `observacao` e segmento cinza da régua. |
| **Cinza Claro (Borda)** | Pantone Cool Gray 4 (`#D1D3D4`) | `#CBD5E1` | Divisor sutil | Conforto Visual | Filetes divisórios sutis e transições estruturais. |
| **Fundo Suave** | Slate 50 | `#F8FAFC` | **> 20:1** com texto preto | WCAG 2.2 AAA | Sombreamento de fundo com baixo cansaço visual para caixas. |

> [!NOTE]
> **Racional Científico da Calibração:** O azul da marca para impressão (`#1479BE`) possui contraste de 3.6:1 sobre branco, abaixo do limiar de 4.5:1 exigido pela WCAG AA e ABNT NBR 17225. A calibração para `#1051C1` preserva a autêntica identidade da SBC ao mesmo tempo em que atinge 6.4:1 (nível AAA). De forma idêntica, `#6E6E6E` assegura 5.9:1 para subtítulos.

### 12.2 Régua Institucional Colorida no Cabeçalho
Abaixo da linha de licença Creative Commons CC BY 4.0 na primeira página, o modelo inclui uma elegante régua institucional com as quatro cores oficiais da SBC distribuídas de forma perfeitamente balanceada (25% cada): uma barra em azul institucional (`#1051C1`), uma barra em amarelo (`#F6C61D`), uma barra em verde (`#0D856C`) e uma barra em cinza (`#6E6E6E`), separadas por micro-espaços de 2pt. Esse toque visual garante imediata identificação institucional da SBC com tempo zero de compilação.

### 12.3 Redundância Multicanal em Gráficos
Em cumprimento ao *Guia de Gráficos em Linguagem Simples* da SBC (Oliveira, Cappelli e Oliveira, 2023) e ao relatório da CEIHC (2026):
1. **Nunca utilize apenas cor** para distinguir séries de dados;
2. Em gráficos de linhas, combine estilos de traço (sólido, tracejado, pontilhado) e marcadores geométricos distintos (círculos, triângulos, quadrados);
3. Posicione rótulos textuais diretos sobre as séries sempre que o espaço permitir, reduzindo a carga cognitiva de consulta à legenda.

---

## 13. Guia de Uso no Overleaf

1. Compacte a pasta `latex/` do repositório em um arquivo `.zip`.
2. No Overleaf, clique em **New Project** $\rightarrow$ **Upload Project** e selecione o `.zip`.
3. Certifique-se de que o compilador está configurado como **pdfLaTeX** (*Menu* $\rightarrow$ *Compiler* $\rightarrow$ *pdfLaTeX*). **Não utilize LuaLaTeX ou XeLaTeX**.
4. Clique em **Recompile**. O documento compilará em menos de 2 segundos.

---

## 14. Checklist Pré-Submissão para Autores LaTeX

- [ ] Compilação com **pdfLaTeX** sem erros ou avisos de referências indefinidas.
- [ ] Nomes dos autores dispostos horizontalmente, acompanhados de suas instituições e e-mails respectivos.
- [ ] Todas as figuras inseridas com `\figuraacessivel` (ou `\accessiblefigure`) com descrição detalhada.
- [ ] Subfiguras construídas com `minipage` ou `subcaption` com texto alt individual para cada painel.
- [ ] Gráficos com redundância de canal (linhas tracejadas, marcadores ou rótulos, além de cor).
- [ ] Tabelas construídas com `booktabs`, sem nenhuma barra vertical `|`.
- [ ] Caixas de destaque semânticas empregadas com os ambientes oficiais (`destaque`, `definicao`, `exemplo`, `observacao`, `aviso`).
- [ ] Pseudocódigos estruturados com `algorithm` e numeração de linhas `[1]`.
- [ ] Nenhum link contém texto genérico como "clique aqui" ou "neste link".
- [ ] Se a submissão for anônima, a opção `doubleblind` está ativa e não há dados revelados.
- [ ] Bibliografia impressa via `\SBCprintbibliography`.
