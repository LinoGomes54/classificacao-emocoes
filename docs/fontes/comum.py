"""Estilos e componentes comuns aos relatórios em PDF (ReportLab)."""

from __future__ import annotations

import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Flowable, Image, KeepTogether, PageBreak, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

RAIZ = Path(__file__).resolve().parents[2]
FIG = RAIZ / "docs" / "figuras"
FONTES = Path("C:/Windows/Fonts")

# ---------------------------------------------------------------------------
# Fontes: Cambria cobre letras gregas e símbolos matemáticos (∇, ∈, Σ, ⌊⌋...)
# ---------------------------------------------------------------------------
try:
    pdfmetrics.registerFont(TTFont("Corpo", str(FONTES / "cambria.ttc"), subfontIndex=0))
    pdfmetrics.registerFont(TTFont("Corpo-B", str(FONTES / "cambriab.ttf")))
    pdfmetrics.registerFont(TTFont("Corpo-I", str(FONTES / "cambriai.ttf")))
    pdfmetrics.registerFont(TTFont("Corpo-BI", str(FONTES / "cambriaz.ttf")))
    pdfmetrics.registerFont(TTFont("Codigo", str(FONTES / "consola.ttf")))
    pdfmetrics.registerFont(TTFont("Codigo-B", str(FONTES / "consolab.ttf")))
    pdfmetrics.registerFontFamily("Corpo", normal="Corpo", bold="Corpo-B", italic="Corpo-I", boldItalic="Corpo-BI")
    pdfmetrics.registerFontFamily("Codigo", normal="Codigo", bold="Codigo-B", italic="Codigo", boldItalic="Codigo-B")
except Exception as erro:  # pragma: no cover
    raise SystemExit(f"Fontes Cambria/Consolas não encontradas em {FONTES}: {erro}")

AZUL = colors.HexColor("#2f5d8a")
CINZA = colors.HexColor("#5b636b")
CLARO = colors.HexColor("#eef2f6")
LINHA = colors.HexColor("#c9d3dd")

ESTILOS = {
    "corpo": ParagraphStyle("corpo", fontName="Corpo", fontSize=11, leading=16.5, alignment=TA_JUSTIFY,
                            spaceAfter=6, firstLineIndent=1.25 * cm),
    "corpo0": ParagraphStyle("corpo0", fontName="Corpo", fontSize=11, leading=16.5, alignment=TA_JUSTIFY,
                             spaceAfter=6),
    "item": ParagraphStyle("item", fontName="Corpo", fontSize=11, leading=15.5, alignment=TA_JUSTIFY,
                           leftIndent=0.9 * cm, bulletIndent=0.35 * cm, spaceAfter=3),
    "h1": ParagraphStyle("h1", fontName="Corpo-B", fontSize=14, leading=18, spaceBefore=16, spaceAfter=8,
                         textColor=AZUL, keepWithNext=1),
    "h2": ParagraphStyle("h2", fontName="Corpo-B", fontSize=12, leading=16, spaceBefore=10, spaceAfter=5, keepWithNext=1),
    "h3": ParagraphStyle("h3", fontName="Corpo-BI", fontSize=11, leading=15, spaceBefore=6, spaceAfter=3, keepWithNext=1),
    "eq": ParagraphStyle("eq", fontName="Corpo", fontSize=11.5, leading=17, alignment=TA_CENTER,
                         spaceBefore=3, spaceAfter=6),
    "legenda": ParagraphStyle("legenda", fontName="Corpo", fontSize=9.5, leading=12.5, alignment=TA_CENTER,
                              textColor=CINZA, spaceBefore=3, spaceAfter=10),
    "tab": ParagraphStyle("tab", fontName="Corpo", fontSize=9.5, leading=12.5, alignment=TA_LEFT),
    "tabB": ParagraphStyle("tabB", fontName="Corpo-B", fontSize=9.5, leading=12.5, alignment=TA_LEFT),
    "codigo": ParagraphStyle("codigo", fontName="Codigo", fontSize=8.2, leading=11, leftIndent=8),
    "teorema": ParagraphStyle("teorema", fontName="Corpo-I", fontSize=11, leading=16, alignment=TA_JUSTIFY,
                              spaceAfter=4),
    "ref": ParagraphStyle("ref", fontName="Corpo", fontSize=10, leading=14, alignment=TA_LEFT, spaceAfter=6),
    "capa": ParagraphStyle("capa", fontName="Corpo", fontSize=12, leading=17, alignment=TA_CENTER),
    "capaT": ParagraphStyle("capaT", fontName="Corpo-B", fontSize=19, leading=25, alignment=TA_CENTER,
                            textColor=AZUL),
}


