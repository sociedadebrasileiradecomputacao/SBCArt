#!/usr/bin/env python3
"""
tools/construir_SBCArt.py - Constrói os modelos .docx oficiais da SBC.
Garante 100% de paridade visual, estrutural e textual com os modelos LaTeX (SBCArt.cls).
Sociedade Brasileira de Computação (SBC).
"""
import zipfile, os, re, shutil, subprocess
from PIL import Image

PT = lambda p: str(int(round(p * 20)))          # pt -> twips
MM = lambda m: str(int(round(m * 56.6929134)))  # mm -> twips
HP = lambda p: str(int(round(p * 2)))           # pt -> meio-ponto
SS = lambda p: str(int(round(p * 2)))

# Geometria idêntica ao LaTeX (geometria da classe SBCArt)
# Mancha: 175mm x 246mm em papel A4 (210mm x 297mm)
MARGEM_ESQ, MARGEM_DIR = MM(17.5), MM(17.5)
MARGEM_SUP, MARGEM_INF = MM(27), MM(24)
CABECALHO, RODAPE = PT(40), PT(18)
ENTRECOLUNAS = PT(18)                            # columnsep = 18pt

# Tipografia: Arial métrico (equivalente a Nimbus Sans / Helvetica do LaTeX)
SANS = "Arial"
SERIF = "Times New Roman"
MONO = "Courier New"

CORPO = HP(10.54)
ENTRELINHA = 13.5
RECUO = 10.5

# Namespaces OpenXML
NS_M = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" '
      'xmlns:asvg="http://schemas.microsoft.com/office/drawing/2016/SVG/main" '
      + NS_M)

# Diretório de figuras
def get_figuras_dir():
    for c in ["docx/figuras", "latex/figuras", "../docx/figuras", "../latex/figuras", "figuras"]:
        if os.path.exists(c):
            return c
    return "docx/figuras"

FIGURAS_MESTRAS = get_figuras_dir()

# Figuras do documento (page-layout e graph-functions, mais a barra institucional header-stripe)
IMAGENS_DOC = [("page-layout", True), ("graph-functions", True)]
IMAGENS_TODAS = [("page-layout", True), ("graph-functions", True), ("header-stripe", True)]

# Importa o repositório canônico de textos
import sys
_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _dir)
sys.path.insert(0, os.path.join(_dir, ".."))
import conteudo as C


# ============================================================================
# Helpers XML de Formatação
# ============================================================================

def rpr(fonte=SANS, tam=None, negrito=False, italico=False, cor=None,
        versalete=False, sobrescrito=False, sublinhado=False, largura=None, tracking=None):
    p = []
    if tracking:
        p.append(f'<w:spacing w:val="{tracking}"/>')
    if largura:
        p.append(f'<w:w w:val="{largura}"/>')
    if fonte:
        p.append(f'<w:rFonts w:ascii="{fonte}" w:hAnsi="{fonte}" w:cs="{fonte}"/>')
    if negrito:     p.append('<w:b/>')
    if italico:     p.append('<w:i/>')
    if versalete:   p.append('<w:smallCaps/>')
    if sobrescrito: p.append('<w:vertAlign w:val="superscript"/>')
    if sublinhado:  p.append('<w:u w:val="single"/>')
    if tam:         p.append(f'<w:sz w:val="{tam}"/><w:szCs w:val="{tam}"/>')
    if cor:         p.append(f'<w:color w:val="{cor}"/>')
    return f'<w:rPr>{"".join(p)}</w:rPr>' if p else ''


def ppr(alinhamento=None, antes=None, depois=None, entrelinhas=None,
        recuo_primeira=None, borda_abaixo=False, borda_esquerda=False,
        cor_borda_esq="1051C1", cor_borda_abaixo="000000",
        fundo=None, nivel=None, respiro_borda=3,
        espaco_contextual=False, recuo_lateral=None, manter_junto=False,
        sem_hifen=False, recuo_pendurado=None):
    p = []
    if manter_junto:
        p.append('<w:keepNext/>')
    bdrs = []
    if borda_abaixo:
        bdrs.append(f'<w:bottom w:val="single" w:sz="5" '
                    f'w:space="{int(round(respiro_borda))}" w:color="{cor_borda_abaixo}"/>')
    if borda_esquerda:
        bdrs.append(f'<w:left w:val="single" w:sz="20" '
                    f'w:space="8" w:color="{cor_borda_esq}"/>')
    if bdrs:
        p.append(f'<w:pBdr>{"".join(bdrs)}</w:pBdr>')
    if fundo:
        p.append(f'<w:shd w:val="clear" w:color="auto" w:fill="{fundo}"/>')
    if sem_hifen:
        p.append('<w:suppressAutoHyphens/>')
    esp = []
    if antes  is not None: esp.append(f'w:before="{PT(antes)}"')
    if depois is not None: esp.append(f'w:after="{PT(depois)}"')
    if entrelinhas == "auto":
        esp.append('w:line="240" w:lineRule="auto"')
    elif entrelinhas:
        esp.append(f'w:line="{PT(entrelinhas)}" w:lineRule="exact"')
    if esp:
        p.append(f'<w:spacing {" ".join(esp)}/>')
    if recuo_primeira is not None:
        p.append(f'<w:ind w:firstLine="{PT(recuo_primeira)}"/>')
    if recuo_lateral:
        p.append(f'<w:ind w:left="{PT(recuo_lateral)}" w:right="{PT(recuo_lateral)}"/>')
    if recuo_pendurado is not None:
        corpo_, pendura = recuo_pendurado
        p.append(f'<w:ind w:left="{PT(corpo_)}" w:hanging="{PT(pendura)}"/>')
    if espaco_contextual:
        p.append('<w:contextualSpacing/>')
    if alinhamento:
        p.append(f'<w:jc w:val="{alinhamento}"/>')
    if nivel is not None:
        p.append(f'<w:outlineLvl w:val="{nivel}"/>')
    return f'<w:pPr>{"".join(p)}</w:pPr>' if p else ''


def estilo_par(id_, nome, base="Normal", proximo=None, **kw):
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


# ============================================================================
# Tabela de Estilos (styles.xml)
# ============================================================================

