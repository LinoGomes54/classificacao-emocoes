"""Configurações globais do sistema de classificação de emoções faciais.

Reúne em um único lugar as constantes usadas pelo pipeline, pelo treino
e pela interface assistiva, para que o relatório técnico possa referenciar
os valores exatos usados no protótipo.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Emoções básicas (modelo de Ekman) — mesma ordem das classes do classificador
# ---------------------------------------------------------------------------
EMOCOES = ["raiva", "nojo", "medo", "alegria", "tristeza", "surpresa", "neutro"]

ROTULOS = {
    "raiva": "Raiva",
    "nojo": "Nojo",
    "medo": "Medo",
    "alegria": "Alegria",
    "tristeza": "Tristeza",
    "surpresa": "Surpresa",
    "neutro": "Neutro",
}

# Frases curtas e literais, pensadas para o público com TEA (linguagem
# concreta, sem metáforas), exibidas junto do pictograma.
FRASES = {
    "raiva": "A pessoa está brava. As sobrancelhas descem.",
    "nojo": "A pessoa não gostou de algo. O nariz enruga.",
    "medo": "A pessoa está com medo. Os olhos ficam bem abertos.",
    "alegria": "A pessoa está feliz. Ela está sorrindo.",
    "tristeza": "A pessoa está triste. A boca vira para baixo.",
    "surpresa": "A pessoa se surpreendeu. A boca e os olhos abrem.",
    "neutro": "A pessoa está calma. O rosto está relaxado.",
}

# Mapeamento dos nomes de pasta/índices do FER-2013 para as classes do projeto.
MAPA_FER_PASTAS = {
    "angry": "raiva",
    "disgust": "nojo",
    "fear": "medo",
    "happy": "alegria",
    "sad": "tristeza",
    "surprise": "surpresa",
    "neutral": "neutro",
}
# Índices da coluna "emotion" do arquivo fer2013.csv
MAPA_FER_CSV = {0: "raiva", 1: "nojo", 2: "medo", 3: "alegria", 4: "tristeza", 5: "surpresa", 6: "neutro"}

# Cores em BGR (OpenCV). Paleta de baixa saturação para reduzir carga
# sensorial — nada de vermelho vivo ou cores piscando.
CORES_BGR = {
    "raiva": (96, 110, 200),
    "nojo": (110, 160, 120),
    "medo": (170, 120, 150),
    "alegria": (90, 200, 235),
    "tristeza": (200, 150, 100),
    "surpresa": (200, 170, 230),
    "neutro": (180, 180, 180),
}

# ---------------------------------------------------------------------------
# Geometria da face normalizada (entrada do extrator de características)
# ---------------------------------------------------------------------------
TAMANHO_FACE = 48            # lado da face alinhada (pixels) — igual ao FER-2013
DIST_OLHOS_REL = 0.40        # distância entre olhos / lado da face
ALTURA_OLHOS_REL = 0.37      # altura da linha dos olhos / lado da face
SIGMA_SUAVIZACAO = 0.8       # desvio-padrão do filtro gaussiano de pré-processamento

# ---------------------------------------------------------------------------
# HOG — Histograma de Gradientes Orientados
# ---------------------------------------------------------------------------
HOG_CELULA = 6               # pixels por célula (48/6 = 8 células por eixo)
HOG_BINS = 9                 # intervalos de orientação em [0, pi)
HOG_BLOCO = 2                # células por bloco (2x2) para normalização

# ---------------------------------------------------------------------------
# Inferência em tempo real
# ---------------------------------------------------------------------------
ALFA_SUAVIZACAO = 0.35       # fator da média móvel exponencial entre quadros
LIMIAR_CONFIANCA = 0.40      # abaixo disso a interface mostra "Não tenho certeza"

RAIZ = Path(__file__).resolve().parent.parent
PASTA_MODELOS = RAIZ / "modelos"
PASTA_DADOS = RAIZ / "dados"
MODELO_PADRAO = PASTA_MODELOS / "modelo.npz"
