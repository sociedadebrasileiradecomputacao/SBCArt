%% SBCArt.cls — Modelo Oficial de Artigos da SBC (SBCArt)
%% Sociedade Brasileira de Computação (SBC)
%%
%% Diretrizes Arquiteturais:
%% 1. Compilação ultrarrápida (< 1s) sob pdfLaTeX com fontes Type 1 (txfonts).
%% 2. Acessibilidade Total (PDF/UA e Diretrizes de Acessibilidade SBC):
%%    - Coluna simples por padrão (opção twocolumn suportada);
%%    - Família sem serifa no corpo por padrão (opção serif suportada);
%%    - Afiliações e e-mails lineares por autor (Acessibilidade);
%%    - Alto contraste: subtítulo em #6E6E6E (5.9:1) e links em #1051C1 (6.4:1);
%%    - Links com duplo reforço visual: cor e sublinhado (\uline);
%%    - Fórmulas matemáticas assistivas com axessibility (ActualText);
%%    - Imagens acessíveis obrigatórias via \figuraacessivel com tooltip/alt (/TU);
%%    - Citação autor-data por padrão (estilo numérico suportado);
%% 3. Matriz de Variações Parametrizada:
%%    - Layout: onecolumn (padrão) / twocolumn
%%    - Revisão: singleblind (padrão) / doubleblind (anonymous)
%%    - Idioma: portuguese (padrão) / english / spanish
%% 4. Compatibilidade completa com JEMS3 e SBC OpenLib (SOL):
%%    - 15 campos de metadados ricos (templateVersion="1.0");
%%    - Marcadores de bibliografia ##init_bibliography## e ##end_bibliography##;
%%    - Exibição de título do documento na janela (pdfdisplaydoctitle).
%%
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{SBCArt}[2026/10/05 v1.0 Template Oficial de Artigos da SBC (SBCArt)]

\ifdefined\pdfminorversion
  \pdfminorversion=7
\fi

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% MATRIZ DE OPÇÕES
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

%% --- 1. Layout: onecolumn (padrão) vs. twocolumn ---
\newif\if@sbcart@twocolumn
\@sbcart@twocolumnfalse
\DeclareOption{onecolumn}{\@sbcart@twocolumnfalse}
\DeclareOption{singlecolumn}{\@sbcart@twocolumnfalse}
\DeclareOption{umacoluna}{\@sbcart@twocolumnfalse}
\DeclareOption{twocolumn}{\@sbcart@twocolumntrue}
\DeclareOption{duascolunas}{\@sbcart@twocolumntrue}
\DeclareOption{1col}{\@sbcart@twocolumnfalse}
\DeclareOption{2col}{\@sbcart@twocolumntrue}

%% --- 2. Revisão: singleblind (padrão) vs. doubleblind ---
\newif\if@sbcart@doubleblind
\@sbcart@doubleblindfalse
\DeclareOption{singleblind}{\@sbcart@doubleblindfalse}
\DeclareOption{notblind}{\@sbcart@doubleblindfalse}
\DeclareOption{revisaoaberta}{\@sbcart@doubleblindfalse}
\DeclareOption{aberto}{\@sbcart@doubleblindfalse}
\DeclareOption{doubleblind}{\@sbcart@doubleblindtrue}
\DeclareOption{blind}{\@sbcart@doubleblindtrue}
\DeclareOption{anonymous}{\@sbcart@doubleblindtrue}
\DeclareOption{duplocego}{\@sbcart@doubleblindtrue}
\DeclareOption{anonimo}{\@sbcart@doubleblindtrue}

%% --- 3. Idioma: portuguese (padrão) vs. english vs. spanish ---
\newif\if@sbcart@english
\newif\if@sbcart@spanish
\@sbcart@englishfalse
\@sbcart@spanishfalse
\DeclareOption{portuguese}{\@sbcart@englishfalse\@sbcart@spanishfalse}
\DeclareOption{portugues}{\@sbcart@englishfalse\@sbcart@spanishfalse}
\DeclareOption{brazilian}{\@sbcart@englishfalse\@sbcart@spanishfalse}
\DeclareOption{english}{\@sbcart@englishtrue\@sbcart@spanishfalse}
\DeclareOption{ingles}{\@sbcart@englishtrue\@sbcart@spanishfalse}
\DeclareOption{spanish}{\@sbcart@englishfalse\@sbcart@spanishtrue}
\DeclareOption{espanhol}{\@sbcart@englishfalse\@sbcart@spanishtrue}

%% --- 4. Tipografia: sans (padrão de acessibilidade) vs. serif ---
\newif\if@sbcart@sans
\@sbcart@sanstrue
\DeclareOption{sans}{\@sbcart@sanstrue}
\DeclareOption{sansserif}{\@sbcart@sanstrue}
\DeclareOption{semserifa}{\@sbcart@sanstrue}
\DeclareOption{serif}{\@sbcart@sansfalse}
\DeclareOption{comserifa}{\@sbcart@sansfalse}

%% --- 5. Numeração de páginas (desligada por padrão) ---
\newif\if@sbcart@numeropaginas
\@sbcart@numeropaginasfalse
\DeclareOption{numeropaginas}{\@sbcart@numeropaginastrue}
\DeclareOption{numeracaopaginas}{\@sbcart@numeropaginastrue}
\DeclareOption{pagenumbers}{\@sbcart@numeropaginastrue}
\DeclareOption{semnumeropaginas}{\@sbcart@numeropaginasfalse}
\DeclareOption{nopagenumbers}{\@sbcart@numeropaginasfalse}

%% --- 6. Cores nos links ---
\newif\if@sbcart@colorlinks
\@sbcart@colorlinkstrue
\DeclareOption{colorlinks}{\@sbcart@colorlinkstrue}
\DeclareOption{linkscomcor}{\@sbcart@colorlinkstrue}
\DeclareOption{nocolorlinks}{\@sbcart@colorlinksfalse}
\DeclareOption{semlinkscomcor}{\@sbcart@colorlinksfalse}

%% --- 7. Disposição de Autores (compatibilidade linear e clássica) ---
\newif\if@sbcart@authorsrunin
\newif\if@sbcart@authorsruninset
\@sbcart@authorsruninsetfalse
\DeclareOption{authorsRunIn}{\@sbcart@authorsrunintrue\@sbcart@authorsruninsettrue}
\DeclareOption{autoresEmLinha}{\@sbcart@authorsrunintrue\@sbcart@authorsruninsettrue}
\DeclareOption{authorsInParagraph}{\@sbcart@authorsrunintrue\@sbcart@authorsruninsettrue}
\DeclareOption{authorsTraditional}{\@sbcart@authorsruninfalse\@sbcart@authorsruninsettrue}
\DeclareOption{autoresTradicional}{\@sbcart@authorsruninfalse\@sbcart@authorsruninsettrue}
\DeclareOption{authorstraditional}{\@sbcart@authorsruninfalse\@sbcart@authorsruninsettrue}
\DeclareOption{autorestradicional}{\@sbcart@authorsruninfalse\@sbcart@authorsruninsettrue}
\DeclareOption{authorsrunin}{\@sbcart@authorsrunintrue\@sbcart@authorsruninsettrue}
\DeclareOption{autoresemlinha}{\@sbcart@authorsrunintrue\@sbcart@authorsruninsettrue}
\DeclareOption{institutionsInBlock}{}
\DeclareOption{institutionsInFootnotes}{}
\DeclareOption{institutionsAtEnd}{}

%% Repassa outras opções para article
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{article}}
\ProcessOptions\relax

%% Ajusta o padrão de layout de autores se não especificado explicitamente
\if@sbcart@authorsruninset\else
  \@sbcart@authorsruninfalse
\fi

%% Carrega a classe base com layout parametrizado
\if@sbcart@twocolumn
  \PassOptionsToClass{twocolumn}{article}
\else
  \PassOptionsToClass{onecolumn}{article}
\fi
\LoadClass[a4paper,10pt]{article}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% GEOMETRIA DA PÁGINA
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\RequirePackage{geometry}
\geometry{
  headsep      = 8.04pt,
  headheight   = 34pt,
  columnsep    = 18pt,
  footskip     = 18pt,
  left         = 17.5mm,
  right        = 17.5mm,
  top          = 27mm,
  bottom       = 24mm,
}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% TIPOGRAFIA E IDIOMAS
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\RequirePackage[T1]{fontenc}

%% Carregamento do Babel com suporte multilíngue
\if@sbcart@english
  \RequirePackage[brazilian,spanish,main=english]{babel}
  \newcommand*{\@sbc@lang}{en}
  \newcommand*{\@sbc@shortlang}{en}
\else\if@sbcart@spanish
  \RequirePackage[brazilian,english,main=spanish]{babel}
  \newcommand*{\@sbc@lang}{es}
  \newcommand*{\@sbc@shortlang}{es}
\else
  \RequirePackage[english,spanish,main=brazilian]{babel}
  \newcommand*{\@sbc@lang}{pt-BR}
  \newcommand*{\@sbc@shortlang}{pt}
\fi\fi

%% Fontes
\ifdefined\pdfgentounicode
  \input{glyphtounicode}
  \pdfgentounicode=1
\fi
\RequirePackage{amsmath}
\RequirePackage{txfonts}

%% Matemática assistiva via axessibility (com accsupp para pdfLaTeX)
\IfFileExists{axessibility.sty}{%
  \RequirePackage[accsupp]{axessibility}%
}{}

%% Tipografia sem serifa para acessibilidade
\if@sbcart@sans
  \renewcommand{\familydefault}{\sfdefault}
  \renewcommand{\sfdefault}{phv}
\fi

