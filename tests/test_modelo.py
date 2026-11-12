"""HOG, PCA e softmax: propriedades matemáticas e funcionamento ponta a ponta."""

import numpy as np

from emocoes import caracteristicas as car
from emocoes.modelo import PCA, ModeloEmocoes, RegressaoSoftmax, matriz_confusao, pesos_balanceados, softmax

RNG = np.random.default_rng(2)


def test_hog_dimensao_e_invariancia_a_brilho():
    face = RNG.random((48, 48))
    v = car.hog(face)
    assert v.shape == (car.dimensao_hog(),) == (1764,)
    assert np.all(v >= 0)
    # normalização por bloco ⇒ multiplicar o contraste não muda o descritor
    assert np.allclose(car.hog(face * 3.0), v, atol=1e-6)


def test_hog_orientacao_dominante():
    img = np.zeros((48, 48))
    img[:, 24:] = 1.0                                  # borda vertical → gradiente horizontal (θ ≈ 0)
    cel = car.histogramas_celulas(img)
    hist = cel[:, 3:5].sum(axis=(0, 1))                # células que tocam a borda
    assert hist.argmax() in (0, 8)                     # intervalos vizinhos de 0 e π


def test_histogramas_celulas_integral_vs_direto():
    from emocoes.algebra import gradientes, magnitude_orientacao

    img = RNG.random((48, 48))
    cel = car.histogramas_celulas(img)
    mag, _ = magnitude_orientacao(*gradientes(img))
    # a soma dos votos de cada célula é a soma das magnitudes da célula
    assert np.allclose(cel.sum(-1), mag.reshape(8, 6, 8, 6).sum(axis=(1, 3)))


def test_softmax_estavel():
    s = np.array([[1000.0, 1001.0, 1002.0]])
    p = softmax(s)
    assert np.isclose(p.sum(), 1.0) and np.all(np.isfinite(p))
    assert np.allclose(p, softmax(s - 1000))


def test_pca_ortonormal_e_variancia():
    x = RNG.normal(size=(300, 20)) @ RNG.normal(size=(20, 20))
    pca = PCA(variancia=0.99, branquear=True).ajustar(x)
    v = pca.componentes
    assert np.allclose(v.T @ v, np.eye(v.shape[1]))   # VᵀV = I
    z = pca.transformar(x)
    assert np.allclose(np.cov(z.T), np.eye(z.shape[1]), atol=1e-6)   # branqueado
    assert pca.razao_variancia.sum() >= 0.99
    erro = np.abs(pca.reconstruir(z) - x).mean() / np.abs(x).mean()
    assert erro < 0.15


def test_gradiente_softmax_numerico():
    z = RNG.normal(size=(30, 4))
    y = RNG.integers(0, 3, 30)
    clf = RegressaoSoftmax(3, lambda_l2=0.01)
    clf.w, clf.b = RNG.normal(size=(4, 3)), np.zeros(3)
    p = clf.proba(z)
    grad = z.T @ (p - np.eye(3)[y]) / len(y) + clf.lambda_l2 * clf.w
    num = np.zeros_like(clf.w)
    h = 1e-6
    for i in range(4):
        for j in range(3):
            clf.w[i, j] += h
            mais = clf.perda(z, y)
            clf.w[i, j] -= 2 * h
            menos = clf.perda(z, y)
            clf.w[i, j] += h
            num[i, j] = (mais - menos) / (2 * h)
    assert np.allclose(grad, num, atol=1e-5)


def test_treino_ponta_a_ponta_e_persistencia(tmp_path):
    # três "emoções" sintéticas: padrões de borda em regiões diferentes da face
    def face(classe):
        f = RNG.normal(0.5, 0.08, (48, 48))
        if classe == 0:
            f[30:36, 12:36] += 0.4      # "boca" horizontal
        elif classe == 1:
            f[8:40, 20:26] += 0.4       # faixa vertical
        else:
            f[10:16, 6:42] -= 0.4       # "sobrancelhas"
        return (np.clip(f, 0, 1) * 255).astype(np.uint8)

    y = np.repeat([0, 1, 2], 40)
    x = np.array([car.extrair(face(c)) for c in y])
    emocoes = ["alegria", "tristeza", "surpresa"]
    modelo = ModeloEmocoes.treinar(x, y, emocoes, epocas=40, verbose=False)
    yt = np.repeat([0, 1, 2], 15)
    xt = np.array([car.extrair(face(c)) for c in yt])
    assert (modelo.prever(xt) == yt).mean() > 0.9

    caminho = tmp_path / "m.npz"
    modelo.salvar(caminho)
    outro = ModeloEmocoes.carregar(caminho)
    assert outro.emocoes == emocoes
    assert np.allclose(outro.proba(xt), modelo.proba(xt))

    m = matriz_confusao(yt, modelo.prever(xt), 3)
    assert m.sum() == len(yt)


def test_pesos_balanceados():
    y = np.array([0] * 90 + [1] * 10)
    w = pesos_balanceados(y, 2)
    assert np.isclose((w[y]).sum(), len(y))             # média 1
    assert w[1] > w[0]
