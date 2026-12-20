# Segmentação

Já aprendemos sobre detecção de objetos, que nos permite localizar objetos na imagem prevendo suas *caixas delimitadoras*. No entanto, em algumas tarefas, precisamos não apenas de caixas delimitadoras, mas também de uma localização mais precisa dos objetos. Essa tarefa é chamada de  **segmentação**.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/23)

A segmentação pode ser vista como **classificação de pixels**, enquanto, para **cada** pixel da imagem, precisamos prever sua classe (*plano de fundo* sendo uma das classes). Há dois algoritmos principais de segmentação:

* **Segmentação semântica** indica apenas a classe do pixel, sem distinguir diferentes objetos da mesma classe
* **Segmentação de instâncias** divide as classes em diferentes instâncias.

Por exemplo, na segmentação de instâncias, essas ovelhas são objetos diferentes, mas, na segmentação semântica, todas são representadas por uma única classe.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/pt-BR/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Imagem de [esta publicação do blog](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Existem diferentes arquiteturas neurais para segmentação, mas todas têm a mesma estrutura. De certa forma, ela é semelhante ao autoencoder que você aprendeu anteriormente, mas, em vez de desconstruir a imagem original, nosso objetivo é desconstruir uma **máscara**. Assim, uma rede de segmentação tem as seguintes partes:

* **Codificador** extrai características da imagem de entrada
* **Decodificador** transforma essas características na **imagem da máscara**, com o mesmo tamanho e um número de canais correspondente ao número de classes.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/pt-BR/segm.92442f2cb42ff4fa.webp" width="80%">

> Imagem de [esta publicação](https://arxiv.org/pdf/2001.05566.pdf)

Devemos mencionar especialmente a função de perda usada para segmentação. Ao usar autoencoders clássicos, precisamos medir a similaridade entre duas imagens, e podemos usar o erro quadrático médio (MSE) para isso. Na segmentação, cada pixel da imagem da máscara de destino representa o número da classe (codificado em one-hot ao longo da terceira dimensão), então precisamos usar funções de perda específicas para classificação: a entropia cruzada, calculada como a média de todos os pixels. Se a máscara for binária, usa-se a **perda de entropia cruzada binária** (BCE) .

> ✅ A codificação one-hot é uma forma de codificar um rótulo de classe em um vetor cujo comprimento é igual ao número de classes. Confira [este artigo](https://datagy.io/sklearn-one-hot-encode/) sobre essa técnica.

## Segmentação para imagens médicas

Nesta lição, veremos a segmentação em ação treinando a rede para reconhecer nevos humanos (também conhecidos como pintas) em imagens médicas. A fonte das imagens é o banco de imagens dermatoscópicas PH², descrito no artigo de 2013 de [Mendonça e colegas](https://doi.org/10.1109/EMBC.2013.6610779). O link do arquivo anterior não está disponível, e o download autorizado atual e seus termos não foram verificados. Consulte a observação sobre a configuração do conjunto de dados em qualquer um dos notebooks antes de prosseguir. Esse conjunto de dados contém 200 imagens de três classes: nevo típico, nevo atípico e melanoma. Todas as imagens também contêm uma **máscara** correspondente que delimita o nevo.

> ✅ Essa técnica é particularmente adequada para esse tipo de imagem médica, mas que outras aplicações no mundo real você consegue imaginar?

<img alt="navi" src="../../../../../translated_images/pt-BR/navi.2f20b727910110ea.webp"/>

> Imagem do PH<sup>2</sup> Database

Vamos treinar um modelo para segmentar qualquer nevo e separá-lo do plano de fundo.

## ✍️ Exercícios: segmentação semântica

Abra os notebooks abaixo para aprender mais sobre diferentes arquiteturas de segmentação semântica, praticar com elas e ver como funcionam.

* [Segmentação semântica com PyTorch](SemanticSegmentationPytorch.ipynb)
* [Segmentação semântica com TensorFlow](SemanticSegmentationTF.ipynb)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Conclusão

A segmentação é uma técnica muito poderosa para classificação de imagens, que vai além das caixas delimitadoras e permite a classificação no nível dos pixels. Ela é usada em imagens médicas, entre outras aplicações.

## 🚀 Desafio

A segmentação do corpo é apenas uma das tarefas comuns que podemos realizar com imagens de pessoas. Outras tarefas importantes incluem a **detecção do esqueleto** e a **detecção de pose**. Experimente a biblioteca [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) para ver como a detecção de pose pode ser usada.

## Revisão e estudo individual

Este [artigo da Wikipédia](https://wikipedia.org/wiki/Image_segmentation) apresenta uma boa visão geral das várias aplicações dessa técnica. Pesquise por conta própria os subdomínios da segmentação de instâncias e da segmentação panóptica nessa área de estudo.

## [Tarefa](lab/README.md)

Neste laboratório, experimente a **segmentação do corpo humano** usando o [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) do Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->