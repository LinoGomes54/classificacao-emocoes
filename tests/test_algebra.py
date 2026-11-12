"""Valida as implementações de Álgebra Linear contra o OpenCV."""

import cv2
import numpy as np
import pytest

from emocoes import algebra as al
from emocoes.pipeline import matriz_alinhamento

RNG = np.random.default_rng(0)


@pytest.fixture
def imagem():
    # imagem suave + ruído, para que o teste tenha bordas e regiões planas
    y, x = np.mgrid[0:60, 0:80]
    base = 128 + 60 * np.sin(x / 7.0) * np.cos(y / 9.0)
    return np.clip(base + RNG.normal(0, 10, base.shape), 0, 255).astype(np.uint8)


def test_cinza_igual_opencv():
    img = RNG.integers(0, 256, (40, 50, 3), dtype=np.uint8)
    nosso = al.para_uint8(al.para_cinza(img))
    ref = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    assert np.abs(nosso.astype(int) - ref.astype(int)).max() <= 1


def test_convolucao_igual_filter2d(imagem):
    k = RNG.normal(size=(5, 5))
    nosso = al.convoluir2d(imagem, k)
    # filter2D faz correlação; convolução = correlação com o kernel girado 180°
    ref = cv2.filter2D(imagem.astype(np.float64), -1, k[::-1, ::-1], borderType=cv2.BORDER_REFLECT_101)
    assert np.allclose(nosso, ref)


def test_sobel_igual_opencv(imagem):
    gx, gy = al.gradientes(imagem)
    assert np.allclose(gx, cv2.Sobel(imagem.astype(np.float64), cv2.CV_64F, 1, 0, ksize=3))
    assert np.allclose(gy, cv2.Sobel(imagem.astype(np.float64), cv2.CV_64F, 0, 1, ksize=3))


def test_gaussiano_normalizado_e_posto_1():
    g = al.kernel_gaussiano(7, 1.5)
    assert np.isclose(g.sum(), 1.0)
    assert np.linalg.matrix_rank(g) == 1           # separável: g = u uᵀ
    assert np.allclose(g, g.T)


def test_gaussiano_igual_opencv(imagem):
    g = al.kernel_gaussiano(5, 1.2)
    ref = cv2.GaussianBlur(imagem.astype(np.float64), (5, 5), 1.2, borderType=cv2.BORDER_REFLECT_101)
    assert np.allclose(al.convoluir2d(imagem, g), ref, atol=1e-6)


def test_equalizacao_igual_opencv(imagem):
    nosso = al.equalizar_histograma(imagem)
    ref = cv2.equalizeHist(imagem)
    assert np.abs(nosso.astype(int) - ref.astype(int)).max() <= 1


def test_propriedades_matrizes_homogeneas():
    a, b = 0.3, -1.1
    assert np.allclose(al.rotacao(a) @ al.rotacao(b), al.rotacao(a + b))          # R(a)R(b) = R(a+b)
    assert np.allclose(al.rotacao(a).T @ al.rotacao(a), np.eye(3))                 # R ortogonal
    assert np.allclose(al.translacao(3, 4) @ al.translacao(-3, -4), np.eye(3))     # T⁻¹ = T(−t)
    assert np.isclose(np.linalg.det(al.escala(2, 3)), 6)
    r = al.reflexao_horizontal(10)
    assert np.allclose(r @ r, np.eye(3))                                           # involução
    assert np.allclose(al.aplicar_em_pontos(r, [[0, 5], [9, 1]]), [[9, 5], [0, 1]])


def test_warp_igual_warpaffine(imagem):
    m = al.compor(al.translacao(40, 30), al.rotacao(0.4), al.escala(0.8), al.translacao(-40, -30))
    nosso = al.transformar_imagem(imagem, m, (80, 60))
    ref = cv2.warpAffine(imagem.astype(np.float64), m[:2], (80, 60), flags=cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    assert np.abs(nosso - ref).mean() < 0.5
    assert np.abs(nosso - ref).max() < 10   # OpenCV usa coeficientes em ponto fixo (1/32)


def test_espelhamento_por_matriz(imagem):
    h, w = imagem.shape
    nosso = al.transformar_imagem(imagem, al.reflexao_horizontal(w), (w, h))
    assert np.allclose(nosso, imagem[:, ::-1])


def test_alinhamento_leva_olhos_ao_destino():
    from emocoes import config

    esq, dir_ = np.array([120.0, 210.0]), np.array([190.0, 180.0])   # cabeça inclinada
    m = matriz_alinhamento(esq, dir_)
    pts = al.aplicar_em_pontos(m, [esq, dir_])
    lado = config.TAMANHO_FACE
    meio = lado / 2
    d = config.DIST_OLHOS_REL * lado / 2
    yo = config.ALTURA_OLHOS_REL * lado
    assert np.allclose(pts, [[meio - d, yo], [meio + d, yo]])
