#!/usr/bin/env python3
"""
Constrói o modelo .docx da SBC, espelhando meganovo/sbc.cls.

Escrito em XML direto, sem biblioteca: um .docx é um zip de XML, e o que
precisamos — seções contínuas, duas colunas, cabeçalho diferente na primeira
página, estilos próprios — é o que as bibliotecas de alto nível não expõem bem.

TODA a formatação vive em ESTILOS NOMEADOS, nunca em formatação direta. Três
razões: o autor consegue mudar a aparência de um elemento em um lugar só; o
Word passa a mostrar a estrutura no painel de navegação; e o estilo é a marca
de estrutura que a extração de metadados vai procurar. Um documento formatado
"na mão" parece igual e não tem nenhuma das três propriedades.

Unidades do Word:
  twips = 1/20 pt   (margens, espaçamentos, recuos)
  meio-ponto        (tamanhos de fonte: 17pt -> 34)
"""
import zipfile, os, re, shutil

PT = lambda p: str(int(round(p * 20)))          # pt -> twips
MM = lambda m: str(int(round(m * 56.6929134)))  # mm -> twips
HP = lambda p: str(int(round(p * 2)))           # pt -> meio-ponto

# --- geometria, do \geometry do sbc.cls ---
MARGEM_ESQ, MARGEM_DIR = MM(17.5), MM(17.5)
MARGEM_SUP, MARGEM_INF = MM(27), MM(24)
# No Word esta medida é a DISTÂNCIA DO TOPO DA PÁGINA até o cabeçalho, e não a
# altura dele como o headheight do LaTeX. Medido: com 28 o cabeçalho ficava a
# 28,9pt do topo, contra 40,5pt do LaTeX.
CABECALHO, RODAPE = PT(40), PT(18)
ENTRECOLUNAS = PT(18)                            # columnsep = 18pt

# --- tipografia ---
SERIF, SANS = "Times New Roman", "Arial"

# Os tamanhos abaixo foram conferidos um a um contra o PDF do template 2024,
# medindo o que sai no papel e não o valor nominal — o Libertinus do 2024 tem
# altura-x menor que a do txfonts, e 11pt lá rende a mesma altura de letra que
# 10,5pt aqui. O fator de conversão é 0,954.
#
# O txfonts carrega a família sem serifa ESCALADA em 0,95 (t1txss.fd:
# "<->s * [0.95]t1xss"). Ou seja, \fontsize{17} de sans no LaTeX rende 16,15pt
# reais. Arial e Helvetica são idênticas em métrica — testadas as duas, mesma
# largura —, então a diferença de 6% que aparecia no título era só essa escala.
# Sem escala: a classe LaTeX cancela a do txfonts com \renewcommand{\sfdefault}
# {phv}, justamente para os dois modelos pedirem o MESMO número. O Word só
# aceita múltiplos de 0,5pt, e era o arredondamento dessas frações que fazia a
# sans sair até 1,6% maior aqui.
SS = lambda p: str(int(round(p * 2)))

# Corpo de 10,5pt com entrelinha de 13,5pt, como o sbc.cls — que por sua vez
# segue o template 2024: altura-x de 4,56pt e entrelinha de 13,5pt. Com 10/12
# o texto saía visivelmente miúdo ao lado do 2024.
CORPO, ENTRELINHA, RECUO = HP(10.5), 13.5, 10.5

NS_M = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      + NS_M)


# ============================================================================
# Estilos
# ============================================================================

def rpr(fonte=None, tam=None, negrito=False, italico=False, cor=None,
        versalete=False, sobrescrito=False, sublinhado=False, largura=None, tracking=None):
    p = []
    if tracking:
        p.append(f'<w:spacing w:val="{tracking}"/>')
    if largura:
        p.append(f'<w:w w:val="{largura}"/>')
    if fonte: p.append(f'<w:rFonts w:ascii="{fonte}" w:hAnsi="{fonte}"/>')
    if negrito:     p.append('<w:b/>')
    if italico:     p.append('<w:i/>')
    if versalete:   p.append('<w:smallCaps/>')
    if sobrescrito: p.append('<w:vertAlign w:val="superscript"/>')
    if sublinhado:  p.append('<w:u w:val="single"/>')
    if tam: p.append(f'<w:sz w:val="{tam}"/><w:szCs w:val="{tam}"/>')
    if cor: p.append(f'<w:color w:val="{cor}"/>')
    return f'<w:rPr>{"".join(p)}</w:rPr>' if p else ''


def ppr(alinhamento=None, antes=None, depois=None, entrelinhas=None,
        recuo_primeira=None, borda_abaixo=False, borda_esquerda=False,
        cor_borda_esq="1051C1", cor_borda_abaixo="000000",
        fundo=None, nivel=None, respiro_borda=3,
        espaco_contextual=False, recuo_lateral=None, manter_junto=False,
        sem_hifen=False, recuo_pendurado=None):
    p = []
    if manter_junto:
        # A figura não pode se separar da legenda. No LaTeX isso é de graça,
        # porque os dois estão dentro do mesmo flutuante; no Word são dois
        # parágrafos independentes, e o primeiro deles precisa dizer que fica
        # com o seguinte.
        p.append('<w:keepNext/>')
    bdrs = []
    if borda_abaixo:
        # sz é em OITAVOS de ponto: 4 = 0,5pt, a mesma espessura do
        # \sbc@ruleWidth da classe LaTeX.
        bdrs.append(f'<w:bottom w:val="single" w:sz="4" '
                    f'w:space="{int(round(respiro_borda))}" w:color="{cor_borda_abaixo}"/>')
    if borda_esquerda:
        # sz="20" = 2.5pt (20/8 pt) em azul institucional ou cor do destaque
        bdrs.append(f'<w:left w:val="single" w:sz="20" '
                    f'w:space="8" w:color="{cor_borda_esq}"/>')
    if bdrs:
        p.append(f'<w:pBdr>{"".join(bdrs)}</w:pBdr>')
    if fundo:
        p.append(f'<w:shd w:val="clear" w:color="auto" w:fill="{fundo}"/>')
    if sem_hifen:
        # Título, autores e afiliações NÃO se hifenizam — ali a hifenização
        # produzia "portu-guês" e "Portugue-se", que o LaTeX evita por
        # composição.
        p.append('<w:suppressAutoHyphens/>')
    esp = []
    if antes  is not None: esp.append(f'w:before="{PT(antes)}"')
    if depois is not None: esp.append(f'w:after="{PT(depois)}"')
    if entrelinhas == "auto":
        # A entrelinha do documento é EXATA (12pt), o que dá a paridade com o
        # LaTeX no texto — mas corta a imagem nessa altura. Onde há figura, a
        # linha precisa crescer com o conteúdo.
        esp.append('w:line="240" w:lineRule="auto"')
    elif entrelinhas: esp.append(f'w:line="{PT(entrelinhas)}" w:lineRule="exact"')
    if esp: p.append(f'<w:spacing {" ".join(esp)}/>')
    if recuo_primeira is not None:
        p.append(f'<w:ind w:firstLine="{PT(recuo_primeira)}"/>')
    if recuo_lateral:
        p.append(f'<w:ind w:left="{PT(recuo_lateral)}" w:right="{PT(recuo_lateral)}"/>')
    if recuo_pendurado is not None:
        corpo_, pendura = recuo_pendurado
        p.append(f'<w:ind w:left="{PT(corpo_)}" w:hanging="{PT(pendura)}"/>')
    if espaco_contextual: p.append('<w:contextualSpacing/>')
    if alinhamento: p.append(f'<w:jc w:val="{alinhamento}"/>')
    if nivel is not None: p.append(f'<w:outlineLvl w:val="{nivel}"/>')
    return f'<w:pPr>{"".join(p)}</w:pPr>' if p else ''