ESTILOS_XML = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles {NS}>
  <w:docDefaults>
    <w:rPrDefault>{rpr(SANS, CORPO)}</w:rPrDefault>
    <w:pPrDefault>{ppr("both", depois=0, entrelinhas=ENTRELINHA)}</w:pPrDefault>
  </w:docDefaults>

  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/><w:qFormat/>
    <w:rPr><w:rFonts w:ascii="{SANS}" w:hAnsi="{SANS}" w:cs="{SANS}"/><w:sz w:val="{CORPO}"/><w:szCs w:val="{CORPO}"/></w:rPr>
  </w:style>

  {estilo_par("SBCTitulo", "SBC Título do artigo", proximo="SBCTituloTraduzido",
              fonte=SANS, tam=SS(16.6), negrito=True,
              alinhamento="left", entrelinhas=20, depois=6, sem_hifen=True)}
  {estilo_par("SBCTituloTraduzido", "SBC Título traduzido", proximo="SBCAutorLinha",
              fonte=SANS, tam=SS(12.6), negrito=True, cor="6E6E6E",
              alinhamento="left", entrelinhas=16, depois=11.12, sem_hifen=True)}
  {estilo_par("SBCAutorLinha", "SBC Autor por Linha", proximo="SBCAutorLinha",
              fonte=SANS, tam=SS(9.3),
              alinhamento="left", entrelinhas=12, depois=2.5, sem_hifen=True)}
  {estilo_par("SBCAnonTitle", "SBC Título Anônimo", proximo="SBCTexto",
              fonte=SANS, tam=SS(11.55), negrito=True,
              alinhamento="left", entrelinhas=14, depois=8, sem_hifen=True)}

  <!-- Caixa de Resumo e Metadados -->
  {estilo_par("SBCResumoTexto", "SBC Texto de Resumo", proximo="SBCResumoTexto",
              fonte=SANS, tam=HP(9.63), alinhamento="both", entrelinhas=12, depois=5, sem_hifen=True)}
  {estilo_char("SBCRotuloResumo", "SBC Rótulo do Resumo", fonte=SANS, tam=HP(7.3), negrito=True, versalete=True)}
  {estilo_par("SBCRegua", "SBC Régua do bloco de título", proximo="SBCSecaoInicial",
              antes=7, depois=12, entrelinhas=1, borda_abaixo=True,
              cor_borda_abaixo="CBD5E1", respiro_borda=5)}

  <!-- Caixas Semânticas (Callouts) -->
  {estilo_par("SBCCaixaTitulo", "SBC Caixa Título", proximo="SBCCaixaTexto",
              fonte=SANS, tam=HP(10), negrito=True, alinhamento="left", antes=0, depois=3, entrelinhas=12)}
  {estilo_par("SBCCaixaTexto", "SBC Caixa Texto", proximo="SBCCaixaTexto",
              fonte=SANS, tam=HP(9.6), alinhamento="both", antes=0, depois=0, entrelinhas=12.5)}
  {estilo_char("SBCRotulo_destaque", "SBC Rótulo Destaque", fonte=SANS, negrito=True, cor="1051C1")}
  {estilo_char("SBCRotulo_definicao", "SBC Rótulo Definição", fonte=SANS, negrito=True, cor="1051C1")}
  {estilo_char("SBCRotulo_exemplo", "SBC Rótulo Exemplo", fonte=SANS, negrito=True, cor="0D856C")}
  {estilo_char("SBCRotulo_aviso", "SBC Rótulo Aviso", fonte=SANS, negrito=True, cor="D97706")}
  {estilo_char("SBCRotulo_observacao", "SBC Rótulo Observação", fonte=SANS, negrito=True, cor="475569")}

  <!-- Corpo do Artigo -->
  {estilo_par("SBCTextoInicial", "SBC Texto (primeiro parágrafo)",
              base="Normal", proximo="SBCTexto", alinhamento="both", recuo_primeira=0, depois=0)}
  {estilo_par("SBCTexto", "SBC Texto",
              base="Normal", proximo="SBCTexto", alinhamento="both", recuo_primeira=RECUO, depois=0)}

  <!-- Seções e Subseções -->
  {estilo_par("Heading1", "heading 1", proximo="SBCTextoInicial", nivel=0,
              fonte=SANS, tam=HP(11.5), negrito=True, alinhamento="left",
              antes=9, depois=2.4, entrelinhas=14)}
  {estilo_par("Heading2", "heading 2", proximo="SBCTextoInicial", nivel=1,
              fonte=SANS, tam=HP(10.5), negrito=True, alinhamento="left",
              antes=9, depois=2.4, entrelinhas=12)}
  {estilo_par("Heading3", "heading 3", proximo="SBCTextoInicial", nivel=2,
              fonte=SANS, tam=HP(10.5), italico=True, alinhamento="left",
              antes=6, depois=1.8, entrelinhas=12)}
  {estilo_par("SBCSecaoInicial", "SBC Seção (topo de coluna)", base="Heading1",
              proximo="SBCTextoInicial", nivel=0, antes=0)}

  <!-- Listas e Blocos de Código -->
  {estilo_par("SBCLista", "SBC Lista com marca", proximo="SBCLista",
              fonte=SANS, alinhamento="both", antes=4, depois=4, espaco_contextual=True)}
  {estilo_par("SBCListaNum", "SBC Lista numerada", proximo="SBCListaNum",
              fonte=SANS, alinhamento="both", antes=4, depois=4, espaco_contextual=True)}
  {estilo_par("SBCCodigo", "SBC Código Verbatim", proximo="SBCTextoInicial",
              fonte=MONO, tam=HP(8.5), alinhamento="left",
              antes=4, depois=4, entrelinhas=11, fundo="F1F5F9", recuo_lateral=8)}
  {estilo_par("SBCAlgoritmo", "SBC Algoritmo / Pseudocódigo", proximo="SBCAlgoritmo",
              fonte=MONO, tam=HP(8.5), alinhamento="left",
              antes=1, depois=1, entrelinhas=10, espaco_contextual=True)}

  <!-- Figuras, Tabelas e Equações -->
  {estilo_par("SBCFigura", "SBC Figura", proximo="SBCLegendaCentrada",
              alinhamento="center", antes=9, depois=0, entrelinhas="auto", manter_junto=True)}
  {estilo_par("SBCLegenda", "SBC Legenda", proximo="SBCTextoInicial",
              fonte=SANS, tam=HP(9.5), alinhamento="both",
              antes=10, depois=9, entrelinhas=11, recuo_lateral=10)}
  {estilo_par("SBCLegendaCentrada", "SBC Legenda (uma linha)",
              base="SBCLegenda", proximo="SBCTextoInicial", alinhamento="center")}
  {estilo_par("SBCLegendaTabela", "SBC Legenda (tabela)", base="SBCLegenda",
              proximo="SBCTextoInicial", antes=6, depois=4, manter_junto=True)}
  {estilo_par("SBCTabelaCelula", "SBC Célula de tabela", proximo="SBCTabelaCelula",
              fonte=SANS, tam=HP(9.5), alinhamento="left", antes=0, depois=0, recuo_primeira=0)}
  {estilo_par("SBCEquacao", "SBC Equação", proximo="SBCTextoInicial",
              fonte=SANS, alinhamento="left", antes=10, depois=10, entrelinhas="auto")}

  <!-- Cabeçalhos e Rodapés -->
  {estilo_par("SBCPublicacao", "SBC Identificação da publicação",
              proximo="SBCLicenca", fonte=SANS, tam=HP(8), alinhamento="left",
              entrelinhas=10, depois=1.5)}
  {estilo_par("SBCLicenca", "SBC Licença", base="SBCPublicacao",
              fonte=SANS, cor="6E6E6E", tam=HP(7.5), antes=0, depois=0)}
  {estilo_par("SBCCabecalho", "SBC Cabeçalho corrente",
              fonte=SANS, tam=HP(8), italico=True, alinhamento="left", entrelinhas=10,
              antes=20.3, depois=0)}
  {estilo_par("SBCNota", "SBC Nota de rodapé", proximo="SBCNota",
              fonte=SANS, tam=HP(8.5), alinhamento="both",
              antes=0, depois=0, entrelinhas=10.5, recuo_pendurado=(4, 5))}
  {estilo_char("SBCRefNota", "SBC Marcador de nota", sobrescrito=True)}

  <!-- Declarações Finais e Referências -->
  {estilo_par("SBCDeclTitulo", "SBC Declarações (título)",
              proximo="SBCDeclItem", fonte=SANS, tam=HP(11.5), negrito=True,
              alinhamento="left", antes=12, depois=4, entrelinhas=14)}
  {estilo_par("SBCDeclItem", "SBC Declarações (rótulo)",
              proximo="SBCDeclTexto", fonte=SANS, tam=HP(9.5), negrito=True,
              alinhamento="left", antes=6, depois=2, entrelinhas=12, manter_junto=True)}
  {estilo_par("SBCDeclTexto", "SBC Declarações (texto)",
              proximo="SBCDeclItem", fonte=SANS, tam=HP(9.5),
              alinhamento="both", antes=0, depois=0, entrelinhas=12)}
  {estilo_par("SBCReferencia", "SBC Referência", proximo="SBCReferencia",
              fonte=SANS, tam=HP(8.5), alinhamento="both",
              antes=0, depois=0, entrelinhas=10.5, recuo_pendurado=(19.2, 12))}
  {estilo_char("SBCMarcadorBib", "SBC Marcador da bibliografia", tam=HP(1), cor="FFFFFF")}

  <!-- Estilos de Caracteres -->
  {estilo_char("SBCAutorNome", "SBC Autor Nome", fonte=SANS, tam=SS(9.3), negrito=True)}
  {estilo_char("SBCAutorInst", "SBC Autor Instituição", fonte=SANS, tam=SS(8.8), italico=True)}
  {estilo_char("SBCAutorEmail", "SBC Autor E-mail", fonte=MONO, tam=SS(8.2), cor="1051C1", sublinhado=True)}
  {estilo_char("SBCAutorOrcid", "SBC Autor ORCID", fonte=SANS, tam=SS(8.2), cor="1051C1", sublinhado=True)}
  {estilo_char("SBCCinza", "SBC Texto Cinza", cor="6E6E6E")}
  {estilo_char("SBCLink", "SBC Link", cor="1051C1", sublinhado=True)}
  {estilo_char("SBCNegrito", "SBC Negrito", negrito=True)}
  {estilo_char("SBCItalico", "SBC Itálico", italico=True)}
  {estilo_char("SBCRotuloLegenda", "SBC Rótulo da legenda", fonte=SANS, negrito=True)}
