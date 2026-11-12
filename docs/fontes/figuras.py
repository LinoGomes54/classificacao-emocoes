"""Gera as figuras dos relatórios a partir do pipeline real.

    python docs/fontes/figuras.py

Usa docs/figuras/foto_exemplo_nasa.png (Eileen Collins, NASA — domínio público).
"""

from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

import cv2  # noqa: E402
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from emocoes import config  # noqa: E402
from emocoes.algebra import gradientes, magnitude_orientacao, para_cinza, para_uint8  # noqa: E402
from emocoes.caracteristicas import preparar_face, visualizar_hog  # noqa: E402
from emocoes.interface import desenhar_faces, escrever, pictograma, pictograma_incerto  # noqa: E402
from emocoes.pipeline import PipelineEmocoes  # noqa: E402
from emocoes.recorrencia import SuavizadorExponencial, imagem_integral  # noqa: E402

FIG = RAIZ / "docs" / "figuras"
plt.rcParams.update({"font.family": "Cambria", "font.size": 10})


def rgb(img):
    return img[..., ::-1] if img.ndim == 3 else img


def pipeline_etapas() -> dict:
    foto = cv2.imread(str(FIG / "foto_exemplo_nasa.png"))
    pipe = PipelineEmocoes()
    r = pipe.processar(foto, suavizar=False)[0]
    cinza = para_cinza(foto)
    gx, gy = gradientes(cinza)
    mag, _ = magnitude_orientacao(gx, gy)
    s = imagem_integral(cinza)
    det = foto.copy()
    desenhar_faces(det, [r])
    x, y, w, h = r.caixa
    y0, y1, x0, x1 = max(0, y - h // 2), y + h + h // 2, max(0, x - w // 2), x + w + w // 2
    prep = preparar_face(r.face)

    paineis = [
        (rgb(det[y0:y1, x0:x1]), "1. Detecção (Viola-Jones)\ne olhos (pontos verdes)", None),
        (gx[y0:y1, x0:x1], "2. Gx = I * Sobel_x", "RdBu"),
        (mag[y0:y1, x0:x1], "3. Magnitude |∇I|", "gray"),
        (s[1:, 1:], "4. Imagem integral S(y,x)\n(imagem inteira)", "viridis"),
        (r.face, "5. Face alinhada 48×48\n(warp M = T·S·R·T)", "gray"),
        (prep, "6. Equalização + Gauss", "gray"),
        (visualizar_hog(prep, 6), "7. HOG (8×8 células,\n9 orientações)", "gray"),
    ]
    paineis.insert(0, (rgb(foto), "0. Quadro de entrada\n512×512×3 (BGR)", None))
    fig, eixos = plt.subplots(2, 4, figsize=(10, 6.2))
    for ax, (img, titulo, cmap) in zip(eixos.ravel(), paineis):
        if cmap == "RdBu":
            lim = np.abs(img).max()
            ax.imshow(img, cmap=cmap, vmin=-lim, vmax=lim)
        else:
            ax.imshow(img, cmap=cmap)
        ax.set_title(titulo, fontsize=10)
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(FIG / "pipeline_etapas.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    # Kernels e face alinhada lado a lado com a original para a seção de transformações
    fig, eixos = plt.subplots(1, 2, figsize=(6.5, 3.0))
    eixos[0].imshow(rgb(foto[y0:y1, x0:x1]))
    if r.olhos:
        for o in r.olhos:
            eixos[0].plot(o[0] - x0, o[1] - y0, "o", color="#3fbf5f", ms=5)
        eixos[0].plot([r.olhos[0][0] - x0, r.olhos[1][0] - x0], [r.olhos[0][1] - y0, r.olhos[1][1] - y0],
                      "-", color="#3fbf5f", lw=1)
    eixos[0].set_title("Entrada: olhos detectados", fontsize=10)
    eixos[1].imshow(r.face, cmap="gray")
    lado = config.TAMANHO_FACE
    d = config.DIST_OLHOS_REL * lado / 2
    yo = config.ALTURA_OLHOS_REL * lado
    eixos[1].plot([lado / 2 - d, lado / 2 + d], [yo, yo], "o-", color="#3fbf5f", ms=5, lw=1)
    eixos[1].set_title("Saída: p' = M p (48×48)", fontsize=10)
    for ax in eixos:
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(FIG / "alinhamento.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    return {"olhos": r.olhos, "matriz": r.matriz, "caixa": r.caixa}


def pictogramas() -> None:
    imgs = []
    for e in config.EMOCOES:
        img = pictograma(e).copy()
        imgs.append(img)
    imgs.append(pictograma_incerto())
    fig, eixos = plt.subplots(1, 8, figsize=(12, 1.9))
    for ax, img, nome in zip(eixos, imgs, [config.ROTULOS[e] for e in config.EMOCOES] + ["Incerto"]):
        ax.imshow(rgb(img))
        ax.set_title(nome, fontsize=11)
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(FIG / "pictogramas.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def suavizacao() -> None:
    rng = np.random.default_rng(3)
    t = np.arange(60)
    verdade = np.where(t < 30, 0.25, 0.75)
    ruido = np.clip(verdade + rng.normal(0, 0.18, t.size), 0, 1)
    suav = SuavizadorExponencial(config.ALFA_SUAVIZACAO)
    est = [suav.atualizar(np.array([p, 1 - p]))[0] for p in ruido]
    fig, eixos = plt.subplots(1, 2, figsize=(10, 2.8))
    eixos[0].plot(t, ruido, color="#c9c3bb", lw=1.2, label=r"$P_t$ (quadro a quadro)")
    eixos[0].plot(t, est, color="#3a6ea5", lw=2, label=r"$\hat{P}_t$ (suavizado, $\alpha$ = 0,35)")
    eixos[0].axhline(config.LIMIAR_CONFIANCA, color="#b0573f", ls="--", lw=1, label="limiar de confiança")
    eixos[0].set_xlabel("quadro t")
    eixos[0].set_ylabel("probabilidade de 'alegria'")
    eixos[0].legend(fontsize=8, frameon=False)
    eixos[0].spines[["top", "right"]].set_visible(False)
    k = np.arange(15)
    for alfa, cor in ((0.35, "#3a6ea5"), (0.7, "#b0573f")):
        eixos[1].bar(k + (0.2 if alfa == 0.7 else -0.2), alfa * (1 - alfa) ** k, width=0.4, color=cor,
                     label=f"α = {alfa}")
    eixos[1].set_xlabel("idade do quadro k")
    eixos[1].set_ylabel(r"peso $\alpha(1-\alpha)^k$")
    eixos[1].legend(fontsize=8, frameon=False)
    eixos[1].spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "suavizacao.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def flood_e_circulo() -> None:
    from emocoes.recorrencia import circulo_ponto_medio, flood_fill

    lado = 25
    img = np.zeros((lado, lado), np.uint8)
    for x, y in circulo_ponto_medio(12, 12, 9):
        img[y, x] = 1
    cheio = flood_fill(img, (12, 12), 2)
    fig, eixos = plt.subplots(1, 2, figsize=(6, 3))
    cmap = matplotlib.colors.ListedColormap(["#f5f1ec", "#2d343c", "#ebc85a"])
    for ax, m, t in ((eixos[0], img, "Ponto médio (r = 9)"), (eixos[1], cheio, "Flood fill a partir de (12, 12)")):
        ax.imshow(m, cmap=cmap, vmin=0, vmax=2)
        ax.set_xticks(np.arange(-0.5, lado, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, lado, 1), minor=True)
        ax.grid(which="minor", color="#ddd6cc", lw=0.4)
        ax.tick_params(which="both", length=0, labelbottom=False, labelleft=False)
        ax.set_title(t, fontsize=10)
    fig.tight_layout()
    fig.savefig(FIG / "rasterizacao.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def telas() -> None:
    """Capturas da interface com probabilidades ilustrativas (sem modelo treinado)."""
    from emocoes.interface import JogoImitar, painel_detalhes, painel_reconhecer

    foto = cv2.imread(str(FIG / "foto_exemplo_nasa.png"))
    pipe = PipelineEmocoes()
    r = pipe.processar(foto, suavizar=False)[0]
    r.emocoes = config.EMOCOES
    r.probabilidades = np.array([0.02, 0.01, 0.03, 0.78, 0.04, 0.05, 0.07])
    quadro = cv2.resize(foto, (600, 600))
    f = 600 / foto.shape[0]
    from dataclasses import replace

    rt = replace(r, caixa=tuple(int(v * f) for v in r.caixa), olhos=tuple(o * f for o in r.olhos))
    desenhar_faces(quadro, [rt])
    det = painel_detalhes(r)
    quadro[-det.shape[0]:, :det.shape[1]] = det
    cv2.imwrite(str(FIG / "tela_reconhecer.png"), np.hstack([quadro, painel_reconhecer(600, [r], True)]))
    jogo = JogoImitar(config.EMOCOES)
    jogo.alvo = "surpresa"
    quadro2 = cv2.resize(foto, (600, 600))
    desenhar_faces(quadro2, [rt])
    cv2.imwrite(str(FIG / "tela_jogo.png"), np.hstack([quadro2, jogo.painel(600, 0.45)]))


def viola_jones() -> dict:
    """Figuras da explicação do detector (reimplementação em emocoes/viola_jones.py)."""
    from emocoes.viola_jones import CascataHaar, desenhar_caracteristicas, detectar, explicar_janela

    foto = cv2.imread(str(FIG / "foto_exemplo_nasa.png"))
    cinza = para_uint8(para_cinza(foto))
    cascata = CascataHaar.carregar()
    res = detectar(cascata, cinza, tamanho_min=max(48, min(cinza.shape) // 8))
    x, y, w, h = res.caixas[0]
    rosto = cv2.resize(cinza[y:y + h, x:x + w], (24, 24), interpolation=cv2.INTER_AREA)
    fundo = cv2.resize(cinza[y:y + h, x + 2 * w:x + 3 * w], (24, 24), interpolation=cv2.INTER_AREA)
    somas_rosto = explicar_janela(cascata, rosto)
    somas_fundo = explicar_janela(cascata, fundo)

    # 1) Características do estágio 1 sobre o rosto
    painel = desenhar_caracteristicas(cascata, rosto, estagio=0, quantas=4)
    lado = painel.shape[0]
    fig, eixos = plt.subplots(1, 4, figsize=(10, 2.9))
    for i, ax in enumerate(eixos):
        ax.imshow(rgb(painel[:, i * lado:(i + 1) * lado]))
        j = cascata.estagios[0].caracteristica[i]
        pesos = [r[4] for r in cascata.retangulos[j] if r[4] != 0]
        ax.set_title(f"característica {j} (pesos {', '.join(f'{p:+.0f}' for p in pesos)})", fontsize=9)
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(FIG / "haar_caracteristicas.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    # 2) Funil da cascata e votos por estágio
    funil = res.rastro.sobreviventes
    k = np.arange(1, len(cascata.estagios) + 1)
    fig, eixos = plt.subplots(1, 2, figsize=(11, 3.2))
    eixos[0].bar(k[:len(funil)], funil, color="#3a6ea5")
    eixos[0].set_yscale("log")
    eixos[0].set_yticks([10, 100, 1000, 10000, 100000])
    eixos[0].yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
        lambda v, _: f"{int(v):,}".replace(",", ".")))
    eixos[0].yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    eixos[0].set_xlabel("estágio da cascata")
    eixos[0].set_ylabel("janelas que entram (escala log)")
    eixos[0].set_title(f"{funil[0]:,} janelas → {len(res.caixas)} rosto".replace(",", "."), fontsize=10)
    limiares = [e.limiar for e in cascata.estagios]
    eixos[1].plot(k, limiares, "--", color="#b0573f", lw=1.2, label="limiar $T_k$")
    eixos[1].plot(k, somas_rosto, "o-", color="#3a6ea5", ms=3.5, lw=1.5, label="janela do rosto: $H_k$")
    eixos[1].plot([1], [somas_fundo[0]], "s", color="#7a7a7a", ms=6, label="janela de fundo (eliminada)")
    eixos[1].set_xlabel("estágio da cascata")
    eixos[1].set_ylabel("soma dos votos")
    eixos[1].legend(fontsize=8, frameon=False)
    for ax in eixos:
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "haar_funil.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    return {"funil": funil, "caixa": res.caixas[0], "aval": res.rastro.classificadores_avaliados,
            "janelas": res.rastro.janelas_avaliadas, "fundo1": somas_fundo[0], "rosto1": somas_rosto[0]}


if __name__ == "__main__":
    print(viola_jones())
    info = pipeline_etapas()
    pictogramas()
    suavizacao()
    flood_e_circulo()
    telas()
    np.set_printoptions(precision=4, suppress=True)
    print("olhos:", info["olhos"], "\nM =\n", info["matriz"], "\ncaixa:", info["caixa"])