def estilo_par(id_, nome, base="Normal", proximo=None, **kw):
    """Estilo de parágrafo. 'proximo' é o estilo que o Word assume quando o
    autor tecla Enter — é o que faz o modelo guiar a digitação em vez de
    obrigar a escolher o estilo a cada parágrafo."""
    r = rpr(**{k: v for k, v in kw.items()
               if k in ('fonte','tam','negrito','italico','cor','versalete','tracking')})
    p = ppr(**{k: v for k, v in kw.items()
               if k in ('alinhamento','antes','depois','entrelinhas',
                        'recuo_primeira','borda_abaixo','borda_esquerda',
                        'cor_borda_esq','cor_borda_abaixo','fundo','nivel',
                        'respiro_borda','espaco_contextual','recuo_lateral',
                        'manter_junto','sem_hifen','recuo_pendurado')})
    prox = f'<w:next w:val="{proximo}"/>' if proximo else ''
    return (f'<w:style w:type="paragraph" w:styleId="{id_}">'
            f'<w:name w:val="{nome}"/><w:basedOn w:val="{base}"/>{prox}'
            f'<w:qFormat/>{p}{r}</w:style>')


def estilo_char(id_, nome, **kw):
    return (f'<w:style w:type="character" w:styleId="{id_}">'
            f'<w:name w:val="{nome}"/><w:qFormat/>{rpr(**kw)}</w:style>')


