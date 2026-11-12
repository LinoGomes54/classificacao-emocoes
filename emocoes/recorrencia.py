"""Algoritmos definidos por relações de recorrência.

Cada função traz, no docstring, a recorrência que a define. As demonstrações
por indução (caso base + passo indutivo) estão no relatório da Entrega 1 e
são verificadas numericamente em tests/test_recorrencia.py.

Conteúdo:
    * histograma acumulado (CDF)            C(k) = C(k−1) + h(k)
    * imagem integral (tabela de áreas)     S(y,x) = I + S(y−1,x) + S(y,x−1) − S(y−1,x−1)
    * soma de retângulo em O(1)
    * suavização exponencial temporal       P̂_t = α P_t + (1 − α) P̂_{t−1}
    * escalas da janela de detecção         s_k = s_{k−1} · f
    * preenchimento por inundação (flood fill), recursivo e iterativo
    * rasterização de circunferência pelo ponto médio
"""

from __future__ import annotations

import sys

import numpy as np


# ---------------------------------------------------------------------------
# Histograma acumulado
# ---------------------------------------------------------------------------
def histograma_acumulado(hist: np.ndarray) -> np.ndarray:
    """C(0) = h(0);  C(k) = C(k−1) + h(k)  para k ≥ 1.

    Por indução, C(k) = Σ_{j=0}^{k} h(j): número de pixels com nível ≤ k.
    """
    hist = np.asarray(hist, dtype=np.int64)
    c = np.empty_like(hist)
    c[0] = hist[0]
    for k in range(1, len(hist)):
        c[k] = c[k - 1] + hist[k]
    return c


# ---------------------------------------------------------------------------
# Imagem integral
# ---------------------------------------------------------------------------
def imagem_integral_recorrencia(img: np.ndarray) -> np.ndarray:
    """Versão literal da recorrência (didática, O(H·W) com laços Python).

    Usa uma borda de zeros: S tem tamanho (H+1)×(W+1) e
        S(0, x) = S(y, 0) = 0                                   (caso base)
        S(y, x) = I(y−1, x−1) + S(y−1, x) + S(y, x−1) − S(y−1, x−1)
    Teorema (provado por indução em y + x): S(y, x) = Σ_{i<y} Σ_{j<x} I(i, j).
    """
    img = np.asarray(img, dtype=np.float64)
    h, w = img.shape
    s = np.zeros((h + 1, w + 1))
    for y in range(1, h + 1):
        for x in range(1, w + 1):
            s[y, x] = img[y - 1, x - 1] + s[y - 1, x] + s[y, x - 1] - s[y - 1, x - 1]
    return s


def imagem_integral(img: np.ndarray) -> np.ndarray:
    """Mesma tabela S, calculada de forma vetorizada.

    A recorrência 2D se decompõe em duas recorrências 1D (somas acumuladas
    nas linhas e depois nas colunas), que o NumPy executa em C. Aceita também
    um tensor C×H×W (uma integral por canal), usado no HOG.
    """
    img = np.asarray(img, dtype=np.float64)
    pad = [(0, 0)] * (img.ndim - 2) + [(1, 0), (1, 0)]
    return np.pad(img, pad).cumsum(axis=-2).cumsum(axis=-1)


def soma_retangulo(s: np.ndarray, y0: int, x0: int, y1: int, x1: int) -> float:
    """Soma de I[y0:y1, x0:x1] em O(1) por inclusão-exclusão:
    S(y1,x1) − S(y0,x1) − S(y1,x0) + S(y0,x0)."""
    return s[..., y1, x1] - s[..., y0, x1] - s[..., y1, x0] + s[..., y0, x0]


# ---------------------------------------------------------------------------
# Suavização exponencial (filtro temporal entre quadros de vídeo)
# ---------------------------------------------------------------------------
class SuavizadorExponencial:
    """P̂_0 = P_0 ;  P̂_t = α·P_t + (1 − α)·P̂_{t−1}.

    Forma fechada (demonstrada por indução):
        P̂_t = α Σ_{k=0}^{t−1} (1−α)^k P_{t−k} + (1−α)^t P_0
    Os pesos somam 1, logo se cada P_t é um vetor de probabilidades,
    P̂_t também é. Isso estabiliza o rótulo exibido e evita que a interface
    "pisque" entre emoções — importante para reduzir a carga sensorial.
    """

    def __init__(self, alfa: float = 0.35):
        if not 0.0 < alfa <= 1.0:
            raise ValueError("alfa deve estar em (0, 1]")
        self.alfa = alfa
        self.estado: np.ndarray | None = None

    def atualizar(self, p: np.ndarray) -> np.ndarray:
        p = np.asarray(p, dtype=np.float64)
        if self.estado is None or self.estado.shape != p.shape:
            self.estado = p.copy()
        else:
            self.estado = self.alfa * p + (1.0 - self.alfa) * self.estado
        return self.estado

    def reiniciar(self) -> None:
        self.estado = None