</w:styles>'''

FONT_TABLE_XML = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:fonts xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:font w:name="{SANS}">
    <w:panose1 w:val="020B0604020202020204"/>
    <w:charset w:val="00"/>
    <w:family w:val="swiss"/>
    <w:pitch w:val="variable"/>
  </w:font>
  <w:font w:name="{SERIF}">
    <w:panose1 w:val="02020603050405020304"/>
    <w:charset w:val="00"/>
    <w:family w:val="roman"/>
    <w:pitch w:val="variable"/>
  </w:font>
  <w:font w:name="{MONO}">
    <w:panose1 w:val="02070309020205020404"/>
    <w:charset w:val="00"/>
    <w:family w:val="modern"/>
    <w:pitch w:val="fixed"/>
  </w:font>
</w:fonts>'''


# ============================================================================
# Rótulos Multilíngues
# ============================================================================

ROTULOS = {
    "pt": {
        "figura": "Figura", "tabela": "Tabela", "algoritmo": "Algoritmo",
        "decl": "Declarações Complementares",
        "ref": "Referências",
        "licenca": "Licenciado sob a Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)",
        "econectivo": " e ",
    },
    "en": {
        "figura": "Figure", "tabela": "Table", "algoritmo": "Algorithm",
        "decl": "Complementary Declarations",
        "ref": "References",
        "licenca": "Licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0)",
        "econectivo": " and ",
    },
    "es": {
        "figura": "Figura", "tabela": "Tabla", "algoritmo": "Algoritmo",
        "decl": "Declaraciones Complementarias",
        "ref": "Referencias",
        "licenca": "Licenciado bajo la Licencia Creative Commons Atribución 4.0 Internacional (CC BY 4.0)",
        "econectivo": " y ",
    },
}
LANG = "pt"
def L(chave):
    return ROTULOS[LANG][chave]


# ============================================================================
# Construtores de Parágrafos e Caixas
# ============================================================================

def run(texto, estilo=None):
    texto = texto.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    r = f'<w:rPr><w:rStyle w:val="{estilo}"/></w:rPr>' if estilo else ''
    return f'<w:r>{r}<w:t xml:space="preserve">{texto}</w:t></w:r>'

def ref_nota(n):
    return (f'<w:r><w:rPr><w:rStyle w:val="SBCRefNota"/></w:rPr>'
            f'<w:footnoteReference w:id="{n}"/></w:r>')

def runs_com_notas(txt):
    partes = re.split(r'\[\^(\d+)\]', txt)
    saida = []
    for i, parte in enumerate(partes):
        if i % 2:
            saida.append(ref_nota(int(parte)))
        elif parte:
            saida.append(run(parte))
    return saida

def par(estilo, runs, extra=""):
    return (f'<w:p><w:pPr><w:pStyle w:val="{estilo}"/>{extra}</w:pPr>'
            f'{"".join(runs) if isinstance(runs, list) else runs}</w:p>')

def item(texto, estilo, numid, nivel=0):
    npr = f'<w:numPr><w:ilvl w:val="{nivel}"/><w:numId w:val="{numid}"/></w:numPr>'
    return par(estilo, [run(texto)], extra=npr)

def codigo_bloco(texto):
    return par("SBCCodigo", [run(texto)])