ESTILOS_XML = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles {NS}>
  <w:docDefaults><w:rPrDefault>{rpr(SANS, CORPO)}</w:rPrDefault>
    <w:pPrDefault>{ppr("both", depois=0, entrelinhas=ENTRELINHA)}</w:pPrDefault>
  </w:docDefaults>

  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/><w:qFormat/></w:style>

  {estilo_par("SBCTitulo", "SBC Título do artigo", proximo="SBCTituloTraduzido",
              fonte=SANS, tam=SS(16.5), negrito=True,
              alinhamento="left", entrelinhas=20, depois=4, sem_hifen=True)}
  {estilo_par("SBCTituloTraduzido", "SBC Título traduzido", proximo="SBCAutores",
              fonte=SANS, tam=SS(12.5), negrito=True, cor="6E6E6E",
              alinhamento="left", entrelinhas=15, depois=14, sem_hifen=True)}
  {estilo_par("SBCAutores", "SBC Autores", proximo="SBCInstituicoes",
              fonte=SANS, tam=SS(11.5), negrito=True,
              alinhamento="center", entrelinhas=14, depois=6, sem_hifen=True)}
  {estilo_par("SBCInstituicoes", "SBC Instituições", proximo="SBCEmail",
              fonte=SANS, tam=SS(9.5), italico=True,
              alinhamento="center", entrelinhas=10, depois=4, sem_hifen=True)}
  {estilo_par("SBCEmail", "SBC E-mails", proximo="SBCResumo",
              fonte="Courier New", tam=HP(8.5),
              alinhamento="center", entrelinhas=10, depois=12, sem_hifen=True)}

  <!-- O bloco de resumo moderno com filete lateral institucional e fundo suave -->
  {estilo_par("SBCResumo", "SBC Resumo", proximo="SBCResumo",
              tam=HP(9.5), alinhamento="both", entrelinhas=12, depois=5, tracking=-1,
              borda_esquerda=True, cor_borda_esq="1051C1", fundo="F8FAFC",
              recuo_lateral=8, sem_hifen=True)}
  {estilo_par("SBCPalavrasChave", "SBC Palavras-chave", base="SBCResumo",
              proximo="SBCPalavrasChave", depois=0, espaco_contextual=True, antes=0,
              borda_esquerda=True, cor_borda_esq="1051C1", fundo="F8FAFC",
              recuo_lateral=8, sem_hifen=True)}
  {estilo_par("SBCRegua", "SBC Régua do bloco de título", proximo="SBCSecaoInicial",
              antes=5, depois=12, entrelinhas=1, borda_abaixo=True,
              cor_borda_abaixo="CBD5E1", respiro_borda=6)}

  <!-- Caixas de Destaque Semânticas (WCAG 2.2 AAA / Design Moderno) -->
  {estilo_par("SBCDestaque", "SBC Caixa de Destaque", proximo="SBCTexto",
              tam=HP(9.5), alinhamento="both", entrelinhas=12, antes=7, depois=7,
              borda_esquerda=True, cor_borda_esq="1051C1", fundo="F8FAFC",
              recuo_lateral=8)}
  {estilo_par("SBCDefinicao", "SBC Definição", proximo="SBCTexto",
              tam=HP(9.5), alinhamento="both", entrelinhas=12, antes=7, depois=7,
              borda_esquerda=True, cor_borda_esq="1051C1", fundo="F8FAFC",
              recuo_lateral=8)}
  {estilo_par("SBCObservacao", "SBC Observação", proximo="SBCTexto",
              tam=HP(9.5), alinhamento="both", entrelinhas=12, antes=7, depois=7,
              borda_esquerda=True, cor_borda_esq="475569", fundo="F8FAFC",
              recuo_lateral=8)}
  {estilo_par("SBCExemplo", "SBC Exemplo", proximo="SBCTexto",
              tam=HP(9.5), alinhamento="both", entrelinhas=12, antes=7, depois=7,
              borda_esquerda=True, cor_borda_esq="0D856C", fundo="F8FAFC",
              recuo_lateral=8)}
  {estilo_par("SBCAviso", "SBC Aviso", proximo="SBCTexto",
              tam=HP(9.5), alinhamento="both", entrelinhas=12, antes=7, depois=7,
              borda_esquerda=True, cor_borda_esq="D97706", fundo="F8FAFC",
              recuo_lateral=8)}
  {estilo_char("SBCRotuloDestaque", "SBC Rótulo de Destaque", negrito=True, cor="1051C1")}
  {estilo_char("SBCRotuloDefinicao", "SBC Rótulo de Definição", negrito=True, cor="1051C1")}
  {estilo_char("SBCRotuloObs", "SBC Rótulo de Observação", negrito=True, cor="475569")}
  {estilo_char("SBCRotuloExemplo", "SBC Rótulo de Exemplo", negrito=True, cor="0D856C")}
  {estilo_char("SBCRotuloAviso", "SBC Rótulo de Aviso", negrito=True, cor="D97706")}

  <!-- Corpo. Dois estilos porque o primeiro parágrafo depois de um título
       não leva recuo, que é a convenção tipográfica em português. -->
  {estilo_par("SBCTextoInicial", "SBC Texto (primeiro parágrafo)",
              proximo="SBCTexto", alinhamento="both", recuo_primeira=0,
              depois=0)}
  {estilo_par("SBCTexto", "SBC Texto", proximo="SBCTexto",
              alinhamento="both", recuo_primeira=RECUO)}

  <!-- Títulos de seção. Mantêm os nomes "heading N" para que o Word os
       reconheça no painel de navegação e no sumário.

       O espaço entre uma seção e o texto anterior vive no "antes" do título:
       é o único lugar onde ele vale para qualquer seção, tenha ela um
       parágrafo ou dez. A tentativa anterior — pôr o espaço no "depois" do
       texto — deixava sem respiro justamente as seções curtas, porque o
       parágrafo único usa o estilo "primeiro parágrafo".

       O preço é o primeiro título do documento, que cai no topo da coluna:
       ali o Word aplica o "antes" e o TeX descarta. Como é UM caso e não uma
       regra, ele tem estilo próprio, já aplicado no modelo. -->
  {estilo_par("Heading1", "heading 1", proximo="SBCTextoInicial", nivel=0,
              tam=HP(11.5), negrito=True, alinhamento="left",
              antes=9, depois=2.4, entrelinhas=14)}
  {estilo_par("Heading2", "heading 2", proximo="SBCTextoInicial", nivel=1,
              tam=HP(10.5), negrito=True, alinhamento="left",
              antes=9, depois=2.4, entrelinhas=12)}
  {estilo_par("Heading3", "heading 3", proximo="SBCTextoInicial", nivel=2,
              tam=HP(10.5), italico=True, alinhamento="left",
              antes=6, depois=1.8, entrelinhas=12)}

  <!-- Declarações do fim do artigo: corpo menor que o texto, porque são
       notas editoriais e não conteúdo do artigo. -->
  {estilo_par("SBCDeclTitulo", "SBC Declarações (título)",
              proximo="SBCDeclItem", tam=HP(12.5), negrito=True,
              alinhamento="left", antes=12, depois=4, entrelinhas=15)}
  {estilo_par("SBCDeclItem", "SBC Declarações (rótulo)",
              proximo="SBCDeclTexto", tam=HP(9.5), negrito=True,
              alinhamento="left", antes=6, depois=2, entrelinhas=12,
              manter_junto=True)}
  {estilo_par("SBCDeclTexto", "SBC Declarações (texto)",
              proximo="SBCDeclItem", tam=HP(9.5),
              alinhamento="both", antes=0, depois=0, entrelinhas=12)}

  {estilo_par("SBCSecaoInicial", "SBC Seção (topo de coluna)", base="Heading1",
              proximo="SBCTextoInicial", nivel=0, antes=0)}

  <!-- Listas. O espaço entre itens é zero, como no LaTeX: em coluna
       estreita, item separado por espaço parece parágrafo solto. O recuo de
       cada nível vem do numbering.xml, que é onde o Word guarda a marca. -->
  {estilo_par("SBCLista", "SBC Lista com marca", proximo="SBCLista",
              alinhamento="both", antes=4, depois=4, espaco_contextual=True)}
  {estilo_par("SBCListaNum", "SBC Lista numerada", proximo="SBCListaNum",
              alinhamento="both", antes=4, depois=4, espaco_contextual=True)}
  {estilo_par("SBCAlgoritmo", "SBC Algoritmo / Pseudocódigo", proximo="SBCAlgoritmo",
              fonte="Courier New", tam=HP(8.5), alinhamento="left",
              antes=1, depois=1, entrelinhas=10, espaco_contextual=True)}

  <!-- Legendas. O LaTeX centraliza a que cabe numa linha e compõe em bloco a
       que não cabe; o Word não sabe decidir isso sozinho, então são dois
       estilos e o autor escolhe. -->
  <!-- Legenda serifada, como no template 2024. -->
  {estilo_par("SBCLegenda", "SBC Legenda", proximo="SBCTextoInicial",
              fonte=SERIF, tam=HP(9.45), alinhamento="both",
              antes=10, depois=9, entrelinhas=10.5, recuo_lateral=10)}
  {estilo_par("SBCLegendaCentrada", "SBC Legenda (uma linha)",
              base="SBCLegenda", proximo="SBCTextoInicial",
              alinhamento="center")}
  <!-- A legenda da TABELA fica acima dela, então precisa do keepNext para
       não se separar do corpo na quebra de coluna. -->
  <!-- Sem respiro nas células: o LaTeX espaça as linhas da tabela em 13,5pt,
       igual ao template 2024, e 2pt em cima e embaixo levavam o .docx a
       17,5pt. -->
  {estilo_par("SBCTabelaCelula", "SBC Célula de tabela", proximo="SBCTabelaCelula",
              alinhamento="center", antes=0, depois=0, recuo_primeira=0)}
  {estilo_par("SBCLegendaTabela", "SBC Legenda (tabela)", base="SBCLegenda",
              proximo="SBCTextoInicial", manter_junto=True)}
  <!-- 9pt antes: é o \\intextsep da classe LaTeX. Sem ele a figura colava no
       parágrafo de cima e a legenda colava no de baixo, nas DUAS versões; o
       template 2024 abre 21,4pt acima do desenho e 13,4pt depois da legenda.
       O "depois" fica em 0 porque quem separa a figura da legenda é o "antes"
       de 10pt da SBCLegenda; o respiro de baixo é o "depois" dela. -->
  {estilo_par("SBCFigura", "SBC Figura", proximo="SBCLegendaCentrada",
              alinhamento="center", antes=9, depois=0, entrelinhas="auto",
              manter_junto=True)}

  <!-- 10pt acima e abaixo: é o abovedisplayskip/belowdisplayskip do LaTeX
       em corpo 10. Com 6, a fórmula ocupava 43pt contra os 53pt do LaTeX, e
       a diferença empurrava todo o resto da coluna. -->
  {estilo_par("SBCEquacao", "SBC Equação", proximo="SBCTextoInicial",
              alinhamento="left", antes=10, depois=10, entrelinhas="auto")}

  <!-- Cabeçalhos -->
  {estilo_par("SBCPublicacao", "SBC Identificação da publicação",
              proximo="SBCLicenca", tam=HP(8), alinhamento="left",
              entrelinhas=10, depois=1)}
  {estilo_par("SBCLicenca", "SBC Licença", base="SBCPublicacao",
              cor="6E6E6E", tam=HP(7.5), antes=1, depois=0,
              borda_abaixo=True, cor_borda_abaixo="1051C1", respiro_borda=4)}
  <!-- O deslocamento do cabeçalho (w:header) vale para TODAS as páginas, e
       foi fixado em 40pt para acomodar as três linhas da primeira. O
       cabeçalho corrente tem uma linha só e no LaTeX fica mais baixo, a
       61,2pt: os 20,3pt de "antes" recuperam essa diferença. -->
  {estilo_par("SBCCabecalho", "SBC Cabeçalho corrente", tam=HP(8),
              italico=True, alinhamento="left", entrelinhas=10,
              antes=20.3, depois=0)}

  <!-- Estilos de caractere: marcam trechos DENTRO do parágrafo. -->
  {estilo_char("SBCRotulo", "SBC Rótulo do resumo", negrito=True, versalete=True)}
  {estilo_char("SBCVersalete", "SBC Versalete", versalete=True)}
  {estilo_char("SBCExpoente", "SBC Expoente de afiliação", sobrescrito=True)}
  {estilo_char("SBCRotuloLegenda", "SBC Rótulo da legenda", negrito=True)}

  <!-- Notas de rodapé. O tamanho é 8,5pt contra os 8,53pt do \\footnotesize da
       classe LaTeX (a mesma conversão de 0,954 dos outros tamanhos), e a
       entrelinha exata de 10,5pt é a do \\footnotesize lá.
       O recuo pendurado de 4pt reproduz o \\parshape do \\@makefntext: o corpo
       da nota corre a 4pt da margem e o marcador fica pendurado à esquerda. -->
  {estilo_par("SBCNota", "SBC Nota de rodapé", proximo="SBCNota",
              fonte=SERIF, tam=HP(8.5), alinhamento="both",
              antes=0, depois=0, entrelinhas=10.5, recuo_pendurado=(4, 5))}
  {estilo_char("SBCRefNota", "SBC Marcador de nota", sobrescrito=True)}
  <!-- Cor de hiperlink com alto contraste (6.4:1) e sublinhado obrigatório (Acessibilidade) -->
  {estilo_char("SBCLink", "SBC Link", cor="1051C1", sublinhado=True)}
  {estilo_char("SBCAfilLinear", "SBC Afiliação Linear", tam=HP(9.5), negrito=False)}
  <!-- Destaque do título da obra dentro da referência. No LaTeX o estilo .bst
       marca isso com \\emph e a classe troca por \\textbf; aqui é este estilo. -->
  {estilo_char("SBCNegrito", "SBC Negrito", negrito=True)}
  <!-- Marcador invisível da bibliografia. O JEMS3 não lê as referências dos
       metadados: extrai o TEXTO do PDF e recorta o trecho entre
       ##init_bibliography## e ##end_bibliography##. Sem eles a planilha de
       referências sai vazia, sem erro nenhum. Branco e a 1pt para não aparecer
       na página, mas continuar na extração de texto — o mesmo recurso da
       classe LaTeX. -->
  {estilo_char("SBCMarcadorBib", "SBC Marcador da bibliografia",
               tam=HP(1), cor="FFFFFF")}
  <!-- Referências. A geometria é a do template 2024, medida no PDF dele: o
       número começa a 7,2pt da margem da coluna e o texto a 19,2pt, com o
       número pendurado à esquerda do bloco. No LaTeX isso é o \\@openbib@code
       da classe; aqui, um recuo pendurado de (19,2 ; 12). O corpo de 8,5pt é o
       mesmo da nota de rodapé, que é o \\footnotesize aplicado à lista lá. -->
  {estilo_par("SBCReferencia", "SBC Referência", proximo="SBCReferencia",
              fonte=SERIF, tam=HP(8.5), alinhamento="both",
              antes=0, depois=0, entrelinhas=10.5,
              recuo_pendurado=(19.2, 12))}
