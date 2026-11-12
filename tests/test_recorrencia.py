"""Verificação numérica das recorrências e das fórmulas fechadas provadas por indução."""

import cv2
import numpy as np

from emocoes import recorrencia as rc

RNG = np.random.default_rng(1)


def test_histograma_acumulado():
    h = RNG.integers(0, 50, 256)
    c = rc.histograma_acumulado(h)
    assert np.array_equal(c, np.cumsum(h))
    # forma fechada C(k) = Σ_{j≤k} h(j)
    for k in (0, 10, 255):
        assert c[k] == h[: k + 1].sum()


def test_imagem_integral_tres_formas():
    img = RNG.integers(0, 256, (23, 31)).astype(np.float64)
    s_rec = rc.imagem_integral_recorrencia(img)
    s_vet = rc.imagem_integral(img)
    s_cv = cv2.integral(img.astype(np.uint8)).astype(np.float64)
    assert np.allclose(s_rec, s_vet)
    assert np.allclose(s_vet, s_cv)
    # teorema: S(y, x) = Σ_{i<y} Σ_{j<x} I(i, j)
    assert np.isclose(s_rec[17, 9], img[:17, :9].sum())


def test_soma_retangulo_O1():
    img = RNG.random((40, 40))
    s = rc.imagem_integral(img)
    for _ in range(50):
        y0, y1 = sorted(RNG.integers(0, 41, 2))
        x0, x1 = sorted(RNG.integers(0, 41, 2))
        assert np.isclose(rc.soma_retangulo(s, y0, x0, y1, x1), img[y0:y1, x0:x1].sum())


def test_suavizacao_forma_fechada_e_soma_1():
    alfa = 0.35
    seq = RNG.dirichlet(np.ones(7), size=20)           # 20 vetores de probabilidade
    suav = rc.SuavizadorExponencial(alfa)
    for p in seq:
        est = suav.atualizar(p)
        assert np.isclose(est.sum(), 1.0)              # continua sendo distribuição
    t = len(seq) - 1
    fechada = alfa * sum((1 - alfa) ** k * seq[t - k] for k in range(t)) + (1 - alfa) ** t * seq[0]
    assert np.allclose(est, fechada)


def test_escalas_deteccao():
    esc = rc.escalas_deteccao(640, 480, 24, 1.1)
    assert np.allclose(esc, 1.1 ** np.arange(len(esc)))
    n_formula = int(np.floor(np.log(480 / 24) / np.log(1.1))) + 1
    assert len(esc) == n_formula


def _regiao_teste():
    img = np.zeros((30, 30), np.uint8)
    cv2.circle(img, (15, 15), 10, 255, 1)              # contorno fechado
    cv2.rectangle(img, (0, 0), (29, 29), 255, 1)
    return img


def test_flood_fill_recursivo_iterativo_opencv():
    img = _regiao_teste()
    rec = rc.flood_fill_recursivo(img, (15, 15), 128)
    ite = rc.flood_fill(img, (15, 15), 128)
    ref = img.copy()
    cv2.floodFill(ref, None, (15, 15), 128, loDiff=0, upDiff=0, flags=4)
    assert np.array_equal(rec, ite)
    assert np.array_equal(ite, ref)
    assert (ite == 128).sum() > 0 and ite[2, 2] == 0     # não vaza para fora do círculo


def test_circulo_ponto_medio():
    for r in (1, 5, 17, 40):
        pts = np.array(rc.circulo_ponto_medio(0, 0, r))
        dist = np.hypot(pts[:, 0], pts[:, 1])
        assert np.all(np.abs(dist - r) <= 0.75)          # cada pixel a menos de ~meio pixel da curva
        # 8 simetrias
        conj = set(map(tuple, pts))
        assert all((y, x) in conj and (-x, y) in conj for x, y in conj)