# ---------------------------------------------------------------------------
# Atalhos de conteúdo
# ---------------------------------------------------------------------------
# Símbolos que existem só na Cambria regular (faltam no negrito e no itálico).
SO_REGULAR = set("∇∈∉↦⇒⇔⌊⌋∅∖∪⊆⊇∎ℝ")


def sem_tags(texto: str) -> str:
    return re.sub(r"<[^>]+>", "", texto)


def simbolos(texto: str) -> str:
    """Força a fonte regular nos símbolos ausentes das variantes negrito/itálico."""
    return "".join(f"<font name='Corpo'>{c}</font>" if c in SO_REGULAR else c for c in texto)


def p(texto: str, estilo: str = "corpo") -> Paragraph:
    return Paragraph(simbolos(texto), ESTILOS[estilo])


def h1(t):
    return p(t, "h1")


def h2(t):
    return p(t, "h2")


def h3(t):
    return p(t, "h3")


def eq(t: str, numero: str | None = None):
    """Equação centralizada, com numeração opcional à direita."""
    if numero is None:
        return p(t, "eq")
    tab = Table([[Paragraph("", ESTILOS["eq"]), Paragraph(simbolos(t), ESTILOS["eq"]),
                  Paragraph(f"({numero})", ESTILOS["eq"])]], colWidths=[1.2 * cm, None, 1.2 * cm])
    tab.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                             ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    return tab


def itens(lista: list[str]) -> list[Paragraph]:
    return [Paragraph(t, ESTILOS["item"], bulletText="•") for t in lista]


def teorema(rotulo: str, enunciado: str) -> Paragraph:
    return p(f"<font name='Corpo-B'>{rotulo}.</font> {enunciado}", "teorema")


def prova(texto: str) -> Paragraph:
    return p(f"<i>Demonstração.</i> {texto} ∎", "corpo0")


def figura(arquivo: str, largura_cm: float, legenda: str) -> KeepTogether:
    caminho = FIG / arquivo
    img = Image(str(caminho))
    proporcao = img.imageHeight / img.imageWidth
    img.drawWidth = largura_cm * cm
    img.drawHeight = largura_cm * cm * proporcao
    return KeepTogether([img, p(legenda, "legenda")])


def tabela(linhas: list[list], larguras: list[float], cabecalho: bool = True, legenda: str | None = None):
    dados = []
    for i, linha in enumerate(linhas):
        estilo = "tabB" if (cabecalho and i == 0) else "tab"
        dados.append([c if isinstance(c, Flowable) else Paragraph(simbolos(str(c)), ESTILOS[estilo]) for c in linha])
    t = Table(dados, colWidths=[w * cm for w in larguras], repeatRows=1 if cabecalho else 0)
    estilo = [
        ("GRID", (0, 0), (-1, -1), 0.4, LINHA),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if cabecalho:
        estilo.append(("BACKGROUND", (0, 0), (-1, 0), CLARO))
    t.setStyle(TableStyle(estilo))
    itens_ = [t]
    if legenda:
        itens_.insert(0, p(legenda, "legenda"))
    return [KeepTogether(itens_)] if len(linhas) <= 6 else itens_


def codigo(titulo: str, texto: str) -> KeepTogether:
    """Bloco de pseudocódigo com fundo claro."""
    corpo = Preformatted(texto.strip("\n"), ESTILOS["codigo"])
    t = Table([[Paragraph(f"<b>{titulo}</b>", ESTILOS["tab"])], [corpo]], colWidths=[None])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), CLARO),
        ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#fafbfc")),
        ("BOX", (0, 0), (-1, -1), 0.5, LINHA),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 1), (-1, 1), 6),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 6),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


