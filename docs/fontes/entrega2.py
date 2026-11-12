"""Entrega 2 — Fase de Engenharia e Documentação Técnica (PDF).

    python docs/fontes/entrega2.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String  # noqa: E402
from reportlab.lib import colors  # noqa: E402
from reportlab.pdfbase.pdfmetrics import stringWidth  # noqa: E402

from comum import (AZUL, RAIZ, REFERENCIAS_BASE, KeepTogether, PageBreak, Spacer, capa, codigo,  # noqa: E402
                   construir, eq, figura, h1, h2, h3, itens, p, referencias, tabela)

# ---------------------------------------------------------------------------
# Diagramas vetoriais
# ---------------------------------------------------------------------------
TINTA = colors.HexColor("#2d343c")
CORES = {
    "entrada": colors.HexColor("#e8f0e4"),
    "proc": colors.HexColor("#e3ecf5"),
    "modelo": colors.HexColor("#f6ebdc"),
    "ui": colors.HexColor("#efe6f3"),
    "dado": colors.HexColor("#ffffff"),
    "cli": colors.HexColor("#eeeeee"),
}


def caixa(d: Drawing, x, y, w, h, titulo, linhas=(), cor="proc", tam=8.5):
    d.add(Rect(x, y, w, h, rx=5, ry=5, fillColor=CORES[cor], strokeColor=TINTA, strokeWidth=0.7))
    topo = y + h - 12
    d.add(String(x + w / 2, topo, titulo, fontName="Corpo-B", fontSize=tam + 0.5, fillColor=TINTA, textAnchor="middle"))
    for i, linha in enumerate(linhas):
        d.add(String(x + w / 2, topo - 11 * (i + 1), linha, fontName="Corpo", fontSize=tam - 0.5, fillColor=TINTA,
                     textAnchor="middle"))


def seta(d: Drawing, x1, y1, x2, y2, rotulo: str | None = None, lado: str = "acima"):
    d.add(Line(x1, y1, x2, y2, strokeColor=TINTA, strokeWidth=0.8))
    import math

    ang = math.atan2(y2 - y1, x2 - x1)
    a, l = 0.45, 6
    p1 = (x2 - l * math.cos(ang - a), y2 - l * math.sin(ang - a))
    p2 = (x2 - l * math.cos(ang + a), y2 - l * math.sin(ang + a))
    d.add(Polygon([x2, y2, *p1, *p2], fillColor=TINTA, strokeColor=TINTA, strokeWidth=0.5))
    if rotulo:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dy = 4 if lado == "acima" else -10
        d.add(String(mx, my + dy, rotulo, fontName="Corpo-I", fontSize=7.5, fillColor=TINTA, textAnchor="middle"))


def faixa(d: Drawing, x, y, w, h, rotulo, cor):
    d.add(Rect(x, y, w, h, fillColor=None, strokeColor=colors.HexColor("#9aa6b2"), strokeWidth=0.6,
               strokeDashArray=[3, 2]))
    d.add(String(x + 5, y + h - 11, rotulo, fontName="Corpo-B", fontSize=8.5, fillColor=AZUL))


def diagrama_arquitetura() -> Drawing:
    W, H = 455, 430
    d = Drawing(W, H)
    # Orquestração
    caixa(d, 120, 392, 215, 32, "main.py — interface de linha de comando",
          ["calibrar · camera · treinar · avaliar · imagem · demo"], "cli")
    # Entrada
    faixa(d, 2, 300, W - 4, 80, "1. Captura e dados", "entrada")
    caixa(d, 12, 306, 130, 56, "Webcam", ["cv2.VideoCapture", "640×480 BGR, ~30 fps"], "entrada")
    caixa(d, 162, 306, 130, 56, "Arquivo de imagem", ["cv2.imread", "(comandos imagem/demo)"], "entrada")
    caixa(d, 312, 306, 133, 56, "dataset.py", ["FER-2013 (pastas ou CSV)", "calibração pessoal (PNG)"], "entrada")
    # Processamento
    faixa(d, 2, 150, W - 4, 140, "2. Processamento visual (pipeline.py)", "proc")
    caixa(d, 12, 214, 100, 56, "Detecção", ["Viola-Jones (Haar)", "faces + olhos"])
    caixa(d, 122, 214, 100, 56, "algebra.py", ["cinza, convolução,", "M = T·S·R·T, warp"])
    caixa(d, 232, 214, 100, 56, "caracteristicas.py", ["equalização, Gauss,", "Sobel, HOG"])
    caixa(d, 342, 214, 103, 56, "recorrencia.py", ["imagem integral, CDF,", "EMA, flood fill"])
    caixa(d, 12, 158, 433, 46, "PipelineEmocoes.processar(quadro) → [ResultadoFace]",
          ["caixa, olhos, matriz M, face 48×48, probabilidades suavizadas P̂ₜ"])
    # Modelo
    faixa(d, 2, 74, W - 4, 66, "3. Modelo (modelo.py)", "modelo")
    caixa(d, 12, 80, 130, 44, "PCA", ["autovetores de C", "1764 → k dimensões"], "modelo")
    caixa(d, 162, 80, 130, 44, "Regressão softmax", ["Adam, pesos por classe", "7 probabilidades"], "modelo")
    caixa(d, 312, 80, 133, 44, "modelos/modelo.npz", ["μ, V, Λ, W, b, emoções"], "dado")
    # UI
    faixa(d, 2, 2, W - 4, 64, "4. Apresentação (interface.py)", "ui")
    caixa(d, 12, 8, 100, 42, "Reconhecer", ["pictograma + frase", "+ barras"], "ui")
    caixa(d, 122, 8, 100, 42, "Jogo", ["\"Imite a emoção\"", "reforço positivo"], "ui")
    caixa(d, 232, 8, 100, 42, "Detalhes (D)", ["face, HOG, matriz M"], "ui")
    caixa(d, 342, 8, 103, 42, "Pictogramas", ["ponto médio +", "flood fill"], "ui")
    # Setas principais
    seta(d, 227, 392, 227, 380)
    seta(d, 77, 306, 62, 270, "quadros")
    seta(d, 227, 306, 160, 270)
    seta(d, 378, 306, 285, 270, "imagens rotuladas", "abaixo")
    seta(d, 112, 242, 122, 242)
    seta(d, 222, 242, 232, 242)
    seta(d, 332, 242, 342, 242)
    seta(d, 142, 102, 162, 102)
    seta(d, 292, 102, 312, 102, "salvar")
    seta(d, 227, 158, 227, 124, "vetor HOG", "abaixo")
    seta(d, 227, 80, 227, 50, "P̂ₜ")
    return d


def diagrama_pipeline() -> Drawing:
    W, H = 455, 205
    d = Drawing(W, H)
    etapas = [
        ("Quadro", "640×480×3", "uint8 BGR"),
        ("Cinza", "y = Pw", "480×640 float"),
        ("Viola-Jones", "imagem integral", "caixas (x,y,w,h)"),
        ("Olhos", "Haar + geometria", "e, d ∈ ℝ²"),
        ("Alinhamento", "p = M⁻¹p'", "48×48 bilinear"),
        ("Pré-proc.", "CDF + Gauss 3×3", "48×48 em [0,1]"),
        ("HOG", "Sobel + integrais", "x ∈ ℝ¹⁷⁶⁴"),
        ("PCA", "z = Λ^-½Vᵀ(x−μ)", "z ∈ ℝᵏ"),
        ("Softmax", "softmax(Wᵀz+b)", "P ∈ Δ⁶"),
        ("EMA", "αP + (1−α)P̂", "P̂ₜ ∈ Δ⁶"),
    ]
    w, h, gap = 82, 58, 9.5
    for i, (t, l1, l2) in enumerate(etapas):
        lin, col = divmod(i, 5)
        x = 6 + col * (w + gap) if lin == 0 else 6 + (4 - col) * (w + gap)
        y = 130 if lin == 0 else 18
        cor = "entrada" if i == 0 else ("modelo" if i >= 7 else "proc")
        caixa(d, x, y, w, h, t, [l1, l2], cor, tam=8)
        if i < 4:
            seta(d, x + w, y + h / 2, x + w + gap, y + h / 2)
        elif i == 4:
            seta(d, x + w / 2, y, x + w / 2, 18 + h)
        elif i < 9:
            seta(d, x, y + h / 2, x - gap, y + h / 2)
    d.add(String(W / 2, 103, "Δ⁶ = conjunto dos vetores de probabilidade de 7 classes", fontName="Corpo-I",
                 fontSize=7.5, fillColor=TINTA, textAnchor="middle"))
    return d


def diagrama_treino() -> Drawing:
    W, H = 455, 92
    d = Drawing(W, H)
    caixas = [("Base rotulada", ["FER-2013 e/ou", "calibração"], "entrada"),
              ("montar_matriz", ["HOG + espelho F", "X ∈ ℝ^(2n×1764)"], "proc"),
              ("PCA.ajustar", ["C = XcᵀXc/(n−1)", "eigh, 95% var."], "modelo"),
              ("Softmax.ajustar", ["Adam, mini-lotes", "pesos ω_c"], "modelo"),
              ("salvar .npz", ["validação +", "matriz confusão"], "dado")]
    w, gap = 80, 13.5
    for i, (t, ls, c) in enumerate(caixas):
        x = 4 + i * (w + gap)
        caixa(d, x, 18, w, 58, t, ls, c, tam=8)
        if i < len(caixas) - 1:
            seta(d, x + w, 47, x + w + gap, 47)
    return d


def diagrama_estados() -> Drawing:
    W, H = 455, 175
    d = Drawing(W, H)
    caixa(d, 10, 105, 120, 50, "RECONHECER", ["mostra emoção do", "rosto principal"], "ui")
    caixa(d, 10, 15, 120, 50, "DETALHES", ["sobrepõe face, HOG", "e matriz M"], "ui")
    caixa(d, 190, 105, 110, 50, "JOGO: aguardando", ["alvo sorteado;", "P(alvo) < 0,5"], "ui")
    caixa(d, 330, 105, 115, 50, "JOGO: acertando", ["P(alvo) ≥ 0,5;", "barra enchendo"], "ui")
    caixa(d, 260, 15, 120, 50, "JOGO: comemorando", ["\"Muito bem!\"", "por 2 s"], "ui")
    seta(d, 130, 138, 190, 138, "tecla M")
    seta(d, 190, 122, 130, 122, "tecla M", "abaixo")
    seta(d, 60, 105, 60, 65, "D")
    seta(d, 80, 65, 80, 105, "D")
    seta(d, 300, 138, 330, 138)
    seta(d, 330, 122, 300, 122)
    d.add(String(315, 143, "≥0,5", fontName="Corpo-I", fontSize=7, fillColor=TINTA, textAnchor="middle"))
    d.add(String(315, 111, "<0,5", fontName="Corpo-I", fontSize=7, fillColor=TINTA, textAnchor="middle"))
    seta(d, 387, 105, 340, 65, "1,5 s contínuos")
    seta(d, 280, 65, 245, 105, "nova emoção", "abaixo")
    return d


def diagrama_box(desenho: Drawing, legenda: str) -> KeepTogether:
    from reportlab.platypus import Table, TableStyle

    t = Table([[desenho]], hAlign="CENTER")
    t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER")]))
    return KeepTogether([t, p(legenda, "legenda")])


# ---------------------------------------------------------------------------
H = []
H += capa("Fase de Engenharia e Documentação Técnica", "Entrega 2 — Documento Técnico", "12 de novembro de 2026")

H.append(h1("Sumário"))
for linha in ["1  Visão geral", "2  Requisitos", "3  Arquitetura do sistema", "4  Pipeline de captura e tratamento de imagens",
              "5  Fluxos de treino e de interação", "6  Pseudocódigo dos algoritmos centrais",
              "7  Especificação das bibliotecas", "8  Organização do código-fonte", "9  Plano de testes e evidências",
              "10  Como a IA processa a imagem", "11  Próximos passos", "Referências"]:
    H.append(p(linha, "corpo0"))
H.append(PageBreak())

# ---------------------------------------------------------------------------
H.append(h1("1  Visão geral"))
H.append(p(
    "Este documento descreve a engenharia do protótipo <i>Classificação de Emoções Faciais via IA</i>, cuja "
    "modelagem matemática foi apresentada na Entrega 1. O sistema é uma aplicação de desktop em Python que "
    "captura vídeo da webcam, detecta e alinha o rosto, extrai características HOG e classifica a expressão em "
    "uma de sete emoções básicas. O resultado é exibido em uma interface assistiva voltada a pessoas com TEA."))
H.append(p(
    "Princípio de projeto: toda operação matemática do pipeline é <b>implementada explicitamente com NumPy</b> "
    "(convolução, transformações homogêneas, interpolação, imagem integral, HOG, PCA e softmax). O OpenCV é usado "
    "para captura, janelas, desenho e para o detector Viola-Jones pré-treinado. As funções equivalentes do OpenCV "
    "servem como <i>oráculo</i> nos testes automatizados, o que comprova que as implementações próprias estão "
    "corretas."))

# ---------------------------------------------------------------------------
H.append(h1("2  Requisitos"))
H += tabela([
    ["ID", "Requisito funcional"],
    ["RF01", "Capturar vídeo da webcam e processar cada quadro em tempo real."],
    ["RF02", "Detectar faces e, quando possível, os dois olhos de cada face."],
    ["RF03", "Normalizar a face para 48×48 pixels por transformação afim baseada nos olhos (ou na caixa da face)."],
    ["RF04", "Classificar a face em raiva, nojo, medo, alegria, tristeza, surpresa ou neutro, com probabilidades."],
    ["RF05", "Exibir pictograma, palavra, frase literal e barras de probabilidade (modo Reconhecer)."],
    ["RF06", "Oferecer o jogo \"Imite a emoção\", com alvo sorteado e reforço positivo."],
    ["RF07", "Calibrar um modelo pessoal gravando exemplos das expressões do usuário."],
    ["RF08", "Treinar e avaliar o modelo com a base FER-2013, informando acurácia e matriz de confusão."],
    ["RF09", "Exportar as etapas matemáticas de uma foto (comando demo) e mostrar os cálculos ao vivo (tecla D)."],
], [1.6, 14.4], legenda="Tabela 1 — Requisitos funcionais.")
H.append(Spacer(1, 8))
H += tabela([
    ["ID", "Requisito não funcional"],
    ["RNF01", "Desempenho: no mínimo 15 quadros/s em notebook comum, sem GPU."],
    ["RNF02", "Privacidade (LGPD): processamento 100% local; nenhuma imagem é enviada pela rede; imagens de "
              "calibração ficam fora do controle de versão."],
    ["RNF03", "Acessibilidade: cores suaves e fixas, sem piscar; texto grande; rótulo estável (suavização "
              "temporal); \"Não tenho certeza\" quando a confiança for menor que 0,40."],
    ["RNF04", "Portabilidade: Windows, Linux e macOS, com Python 3.10+ e dependências instaláveis por pip."],
    ["RNF05", "Verificabilidade: cada implementação matemática própria tem teste automatizado contra uma "
              "referência."],
], [1.6, 14.4], legenda="Tabela 2 — Requisitos não funcionais.")

# ---------------------------------------------------------------------------
H.append(PageBreak())
H.append(h1("3  Arquitetura do sistema"))
H.append(p(
    "A arquitetura é organizada em quatro camadas, coordenadas pelo módulo <font name='Codigo'>main.py</font>. "
    "Cada camada depende apenas das inferiores. A camada de processamento não conhece a interface, o que permite "
    "reutilizar o mesmo pipeline na câmera, em fotos, no treino e nos testes."))
H.append(diagrama_box(diagrama_arquitetura(), "Figura 1 — Diagrama de arquitetura em camadas."))
H += itens([
    "<b>Captura e dados:</b> obtém quadros da webcam ou de arquivos e carrega bases rotuladas (FER-2013 em "
    "pastas ou CSV; pastas de calibração com nomes de emoção em português).",
    "<b>Processamento visual:</b> converte, detecta, alinha e descreve a face. Retorna objetos "
    "<font name='Codigo'>ResultadoFace</font> com todos os dados intermediários, usados também na tela de "
    "detalhes.",
    "<b>Modelo:</b> PCA e regressão softmax, com persistência em um único arquivo "
    "<font name='Codigo'>.npz</font> (sem <i>pickle</i>, por segurança).",
    "<b>Apresentação:</b> painel lateral, pictogramas, jogo e sobreposição didática.",
])

# ---------------------------------------------------------------------------
H.append(h1("4  Pipeline de captura e tratamento de imagens"))
H.append(diagrama_box(diagrama_pipeline(), "Figura 2 — Pipeline de inferência com as dimensões dos dados em cada etapa."))
H += tabela([
    ["Etapa", "Entrada → Saída", "Operação (Entrega 1)", "Função", "Custo"],
    ["1 Cinza", "H×W×3 → H×W", "y = Pw (eq. 1)", "algebra.para_cinza", "O(HW)"],
    ["2 Detecção", "H×W → caixas", "Viola-Jones; escalas sₖ = 1,1ᵏ (eq. 17)", "PipelineEmocoes.detectar_faces",
     "O(HW · n escalas)"],
    ["3 Olhos", "caixa → (e, d)", "Haar na metade superior; |θ| ≤ 30°; 0,25w ≤ ‖Δ‖ ≤ 0,65w",
     "PipelineEmocoes.localizar_olhos", "O(w²)"],
    ["4 Alinhamento", "H×W → 48×48", "M = T·S·R·T (eq. 8), inverso + bilinear (eq. 9)",
     "pipeline.matriz_alinhamento, algebra.transformar_imagem", "O(48²)"],
    ["5 Pré-processamento", "48×48 → 48×48", "equalização (eq. 6), Gauss 3×3 σ = 0,8 (eq. 3)",
     "caracteristicas.preparar_face", "O(48²)"],
    ["6 HOG", "48×48 → ℝ¹⁷⁶⁴", "Sobel (eq. 4–5), integrais por orientação (eq. 16), L2-Hys",
     "caracteristicas.hog", "O(9 · 48²)"],
    ["7 PCA", "ℝ¹⁷⁶⁴ → ℝᵏ", "z = Λ<super>−1/2</super>Vᵀ(x − μ) (eq. 11)", "PCA.transformar", "O(1764k)"],
    ["8 Softmax", "ℝᵏ → Δ⁶", "eq. 12", "RegressaoSoftmax.proba", "O(7k)"],
    ["9 Suavização", "Δ⁶ → Δ⁶", "P̂ₜ = αPₜ + (1−α)P̂ₜ₋₁ (eq. 18)", "SuavizadorExponencial.atualizar", "O(7)"],
], [2.3, 2.5, 4.9, 4.3, 2.0], legenda="Tabela 3 — Especificação das etapas do pipeline.")
H.append(Spacer(1, 6))
H.append(p(
    "<b>Decisões de projeto.</b> (i) Só a face principal (a maior) passa pela suavização temporal; as demais "
    "faces mostram a probabilidade instantânea. (ii) Se os olhos não forem encontrados ou falharem na validação "
    "geométrica, usa-se a matriz de recorte <i>M</i> = <i>T</i>(24, 24)·<i>S</i>(48/<i>w</i>)·<i>T</i>(−<b>c</b>) "
    "da caixa da face, sem rotação. (iii) A mesma função <font name='Codigo'>preparar_face</font> é usada no "
    "treino e na inferência, para garantir a mesma distribuição de entrada. (iv) Imagens do FER-2013 já são "
    "recortes 48×48 e entram diretamente na etapa 5."))
H.append(figura("pipeline_etapas.png", 14.0,
                "Figura 3 — Saídas reais das etapas 0 a 7, geradas por <font name='Codigo'>docs/fontes/figuras.py</font>. "
                "Foto: Eileen Collins, NASA (domínio público)."))

# ---------------------------------------------------------------------------
H.append(h1("5  Fluxos de treino e de interação"))
H.append(h2("5.1  Treino do modelo"))
H.append(diagrama_box(diagrama_treino(), "Figura 4 — Fluxo do comando treinar (e da etapa final de calibrar)."))
H.append(p(
    "O comando <font name='Codigo'>treinar</font> separa 10% das imagens para validação (permutação com semente "
    "fixa), extrai HOG das imagens de treino e das suas versões espelhadas pela matriz <i>F</i> = "
    "<i>T</i>(<i>W</i>−1, 0)·diag(−1, 1, 1), ajusta o PCA e a softmax e imprime a acurácia e a matriz de confusão "
    "da validação. O comando <font name='Codigo'>calibrar</font> grava 40 faces alinhadas por emoção em "
    "<font name='Codigo'>dados/calibracao/&lt;emoção&gt;/</font> e executa o mesmo fluxo, opcionalmente junto com "
    "o FER-2013 (<font name='Codigo'>--extra</font>)."))
H.append(KeepTogether([h2("5.2  Estados da interface"),
                       diagrama_box(diagrama_estados(), "Figura 5 — Diagrama de estados da interface assistiva.")]))
H.append(figura("pictogramas.png", 15.0,
                "Figura 6 — Pictogramas gerados em tempo de execução: contorno pelo algoritmo do ponto médio e "
                "preenchimento por flood fill."))

# ---------------------------------------------------------------------------
H.append(PageBreak())
H.append(h1("6  Pseudocódigo dos algoritmos centrais"))
H.append(p("Notação: matrizes indexadas a partir de 0; ← é atribuição; os nomes entre parênteses indicam a função "
           "correspondente no código-fonte."))
H.append(codigo("Algoritmo 1 — CONVOLUIR2D(I, K)   (algebra.convoluir2d)", """
entrada: I matriz H×W; K matriz (2r+1)×(2s+1)
K' ← K girada 180°                                   # convolução = correlação com K'
P  ← I estendida por reflexão: r linhas e s colunas em cada borda
para y ← 0 até H−1:
    para x ← 0 até W−1:
        janela ← P[y : y+2r+1, x : x+2s+1]
        R[y, x] ← soma( janela * K' )   # produto elemento a elemento (Frobenius)
retorna R                       # no código: sliding_window_view + einsum
"""))
H.append(codigo("Algoritmo 2 — MATRIZ_ALINHAMENTO(e, d, L)   (pipeline.matriz_alinhamento)", """
Δ ← d − e
θ ← atan2(Δy, Δx)
s ← 0,40 · L / ‖Δ‖
c ← (e + d) / 2
c' ← (L/2, 0,37 · L)
retorna T(c') · S(s) · R(−θ) · T(−c)                 # produto de matrizes 3×3
"""))
H.append(codigo("Algoritmo 3 — TRANSFORMAR_IMAGEM(I, M, L, A)   (algebra.transformar_imagem)", """
M_inv ← inversa(M)                                   # det M = s² > 0
para cada pixel de destino (x', y') em [0, L) × [0, A):
    (x, y, w) ← M_inv · (x', y', 1)ᵀ ;  x ← x/w ;  y ← y/w
    x0 ← piso(x) ; y0 ← piso(y) ; a ← x − x0 ; b ← y − y0
    se (x0, y0) fora da imagem estendida: J[y', x'] ← 0
    senão: J[y', x'] ← (1−a)(1−b)·I[y0,x0] + a(1−b)·I[y0,x0+1]
                     + (1−a)b·I[y0+1,x0] + ab·I[y0+1,x0+1]
retorna J
"""))
H.append(codigo("Algoritmo 4 — IMAGEM_INTEGRAL(I)   (recorrencia.imagem_integral_recorrencia)", """
S ← matriz (H+1)×(W+1) de zeros                       # caso base: linha 0 e coluna 0
para y ← 1 até H:
    para x ← 1 até W:
        S[y,x] ← I[y−1,x−1] + S[y−1,x] + S[y,x−1] − S[y−1,x−1]
retorna S

SOMA_RETANGULO(S, y0, x0, y1, x1):
    retorna S[y1,x1] − S[y0,x1] − S[y1,x0] + S[y0,x0]   # O(1)
"""))
H.append(codigo("Algoritmo 5 — HOG(F)   (caracteristicas.hog)", """
entrada: face F 48×48 pré-processada; célula c = 6; B = 9 intervalos
Gx ← CONVOLUIR2D(F, Sobel_x) ; Gy ← CONVOLUIR2D(F, Sobel_y)
mag ← sqrt(Gx² + Gy²) ; θ ← atan2(Gy, Gx) mod π
pos ← θ / (π/B) − 0,5 ; b0 ← piso(pos) mod B ; b1 ← (b0+1) mod B ; f ← pos − piso(pos)
para k ← 0 até B−1:                                  # um canal de votos por orientação
    V_k ← mag · ((1−f)·[b0 = k] + f·[b1 = k])
    S_k ← IMAGEM_INTEGRAL(V_k)
para cada célula (i, j) e cada k:
    hist[i,j,k] ← SOMA_RETANGULO(S_k, c·i, c·j, c·(i+1), c·(j+1))
para cada bloco 2×2 de células (7×7 blocos):
    v ← concatena os 4 histogramas (36 valores)
    v ← v / ‖v‖ ; v ← min(v, 0,2) ; v ← v / ‖v‖          # L2-Hys
retorna concatenação dos blocos                      # 7·7·36 = 1764 valores
"""))
H.append(codigo("Algoritmo 6 — PCA_AJUSTAR(X, 95%)   (modelo.PCA.ajustar)", """
μ ← média das linhas de X ; Xc ← X − μ
C ← Xcᵀ · Xc / (n − 1)                               # covariância d×d, simétrica
(λ, V) ← autovalores/autovetores de C (eigh), em ordem decrescente de λ
k ← menor índice com Σ_{i≤k} λi / Σ λi ≥ 0,95
guarda μ, V[:, :k], λ[:k]
TRANSFORMAR(x): retorna (x − μ) · V_k / sqrt(λ_k)     # branqueamento
"""))
H.append(codigo("Algoritmo 7 — TREINAR_SOFTMAX(Z, y)   (modelo.RegressaoSoftmax.ajustar)", """
W ← N(0; 0,01) de tamanho k×K ; b ← 0 ; ω_c ← n / (K · n_c)
para época ← 1 até E:
    para cada mini-lote (Zb, Yb) de 256 amostras embaralhadas:
        P ← softmax(Zb·W + b)          # por linha, subtraindo o máximo
        G ← diag(ω_y) · (P − Yb) / |lote|
        gradW ← Zbᵀ · G + λ·W ;  gradb ← soma das linhas de G
        W, b ← passo de Adam(gradW, gradb, taxa = 0,01)
retorna W, b
"""))
H.append(codigo("Algoritmo 8 — PROCESSAR_QUADRO(Q)   (pipeline.PipelineEmocoes.processar)", """
I ← para_cinza(Q)
faces ← Viola-Jones(I), ordenadas por área decrescente
se faces vazio: suavizador.reiniciar() ; retorna []
para i, caixa em faces[0..2]:
    olhos ← localizar_olhos(I, caixa)
    M ← olhos ? MATRIZ_ALINHAMENTO(olhos) : matriz_recorte(caixa)
    F ← TRANSFORMAR_IMAGEM(I, M, 48, 48)
    P ← softmax( PCA( HOG( preparar_face(F) ) ) )
    se i = 0: P ← α·P + (1−α)·P_anterior               # suavização exponencial
    resultado[i] ← (caixa, olhos, M, F, P)
retorna resultado
"""))
H.append(codigo("Algoritmo 9 — LAÇO PRINCIPAL E JOGO   (main.laco_camera, interface.JogoImitar)", """
modo ← RECONHECER
repita:
    Q ← espelho(câmera.ler()) ; R ← PROCESSAR_QUADRO(Q)
    se modo = JOGO:
        p ← R[0].P[alvo] (ou 0 sem rosto)
        se p ≥ 0,5: progresso ← (agora − início) / 1,5 s
                     se progresso ≥ 1: acertos++ ; comemora 2 s ; sorteia novo alvo
        senão: início ← agora ; progresso ← 0
        painel ← painel_jogo(alvo, progresso, acertos)
    senão:
        se R[0].confiança < 0,40: painel ← "Não tenho certeza"
        senão: painel ← pictograma(R[0].emoção) + frase + barras
    exibe [Q com caixas | painel] ; trata teclas M, D, P, Q
"""))
H.append(codigo("Algoritmo 10 — PICTOGRAMA(emoção)   (interface.pictograma)", """
tela ← fundo bege 160×160
para (x, y) em PONTO_MEDIO(80, 80, 67):              # p0 = 1 − r ; p += 2x+1 (−2y)
    pinta (x, y) com cor do contorno
tela ← FLOOD_FILL(tela, semente = (80, 80), cor = cor da emoção)   # pilha explícita
desenha olhos, sobrancelhas e boca conforme a emoção
retorna tela
"""))

# ---------------------------------------------------------------------------
H.append(h1("7  Especificação das bibliotecas"))
H.append(p(
    "Todas as bibliotecas são livres e instaláveis por <font name='Codigo'>pip install -r requirements.txt</font>. "
    "Conforme as diretrizes do projeto, a tabela abaixo documenta os cálculos matemáticos realizados pelas "
    "funções de terceiros usadas no caminho de produção."))
H += tabela([
    ["Biblioteca (versão)", "Licença", "Uso no projeto", "Matemática subjacente documentada"],
    ["NumPy (≥ 1.26; testado 2.5)", "BSD-3", "Toda a matemática própria: matrizes, einsum, cumsum, "
     "linalg.eigh, linalg.inv", "eigh: decomposição espectral de matriz simétrica (LAPACK syevd); "
     "inv: eliminação gaussiana com pivotamento (LU)."],
    ["OpenCV, opencv-python (4.x; testado 4.14)", "Apache 2.0", "VideoCapture, CascadeClassifier.detectMultiScale, "
     "resize (INTER_AREA), imshow/waitKey, primitivas de desenho, imread/imwrite",
     "detectMultiScale: janelas 24×24 em escalas 1,1ᵏ; cada característica de Haar é uma diferença de somas "
     "de retângulos calculada pela imagem integral; estágios em cascata treinados por AdaBoost rejeitam cedo "
     "as janelas sem face. resize INTER_AREA: cada pixel de saída é a média ponderada pela área de sobreposição "
     "dos pixels de entrada (usado só para levar recortes do FER/calibração a 48×48)."],
    ["Pillow (≥ 10.1)", "MIT-CMU", "Texto acentuado na interface", "Rasterização de fontes TrueType (FreeType)."],
    ["pytest (≥ 8)", "MIT", "Testes automatizados", "—"],
    ["ReportLab, Matplotlib, pypdfium2", "BSD", "Somente para gerar e revisar estes relatórios", "—"],
], [3.4, 1.8, 4.6, 6.2], legenda="Tabela 4 — Bibliotecas adotadas.")
H.append(Spacer(1, 6))
H.append(p(
    "<b>Observação sobre a versão do OpenCV.</b> A série 5.x do pacote <font name='Codigo'>opencv-python</font> "
    "não inclui os arquivos <font name='Codigo'>haarcascade_*.xml</font>, o que foi verificado durante o "
    "desenvolvimento. Por isso o <font name='Codigo'>requirements.txt</font> fixa "
    "<font name='Codigo'>opencv-python&gt;=4.9,&lt;5</font>."))
H.append(p(
    "<b>Funções do OpenCV usadas apenas como referência (testes).</b> cvtColor, filter2D, Sobel, GaussianBlur, "
    "equalizeHist, warpAffine, integral e floodFill. Nenhuma delas é chamada no pipeline de produção, onde as "
    "implementações próprias as substituem."))
H.append(p(
    "<b>O detector de faces.</b> O <font name='Codigo'>detectMultiScale</font> é a única função de IA de terceiros "
    "no caminho de produção, e é usado em tempo real por ser compilado em C++. Para explicar o que ele faz, o "
    "projeto <b>reimplementou a mesma inferência em NumPy</b> (<font name='Codigo'>emocoes/viola_jones.py</font>), "
    "lendo o modelo treinado do próprio OpenCV. As duas versões encontram o mesmo rosto (Seção 10)."))

# ---------------------------------------------------------------------------
H.append(h1("8  Organização do código-fonte"))
H += tabela([
    ["Arquivo", "Responsabilidade", "Principais elementos"],
    ["main.py", "Linha de comando e laço da câmera", "calibrar, camera, treinar, avaliar, imagem, demo, explicar"],
    ["emocoes/viola_jones.py", "Detector de faces explicado", "CascataHaar (lê o modelo XML), avaliar_janelas, "
     "detectar, explicar_janela, desenhar_caracteristicas"],
    ["emocoes/config.py", "Constantes do sistema", "EMOCOES, FRASES, CORES_BGR, parâmetros do HOG e da suavização"],
    ["emocoes/algebra.py", "Álgebra Linear aplicada", "para_cinza, convoluir2d, kernel_gaussiano, SOBEL_X/Y, "
     "equalizar_histograma, translacao, rotacao, escala, reflexao_horizontal, transformar_imagem"],
    ["emocoes/recorrencia.py", "Algoritmos recorrentes", "histograma_acumulado, imagem_integral, soma_retangulo, "
     "SuavizadorExponencial, escalas_deteccao, flood_fill, circulo_ponto_medio"],
    ["emocoes/caracteristicas.py", "Pré-processamento e descritor", "preparar_face, histogramas_celulas, hog, "
     "visualizar_hog"],
    ["emocoes/modelo.py", "Aprendizado", "PCA, RegressaoSoftmax, ModeloEmocoes (salvar/carregar .npz), "
     "matriz_confusao"],
    ["emocoes/dataset.py", "Leitura de bases", "carregar_pasta, carregar_csv_fer, espelhar, montar_matriz"],
    ["emocoes/pipeline.py", "Orquestração da visão", "ResultadoFace, matriz_alinhamento, matriz_recorte, "
     "PipelineEmocoes"],
    ["emocoes/interface.py", "Interface assistiva", "pictograma, painel_reconhecer, JogoImitar, painel_detalhes"],
    ["tests/", "34 testes automatizados", "test_algebra, test_recorrencia, test_modelo, test_pipeline, "
     "test_viola_jones"],
    ["docs/fontes/", "Geração dos relatórios", "figuras.py, entrega1.py, entrega2.py"],
], [3.7, 3.9, 8.4], legenda="Tabela 5 — Módulos do repositório.")

# ---------------------------------------------------------------------------
H.append(h1("9  Plano de testes e evidências"))
H.append(p(
    "A estratégia de verificação compara cada implementação própria com uma referência independente: a função "
    "equivalente do OpenCV, a fórmula fechada demonstrada na Entrega 1 ou uma derivada numérica. Os testes não "
    "precisam de câmera e rodam em cerca de 5 segundos com <font name='Codigo'>python -m pytest -q</font>."))
H += tabela([
    ["Grupo", "O que é verificado", "Referência", "Resultado"],
    ["Álgebra (10)", "cinza; convolução 5×5 aleatória; Sobel; Gauss (soma 1, posto 1, simetria); equalização; "
     "R(a)R(b) = R(a+b), RᵀR = I, T⁻¹, det S, F² = I; warp afim; espelhamento; olhos levados ao destino",
     "cv2.cvtColor, filter2D, Sobel, GaussianBlur, equalizeHist, warpAffine; Proposição 3", "passou"],
    ["Recorrências (7)", "CDF; imagem integral (laço, vetorizada, OpenCV); soma de retângulo; EMA (forma fechada "
     "e soma 1); escalas; flood fill recursivo = iterativo = OpenCV; ponto médio (distância e 8 simetrias)",
     "Teoremas 1–8; cv2.integral, cv2.floodFill", "passou"],
    ["Modelo (8)", "dimensão e invariância do HOG; orientação dominante; integrais × soma direta; softmax "
     "estável; PCA ortonormal e branqueado; gradiente analítico × diferenças finitas; treino ponta a ponta "
     "(acurácia &gt; 90% em dados sintéticos) e persistência; pesos por classe", "Proposição 5; eq. 14",
     "passou"],
    ["Pipeline e interface (3)", "quadro sem rosto; alinhamento por caixa; pictogramas preenchidos com a cor "
     "correta; painéis", "—", "passou"],
    ["Viola-Jones (6)", "modelo lido (25 estágios, 2913 classificadores); característica por imagem integral = "
     "soma direta; normalização = desvio-padrão; janela lisa rejeitada cedo; mesmo rosto que o OpenCV (IoU &gt; "
     "0,9) e janela do rosto aprovada nos 25 estágios; agrupamento", "cv2.CascadeClassifier; Corolário 1",
     "passou"],
], [2.6, 7.4, 3.8, 2.2], legenda="Tabela 6 — Plano de testes (34 testes; execução: 34 aprovados).")
H.append(Spacer(1, 6))
H.append(h3("Testes de integração realizados"))
H += itens([
    "<b>Foto real</b> (Figura 3): a face e os dois olhos foram detectados. A matriz <i>M</i> calculada pelo "
    "protótipo coincide com o cálculo manual da Entrega 1, Seção 8.",
    "<b>Laço da câmera</b> com câmera simulada (52 quadros), alternando os modos Reconhecer, Jogo e Detalhes: "
    "sem erros, com cerca de 20 quadros/s medidos no notebook de desenvolvimento, incluindo a renderização da "
    "interface.",
    "<b>Comandos treinar e imagem</b> com uma base sintética de 90 imagens: o fluxo completo de treino, a "
    "validação, o salvamento do modelo, o carregamento e a classificação funcionaram.",
])
H.append(figura("tela_reconhecer.png", 14.5,
                "Figura 7 — Modo Reconhecer com a sobreposição de detalhes (tecla D): face alinhada, face "
                "pré-processada, HOG e matriz M do quadro. As probabilidades são ilustrativas, pois o modelo "
                "FER-2013 será treinado na Entrega 3."))
H.append(figura("tela_jogo.png", 14.5, "Figura 8 — Modo Jogo \"Imite a emoção\", com a barra de progresso do acerto."))

# ---------------------------------------------------------------------------
H.append(PageBreak())
H.append(h1("10  Como a IA processa a imagem"))
H.append(p(
    "O sistema usa inteligência artificial em dois pontos: para <b>encontrar o rosto</b> na imagem e para "
    "<b>decidir a emoção</b>. Nos dois casos, a IA é um conjunto de parâmetros numéricos aprendidos a partir de "
    "exemplos e aplicados por operações matemáticas fixas. Esta seção mostra quais são esses parâmetros, como "
    "cada decisão é calculada e os números reais que o protótipo produz para a foto da Figura 3. Os valores "
    "podem ser reproduzidos com <font name='Codigo'>python main.py explicar foto.jpg</font>."))
H += tabela([
    ["Componente", "Técnica", "Quem treinou", "O que foi aprendido", "Como explicamos"],
    ["Detector de faces", "Cascata de classificadores (Viola-Jones, AdaBoost)", "Autores do OpenCV, com milhares de "
     "rostos e não rostos", "Retângulos, pesos, limiares e votos de 2913 classificadores fracos em 25 estágios",
     "Inferência reimplementada em NumPy; Seção 10.1"],
    ["Detector de olhos", "Mesma técnica", "Autores do OpenCV", "Idem, para olhos", "Mesmo princípio da 10.1"],
    ["Classificador de emoções", "PCA + regressão softmax", "A equipe (FER-2013 e calibração)",
     "μ, V, Λ (PCA) e W, b (softmax)", "Entrega 1, seções 6.6 e 6.7; Seção 10.2"],
], [2.6, 3.2, 3.0, 4.0, 3.2], legenda="Tabela 7 — Onde há IA no sistema.")

H.append(h2("10.1  Detector de faces Viola-Jones, passo a passo"))
H.append(p(
    "O modelo treinado é o arquivo <font name='Codigo'>haarcascade_frontalface_default.xml</font>, que acompanha "
    "o OpenCV. Ele descreve um classificador para janelas de 24×24 pixels, organizado em <b>25 estágios</b> com "
    "<b>2.913 classificadores fracos</b> no total (9 no primeiro estágio e 200 no último). Para decidir se uma "
    "janela <i>J</i> contém um rosto, a IA executa as etapas abaixo (VIOLA; JONES, 2001; 2004)."))
H.append(h3("1. Característica de Haar"))
H.append(p(
    "Cada característica é formada por 2 ou 3 retângulos <i>r</i> com pesos <i>w<sub>r</sub></i> (no modelo, "
    "−1 para o retângulo maior e +2 ou +3 para o menor):"))
H.append(eq("<i>f<sub>j</sub></i>(<i>J</i>) = Σ<sub><i>r</i></sub> <i>w<sub>r</sub></i> · soma(<i>J</i>, <i>r</i>)", "21"))
H.append(p(
    "Cada soma de retângulo sai da imagem integral com 4 acessos (Corolário 1 da Entrega 1). Por isso uma "
    "característica custa o mesmo para qualquer tamanho de retângulo. Na Figura 9, a primeira característica "
    "compara a faixa dos olhos (mais escura) com a faixa da testa e das bochechas (mais clara).", "corpo0"))
H.append(figura("haar_caracteristicas.png", 15.5,
                "Figura 9 — As 4 primeiras características do estágio 1 sobre o rosto detectado, reduzido a 24×24. "
                "Em azul, os retângulos de peso −1; em laranja, os de peso positivo."))
H.append(h3("2. Normalização pelo contraste"))
H.append(p(
    "Para que a decisão não dependa da iluminação, o valor é dividido pelo desvio-padrão da janela, calculado "
    "com uma segunda imagem integral, a dos quadrados dos pixels (região interna 22×22, <i>A</i> = 484 pixels):"))
H.append(eq("σ<sub><i>J</i></sub> = ( <i>A</i> · Σ<i>x</i><super>2</super> − (Σ<i>x</i>)<super>2</super> )"
            "<super>1/2</super>,     <i>g<sub>j</sub></i> = <i>f<sub>j</sub></i> / σ<sub><i>J</i></sub>", "22"))
H.append(h3("3. Classificador fraco"))
H.append(p(
    "Cada classificador fraco é um \"toco\" de árvore de decisão: compara a característica normalizada com um "
    "limiar aprendido θ<sub><i>j</i></sub> e devolve um de dois votos aprendidos:"))
H.append(eq("<i>h<sub>j</sub></i>(<i>J</i>) = <i>a<sub>j</sub></i>, se <i>g<sub>j</sub></i>(<i>J</i>) &lt; "
            "θ<sub><i>j</i></sub>;     <i>h<sub>j</sub></i>(<i>J</i>) = <i>b<sub>j</sub></i>, caso contrário", "23"))
H.append(p(
    "Exemplo do modelo: o primeiro classificador do estágio 1 usa θ = −0,0315, <i>a</i> = 2,088 e "
    "<i>b</i> = −2,217.", "corpo0"))
H.append(h3("4. Estágio (combinação por AdaBoost)"))
H.append(p("Os votos dos classificadores do estágio <i>k</i> são somados e comparados com o limiar do estágio:"))
H.append(eq("<i>H<sub>k</sub></i>(<i>J</i>) = Σ<sub><i>j</i> ∈ estágio <i>k</i></sub> <i>h<sub>j</sub></i>(<i>J</i>);"
            "     a janela segue se <i>H<sub>k</sub></i>(<i>J</i>) ≥ <i>T<sub>k</sub></i>", "24"))
H.append(p(
    "No treino, o AdaBoost (FREUND; SCHAPIRE, 1997) escolhe as características uma de cada vez. A cada rodada "
    "<i>t</i>, ele pega a característica e o limiar com menor erro ponderado ε<sub><i>t</i></sub>, dá a ela um "
    "peso de voto α<sub><i>t</i></sub> = ½ ln((1 − ε<sub><i>t</i></sub>)/ε<sub><i>t</i></sub>) e aumenta o peso "
    "dos exemplos que ela errou (<i>w<sub>i</sub></i> ← <i>w<sub>i</sub></i> · e<super>−α<sub><i>t</i></sub> "
    "<i>y<sub>i</sub></i> <i>h<sub>t</sub></i>(<i>x<sub>i</sub></i>)</super>, depois normalizados). Assim, a "
    "rodada seguinte se concentra nos casos difíceis. O modelo do OpenCV usa uma variante em que cada folha "
    "guarda diretamente um voto real (<i>a<sub>j</sub></i>, <i>b<sub>j</sub></i>).", "corpo0"))
H.append(h3("5. Cascata"))
H.append(p(
    "Uma janela só é declarada rosto se passar nos 25 estágios, e é descartada no primeiro em que falhar. Se o "
    "estágio <i>k</i> aprova uma fração <i>d<sub>k</sub></i> dos rostos e <i>f<sub>k</sub></i> do fundo, a "
    "cascata inteira tem"))
H.append(eq("<i>D</i> = Π<sub><i>k</i>=1</sub><super>25</super> <i>d<sub>k</sub></i>,     "
            "<i>F</i> = Π<sub><i>k</i>=1</sub><super>25</super> <i>f<sub>k</sub></i>", "25"))
H.append(p(
    "Com as metas típicas do treino de cascatas no OpenCV (<i>d<sub>k</sub></i> ≥ 0,995 e <i>f<sub>k</sub></i> ≤ 0,5), "
    "isso dá <i>D</i> ≥ 0,995<super>25</super> ≈ 0,88 e <i>F</i> ≤ 0,5<super>25</super> ≈ 3·10<super>−8</super>. "
    "Cada estágio é fraco, mas o produto é muito seletivo. E como os primeiros estágios são baratos, a maioria das "
    "janelas sai cedo.", "corpo0"))
H.append(h3("6. Varredura e agrupamento"))
H.append(p(
    "A janela percorre a imagem em todas as posições (passo de 2 pixels, ou 1 nas escalas maiores que 2) e em "
    "escalas <i>s<sub>k</sub></i> = 1,1<super><i>k</i></super> (Teorema 3 da Entrega 1). A imagem é reduzida pela "
    "matriz <i>T</i>(−½)·<i>S</i>(1/<i>s</i>)·<i>T</i>(½) e interpolação bilinear. As janelas aprovadas que se "
    "sobrepõem são agrupadas, e um grupo só vira detecção se tiver mais de 5 membros."))
H.append(h3("Números reais para a foto da Figura 3"))
H += tabela([
    ["Medida", "Valor"],
    ["Escalas varridas (rosto mínimo de 64 pixels)", "21, de 2,85 a 19,19"],
    ["Janelas avaliadas", "112.046"],
    ["Eliminadas no estágio 1", "54.780 (48,9%)"],
    ["Chegam ao estágio 6", "5.889 (5,3%)"],
    ["Aprovadas nos 25 estágios", "49, agrupadas em 1 rosto com 44 vizinhos"],
    ["Classificadores fracos calculados", "5.269.839 (sem a cascata seriam 326.389.998, ou seja, 1,6%)"],
    ["Rosto encontrado (nossa versão / OpenCV)", "(176, 66, 96, 96) / (176, 66, 96, 96)"],
    ["Janela do rosto, estágio 1", "H<sub>1</sub> = 7,17 ≥ T<sub>1</sub> = −5,04: aprovada"],
    ["Janela de fundo ao lado do rosto, estágio 1", "H<sub>1</sub> = −6,66 &lt; T<sub>1</sub> = −5,04: eliminada"],
], [8.0, 8.0], legenda="Tabela 8 — Execução da cascata reimplementada em NumPy (cerca de 2 s; o OpenCV em C++ leva "
                       "alguns milissegundos).")
H.append(figura("haar_funil.png", 16.0,
                "Figura 10 — Esquerda: janelas que entram em cada estágio (escala logarítmica). Direita: soma dos "
                "votos H<sub>k</sub> da janela do rosto em cada estágio, sempre acima do limiar T<sub>k</sub>; a "
                "janela de fundo é eliminada no estágio 1."))
H.append(codigo("Algoritmo 11 — AVALIAR_CASCATA(J)   (viola_jones.avaliar_janelas)", """
S ← IMAGEM_INTEGRAL(J) ; S2 ← IMAGEM_INTEGRAL(J²)
σ ← sqrt(484 · soma22(S2) − soma22(S)²)              # região interna 22×22
para k ← 1 até 25:
    H ← 0
    para cada classificador fraco (j, θ, a, b) do estágio k:
        f ← Σ_r w_r · SOMA_RETANGULO(S, r) / σ        # característica de Haar
        H ← H + (a se f < θ, senão b)
    se H < T_k: retorna "não é rosto" (eliminada no estágio k)
retorna "rosto"
"""))

H.append(h2("10.2  Classificador de emoções: como a decisão é calculada"))
H.append(p(
    "Esta é a parte de IA treinada pela própria equipe. O <b>treino</b> ajusta os parâmetros para errar pouco nos "
    "exemplos rotulados. O PCA calcula μ, <b>V</b> e <b>Λ</b> pela decomposição espectral da covariância, e a "
    "softmax ajusta <b>W</b> e <b>b</b> por gradiente descendente com Adam, que minimiza a entropia cruzada "
    "(Entrega 1, eq. 13–14; Algoritmos 6 e 7). A <b>inferência</b> é só a aplicação dessas contas fixas à face "
    "nova:"))
H.append(eq("<b>x</b> = HOG(face) ∈ ℝ<super>1764</super>   →   <b>z</b> = <b>Λ</b><super>−1/2</super><b>V</b>"
            "<super>T</super>(<b>x</b> − μ) ∈ ℝ<super><i>k</i></super>", "26"))
H.append(eq("<i>s<sub>c</sub></i> = <b>z</b><super>T</super><b>W</b><sub><i>c</i></sub> + <i>b<sub>c</sub></i>"
            "   →   <i>P<sub>c</sub></i> = e<super><i>s<sub>c</sub></i></super> / "
            "Σ<sub><i>j</i></sub> e<super><i>s<sub>j</sub></i></super>", "27"))
H.append(p(
    "Exemplo real: a face da Figura 3 classificada pelo modelo calibrado da equipe (6 emoções; PCA com 55 "
    "componentes, que retêm 95% da variância):", "corpo0"))
H += tabela([
    ["Emoção", "Escore s_c", "e^(s_c − máx)", "Probabilidade"],
    ["alegria", "1,794", "1,000", "49,1%"],
    ["neutro", "1,131", "0,515", "25,3%"],
    ["medo", "0,461", "0,264", "13,0%"],
    ["tristeza", "0,129", "0,189", "9,3%"],
    ["raiva", "−1,241", "0,048", "2,4%"],
    ["surpresa", "−2,147", "0,019", "1,0%"],
], [4.0, 4.0, 4.0, 4.0], legenda="Tabela 9 — Escores e probabilidades calculados pelo comando explicar.")
H.append(p(
    "A soma da coluna e<super><i>s</i></super> é 2,036, e cada probabilidade é a razão entre o valor da linha e "
    "essa soma (1,000/2,036 = 49,1%). A decisão é \"alegria\". Como 49,1% está acima do limiar de 40%, a interface "
    "mostra o rótulo; abaixo de 40% ela mostraria \"Não tenho certeza\"."))
H.append(h2("10.3  Limites da IA"))
H += itens([
    "O detector foi treinado com rostos frontais: rosto de perfil, muito inclinado ou com pouca luz pode não ser "
    "encontrado.",
    "O classificador vê apenas a forma dos contornos (HOG) de uma face de 48×48 pixels. Ele não entende contexto "
    "nem tom de voz.",
    "As probabilidades medem a confiança do modelo, não a certeza sobre o que a pessoa sente. No FER-2013, até "
    "pessoas concordam em apenas cerca de 65% dos casos (GOODFELLOW et al., 2013).",
])

# ---------------------------------------------------------------------------
H.append(h1("11  Próximos passos (Entrega 3)"))
H += itens([
    "Treinar o modelo geral com o FER-2013 e registrar a acurácia de teste e a matriz de confusão por classe.",
    "Ajustar os hiperparâmetros (número de épocas, λ, variância retida no PCA, limiar de confiança) com base na "
    "validação.",
    "Testar com a webcam em diferentes condições de iluminação e distância e medir a taxa de quadros real.",
    "Fazer sessões de calibração com voluntários da equipe e comparar o modelo pessoal com o modelo geral.",
    "Organizar o repositório final e gravar a demonstração.",
])

H += referencias(REFERENCIAS_BASE + [
    "FREUND, Y.; SCHAPIRE, R. E. A decision-theoretic generalization of on-line learning and an application to "
    "boosting. <i>Journal of Computer and System Sciences</i>, v. 55, n. 1, p. 119–139, 1997.",
    "VIOLA, P.; JONES, M. J. Robust real-time face detection. <i>International Journal of Computer Vision</i>, "
    "v. 57, n. 2, p. 137–154, 2004.",
])

if __name__ == "__main__":
    destino = RAIZ / "docs" / "Entrega2_Documento_Tecnico.pdf"
    construir(destino, H, "Projeto A3 — Entrega 2: Documento Técnico")
    print(f"PDF gerado: {destino}")
