# Classificação de Emoções Faciais via IA: Tecnologia Assistiva para o TEA

UNIFACS — Campus Santa Mônica · Projeto A3 — **Estruturas Matemáticas e Computação Gráfica** (2026.2)

Professores: Alberlan Lopes, Inácio Borges e Norberto Maciel

**Equipe:** Johan Victor Prazeres Santos (RA 1272312828) · Lino Menezes de Castro (RA 12723114033) · Morgana dos Santos Martins (RA 12723116583)

---

## Comece pelo site

O jeito mais rápido de avaliar o projeto é pelo site **Espelho de Emoções**. Ele só precisa do
Python instalado (3.10 ou mais novo); não é preciso instalar nenhuma biblioteca. Na pasta do projeto, rode:

```bash
python abrir_site.py
```

O site abre sozinho no navegador, em `http://localhost:8000`. Deixe o terminal aberto enquanto usa
o site; para fechar, aperte `Ctrl+C`.

**Roteiro sugerido para a correção:**

1. **Por que importa:** o problema do TEA, a proposta e as escolhas de design assistivo.
2. **Como funciona:** as 9 etapas do pipeline calculadas na hora, no navegador, sobre uma foto de
   exemplo (ou uma foto sua). Cada etapa mostra a imagem, a fórmula e os números: produto escalar,
   convolução, imagem integral, detector Viola-Jones com o funil da cascata, matriz de alinhamento,
   equalização, HOG, PCA, softmax e suavização.
3. **Experimente:** sem webcam, clique em **Simular sem câmera** e veja o detector, o alinhamento e
   o jogo funcionando. Com webcam, clique em **Ligar a câmera**, faça a **Calibração** (grave cada
   expressão) e depois teste **Reconhecer** e **Jogo**.

O restante deste README descreve o protótipo em Python, que tem a mesma matemática, os testes
automáticos e os comandos de linha.

## O que é

Um protótipo que olha para o rosto de uma pessoa pela webcam e mostra, de forma
simples e calma, **qual emoção ela está expressando**: um pictograma, uma palavra e uma frase
literal ("A pessoa está feliz. Ela está sorrindo."). Ele existe em duas formas:

- **Aplicativo de desktop em Python** (`python main.py camera`), com a matemática em NumPy e os testes;
- **Site Espelho de Emoções** (`python abrir_site.py`), que roda a mesma matemática no navegador e
  explica o projeto em páginas. É a porta de entrada recomendada.

Ele foi pensado como **tecnologia assistiva para pessoas no Transtorno do Espectro Autista (TEA)**,
que muitas vezes têm dificuldade em reconhecer expressões faciais. São três modos:

| Modo | Para quê |
|---|---|
| **Calibração** | Grava exemplos das expressões de uma pessoa e treina um modelo só para ela. |
| **Reconhecer** | A câmera aponta para um familiar ou terapeuta; o app traduz a expressão dele em pictograma + palavra. |
| **Jogo "Imite a emoção"** | O app mostra uma emoção-alvo; a criança tenta fazer a mesma cara. Ao acertar por 1,5 s aparece "Muito bem!". Sem som e sem punição. |

Escolhas de design para o público com TEA: cores suaves e fixas por emoção, nada piscando,
rótulo estabilizado por um filtro temporal e, quando o modelo não tem certeza, a mensagem
**"Não tenho certeza"** em vez de um palpite errado.

Todo o processamento é **local**: nenhuma imagem sai do computador.

## Pipeline

```
quadro BGR → cinza (y = w·p) → Viola-Jones (faces) → olhos → warp afim M = T·S·R·T⁻¹ → face 48×48
          → equalização (CDF) → filtro gaussiano → Sobel → HOG (imagens integrais) → PCA → softmax
          → média móvel exponencial P̂ₜ = αPₜ + (1−α)P̂ₜ₋₁ → interface
```

As operações matemáticas foram **implementadas à mão com NumPy** e cada uma é comparada com a
equivalente do OpenCV nos testes automáticos:

| Conceito | Onde está | Teste |
|---|---|---|
| Cinza como produto escalar wᵀp | `emocoes/algebra.py` · `para_cinza` | `test_cinza_igual_opencv` |
| Convolução 2D, kernel gaussiano (posto 1), Sobel | `algebra.py` · `convoluir2d` | `test_convolucao_igual_filter2d`, `test_sobel_igual_opencv` |
| Equalização de histograma | `algebra.py` · `equalizar_histograma` | `test_equalizacao_igual_opencv` |
| Matrizes homogêneas (T, R, S, reflexão) | `algebra.py` | `test_propriedades_matrizes_homogeneas` |
| Warp por mapeamento inverso + bilinear | `algebra.py` · `transformar_imagem` | `test_warp_igual_warpaffine` |
| Alinhamento pelos olhos M = T·S·R(−θ)·T(−c) | `pipeline.py` · `matriz_alinhamento` | `test_alinhamento_leva_olhos_ao_destino` |
| Imagem integral (recorrência 2D) | `recorrencia.py` | `test_imagem_integral_tres_formas` |
| Histograma acumulado, suavização exponencial | `recorrencia.py` | `test_histograma_acumulado`, `test_suavizacao_forma_fechada_e_soma_1` |
| Escalas do detector sₖ = 1,1ᵏ | `recorrencia.py` · `escalas_deteccao` | `test_escalas_deteccao` |
| Flood fill (recursivo e iterativo), círculo do ponto médio | `recorrencia.py` (usados nos pictogramas) | `test_flood_fill_...`, `test_circulo_ponto_medio` |
| HOG com imagens integrais | `caracteristicas.py` | `test_hog_*`, `test_histogramas_celulas_integral_vs_direto` |
| PCA (autovetores da covariância) | `modelo.py` · `PCA` | `test_pca_ortonormal_e_variancia` |
| Regressão softmax + gradiente | `modelo.py` · `RegressaoSoftmax` | `test_gradiente_softmax_numerico` |
| Detector Viola-Jones (Haar + cascata AdaBoost) refeito a partir do modelo do OpenCV | `viola_jones.py` | `test_mesma_face_que_opencv` e mais 5 |

## Estrutura do repositório

```
classificacao-emocoes/
├── abrir_site.py           # abre o site no navegador (só precisa do Python)
├── web/                    # site Espelho de Emoções (HTML, CSS e o motor de visão em JavaScript)
├── main.py                 # linha de comando: calibrar, camera, treinar, avaliar, imagem, demo, explicar, site
├── requirements.txt
├── emocoes/
│   ├── config.py           # emoções, cores, frases, parâmetros
│   ├── algebra.py          # Álgebra Linear: convolução, filtros, matrizes homogêneas, warp
│   ├── recorrencia.py      # recorrências: imagem integral, CDF, EMA, flood fill, ponto médio
│   ├── caracteristicas.py  # pré-processamento + HOG
│   ├── modelo.py           # PCA + regressão softmax (NumPy) e persistência .npz
│   ├── dataset.py          # leitura do FER-2013 (pastas ou CSV) e das calibrações
│   ├── pipeline.py         # detecção, alinhamento e classificação de um quadro
│   ├── interface.py        # painel assistivo, pictogramas, jogo "Imite a emoção"
│   └── viola_jones.py      # detector de faces refeito em NumPy, para explicar a IA
├── tests/                  # 34 testes (pytest)
├── exemplos/               # foto de exemplo para testar sem câmera (NASA, domínio público)
├── modelos/                # modelos treinados (.npz)
└── dados/                  # bases e calibrações (não versionar imagens de pessoas)
```

## Instalação

Esta instalação é para o protótipo em Python (o site não precisa dela). Requisitos: **Python 3.10+**.
A webcam é opcional: sem ela, dá para usar a simulação do site e os comandos `demo` e `explicar` com a
foto de exemplo.

Baixe o código (pelo `git clone` ou pelo zip da entrega) e entre na pasta:

```bash
git clone https://github.com/dev-morganamartins/classificacao-emocoes.git
```

```bash
cd classificacao-emocoes
```

```bash
python -m venv .venv
```

Windows (no PowerShell, se aparecer erro de permissão de scripts, rode antes
`Set-ExecutionPolicy -Scope Process Bypass`):

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

> **Atenção:** use `opencv-python` **4.x** (já fixado no `requirements.txt`). A série 5.x não traz os
> classificadores Haar usados na detecção de faces.

## Uso rápido (sem baixar nenhuma base) — modelo pessoal

