"""A reimplementação do Viola-Jones deve concordar com o detector do OpenCV."""

from pathlib import Path

import cv2
import numpy as np
import pytest

from emocoes.recorrencia import imagem_integral
from emocoes.viola_jones import (CascataHaar, agrupar, avaliar_janelas, detectar, explicar_janela,
                                 fator_normalizacao, valores_caracteristica)

FOTO = Path(__file__).resolve().parents[1] / "docs" / "figuras" / "foto_exemplo_nasa.png"


@pytest.fixture(scope="module")
def cascata():
    return CascataHaar.carregar()


def iou(a, b):
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    inter = max(0, x1 - x0) * max(0, y1 - y0)
    return inter / (a[2] * a[3] + b[2] * b[3] - inter)


def test_modelo_lido(cascata):
    assert len(cascata.estagios) == 25
    assert cascata.total_fracos == 2913
    # os primeiros estágios são os mais baratos
    assert [len(e.theta) for e in cascata.estagios[:3]] == [9, 16, 27]


def test_caracteristica_por_imagem_integral_igual_soma_direta(cascata):
    rng = np.random.default_rng(0)
    img = rng.integers(0, 256, (40, 40)).astype(np.float64)
    s = imagem_integral(img)
    x, y = np.array([3, 10]), np.array([5, 0])
    for j in (0, 1, 500, 2912):
        esperado = []
        for xx, yy in zip(x, y):
            total = 0.0
            for rx, ry, rw, rh, w in cascata.retangulos[j]:
                if w:
                    rx, ry, rw, rh = int(rx), int(ry), int(rw), int(rh)
                    total += w * img[yy + ry:yy + ry + rh, xx + rx:xx + rx + rw].sum()
            esperado.append(total)
        assert np.allclose(valores_caracteristica(cascata, j, s, x, y), esperado)


def test_normalizacao_e_desvio_padrao(cascata):
    rng = np.random.default_rng(1)
    img = rng.integers(0, 256, (24, 24)).astype(np.float64)
    s, s2 = imagem_integral(img), imagem_integral(img ** 2)
    inv = fator_normalizacao(s, s2, np.array([0]), np.array([0]))[0]
    regiao = img[1:23, 1:23]
    # sqrt(A·Σx² − (Σx)²) = A · desvio-padrão populacional
    assert np.isclose(1 / inv, regiao.size * regiao.std())


def test_imagem_lisa_e_rejeitada_cedo(cascata):
    img = np.full((24, 24), 128.0)
    s, s2 = imagem_integral(img), imagem_integral(img ** 2)
    passou = avaliar_janelas(cascata, s, s2, np.array([0]), np.array([0]))
    assert passou[0] < 3


@pytest.mark.skipif(not FOTO.exists(), reason="foto de exemplo ausente")
def test_mesma_face_que_opencv(cascata):
    cinza = cv2.imread(str(FOTO), cv2.IMREAD_GRAYSCALE)
    nosso = detectar(cascata, cinza, tamanho_min=64)
    det = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    ref = [tuple(int(v) for v in r) for r in det.detectMultiScale(cinza, 1.1, 5, minSize=(64, 64))]
    assert len(nosso.caixas) == len(ref) == 1
    assert iou(nosso.caixas[0], ref[0]) > 0.9
    # funil: cada estágio recebe no máximo as janelas do anterior
    funil = nosso.rastro.sobreviventes
    assert all(a >= b for a, b in zip(funil, funil[1:]))
    # a janela do rosto passa nos 25 estágios
    x, y, w, h = nosso.caixas[0]
    janela = cv2.resize(cinza[y:y + h, x:x + w], (24, 24), interpolation=cv2.INTER_AREA)
    somas = explicar_janela(cascata, janela)
    assert np.all(somas >= [e.limiar for e in cascata.estagios])


def test_agrupamento():
    caixas = [(100, 100, 50, 50), (102, 101, 50, 50), (99, 98, 52, 52), (300, 300, 40, 40)]
    grupos = agrupar(caixas, min_vizinhos=2)
    assert len(grupos) == 1 and grupos[0][1] == 3