def caixa_destaque(conteudo_paragrafos, cor_borda="1051C1", cor_fundo="F8FAFC", espaco_antes=7, espaco_depois=7):
    """
    Cria uma caixa com borda lateral esquerda de 2.5pt (sz="20") e fundo suave (F8FAFC),
    idêntica ao ambiente sbccaixa / @sbc@abstractblock do LaTeX.
    Garante renderização consistente em Word (Win/Mac), LibreOffice e QuickLook.
    """
    tbl = (
        f'<w:tbl>'
        f'<w:tblPr>'
        f'<w:tblW w:w="0" w:type="auto"/>'
        f'<w:tblLayout w:type="autofit"/>'
        f'<w:tblCellMar>'
        f'<w:top w:w="{PT(6)}" w:type="dxa"/>'
        f'<w:bottom w:w="{PT(6)}" w:type="dxa"/>'
        f'<w:left w:w="{PT(8)}" w:type="dxa"/>'
        f'<w:right w:w="{PT(8)}" w:type="dxa"/>'
        f'</w:tblCellMar>'
        f'<w:tblBorders>'
        f'<w:top w:val="none"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'<w:left w:val="single" w:sz="20" w:space="0" w:color="{cor_borda}"/>'
        f'<w:insideH w:val="none"/>'
        f'<w:insideV w:val="none"/>'
        f'</w:tblBorders>'
        f'<w:shd w:val="clear" w:color="auto" w:fill="{cor_fundo}"/>'
        f'</w:tblPr>'
        f'<w:tr>'
        f'<w:trPr><w:cantSplit/></w:trPr>'
        f'<w:tc>'
        f'<w:tcPr>'
        f'<w:tcW w:w="0" w:type="auto"/>'
        f'<w:shd w:val="clear" w:color="auto" w:fill="{cor_fundo}"/>'
        f'</w:tcPr>'
        f'{"".join(conteudo_paragrafos)}'
        f'</w:tc>'
        f'</w:tr>'
        f'</w:tbl>'
    )
    esp_depois = f'<w:p><w:pPr><w:spacing w:before="0" w:after="{PT(espaco_depois)}" w:line="20" w:lineRule="exact"/></w:pPr></w:p>' if espaco_depois else ''
    return tbl + esp_depois


# ============================================================================
# Imagens, Desenhos e Tabelas
# ============================================================================

def derivar_figuras():
    """Verifica e assegura existência de PNG e SVG das figuras."""
    os.makedirs(FIGURAS_MESTRAS, exist_ok=True)
    for nome, vetorial in IMAGENS_TODAS:
        png_p = f"{FIGURAS_MESTRAS}/{nome}.png"
        svg_p = f"{FIGURAS_MESTRAS}/{nome}.svg"
        pdf_p = f"{FIGURAS_MESTRAS}/{nome}.pdf"
        if not os.path.exists(png_p) and os.path.exists(pdf_p) and shutil.which("pdftocairo"):
            subprocess.run(["pdftocairo", "-png", "-r", "300", "-singlefile", pdf_p, f"{FIGURAS_MESTRAS}/{nome}"], check=True)
        if vetorial and not os.path.exists(svg_p) and os.path.exists(pdf_p) and shutil.which("pdftocairo"):
            subprocess.run(["pdftocairo", "-svg", pdf_p, svg_p], check=True)

def imagem(nome, largura_pt, indice, alt_text=""):
    im = Image.open(f"{FIGURAS_MESTRAS}/{nome}.png")
    EMU = 12700
    larg = int(largura_pt * EMU)
    alt = int(largura_pt * im.size[1] / im.size[0] * EMU)
    rid = f"rIdImg{indice}"
    ext_svg = ('<a:extLst><a:ext uri="{96DAC541-7B7A-43D3-8B79-37D633B846F1}">'
               '<asvg:svgBlip xmlns:asvg="http://schemas.microsoft.com/office/'
               f'drawing/2016/SVG/main" r:embed="rIdSvg{indice}"/>'
               '</a:ext></a:extLst>')
    alt_attr = f' descr="{alt_text}" title="{nome}"' if alt_text else ''
    return (f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
            f'<wp:extent cx="{larg}" cy="{alt}"/><wp:docPr id="{indice}" name="{nome}"{alt_attr}/>'
            f'<a:graphic>'
            f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic>'
            f'<pic:nvPicPr><pic:cNvPr id="{indice}" name="{nome}"{alt_attr}/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}">{ext_svg}</a:blip>'
            f'<a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{larg}" cy="{alt}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
            f'</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')

COLUNA_PT = (210 - 2*17.5) / 25.4 * 72 / 2 - 9   # 239pt
MANCHA_PT = (210 - 2*17.5) / 25.4 * 72           # 496pt

def figura1(colunas=1, legenda=None):
    larg = COLUNA_PT if colunas == 2 else 360
    leg = legenda if legenda is not None else (C.LEGENDA_FIG1_EN if LANG == "en" else (C.LEGENDA_FIG1_ES if LANG == "es" else C.LEGENDA_FIG1_PT))
    alt_desc = ("Diagrama esquemático do layout da página A4 no SBCArt, ilustrando a mancha centralizada de 175 por 246 milímetros e as margens superior de 27 milímetros e laterais de 17,5 milímetros." if LANG == "pt"
                else "Page layout diagram showing A4 paper dimensions with 17.5mm lateral margins, 27mm top margin, and 24mm bottom margin." if LANG == "en"
                else "Diagrama de diseño de página en formato A4 con márgenes laterales de 17.5mm, superior de 27mm e inferior de 24mm.")
    return (par("SBCFigura", [imagem("page-layout", larg, 1, alt_text=alt_desc)])
            + par("SBCLegenda",
                  [run(f'{L("figura")} 1.', "SBCRotuloLegenda"),
                   run(" " + leg)]))

def figura2(colunas=1, legenda=None):
    larg = COLUNA_PT if colunas == 2 else 360
    leg = legenda if legenda is not None else (C.LEGENDA_FIG2_EN if LANG == "en" else (C.LEGENDA_FIG2_ES if LANG == "es" else C.LEGENDA_FIG2_PT))
    alt_desc = ("Gráfico de linhas com redundância de canal: linha contínua azul com círculos representando complexidade linear; linha tracejada vermelha com quadrados representando complexidade quadrática; e linha pontilhada verde com triângulos representando complexidade logarítmica." if LANG == "pt"
                else "Comparative growth chart of mathematical functions displaying linear, quadratic, and logarithmic curves with distinct line styles and markers." if LANG == "en"
                else "Demostración de gráfico accesible con codificación redundante en trazos y marcadores.")
    return (par("SBCFigura", [imagem("graph-functions", larg, 2, alt_text=alt_desc)])
            + par("SBCLegenda",
                  [run(f'{L("figura")} 2.', "SBCRotuloLegenda"),
                   run(" " + leg)]))

