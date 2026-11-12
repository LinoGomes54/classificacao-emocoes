"""Entrega 1 — Fase de Modelagem e Definição Teórica (PDF).

    python docs/fontes/entrega1.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from comum import (RAIZ, REFERENCIAS_BASE, KeepTogether, Matriz, PageBreak, Spacer, capa, construir,  # noqa: E402
                   eq, eq_matrizes, figura, h1, h2, h3, itens, p, prova, referencias, tabela, teorema)

H = []
H += capa("Fase de Modelagem e Definição Teórica", "Entrega 1 — Relatório de Modelagem", "29 de outubro de 2026")

# ---------------------------------------------------------------------------
H.append(h1("Sumário"))
for linha in [
    "1  Introdução",
    "2  Situação-problema",
    "3  Justificativa de relevância",
    "4  Objetivos",
    "5  Levantamento das técnicas de processamento visual",
    "6  Modelo matemático I — Álgebra Linear",
    "7  Modelo matemático II — Indução Matemática e Relações de Recorrência",
    "8  Exemplo numérico completo",
    "9  Planejamento das próximas entregas",
    "Referências",
]:
    H.append(p(linha, "corpo0"))
H.append(PageBreak())

# ---------------------------------------------------------------------------
H.append(h1("1  Introdução"))
H.append(p(
    "Este relatório apresenta a fase de modelagem do projeto <i>Classificação de Emoções Faciais via IA: "
    "Tecnologia Assistiva para o Transtorno do Espectro Autista</i>. O objetivo é construir uma aplicação que "
    "capture o rosto de uma pessoa pela webcam, reconheça a emoção básica que ela expressa (raiva, nojo, medo, "
    "alegria, tristeza, surpresa ou neutro) e comunique o resultado de forma visual, literal e calma, como apoio a "
    "pessoas no Transtorno do Espectro Autista (TEA) que têm dificuldade em interpretar expressões faciais."))
H.append(p(
    "Conforme as diretrizes do Projeto A3, a solução integra técnicas de visão computacional aos dois pilares da "
    "matemática computacional da disciplina. Na <b>Álgebra Linear</b>, a imagem é tratada como matriz; os "
    "filtros espaciais são convoluções; o alinhamento do rosto é uma composição de transformações em coordenadas "
    "homogêneas; e o classificador opera com projeções em autovetores e produtos matriciais. Em <b>Indução "
    "Matemática e Relações de Recorrência</b>, a imagem integral, o histograma acumulado, a suavização temporal "
    "das probabilidades, as escalas do detector, o preenchimento por inundação (<i>flood fill</i>) e a "
    "rasterização da circunferência são definidos por recorrência e têm suas propriedades demonstradas por indução."))

# ---------------------------------------------------------------------------
H.append(h1("2  Situação-problema"))
H.append(p(
    "O TEA é uma condição do neurodesenvolvimento caracterizada por déficits persistentes na comunicação e na "
    "interação social, incluindo dificuldades nos comportamentos comunicativos não verbais, como o contato visual, "
    "os gestos e as expressões faciais, além de padrões restritos e repetitivos de comportamento (APA, 2023). "
    "Revisões e metanálises indicam que pessoas no espectro tendem a apresentar desempenho inferior ao de grupos "
    "de comparação no reconhecimento de emoções a partir de expressões faciais (HARMS; MARTIN; WALLACE, 2010; "
    "ULJAREVIC; HAMILTON, 2013)."))
H.append(p(
    "Na prática, isso afeta situações cotidianas: perceber que um colega ficou triste, que um adulto está "
    "irritado ou que uma brincadeira provocou surpresa. Intervenções terapêuticas costumam treinar esse "
    "reconhecimento com cartões de figuras e espelhos. Esses materiais são estáticos e não dão retorno em "
    "tempo real sobre o rosto de uma pessoa real."))
H.append(p(
    "<b>Problema:</b> como oferecer, com hardware comum (um notebook com webcam), uma ferramenta que identifique "
    "automaticamente a emoção expressa por um rosto real e a apresente em formato acessível ao público com TEA, "
    "tanto para <i>traduzir</i> a expressão de um interlocutor quanto para <i>treinar</i> a produção de "
    "expressões pela própria criança?"))
H.append(h2("2.1  Cenários de uso"))
H += itens([
    "<b>Modo Reconhecer:</b> a câmera é voltada para um familiar, professor ou terapeuta. A aplicação mostra um "
    "pictograma, a palavra da emoção e uma frase literal (por exemplo, \"A pessoa está feliz. Ela está sorrindo.\").",
    "<b>Modo Jogo \"Imite a emoção\":</b> a aplicação mostra uma emoção-alvo e a criança tenta reproduzi-la. "
    "Quando a probabilidade da emoção-alvo se mantém alta por 1,5 s, aparece um reforço positivo. Não há som nem "
    "punição.",
    "<b>Calibração pessoal:</b> como a mesma emoção se manifesta de forma diferente em cada rosto, o sistema "
    "permite gravar exemplos das expressões de uma pessoa específica e treinar um modelo personalizado.",
])

# ---------------------------------------------------------------------------
H.append(h1("3  Justificativa de relevância"))
H.append(h3("Relevância social"))
H.append(p(
    "A prevalência de TEA identificada em crianças de 8 anos nos Estados Unidos foi de cerca de 1 em cada 31 na "
    "vigilância de 2022 (SHAW et al., 2025). No Brasil, o Censo Demográfico 2022 contabilizou cerca de "
    "2,4 milhões de pessoas com diagnóstico de autismo (IBGE, 2025). Uma ferramenta de apoio de baixo custo, que "
    "roda em equipamentos já disponíveis em escolas e clínicas, tem portanto alcance potencial significativo."))
H.append(h3("Relevância legal"))
H.append(p(
    "A Lei nº 12.764/2012 equipara a pessoa com TEA à pessoa com deficiência para todos os efeitos legais. A Lei "
    "Brasileira de Inclusão (Lei nº 13.146/2015) define tecnologia assistiva como produtos, recursos, metodologias "
    "e serviços que promovam a funcionalidade, a autonomia e a inclusão social da pessoa com deficiência. O "
    "projeto se enquadra nessa definição. Como o sistema processa imagens do rosto, que são dados pessoais "
    "sensíveis quando usados para identificação, a arquitetura foi desenhada para processar tudo localmente, em "
    "conformidade com a LGPD (Lei nº 13.709/2018)."))
H.append(h3("Relevância técnica"))
H.append(p(
    "Há precedentes de pesquisa: um ensaio clínico randomizado com óculos inteligentes que mostravam a emoção "
    "detectada no rosto de interlocutores relatou melhora em medidas de socialização de crianças com TEA "
    "(VOSS et al., 2019). Este projeto propõe uma versão acessível do mesmo princípio, com um pipeline "
    "interpretável cujos passos podem ser demonstrados matematicamente, ao contrário de uma rede neural tratada "
    "como caixa-preta."))

# ---------------------------------------------------------------------------
H.append(h1("4  Objetivos"))
H.append(h3("Objetivo geral"))
H.append(p(
    "Desenvolver um protótipo de software que classifique, em tempo real, a emoção expressa por um rosto "
    "capturado pela webcam e a apresente em uma interface assistiva voltada a pessoas com TEA, com cada etapa do "
    "pipeline gráfico fundamentada matematicamente."))
H.append(h3("Objetivos específicos"))
H += itens([
    "Detectar faces e olhos em vídeo e normalizar a geometria do rosto por transformações afins em coordenadas "
    "homogêneas.",
    "Implementar manualmente, com NumPy, filtros espaciais por convolução (gaussiano e Sobel), equalização de "
    "histograma, imagem integral e o descritor HOG.",
    "Reduzir a dimensionalidade por Análise de Componentes Principais e classificar por regressão softmax.",
    "Estabilizar a saída no tempo com uma média móvel exponencial, demonstrando por indução que o resultado "
    "continua sendo uma distribuição de probabilidade.",
    "Projetar uma interface de baixa carga sensorial, com pictogramas gerados por algoritmos de rasterização e "
    "preenchimento.",
    "Validar cada implementação manual contra a biblioteca OpenCV com testes automatizados.",
])

# ---------------------------------------------------------------------------
H.append(h1("5  Levantamento das técnicas de processamento visual"))
H.append(p(
    "Foram levantadas as técnicas de cada etapa e as alternativas consideradas. O critério de escolha "
    "combinou três fatores: execução em tempo real em CPU comum, possibilidade de formulação matemática explícita "
    "(exigência da disciplina) e independência de downloads de modelos de terceiros."))
H += (tabela([
    ["Etapa", "Técnica escolhida", "Alternativas avaliadas", "Justificativa"],
    ["Conversão de cor", "Combinação linear BT.601 (produto escalar)", "Média simples; espaço YCrCb",
     "Padrão de luminância percebida; operação linear."],
    ["Detecção de face", "Viola-Jones (cascata de Haar)", "SSD/YuNet (redes neurais); HOG + SVM",
     "Já incluído no OpenCV 4; tempo real em CPU; baseado em imagem integral (recorrência)."],
    ["Localização dos olhos", "Cascata de Haar de olhos com validação geométrica", "Landmarks (dlib, MediaPipe)",
     "Sem dependências extras; dois pontos bastam para o alinhamento por similaridade."],
    ["Normalização geométrica", "Transformação de similaridade M = T·S·R·T em coordenadas homogêneas",
     "Recorte simples sem rotação", "Remove inclinação e escala; formulação matricial direta."],
    ["Normalização fotométrica", "Equalização de histograma + filtro gaussiano 3×3", "CLAHE; normalização z-score",
     "Compensa iluminação; a CDF é uma recorrência."],
    ["Características", "HOG (gradientes de Sobel, 9 orientações, células 6×6)", "LBP; pixels brutos; CNN",
     "Captura contornos de boca, olhos e sobrancelhas; robusto a iluminação."],
    ["Redução de dimensão", "PCA (autovetores da covariância)", "LDA; nenhuma",
     "Remove redundância (1764 → ~150 dimensões); Álgebra Linear pura."],
    ["Classificação", "Regressão softmax (logística multinomial)", "SVM; k-NN; rede neural",
     "Saída probabilística, necessária para o limiar de confiança e a suavização."],
    ["Estabilização temporal", "Média móvel exponencial", "Votação em janela; filtro de Kalman",
     "Uma linha de código; forma fechada demonstrável por indução."],
    ["Interface", "Pictogramas por ponto médio + flood fill", "Imagens prontas",
     "Algoritmos clássicos de Computação Gráfica e recorrência."],
], [2.6, 4.0, 3.6, 5.8], legenda="Tabela 1 — Técnicas levantadas e escolhidas para cada etapa do pipeline."))
H.append(Spacer(1, 6))
H.append(p(
    "Para o treinamento do modelo geral será usada a base pública <b>FER-2013</b> (GOODFELLOW et al., 2013): "
    "35.887 imagens de rostos em tons de cinza, com 48×48 pixels, rotuladas nas mesmas sete emoções básicas "
    "descritas por Ekman e Friesen (1971). Os autores relatam que a concordância humana nessa base fica em torno "
    "de 65%, o que mostra a dificuldade da tarefa e reforça a importância da calibração pessoal e do limiar de "
    "confiança na interface."))
H.append(figura("pipeline_etapas.png", 16.0,
                "Figura 1 — Etapas do pipeline aplicadas a uma foto real (implementação própria). "
                "Foto: Eileen Collins, NASA (domínio público)."))

# ---------------------------------------------------------------------------
H.append(PageBreak())
H.append(h1("6  Modelo matemático I — Álgebra Linear"))
H.append(h2("6.1  A imagem como matriz e a conversão para cinza"))
H.append(p(
    "Uma imagem colorida de altura <i>H</i> e largura <i>W</i> é um tensor <b>I</b> ∈ ℝ<super>H×W×3</super>, no "
    "qual cada pixel é um vetor <b>p</b> = (B, G, R)<super>T</super>. A luminância é a combinação linear"))
H.append(eq("Y(<i>y, x</i>) = <b>w</b><super>T</super><b>p</b>(<i>y, x</i>),  "
            "<b>w</b> = (0,114 ; 0,587 ; 0,299)<super>T</super>", "1"))
H.append(p(
    "Em forma matricial, se a imagem for reorganizada como uma matriz <b>P</b> ∈ ℝ<super>HW×3</super> (uma "
    "linha por pixel), a imagem em cinza é o produto matriz-vetor <b>y</b> = <b>P w</b>. Como Σ<i>w<sub>i</sub></i> "
    "= 1, um pixel branco (255, 255, 255) é levado a 255. A partir deste ponto, a imagem em cinza é uma matriz "
    "<i>I</i> ∈ ℝ<super>H×W</super>.", "corpo0"))

H.append(h2("6.2  Filtros espaciais por convolução"))
H.append(p("A convolução discreta da imagem <i>I</i> com uma máscara <i>K</i> de tamanho (2<i>r</i>+1)×(2<i>r</i>+1) é"))
H.append(eq("(<i>I</i> * <i>K</i>)(<i>y, x</i>) = Σ<sub><i>i</i>=−<i>r</i></sub><super><i>r</i></super> "
            "Σ<sub><i>j</i>=−<i>r</i></sub><super><i>r</i></super> <i>K</i>(<i>i, j</i>) · "
            "<i>I</i>(<i>y</i> − <i>i</i>, <i>x</i> − <i>j</i>)", "2"))
H.append(p(
    "Para cada pixel, (2) é o produto interno de Frobenius entre a máscara girada 180° e a janela da imagem "
    "centrada no pixel. O operador <i>I</i> ↦ <i>I</i> * <i>K</i> é <b>linear</b>, pois (<i>aI</i> + <i>bJ</i>) * "
    "<i>K</i> = <i>a</i>(<i>I</i> * <i>K</i>) + <i>b</i>(<i>J</i> * <i>K</i>), e <b>invariante a translação</b>. "
    "Nas bordas, a imagem é estendida por reflexão.", "corpo0"))
H.append(h3("Filtro gaussiano e separabilidade"))
H.append(p("O kernel gaussiano normalizado é"))
H.append(eq("<i>G</i>(<i>i, j</i>) = <i>g</i>(<i>i</i>) <i>g</i>(<i>j</i>),   <i>g</i>(<i>t</i>) = "
            "exp(−<i>t</i><super>2</super>/2σ<super>2</super>) / Σ<sub><i>u</i></sub> "
            "exp(−<i>u</i><super>2</super>/2σ<super>2</super>)", "3"))
H.append(teorema("Proposição 1",
                 "A matriz G é o produto externo G = g g<super>T</super> e tem posto 1. Logo, a convolução 2D por "
                 "G equivale a duas convoluções 1D, o que reduz o custo por pixel de (2r+1)<super>2</super> para "
                 "2(2r+1) multiplicações."))
H.append(prova(
    "Como exp(−(<i>i</i><super>2</super>+<i>j</i><super>2</super>)/2σ<super>2</super>) = "
    "exp(−<i>i</i><super>2</super>/2σ<super>2</super>) exp(−<i>j</i><super>2</super>/2σ<super>2</super>), "
    "cada entrada é <i>G<sub>ij</sub></i> = <i>g<sub>i</sub> g<sub>j</sub></i>, isto é, <i>G</i> = "
    "<b>g g</b><super>T</super>. Todas as colunas de <i>G</i> são múltiplos de <b>g</b> ≠ 0, então posto(<i>G</i>) = 1. "
    "Por associatividade da convolução, <i>I</i> * (<b>g</b> * <b>g</b><super>T</super>) = (<i>I</i> * <b>g</b>) * "
    "<b>g</b><super>T</super>."))
H.append(p("O projeto usa σ = 0,8 e máscara 3×3 para atenuar ruído antes do cálculo dos gradientes.", "corpo0"))

H.append(h3("Operador de Sobel"))
H.append(p("O Sobel combina suavização na direção perpendicular com diferença central na direção da derivada. "
           "Também é um produto externo:"))
H.append(eq_matrizes(["<i>S<sub>x</sub></i> =", Matriz([["1"], ["2"], ["1"]]), "·",
                      Matriz([["1", "0", "−1"]]), "=", Matriz([["1", "0", "−1"], ["2", "0", "−2"], ["1", "0", "−1"]]),
                      ",   <i>S<sub>y</sub></i> = <i>S<sub>x</sub></i><super>T</super>"], "4"))
H.append(p(
    "(máscaras escritas para a convolução (2); após a rotação de 180°, <i>G<sub>x</sub></i> = <i>I</i> * "
    "<i>S<sub>x</sub></i> ≈ 8 ∂<i>I</i>/∂<i>x</i>). Com os gradientes, definem-se a magnitude e a orientação "
    "sem sinal:", "corpo0"))
H.append(eq("|∇<i>I</i>| = (<i>G<sub>x</sub></i><super>2</super> + <i>G<sub>y</sub></i><super>2</super>)"
            "<super>1/2</super>,    θ = atan2(<i>G<sub>y</sub></i>, <i>G<sub>x</sub></i>) mod π  ∈ [0, π)", "5"))
H.append(teorema("Proposição 2",
                 "Os gradientes de Sobel não mudam quando se soma uma constante b ao brilho da imagem."))
H.append(prova(
    "A soma das entradas de <i>S<sub>x</sub></i> é 1+2+1 vezes 1+0−1, que é igual a 4 · 0 = 0. Por linearidade, "
    "(<i>I</i> + <i>b</i><b>1</b>) * <i>S<sub>x</sub></i> = <i>I</i> * <i>S<sub>x</sub></i> + "
    "<i>b</i>(<b>1</b> * <i>S<sub>x</sub></i>) = <i>I</i> * <i>S<sub>x</sub></i> + <i>b</i> · 0. "
    "O mesmo vale para <i>S<sub>y</sub></i>."))

H.append(h2("6.3  Equalização de histograma"))
H.append(p(
    "Sejam <i>h</i>(<i>k</i>) o número de pixels com nível <i>k</i> ∈ {0, …, 255}, <i>N</i> o total de pixels e "
    "<i>C</i>(<i>k</i>) o histograma acumulado (definido por recorrência na Seção 7.1). A transformação de "
    "intensidade é"))
H.append(eq("<i>T</i>(<i>k</i>) = round( 255 · (<i>C</i>(<i>k</i>) − <i>C</i><sub>min</sub>) / "
            "(<i>N</i> − <i>C</i><sub>min</sub>) )", "6"))
H.append(p(
    "Como <i>C</i> é não decrescente, <i>T</i> é monótona: preserva a ordem dos tons e espalha os níveis "
    "ocupados por todo o intervalo [0, 255]. Isso reduz o efeito de iluminações diferentes entre o treino e o uso.",
    "corpo0"))

H.append(h2("6.4  Transformações geométricas em coordenadas homogêneas"))
H.append(p(
    "Para alinhar o rosto, é preciso girar, escalar e transladar a imagem. A translação não é uma transformação "
    "linear em ℝ<super>2</super>, mas passa a ser quando o ponto (<i>x, y</i>) é representado em coordenadas "
    "homogêneas por <b>p</b> = (<i>x, y</i>, 1)<super>T</super>. As matrizes básicas são:"))
H.append(eq_matrizes(["<i>T</i>(<i>t<sub>x</sub>, t<sub>y</sub></i>) =",
                      Matriz([["1", "0", "<i>t<sub>x</sub></i>"], ["0", "1", "<i>t<sub>y</sub></i>"], ["0", "0", "1"]]),
                      "   <i>R</i>(θ) =",
                      Matriz([["cos θ", "−sen θ", "0"], ["sen θ", "cos θ", "0"], ["0", "0", "1"]], largura_col=1.35 * 28.35),
                      "   <i>S</i>(<i>s</i>) =",
                      Matriz([["<i>s</i>", "0", "0"], ["0", "<i>s</i>", "0"], ["0", "0", "1"]])], "7"))
H.append(p(
    "Uma sequência de transformações é o <b>produto</b> das matrizes, aplicado da direita para a esquerda. "
    "Valem as propriedades <i>R</i>(α)<i>R</i>(β) = <i>R</i>(α+β), <i>R</i>(θ)<super>T</super><i>R</i>(θ) = "
    "<i>I</i> (matriz ortogonal), <i>T</i>(<b>t</b>)<super>−1</super> = <i>T</i>(−<b>t</b>) e "
    "<i>S</i>(<i>s</i>)<super>−1</super> = <i>S</i>(1/<i>s</i>). O espelhamento horizontal, usado para aumentar a "
    "base de treino, é <i>F</i> = <i>T</i>(<i>W</i>−1, 0) · diag(−1, 1, 1), que satisfaz <i>F</i><super>2</super> "
    "= <i>I</i>.", "corpo0"))
H.append(h3("Matriz de alinhamento pelos olhos"))
H.append(p(
    "Sejam <b>e</b> e <b>d</b> os centros dos olhos esquerdo e direito na imagem, Δ = <b>d</b> − <b>e</b> = "
    "(Δ<i>x</i>, Δ<i>y</i>), θ = atan2(Δ<i>y</i>, Δ<i>x</i>) a inclinação da cabeça, <b>c</b> = (<b>e</b>+<b>d</b>)/2 o "
    "ponto médio e <i>L</i> = 48 o lado da face normalizada. Deseja-se que os olhos fiquem na horizontal, a uma "
    "distância ρ<i>L</i> (ρ = 0,40), com o ponto médio em <b>c</b>' = (<i>L</i>/2, η<i>L</i>) (η = 0,37). A matriz é"))
H.append(eq("<i>M</i> = <i>T</i>(<b>c</b>') · <i>S</i>(<i>s</i>) · <i>R</i>(−θ) · <i>T</i>(−<b>c</b>),    "
            "<i>s</i> = ρ<i>L</i> / ‖Δ‖", "8"))
H.append(teorema("Proposição 3",
                 "M leva e em c' − (ρL/2, 0) e d em c' + (ρL/2, 0), ou seja, os olhos ficam horizontais, "
                 "centralizados e à distância ρL."))
H.append(prova(
    "<i>T</i>(−<b>c</b>) leva <b>d</b> em Δ/2 e <b>e</b> em −Δ/2. Como Δ = ‖Δ‖(cos θ, sen θ), "
    "<i>R</i>(−θ) gira Δ/2 para (‖Δ‖/2, 0). <i>S</i>(<i>s</i>) o leva a (<i>s</i>‖Δ‖/2, 0) = (ρ<i>L</i>/2, 0), "
    "e <i>T</i>(<b>c</b>') soma <b>c</b>'. Para <b>e</b>, o mesmo raciocínio vale com sinal oposto."))
H.append(teorema("Proposição 4", "M é invertível, com det M = s<super>2</super> &gt; 0."))
H.append(prova("det é multiplicativo: det <i>T</i> = 1, det <i>R</i> = cos<super>2</super>θ + "
               "sen<super>2</super>θ = 1 e det <i>S</i> = <i>s</i><super>2</super>."))
H.append(figura("alinhamento.png", 11.0,
                "Figura 2 — Alinhamento: os olhos detectados (esquerda) são levados por M às posições fixas da face "
                "48×48 (direita)."))
H.append(h3("Mapeamento inverso e interpolação bilinear"))
H.append(p(
    "Se cada pixel de origem fosse enviado para o destino (mapeamento direto), alguns pixels de saída ficariam "
    "vazios. Por isso o projeto usa o <b>mapeamento inverso</b>: para cada pixel de destino <b>p</b>' calcula-se "
    "<b>p</b> = <i>M</i><super>−1</super><b>p</b>' (que existe pela Proposição 4) e amostra-se a imagem em "
    "<b>p</b> = (<i>x, y</i>). Com <i>x</i><sub>0</sub> = ⌊<i>x</i>⌋, <i>y</i><sub>0</sub> = ⌊<i>y</i>⌋, "
    "<i>a</i> = <i>x</i> − <i>x</i><sub>0</sub> e <i>b</i> = <i>y</i> − <i>y</i><sub>0</sub>:"))
H.append(eq("<i>f</i>(<i>x, y</i>) = (1−<i>a</i>)(1−<i>b</i>) <i>I</i><sub>00</sub> + <i>a</i>(1−<i>b</i>) "
            "<i>I</i><sub>01</sub> + (1−<i>a</i>)<i>b</i> <i>I</i><sub>10</sub> + <i>ab</i> <i>I</i><sub>11</sub>", "9"))
H.append(p(
    "Os quatro pesos são não negativos e somam ((1−<i>a</i>)+<i>a</i>)((1−<i>b</i>)+<i>b</i>) = 1. Portanto "
    "<i>f</i> é uma combinação convexa dos vizinhos e nunca sai do intervalo de valores deles, o que dispensa "
    "saturação.", "corpo0"))

H.append(h2("6.5  O descritor HOG como vetor"))
H.append(p(
    "A face normalizada 48×48 é dividida em 8×8 células de 6×6 pixels. Em cada célula, cada pixel vota com peso "
    "|∇<i>I</i>| em 9 intervalos de orientação de largura π/9, dividindo o voto linearmente entre os dois "
    "intervalos mais próximos. Blocos de 2×2 células vizinhas formam vetores <b>v</b> ∈ ℝ<super>36</super>, "
    "normalizados por <b>v</b> ↦ <b>v</b>/‖<b>v</b>‖<sub>2</sub>, com saturação em 0,2 e nova normalização "
    "(L2-Hys). A concatenação dos 7×7 blocos produz o vetor de características <b>x</b> ∈ ℝ<super>1764</super>."))
H.append(teorema("Proposição 5", "O descritor HOG é invariante a mudanças de contraste I ↦ cI (c &gt; 0) e de "
                                 "brilho I ↦ I + b."))
H.append(prova(
    "Pela Proposição 2, o brilho não altera os gradientes. Pela linearidade da convolução, <i>cI</i> produz "
    "gradientes <i>c</i><b>G</b>: as orientações não mudam e as magnitudes, os histogramas e cada vetor de bloco "
    "ficam multiplicados por <i>c</i>. Como <i>c</i><b>v</b>/‖<i>c</i><b>v</b>‖ = <b>v</b>/‖<b>v</b>‖, o vetor "
    "normalizado é o mesmo."))

H.append(h2("6.6  Análise de Componentes Principais (PCA)"))
H.append(p(
    "Seja <b>X</b> ∈ ℝ<super>n×d</super> a matriz cujas linhas são os vetores HOG de <i>n</i> faces de treino, "
    "μ o vetor médio e <b>X</b><sub>c</sub> = <b>X</b> − <b>1</b>μ<super>T</super>. A matriz de covariância é"))
H.append(eq("<b>C</b> = <b>X</b><sub>c</sub><super>T</super><b>X</b><sub>c</sub> / (<i>n</i> − 1)  ∈ "
            "ℝ<super>d×d</super>", "10"))
H.append(p(
    "<b>C</b> é simétrica e semidefinida positiva, pois <b>u</b><super>T</super><b>Cu</b> = ‖<b>X</b><sub>c</sub>"
    "<b>u</b>‖<super>2</super>/(<i>n</i>−1) ≥ 0. Pelo Teorema Espectral, <b>C</b> = <b>V Λ V</b><super>T</super>, "
    "com <b>V</b> ortogonal e λ<sub>1</sub> ≥ λ<sub>2</sub> ≥ … ≥ 0. A direção unitária <b>u</b> de maior "
    "variância maximiza <b>u</b><super>T</super><b>Cu</b> sujeito a ‖<b>u</b>‖ = 1. Pelo método de Lagrange, "
    "∇(<b>u</b><super>T</super><b>Cu</b> − λ(<b>u</b><super>T</super><b>u</b> − 1)) = 0 ⇒ <b>Cu</b> = λ<b>u</b>, "
    "e a variância obtida é o próprio autovalor λ. O máximo é λ<sub>1</sub>. Mantêm-se os <i>k</i> primeiros "
    "autovetores que explicam ao menos 95% da variância total Σλ<sub>i</sub>, e a projeção com branqueamento é", "corpo0"))
H.append(eq("<b>Z</b> = <b>X</b><sub>c</sub> <b>V</b><sub>k</sub> <b>Λ</b><sub>k</sub><super>−1/2</super>", "11"))
H.append(p(
    "Assim, Cov(<b>Z</b>) = <b>Λ</b><sub>k</sub><super>−1/2</super><b>V</b><sub>k</sub><super>T</super><b>C V</b>"
    "<sub>k</sub><b>Λ</b><sub>k</sub><super>−1/2</super> = <b>I</b>. Todas as direções ficam com a mesma escala, "
    "o que melhora o condicionamento do gradiente descendente.", "corpo0"))

H.append(h2("6.7  Regressão softmax"))
H.append(p(
    "Com <i>K</i> = 7 classes, os escores são <b>S</b> = <b>Z W</b> + <b>1 b</b><super>T</super> "
    "(<b>W</b> ∈ ℝ<super>k×K</super>) e as probabilidades são"))
H.append(eq("<i>P<sub>ic</sub></i> = exp(<i>S<sub>ic</sub></i>) / Σ<sub><i>c</i>'</sub> "
            "exp(<i>S<sub>ic'</sub></i>)", "12"))
H.append(p(
    "A softmax é invariante à soma de uma constante em cada linha, já que exp(<i>s</i>−<i>m</i>)/Σexp(<i>s</i>−<i>m</i>) "
    "= exp(<i>s</i>)/Σexp(<i>s</i>). Subtraindo o máximo da linha evita-se estouro numérico. A função de perda é a "
    "entropia cruzada ponderada com regularização L2:", "corpo0"))
H.append(eq("<i>L</i>(<b>W</b>, <b>b</b>) = −(1/<i>n</i>) Σ<sub><i>i</i></sub> ω<sub><i>y<sub>i</sub></i></sub> "
            "log <i>P</i><sub><i>i,y<sub>i</sub></i></sub> + (λ/2)‖<b>W</b>‖<sub>F</sub><super>2</super>", "13"))
H.append(p(
    "Derivando, ∂(−log <i>P<sub>i,y</sub></i>)/∂<i>S<sub>ic</sub></i> = <i>P<sub>ic</sub></i> − "
    "<i>Y<sub>ic</sub></i>, em que <b>Y</b> é a codificação <i>one-hot</i> dos rótulos. Pela regra da cadeia, "
    "o gradiente tem forma matricial compacta:", "corpo0"))
H.append(eq("∇<sub><b>W</b></sub><i>L</i> = (1/<i>n</i>) <b>Z</b><super>T</super> <b>Ω</b>(<b>P</b> − <b>Y</b>) + "
            "λ<b>W</b>,     ∇<sub><b>b</b></sub><i>L</i> = (1/<i>n</i>) (<b>P</b> − <b>Y</b>)<super>T</super><b>Ω 1</b>", "14"))
H.append(p(
    "Aqui <b>Ω</b> = diag(ω<sub><i>y<sub>i</sub></i></sub>), com ω<sub><i>c</i></sub> = <i>n</i>/(<i>K n<sub>c</sub></i>), "
    "dá mais peso a classes raras como \"nojo\". A otimização usa o método Adam (KINGMA; BA, 2015) em mini-lotes. "
    "A expressão (14) é conferida nos testes por diferenças finitas.", "corpo0"))

# ---------------------------------------------------------------------------
H.append(PageBreak())
H.append(h1("7  Modelo matemático II — Indução Matemática e Relações de Recorrência"))
H.append(p(
    "Esta seção formaliza os algoritmos do projeto que são definidos por recorrência. Para cada um, "
    "demonstra-se por indução (caso base e passo indutivo) a forma fechada ou a propriedade de correção usada "
    "pelo sistema (MENEZES, 2013; STEIN; DRYSDALE; BOGART, 2013)."))

H.append(h2("7.1  Histograma acumulado"))
H.append(eq("<i>C</i>(0) = <i>h</i>(0);     <i>C</i>(<i>k</i>) = <i>C</i>(<i>k</i>−1) + <i>h</i>(<i>k</i>),  "
            "<i>k</i> ≥ 1", "15"))
H.append(teorema("Teorema 1", "Para todo k ∈ {0, …, 255}, C(k) = Σ<sub>j=0</sub><super>k</super> h(j)."))
H.append(prova(
    "<i>Caso base</i> (<i>k</i> = 0): <i>C</i>(0) = <i>h</i>(0) = Σ<sub><i>j</i>=0</sub><super>0</super> <i>h</i>(<i>j</i>). "
    "<i>Passo indutivo</i>: suponha <i>C</i>(<i>k</i>) = Σ<sub><i>j</i>≤<i>k</i></sub> <i>h</i>(<i>j</i>). Então "
    "<i>C</i>(<i>k</i>+1) = <i>C</i>(<i>k</i>) + <i>h</i>(<i>k</i>+1) = Σ<sub><i>j</i>≤<i>k</i></sub> <i>h</i>(<i>j</i>) + "
    "<i>h</i>(<i>k</i>+1) = Σ<sub><i>j</i>≤<i>k</i>+1</sub> <i>h</i>(<i>j</i>)."))
H.append(p("Corolário: <i>C</i>(255) = <i>N</i> e <i>C</i> é não decrescente (pois <i>h</i> ≥ 0), o que garante "
           "a monotonia de (6).", "corpo0"))

H.append(h2("7.2  Imagem integral"))
H.append(p(
    "A imagem integral (VIOLA; JONES, 2001) é a base do detector de faces e do cálculo eficiente do HOG neste "
    "projeto. Com uma borda de zeros, <i>S</i> ∈ ℝ<super>(H+1)×(W+1)</super> é definida por"))
H.append(eq("<i>S</i>(0, <i>x</i>) = <i>S</i>(<i>y</i>, 0) = 0;    "
            "<i>S</i>(<i>y, x</i>) = <i>I</i>(<i>y</i>−1, <i>x</i>−1) + <i>S</i>(<i>y</i>−1, <i>x</i>) + "
            "<i>S</i>(<i>y, x</i>−1) − <i>S</i>(<i>y</i>−1, <i>x</i>−1)", "16"))
H.append(teorema("Teorema 2",
                 "Para todo 0 ≤ y ≤ H e 0 ≤ x ≤ W, S(y, x) = Σ<sub>i&lt;y</sub> Σ<sub>j&lt;x</sub> I(i, j), isto é, "
                 "S(y, x) é a soma do retângulo R(y, x) = {0, …, y−1} × {0, …, x−1}."))
H.append(prova(
    "Por indução forte em <i>n</i> = <i>y</i> + <i>x</i>. <i>Caso base</i>: se <i>y</i> = 0 ou <i>x</i> = 0, "
    "<i>R</i>(<i>y, x</i>) = ∅, a soma é 0 e <i>S</i> = 0 pela definição; isso inclui <i>n</i> = 0. "
    "<i>Passo indutivo</i>: sejam <i>y, x</i> ≥ 1 e suponha a afirmação verdadeira para todos os pares com soma "
    "menor que <i>n</i>. Os três termos <i>S</i>(<i>y</i>−1, <i>x</i>), <i>S</i>(<i>y, x</i>−1) e "
    "<i>S</i>(<i>y</i>−1, <i>x</i>−1) têm índices com soma menor que <i>n</i>, logo são as somas dos retângulos "
    "correspondentes. Como <i>R</i>(<i>y</i>−1, <i>x</i>) ∪ <i>R</i>(<i>y, x</i>−1) = <i>R</i>(<i>y, x</i>) ∖ "
    "{(<i>y</i>−1, <i>x</i>−1)} e <i>R</i>(<i>y</i>−1, <i>x</i>) ∩ <i>R</i>(<i>y, x</i>−1) = "
    "<i>R</i>(<i>y</i>−1, <i>x</i>−1), o princípio da inclusão-exclusão dá Σ<sub><i>R</i>(<i>y,x</i>)</sub> = "
    "<i>I</i>(<i>y</i>−1, <i>x</i>−1) + Σ<sub><i>R</i>(<i>y</i>−1,<i>x</i>)</sub> + "
    "Σ<sub><i>R</i>(<i>y,x</i>−1)</sub> − Σ<sub><i>R</i>(<i>y</i>−1,<i>x</i>−1)</sub>, que é exatamente (16)."))
H.append(teorema("Corolário 1",
                 "A soma de qualquer retângulo [y<sub>0</sub>, y<sub>1</sub>) × [x<sub>0</sub>, x<sub>1</sub>) é "
                 "S(y<sub>1</sub>, x<sub>1</sub>) − S(y<sub>0</sub>, x<sub>1</sub>) − S(y<sub>1</sub>, x<sub>0</sub>) "
                 "+ S(y<sub>0</sub>, x<sub>0</sub>), calculada em O(1), depois de um pré-processamento O(HW)."))
H.append(p(
    "No HOG, constrói-se uma imagem integral para cada um dos 9 intervalos de orientação. O histograma de cada "
    "célula 6×6 sai então do Corolário 1 com 4 acessos à memória, em vez de 36 somas.", "corpo0"))

H.append(h2("7.3  Escalas da janela de detecção"))
H.append(p(
    "O detector Viola-Jones percorre a imagem com uma janela de 24×24 pixels em escalas crescentes:"))
H.append(eq("<i>s</i><sub>0</sub> = 1;     <i>s<sub>k</sub></i> = <i>f</i> · <i>s</i><sub><i>k</i>−1</sub>,  "
            "<i>f</i> = 1,1", "17"))
H.append(teorema("Teorema 3",
                 "s<sub>k</sub> = f<super>k</super> e, em uma imagem com menor lado m, o número de escalas é "
                 "n = ⌊log(m/24) / log f⌋ + 1."))
H.append(prova(
    "<i>Caso base</i>: <i>s</i><sub>0</sub> = 1 = <i>f</i><super>0</super>. <i>Passo</i>: se <i>s<sub>k</sub></i> = "
    "<i>f<super>k</super></i>, então <i>s</i><sub><i>k</i>+1</sub> = <i>f</i> · <i>f<super>k</super></i> = "
    "<i>f</i><super><i>k</i>+1</super>. A janela cabe enquanto 24<i>f<super>k</super></i> ≤ <i>m</i> ⇔ "
    "<i>k</i> ≤ log(<i>m</i>/24)/log <i>f</i>. Os inteiros válidos são 0, 1, …, ⌊log(<i>m</i>/24)/log <i>f</i>⌋."))
H.append(p("Para a foto de 512×512 da Figura 1, <i>n</i> = ⌊log(21,33)/log(1,1)⌋ + 1 = 32 + 1 = 33 escalas, valor "
           "confirmado pela execução do protótipo.", "corpo0"))

H.append(h2("7.4  Suavização exponencial das probabilidades"))
H.append(p(
    "A cada quadro <i>t</i> o classificador produz um vetor de probabilidades <b>P</b><sub><i>t</i></sub>. Para "
    "que o rótulo exibido não troque a cada quadro (o que seria desconfortável para o público com TEA), usa-se"))
H.append(eq("<b>P̂</b><sub>0</sub> = <b>P</b><sub>0</sub>;     <b>P̂</b><sub><i>t</i></sub> = α<b>P</b><sub><i>t</i></sub> "
            "+ (1 − α)<b>P̂</b><sub><i>t</i>−1</sub>,   0 &lt; α ≤ 1", "18"))
H.append(teorema("Teorema 4 (forma fechada)",
                 "Para todo t ≥ 0, P̂<sub>t</sub> = α Σ<sub>k=0</sub><super>t−1</super> (1−α)<super>k</super> "
                 "P<sub>t−k</sub> + (1−α)<super>t</super> P<sub>0</sub>."))
H.append(prova(
    "<i>Caso base</i> (<i>t</i> = 0): o somatório é vazio e o lado direito vale <b>P</b><sub>0</sub> = "
    "<b>P̂</b><sub>0</sub>. <i>Passo indutivo</i>: supondo a fórmula para <i>t</i>, "
    "<b>P̂</b><sub><i>t</i>+1</sub> = α<b>P</b><sub><i>t</i>+1</sub> + (1−α)[α Σ<sub><i>k</i>=0</sub><super><i>t</i>−1</super> "
    "(1−α)<super><i>k</i></super><b>P</b><sub><i>t</i>−<i>k</i></sub> + (1−α)<super><i>t</i></super><b>P</b><sub>0</sub>] "
    "= α<b>P</b><sub><i>t</i>+1</sub> + α Σ<sub><i>j</i>=1</sub><super><i>t</i></super> (1−α)<super><i>j</i></super>"
    "<b>P</b><sub><i>t</i>+1−<i>j</i></sub> + (1−α)<super><i>t</i>+1</super><b>P</b><sub>0</sub> (com <i>j</i> = "
    "<i>k</i>+1). O termo α<b>P</b><sub><i>t</i>+1</sub> é a parcela <i>j</i> = 0, o que completa "
    "α Σ<sub><i>j</i>=0</sub><super><i>t</i></super>(1−α)<super><i>j</i></super><b>P</b><sub><i>t</i>+1−<i>j</i></sub>."))
H.append(teorema("Teorema 5",
                 "Se cada P<sub>t</sub> é um vetor de probabilidades (entradas ≥ 0 e soma 1), então P̂<sub>t</sub> "
                 "também é, para todo t."))
H.append(prova(
    "<i>Caso base</i>: <b>P̂</b><sub>0</sub> = <b>P</b><sub>0</sub>. <i>Passo</i>: se <b>P̂</b><sub><i>t</i></sub> "
    "é distribuição, <b>P̂</b><sub><i>t</i>+1</sub> é combinação convexa (pesos α e 1−α, não negativos, com soma 1) "
    "de duas distribuições. Logo as entradas são ≥ 0 e <b>1</b><super>T</super><b>P̂</b><sub><i>t</i>+1</sub> = "
    "α · 1 + (1−α) · 1 = 1."))
H.append(p(
    "O Teorema 4 mostra que o quadro de idade <i>k</i> pesa α(1−α)<super><i>k</i></super>, um decaimento "
    "geométrico. Com α = 0,35, o peso cai abaixo de 1% em cerca de 9 quadros, o que dá estabilidade sem atraso "
    "perceptível a 20 quadros por segundo (Figura 3). O Teorema 5 garante que o limiar de confiança (0,40) "
    "continua tendo sentido probabilístico depois da suavização.", "corpo0"))
H.append(figura("suavizacao.png", 15.0,
                "Figura 3 — Esquerda: probabilidade bruta e suavizada em uma simulação com troca de expressão no "
                "quadro 30. Direita: pesos α(1−α)<super>k</super> da forma fechada."))

H.append(h2("7.5  Preenchimento por inundação (flood fill)"))
H.append(p(
    "Os pictogramas da interface são pintados por <i>flood fill</i> em 4-vizinhança, definido recursivamente. "
    "Para uma semente <i>q</i> cuja cor é alvo ≠ nova:"))
H.append(eq("fill(<i>q</i>) = ∅, se <i>q</i> ∉ imagem ou cor(<i>q</i>) ≠ alvo;     "
            "fill(<i>q</i>) = {<i>q</i>} ∪ fill(<i>q</i>±<b>e</b><sub>1</sub>) ∪ fill(<i>q</i>±<b>e</b><sub>2</sub>), "
            "caso contrário", "19"))
H.append(p("Em (19), <i>q</i> é pintado com a cor nova antes das chamadas recursivas.", "corpo0"))
H.append(teorema("Teorema 6 (correção)",
                 "fill(s) pinta exatamente a componente 4-conexa C(s) dos pixels de cor alvo que contém s."))
H.append(prova(
    "(⊆) Um pixel só é pintado se tem a cor alvo e foi alcançado por passos de vizinhança a partir de <i>s</i> "
    "através de pixels pintados, que tinham cor alvo. Logo pertence a <i>C</i>(<i>s</i>). "
    "(⊇) Por indução na distância <i>d</i>(<i>q</i>), o menor número de passos de <i>s</i> a <i>q</i> dentro de "
    "<i>C</i>(<i>s</i>). <i>Caso base</i>: <i>d</i> = 0 ⇒ <i>q</i> = <i>s</i>, pintado na primeira chamada. "
    "<i>Passo</i>: se <i>d</i>(<i>q</i>) = <i>k</i>+1, existe um vizinho <i>q</i>' com <i>d</i>(<i>q</i>') = <i>k</i>, "
    "pintado por hipótese em alguma chamada fill(<i>q</i>'). Essa chamada invoca fill(<i>q</i>). Nesse momento, ou "
    "<i>q</i> ainda tem a cor alvo e é pintado, ou já havia sido pintado."))
H.append(teorema("Teorema 7 (terminação e custo)", "O número de chamadas é no máximo 4|C(s)| + 1."))
H.append(prova(
    "Toda chamada que não retorna no caso base troca, de forma irreversível, a cor de um pixel de alvo para nova "
    "(nova ≠ alvo). Então há no máximo |<i>C</i>(<i>s</i>)| chamadas desse tipo, e cada uma gera 4 chamadas. "
    "Somando a chamada inicial, o total é ≤ 4|<i>C</i>(<i>s</i>)| + 1."))
H.append(p(
    "Como a profundidade da recursão pode chegar a |<i>C</i>(<i>s</i>)|, o protótipo usa a versão iterativa, com "
    "pilha explícita. A versão recursiva é mantida para os testes, que confirmam que as duas e o "
    "<font name='Codigo'>cv2.floodFill</font> produzem a mesma imagem.", "corpo0"))

H.append(h2("7.6  Rasterização da circunferência pelo ponto médio"))
H.append(p(
    "O contorno dos pictogramas é rasterizado pelo algoritmo do ponto médio (HEARN; BAKER, 2004). Considere "
    "<i>f</i>(<i>x, y</i>) = <i>x</i><super>2</super> + <i>y</i><super>2</super> − <i>r</i><super>2</super> e o "
    "octante 0 ≤ <i>x</i> ≤ <i>y</i>. A partir do pixel (<i>x<sub>k</sub>, y<sub>k</sub></i>), os candidatos são "
    "(<i>x<sub>k</sub></i>+1, <i>y<sub>k</sub></i>) e (<i>x<sub>k</sub></i>+1, <i>y<sub>k</sub></i>−1). A decisão "
    "usa o sinal de <i>f</i> no ponto médio entre eles: <i>p<sub>k</sub></i> = <i>f</i>(<i>x<sub>k</sub></i>+1, "
    "<i>y<sub>k</sub></i> − ½). Se <i>p<sub>k</sub></i> &lt; 0, o ponto médio está dentro do círculo e mantém-se "
    "<i>y</i>; caso contrário, <i>y</i> diminui."))
H.append(teorema("Proposição 6 (recorrência)",
                 "p<sub>k+1</sub> = p<sub>k</sub> + 2x<sub>k+1</sub> + 1, se p<sub>k</sub> &lt; 0;   "
                 "p<sub>k+1</sub> = p<sub>k</sub> + 2x<sub>k+1</sub> + 1 − 2y<sub>k+1</sub>, caso contrário; "
                 "com p<sub>0</sub> = 5/4 − r."))
H.append(prova(
    "<i>p</i><sub><i>k</i>+1</sub> − <i>p<sub>k</sub></i> = [(<i>x<sub>k</sub></i>+2)<super>2</super> − "
    "(<i>x<sub>k</sub></i>+1)<super>2</super>] + [(<i>y</i><sub><i>k</i>+1</sub> − ½)<super>2</super> − "
    "(<i>y<sub>k</sub></i> − ½)<super>2</super>]. O primeiro colchete vale 2<i>x</i><sub><i>k</i>+1</sub> + 1. Se "
    "<i>y</i><sub><i>k</i>+1</sub> = <i>y<sub>k</sub></i>, o segundo é 0. Se <i>y</i><sub><i>k</i>+1</sub> = "
    "<i>y<sub>k</sub></i> − 1, ele vale (<i>y<sub>k</sub></i> − 3/2)<super>2</super> − (<i>y<sub>k</sub></i> − "
    "½)<super>2</super> = −2<i>y<sub>k</sub></i> + 2 = −2<i>y</i><sub><i>k</i>+1</sub>. Para o valor inicial, "
    "<i>p</i><sub>0</sub> = <i>f</i>(1, <i>r</i> − ½) = 1 + <i>r</i><super>2</super> − <i>r</i> + ¼ − "
    "<i>r</i><super>2</super> = 5/4 − <i>r</i>."))
H.append(teorema("Teorema 8",
                 "Usar p'<sub>0</sub> = 1 − r (inteiro) com as mesmas atualizações produz exatamente as mesmas "
                 "decisões que p<sub>0</sub> = 5/4 − r."))
H.append(prova(
    "Por indução, <i>p'<sub>k</sub></i> = <i>p<sub>k</sub></i> − ¼ para todo <i>k</i>. "
    "<i>Caso base</i>: 1 − <i>r</i> = (5/4 − <i>r</i>) − ¼. <i>Passo</i>: os incrementos são idênticos, desde "
    "que as decisões até <i>k</i> também sejam. Como <i>p'<sub>k</sub></i> é inteiro, se <i>p'<sub>k</sub></i> ≤ −1 "
    "então <i>p<sub>k</sub></i> ≤ −¾ &lt; 0, e se <i>p'<sub>k</sub></i> ≥ 0 então <i>p<sub>k</sub></i> ≥ ¼ &gt; 0. "
    "Logo os sinais e as decisões coincidem."))
H.append(p("Com isso, o algoritmo usa apenas somas inteiras. As 8 simetrias do círculo completam a curva.", "corpo0"))
H.append(figura("rasterizacao.png", 10.0,
                "Figura 4 — Circunferência rasterizada pelo ponto médio e preenchida por flood fill "
                "(implementação do projeto)."))

# ---------------------------------------------------------------------------
H.append(h1("8  Exemplo numérico completo"))
H.append(p(
    "Para a foto da Figura 1 (512×512), o protótipo detectou a face na caixa (176, 66, 96, 96) e os olhos em "
    "<b>e</b> = (202,0; 100,0) e <b>d</b> = (246,5; 102,5). Logo Δ = (44,5; 2,5), ‖Δ‖ = 44,570, θ = "
    "atan2(2,5; 44,5) = 3,215°, <b>c</b> = (224,25; 101,25), <i>s</i> = 0,40 · 48/44,570 = 0,4308 e <b>c</b>' = "
    "(24; 17,76). Multiplicando as matrizes de (8):"))
H.append(eq_matrizes(["<i>M</i> =", Matriz([["0,4301", "0,0242", "−74,897"], ["−0,0242", "0,4301", "−20,370"],
                                           ["0", "0", "1"]], largura_col=1.7 * 28.35)], "20"))
H.append(p(
    "Verificação da Proposição 3: <i>M</i>(202, 100, 1)<super>T</super> = (0,4301·202 + 0,0242·100 − 74,897; "
    "−0,0242·202 + 0,4301·100 − 20,370; 1) ≈ (14,40; 17,76; 1). Esse é o ponto esperado: (24 − 9,6; 17,76). A matriz "
    "impressa pelo comando <font name='Codigo'>python main.py demo</font> coincide com esses valores até a 4ª "
    "casa decimal.", "corpo0"))
H.append(p(
    "Em seguida, a face 48×48 é equalizada por (6), suavizada pelo kernel gaussiano 3×3 com σ = 0,8, descrita por "
    "um vetor HOG <b>x</b> ∈ ℝ<super>1764</super>, projetada em ℝ<super><i>k</i></super> por (11) e classificada "
    "por (12). A probabilidade final é suavizada por (18)."))

# ---------------------------------------------------------------------------
H.append(h1("9  Planejamento das próximas entregas"))
H += (tabela([
    ["Entrega", "Data", "Conteúdo planejado"],
    ["2 — Engenharia e Documentação Técnica", "12/11", "Diagrama de arquitetura, modelagem do pipeline, "
     "pseudocódigo dos algoritmos centrais e especificação das bibliotecas."],
    ["3 — Homologação do Protótipo", "29/11", "Versão executável, repositório organizado, README; treino com "
     "FER-2013, acurácia e matriz de confusão; demonstração em vídeo ao vivo."],
    ["4 — Apresentação Final", "a definir", "Código comentado, relatório final unificado, slides e vídeo de 10 a 15 "
     "minutos."],
], [5.0, 2.0, 9.0], legenda="Tabela 2 — Cronograma das entregas do Projeto A3."))
H.append(Spacer(1, 6))
H += (tabela([
    ["Integrante", "Responsabilidades principais"],
    ["Johan Victor Prazeres Santos", "Modelagem em Álgebra Linear; filtros, alinhamento e HOG."],
    ["Lino Menezes de Castro", "Recorrências e demonstrações; imagem integral, suavização e rasterização."],
    ["Morgana dos Santos Martins", "Classificador (PCA + softmax), treino e interface assistiva."],
], [4.0, 12.0], legenda="Tabela 3 — Divisão de tarefas da equipe (ajustar conforme o grupo)."))

H += referencias(REFERENCIAS_BASE)

if __name__ == "__main__":
    destino = RAIZ / "docs" / "Entrega1_Relatorio_Modelagem.pdf"
    construir(destino, H, "Projeto A3 — Entrega 1: Modelagem e Definição Teórica")
    print(f"PDF gerado: {destino}")