%% Corpos e entrelinhas calibrados com o modelo Word e referência
\renewcommand\normalsize{\fontsize{10.54}{13.5}\selectfont
  \abovedisplayskip 10\p@ \belowdisplayskip 10\p@
  \abovedisplayshortskip \z@ \belowdisplayshortskip 6\p@}
\renewcommand\small{\fontsize{9.54}{12}\selectfont
  \abovedisplayskip 8.5\p@ \belowdisplayskip 8.5\p@
  \abovedisplayshortskip \z@ \belowdisplayshortskip 5\p@}
\renewcommand\footnotesize{\fontsize{8.53}{10.5}\selectfont
  \abovedisplayskip 6\p@ \belowdisplayskip 6\p@
  \abovedisplayshortskip \z@ \belowdisplayshortskip 3\p@}
\renewcommand\scriptsize{\fontsize{7.5}{9}\selectfont}
\renewcommand\tiny{\fontsize{5.5}{6.5}\selectfont}
\renewcommand\large{\fontsize{12.5}{15}\selectfont}
\renewcommand\Large{\fontsize{15}{18}\selectfont}
\renewcommand\LARGE{\fontsize{18}{22}\selectfont}
\normalfont\normalsize

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% CORES, GRÁFICOS, TABELAS, ACESSIBILIDADE E LINKS (WCAG 2.2 / ABNT 17225)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\RequirePackage{xcolor}
\definecolor{sbc@url}{HTML}{1051C1}        % 6.4:1 sobre branco (Alto Contraste WCAG AAA)
\definecolor{sbc@azul}{HTML}{1051C1}       % Azul institucional SBC (6.4:1 WCAG AAA)
\definecolor{sbc@verde}{HTML}{0D856C}      % Verde institucional SBC Pantone 3278 C/U (4.75:1 WCAG AA)
\definecolor{sbc@amarelo}{HTML}{F6C61D}    % Amarelo institucional SBC Pantone 7548 C/U (micro-destaques)
\definecolor{sbc@aviso}{HTML}{D97706}      % Âmbar para alertas e advertências (4.8:1 WCAG AA)
\definecolor{sbc@cinza}{HTML}{6E6E6E}      % Pantone Cool Gray 11 calibrado (5.9:1 WCAG AA)
\definecolor{sbc@boxbg}{HTML}{F8FAFC}      % Fundo suave de destaque (Slate 50, contraste >20:1)
\definecolor{sbc@cinzaborda}{HTML}{CBD5E1} % Filete divisório refinado (Slate 300)
\definecolor{sbc@cinzaescuro}{HTML}{475569}% Cinza ardósia para observações (Slate 600)

%% Carregar graphicx, booktabs e float ANTES de hyperref evita destinos duplicados
\RequirePackage{graphicx}
\RequirePackage{booktabs}
\renewcommand{\arraystretch}{1.18}
\setlength{\heavyrulewidth}{0.8pt}
\setlength{\lightrulewidth}{0.4pt}
\setlength{\cmidrulewidth}{0.3pt}
\RequirePackage{float}

%% Parâmetros calibrados para posicionamento de floats (evita páginas e colunas vazias)
\renewcommand{\topfraction}{0.90}
\renewcommand{\bottomfraction}{0.80}
\renewcommand{\textfraction}{0.10}
\renewcommand{\floatpagefraction}{0.75}
\renewcommand{\dbltopfraction}{0.90}
\renewcommand{\dblfloatpagefraction}{0.75}
\setcounter{topnumber}{4}
\setcounter{bottomnumber}{3}
\setcounter{totalnumber}{6}
\setcounter{dbltopnumber}{4}

\RequirePackage{hyperref}
\hypersetup{
  pdflang            = \@sbc@lang,
  pdfdisplaydoctitle = true,
  colorlinks         = true,
  linkcolor          = sbc@url,
  citecolor          = sbc@url,
  urlcolor           = sbc@url,
  breaklinks         = true,
}
\urlstyle{same}

\ifdefined\pdfcatalog
  \pdfcatalog{/MarkInfo << /Marked true >>}
\fi