def tabela(tab_dados=None, legenda=None):
    """Tabela no estilo booktabs com cabeçalho semântico (<w:tblHeader/>)."""
    GROSSA, FINA = 8, 4  # 8 = 1pt, 4 = 0.5pt
    dados = tab_dados if tab_dados is not None else (C.TABELA_EN if LANG == "en" else (C.TABELA_ES if LANG == "es" else C.TABELA_MATRIZ_PT))
    leg = legenda if legenda is not None else (C.LEGENDA_TAB1_EN if LANG == "en" else (C.LEGENDA_TAB1_ES if LANG == "es" else C.LEGENDA_TAB1_PT))

    def linha(cs, topo=None, base=None, prende=True, cabecalho=False):
        tc = []
        for item in cs:
            if isinstance(item, tuple):
                c, align = item
            else:
                c, align = item, "center"
            b = []
            if topo: b.append(f'<w:top w:val="single" w:sz="{topo}" w:space="0" w:color="000000"/>')
            if base: b.append(f'<w:bottom w:val="single" w:sz="{base}" w:space="0" w:color="000000"/>')
            alinhar = "left" if align == "left" else ("right" if align == "right" else "center")
            celula = par("SBCTabelaCelula", [run(c, "SBCNegrito" if cabecalho else None)],
                         extra=f'<w:jc w:val="{alinhar}"/>' + ('<w:keepNext/>' if prende else ''))
            tc.append(f'<w:tc><w:tcPr><w:tcW w:w="0" w:type="auto"/>'
                      + (f'<w:tcBorders>{"".join(b)}</w:tcBorders>' if b else '')
                      + f'</w:tcPr>{celula}</w:tc>')
        tr_extra = '<w:tblHeader/>' if cabecalho else ''
        return f'<w:tr><w:trPr><w:cantSplit/>{tr_extra}</w:trPr>{"".join(tc)}</w:tr>'

    corpo_tbl = (linha(dados[0], topo=GROSSA, base=FINA, cabecalho=True)
                 + "".join(linha(l, base=(GROSSA if i == len(dados)-2 else None),
                                 prende=(i < len(dados)-2))
                           for i, l in enumerate(dados[1:])))
    espaco = ('<w:p><w:pPr><w:spacing w:before="120" w:after="0" '
              f'w:line="{PT(12.5)}" w:lineRule="exact"/></w:pPr></w:p>')
    return (espaco + f'<w:tbl><w:tblPr><w:tblW w:w="0" w:type="auto"/>'
            f'<w:tblLayout w:type="autofit"/>'
            f'<w:tblCellMar><w:top w:w="{PT(3)}" w:type="dxa"/>'
            f'<w:bottom w:w="{PT(3)}" w:type="dxa"/>'
            f'<w:left w:w="{PT(7)}" w:type="dxa"/>'
            f'<w:right w:w="{PT(7)}" w:type="dxa"/></w:tblCellMar>'
            f'<w:jc w:val="center"/></w:tblPr>{corpo_tbl}</w:tbl>'
            + par("SBCLegenda",
                  [run(f'{L("tabela")} 1.', "SBCRotuloLegenda"),
                   run(" " + leg)]))


# ============================================================================
# Fórmulas Matemáticas (OMML)
# ============================================================================

def mr(texto, italico=True):
    est = '' if italico else '<m:rPr><m:sty m:val="p"/></m:rPr>'
    texto = texto.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return f'<m:r>{est}<m:t xml:space="preserve">{texto}</m:t></m:r>'

def msup(base, exp):
    return f'<m:sSup><m:e>{base}</m:e><m:sup>{exp}</m:sup></m:sSup>'

def formula(colunas=1):
    """
    Equação (1) idêntica ao LaTeX:
    E = m c^2 + \int_{0}^{\infty} \psi(x) \, dx
    """
    eq = (
        '<m:oMath>'
        + mr('E')
        + mr(' = ', False)
        + mr('m')
        + msup(mr('c'), mr('2', False))
        + mr(' + ', False)
        + ('<m:nary><m:naryPr><m:chr m:val="\u222b"/><m:limLoc m:val="subSup"/></m:naryPr>'
           '<m:sub>' + mr('0', False) + '</m:sub>'
           '<m:sup>' + mr('\u221e', False) + '</m:sup>'
           '<m:e>'
           + mr('\u03c8') + mr('(', False) + mr('x') + mr(') ', False)
           + mr('d', False) + mr('x')
           + '</m:e></m:nary>')
        + '</m:oMath>'
    )
    largura = int(COLUNA_PT * 20) if colunas == 2 else int(int(MM(210)) - int(MARGEM_ESQ) - int(MARGEM_DIR))
    tabs = (f'<w:tabs><w:tab w:val="center" w:pos="{int(largura/2)}"/>'
            f'<w:tab w:val="right" w:pos="{largura}"/></w:tabs>')
    return (f'<w:p><w:pPr><w:pStyle w:val="SBCEquacao"/>{tabs}</w:pPr>'
            f'<w:r><w:tab/></w:r>{eq}<w:r><w:tab/></w:r>{run("(1)")}</w:p>')


# ============================================================================
# Cabeçalhos
# ============================================================================

def cabecalho_primeira():
    sol_badge = ("SBC OpenLib • Open Access" if LANG == "en"
                 else "SBC OpenLib • Acceso Abierto" if LANG == "es"
                 else "SBC OpenLib • Acesso Aberto")
    pub_title = ("Brazilian Symposium on Computing (SBC 2026)." if LANG == "en"
                 else "Simpósio Brasileiro de Computação (SBC 2026).")
    largura = int(MM(210)) - int(MARGEM_ESQ) - int(MARGEM_DIR)
    tab = f'<w:tabs><w:tab w:val="right" w:pos="{largura}"/></w:tabs>'
    pub_runs = [run(pub_title, "SBCNegrito"),
                '<w:r><w:tab/></w:r>',
                run(sol_badge)]
    
    # Faixa colorida de 4 listras balanceadas (azul #1051C1, amarelo #F6C61D, verde #0D856C, cinza #6E6E6E)
    EMU = 12700
    larg_emu = int(496 * EMU)
    alt_emu = int(1.2 * EMU)
    stripe_drawing = (
        f'<w:p><w:pPr><w:spacing w:before="60" w:after="0" w:line="40" w:lineRule="exact"/></w:pPr>'
        f'<w:r><w:drawing>'
        f'<wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{larg_emu}" cy="{alt_emu}"/>'
        f'<wp:docPr id="100" name="header-stripe" descr="Barra institucional com quatro faixas nas cores azul, amarelo, verde e cinza."/>'
        f'<a:graphic>'
        f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f'<pic:pic>'
        f'<pic:nvPicPr>'
        f'<pic:cNvPr id="100" name="header-stripe"/>'
        f'<pic:cNvPicPr/>'
        f'</pic:nvPicPr>'
        f'<pic:blipFill>'
        f'<a:blip r:embed="rIdStripePng">'
        f'<a:extLst>'
        f'<a:ext uri="{{96DAC541-7B7A-43D3-8B79-37D633B846F1}}">'
        f'<asvg:svgBlip r:embed="rIdStripeSvg"/>'
        f'</a:ext>'
        f'</a:extLst>'
        f'</a:blip>'
        f'<a:stretch><a:fillRect/></a:stretch>'
        f'</pic:blipFill>'
        f'<pic:spPr>'
        f'<a:xfrm><a:off x="0" y="0"/><a:ext cx="{larg_emu}" cy="{alt_emu}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
        f'</pic:spPr>'
        f'</pic:pic>'
        f'</a:graphicData>'
        f'</a:graphic>'
        f'</wp:inline>'
        f'</w:drawing></w:r></w:p>'
    )
    return (par("SBCPublicacao", pub_runs, extra=tab)
            + par("SBCLicenca", [run(L("licenca"))])
            + stripe_drawing)