</w:styles>'''


# ---------------------------------------------------------------------------
# LÍNGUA
#
# Espelha a opção de classe do sbc.cls: \documentclass[english]{sbc}. Os
# rótulos abaixo são os MESMOS do bloco bilíngue de lá, e é preciso que sigam
# iguais — se um mudar num lado e não no outro, os dois modelos param de dizer
# a mesma coisa e nenhum verificador pega, porque cada um compara o seu par.
#
# Como no LaTeX, os rótulos "Resumo." e "Abstract." NÃO mudam com a língua:
# quem nomeia o bloco é o conteúdo dele. O que muda com a língua é a ORDEM.
ROTULOS = {
  "pt": dict(figura="Figura", tabela="Tabela",
             decl="Declarações complementares",
             ref="Referências",
             licenca="Licenciado sob a Creative Commons Attribution 4.0 "
                     "International (CC BY 4.0)",
             econectivo=" e "),
  "en": dict(figura="Figure", tabela="Table",
             decl="Complementary declarations",
             ref="References",
             licenca="Licensed under the Creative Commons Attribution 4.0 "
                     "International (CC BY 4.0)",
             econectivo=" and "),
  "es": dict(figura="Figura", tabela="Tabla",
             decl="Declaraciones complementarias",
             ref="Referencias",
             licenca="Licenciado bajo la Licencia Creative Commons Atribución 4.0 "
                     "Internacional (CC BY 4.0)",
             econectivo=" y "),
}
LANG = "pt"          # trocada por main(); vale para todo o módulo
def L(chave):
    return ROTULOS[LANG][chave]


def run(texto, estilo=None):
    """Sem formatação direta: o texto herda do estilo do parágrafo, e o que
    varia dentro dele vem de um estilo de caractere."""
    texto = texto.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    r = f'<w:rPr><w:rStyle w:val="{estilo}"/></w:rPr>' if estilo else ''
    return f'<w:r>{r}<w:t xml:space="preserve">{texto}</w:t></w:r>'


def ref_nota(n):
    """A CHAMADA da nota, no meio do texto. O marcador é sobrescrito por estilo
    de caractere, e não por formatação direta, como todo o resto do modelo."""
    return (f'<w:r><w:rPr><w:rStyle w:val="SBCRefNota"/></w:rPr>'
            f'<w:footnoteReference w:id="{n}"/></w:r>')


def runs_com_notas(txt):
    """Quebra o parágrafo nos marcadores [^n] e devolve a lista de runs, com a
    chamada da nota no lugar de cada marcador. O texto do exemplo é
    compartilhado com o modelo LaTeX (../conteudo.py), onde o mesmo ponto leva
    um \\footnote; o marcador é a forma neutra de dizer isso uma vez só."""
    partes = re.split(r'\[\^(\d+)\]', txt)
    saida = []
    for i, parte in enumerate(partes):
        if i % 2:                      # grupo capturado: o número da nota
            saida.append(ref_nota(int(parte)))
        elif parte:
            saida.append(run(parte))
    return saida


def par(estilo, runs, extra=""):
    return (f'<w:p><w:pPr><w:pStyle w:val="{estilo}"/>{extra}</w:pPr>'
            f'{"".join(runs) if isinstance(runs, list) else runs}</w:p>')


# ============================================================================
# Conteúdo do exemplo — o mesmo do exemplo.tex, para que a comparação seja
# entre layouts e não entre textos diferentes.
# ============================================================================

# O texto do exemplo vem de ../conteudo.py, compartilhado com o exemplo
# LaTeX: com conteúdos iguais, a diferença entre os dois PDFs é diferença de
# LAYOUT, e não de texto.
import sys, os
_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _dir)
sys.path.insert(0, os.path.join(_dir, ".."))
from conteudo import (TITULO, TITULO_EN, AUTORES, AUTORES_DETALHADOS, INSTITUICOES, RESUMO, NOTAS,
                      ABSTRACT, PCHAVE, KEYWORDS, SECOES, ENCHIMENTO,
                      ITENS_MARCA, ITENS_NUMERO, TEXTO_ANTES_NUMERADA,
                      TEXTO_APOS_FORMULA, TEXTO_ANTES_FORMULA, TEXTO_CITACOES, LEGENDA_FIG1, LEGENDA_FIG2,
                      LEGENDA_FIG3, LEGENDA_TAB1, TABELA, TEXTO_APOS_FIGURAS,
                      SHORTTITLE, SHORTTITLE_EN, SHORTAUTHOR, DECL_TITULO, DECLARACOES,
                      REF_TITULO, REFERENCIAS, ALGORITMO_BFS)


def bloco_de_titulo(colunas=1, blind=False):
    p = [par("SBCTitulo", [run(TITULO)]),
         par("SBCTituloTraduzido", [run(TITULO_EN)])]

    if blind:
        p.append(par("SBCAutores", [run("[Autores omitidos para avaliação double-blind]")]))
    else:
        # Autores horizontal com expoentes e ORCID textual
        runs = []
        for i, a in enumerate(AUTORES_DETALHADOS):
            if i:
                runs.append(run(L("econectivo") if i == len(AUTORES_DETALHADOS) - 1 else ", "))
            runs += [
                run(a["nome"]),
                run(a["marca"], "SBCExpoente"),
                run(" "),
                run(f"[iD: {a['orcid']}]", "SBCLink"),
            ]
        p.append(par("SBCAutores", runs))

        # Instituições seguidas
        runs = []
        for i, nome in enumerate(INSTITUICOES):
            if i:
                runs.append(run(", "))
            runs += [run(str(i + 1), "SBCExpoente"), run(f" {nome}")]
        p.append(par("SBCInstituicoes", runs))

        # E-mails seguidos
        runs = []
        for i, a in enumerate(AUTORES_DETALHADOS):
            if i:
                runs.append(run(", "))
            runs += [run(a["email"], "SBCLink")]
        p.append(par("SBCEmail", runs))

    # Em inglês o abstract vem antes do resumo; em espanhol vem Resumen
    if LANG == "en":
        blocos  = [("Abstract.", ABSTRACT)]
        chaves  = [("Keywords:", KEYWORDS)]
    elif LANG == "es":
        blocos  = [("Resumen.", RESUMO), ("Abstract.", ABSTRACT)]
        chaves  = [("Palabras clave:", PCHAVE), ("Keywords:", KEYWORDS)]
    else:
        blocos  = [("Resumo.", RESUMO), ("Abstract.", ABSTRACT)]
        chaves  = [("Palavras-chave:", PCHAVE), ("Keywords:", KEYWORDS)]
    for rotulo, texto in blocos:
        p.append(par("SBCResumo", [run(rotulo, "SBCRotulo"), run("  " + texto)]))
    for rotulo, texto in chaves:
        p.append(par("SBCPalavrasChave",
                     [run(rotulo, "SBCRotulo"), run("  " + texto)]))
    p.append(par("SBCRegua", []))
    return "".join(p)


def corpo(colunas=1, blind=False):
    """Percorre as seções de conteudo.py. O que é específico do corpo —
    fórmula, listas, figuras e tabela — entra no ponto em que a seção
    correspondente aparece, do mesmo modo que no exemplo LaTeX."""
    p = []
    def titulo(txt, nivel):
        p.append(par("SBCSecaoInicial" if not p else f"Heading{nivel}",
                     [run(txt)]))
    def texto(txt, primeiro=False):
        p.append(par("SBCTextoInicial" if primeiro else "SBCTexto",
                     runs_com_notas(txt)))

    for titulo_secao, nivel, paragrafos in SECOES:
        titulo(titulo_secao, nivel)
        for i, txt in enumerate(paragrafos):
            texto(ENCHIMENTO if txt == "ENCHIMENTO" else txt, primeiro=(i == 0))

        if titulo_secao.startswith("5 "):          # estrutura do texto
            for txt, niv in ITENS_MARCA:
                p.append(item(txt, "SBCLista", 1, niv))
            texto(TEXTO_ANTES_NUMERADA, primeiro=True)
            for txt in ITENS_NUMERO:
                p.append(item(txt, "SBCListaNum", 2))
            callout_title = ("Key Takeaway: Editorial Design and Accessibility. " if LANG == "en"
                             else "Destacado: Diseño Editorial y Accesibilidad. " if LANG == "es"
                             else "Destaque: Inovação Editorial e Acessibilidade. ")
            callout_text = ("The SBCArt template combines modern editorial design with strict WCAG 2.2 AAA and PDF/UA-1 compliance. Semantic callout boxes and the institutional abstract frame enhance the reading experience without affecting compilation speed." if LANG == "en"
                            else "El modelo SBCArt combina elegancia visual con estricto cumplimiento de WCAG 2.2 AAA y PDF/UA-1. Cajas de destacado semánticas y el resumen institucional enriquecen la lectura sin afectar la compilación." if LANG == "es"
                            else "O modelo SBCArt combina modernidade editorial com conformidade rigorosa aos padrões WCAG 2.2 AAA e PDF/UA-1. Elementos como caixas de destaque semânticas e resumo com filete lateral institucional enriquecem a experiência de leitura em telas e impressões sem onerar a compilação.")
            p.append(par("SBCDestaque", [
                run(callout_title, "SBCRotuloDestaque"),
                run(callout_text)
            ]))
            aviso_title = ("Warning: Evaluation Notice. " if LANG == "en"
                           else "Aviso: Evaluación Anónima. " if LANG == "es"
                           else "Aviso: Avaliação e Ética. ")
            aviso_text = ("When preparing papers under the doubleblind option, authors must omit their names, direct affiliations, acknowledgments to identified grants, and self-identifying first-person citations." if LANG == "en"
                          else "En envíos bajo la modalidad doubleblind, omita los nombres de los autores, instituciones, agradecimientos específicos y citas en primera persona para preservar el anonimato." if LANG == "es"
                          else "Em submissões na modalidade doubleblind, certifique-se de omitir nomes de autores, agradecimentos a agências de fomento nominais e referências diretas em primeira pessoa, preservando o sigilo da revisão pelos pares.")
            p.append(par("SBCAviso", [
                run(aviso_title, "SBCRotuloAviso"),
                run(aviso_text)
            ]))
            texto("Algoritmos e pseudocódigo utilizam numeração de linhas explícita e palavras-chave estruturadas para navegação assistiva e leitura sequencial por leitores de tela:")
            for l_alg in ALGORITMO_BFS:
                is_bold = "Algoritmo" in l_alg or "Entrada:" in l_alg or "Saída:" in l_alg
                p.append(par("SBCAlgoritmo", [run(l_alg, "SBCNegrito" if is_bold else None)]))
        if titulo_secao.startswith("7 "):          # citações e referências
            texto(TEXTO_CITACOES, primeiro=True)
        if titulo_secao.startswith("9 "):          # metadados: a fórmula
            texto(TEXTO_ANTES_FORMULA, primeiro=True)
            p.append(formula())
            texto(TEXTO_APOS_FORMULA, primeiro=True)
        if titulo_secao.startswith("6 "):          # figuras e tabelas
            p.append(tabela())
            p.append(figura(colunas))
            p.append(figura2(colunas))
            p.append(figura_larga(colunas))
            texto(TEXTO_APOS_FIGURAS, primeiro=True)

    p.append(par("SBCDeclTitulo", [run(L("decl"))]))
    for rotulos, texto_decl in DECLARACOES:
        if blind and any(k in rotulos[0].lower() for k in ("agradec", "financ", "conflit")):
            continue
        p.append(par("SBCDeclItem", [run(rotulos[1 if LANG == "en" else 0])]))
        p.append(par("SBCDeclTexto", [run(texto_decl)]))

    p.append(par("SBCDeclTitulo", [run(L("ref"))]))
    p.append(par("SBCReferencia",
                 [run("##init_bibliography##", "SBCMarcadorBib")]))
    for i, ref in enumerate(REFERENCIAS, 1):
        runs = [f'<w:r><w:t>{i}</w:t><w:tab/></w:r>']
        for j, parte in enumerate(re.split(r"\*\*(.+?)\*\*", ref)):
            if not parte: continue
            if j % 2:
                runs.append(run(parte, "SBCNegrito"))
                continue
            for p2 in re.split(r"(<[^>]+>)", parte):
                if p2:
                    runs.append(run(p2, "SBCLink" if p2.startswith("<") else None))
        p.append(par("SBCReferencia", runs))
    p.append(par("SBCReferencia",
                 [run("##end_bibliography##", "SBCMarcadorBib")]))
    return "".join(p)


def item(texto, estilo, numid, nivel=0):
    """Item de lista. O w:numPr liga o parágrafo à lista definida no
    numbering.xml — sem ele o Word mostra o estilo sem marca nenhuma."""
    npr = f'<w:numPr><w:ilvl w:val="{nivel}"/><w:numId w:val="{numid}"/></w:numPr>'
    return par(estilo, [run(texto)], extra=npr)


# As figuras têm UMA fonte só: os arquivos de meganovo/figuras/, os mesmos que
# o exemplo LaTeX usa. Os derivados que o Word precisa são gerados daqui, por
# derivar_figuras(), e não mantidos à mão — antes os PNG eram cópias manuais e
# nada garantia que acompanhassem a figura-mestra.
#
# Cada figura vetorial (PDF) rende DOIS arquivos:
#   .svg  o vetor, que é o que o Word 2016+ usa e o que chega ao PDF final;
#   .png  o fallback obrigatório do formato, para quem não entende SVG.
def get_figuras_dir():
    for c in ["docx/figuras", "latex/figuras", "../docx/figuras", "../latex/figuras", "figuras", "../figuras"]:
        if os.path.exists(c):
            return c
    return "docx/figuras"

FIGURAS_MESTRAS = get_figuras_dir()

# (nome, é vetorial)
IMAGENS = [("page-layout", True), ("xkcd_552_correlation", False),
           ("graph-functions", True)]


def derivar_figuras():
    """Gera .svg e .png a partir dos PDFs-mestres, quando faltam ou estão
    velhos. Usa pdftocairo se disponível. Se já existirem os derivados,
    reutiliza-os."""
    import subprocess
    os.makedirs(FIGURAS_MESTRAS, exist_ok=True)
    for nome, vetorial in IMAGENS:
        mestra_pdf = f"{FIGURAS_MESTRAS}/{nome}.pdf"
        mestra_png = f"{FIGURAS_MESTRAS}/{nome}.png"
        if not vetorial:
            destino = f"{FIGURAS_MESTRAS}/{nome}.png"
            if os.path.exists(destino):
                continue
            if os.path.exists(mestra_png) and mestra_png != destino and _velho(destino, mestra_png):
                shutil.copyfile(mestra_png, destino)
                print(f"  figura: {nome}.png copiada")
            continue
        for ext, cmd in (("svg", ["pdftocairo", "-svg"]),
                         ("png", ["pdftocairo", "-png", "-r", "300",
                                  "-singlefile"])):
            destino = f"{FIGURAS_MESTRAS}/{nome}.{ext}"
            if os.path.exists(destino):
                # Se o destino já existe e pdftocairo não está instalado, reutiliza
                if not shutil.which("pdftocairo"):
                    continue
                if not _velho(destino, mestra_pdf):
                    continue
            alvo = destino[:-4] if ext == "png" else destino  # -singlefile põe a extensão
            if not shutil.which("pdftocairo"):
                if os.path.exists(destino):
                    continue
                raise FileNotFoundError(f"pdftocairo é necessário para gerar {destino} a partir de {mestra_pdf}")
            subprocess.run(cmd + [mestra_pdf, alvo], check=True,
                           capture_output=True)
            if ext == "png":
                _encolher_png(destino)
            print(f"  figura: {nome}.{ext} gerada de {nome}.pdf"
                  f" ({os.path.getsize(destino) // 1024} KB)")


def _encolher_png(caminho):
    """O PNG é só o FALLBACK — quem o vê é um Word que não entende SVG —, mas
    ele viaja dentro do .docx que o autor baixa, então não pode ser desperdício.

    O pdftocairo entrega RGB sem otimizar. Estas figuras são desenho de linha e
    gráfico: em paleta ficam bem menores, sem perder um pixel de resolução — o
    que se perde são tons de antialiasing que a paleta de 256 cobre de sobra.
    Medido: page-layout 56,9 -> 28,2 KB; graph-functions 86,0 -> 30,5 KB.

    Vale porque as figuras vetoriais deste template são desenhos. Se um dia
    entrar uma FOTO como figura vetorial, isto precisa ser revisto: 256 cores
    degradariam visivelmente."""
    from PIL import Image
    im = Image.open(caminho).convert("RGB")
    im.quantize(colors=256, method=Image.MEDIANCUT).save(caminho, optimize=True)


def _velho(destino, origem):
    """destino precisa ser refeito?"""
    return (not os.path.exists(destino)
            or os.path.getmtime(destino) < os.path.getmtime(origem))


def imagem(nome, largura_pt, indice, alt_text=""):
    """Imagem embutida com suporte a texto alternativo (descr) para leitores de tela."""
    from PIL import Image
    im = Image.open(f"{FIGURAS_MESTRAS}/{nome}.png")
    vetorial = dict(IMAGENS)[nome]
    EMU = 12700  # por ponto
    larg = int(largura_pt * EMU)
    alt = int(largura_pt * im.size[1] / im.size[0] * EMU)
    rid = f"rIdImg{indice}"
    ext_svg = ('<a:extLst><a:ext uri="{96DAC541-7B7A-43D3-8B79-37D633B846F1}">'
               '<asvg:svgBlip xmlns:asvg="http://schemas.microsoft.com/office/'
               f'drawing/2016/SVG/main" r:embed="rIdSvg{indice}"/>'
               '</a:ext></a:extLst>') if vetorial else ''
    alt_attr = f' descr="{alt_text}" title="{nome}"' if alt_text else ''
    return (f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0" '
            f'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">'
            f'<wp:extent cx="{larg}" cy="{alt}"/><wp:docPr id="{indice}" name="{nome}"{alt_attr}/>'
            f'<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:nvPicPr><pic:cNvPr id="{indice}" name="{nome}"{alt_attr}/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" r:embed="{rid}">{ext_svg}</a:blip>'
            f'<a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{larg}" cy="{alt}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
            f'</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')


# Larguras, em pontos.
COLUNA_PT = (210 - 2*17.5) / 25.4 * 72 / 2 - 9   # 239pt
MANCHA_PT = (210 - 2*17.5) / 25.4 * 72           # 496pt
NATURAL_GRAPH = 381                              # tamanho do graph-functions.pdf


def figura(colunas=1):
    larg = COLUNA_PT if colunas == 2 else 360
    return (par("SBCFigura", [imagem("page-layout", larg, 1, alt_text="Diagrama com dimensões do leiaute da página em tamanho A4, com margens e áreas de cabeçalho e rodapé.")])
            + par("SBCLegenda",
                  [run(f'{L("figura")} 1.', "SBCRotuloLegenda"),
                   run(" " + LEGENDA_FIG1)]))


def figura2(colunas=1):
    larg = COLUNA_PT if colunas == 2 else 360
    return (par("SBCFigura", [imagem("xkcd_552_correlation", larg, 2, alt_text="Tirinha cômica ilustrando a diferença conceitual entre correlação estatística e relação de causalidade.")])
            + par("SBCLegendaCentrada",
                  [run(f'{L("figura")} 2.', "SBCRotuloLegenda"),
                   run(" " + LEGENDA_FIG2)]))


def figura_larga(colunas=1):
    alt_desc = "Gráfico comparativo de funções matemáticas e ordens de complexidade de algoritmos, com linhas e marcadores distintos para cada série."
    if colunas == 1:
        return (par("SBCFigura", [imagem("graph-functions", NATURAL_GRAPH, 3, alt_text=alt_desc)])
                + par("SBCLegendaCentrada",
                      [run(f'{L("figura")} 3.', "SBCRotuloLegenda"),
                       run(" " + LEGENDA_FIG3)]))
    else:
        refs = ('<w:headerReference w:type="first" r:id="rId10"/>'
                '<w:headerReference w:type="default" r:id="rId11"/>')
        quebra = (f'<w:p><w:pPr><w:sectPr>{secao(2, refs)}</w:sectPr>'
                  f'<w:spacing w:line="20" w:lineRule="exact"/></w:pPr></w:p>')
        volta = (f'<w:p><w:pPr><w:sectPr>{secao(1, refs)}</w:sectPr>'
                 f'<w:spacing w:line="20" w:lineRule="exact"/></w:pPr></w:p>')
        return (quebra
                + par("SBCFigura", [imagem("graph-functions", NATURAL_GRAPH, 3, alt_text=alt_desc)])
                + par("SBCLegendaCentrada",
                      [run(f'{L("figura")} 3.', "SBCRotuloLegenda"),
                       run(" " + LEGENDA_FIG3)])
                + volta)


def tabela():
    """Tabela no estilo booktabs com cabeçalho semântico (<w:tblHeader/>)."""
    GROSSA, FINA = 8, 4

    def linha(cs, topo=None, base=None, prende=True, cabecalho=False):
        tc = []
        for c in cs:
            b = []
            if topo: b.append(f'<w:top w:val="single" w:sz="{topo}" w:color="000000"/>')
            if base: b.append(f'<w:bottom w:val="single" w:sz="{base}" w:color="000000"/>')
            celula = par("SBCTabelaCelula", [run(c)],
                         extra='<w:keepNext/>' if prende else '')
            tc.append(f'<w:tc><w:tcPr><w:tcW w:w="0" w:type="auto"/>'
                      + (f'<w:tcBorders>{"".join(b)}</w:tcBorders>' if b else '')
                      + f'</w:tcPr>{celula}</w:tc>')
        tr_extra = '<w:tblHeader/>' if cabecalho else ''
        return f'<w:tr><w:trPr><w:cantSplit/>{tr_extra}</w:trPr>{"".join(tc)}</w:tr>'

    corpo = (linha(TABELA[0], topo=GROSSA, base=FINA, cabecalho=True)
             + "".join(linha(l, base=(GROSSA if i == len(TABELA)-2 else None),
                             prende=(i < len(TABELA)-2))
                       for i, l in enumerate(TABELA[1:])))
    espaco = ('<w:p><w:pPr><w:spacing w:before="0" w:after="0" '
              f'w:line="{PT(12.5)}" w:lineRule="exact"/></w:pPr></w:p>')
    return (espaco + f'<w:tbl><w:tblPr><w:tblW w:w="0" w:type="auto"/>'
            f'<w:tblLayout w:type="autofit"/>'
            f'<w:tblCellMar><w:top w:w="{PT(3)}" w:type="dxa"/>'
            f'<w:bottom w:w="{PT(3)}" w:type="dxa"/>'
            f'<w:left w:w="{PT(7)}" w:type="dxa"/>'
            f'<w:right w:w="{PT(7)}" w:type="dxa"/></w:tblCellMar>'
            f'<w:jc w:val="center"/></w:tblPr>{corpo}</w:tbl>'
            + par("SBCLegenda",
                  [run(f'{L("tabela")} 1.', "SBCRotuloLegenda"),
                   run(" " + LEGENDA_TAB1)]))


# ---------------------------------------------------------------------------
# Fórmulas
#
# No Word a fórmula é OMML, o formato matemático nativo — e não uma imagem.
# Isso importa por dois motivos: o autor continua podendo EDITAR a fórmula, e
# o texto dela sai na extração do PDF, o que uma imagem não daria.
#
# A tipografia matemática não tem como bater com a do LaTeX: o Word compõe
# com Cambria Math e o modelo LaTeX usa as fontes matemáticas do txfonts.
# ---------------------------------------------------------------------------

def mr(texto, italico=True):
    """Trecho de fórmula. Em matemática, variável vai em itálico e número e
    operador em redondo — o Word não decide isso sozinho como o TeX."""
    est = '' if italico else '<m:rPr><m:sty m:val="p"/></m:rPr>'
    texto = texto.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return f'<m:r>{est}<m:t xml:space="preserve">{texto}</m:t></m:r>'

def msup(base, exp):
    return (f'<m:sSup><m:e>{base}</m:e><m:sup>{exp}</m:sup></m:sSup>')

def mfrac(num, den):
    return f'<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>'

def mrad(x):
    return (f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr>'
            f'<m:deg/><m:e>{x}</m:e></m:rad>')

def formula():
    """A mesma equação do exemplo LaTeX, numerada à direita.

    A numeração sai de uma tabulação, não de um contador: o Word numera
    equações com campos SEQ, que dependem do autor inseri-los. Para um
    exemplo, a tabulação mostra o layout sem prometer automação que o modelo
    não entrega."""
    eq = ('<m:oMath>'
          + mr('\u0394') + mr(' = ', False)
          + msup(mr('b'), mr('2', False))
          + mr(' \u2212 ', False) + mr('4ac') + mr(', ', False)
          + mr('\u2003', False)
          + mr('x') + mr(' = ', False)
          + mfrac(mr('\u2212', False) + mr('b') + mr(' \u00b1 ', False)
                  + mrad(mr('\u0394')),
                  mr('2', False) + mr('a'))
          + mr(', ', False) + mr('\u2003', False)
          + mr('\u2200', False) + mr('x') + mr(' \u2208 ', False)
          + mr('\u211d', False)
          + '</m:oMath>')
    largura = int((int(MM(210)) - int(MARGEM_ESQ) - int(MARGEM_DIR)
                   - int(ENTRECOLUNAS)) / 2)
    tabs = (f'<w:tabs><w:tab w:val="center" w:pos="{int(largura/2)}"/>'
            f'<w:tab w:val="right" w:pos="{largura}"/></w:tabs>')
    return (f'<w:p><w:pPr><w:pStyle w:val="SBCEquacao"/>{tabs}</w:pPr>'
            f'<w:r><w:tab/></w:r>{eq}<w:r><w:tab/></w:r>{run("(1)")}</w:p>')


def cabecalho_primeira():
    sol_badge = ("SBC OpenLib • Open Access" if LANG == "en"
                 else "SBC OpenLib • Acceso Abierto" if LANG == "es"
                 else "SBC OpenLib • Acesso Aberto")
    largura = int(MM(210)) - int(MARGEM_ESQ) - int(MARGEM_DIR)
    tab = f'<w:tabs><w:tab w:val="right" w:pos="{largura}"/></w:tabs>'
    pub_runs = [run("Simpósio Brasileiro de Computação (SBC 2026).", "SBCNegrito"),
                '<w:r><w:tab/></w:r>',
                run(sol_badge)]
    return (par("SBCPublicacao", pub_runs, extra=tab)
            + par("SBCLicenca", [run(L("licenca"))]))


def cabecalho_demais():
    """A tabulação à direita, na largura da mancha, faz o papel do \\hfill."""
    largura = int(MM(210)) - int(MARGEM_ESQ) - int(MARGEM_DIR)
    tab = f'<w:tabs><w:tab w:val="right" w:pos="{largura}"/></w:tabs>'
    return par("SBCCabecalho",
               run(SHORTTITLE_EN if LANG == "en" else SHORTTITLE) + '<w:r><w:tab/></w:r>'
               + run(SHORTAUTHOR), extra=tab)


# ============================================================================
# Empacotamento
# ============================================================================

def secao(colunas, refs):
    cols = (f'<w:cols w:num="2" w:space="{ENTRECOLUNAS}" w:equalWidth="1"/>'
            if colunas == 2 else '<w:cols w:num="1"/>')
    return (f'<w:type w:val="continuous"/>{refs}'
            f'<w:pgSz w:w="{MM(210)}" w:h="{MM(297)}"/>'
            f'<w:pgMar w:top="{MARGEM_SUP}" w:right="{MARGEM_DIR}" '
            f'w:bottom="{MARGEM_INF}" w:left="{MARGEM_ESQ}" '
            f'w:header="{CABECALHO}" w:footer="{RODAPE}" w:gutter="0"/>'
            f'{cols}<w:titlePg/>')


def documento(colunas=1, blind=False):
    refs = ('<w:headerReference w:type="first" r:id="rId10"/>'
            '<w:headerReference w:type="default" r:id="rId11"/>')
    if colunas == 2:
        quebra = (f'<w:p><w:pPr><w:sectPr>{secao(1, refs)}</w:sectPr>'
                  f'<w:spacing w:line="20" w:lineRule="exact"/></w:pPr></w:p>')
        fim = f'<w:sectPr>{secao(2, refs)}</w:sectPr>'
        conteudo_body = f'{bloco_de_titulo(colunas, blind)}{quebra}{corpo(colunas, blind)}{fim}'
    else:
        fim = f'<w:sectPr>{secao(1, refs)}</w:sectPr>'
        conteudo_body = f'{bloco_de_titulo(colunas, blind)}{corpo(colunas, blind)}{fim}'
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:document {NS}><w:body>{conteudo_body}</w:body></w:document>')


def cabecalho_xml(conteudo):
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:hdr {NS}>{conteudo}</w:hdr>')


def settings_xml():
    lang_val = "en-US" if LANG == "en" else ("es-ES" if LANG == "es" else "pt-BR")
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings {NS}>
  <!-- Hifenização automática. É o ajuste que mais aproxima o Word do LaTeX -->
  <w:autoHyphenation w:val="true"/>
  <w:suppressSpBfAfterPgBrk w:val="true"/>
  <w:compat><w:suppressSpacingAtTopOfPage/></w:compat>
  <w:hyphenationZone w:val="{PT(14)}"/>
  <w:consecutiveHyphenLimit w:val="3"/>
  <w:doNotHyphenateCaps w:val="true"/>
  <w:themeFontLang w:val="{lang_val}"/>
  <w:footnotePr>
    <w:footnote w:id="-1"/>
    <w:footnote w:id="0"/>
  </w:footnotePr>
</w:settings>'''

