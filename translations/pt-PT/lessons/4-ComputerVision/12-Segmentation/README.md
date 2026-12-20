# Segmentação

Já aprendemos sobre Deteção de Objetos, que nos permite localizar objetos na imagem através da previsão das suas *caixas delimitadoras*. No entanto, para algumas tarefas, não precisamos apenas de caixas delimitadoras, mas também de uma localização mais precisa dos objetos. Esta tarefa chama-se  **segmentação**.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/23)

A segmentação pode ser vista como **classificação de píxeis**, enquanto que, para **cada** pixel da imagem temos de prever a sua classe (*fundo* sendo uma das classes). Existem dois algoritmos principais de segmentação:

* **Segmentação semântica** indica apenas a classe do pixel e não distingue diferentes objetos da mesma classe
* **Segmentação de instâncias** divide as classes em diferentes instâncias.

Por exemplo, na segmentação de instâncias, estas ovelhas são objetos diferentes, mas na segmentação semântica todas as ovelhas são representadas por uma única classe.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/pt-PT/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Imagem de [esta publicação do blogue](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Existem diferentes arquiteturas de redes neuronais para segmentação, mas todas têm a mesma estrutura. De certa forma, é semelhante ao autoencoder que aprendeste anteriormente, mas, em vez de desconstruir a imagem original, o nosso objetivo é desconstruir uma **máscara**. Assim, uma rede de segmentação tem as seguintes partes:

* **Codificador** extrai características da imagem de entrada
* **Descodificador** transforma essas características na **imagem da máscara**, com o mesmo tamanho e um número de canais correspondente ao número de classes.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/pt-PT/segm.92442f2cb42ff4fa.webp" width="80%">

> Imagem de [esta publicação](https://arxiv.org/pdf/2001.05566.pdf)

Devemos mencionar especialmente a função de perda utilizada na segmentação. Ao utilizar autoencoders clássicos, precisamos de medir a semelhança entre duas imagens e podemos usar o erro quadrático médio (MSE) para o fazer. Na segmentação, cada pixel da imagem da máscara de destino representa o número da classe (codificado em one-hot ao longo da terceira dimensão), pelo que precisamos de utilizar funções de perda específicas para classificação: a entropia cruzada, calculada como média de todos os píxeis. Se a máscara for binária, utiliza-se a **perda de entropia cruzada binária** (BCE) .

> ✅ A codificação one-hot é uma forma de codificar o rótulo de uma classe num vetor cujo comprimento é igual ao número de classes. Consulta [este artigo](https://datagy.io/sklearn-one-hot-encode/) sobre esta técnica.

## Segmentação para imagiologia médica

Nesta lição, veremos a segmentação em ação, treinando a rede para reconhecer nevos humanos (também conhecidos como sinais) em imagens médicas. A fonte das imagens é a base de dados de imagens dermatoscópicas PH², descrita no [artigo de 2013 de Mendonça e colegas](https://doi.org/10.1109/EMBC.2013.6610779). A ligação para o arquivo anterior está indisponível, e não foram verificados um descarregamento autorizado atual nem os respetivos termos. Consulta a nota sobre a configuração do conjunto de dados em qualquer um dos notebooks antes de prosseguir. Este conjunto de dados contém 200 imagens de três classes: nevo típico, nevo atípico e melanoma. Todas as imagens também incluem uma **máscara** correspondente que delimita o nevo.

> ✅ Esta técnica é particularmente adequada para este tipo de imagiologia médica, mas que outras aplicações do mundo real consegues imaginar?

<img alt="navi" src="../../../../../translated_images/pt-PT/navi.2f20b727910110ea.webp"/>

> Imagem da base de dados PH<sup>2</sup> Database

Vamos treinar um modelo para segmentar qualquer nevo do seu fundo.

## ✍️ Exercícios: Segmentação semântica

Abre os notebooks abaixo para aprender mais sobre diferentes arquiteturas de segmentação semântica, praticar a sua utilização e vê-las em ação.

* [Segmentação semântica com PyTorch](SemanticSegmentationPytorch.ipynb)
* [Segmentação semântica com TensorFlow](SemanticSegmentationTF.ipynb)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Conclusão

A segmentação é uma técnica muito poderosa para a classificação de imagens, indo além das caixas delimitadoras e permitindo a classificação ao nível dos píxeis. É uma técnica utilizada, entre outras aplicações, na imagiologia médica.

## 🚀 Desafio

A segmentação corporal é apenas uma das tarefas comuns que podemos realizar com imagens de pessoas. Outras tarefas importantes incluem a **deteção do esqueleto** e a **deteção da pose**. Experimenta a [biblioteca OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) para ver como a deteção da pose pode ser utilizada.

## Revisão e estudo autónomo

Este [artigo da Wikipédia](https://wikipedia.org/wiki/Image_segmentation) apresenta uma boa visão geral das várias aplicações desta técnica. Aprende mais por tua conta sobre os subdomínios da segmentação de instâncias e da segmentação panóptica neste campo de investigação.

## [Trabalho prático](lab/README.md)

Neste laboratório, experimenta a **segmentação do corpo humano** utilizando o [conjunto de dados Segmentation Full Body MADS](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) do Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->