def cabecalho_demais(blind=False):
    largura = int(MM(210)) - int(MARGEM_ESQ) - int(MARGEM_DIR)
    tab = f'<w:tabs><w:tab w:val="right" w:pos="{largura}"/></w:tabs>'
    stitle = C.SHORTTITLE_EN if LANG == "en" else (C.SHORTTITLE_ES if LANG == "es" else C.SHORTTITLE_PT)
    if blind:
        sauthor = "[Anonymous]" if LANG == "en" else ("[Anónimo]" if LANG == "es" else "[Anônimo]")
    else:
        sauthor = C.SHORTAUTHOR_EN if LANG == "en" else (C.SHORTAUTHOR_ES if LANG == "es" else C.SHORTAUTHOR)
    return par("SBCCabecalho",
               run(stitle) + '<w:r><w:tab/></w:r>' + run(sauthor),
               extra=tab)


# ============================================================================
# Bloco de Título e Autores
# ============================================================================

def bloco_de_titulo(colunas=1, blind=False):
    titulo_doc = C.TITULO_EN if LANG == "en" else (C.TITULO_ES if LANG == "es" else C.TITULO_PT)
    subtitulo_doc = C.TITULO_PT if LANG == "en" else C.TITULO_EN

    p = [
        par("SBCTitulo", [run(titulo_doc)]),
        par("SBCTituloTraduzido", [run(subtitulo_doc)])
    ]

    if blind:
        anon_msg = ("[Authors omitted for double-blind review]" if LANG == "en"
                    else "[Autores omitidos para revisión doble ciego]" if LANG == "es"
                    else "[Autores omitidos para avaliação duplo-cega]")
        p.append(par("SBCAnonTitle", [run(anon_msg)]))
    else:
        # Autores: um autor por linha, acompanhado de instituição, e-mail e ORCID
        for a in C.AUTORES_DETALHADOS:
            inst_txt = a.get(f"inst_{LANG}", a.get("inst", ""))
            runs = [
                run(a["nome"], "SBCAutorNome"),
                run(" – ", "SBCCinza"),
                run(inst_txt, "SBCAutorInst"),
                run(" – ", "SBCCinza"),
                run(a["email"], "SBCAutorEmail"),
                run(" – ", "SBCCinza"),
                run(f"[iD: {a['orcid']}]", "SBCAutorOrcid"),
            ]
            p.append(par("SBCAutorLinha", runs))

    # Bloco do Resumo encapsulado no container estilizado com borda azul 2.5pt e fundo F8FAFC
    itens_resumo = []
    if LANG == "en":
        itens_resumo.append(par("SBCResumoTexto", [run("ABSTRACT.", "SBCRotuloResumo"), run("  " + C.ABSTRACT_EN)], extra='<w:spacing w:after="100"/>'))
        itens_resumo.append(par("SBCResumoTexto", [run("RESUMO.", "SBCRotuloResumo"), run("  " + C.RESUMO_PT)], extra='<w:spacing w:after="100"/>'))
        itens_resumo.append(par("SBCResumoTexto", [run("KEYWORDS:", "SBCRotuloResumo"), run("  " + C.KEYWORDS_EN)], extra='<w:spacing w:after="40"/>'))
        itens_resumo.append(par("SBCResumoTexto", [run("PALAVRAS-CHAVE:", "SBCRotuloResumo"), run("  " + C.PCHAVE_PT)]))
    elif LANG == "es":
        itens_resumo.append(par("SBCResumoTexto", [run("RESUMEN.", "SBCRotuloResumo"), run("  " + C.RESUMEN_ES)], extra='<w:spacing w:after="100"/>'))
        itens_resumo.append(par("SBCResumoTexto", [run("ABSTRACT.", "SBCRotuloResumo"), run("  " + C.ABSTRACT_EN)], extra='<w:spacing w:after="100"/>'))
        itens_resumo.append(par("SBCResumoTexto", [run("PALABRAS CLAVE:", "SBCRotuloResumo"), run("  " + C.PCHAVE_ES)], extra='<w:spacing w:after="40"/>'))
        itens_resumo.append(par("SBCResumoTexto", [run("KEYWORDS:", "SBCRotuloResumo"), run("  " + C.KEYWORDS_EN)]))
    else:
        itens_resumo.append(par("SBCResumoTexto", [run("RESUMO.", "SBCRotuloResumo"), run("  " + C.RESUMO_PT)], extra='<w:spacing w:after="100"/>'))
        itens_resumo.append(par("SBCResumoTexto", [run("ABSTRACT.", "SBCRotuloResumo"), run("  " + C.ABSTRACT_EN)], extra='<w:spacing w:after="100"/>'))
        itens_resumo.append(par("SBCResumoTexto", [run("PALAVRAS-CHAVE:", "SBCRotuloResumo"), run("  " + C.PCHAVE_PT)], extra='<w:spacing w:after="40"/>'))
        itens_resumo.append(par("SBCResumoTexto", [run("KEYWORDS:", "SBCRotuloResumo"), run("  " + C.KEYWORDS_EN)]))

    p.append(caixa_destaque(itens_resumo, cor_borda="1051C1", cor_fundo="F8FAFC", espaco_antes=7, espaco_depois=0))
    p.append(par("SBCRegua", []))
    return "".join(p)


# ============================================================================
# Corpo Principal do Artigo
# ============================================================================