1. **Calibrar:** grava ~40 imagens de cada expressão sua (ou do familiar/terapeuta) e treina o modelo.

   ```bash
   python main.py calibrar
   ```

   Para cada emoção aparece um pictograma. Faça a expressão, aperte **ESPAÇO** e mexa levemente a
   cabeça enquanto grava. As faces alinhadas ficam em `dados/calibracao/<emoção>/` e o modelo em
   `modelos/modelo.npz`.

2. **Usar:**

   ```bash
   python main.py camera
   ```

   | Tecla | Ação |
   |---|---|
   | `M` | alterna entre **Reconhecer** e **Jogo** |
   | `D` | mostra os cálculos do quadro: face alinhada, face equalizada, HOG e a matriz M |
   | `P` | (jogo) troca a emoção-alvo |
   | `Q` / `Esc` | sair |

## Treino com a base FER-2013 (modelo geral)

1. Baixe a base FER-2013 no Kaggle (é preciso estar logado), na versão em pastas
   `train/` e `test/` com subpastas `angry`, `disgust`, `fear`, `happy`, `neutral`, `sad`, `surprise`.
   O arquivo original `fer2013.csv` também é aceito.
2. Descompacte em `dados/fer2013/`.
3. Treine e avalie:

   ```bash
   python main.py treinar --dados dados/fer2013/train
   ```

   ```bash
   python main.py avaliar --dados dados/fer2013/test
   ```

   Com o CSV: `--dados dados/fer2013.csv --csv-uso Training` no treino e `--csv-uso PrivateTest` na avaliação.

4. (Opcional) Combine a base geral com a calibração pessoal:

   ```bash
   python main.py calibrar --extra dados/fer2013/train
   ```

O treino extrai HOG de todas as imagens (com espelhamento como aumento de dados), reduz a
dimensão por PCA (95% da variância) e treina a regressão softmax com pesos por classe, já que
"nojo" tem muito menos exemplos. Ao final mostra a acurácia de validação e a matriz de confusão.

## Detalhes do site

O site abre com `python abrir_site.py`, `python main.py` (sem comando) ou `python main.py site`.
Ele fica na pasta `web/` e tem três páginas:

| Página | O que tem |
|---|---|
| **Por que importa** | o problema do TEA, os números, a proposta e os princípios de design assistivo |
| **Experimente** | câmera real (calibração, reconhecimento e jogo "Imite a emoção") ou simulação sem câmera, com os cálculos de cada quadro ao vivo |
| **Como funciona** | as 9 etapas do pipeline calculadas na hora sobre a foto de exemplo (ou uma foto sua), o funil da cascata Viola-Jones e onde está a IA |

Toda a matemática do site está em `web/visao.js`, portada do pacote Python: imagem integral,
Viola-Jones (com o mesmo modelo do OpenCV, exportado em `web/dados/cascata_face.json`), matrizes
homogêneas, equalização, Gauss, Sobel, HOG, PCA (autovetores pelo método de Jacobi) e softmax.
Na foto de exemplo, o detector em JavaScript encontra o mesmo rosto que o Python e o OpenCV:
(176, 66, 96, 96).

Diferenças em relação ao app de desktop:

- o site alinha o rosto pela caixa do detector (escala + translação), sem procurar os olhos;
- na câmera ao vivo, o detector usa passo de 2 pixels e escalas 1,2ᵏ (em vez de 1,1ᵏ) para caber em
  um quadro de vídeo;
- o modelo de emoções é treinado no próprio navegador, na calibração, e some ao fechar a página.

Nada é enviado pela internet. O navegador só libera a câmera em endereço seguro (`localhost` ou
`https`), por isso o comando `site` sobe um servidor local. A página carrega as fontes do Google
Fonts; sem internet, ela usa as fontes do sistema.

## Teste rápido sem câmera

A pasta `exemplos/` traz uma foto de domínio público (astronauta Eileen Collins, NASA) para testar sem webcam:

```bash
python main.py demo exemplos/foto_exemplo_nasa.png --saida saida_demo
```

```bash
python main.py explicar exemplos/foto_exemplo_nasa.png
```

## Outros comandos

```bash
python main.py imagem foto.jpg
```

Classifica as faces de uma foto e salva `foto_emocao.png` com o painel.

```bash
python main.py demo foto.jpg --saida saida_demo
```