# Marcas dos níveis, como no LaTeX: bolinha, aspa angular e ponto medial. O
# traço e o asterisco do padrão somem ou pesam demais em corpo pequeno.
MARCA = ["\u2022", "\u00bb", "\u00b7"]

def _nivel(i, marca, fonte=None, formato="bullet", texto=None):
    """Um nível de lista. 'esq' é o recuo do texto e 'pendura' o quanto a
    marca se projeta à esquerda dele — no LaTeX isso é leftmargin e labelsep."""
    esq = [RECUO, 8.5, 6.6, 6.6][i] if i < 4 else 6.6
    esq = sum([RECUO, 8.5, 6.6, 6.6][:i+1])
    fnt = f'<w:rFonts w:ascii="{fonte}" w:hAnsi="{fonte}" w:hint="default"/>' if fonte else ''
    return (f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/>'
            f'<w:numFmt w:val="{formato}"/>'
            f'<w:lvlText w:val="{texto if texto else marca}"/>'
            f'<w:lvlJc w:val="left"/>'
            f'<w:pPr><w:ind w:left="{PT(esq)}" w:hanging="{PT(esq - (0 if i==0 else sum([RECUO,8.5,6.6,6.6][:i])))}"/></w:pPr>'
            f'<w:rPr>{fnt}</w:rPr></w:lvl>')

