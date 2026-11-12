"""Pipeline e interface: execução sem câmera."""

import numpy as np

from emocoes import config
from emocoes.interface import JogoImitar, painel_detalhes, painel_reconhecer, pictograma
from emocoes.pipeline import PipelineEmocoes, ResultadoFace


def test_quadro_sem_rosto_nao_falha():
    pipe = PipelineEmocoes()
    quadro = np.full((480, 640, 3), 127, np.uint8)
    assert pipe.processar(quadro) == []


def test_alinhamento_por_caixa():
    pipe = PipelineEmocoes()
    quadro = np.random.default_rng(0).integers(0, 256, (480, 640, 3), dtype=np.uint8)
    from emocoes.algebra import para_cinza, para_uint8

    cinza = para_cinza(quadro)
    r = pipe.alinhar(cinza, para_uint8(cinza), (200, 100, 200, 200))
    assert r.face.shape == (48, 48) and r.face.dtype == np.uint8
    assert r.matriz.shape == (3, 3)


def test_pictogramas_e_paineis():
    for e in config.EMOCOES:
        img = pictograma(e)
        assert img.shape == (160, 160, 3)
        # o flood fill pintou o interior com a cor da emoção
        assert tuple(img[80, 50]) == config.CORES_BGR[e]
    r = ResultadoFace(caixa=(0, 0, 10, 10), olhos=None, matriz=np.eye(3), face=np.zeros((48, 48), np.uint8),
                      probabilidades=np.array([0.05, 0.05, 0.05, 0.6, 0.1, 0.1, 0.05]), emocoes=config.EMOCOES)
    assert r.emocao == "alegria" and not r.incerto
    painel = painel_reconhecer(600, [r], True)
    assert painel.shape == (600, 360, 3)
    assert painel_detalhes(r).ndim == 3
    jogo = JogoImitar(config.EMOCOES)
    assert jogo.painel(600, 0.3).shape == (600, 360, 3)