Salva **cada etapa matemática** do pipeline (cinza, Sobel X/Y, magnitude do gradiente, imagem
integral, detecção, face alinhada, face pré-processada, HOG) e um `relatorio.txt` com a matriz de
alinhamento M, o ângulo θ dos olhos e as escalas do detector. Útil para o relatório e para a
apresentação.

## Como a IA decide (comando explicar)

```bash
python main.py explicar foto.jpg
```

Mostra, com os números reais daquela foto, como cada parte de IA processa a imagem:

- **Detector de faces (Viola-Jones):** o modelo treinado do OpenCV (25 estágios, 2.913 classificadores fracos) é lido
  e executado em NumPy (`emocoes/viola_jones.py`). O relatório traz:
  - quantas janelas entram em cada estágio;
  - a soma dos votos de uma janela de rosto e de uma de fundo;
  - as características de Haar desenhadas sobre o rosto;
  - a comparação com o detector do OpenCV.
- **Classificador de emoções:** vetor HOG, projeção PCA, escores de cada emoção e a conta da softmax.

Em tempo real o app usa o detector compilado do OpenCV, que é o mesmo modelo e bem mais rápido. A versão em NumPy
existe para explicar e conferir a IA.

## Testes

```bash
python -m pytest -q
```

Os testes não usam câmera. Eles conferem cada implementação manual contra o OpenCV, as fórmulas
fechadas provadas por indução, o gradiente da softmax (por diferenças finitas) e o treino de ponta
a ponta com dados sintéticos.

Os 34 testes cobrem o código Python. O site (`web/`) não tem testes automáticos: foi conferido no
navegador (detector, simulação, jogo, treino e layout no celular), com os números da tabela abaixo.

## Resultados medidos (29/11/2026)

| O que foi medido | Resultado |
|---|---|
| Instalação do zero (clone + `pip install -r requirements.txt`) | funciona; NumPy 2.5, OpenCV 4.14, Pillow 13 |
| Testes automáticos | 34 de 34 aprovados |
| Detector refeito em NumPy × OpenCV (foto de exemplo) | mesmo rosto: (176, 66, 96, 96) |
| Modelo calibrado, validação aleatória (36 fotos) | 97,2% (35/36) |
| Modelo calibrado, 30 primeiras fotos de cada emoção no treino e 10 últimas no teste | **95% (57/60)**; os 3 erros foram medo → neutro |
| App de desktop com câmera simulada | ~20 quadros/s |
| Site: detector em JavaScript na foto de exemplo | mesmo rosto (176, 66, 96, 96), 112.046 janelas, ~0,3 s |
| Site: simulação de webcam | ~22 quadros/s, rosto detectado em todos os quadros |
| Site: treino no navegador (PCA + softmax, 160 amostras) | ~0,6 s |
| Câmera real (app e site) | ainda não medido |
| Modelo geral com FER-2013 | pendente: a base exige login no Kaggle |

Os números do modelo calibrado usam fotos da mesma pessoa e da mesma sessão de gravação, então são
otimistas: com outra pessoa ou outra iluminação a acurácia cai. Por isso a interface mostra
"Não tenho certeza" abaixo de 40% de confiança.

## Limitações e uso ético

- **Não é ferramenta de diagnóstico.** É um apoio a atividades de reconhecimento de emoções e deve
  ser usado com acompanhamento de familiares e/ou profissionais (psicólogo, terapeuta ocupacional,
  fonoaudiólogo).
- Expressões posadas e espontâneas diferem; a mesma emoção pode aparecer de formas diferentes em
  pessoas diferentes. Por isso existe a calibração pessoal.
- O detector Viola-Jones funciona melhor com rosto frontal e boa iluminação.
- As imagens de calibração são dados pessoais (LGPD): ficam apenas na máquina local e não devem
  ser versionadas (`dados/` está no `.gitignore`).

## Bibliotecas

| Biblioteca | Uso | Observação |
|---|---|---|
| NumPy | toda a matemática (matrizes, convolução, PCA, softmax) | implementações próprias |
| OpenCV 4.x | captura da webcam, janelas, detector Haar (Viola-Jones), primitivas de desenho | as funções equivalentes às nossas são usadas só como referência nos testes |
| Pillow | texto com acentos na interface | |
| pytest | testes automáticos | |
| Site (`web/`) | nenhuma biblioteca | HTML, CSS e JavaScript puros; só as fontes vêm do Google Fonts |