NUMBERING = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:numbering {NS}>
  <w:abstractNum w:abstractNumId="0">
    {_nivel(0, MARCA[0], "Symbol")}
    {_nivel(1, MARCA[1])}
    {_nivel(2, MARCA[2])}
  </w:abstractNum>
  <w:abstractNum w:abstractNumId="1">
    {_nivel(0, "", formato="decimal", texto="%1.")}
    {_nivel(1, "", formato="lowerLetter", texto="%2.")}
    {_nivel(2, "", formato="lowerRoman", texto="%3.")}
  </w:abstractNum>
  <w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>
  <w:num w:numId="2"><w:abstractNumId w:val="1"/></w:num>
</w:numbering>'''

CONTENT_TYPES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Default Extension="png" ContentType="image/png"/>
<Default Extension="svg" ContentType="image/svg+xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>
<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>
<Override PartName="/word/header2.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>
<Override PartName="/word/footnotes.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
</Types>'''

RELS_RAIZ = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
</Relationships>'''

_TIPO_IMG = ("http://schemas.openxmlformats.org/officeDocument/2006/"
             "relationships/image")
RELS_IMAGENS = "\n".join(
    f'<Relationship Id="rIdImg{i}" Type="{_TIPO_IMG}" Target="media/{nome}.png"/>'
    + (f'\n<Relationship Id="rIdSvg{i}" Type="{_TIPO_IMG}"'
       f' Target="media/{nome}.svg"/>' if vetorial else '')
    for i, (nome, vetorial) in enumerate(IMAGENS, 1))

RELS_DOC = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId7" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>
{RELS_IMAGENS}
<Relationship Id="rId8" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
<Relationship Id="rId9" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
<Relationship Id="rId10" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>
<Relationship Id="rId11" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header2.xml"/>
<Relationship Id="rId12" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes" Target="footnotes.xml"/>
</Relationships>'''