class Matriz(Flowable):
    """Matriz com colchetes, para usar em equações."""

    def __init__(self, linhas: list[list[str]], tamanho: float = 10.5, largura_col: float | None = None):
        super().__init__()
        estilo = ParagraphStyle("m", fontName="Corpo", fontSize=tamanho, leading=tamanho * 1.3, alignment=TA_CENTER)
        dados = [[Paragraph(simbolos(str(c)), estilo) for c in linha] for linha in linhas]
        n = len(linhas[0])
        maior = max(pdfmetrics.stringWidth(sem_tags(str(c)), "Corpo", tamanho) for linha in linhas for c in linha)
        larg = largura_col or max(maior + 8, 0.6 * cm)
        self.tab = Table(dados, colWidths=[larg] * n)
        self.tab.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 1), ("RIGHTPADDING", (0, 0), (-1, -1), 1),
                                      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))

    def wrap(self, aw, ah):
        self.lt, self.at = self.tab.wrap(aw, ah)
        return self.lt + 8, self.at

    def draw(self):
        c = self.canv
        self.tab.drawOn(c, 4, 0)
        c.setLineWidth(0.8)
        for x, d in ((1, 3), (self.lt + 7, -3)):
            c.line(x, 0, x, self.at)
            c.line(x, 0, x + d, 0)
            c.line(x, self.at, x + d, self.at)


def eq_matrizes(partes: list, numero: str | None = None) -> Table:
    """Linha de equação com texto e matrizes: eq_matrizes(["M =", Matriz(...), "·", Matriz(...)])."""
    estilo = ParagraphStyle("em", fontName="Corpo", fontSize=11.5, leading=15, alignment=TA_CENTER)
    celulas = [x if isinstance(x, Flowable) else Paragraph(simbolos(x), estilo) for x in partes]
    larguras = []
    for x in partes:
        if isinstance(x, Flowable):
            larguras.append(x.wrap(400, 400)[0] + 4)
        else:
            larguras.append(pdfmetrics.stringWidth(sem_tags(x), "Corpo", 11.5) + 8)
    if numero:
        celulas.append(Paragraph(f"({numero})", estilo))
        larguras.append(1.2 * cm)
    t = Table([celulas], colWidths=larguras, hAlign="CENTER")
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 1),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 1)]))
    return KeepTogether([Spacer(1, 3), t, Spacer(1, 6)])


# ---------------------------------------------------------------------------
# Documento
# ---------------------------------------------------------------------------
EQUIPE = ["Johan Victor Prazeres Santos — RA 1272312828", "Lino Menezes de Castro — RA 12723114033",
          "Morgana dos Santos Martins — RA 12723116583"]
TITULO = "Classificação de Emoções Faciais via IA:<br/>Tecnologia Assistiva para o Transtorno do Espectro Autista"


def capa(subtitulo: str, entrega: str, data: str) -> list:
    return [
        Spacer(1, 1.0 * cm),
        p("UNIFACS — Campus Santa Mônica", "capa"),
        p("Estruturas Matemáticas e Computação Gráfica — 2026.2", "capa"),
        p("Professores: Alberlan Lopes, Inácio Borges e Norberto Maciel", "capa"),
        Spacer(1, 3.2 * cm),
        p(TITULO, "capaT"),
        Spacer(1, 0.6 * cm),
        p(f"<b>{entrega}</b><br/>{subtitulo}", "capa"),
        Spacer(1, 3.0 * cm),
        p("<b>Equipe</b>", "capa"),
        *[p(n, "capa") for n in EQUIPE],
        Spacer(1, 3.5 * cm),
        p(data, "capa"),
        PageBreak(),
    ]


def construir(caminho: Path, historia: list, titulo_curto: str) -> None:
    def rodape(canvas, doc):
        if doc.page == 1:
            return
        canvas.saveState()
        canvas.setFont("Corpo", 8.5)
        canvas.setFillColor(CINZA)
        canvas.drawString(3 * cm, 1.3 * cm, titulo_curto)
        canvas.drawRightString(A4[0] - 2 * cm, 1.3 * cm, str(doc.page))
        canvas.setStrokeColor(LINHA)
        canvas.line(3 * cm, 1.75 * cm, A4[0] - 2 * cm, 1.75 * cm)
        canvas.restoreState()

    doc = SimpleDocTemplate(str(caminho), pagesize=A4, leftMargin=3 * cm, rightMargin=2 * cm, topMargin=2.5 * cm,
                            bottomMargin=2.3 * cm, title=titulo_curto,
                            author="Equipe do Projeto A3", subject="Estruturas Matemáticas e Computação Gráfica")
    doc.build(historia, onFirstPage=rodape, onLaterPages=rodape)


