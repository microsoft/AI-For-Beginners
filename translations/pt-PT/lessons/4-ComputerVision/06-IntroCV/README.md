# Introdução à Visão por Computador

[Visão por Computador](https://wikipedia.org/wiki/Computer_vision) é uma disciplina que tem como objetivo permitir que os computadores obtenham uma compreensão de alto nível de imagens digitais. Esta é uma definição bastante abrangente, porque *compreender* pode significar muitas coisas diferentes, incluindo encontrar um objeto numa imagem (**deteção de objetos**), compreender o que está a acontecer (**deteção de eventos**), descrever uma imagem em texto ou reconstruir uma cena em 3D. Existem também tarefas especiais relacionadas com imagens de pessoas: estimativa da idade e das emoções, deteção e identificação de rostos e estimativa da pose em 3D, para mencionar apenas algumas.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Uma das tarefas mais simples da visão por computador é a **classificação de imagens**.

A visão por computador é muitas vezes considerada um ramo da IA. Atualmente, a maioria das tarefas de visão por computador é resolvida com redes neuronais. Ao longo desta secção, vamos aprender mais sobre o tipo especial de redes neuronais utilizado na visão por computador: as [redes neuronais convolucionais](../07-ConvNets/README.md).

No entanto, antes de fornecer a imagem a uma rede neuronal, muitas vezes faz sentido aplicar algumas técnicas algorítmicas para melhorar a imagem.

Existem várias bibliotecas Python disponíveis para o processamento de imagens:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** pode ser utilizada para ler e/escrever diferentes formatos de imagem. Também suporta o ffmpeg, uma ferramenta útil para converter fotogramas de vídeo em imagens.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (também conhecida como PIL) é um pouco mais poderosa e também suporta algumas manipulações de imagem, como transformação gradual, ajustes de paleta e muito mais.
* **[OpenCV](https://opencv.org/)** é uma poderosa biblioteca de processamento de imagens escrita em C++, que se tornou o padrão *de facto* para o processamento de imagens. Tem uma interface Python conveniente.
* **[dlib](http://dlib.net/)** é uma biblioteca C++ que implementa muitos algoritmos de aprendizagem automática, incluindo alguns algoritmos de Visão por Computador. Também tem uma interface Python e pode ser utilizada para tarefas complexas, como a deteção de rostos e de pontos de referência faciais.

## OpenCV

[OpenCV](https://opencv.org/) é considerado o padrão *de facto* para o processamento de imagens. Contém muitos algoritmos úteis, implementados em C++. Também é possível chamar o OpenCV a partir de Python.

Um bom sítio para aprender OpenCV é [este curso de Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). No nosso currículo, o objetivo não é aprender OpenCV, mas sim mostrar alguns exemplos de situações em que pode ser utilizado e como.

### Carregar imagens

As imagens em Python podem ser representadas convenientemente por matrizes NumPy. Por exemplo, imagens em escala de cinzentos com 320x200 píxeis seriam armazenadas numa matriz de 200x320, e imagens a cores com as mesmas dimensões teriam a forma 200x320x3 (para 3 canais de cor). Para carregar uma imagem, pode utilizar o seguinte código:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tradicionalmente, o OpenCV utiliza a codificação BGR (Azul-Verde-Vermelho) para imagens a cores, enquanto as restantes ferramentas Python utilizam a codificação RGB, mais tradicional (Vermelho-Verde-Azul). Para que a imagem tenha o aspeto correto, é necessário convertê-la para o espaço de cores RGB, trocando as dimensões na matriz NumPy ou chamando uma função do OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

A mesma `cvtColor` função pode ser utilizada para efetuar outras transformações do espaço de cores, como converter uma imagem para escala de cinzentos ou para o espaço de cores HSV (Matiz-Saturação-Valor) .

Também pode utilizar o OpenCV para carregar um vídeo fotograma a fotograma — encontra um exemplo no exercício [Bloco de notas do OpenCV](OpenCV.ipynb).

### Processamento de imagens

Antes de fornecer uma imagem a uma rede neuronal, pode querer aplicar várias etapas de pré-processamento. O OpenCV permite fazer muitas coisas, incluindo:

* **Redimensionar** a imagem utilizando `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Desfocar** a imagem utilizando `im = cv2.medianBlur(im,3)` ou `im = cv2.GaussianBlur(im, (3,3), 0)`
* Alterar o **brilho e o contraste** da imagem pode ser feito através da manipulação de matrizes NumPy, conforme descrito [nesta nota do Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Utilizar [a limiarização](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) chamando as `cv2.threshold`/`cv2.adaptiveThreshold` funções, o que muitas vezes é preferível a ajustar o brilho ou o contraste.
* Aplicar diferentes [transformações](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) à imagem:
    - **[Transformações afins](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** podem ser úteis se precisar de combinar rotação, redimensionamento e inclinação da imagem e souber as posições de origem e de destino de três pontos na imagem. As transformações afins mantêm paralelas as linhas paralelas.
    - **[Transformações de perspetiva](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** podem ser úteis quando conhece as posições de origem e de destino de 4 pontos na imagem. Por exemplo, se tirar uma fotografia de um documento retangular com a câmara de um smartphone a partir de determinado ângulo e quiser obter uma imagem retangular do próprio documento.
* Compreender o movimento dentro da imagem utilizando o **[fluxo ótico](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Exemplos de utilização da Visão por Computador

No nosso [Bloco de notas do OpenCV](OpenCV.ipynb), apresentamos alguns exemplos de situações em que a visão por computador pode ser utilizada para realizar tarefas específicas:

* **Pré-processamento de uma fotografia de um livro em Braille**. Vamos ver como podemos utilizar a limiarização, a deteção de características, a transformação de perspetiva e a manipulação de matrizes NumPy para separar símbolos Braille individuais, para posterior classificação por uma rede neuronal.

![Imagem em Braille](../../../../../translated_images/pt-PT/braille.341962ff76b1bd70.webp) | ![Imagem em Braille pré-processada](../../../../../translated_images/pt-PT/braille-result.46530fea020b03c7.webp) | ![Símbolos Braille](../../../../../translated_images/pt-PT/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Imagem de [OpenCV.ipynb](OpenCV.ipynb)

* **Deteção de movimento em vídeo através da diferença entre fotogramas**. Se a câmara estiver fixa, os fotogramas captados deverão ser bastante semelhantes entre si. Uma vez que os fotogramas são representados como matrizes, basta subtrair as matrizes de dois fotogramas consecutivos para obter a diferença entre píxeis, que deverá ser baixa em fotogramas estáticos e aumentar quando houver movimento significativo na imagem.

![Imagem dos fotogramas de vídeo e das diferenças entre fotogramas](../../../../../translated_images/pt-PT/frame-difference.706f805491a0883c.webp)

> Imagem de [OpenCV.ipynb](OpenCV.ipynb)

* **Deteção de movimento através do fluxo ótico**. [O fluxo ótico](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) permite-nos compreender como os píxeis individuais se movem nos fotogramas de vídeo. Existem dois tipos de fluxo ótico:

   - **Fluxo ótico denso** calcula o campo vetorial que indica para onde se move cada píxel
   - **Fluxo ótico esparso** baseia-se na seleção de algumas características distintas da imagem (por exemplo, contornos), e na determinação da sua trajetória de um fotograma para o seguinte.

![Imagem do fluxo ótico](../../../../../translated_images/pt-PT/optical.1f4a94464579a83a.webp)

> Imagem de [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Blocos de notas de exemplo: OpenCV [experimente o OpenCV em ação](OpenCV.ipynb)

Vamos fazer algumas experiências com o OpenCV explorando o [Bloco de notas do OpenCV](OpenCV.ipynb)

## Conclusão

Por vezes, tarefas relativamente complexas, como a deteção de movimento ou a deteção das pontas dos dedos, podem ser resolvidas exclusivamente através da visão por computador. Por isso, é muito útil conhecer as técnicas básicas de visão por computador e saber o que bibliotecas como o OpenCV podem fazer.

## 🚀 Desafio

Veja [este vídeo](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) do AI Show para saber mais sobre o projeto Cortic Tigers e sobre como criaram uma solução baseada em blocos para democratizar as tarefas de visão por computador através de um robô. Pesquise outros projetos semelhantes que ajudem novos alunos a iniciar-se nesta área.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Revisão e estudo autónomo

Leia mais sobre fluxo ótico [neste excelente tutorial](https://learnopencv.com/optical-flow-in-opencv/).

## [Trabalho prático](lab/README.md)

Neste laboratório, vai utilizar um vídeo com gestos simples e o seu objetivo é extrair os movimentos para cima,/baixo,/esquerda e/direita utilizando o fluxo ótico.

<img src="../../../../../translated_images/pt-PT/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->