def notas_xml():
    """A parte word/footnotes.xml.

    Os ids -1 e 0 são reservados pelo formato para o separador e o separador de
    continuação — a régua que o Word desenha acima das notas, e a que ele
    desenha quando uma nota transborda para a página seguinte. Precisam existir
    declarados; sem eles o Word inventa os seus."""
    # A régua NÃO é o <w:separator/> do Word. O separador padrão dele tem 2
    # polegadas fixas — medi 143,88pt —, e a régua do LaTeX (e do template 2024)
    # tem 0,4\columnwidth, ou seja 95,52pt sobre a coluna de 239pt. Como a
    # largura do <w:separator/> não é configurável, a régua aqui é a BORDA
    # INFERIOR de um parágrafo vazio, recuada à direita até sobrar a largura
    # certa. sz é em oitavos de ponto: 3 = 0,375pt, contra os 0,36pt medidos
    # no 2024.
    # 98,28pt saíam com o recuo calculado sobre os 95,52pt nominais: a borda do
    # Word começa um pouco antes da margem do parágrafo. Os 2,76pt de correção
    # são a diferença medida.
    recuo_dir = COLUNA_PT - 95.52 + 2.76 - 1.08
    # O parágrafo só existe para carregar a borda, então a entrelinha é mínima
    # e o "depois" de 4,3pt é o que põe o régua->nota em 5,24pt, contra 5,37pt
    # do LaTeX e 5,19pt do 2024.
    #
    # O "antes" fica em ZERO de propósito. A distância do fim do texto até a
    # régua NÃO é um espaço que se configure: o Word ancora o bloco de notas na
    # margem inferior, então esse vão é o que sobra da coluna. Medido: com
    # "antes" em 6,25 e em 3,14 o resultado foi o mesmo 13,56pt. Aumentar o
    # "antes" só empurraria a régua para cima e comeria linha de texto.
    borda = (f'<w:pBdr><w:bottom w:val="single" w:sz="3" w:space="0" '
             f'w:color="000000"/></w:pBdr>'
             # o left de 1,32pt não é recuo de conteúdo: é a correção medida
             # entre onde o Word começa a borda e onde o LaTeX começa a régua.
             f'<w:ind w:left="{PT(1.32)}" w:right="{PT(recuo_dir)}"/>'
             f'<w:spacing w:before="0" w:after="{PT(4.3)}" '
             f'w:line="{PT(1)}" w:lineRule="exact"/>')
    fixos = (
      f'<w:footnote w:type="separator" w:id="-1"><w:p><w:pPr>{borda}</w:pPr>'
      '<w:r/></w:p></w:footnote>'
      f'<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:pPr>'
      f'{borda}</w:pPr><w:r/></w:p></w:footnote>')
    corpo = []
    for n, texto_nota in sorted(NOTAS.items()):
        # \footnoteRef é o marcador que o Word numera sozinho — o equivalente do
        # \@makefnmark do LaTeX. O espaço depois dele é o \, da classe.
        marca = ('<w:r><w:rPr><w:rStyle w:val="SBCRefNota"/></w:rPr>'
                 '<w:footnoteRef/></w:r>')
        # O que está entre < > é URL — é a convenção do próprio template 2024,
        # que escreve <sol.sbc.org.br> — e sai na cor de link. O resto da nota
        # é texto comum.
        pedacos = [run(" ")]
        for i, parte in enumerate(re.split(r'(<[^>]+>)', texto_nota)):
            if not parte: continue
            pedacos.append(run(parte, "SBCLink" if parte.startswith("<") else None))
        corpo.append(f'<w:footnote w:id="{n}">'
                     + par("SBCNota", [marca] + pedacos)
                     + '</w:footnote>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:footnotes {NS}>{fixos}{"".join(corpo)}</w:footnotes>')