def corpo(colunas=1, blind=False):
    p = []
    def titulo(txt, nivel):
        p.append(par("SBCSecaoInicial" if not p else f"Heading{nivel}", [run(txt)]))
    def texto(txt, primeiro=False):
        p.append(par("SBCTextoInicial" if primeiro else "SBCTexto", runs_com_notas(txt)))

    secoes_ativas = C.SECOES_EN if LANG == "en" else (C.SECOES_ES if LANG == "es" else C.SECOES_PT)
    itens_matriz = C.ITENS_MATRIZ_EN if LANG == "en" else (C.ITENS_MATRIZ_ES if LANG == "es" else C.ITENS_MATRIZ_PT)
    itens_normas = C.ITENS_NORMAS_EN if LANG == "en" else (C.ITENS_NORMAS_ES if LANG == "es" else C.ITENS_NORMAS_PT)
    itens_contraste = C.ITENS_CONTRASTE_EN if LANG == "en" else (C.ITENS_CONTRASTE_ES if LANG == "es" else C.ITENS_CONTRASTE_PT)
    caixas_ativas = C.CAIXAS_EN if LANG == "en" else (C.CAIXAS_ES if LANG == "es" else C.CAIXAS_PT)
    alg_linhas = C.ALGORITMO_BFS_EN if LANG == "en" else (C.ALGORITMO_BFS_ES if LANG == "es" else C.ALGORITMO_BFS)
    alg_titulo = C.TITULO_ALG_EN if LANG == "en" else (C.TITULO_ALG_ES if LANG == "es" else "Busca em Largura com Gravação de Predecessores (BFS)")
    decl_ativas = C.DECLARACOES_EN if LANG == "en" else (C.DECLARACOES_ES if LANG == "es" else C.DECLARACOES_PT)
    apendice_tit = C.APENDICE_TITULO_EN if LANG == "en" else (C.APENDICE_TITULO_ES if LANG == "es" else C.APENDICE_TITULO_PT)
    apendice_txt = C.APENDICE_TEXTO_EN if LANG == "en" else (C.APENDICE_TEXTO_ES if LANG == "es" else C.APENDICE_TEXTO_PT)

    for tit_sec, nivel, paragrafos in secoes_ativas:
        titulo(tit_sec, nivel)
        for i, txt in enumerate(paragrafos):
            texto(txt, primeiro=(i == 0))

        # Seção 2: Matriz de Opções + Snippet verbatim
        if tit_sec.startswith("2 "):
            for it_txt, niv in itens_matriz:
                p.append(item(it_txt, "SBCListaNum", 2, niv))
            texto("Para alternar entre as configurações, o autor apenas especifica as opções desejadas na declaração da classe:" if LANG == "pt"
                  else "Authors configure their document simply by passing options to the document class:" if LANG == "en"
                  else "Para configurar el artículo, basta declarar las opciones deseadas:", primeiro=True)
            doc_class_code = ("\\documentclass[english,autoresTradicional]{SBCArt}" if LANG == "en"
                              else "\\documentclass[spanish,autoresTradicional]{SBCArt}" if LANG == "es"
                              else "\\documentclass[onecolumn,singleblind,portuguese,autoresTradicional]{SBCArt}")
            p.append(codigo_bloco(doc_class_code))

        # Seção 3: Normas de Acessibilidade
        if tit_sec.startswith("3 "):
            for it_txt in itens_normas:
                p.append(item(it_txt, "SBCLista", 1))

        # Subseção 3.2: Contraste
        if tit_sec.startswith("3.2"):
            for it_txt in itens_contraste:
                p.append(item(it_txt, "SBCLista", 1))

        # Subseção 3.3 (ou equivalente): Fórmula Matemática Assistiva
        if (LANG == "pt" and tit_sec.startswith("3.3")) or (LANG == "en" and tit_sec.startswith("3.3")) or (LANG == "es" and tit_sec.startswith("3.2")):
            p.append(formula(colunas))

        # Subseção de Caixas Semânticas (3.5 em PT, 3.4 em EN, 3.3 em ES)
        if ("Caixas" in tit_sec or "Callout" in tit_sec or "Destacado" in tit_sec):
            cores_map = {
                "destaque": "1051C1",
                "definicao": "1051C1",
                "exemplo": "0D856C",
                "aviso": "D97706",
                "observacao": "475569"
            }
            for tipo, tit_cx, txt_cx in caixas_ativas:
                c_borda = cores_map.get(tipo, "1051C1")
                conteudo_cx = [
                    par("SBCCaixaTitulo", [run(tit_cx, f"SBCRotulo_{tipo}")], extra='<w:spacing w:before="0" w:after="60" w:line="240" w:lineRule="auto"/>'),
                    par("SBCCaixaTexto", [run(txt_cx)], extra='<w:spacing w:before="0" w:after="0" w:line="250" w:lineRule="exact"/>')
                ]
                p.append(caixa_destaque(conteudo_cx, cor_borda=c_borda, cor_fundo="F8FAFC", espaco_antes=6, espaco_depois=6))

        # Seção 4: Figuras e Tabelas
        if tit_sec.startswith("4 "):
            code_fig = ("\\figuraacessivel{Descriptive alternative text}{width}{filename}" if LANG == "en"
                        else "\\figuraacessivel{Descripción clara de la imagen}{ancho}{archivo}" if LANG == "es"
                        else "\\figuraacessivel{Descrição clara da imagem}{largura}{arquivo}")
            p.append(codigo_bloco(code_fig))
            p.append(figura1(colunas))
            texto("Dados quantitativos em figuras devem combinar cor com traços variados e marcadores geométricos distintos:" if LANG == "pt"
                  else "Data visualizations must use redundant encoding (varying dashes, line widths, and distinct point markers) in addition to color:" if LANG == "en"
                  else "Los datos cuantitativos en figuras deben combinar color con trazos variados y marcadores geométricos distintos:", primeiro=True)
            p.append(figura2(colunas))
            texto("Tabelas devem ser estruturadas de forma limpa, priorizando cabeçalhos explícitos e dispensando linhas verticais:" if LANG == "pt"
                  else "Tables must follow semantic conventions without vertical rules:" if LANG == "en"
                  else "Las tablas deben estructurarse sin líneas verticales:", primeiro=True)
            p.append(tabela())

        # Seção 5: Algoritmos e Pseudocódigo
        if tit_sec.startswith("5 "):
            p.append(par("SBCLegendaTabela", [
                run(f'{L("algoritmo")} 1.', "SBCRotuloLegenda"),
                run(" " + alg_titulo)
            ]))
            for l_alg in alg_linhas:
                is_bold = any(k in l_alg for k in ("Require:", "Ensure:", "Algoritmo", "para ", "enquanto ", "se ", "retorne ", "for each ", "while ", "if ", "return ", "mientras ", "si "))
                p.append(par("SBCAlgoritmo", [run(l_alg, "SBCNegrito" if is_bold else None)]))

    # Declarações Complementares
    p.append(par("SBCDeclTitulo", [run(L("decl"))]))
    for tit_decl, txt_decl in decl_ativas:
        if blind and any(k in tit_decl.lower() for k in ("agradec", "financ", "ack", "fund")):
            continue
        p.append(par("SBCDeclItem", [run(tit_decl)]))
        p.append(par("SBCDeclTexto", [run(txt_decl)]))

    # Referências Bibliográficas (com marcadores invisíveis de corte JEMS3)
    p.append(par("SBCDeclTitulo", [run(L("ref"))]))
    p.append(par("SBCReferencia", [run("##init_bibliography##", "SBCMarcadorBib")]))
    for i, ref in enumerate(C.REFERENCIAS, 1):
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
    p.append(par("SBCReferencia", [run("##end_bibliography##", "SBCMarcadorBib")]))

    # Apêndice
    p.append(par("SBCDeclTitulo", [run(apendice_tit)]))
    p.append(par("SBCTextoInicial", [run(apendice_txt)]))

    return "".join(p)