%% Reforço visual duplo de links (sublinhado acessível)
\RequirePackage[normalem]{ulem}
\let\@sbc@href\href
\renewcommand{\href}[2]{\@sbc@href{#1}{\uline{#2}}}
\let\@sbc@url\url
\renewcommand{\url}[1]{\@sbc@href{#1}{\uline{\nolinkurl{#1}}}}

%% Desativa comandos visuais nas strings internas do PDF para evitar avisos
\pdfstringdefDisableCommands{%
  \def\sep{; }%
  \def\uline#1{#1}%
  \def\href#1#2{#2}%
  \def\url#1{#1}%
  \def\\{ }%
}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% ALGORITMOS E FIGURAS ACESSÍVEIS
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% algorithm deve ser carregado DEPOIS de hyperref (e float antes de hyperref)
\RequirePackage{algorithm}
\RequirePackage{algpseudocode}
\providecommand*{\toclevel@algorithm}{0}

\if@sbcart@english
  \floatname{algorithm}{Algorithm}
  \renewcommand{\algorithmicrequire}{\textbf{Input:}}
  \renewcommand{\algorithmicensure}{\textbf{Output:}}
\else\if@sbcart@spanish
  \floatname{algorithm}{Algoritmo}
  \renewcommand{\algorithmicrequire}{\textbf{Entrada:}}
  \renewcommand{\algorithmicensure}{\textbf{Salida:}}
\else
  \floatname{algorithm}{Algoritmo}
  \renewcommand{\algorithmicrequire}{\textbf{Entrada:}}
  \renewcommand{\algorithmicensure}{\textbf{Saída:}}
\fi\fi

%% Tooltip nativo de PDF (/TU) sem dependência de pdfcomment/soulutf8
\newsavebox{\@sbc@imgbox}
\newcount\@sbc@tooltipcnt
\@sbc@tooltipcnt=0\relax
\newcommand{\@sbc@tooltip}[2]{%
  \leavevmode
  \global\advance\@sbc@tooltipcnt by 1\relax
  \sbox{\@sbc@imgbox}{#1}%
  \pdfstringdef\@sbc@alt@pdf{#2}%
  \ifdefined\pdfannot
    \pdfannot width \wd\@sbc@imgbox height \ht\@sbc@imgbox depth \dp\@sbc@imgbox {%
      /Subtype /Widget
      /TU (\@sbc@alt@pdf)
      /T (sbc-tooltip-\the\@sbc@tooltipcnt)
      /C [ ]
      /FT /Btn
      /F 768
      /Ff 65536
      /H /N
      /BS << /W 0 >>
    }%
  \else\ifdefined\pdfextension
    \pdfextension annot width \wd\@sbc@imgbox height \ht\@sbc@imgbox depth \dp\@sbc@imgbox {%
      /Subtype /Widget
      /TU (\@sbc@alt@pdf)
      /T (sbc-tooltip-\the\@sbc@tooltipcnt)
      /C [ ]
      /FT /Btn
      /F 768
      /Ff 65536
      /H /N
      /BS << /W 0 >>
    }%
  \fi\fi
  \usebox{\@sbc@imgbox}%
}

%% \figuraacessivel{descrição}{opções}{arquivo}
%% Toda figura requer texto alternativo (/TU e tooltip hover no leitor de PDF)
\newcommand{\figuraacessivel}[3]{%
  \begingroup
    \def\@sbc@alt{#1}%
    \ifx\@sbc@alt\@empty
      \ClassError{SBCArt}{Figura sem texto alternativo}%
        {Toda figura requer descricao textual acessivel para leitores de tela (Diretrizes de Acessibilidade SBC).}%
    \fi
  \endgroup
  \@sbc@tooltip{\includegraphics[#2]{#3}}{#1}%
}

%% \sbcimage[opções]{arquivo}{descrição} — Equivalente direto e compatível com manual original
\NewDocumentCommand{\sbcimage}{ O{} m m }{%
  \figuraacessivel{#3}{#1}{#2}%
}

%% Versão em português de \sbcimage
\NewDocumentCommand{\sbcfigura}{ O{} m m }{%
  \sbcimage[#1]{#2}{#3}%
}

%% Versão em inglês de \figuraacessivel
\NewDocumentCommand{\accessiblefigure}{ m O{} m }{%
  \figuraacessivel{#1}{#2}{#3}%
}
\NewDocumentCommand{\accessibleimage}{ m O{} m }{%
  \figuraacessivel{#1}{#2}{#3}%
}

%% Configuração acessível e moderna para listagens de código (listings)
\AtBeginDocument{%
  \@ifpackageloaded{listings}{%
    \lstset{%
      basicstyle=\ttfamily\small,
      breaklines=true,
      backgroundcolor=\color{sbc@boxbg},
      frame=single,
      rulecolor=\color{sbc@cinzaborda},
      numbers=left,
      numberstyle=\tiny\color{sbc@cinza},
      keywordstyle=\bfseries\color{sbc@url},
      captionpos=b%
    }%
  }{}%
}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% CAIXAS DE DESTAQUE SEMÂNTICAS (WCAG 2.2 AAA / DESIGN EDITORIAL MODERNO)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\newsavebox{\@sbc@boxcallout}
\NewDocumentEnvironment{sbccaixa}{ m m m o }{%
  %% #1 = cor_borda, #2 = cor_fundo, #3 = rotulo_padrao, #4 = titulo_opcional
  \par\vspace{6pt}%
  \noindent
  \begin{lrbox}{\@sbc@boxcallout}%
    \begin{minipage}{\dimexpr\linewidth-2\fboxsep-2.5pt-9pt\relax}%
      {\sffamily\bfseries\color{#1}%
        \IfValueTF{#4}{#4}{#3}%
      }\par\vspace{3pt}%
      \fontsize{9.6}{12.5}\selectfont
      \ignorespaces
}{%
      \unskip
    \end{minipage}%
  \end{lrbox}%
  \begingroup
    \setlength{\fboxsep}{7pt}%
    \colorbox{#2}{%
      \makebox[\dimexpr\linewidth-2\fboxsep\relax][l]{%
        \textcolor{#1}{\rule[-\dp\@sbc@boxcallout]{2.5pt}{\dimexpr\ht\@sbc@boxcallout+\dp\@sbc@boxcallout\relax}}%
        \hspace{9pt}%
        \usebox{\@sbc@boxcallout}%
      }%
    }%
  \endgroup
  \par\vspace{6pt}%
}

%% Rótulos padrão de caixas por idioma
\if@sbcart@english
  \newcommand*{\@sbc@lbl@destaque}{Key Takeaway}
  \newcommand*{\@sbc@lbl@definicao}{Definition}
  \newcommand*{\@sbc@lbl@observacao}{Note}
  \newcommand*{\@sbc@lbl@exemplo}{Example}
  \newcommand*{\@sbc@lbl@aviso}{Warning}
\else\if@sbcart@spanish
  \newcommand*{\@sbc@lbl@destaque}{Destacado}
  \newcommand*{\@sbc@lbl@definicao}{Definici\string\'on}
  \newcommand*{\@sbc@lbl@observacao}{Observaci\string\'on}
  \newcommand*{\@sbc@lbl@exemplo}{Ejemplo}
  \newcommand*{\@sbc@lbl@aviso}{Aviso}
\else
  \newcommand*{\@sbc@lbl@destaque}{Destaque}
  \newcommand*{\@sbc@lbl@definicao}{Defini\c{c}\~ao}
  \newcommand*{\@sbc@lbl@observacao}{Observa\c{c}\~ao}
  \newcommand*{\@sbc@lbl@exemplo}{Exemplo}
  \newcommand*{\@sbc@lbl@aviso}{Aviso}
\fi\fi

\NewDocumentEnvironment{destaque}{ o }{%
  \begin{sbccaixa}{sbc@azul}{sbc@boxbg}{\@sbc@lbl@destaque}[#1]%
}{%
  \end{sbccaixa}%
}
\NewDocumentEnvironment{takeaway}{ o }{%
  \begin{sbccaixa}{sbc@azul}{sbc@boxbg}{\@sbc@lbl@destaque}[#1]%
}{%
  \end{sbccaixa}%
}

\NewDocumentEnvironment{definicao}{ o }{%
  \begin{sbccaixa}{sbc@azul}{sbc@boxbg}{\@sbc@lbl@definicao}[#1]%
}{%
  \end{sbccaixa}%
}
\NewDocumentEnvironment{definition}{ o }{%
  \begin{sbccaixa}{sbc@azul}{sbc@boxbg}{\@sbc@lbl@definicao}[#1]%
}{%
  \end{sbccaixa}%
}

\NewDocumentEnvironment{observacao}{ o }{%
  \begin{sbccaixa}{sbc@cinzaescuro}{sbc@boxbg}{\@sbc@lbl@observacao}[#1]%
}{%
  \end{sbccaixa}%
}
\NewDocumentEnvironment{note}{ o }{%
  \begin{sbccaixa}{sbc@cinzaescuro}{sbc@boxbg}{\@sbc@lbl@observacao}[#1]%
}{%
  \end{sbccaixa}%
}

\NewDocumentEnvironment{exemplo}{ o }{%
  \begin{sbccaixa}{sbc@verde}{sbc@boxbg}{\@sbc@lbl@exemplo}[#1]%
}{%
  \end{sbccaixa}%
}
\NewDocumentEnvironment{example}{ o }{%
  \begin{sbccaixa}{sbc@verde}{sbc@boxbg}{\@sbc@lbl@exemplo}[#1]%
}{%
  \end{sbccaixa}%
}

\NewDocumentEnvironment{aviso}{ o }{%
  \begin{sbccaixa}{sbc@aviso}{sbc@boxbg}{\@sbc@lbl@aviso}[#1]%
}{%
  \end{sbccaixa}%
}
\NewDocumentEnvironment{warning}{ o }{%
  \begin{sbccaixa}{sbc@aviso}{sbc@boxbg}{\@sbc@lbl@aviso}[#1]%
}{%
  \end{sbccaixa}%
}

\newcommand{\@sbc@orcidicon}[1]{%
  \href{https://orcid.org/#1}{[iD:~#1]}%
}

\raggedbottom
\AtBeginDocument{\raggedbottom}
\setlength{\intextsep}{9pt}
\setlength{\textfloatsep}{12pt}
\setlength{\floatsep}{12pt}

\renewcommand\@makefntext[1]{%
  \setlength{\footnotesep}{1\baselineskip}%
  \@setpar{%
    \@@par
    \@tempdima=\hsize
    \advance\@tempdima-4\p@\relax
    \parshape \@ne 4\p@ \@tempdima
  }%
  \par
  \parindent 1em\noindent
  \hbox to \z@{\hss\@makefnmark\,}#1%
}
\setlength{\skip\footins}{13.5\p@}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% RESUMOS E PALAVRAS-CHAVE
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\newcommand*{\@sbc@resumo}{}
\newcommand*{\@sbc@abstract}{}
\newcommand*{\@sbc@resumen}{}
\newcommand*{\@sbc@palavraschave}{}
\newcommand*{\@sbc@keywords}{}
\newcommand*{\@sbc@palabrasclave}{}

\newcommand{\resumo}[1]{\gdef\@sbc@resumo{#1}}
\renewcommand{\abstract}[1]{\gdef\@sbc@abstract{#1}}
\newcommand{\resumen}[1]{\gdef\@sbc@resumen{#1}}
\newcommand{\palavraschave}[1]{\gdef\@sbc@palavraschave{#1}}
\newcommand{\keywords}[1]{\gdef\@sbc@keywords{#1}}
\newcommand{\palabrasclave}[1]{\gdef\@sbc@palabrasclave{#1}}

\newcommand*{\sep}{\unskip\space
  \raisebox{0.10em}{\scalebox{0.70}{\textbullet}}%
  \space\ignorespaces}

\def\@sbc@capsaux#1#2\@nil{%
  #1{\fontsize{\@sbc@capsize}{\f@baselineskip}\selectfont\MakeUppercase{#2}}%
}
\newcommand*{\@sbc@capsize}{7.3}
\newcommand{\@sbc@caps}[1]{%
  \begingroup
    \protected@edef\@sbc@tmp{#1}%
    \expandafter\@sbc@capsaux\@sbc@tmp\@nil
  \endgroup
}

\newcommand{\@sbc@labelledblock}[2]{%
  \par\noindent
  {\bfseries\@sbc@caps{#1}}\hspace{4.7pt}\ignorespaces #2\par
}

%% Rótulos de idiomas
\if@sbcart@english
  \newcommand*{\resumolabel}{Resumo.}
  \newcommand*{\abstractlabel}{Abstract.}
  \newcommand*{\resumenlabel}{Resumen.}
  \newcommand*{\palavraschavelabel}{Palavras-chave:}
  \newcommand*{\keywordslabel}{Keywords:}
  \newcommand*{\palabrasclavelabel}{Palabras clave:}
  \newcommand*{\sbc@econectivo}{and}
  \newcommand*{\@sbc@anontitle}{[Authors omitted for double-blind review]}
\else\if@sbcart@spanish
  \newcommand*{\resumolabel}{Resumo.}
  \newcommand*{\abstractlabel}{Abstract.}
  \newcommand*{\resumenlabel}{Resumen.}
  \newcommand*{\palavraschavelabel}{Palavras-chave:}
  \newcommand*{\keywordslabel}{Keywords:}
  \newcommand*{\palabrasclavelabel}{Palabras clave:}
  \newcommand*{\sbc@econectivo}{y}
  \newcommand*{\@sbc@anontitle}{[Autores omitidos para revisi\string\'on doble ciego]}
\else
  \newcommand*{\resumolabel}{Resumo.}
  \newcommand*{\abstractlabel}{Abstract.}
  \newcommand*{\resumenlabel}{Resumen.}
  \newcommand*{\palavraschavelabel}{Palavras-chave:}
  \newcommand*{\keywordslabel}{Keywords:}
  \newcommand*{\palabrasclavelabel}{Palabras clave:}
  \newcommand*{\sbc@econectivo}{e}
  \newcommand*{\@sbc@anontitle}{[Autores omitidos para avalia\c{c}\~ao duplo-cega]}
\fi\fi

\newsavebox{\@sbc@boxabstract}

\newcommand{\@sbc@titlerule}{%
  \par
  \vspace{7pt}%
  \noindent\textcolor{sbc@cinzaborda}{\rule{\linewidth}{0.6pt}}%
  \par
  \vspace{12pt}%
}

\newcommand{\@sbc@abstractblock}{%
  \begin{lrbox}{\@sbc@boxabstract}%
    \begin{minipage}{\dimexpr\linewidth-2\fboxsep-2.5pt-9pt\relax}%
      \fontsize{9.63}{12}\selectfont
      \setlength{\parindent}{0pt}%
      \if@sbcart@english
        \ifx\@sbc@abstract\@empty\else
          \@sbc@labelledblock{\abstractlabel}{\@sbc@abstract}\vspace{5pt}
        \fi
        \ifx\@sbc@resumo\@empty\else
          \@sbc@labelledblock{\resumolabel}{\@sbc@resumo}\vspace{5pt}
        \fi
        \ifx\@sbc@resumen\@empty\else
          \@sbc@labelledblock{\resumenlabel}{\@sbc@resumen}\vspace{5pt}
        \fi
        \ifx\@sbc@keywords\@empty\else
          \@sbc@labelledblock{\keywordslabel}{\@sbc@keywords}\vspace{2pt}
        \fi
        \ifx\@sbc@palavraschave\@empty\else
          \@sbc@labelledblock{\palavraschavelabel}{\@sbc@palavraschave}\vspace{2pt}
        \fi
        \ifx\@sbc@palabrasclave\@empty\else
          \@sbc@labelledblock{\palabrasclavelabel}{\@sbc@palabrasclave}
        \fi
      \else\if@sbcart@spanish
        \ifx\@sbc@resumen\@empty\else
          \@sbc@labelledblock{\resumenlabel}{\@sbc@resumen}\vspace{5pt}
        \fi
        \ifx\@sbc@abstract\@empty\else
          \@sbc@labelledblock{\abstractlabel}{\@sbc@abstract}\vspace{5pt}
        \fi
        \ifx\@sbc@resumo\@empty\else
          \@sbc@labelledblock{\resumolabel}{\@sbc@resumo}\vspace{5pt}
        \fi
        \ifx\@sbc@palabrasclave\@empty\else
          \@sbc@labelledblock{\palabrasclavelabel}{\@sbc@palabrasclave}\vspace{2pt}
        \fi
        \ifx\@sbc@keywords\@empty\else
          \@sbc@labelledblock{\keywordslabel}{\@sbc@keywords}\vspace{2pt}
        \fi
        \ifx\@sbc@palavraschave\@empty\else
          \@sbc@labelledblock{\palavraschavelabel}{\@sbc@palavraschave}
        \fi
      \else
        \ifx\@sbc@resumo\@empty\else
          \@sbc@labelledblock{\resumolabel}{\@sbc@resumo}\vspace{5pt}
        \fi
        \ifx\@sbc@abstract\@empty\else
          \@sbc@labelledblock{\abstractlabel}{\@sbc@abstract}\vspace{5pt}
        \fi
        \ifx\@sbc@resumen\@empty\else
          \@sbc@labelledblock{\resumenlabel}{\@sbc@resumen}\vspace{5pt}
        \fi
        \ifx\@sbc@palavraschave\@empty\else
          \@sbc@labelledblock{\palavraschavelabel}{\@sbc@palavraschave}\vspace{2pt}
        \fi
        \ifx\@sbc@keywords\@empty\else
          \@sbc@labelledblock{\keywordslabel}{\@sbc@keywords}\vspace{2pt}
        \fi
        \ifx\@sbc@palabrasclave\@empty\else
          \@sbc@labelledblock{\palabrasclavelabel}{\@sbc@palabrasclave}
        \fi
      \fi\fi
    \end{minipage}%
  \end{lrbox}%
  \par\noindent
  \begingroup
    \setlength{\fboxsep}{7pt}%
    \colorbox{sbc@boxbg}{%
      \makebox[\dimexpr\linewidth-2\fboxsep\relax][l]{%
        \textcolor{sbc@azul}{\rule[-\dp\@sbc@boxabstract]{2.5pt}{\dimexpr\ht\@sbc@boxabstract+\dp\@sbc@boxabstract\relax}}%
        \hspace{9pt}%
        \usebox{\@sbc@boxabstract}%
      }%
    }%
  \endgroup
  \par
}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% SEÇÕES E HIERARQUIA
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\renewcommand\section{\@startsection
  {section}{1}{0pt}%
  {-.75\baselineskip plus -.5\baselineskip minus -.2\baselineskip}%
  {.2\baselineskip plus .1\baselineskip minus .1\baselineskip}%
  {\normalfont\fontsize{11.5}{14}\selectfont\bfseries}%
}
\renewcommand\subsection{\@startsection
  {subsection}{2}{0pt}%
  {-.75\baselineskip plus -.5\baselineskip minus -.2\baselineskip}%
  {.2\baselineskip plus .1\baselineskip minus .1\baselineskip}%
  {\normalfont\normalsize\bfseries}%
}
\renewcommand\subsubsection{\@startsection
  {subsubsection}{3}{0pt}%
  {-.5\baselineskip plus -.2\baselineskip minus -.1\baselineskip}%
  {.15\baselineskip plus .1\baselineskip}%
  {\normalfont\normalsize\itshape}%
}
\renewcommand*{\@seccntformat}[1]{\csname the#1\endcsname\hspace{0.5em}}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% CABEÇALHOS E RODAPÉS
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\newcommand*{\@sbc@shorttitle}{}
\newcommand*{\shorttitle}[1]{\gdef\@sbc@shorttitle{#1}}
\newcommand*{\titulocurto}[1]{\shorttitle{#1}}
\newcommand*{\@sbc@shortauthor}{}
\newcommand*{\shortauthor}[1]{\gdef\@sbc@shortauthor{#1}}
\newcommand*{\autorcurto}[1]{\shortauthor{#1}}
\newcommand*{\@sbc@limpa}{\let\\\space \let\thanks\@gobble}
\newcommand*{\@sbc@numero}{\if@sbcart@numeropaginas\thepage\fi}

\newlength{\sbc@ruleAboveHead}
\newdimen\@sbc@regualen
\newcommand*{\@sbc@reguadocabecalho}{%
  \par\vspace{3.5pt}%
  \setlength{\@sbc@regualen}{\dimexpr(\textwidth - 6.5pt)/4\relax}%
  \noindent\mbox{%
    \textcolor{sbc@azul}{\rule{\@sbc@regualen}{1.2pt}}\hspace{2pt}%
    \textcolor{sbc@amarelo}{\rule{\@sbc@regualen}{1.2pt}}\hspace{2pt}%
    \textcolor{sbc@verde}{\rule{\@sbc@regualen}{1.2pt}}\hspace{2pt}%
    \textcolor{sbc@cinza}{\rule{\@sbc@regualen}{1.2pt}}%
  }\par
}

\def\ps@sbc{%
  \def\@oddhead{\footnotesize\itshape\@sbc@limpa
    \@sbc@shorttitle\hfill
    \if@sbcart@doubleblind
      \if@sbcart@english[Anonymous]\else\if@sbcart@spanish[An\string\'onimo]\else[An\^onimo]\fi\fi
    \else
      \@sbc@shortauthor
    \fi}%
  \let\@evenhead\@oddhead
  \def\@oddfoot{\hfil\footnotesize\@sbc@numero\hfil}%
  \let\@evenfoot\@oddfoot
  \let\@mkboth\@gobbletwo
}

\pagestyle{sbc}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% AUTORES E AFILIAÇÕES (EXPL3)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\RequirePackage{expl3}
\RequirePackage{xparse}

\ExplSyntaxOn

%% Retrocompatibilidade com TeX Live anteriores
\cs_if_exist:NF \prop_gput:Nne
  {
    \cs_if_exist:NTF \prop_gput:Nnx
      { \cs_new_eq:NN \prop_gput:Nne \prop_gput:Nnx }
      { \cs_generate_variant:Nn \prop_gput:Nnn { Nne } }
  }

\seq_new:N \g__sbc_authors_seq
\prop_new:N \g__sbc_inst_prop
\prop_new:N \g__sbc_instnum_prop
\seq_new:N \g__sbc_instorder_seq
\int_new:N \g__sbc_instcount_int

\tl_new:N \l__sbc_first_tl
\tl_new:N \l__sbc_middle_tl
\tl_new:N \l__sbc_last_tl
\tl_new:N \l__sbc_email_tl
\tl_new:N \l__sbc_orcid_tl
\tl_new:N \l__sbc_country_tl
\clist_new:N \l__sbc_instid_clist

\tl_new:N \l__sbc_pubname_tl
\tl_new:N \l__sbc_pubacron_tl
\tl_new:N \l__sbc_pubyear_tl
\tl_new:N \l__sbc_bibstyle_tl
\tl_new:N \l__sbc_idjems_tl
\tl_new:N \l__sbc_doi_tl
\tl_new:N \l__sbc_volume_tl
\tl_new:N \l__sbc_issue_tl
\tl_new:N \l__sbc_firstpage_tl
\tl_new:N \l__sbc_lastpage_tl
\tl_new:N \l__sbc_publisher_tl
\tl_new:N \l__sbc_city_tl

\tl_new:N \l__sbc_category_tl
\bool_new:N \l__sbc_authorcopyright_bool

\keys_define:nn { sbc / metadata }
  {
    doi                .tl_set:N = \l__sbc_doi_tl,
    pubtitle           .tl_set:N = \l__sbc_pubname_tl,
    publicationTitle   .tl_set:N = \l__sbc_pubname_tl,
    pubname            .tl_set:N = \l__sbc_pubname_tl,
    titulopublicacao   .tl_set:N = \l__sbc_pubname_tl,
    pubacronym         .tl_set:N = \l__sbc_pubacron_tl,
    publicationAcronym .tl_set:N = \l__sbc_pubacron_tl,
    pubacron           .tl_set:N = \l__sbc_pubacron_tl,
    siglapublicacao    .tl_set:N = \l__sbc_pubacron_tl,
    year               .tl_set:N = \l__sbc_pubyear_tl,
    publicationYear    .tl_set:N = \l__sbc_pubyear_tl,
    copyrightyear      .tl_set:N = \l__sbc_pubyear_tl,
    ano                .tl_set:N = \l__sbc_pubyear_tl,
    volume             .tl_set:N = \l__sbc_volume_tl,
    issue              .tl_set:N = \l__sbc_issue_tl,
    fasciculo          .tl_set:N = \l__sbc_issue_tl,
    numero             .tl_set:N = \l__sbc_issue_tl,
    firstpage          .tl_set:N = \l__sbc_firstpage_tl,
    primeirapagina     .tl_set:N = \l__sbc_firstpage_tl,
    lastpage           .tl_set:N = \l__sbc_lastpage_tl,
    ultimapagina       .tl_set:N = \l__sbc_lastpage_tl,
    publisher          .tl_set:N = \l__sbc_publisher_tl,
    editora            .tl_set:N = \l__sbc_publisher_tl,
    city               .tl_set:N = \l__sbc_city_tl,
    cidade             .tl_set:N = \l__sbc_city_tl,
    category           .tl_set:N = \l__sbc_category_tl,
    categoria          .tl_set:N = \l__sbc_category_tl,
    bibstyle           .tl_set:N = \l__sbc_bibstyle_tl,
    estilobib          .tl_set:N = \l__sbc_bibstyle_tl,
    estilobibliografia .tl_set:N = \l__sbc_bibstyle_tl,
    idjems             .tl_set:N = \l__sbc_idjems_tl,
    authorcopyright    .bool_set:N = \l__sbc_authorcopyright_bool,
    direitosautor      .bool_set:N = \l__sbc_authorcopyright_bool,
    direitosautorais   .bool_set:N = \l__sbc_authorcopyright_bool,
  }

\NewDocumentCommand \metadata { m }
  { \keys_set:nn { sbc / metadata } {#1} }
\@onlypreamble \metadata

\NewDocumentCommand \metadados { m }
  { \keys_set:nn { sbc / metadata } {#1} }
\@onlypreamble \metadados

\NewDocumentCommand \institution { m m }
  { \prop_gput:Nnn \g__sbc_inst_prop {#1} {#2} }
\@onlypreamble \institution

\NewDocumentCommand \instituicao { m m }
  { \prop_gput:Nnn \g__sbc_inst_prop {#1} {#2} }
\@onlypreamble \instituicao

\cs_new_protected:Npn \__sbc_inst_use:n #1
  {
    \prop_if_in:NnF \g__sbc_inst_prop {#1}
      { \prop_gput:Nnn \g__sbc_inst_prop {#1} {#1} }
    \prop_if_in:NnF \g__sbc_instnum_prop {#1}
      {
        \int_gincr:N \g__sbc_instcount_int
        \prop_gput:Nne \g__sbc_instnum_prop {#1} { \int_use:N \g__sbc_instcount_int }
        \seq_gput_right:Nn \g__sbc_instorder_seq {#1}
      }
  }

\keys_define:nn { sbc / author }
  {
    first          .tl_set:N = \l__sbc_first_tl,
    firstName      .tl_set:N = \l__sbc_first_tl,
    primeiro       .tl_set:N = \l__sbc_first_tl,
    primeiroNome   .tl_set:N = \l__sbc_first_tl,
    middle         .tl_set:N = \l__sbc_middle_tl,
    middleName     .tl_set:N = \l__sbc_middle_tl,
    meio           .tl_set:N = \l__sbc_middle_tl,
    nomeDoMeio     .tl_set:N = \l__sbc_middle_tl,
    last           .tl_set:N = \l__sbc_last_tl,
    lastName       .tl_set:N = \l__sbc_last_tl,
    ultimo         .tl_set:N = \l__sbc_last_tl,
    ultimoNome     .tl_set:N = \l__sbc_last_tl,
    sobrenome      .tl_set:N = \l__sbc_last_tl,
    email          .tl_set:N = \l__sbc_email_tl,
    orcid          .tl_set:N = \l__sbc_orcid_tl,
    country        .tl_set:N = \l__sbc_country_tl,
    pais           .tl_set:N = \l__sbc_country_tl,
    institution    .clist_set:N = \l__sbc_instid_clist,
    institutionID  .clist_set:N = \l__sbc_instid_clist,
    instituicao    .clist_set:N = \l__sbc_instid_clist,
    instituicaoID  .clist_set:N = \l__sbc_instid_clist,
    inst           .clist_set:N = \l__sbc_instid_clist,
  }

\RenewDocumentCommand \author { m }
  { \seq_gput_right:Nn \g__sbc_authors_seq {#1} }
\@onlypreamble \author

\NewDocumentCommand \autor { m }
  { \seq_gput_right:Nn \g__sbc_authors_seq {#1} }
\@onlypreamble \autor

\cs_new_protected:Npn \__sbc_author_read:n #1
  {
    \tl_clear:N \l__sbc_first_tl   \tl_clear:N \l__sbc_middle_tl
    \tl_clear:N \l__sbc_last_tl    \tl_clear:N \l__sbc_email_tl
    \tl_clear:N \l__sbc_orcid_tl
    \tl_clear:N \l__sbc_country_tl
    \clist_clear:N \l__sbc_instid_clist
    \keys_set:nn { sbc / author } {#1}
  }
\cs_generate_variant:Nn \__sbc_author_read:n { V }

\cs_new_protected:Npn \__sbc_author_name:
  {
    \l__sbc_first_tl
    \tl_if_empty:NF \l__sbc_middle_tl { ~ \l__sbc_middle_tl }
    \tl_if_empty:NF \l__sbc_last_tl   { ~ \l__sbc_last_tl }
  }

\cs_new_protected:Npn \__sbc_numerar_instituicoes:
  {
    \seq_map_inline:Nn \g__sbc_authors_seq
      {
        \__sbc_author_read:n {##1}
        \clist_map_inline:Nn \l__sbc_instid_clist { \__sbc_inst_use:n {####1} }
      }
  }

\cs_new:Npn \__sbc_instnome_item:n #1
  {
    \prop_if_in:NnTF \g__sbc_inst_prop {#1}
      { \prop_item:Nn \g__sbc_inst_prop {#1} , }
      { #1 , }
  }

%% Autores com um autor por linha (nome, instituicao respectiva, email e orcid)
\cs_new_protected:Npn \__sbc_autores_por_linha:
  {
    \seq_map_inline:Nn \g__sbc_authors_seq
      {
        \__sbc_author_read:n {##1}
        \par\noindent
        {\bfseries\fontsize{9.3}{12}\selectfont \__sbc_author_name:}~%
        \clist_if_empty:NF \l__sbc_instid_clist
          {%
            \seq_clear:N \l_tmpa_seq
            \clist_map_inline:Nn \l__sbc_instid_clist
              {
                \prop_if_in:NnTF \g__sbc_inst_prop {####1}
                  { \seq_put_right:Nn \l_tmpa_seq { \prop_item:Nn \g__sbc_inst_prop {####1} } }
                  { \seq_put_right:Nn \l_tmpa_seq { ####1 } }
              }
            \seq_if_empty:NF \l_tmpa_seq
              {%
                {\color{sbc@cinza}\textendash}~{\itshape\fontsize{8.8}{11.5}\selectfont \seq_use:Nn \l_tmpa_seq { ~/~ }}~%
              }%
          }%
        \tl_if_empty:NF \l__sbc_email_tl
          {%
            {\color{sbc@cinza}\textendash}~{\ttfamily\fontsize{8.2}{11}\selectfont \href{mailto:\l__sbc_email_tl}{\nolinkurl{\l__sbc_email_tl}}}~%
          }%
        \tl_if_empty:NF \l__sbc_orcid_tl
          {%
            {\color{sbc@cinza}\textendash}~{\normalfont\fontsize{8.2}{11}\selectfont \href{https://orcid.org/\l__sbc_orcid_tl}{[iD:~\l__sbc_orcid_tl]}}%
          }%
        \par\vspace{2.5pt}%
      }
  }

\cs_new_protected:Npn \__sbc_autores_linear:
  {
    \__sbc_autores_por_linha:
  }

%% Autores tradicionais (bloco e expoente)
\cs_new_protected:Npn \__sbc_autores_tradicional:
  {
    \int_zero:N \l_tmpa_int
    \int_set:Nn \l_tmpb_int { \seq_count:N \g__sbc_authors_seq }
    \seq_map_inline:Nn \g__sbc_authors_seq
      {
        \int_incr:N \l_tmpa_int
        \int_compare:nNnT \l_tmpa_int > 1
          {
            \int_compare:nNnTF \l_tmpa_int = \l_tmpb_int
              { \c_space_tl \sbc@econectivo \c_space_tl } { ,~ }
          }
        \__sbc_author_read:n {##1}
        \__sbc_author_name:
        \clist_set:Nx \l_tmpa_clist
          { \clist_map_function:NN \l__sbc_instid_clist \__sbc_instnum:n }
        \clist_if_empty:NF \l_tmpa_clist
          { \textsuperscript { \clist_use:Nn \l_tmpa_clist { , } } }
        \tl_if_empty:NF \l__sbc_orcid_tl
          {%
            ~%
            {\normalfont\fontsize{9.5}{12}\selectfont
              \href{https://orcid.org/\l__sbc_orcid_tl}{[iD:~\l__sbc_orcid_tl]}%
            }%
          }%
      }
  }
\cs_new:Npn \__sbc_instnum:n #1 { \prop_item:Nn \g__sbc_instnum_prop {#1} , }

\cs_new_protected:Npn \__sbc_instituicoes_bloco:
  {
    \int_zero:N \l_tmpa_int
    \seq_map_inline:Nn \g__sbc_instorder_seq
      {
        \int_incr:N \l_tmpa_int
        \int_compare:nNnT \l_tmpa_int > 1 { ,~ }
        \textsuperscript { \prop_item:Nn \g__sbc_instnum_prop {##1} }\,%
        \prop_item:Nn \g__sbc_inst_prop {##1}
      }
  }

\tl_new:N \g__sbc_emails_montados_tl
\cs_new_protected:Npn \__sbc_montar_emails:
  {
    \tl_gclear:N \g__sbc_emails_montados_tl
    \int_zero:N \l_tmpa_int
    \seq_map_inline:Nn \g__sbc_authors_seq
      {
        \__sbc_author_read:n {##1}
        \tl_if_empty:NF \l__sbc_email_tl
          {
            \int_incr:N \l_tmpa_int
            \int_compare:nNnT \l_tmpa_int > 1
              { \tl_gput_right:Nn \g__sbc_emails_montados_tl { ,~ } }
            \tl_gput_right:Nx \g__sbc_emails_montados_tl
              {
                \exp_not:N\href{mailto:\l__sbc_email_tl}
                  { \exp_not:N\nolinkurl{\l__sbc_email_tl} }
              }
          }
      }
  }

\cs_new_protected:Npn \__sbc_bloco_autores_completo:
  {
    \__sbc_autores_por_linha:
  }

\cs_new_protected:Npn \__sbc_autores_curtos:
  {
    \seq_if_empty:NF \g__sbc_authors_seq
      {
        \seq_get_left:NN \g__sbc_authors_seq \l_tmpa_tl
        \__sbc_author_read:V \l_tmpa_tl
        \l__sbc_last_tl
        \int_case:nnF { \seq_count:N \g__sbc_authors_seq }
          {
            { 1 } { }
            { 2 }
              {
                \seq_get_right:NN \g__sbc_authors_seq \l_tmpa_tl
                \__sbc_author_read:V \l_tmpa_tl
                \c_space_tl \sbc@econectivo \c_space_tl \l__sbc_last_tl
              }
          }
          { ~ et~al. }
        \tl_if_empty:NF \l__sbc_pubyear_tl { \c_space_tl \l__sbc_pubyear_tl }
      }
  }

\cs_new_protected:Npn \__sbc_linha_publicacao:
  {
    \tl_if_empty:NF \l__sbc_pubname_tl
      {
        \l__sbc_pubname_tl
        \tl_if_empty:NF \l__sbc_pubacron_tl { ~ ( \l__sbc_pubacron_tl ) }
        .
      }
  }

\cs_new_eq:NN \@sbc@autoreslinear      \__sbc_autores_linear:
\cs_new_eq:NN \@sbc@autorestradicional  \__sbc_autores_tradicional:
\cs_new_eq:NN \@sbc@instituicoesbloco   \__sbc_instituicoes_bloco:
\cs_new_eq:NN \@sbc@autorescurtos       \__sbc_autores_curtos:
\cs_new_eq:NN \@sbc@numerarinst         \__sbc_numerar_instituicoes:
\cs_new_eq:NN \@sbc@linhapublicacao     \__sbc_linha_publicacao:
\cs_new_eq:NN \@sbc@montaremails        \__sbc_montar_emails:
\cs_new_eq:NN \@sbc@autorescompleto     \__sbc_bloco_autores_completo:

\ExplSyntaxOff

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% BLOCO DE TÍTULO (\@maketitle)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\newcommand*{\@sbc@translatedtitle}{}
\newcommand*{\translatedtitle}[1]{\gdef\@sbc@translatedtitle{#1}}
\newcommand*{\titulotraduzido}[1]{\translatedtitle{#1}}
\newcommand*{\@sbc@extraaffil}{}
\newcommand{\extraAffiliationsLast}[1]{\gdef\@sbc@extraaffil{#1}}
\newcommand{\afiliacoesadicionais}[1]{\extraAffiliationsLast{#1}}
\newcommand{\afiliacoesExtrasFim}[1]{\extraAffiliationsLast{#1}}

\ExplSyntaxOn
\tl_new:N \l__sbc_mainlanguagetitle_tl
\tl_new:N \l__sbc_translatetitle_tl
\keys_define:nn { sbc / title }
  {
    mainlanguagetitle .tl_set:N = \l__sbc_mainlanguagetitle_tl,
    tituloprincipal   .tl_set:N = \l__sbc_mainlanguagetitle_tl,
    translatedtitle   .tl_set:N = \l__sbc_translatetitle_tl,
    titulotraduzido   .tl_set:N = \l__sbc_translatetitle_tl,
  }

\RenewDocumentCommand \title { m }
  {
    \tl_if_in:nnTF {#1} { mainlanguagetitle }
      {
        \keys_set:nn { sbc / title } {#1}
        \tl_gset_eq:NN \@title \l__sbc_mainlanguagetitle_tl
        \tl_if_empty:NF \l__sbc_translatetitle_tl
          { \tl_gset_eq:NN \@sbc@translatedtitle \l__sbc_translatetitle_tl }
      }
      {
        \tl_if_in:nnTF {#1} { tituloprincipal }
          {
            \keys_set:nn { sbc / title } {#1}
            \tl_gset_eq:NN \@title \l__sbc_mainlanguagetitle_tl
            \tl_if_empty:NF \l__sbc_translatetitle_tl
              { \tl_gset_eq:NN \@sbc@translatedtitle \l__sbc_translatetitle_tl }
          }
          {
            \gdef\@title{#1}
          }
      }
  }

\NewDocumentCommand \titulo { m }
  { \title{#1} }
\ExplSyntaxOff

\newlength{\sbc@afterTitle}      \setlength{\sbc@afterTitle}{6pt}
\newlength{\sbc@afterSubtitle}   \setlength{\sbc@afterSubtitle}{11.12pt}
\newlength{\sbc@afterAuthors}    \setlength{\sbc@afterAuthors}{7.48pt}
\newlength{\sbc@afterBlock}
\if@sbcart@twocolumn
  \setlength{\sbc@afterBlock}{5pt}
\else
  \setlength{\sbc@afterBlock}{10.1pt}
\fi

\newcommand{\@sbc@defaultsdocabecalho}{%
  \ifx\@sbc@shorttitle\@empty \global\let\@sbc@shorttitle\@title \fi
  \ifx\@sbc@shortauthor\@empty \global\let\@sbc@shortauthor\@sbc@autorescurtos \fi
  \setbox\z@\hbox{\footnotesize\itshape\@sbc@limpa \@sbc@shorttitle\quad\@sbc@shortauthor}%
  \ifdim\wd\z@>\textwidth
    \ClassWarning{SBCArt}{O cabecalho excede a largura da mancha. Use \string\shorttitle{} ou \string\shortauthor{}.}%
  \fi
}

\renewcommand{\@maketitle}{%
  \@sbc@defaultsdocabecalho
  \begingroup
    \sffamily
    \raggedright
    \setlength{\parindent}{0pt}%
    \vspace*{4.54pt}%
    {\bfseries\fontsize{16.61}{20}\selectfont \@title \par}
    \vspace{\sbc@afterTitle}
    \ifx\@sbc@translatedtitle\@empty\else
      {\bfseries\fontsize{12.58}{16}\selectfont
       \color{sbc@cinza}\@sbc@translatedtitle \par}
    \fi
    \vspace{\sbc@afterSubtitle}
    %% Composição de autores conforme opções
    \if@sbcart@doubleblind
      {\bfseries\fontsize{11.55}{14}\selectfont \@sbc@anontitle \par}
    \else
      \if@sbcart@authorsrunin
        \@sbc@autoreslinear
      \else
        \@sbc@autorescompleto
      \fi
      \ifx\@sbc@extraaffil\@empty\else
        \vspace{4pt}
        {\itshape\fontsize{8.5}{11}\selectfont \centering\@sbc@extraaffil \par}
      \fi
    \fi
    \vspace{\sbc@afterBlock}
    \normalfont
    \@sbc@abstractblock
    \@sbc@titlerule
  \endgroup
}

\date{}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% CABEÇALHO DA PRIMEIRA PÁGINA
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\if@sbcart@english
  \newcommand*{\@sbc@soltexto}{\textsf{\textbf{SBC OpenLib}} \raisebox{0.08em}{\scalebox{0.6}{\textbullet}} \textsf{Open Access}}
  \newcommand*{\@sbc@licencatexto}{Licensed under the Creative Commons
    Attribution 4.0 International (CC BY 4.0)}
\else\if@sbcart@spanish
  \newcommand*{\@sbc@soltexto}{\textsf{\textbf{SBC OpenLib}} \raisebox{0.08em}{\scalebox{0.6}{\textbullet}} \textsf{Acceso Abierto}}
  \newcommand*{\@sbc@licencatexto}{Licenciado bajo la Licencia Creative Commons
    Atribuci\string\'on 4.0 Internacional (CC BY 4.0)}
\else
  \newcommand*{\@sbc@soltexto}{\textsf{\textbf{SBC OpenLib}} \raisebox{0.08em}{\scalebox{0.6}{\textbullet}} \textsf{Acesso Aberto}}
  \newcommand*{\@sbc@licencatexto}{Licenciado sob a Creative Commons
    Atribui\c{c}\~ao 4.0 Internacional (CC BY 4.0)}
\fi\fi

\newcommand*{\@sbc@linhalicenca}{%
  \begingroup
    \hypersetup{urlcolor=sbc@cinza}%
    \href{https://creativecommons.org/licenses/by/4.0/}{\@sbc@licencatexto}%
  \endgroup
}

\newcommand*{\@sbc@primeirapagina}{%
  \footnotesize
  \begin{minipage}[b]{\textwidth}%
    \raggedright
    \noindent{\bfseries\@sbc@linhapublicacao}\hfill{\normalfont\fontsize{8}{10}\selectfont\@sbc@soltexto}\par\vspace{1.5pt}%
    \noindent{\fontsize{7.5}{9.5}\selectfont\color{sbc@cinza}\@sbc@linhalicenca}\par
    \@sbc@reguadocabecalho
  \end{minipage}%
}

\def\ps@plain{%
  \def\@oddhead{\@sbc@primeirapagina}%
  \let\@evenhead\@oddhead
  \def\@oddfoot{\hfil\footnotesize\@sbc@numero\hfil}%
  \let\@evenfoot\@oddfoot
  \let\@mkboth\@gobbletwo
}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% LISTAS E LEGENDAS
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\newcommand{\@sbc@listaapertada}{%
  \setlength{\topsep}{4pt plus 2pt minus 2pt}%
  \setlength{\partopsep}{0pt}%
  \setlength{\parsep}{0pt}%
  \setlength{\itemsep}{0pt}%
}
\def\@listi{\leftmargin\parindent \labelsep .3em
            \labelwidth\dimexpr\leftmargin-\labelsep\relax
            \@sbc@listaapertada}
\let\@listI\@listi
\@listi
\def\@listii{\leftmargin .85em \labelsep .3em
             \labelwidth\dimexpr\leftmargin-\labelsep\relax
             \@sbc@listaapertada}
\def\@listiii{\leftmargin .66em \labelsep .3em
              \labelwidth\dimexpr\leftmargin-\labelsep\relax
              \@sbc@listaapertada}

\renewcommand{\labelitemii}{\guillemotright}
\renewcommand{\labelitemiii}{\textperiodcentered}

\setlength{\abovecaptionskip}{10pt}
\setlength{\belowcaptionskip}{0pt}
\newlength{\sbc@captionmargin}
\setlength{\sbc@captionmargin}{1em}

\long\def\@makecaption#1#2{%
  \vskip\abovecaptionskip
  \sbox\@tempboxa{\small\sffamily\textbf{#1.}\enskip #2}%
  \ifdim \wd\@tempboxa >\hsize
    \begin{list}{}{%
      \setlength{\leftmargin}{\sbc@captionmargin}%
      \setlength{\rightmargin}{\sbc@captionmargin}%
      \setlength{\topsep}{0pt}%
      \setlength{\partopsep}{0pt}%
      \setlength{\parsep}{0pt}%
      \setlength{\itemsep}{0pt}%
    }%
      \item \small\sffamily\textbf{#1.}\enskip #2\par
    \end{list}%
  \else
    \global \@minipagefalse
    \hb@xt@\hsize{\hfil\box\@tempboxa\hfil}%
  \fi
  \vskip\belowcaptionskip
}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% METADADOS RICOS (JEMS3 E SBC OPENLIB)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\RequirePackage{hyperxmp}
\hypersetup{pdfmetalang = \@sbc@lang}

\ExplSyntaxOn

\cs_new_protected:Npn \__sbc_campo_por_autor:Nn #1#2
  { \__sbc_campo_por_autor:Nnn #1 { ; } {#2} }

\cs_new_protected:Npn \__sbc_campo_por_autor:Nnn #1#2#3
  {
    \tl_clear:N \l_tmpa_tl
    \int_zero:N \l_tmpa_int
    \seq_map_inline:Nn \g__sbc_authors_seq
      {
        \int_incr:N \l_tmpa_int
        \__sbc_author_read:n {##1}
        \int_compare:nNnT \l_tmpa_int > 1 { \tl_put_right:Nn \l_tmpa_tl {#2} }
        \tl_put_right:Nx \l_tmpa_tl { #3 }
      }
    \tl_set_eq:NN #1 \l_tmpa_tl
  }

\cs_new_protected:Npn \__sbc_afiliacoes:N #1
  {
    \tl_clear:N #1
    \int_zero:N \l_tmpa_int
    \seq_map_inline:Nn \g__sbc_authors_seq
      {
        \int_incr:N \l_tmpa_int
        \__sbc_author_read:n {##1}
        \int_compare:nNnT \l_tmpa_int > 1 { \tl_put_right:Nn #1 { ; } }
        \bool_set_true:N \l_tmpa_bool
        \clist_map_inline:Nn \l__sbc_instid_clist
          {
            \bool_if:NTF \l_tmpa_bool { \bool_set_false:N \l_tmpa_bool }
              { \tl_put_right:Nn #1 { , ~ } }
            \tl_put_right:Nx #1 { \prop_item:Nn \g__sbc_inst_prop {####1} }
          }
      }
  }

\tl_new:N \l__sbc_meta_autores_tl
\tl_new:N \l__sbc_meta_first_tl
\tl_new:N \l__sbc_meta_middle_tl
\tl_new:N \l__sbc_meta_last_tl
\tl_new:N \l__sbc_meta_afil_tl
\tl_new:N \l__sbc_meta_pais_tl
\tl_new:N \l__sbc_meta_email_tl
\tl_new:N \l__sbc_meta_orcid_tl
\tl_new:N \l__sbc_meta_fonte_tl

\cs_new_protected:Npn \__sbc_montar_fonte:
  {
    \tl_clear:N \l__sbc_meta_fonte_tl
    \tl_if_empty:NF \l__sbc_pubname_tl
      {
        \tl_put_right:NV \l__sbc_meta_fonte_tl \l__sbc_pubname_tl
        \tl_if_empty:NF \l__sbc_pubacron_tl
          {
            \tl_put_right:Nn \l__sbc_meta_fonte_tl { ~( }
            \tl_put_right:NV \l__sbc_meta_fonte_tl \l__sbc_pubacron_tl
            \tl_put_right:Nn \l__sbc_meta_fonte_tl { ) }
          }
        \tl_if_empty:NF \l__sbc_pubyear_tl
          { \tl_put_right:Nn \l__sbc_meta_fonte_tl { ,~ } }
      }
    \tl_put_right:NV \l__sbc_meta_fonte_tl \l__sbc_pubyear_tl
  }

\cs_new_protected:Npn \__sbc_metadados:
  {
    \__sbc_montar_fonte:

    \if@sbcart@doubleblind
      \tl_set:Nn \l__sbc_meta_autores_tl { Anonymous }
      \tl_clear:N \l__sbc_meta_first_tl
      \tl_clear:N \l__sbc_meta_middle_tl
      \tl_clear:N \l__sbc_meta_last_tl
      \tl_clear:N \l__sbc_meta_pais_tl
      \tl_clear:N \l__sbc_meta_email_tl
      \tl_clear:N \l__sbc_meta_orcid_tl
      \tl_clear:N \l__sbc_meta_afil_tl
    \else
      \__sbc_campo_por_autor:Nn \l__sbc_meta_first_tl  { \l__sbc_first_tl }
      \__sbc_campo_por_autor:Nn \l__sbc_meta_middle_tl { \l__sbc_middle_tl }
      \__sbc_campo_por_autor:Nn \l__sbc_meta_last_tl   { \l__sbc_last_tl }
      \__sbc_campo_por_autor:Nn \l__sbc_meta_pais_tl   { \l__sbc_country_tl }
      \__sbc_campo_por_autor:Nn \l__sbc_meta_email_tl  { \l__sbc_email_tl }
      \__sbc_campo_por_autor:Nn \l__sbc_meta_orcid_tl  { \l__sbc_orcid_tl }
      \__sbc_afiliacoes:N \l__sbc_meta_afil_tl

      \__sbc_campo_por_autor:Nnn \l__sbc_meta_autores_tl { , ~ }
        {
          \l__sbc_first_tl
          \tl_if_empty:NF \l__sbc_middle_tl { \c_space_tl \l__sbc_middle_tl }
          \c_space_tl \l__sbc_last_tl
        }
    \fi

    \tl_gset_eq:NN \@author \l__sbc_meta_autores_tl

    \hypersetup
      {
        pdfuapart     = 1,
        pdfsource     = { \l__sbc_meta_fonte_tl },
        pdftitle      = { \@title },
        pdfauthor     = { \l__sbc_meta_autores_tl },
        pdfsubject    = { \@sbc@resumo },
        pdfkeywords   = { \@sbc@palavraschave },
        pdflicenseurl = { https://creativecommons.org/licenses/by/4.0/ },
        pdfinfo =
          {
            templateVersion       = { 1.0 },
            language              = { \@sbc@shortlang },
            titleOrig             = { \@title },
            titleEn               = { \@sbc@translatedtitle },
            abstractOrig          = { \@sbc@resumo },
            abstractEn            = { \@sbc@abstract },
            keywordsOrig          = { \@sbc@palavraschave },
            keywordsEn            = { \@sbc@keywords },
            idjems                = { \l__sbc_idjems_tl },
            authorListFirstName   = { \l__sbc_meta_first_tl },
            authorListMiddleName  = { \l__sbc_meta_middle_tl },
            authorListLastName    = { \l__sbc_meta_last_tl },
            authorAffiliation     = { \l__sbc_meta_afil_tl },
            authorCountry         = { \l__sbc_meta_pais_tl },
            authorEmail           = { \l__sbc_meta_email_tl },
            orcid                 = { \l__sbc_meta_orcid_tl },
          },
      }
    \tl_if_empty:NF \@sbc@abstract
      { \XMPLangAlt {en} { pdfsubject = { \@sbc@abstract } } }
    \tl_if_empty:NF \@sbc@translatedtitle
      { \XMPLangAlt {en} { pdftitle = { \@sbc@translatedtitle } } }
  }

\cs_new_eq:NN \@sbc@montarmetadados \__sbc_metadados:
\ExplSyntaxOff

\AtBeginDocument{\@sbc@numerarinst\@sbc@montarmetadados\@sbc@montaremails}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% DECLARAÇÕES COMPLEMENTARES
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\newcommand*{\@sbc@decl@contrib}{}
\newcommand*{\@sbc@decl@acks}{}
\newcommand*{\@sbc@decl@funding}{}
\newcommand*{\@sbc@decl@data}{}
\newcommand*{\@sbc@decl@further}{}
\newcommand*{\@sbc@decl@authors}{}

\newcommand{\contributeinfo}[1]{\gdef\@sbc@decl@contrib{#1}}
\newcommand{\authorcontributions}[1]{\gdef\@sbc@decl@contrib{#1}}
\newcommand{\contribuicoes}[1]{\gdef\@sbc@decl@contrib{#1}}
\newcommand{\contribuciones}[1]{\gdef\@sbc@decl@contrib{#1}}

\newcommand{\acknowledgements}[1]{\gdef\@sbc@decl@acks{#1}}
\newcommand{\agradecimentos}[1]{\gdef\@sbc@decl@acks{#1}}
\newcommand{\agradecimientos}[1]{\gdef\@sbc@decl@acks{#1}}

\newcommand{\funding}[1]{\gdef\@sbc@decl@funding{#1}}
\newcommand{\financiamento}[1]{\gdef\@sbc@decl@funding{#1}}
\newcommand{\financiamiento}[1]{\gdef\@sbc@decl@funding{#1}}

\newcommand{\datainfo}[1]{\gdef\@sbc@decl@data{#1}}
\newcommand{\dataavailability}[1]{\gdef\@sbc@decl@data{#1}}
\newcommand{\disponibilidadedados}[1]{\gdef\@sbc@decl@data{#1}}
\newcommand{\dados}[1]{\gdef\@sbc@decl@data{#1}}
\newcommand{\datos}[1]{\gdef\@sbc@decl@data{#1}}

\newcommand{\furtherinfo}[1]{\gdef\@sbc@decl@further{#1}}
\newcommand{\informacoesadicionais}[1]{\gdef\@sbc@decl@further{#1}}
\newcommand{\informacionesadicionales}[1]{\gdef\@sbc@decl@further{#1}}

\newcommand{\aboutauthors}[1]{\gdef\@sbc@decl@authors{#1}}
\newcommand{\sobreosautores}[1]{\gdef\@sbc@decl@authors{#1}}
\newcommand{\sobrelosautores}[1]{\gdef\@sbc@decl@authors{#1}}

\@onlypreamble\contributeinfo      \@onlypreamble\authorcontributions
\@onlypreamble\contribuicoes       \@onlypreamble\contribuciones
\@onlypreamble\acknowledgements   \@onlypreamble\agradecimentos   \@onlypreamble\agradecimientos
\@onlypreamble\funding            \@onlypreamble\financiamento    \@onlypreamble\financiamiento
\@onlypreamble\datainfo           \@onlypreamble\dataavailability \@onlypreamble\disponibilidadedados \@onlypreamble\dados \@onlypreamble\datos
\@onlypreamble\furtherinfo        \@onlypreamble\informacoesadicionais \@onlypreamble\informacionesadicionales
\@onlypreamble\aboutauthors       \@onlypreamble\sobreosautores   \@onlypreamble\sobrelosautores

\if@sbcart@english
  \newcommand*{\declname}{Complementary declarations}
  \newcommand*{\contributename}{Author contributions}
  \newcommand*{\ackname}{Acknowledgements}
  \newcommand*{\fundingname}{Funding}
  \newcommand*{\dataname}{Availability of data and additional materials}
  \newcommand*{\furthername}{Other relevant information}
  \newcommand*{\authorinfoname}{About the authors}
\else\if@sbcart@spanish
  \newcommand*{\declname}{Declaraciones complementarias}
  \newcommand*{\contributename}{Contribuciones de los autores}
  \newcommand*{\ackname}{Agradecimientos}
  \newcommand*{\fundingname}{Financiamiento}
  \newcommand*{\dataname}{Disponibilidad de datos y materiales adicionales}
  \newcommand*{\furthername}{Otras informaciones relevantes}
  \newcommand*{\authorinfoname}{Sobre los autores}
\else
  \newcommand*{\declname}{Declara\c{c}\~oes complementares}
  \newcommand*{\contributename}{Contribui\c{c}\~oes dos autores}
  \newcommand*{\ackname}{Agradecimentos}
  \newcommand*{\fundingname}{Financiamento}
  \newcommand*{\dataname}{Disponibilidade de dados e materiais adicionais}
  \newcommand*{\furthername}{Outras informa\c{c}\~oes relevantes}
  \newcommand*{\authorinfoname}{Sobre os autores}
\fi\fi

\newcommand{\@sbc@declitem}[2]{%
  \ifx#2\@empty\else
    \subsection*{#1}%
    #2\par
  \fi
}

\newcommand{\@sbc@declaracoes}{%
  \def\@sbc@tem@decl{}%
  \ifx\@sbc@decl@contrib\@empty\else\def\@sbc@tem@decl{1}\fi
  \ifx\@sbc@decl@data\@empty\else\def\@sbc@tem@decl{1}\fi
  \ifx\@sbc@decl@further\@empty\else\def\@sbc@tem@decl{1}\fi
  \if@sbcart@doubleblind\else
    \ifx\@sbc@decl@acks\@empty\else\def\@sbc@tem@decl{1}\fi
    \ifx\@sbc@decl@funding\@empty\else\def\@sbc@tem@decl{1}\fi
    \ifx\@sbc@decl@authors\@empty\else\def\@sbc@tem@decl{1}\fi
  \fi
  \ifx\@sbc@tem@decl\@empty\else
    \begingroup
      \small
      \section*{\declname}
      \@sbc@declitem{\contributename}{\@sbc@decl@contrib}%
      \if@sbcart@doubleblind\else
        \@sbc@declitem{\ackname}{\@sbc@decl@acks}%
        \@sbc@declitem{\fundingname}{\@sbc@decl@funding}%
      \fi
      \@sbc@declitem{\dataname}{\@sbc@decl@data}%
      \@sbc@declitem{\furthername}{\@sbc@decl@further}%
      \if@sbcart@doubleblind\else
        \@sbc@declitem{\authorinfoname}{\@sbc@decl@authors}%
      \fi
    \endgroup
  \fi
}

\newif\if@sbc@declfeitas \@sbc@declfeitasfalse
\newcommand*{\@sbc@declaracoesumavez}{%
  \if@sbc@declfeitas\else \global\@sbc@declfeitastrue \@sbc@declaracoes \fi
}
\AtEndDocument{\@sbc@declaracoesumavez}

%% --- Aliases e Comandos de Apêndice e Anexo ---
\newcommand{\anexo}{%
  \appendix
  \def\appendixname{Anexo}%
}
\newcommand{\anexos}{\anexo}
\newcommand{\apendice}{%
  \appendix
  \def\appendixname{Ap\^endice}%
}
\newcommand{\apendices}{\apendice}
\newcommand{\appendixes}{\appendix}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% REFERÊNCIAS BIBLIOGRÁFICAS (BIBTEX E MARCADORES JEMS3)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\newcommand*{\@sbc@bibstyle@default}{sbc}

\ExplSyntaxOn
\AtBeginDocument
  {
    \tl_if_empty:NTF \l__sbc_bibstyle_tl
      { \bibliographystyle { \@sbc@bibstyle@default } }
      { \exp_args:NV \bibliographystyle \l__sbc_bibstyle_tl }
  }
\ExplSyntaxOff

\def\@biblabel#1{#1}
\def\@cite#1#2{(#1\if@tempswa , #2\fi)}

%% Marcadores invisíveis de referências para o JEMS3
\newcommand*{\@sbc@marcadorbibinit}{%
  \begingroup
    \vspace{2mm}%
    \textcolor{white}{{\fontsize{0.1pt}{5pt}\selectfont \#\#init\_bibliography\#\#}}%
    \vspace{-7mm}%
  \endgroup
}
\newcommand*{\@sbc@marcadorbibend}{%
  \begingroup
    \vspace{-5mm}%
    \textcolor{white}{{\fontsize{0.1pt}{5pt}\selectfont \#\#end\_bibliography\#\#}}%
  \endgroup
}

\AtBeginDocument{%
  \let\@sbc@thebibliography\thebibliography
  \renewcommand{\thebibliography}[1]{%
    \@sbc@declaracoesumavez
    \@sbc@marcadorbibinit
    \@sbc@thebibliography{#1}%
    \let\emph\textbf
    \footnotesize
  }%
  \let\@sbc@endthebibliography\endthebibliography
  \def\endthebibliography{\@sbc@endthebibliography\@sbc@marcadorbibend}%
}

\providecommand*{\sbcurl}[1]{%
  \textcolor{sbc@url}{$<$}\url{#1}\textcolor{sbc@url}{$>$}%
}

%% Macro de conveniência e compatibilidade com o manual original do SBCArt
\NewDocumentCommand{\SBCprintbibliography}{ O{bibliografia} }{%
  \bibliography{#1}%
}
\NewDocumentCommand{\SBCimprimirbibliografia}{ O{bibliografia} }{%
  \SBCprintbibliography[#1]%
}

%% Macro de citação com autor no texto
\providecommand{\citeonline}[1]{\cite{#1}}
\providecommand{\textcite}[1]{\citeonline{#1}}

\renewcommand\@openbib@code{%
  \setlength{\labelwidth}{5pt}%
  \setlength{\labelsep}{7pt}%
  \setlength{\leftmargin}{19.2pt}%
  \setlength{\itemsep}{0pt}%
  \setlength{\parsep}{0pt}%
}

\endinput