CORE = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
 xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:title>{TITULO}</dc:title>
<dc:creator>João da Silva Exemplo; Maria dos Santos Modelo; Carlos Eduardo Fictício; Ana Paula Demonstrativa</dc:creator>
</cp:coreProperties>'''


def main(saida="SBCArt.docx", lang="pt", colunas=1, blind=False):
    global LANG
    LANG = lang
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS_RAIZ)
        z.writestr("word/_rels/document.xml.rels", RELS_DOC)
        z.writestr("word/document.xml", documento(colunas=colunas, blind=blind))
        z.writestr("word/numbering.xml", NUMBERING)
        z.writestr("word/settings.xml", settings_xml())
        z.writestr("word/styles.xml", ESTILOS_XML)
        z.writestr("word/header1.xml", cabecalho_xml(cabecalho_primeira()))
        z.writestr("word/header2.xml", cabecalho_xml(cabecalho_demais()))
        z.writestr("word/footnotes.xml", notas_xml())
        z.writestr("docProps/core.xml", CORE)
        for nome, vetorial in IMAGENS:
            z.write(f"{FIGURAS_MESTRAS}/{nome}.png", f"word/media/{nome}.png")
            if vetorial:
                z.write(f"{FIGURAS_MESTRAS}/{nome}.svg", f"word/media/{nome}.svg")
    print(f"{saida}  ({os.path.getsize(saida)} bytes)")


if __name__ == "__main__":
    derivar_figuras()
    out_dir = "docx" if os.path.exists("docx") else "."
    main(os.path.join(out_dir, "SBCArt.docx"), lang="pt", colunas=1, blind=False)
    main(os.path.join(out_dir, "SBCArt_2col.docx"), lang="pt", colunas=2, blind=False)
    main(os.path.join(out_dir, "SBCArt_doubleblind.docx"), lang="pt", colunas=1, blind=True)
    main(os.path.join(out_dir, "SBCArt_en.docx"), lang="en", colunas=1, blind=False)
    main(os.path.join(out_dir, "SBCArt_es.docx"), lang="es", colunas=1, blind=False)