def escalas_deteccao(largura: int, altura: int, janela: int = 24, fator: float = 1.1) -> list[float]:
    """Escalas usadas pela janela deslizante do detector Viola-Jones.

    s_0 = 1 ; s_k = s_{k−1}·f  (⇒ s_k = f^k). Continua enquanto a janela
    janela·s_k couber na imagem. O número de níveis é
    n = ⌊ log(min(W,H)/janela) / log f ⌋ + 1.
    """
    escalas = []
    s = 1.0
    while janela * s <= min(largura, altura):
        escalas.append(s)
        s *= fator
    return escalas


# ---------------------------------------------------------------------------
# Preenchimento por inundação (flood fill) — 4-vizinhança
# ---------------------------------------------------------------------------
def flood_fill_recursivo(img: np.ndarray, semente: tuple[int, int], nova_cor: int) -> np.ndarray:
    """Definição recursiva:
        fill(y, x) = ∅                       se (y,x) fora da imagem ou cor ≠ alvo
        fill(y, x) = {(y,x)} ∪ fill(y±1, x) ∪ fill(y, x±1)   caso contrário
    Adequado apenas para regiões pequenas (profundidade de pilha = nº de pixels).
    """
    res = np.array(img, copy=True)
    y0, x0 = semente
    alvo = res[y0, x0]
    if alvo == nova_cor:
        return res
    h, w = res.shape
    limite_antigo = sys.getrecursionlimit()
    sys.setrecursionlimit(max(limite_antigo, h * w + 100))

    def preencher(y: int, x: int) -> None:
        if y < 0 or y >= h or x < 0 or x >= w or res[y, x] != alvo:
            return  # caso base
        res[y, x] = nova_cor
        preencher(y + 1, x)
        preencher(y - 1, x)
        preencher(y, x + 1)
        preencher(y, x - 1)

    try:
        preencher(y0, x0)
    finally:
        sys.setrecursionlimit(limite_antigo)
    return res


def flood_fill(img: np.ndarray, semente: tuple[int, int], nova_cor) -> np.ndarray:
    """Mesma recorrência, com a pilha de chamadas trocada por uma pilha
    explícita (sem risco de estouro). Funciona com imagens de 1 ou 3 canais."""
    res = np.array(img, copy=True)
    h, w = res.shape[:2]
    y0, x0 = semente
    alvo = np.array(res[y0, x0], copy=True)
    nova = np.asarray(nova_cor, dtype=res.dtype)
    if np.array_equal(alvo, nova):
        return res
    pilha = [(y0, x0)]
    while pilha:
        y, x = pilha.pop()
        if y < 0 or y >= h or x < 0 or x >= w or not np.array_equal(res[y, x], alvo):
            continue
        res[y, x] = nova
        pilha.extend(((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)))
    return res


# ---------------------------------------------------------------------------
# Rasterização de circunferência — algoritmo do ponto médio
# ---------------------------------------------------------------------------
def circulo_ponto_medio(cx: int, cy: int, r: int) -> list[tuple[int, int]]:
    """Pontos (x, y) da circunferência de centro (cx, cy) e raio r.

    Trabalha no 2º octante (x de 0 até y) e replica por simetria. A variável
    de decisão segue a recorrência
        p_0 = 1 − r
        p_{k+1} = p_k + 2x_{k+1} + 1                se p_k < 0   (mantém y)
        p_{k+1} = p_k + 2x_{k+1} + 1 − 2y_{k+1}     se p_k ≥ 0   (y ← y − 1)
    onde p_k é o valor de f(x,y) = x² + y² − r² no ponto médio entre os dois
    pixels candidatos. Só usa somas inteiras.
    """
    pontos: set[tuple[int, int]] = set()
    x, y = 0, r
    p = 1 - r
    while x <= y:
        for dx, dy in ((x, y), (y, x), (-x, y), (-y, x), (x, -y), (y, -x), (-x, -y), (-y, -x)):
            pontos.add((cx + dx, cy + dy))
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * x + 1 - 2 * y
    return sorted(pontos)
