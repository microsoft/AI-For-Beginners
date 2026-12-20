# Introdução à visão computacional

[Visão computacional](https://wikipedia.org/wiki/Computer_vision) é uma disciplina cujo objetivo é permitir que os computadores obtenham uma compreensão de alto nível de imagens digitais. Esta é uma definição bastante ampla, porque *compreensão* pode significar muitas coisas diferentes, inclusive encontrar um objeto em uma imagem (**detecção de objetos**), entender o que está acontecendo (**detecção de eventos**), descrever uma imagem em texto ou reconstruir uma cena em 3D. Também há tarefas especiais relacionadas a imagens de pessoas: estimativa de idade e emoção, detecção e identificação de rostos e estimativa de pose em 3D, para citar algumas.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Uma das tarefas mais simples da visão computacional é a **classificação de imagens**.

A visão computacional costuma ser considerada um ramo da IA. Hoje em dia, a maioria das tarefas de visão computacional é resolvida usando redes neurais. Vamos aprender mais sobre o tipo especial de redes neurais usado em visão computacional, as [redes neurais convolucionais](../07-ConvNets/README.md), ao longo desta seção.

No entanto, antes de passar a imagem para uma rede neural, em muitos casos faz sentido usar algumas técnicas algorítmicas para aprimorá-la.

Há várias bibliotecas Python disponíveis para processamento de imagens:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** pode ser usada para ler/e gravar em diferentes formatos de imagem. Ela também oferece suporte ao ffmpeg, uma ferramenta útil para converter quadros de vídeo em imagens.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (também conhecida como PIL) é um pouco mais poderosa e também oferece suporte a algumas manipulações de imagem, como transformação gradual, ajustes de paleta e muito mais.
* **[OpenCV](https://opencv.org/)** é uma poderosa biblioteca de processamento de imagens escrita em C++, que se tornou o *padrão de fato* para processamento de imagens. Ela tem uma interface Python conveniente.
* **[dlib](http://dlib.net/)** é uma biblioteca C++ que implementa muitos algoritmos de aprendizado de máquina, incluindo alguns algoritmos de visão computacional. Ela também tem uma interface Python e pode ser usada para tarefas desafiadoras, como detecção de rostos e de pontos de referência faciais.

## OpenCV

[OpenCV](https://opencv.org/) é considerado o *padrão de fato* para processamento de imagens. Ele contém muitos algoritmos úteis, implementados em C++. Também é possível chamar o OpenCV a partir do Python.

Um bom lugar para aprender OpenCV é [este curso Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). No nosso currículo, nosso objetivo não é aprender OpenCV, mas mostrar alguns exemplos de quando e como ele pode ser usado.

### Carregamento de imagens

As imagens podem ser convenientemente representadas por matrizes NumPy em Python. Por exemplo, imagens em escala de cinza com tamanho de 320 x 200 pixels seriam armazenadas em uma matriz de 200 x 320, e imagens coloridas com as mesmas dimensões teriam o formato 200 x 320 x 3 (para 3 canais de cor). Para carregar uma imagem, você pode usar o seguinte código:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tradicionalmente, o OpenCV usa BGR (Azul-Verde-Vermelho) para codificar imagens coloridas, enquanto o restante das ferramentas Python usa o formato RGB mais tradicional (Vermelho-Verde-Azul). Para que a imagem seja exibida corretamente, é necessário convertê-la para o espaço de cores RGB, seja trocando as dimensões na matriz NumPy, seja chamando uma função do OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

A mesma `cvtColor` função pode ser usada para realizar outras transformações de espaço de cores, como converter uma imagem para escala de cinza ou para o espaço de cores HSV (Matiz-Saturação-Valor) .

Você também pode usar o OpenCV para carregar um vídeo quadro a quadro — há um exemplo no exercício [Caderno do OpenCV](OpenCV.ipynb).

### Processamento de imagens

Antes de alimentar uma rede neural com uma imagem, talvez você queira aplicar várias etapas de pré-processamento. O OpenCV pode fazer muitas coisas, incluindo:

* **Redimensionar** a imagem usando `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Desfocar** a imagem usando `im = cv2.medianBlur(im,3)` ou `im = cv2.GaussianBlur(im, (3,3), 0)`
* Alterar o **brilho e o contraste** da imagem pode ser feito por meio de manipulações da matriz NumPy, conforme descrito [nesta nota do Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Usar [limiarização](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) chamando as funções `cv2.threshold`/`cv2.adaptiveThreshold` , o que costuma ser preferível a ajustar o brilho ou o contraste.
* Aplicar diferentes [transformações](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) à imagem:
    - **[Transformações afins](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** podem ser úteis se você precisar combinar rotação, redimensionamento e inclinação da imagem e souber as posições de origem e destino de três pontos na imagem. As transformações afins mantêm paralelas as linhas paralelas.
    - **[Transformações de perspectiva](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** podem ser úteis quando você conhece as posições de origem e destino de 4 pontos na imagem. Por exemplo, se você tirar uma foto de um documento retangular com a câmera de um smartphone, de algum ângulo, e quiser obter uma imagem retangular do próprio documento.
* Compreender o movimento dentro da imagem usando **[fluxo óptico](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Exemplos de uso da visão computacional

No nosso [Caderno do OpenCV](OpenCV.ipynb), apresentamos alguns exemplos de situações em que a visão computacional pode ser usada para realizar tarefas específicas:

* **Pré-processamento de uma fotografia de um livro em braile**. O foco é mostrar como podemos usar limiarização, detecção de características, transformação de perspectiva e manipulações do NumPy para separar símbolos individuais em braile para que sejam posteriormente classificados por uma rede neural.

![Imagem em braile](../../../../../translated_images/pt-BR/braille.341962ff76b1bd70.webp) | ![Imagem em braile pré-processada](../../../../../translated_images/pt-BR/braille-result.46530fea020b03c7.webp) | ![Símbolos em braile](../../../../../translated_images/pt-BR/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Imagem de [OpenCV.ipynb](OpenCV.ipynb)

* **Detecção de movimento em vídeo usando a diferença entre quadros**. Se a câmera estiver fixa, os quadros da transmissão da câmera deverão ser bastante semelhantes entre si. Como os quadros são representados como matrizes, basta subtrair as matrizes de dois quadros consecutivos para obter a diferença entre os pixels, que deverá ser baixa em quadros estáticos e aumentar quando houver movimento considerável na imagem.

![Imagem de quadros de vídeo e das diferenças entre eles](../../../../../translated_images/pt-BR/frame-difference.706f805491a0883c.webp)

> Imagem de [OpenCV.ipynb](OpenCV.ipynb)

* **Detecção de movimento usando fluxo óptico**. [Fluxo óptico](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) permite entender como os pixels individuais se movem nos quadros de vídeo. Há dois tipos de fluxo óptico:

   - **Fluxo óptico denso** calcula o campo vetorial que mostra para onde cada pixel está se movendo
   - **Fluxo óptico esparso** baseia-se na seleção de algumas características distintivas da imagem (por exemplo, bordas), e no traçado de suas trajetórias de um quadro para o outro.

![Imagem do fluxo óptico](../../../../../translated_images/pt-BR/optical.1f4a94464579a83a.webp)

> Imagem de [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Cadernos de exemplo: OpenCV [experimente o OpenCV em ação](OpenCV.ipynb)

Vamos fazer alguns experimentos com OpenCV explorando o [Caderno do OpenCV](OpenCV.ipynb)

## Conclusão

Às vezes, tarefas relativamente complexas, como detecção de movimento ou detecção das pontas dos dedos, podem ser resolvidas apenas com visão computacional. Por isso, é muito útil conhecer as técnicas básicas de visão computacional e o que bibliotecas como o OpenCV podem fazer.

## 🚀 Desafio

Assista a [este vídeo](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) do AI Show para aprender sobre o projeto Cortic Tigers e como eles criaram uma solução baseada em blocos para democratizar as tarefas de visão computacional por meio de um robô. Pesquise outros projetos semelhantes que ajudem a integrar novos alunos à área.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Revisão e estudo individual

Leia mais sobre fluxo óptico [neste ótimo tutorial](https://learnopencv.com/optical-flow-in-opencv/).

## [Tarefa](lab/README.md)

Neste laboratório, você usará um vídeo com gestos simples e seu objetivo será extrair movimentos para cima/para baixo/para a esquerda/para a direita

<img src="../../../../../translated_images/pt-BR/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->