# ============================================================================
# Empacotamento OpenXML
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

def _nivel(i, marca, fonte=None, formato="bullet", texto=None):
    esq = sum([RECUO, 8.5, 6.6, 6.6][:i+1])
    fnt = f'<w:rFonts w:ascii="{fonte}" w:hAnsi="{fonte}" w:hint="default"/>' if fonte else ''
    return (f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/>'
            f'<w:numFmt w:val="{formato}"/>'
            f'<w:lvlText w:val="{texto if texto else marca}"/>'
            f'<w:lvlJc w:val="left"/>'
            f'<w:pPr><w:ind w:left="{PT(esq)}" w:hanging="{PT(esq - (0 if i==0 else sum([RECUO,8.5,6.6,6.6][:i])))}"/></w:pPr>'
            f'<w:rPr>{fnt}</w:rPr></w:lvl>')

MARCA = ["\u2022", "\u00bb", "\u00b7"]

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
<Override PartName="/word/fontTable.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.fontTable+xml"/>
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

_TIPO_IMG = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"

RELS_IMAGENS_DOC = "\n".join(
    f'<Relationship Id="rIdImg{i}" Type="{_TIPO_IMG}" Target="media/{nome}.png"/>'
    + (f'\n<Relationship Id="rIdSvg{i}" Type="{_TIPO_IMG}" Target="media/{nome}.svg"/>' if vetorial else '')
    for i, (nome, vetorial) in enumerate(IMAGENS_DOC, 1))

RELS_DOC = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rIdFont" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/fontTable" Target="fontTable.xml"/>
<Relationship Id="rId7" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>
{RELS_IMAGENS_DOC}
<Relationship Id="rId8" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
<Relationship Id="rId9" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
<Relationship Id="rId10" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>
<Relationship Id="rId11" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header2.xml"/>
<Relationship Id="rId12" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes" Target="footnotes.xml"/>
</Relationships>'''

RELS_HEADER1 = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rIdStripePng" Type="{_TIPO_IMG}" Target="media/header-stripe.png"/>
  <Relationship Id="rIdStripeSvg" Type="{_TIPO_IMG}" Target="media/header-stripe.svg"/>
</Relationships>'''

def notas_xml():
    recuo_dir = COLUNA_PT - 95.52 + 2.76 - 1.08
    borda = (f'<w:pBdr><w:bottom w:val="single" w:sz="3" w:space="0" w:color="000000"/></w:pBdr>'
             f'<w:ind w:left="{PT(1.32)}" w:right="{PT(recuo_dir)}"/>'
             f'<w:spacing w:before="0" w:after="{PT(4.3)}" w:line="{PT(1)}" w:lineRule="exact"/>')
    fixos = (f'<w:footnote w:type="separator" w:id="-1"><w:p><w:pPr>{borda}</w:pPr><w:r/></w:p></w:footnote>'
             f'<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:pPr>{borda}</w:pPr><w:r/></w:p></w:footnote>')
    corpo_notas = []
    for n, texto_nota in sorted(C.NOTAS.items()):
        marca = '<w:r><w:rPr><w:rStyle w:val="SBCRefNota"/></w:rPr><w:footnoteRef/></w:r>'
        pedacos = [run(" ")]
        for parte in re.split(r'(<[^>]+>)', texto_nota):
            if not parte: continue
            pedacos.append(run(parte, "SBCLink" if parte.startswith("<") else None))
        corpo_notas.append(f'<w:footnote w:id="{n}">'
                           + par("SBCNota", [marca] + pedacos)
                           + '</w:footnote>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:footnotes {NS}>{fixos}{"".join(corpo_notas)}</w:footnotes>')

def core_properties_xml():
    tit = C.TITULO_EN if LANG == "en" else (C.TITULO_ES if LANG == "es" else C.TITULO_PT)
    autores_str = "; ".join(a["nome"] for a in C.AUTORES_DETALHADOS)
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
 xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:title>{tit}</dc:title>
<dc:creator>{autores_str}</dc:creator>
</cp:coreProperties>'''


# ============================================================================
# Função Principal de Construção
# ============================================================================

def main(saida="SBCArt.docx", lang="pt", colunas=1, blind=False):
    global LANG
    LANG = lang
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS_RAIZ)
        z.writestr("word/_rels/document.xml.rels", RELS_DOC)
        z.writestr("word/_rels/header1.xml.rels", RELS_HEADER1)
        z.writestr("word/fontTable.xml", FONT_TABLE_XML)
        z.writestr("word/document.xml", documento(colunas=colunas, blind=blind))
        z.writestr("word/numbering.xml", NUMBERING)
        z.writestr("word/settings.xml", settings_xml())
        z.writestr("word/styles.xml", ESTILOS_XML)
        z.writestr("word/header1.xml", cabecalho_xml(cabecalho_primeira()))
        z.writestr("word/header2.xml", cabecalho_xml(cabecalho_demais(blind=blind)))
        z.writestr("word/footnotes.xml", notas_xml())
        z.writestr("docProps/core.xml", core_properties_xml())
        for nome, vetorial in IMAGENS_TODAS:
            png_orig = f"{FIGURAS_MESTRAS}/{nome}.png"
            svg_orig = f"{FIGURAS_MESTRAS}/{nome}.svg"
            if os.path.exists(png_orig):
                z.write(png_orig, f"word/media/{nome}.png")
            if vetorial and os.path.exists(svg_orig):
                z.write(svg_orig, f"word/media/{nome}.svg")
    print(f"  ✓ {saida} ({os.path.getsize(saida)} bytes)")


if __name__ == "__main__":
    derivar_figuras()
    out_dir = "docx" if os.path.exists("docx") else "."
    print("Gerando variantes oficiais do SBCArt (.docx)...")
    main(os.path.join(out_dir, "SBCArt.docx"), lang="pt", colunas=1, blind=False)
    main(os.path.join(out_dir, "SBCArt_2col.docx"), lang="pt", colunas=2, blind=False)
    main(os.path.join(out_dir, "SBCArt_doubleblind.docx"), lang="pt", colunas=1, blind=True)
    main(os.path.join(out_dir, "SBCArt_en.docx"), lang="en", colunas=1, blind=False)
    main(os.path.join(out_dir, "SBCArt_es.docx"), lang="es", colunas=1, blind=False)
