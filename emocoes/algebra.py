"""Álgebra Linear aplicada à imagem.

Uma imagem em tons de cinza é tratada como uma matriz I ∈ R^{H×W} e uma
imagem colorida como um tensor I ∈ R^{H×W×3} (cada pixel é um vetor BGR).
Todas as operações deste módulo são escritas explicitamente com NumPy para
que a matemática fique visível; os testes (tests/test_algebra.py) comparam
cada função com a equivalente do OpenCV.

Conteúdo:
    * conversão para cinza como produto escalar  y = w · p
    * convolução 2D discreta (filtros espaciais)
    * kernels: gaussiano (matriz de posto 1) e Sobel
    * equalização de histograma (transformação de intensidade pela CDF)
    * matrizes homogêneas 3×3 de translação, rotação, escala e reflexão
    * mapeamento inverso com interpolação bilinear (warp afim)
"""

from __future__ import annotations

from functools import reduce

import numpy as np

# ---------------------------------------------------------------------------
# 1. Conversão de cor: combinação linear dos canais (ITU-R BT.601)
# ---------------------------------------------------------------------------
# OpenCV armazena os canais na ordem B, G, R.
PESOS_CINZA_BGR = np.array([0.114, 0.587, 0.299])


def para_cinza(img: np.ndarray) -> np.ndarray:
    """Converte BGR -> cinza com Y = 0.114·B + 0.587·G + 0.299·R.

    Para cada pixel p = (B, G, R)ᵀ, Y = wᵀp. Em forma matricial, o tensor
    H×W×3 multiplicado pelo vetor w (3×1) resulta na matriz H×W.
    """
    if img.ndim == 2:
        return img.astype(np.float64)
    return img[..., :3].astype(np.float64) @ PESOS_CINZA_BGR


def para_uint8(img: np.ndarray) -> np.ndarray:
    """Arredonda e satura para o intervalo [0, 255]."""
    return np.clip(np.rint(img), 0, 255).astype(np.uint8)


# ---------------------------------------------------------------------------
# 2. Convolução 2D discreta
# ---------------------------------------------------------------------------
def convoluir2d(img: np.ndarray, kernel: np.ndarray, borda: str = "reflect") -> np.ndarray:
    """Convolução discreta  (I * K)(y, x) = Σ_i Σ_j K(i, j) · I(y − i, x − j).

    Implementação: o kernel é rotacionado 180° (K' = flip(K)) e cada janela
    k×k da imagem com borda refletida é multiplicada elemento a elemento por
    K' e somada (einsum). O resultado tem o mesmo tamanho da entrada.

    O modo de borda "reflect" do NumPy equivale ao BORDER_REFLECT_101 do OpenCV.
    """
    img = np.asarray(img, dtype=np.float64)
    k = np.asarray(kernel, dtype=np.float64)
    if k.shape[0] % 2 == 0 or k.shape[1] % 2 == 0:
        raise ValueError("o kernel deve ter dimensões ímpares")
    k_rot = k[::-1, ::-1]
    ry, rx = k.shape[0] // 2, k.shape[1] // 2
    pad = np.pad(img, ((ry, ry), (rx, rx)), mode=borda)
    janelas = np.lib.stride_tricks.sliding_window_view(pad, k.shape)
    return np.einsum("ijkl,kl->ij", janelas, k_rot)


def kernel_gaussiano(tamanho: int = 5, sigma: float = 1.0) -> np.ndarray:
    """Kernel gaussiano 2D normalizado.

    G(x, y) = exp(−(x² + y²) / 2σ²) / Z. Como exp(−(x²+y²)/2σ²) =
    exp(−x²/2σ²)·exp(−y²/2σ²), a matriz é o produto externo g gᵀ de um vetor
    1D por ele mesmo — uma matriz de posto 1, o que permite aplicar o filtro
    como duas convoluções 1D (separabilidade).
    """
    r = tamanho // 2
    x = np.arange(-r, r + 1, dtype=np.float64)
    g = np.exp(-(x ** 2) / (2.0 * sigma ** 2))
    g /= g.sum()
    return np.outer(g, g)


# Sobel como produto externo: suavização [1 2 1]ᵀ × derivada central.
# Os kernels estão escritos para CONVOLUÇÃO (por isso a derivada é [1 0 −1]):
# após a rotação de 180°, (I * SOBEL_X)(y, x) ≈ 2·∂I/∂x, ou seja, a resposta é
# positiva quando a intensidade cresce para a direita.
_SUAVIZA = np.array([1.0, 2.0, 1.0])
_DERIVA = np.array([1.0, 0.0, -1.0])
SOBEL_X = np.outer(_SUAVIZA, _DERIVA)
SOBEL_Y = np.outer(_DERIVA, _SUAVIZA)

LAPLACIANO = np.array([[0.0, 1.0, 0.0], [1.0, -4.0, 1.0], [0.0, 1.0, 0.0]])