REFERENCIAS_BASE = [
    "AMERICAN PSYCHIATRIC ASSOCIATION. <i>Manual diagnóstico e estatístico de transtornos mentais: DSM-5-TR</i>. "
    "5. ed. rev. Porto Alegre: Artmed, 2023.",
    "BRASIL. Lei nº 12.764, de 27 de dezembro de 2012. Institui a Política Nacional de Proteção dos Direitos da "
    "Pessoa com Transtorno do Espectro Autista. Brasília, 2012.",
    "BRASIL. Lei nº 13.146, de 6 de julho de 2015. Lei Brasileira de Inclusão da Pessoa com Deficiência "
    "(Estatuto da Pessoa com Deficiência). Brasília, 2015.",
    "BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, 2018.",
    "DALAL, N.; TRIGGS, B. Histograms of oriented gradients for human detection. In: <i>IEEE Conference on "
    "Computer Vision and Pattern Recognition (CVPR)</i>, 2005. p. 886–893.",
    "EKMAN, P.; FRIESEN, W. V. Constants across cultures in the face and emotion. <i>Journal of Personality and "
    "Social Psychology</i>, v. 17, n. 2, p. 124–129, 1971.",
    "FRIGERI, S. R.; JR, C. A. C.; ROMANINI, A. <i>Computação Gráfica</i>. Porto Alegre: SAGAH, 2018.",
    "GONZALEZ, R. C.; WOODS, R. E. <i>Processamento Digital de Imagens</i>. 3. ed. São Paulo: Pearson Prentice "
    "Hall, 2010.",
    "GOODFELLOW, I. J. et al. Challenges in representation learning: a report on three machine learning "
    "contests. In: <i>International Conference on Neural Information Processing (ICONIP)</i>, 2013. p. 117–124.",
    "HARMS, M. B.; MARTIN, A.; WALLACE, G. L. Facial emotion recognition in autism spectrum disorders: a review of "
    "behavioral and neuroimaging studies. <i>Neuropsychology Review</i>, v. 20, n. 3, p. 290–322, 2010.",
    "HEARN, D.; BAKER, M. P. <i>Computer Graphics with OpenGL</i>. 3. ed. Upper Saddle River: Pearson, 2004.",
    "IBGE — INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA. <i>Censo Demográfico 2022: pessoas com deficiência e "
    "pessoas diagnosticadas com transtorno do espectro autista</i>. Rio de Janeiro: IBGE, 2025.",
    "KINGMA, D. P.; BA, J. Adam: a method for stochastic optimization. In: <i>International Conference on "
    "Learning Representations (ICLR)</i>, 2015.",
    "MENEZES, P. B. <i>Matemática Discreta para Computação e Informática</i>. Porto Alegre: Bookman, 2013.",
    "SANTOS, M. S. et al. <i>Lógica Computacional</i>. Porto Alegre: SAGAH, 2021.",
    "SHAW, K. A. et al. Prevalence and early identification of autism spectrum disorder among children aged 4 and "
    "8 years — Autism and Developmental Disabilities Monitoring Network, 16 sites, United States, 2022. "
    "<i>MMWR Surveillance Summaries</i>, v. 74, n. 2, 2025.",
    "STEIN, C. S.; DRYSDALE, R. L.; BOGART, K. P. <i>Matemática Discreta para Ciência da Computação</i>. São Paulo: "
    "Pearson, 2013.",
    "ULJAREVIC, M.; HAMILTON, A. Recognition of emotions in autism: a formal meta-analysis. <i>Journal of Autism "
    "and Developmental Disorders</i>, v. 43, n. 7, p. 1517–1526, 2013.",
    "VIOLA, P.; JONES, M. Rapid object detection using a boosted cascade of simple features. In: <i>IEEE Conference "
    "on Computer Vision and Pattern Recognition (CVPR)</i>, 2001. p. I-511–I-518.",
    "VOSS, C. et al. Effect of wearable digital intervention for improving socialization in children with autism "
    "spectrum disorder: a randomized clinical trial. <i>JAMA Pediatrics</i>, v. 173, n. 5, p. 446–454, 2019.",
]


def referencias(lista: list[str]) -> list:
    return [h1("Referências")] + [p(r, "ref") for r in sorted(lista)]


__all__ = [n for n in dir() if not n.startswith("_")] + ["PageBreak", "Spacer", "KeepTogether", "cm"]