def gradientes(img: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Retorna (Gx, Gy) pelo operador de Sobel."""
    return convoluir2d(img, SOBEL_X), convoluir2d(img, SOBEL_Y)


def magnitude_orientacao(gx: np.ndarray, gy: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """|∇I| = sqrt(Gx² + Gy²) e θ = atan2(Gy, Gx) reduzido a [0, π) (sem sinal)."""
    mag = np.hypot(gx, gy)
    ang = np.mod(np.arctan2(gy, gx), np.pi)
    return mag, ang


# ---------------------------------------------------------------------------
# 3. Equalização de histograma
# ---------------------------------------------------------------------------
def equalizar_histograma(img_u8: np.ndarray) -> np.ndarray:
    """s_k = round( (CDF(k) − CDF_min) / (N − CDF_min) · 255 ).

    A CDF é obtida pela relação de recorrência CDF(k) = CDF(k−1) + h(k)
    (ver recorrencia.histograma_acumulado). A transformação é monótona, logo
    preserva a ordem dos níveis de cinza e espalha o contraste.
    """
    from .recorrencia import histograma_acumulado

    img_u8 = np.asarray(img_u8, dtype=np.uint8)
    hist = np.bincount(img_u8.ravel(), minlength=256)
    cdf = histograma_acumulado(hist)
    nao_nulos = cdf[cdf > 0]
    cdf_min = nao_nulos[0]
    total = cdf[-1]
    if total == cdf_min:  # imagem constante
        return img_u8.copy()
    lut = np.rint((cdf - cdf_min) / (total - cdf_min) * 255.0)
    lut = np.clip(lut, 0, 255).astype(np.uint8)
    return lut[img_u8]


# ---------------------------------------------------------------------------
# 4. Transformações geométricas em coordenadas homogêneas
# ---------------------------------------------------------------------------
# Um ponto (x, y) é representado por p = (x, y, 1)ᵀ. Assim translação, que não
# é linear em R², passa a ser uma multiplicação de matriz 3×3, e uma
# sequência de transformações se reduz ao PRODUTO das matrizes.
def translacao(tx: float, ty: float) -> np.ndarray:
    return np.array([[1.0, 0.0, tx], [0.0, 1.0, ty], [0.0, 0.0, 1.0]])


def rotacao(theta: float) -> np.ndarray:
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


def escala(sx: float, sy: float | None = None) -> np.ndarray:
    sy = sx if sy is None else sy
    return np.array([[sx, 0.0, 0.0], [0.0, sy, 0.0], [0.0, 0.0, 1.0]])


def reflexao_horizontal(largura: int) -> np.ndarray:
    """Espelha a imagem: x' = (W − 1) − x. É T(W−1, 0) · diag(−1, 1, 1)."""
    return translacao(largura - 1, 0.0) @ escala(-1.0, 1.0)


def compor(*matrizes: np.ndarray) -> np.ndarray:
    """compor(A, B, C) = A · B · C  (C é aplicada primeiro ao ponto)."""
    return reduce(np.matmul, matrizes)


def aplicar_em_pontos(m: np.ndarray, pontos: np.ndarray) -> np.ndarray:
    """Aplica M a uma lista N×2 de pontos usando coordenadas homogêneas."""
    pontos = np.atleast_2d(np.asarray(pontos, dtype=np.float64))
    homog = np.hstack([pontos, np.ones((len(pontos), 1))])
    res = homog @ m.T
    return res[:, :2] / res[:, 2:3]


def amostrar_bilinear(img: np.ndarray, x: np.ndarray, y: np.ndarray, borda: float = 0.0) -> np.ndarray:
    """Interpolação bilinear em coordenadas reais (x, y).

    Com x0 = ⌊x⌋, y0 = ⌊y⌋, a = x − x0, b = y − y0:
        f(x, y) = (1−a)(1−b)·I[y0, x0] + a(1−b)·I[y0, x0+1]
                + (1−a)b·I[y0+1, x0] + ab·I[y0+1, x0+1]
    Fora da imagem o valor é `borda`.
    """
    img = np.asarray(img, dtype=np.float64)
    h, w = img.shape[:2]
    extra = ((0, 0),) * (img.ndim - 2)
    pad = np.pad(img, ((1, 1), (1, 1)) + extra, mode="constant", constant_values=borda)
    xp, yp = x + 1.0, y + 1.0
    x0 = np.floor(xp).astype(np.int64)
    y0 = np.floor(yp).astype(np.int64)
    fora = (x0 < 0) | (y0 < 0) | (x0 > w) | (y0 > h)
    x0c = np.clip(x0, 0, w)
    y0c = np.clip(y0, 0, h)
    a = xp - x0
    b = yp - y0
    if img.ndim == 3:
        a, b = a[..., None], b[..., None]
    v = ((1 - a) * (1 - b) * pad[y0c, x0c] + a * (1 - b) * pad[y0c, x0c + 1]
         + (1 - a) * b * pad[y0c + 1, x0c] + a * b * pad[y0c + 1, x0c + 1])
    v[fora] = borda
    return v


def transformar_imagem(img: np.ndarray, m: np.ndarray, tamanho: tuple[int, int], borda: float = 0.0) -> np.ndarray:
    """Warp afim por MAPEAMENTO INVERSO.

    Para cada pixel de destino p' = (x', y', 1)ᵀ calcula-se a origem
    p = M⁻¹ p' e amostra-se a imagem de entrada em p com interpolação
    bilinear. Percorrer o destino (e não a origem) garante que nenhum pixel
    de saída fique sem valor (sem "buracos").

    tamanho = (largura, altura) da saída.
    """
    largura, altura = tamanho
    m_inv = np.linalg.inv(m)
    ys, xs = np.mgrid[0:altura, 0:largura]
    destino = np.stack([xs.ravel(), ys.ravel(), np.ones(xs.size)]).astype(np.float64)
    origem = m_inv @ destino
    x = (origem[0] / origem[2]).reshape(altura, largura)
    y = (origem[1] / origem[2]).reshape(altura, largura)
    return amostrar_bilinear(img, x, y, borda)
