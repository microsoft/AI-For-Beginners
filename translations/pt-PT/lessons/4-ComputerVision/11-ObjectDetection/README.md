# Deteção de objetos

Os modelos de classificação de imagens que abordámos até agora recebiam uma imagem e produziam um resultado categórico, como a classe «número» num problema com o MNIST. No entanto, em muitos casos, não queremos apenas saber se uma imagem representa objetos: queremos conseguir determinar a sua localização exata. É precisamente esse o objetivo da **deteção de objetos**.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Deteção de objetos](../../../../../translated_images/pt-PT/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Imagem de [site do YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Uma abordagem ingénua à deteção de objetos

Se quiséssemos encontrar um gato numa imagem, uma abordagem muito ingénua à deteção de objetos seria a seguinte:

1. Dividir a imagem em vários mosaicos
2. Executar a classificação de imagens em cada mosaico.
3. Os mosaicos que produzam uma ativação suficientemente elevada podem ser considerados como contendo o objeto em questão.

![Deteção ingénua de objetos](../../../../../translated_images/pt-PT/naive-detection.e7f1ba220ccd08c6.webp)

> *Imagem de [Bloco de notas de exercícios](ObjectDetection.ipynb)*

No entanto, esta abordagem está longe de ser ideal, porque só permite que o algoritmo localize a caixa delimitadora do objeto de forma muito imprecisa. Para obter uma localização mais precisa, precisamos de executar algum tipo de **regressão** para prever as coordenadas das caixas delimitadoras — e, para isso, precisamos de conjuntos de dados específicos.

## Regressão para deteção de objetos

[Esta publicação de blogue](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) apresenta uma excelente introdução acessível à deteção de formas.

## Conjuntos de dados para deteção de objetos

Poderá encontrar os seguintes conjuntos de dados para esta tarefa:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) — 20 classes
* [COCO](http://cocodataset.org/#home) — Common Objects in Context. 80 classes, caixas delimitadoras e máscaras de segmentação

![COCO](../../../../../translated_images/pt-PT/coco-examples.71bc60380fa6cceb.webp)

## Métricas de deteção de objetos

### Interseção sobre União

Enquanto na classificação de imagens é fácil medir o desempenho do algoritmo, na deteção de objetos precisamos de medir tanto a correção da classe como a precisão da localização da caixa delimitadora inferida. Para esta última, usamos a chamada **Interseção sobre União** (IoU), que mede o grau de sobreposição entre duas caixas (ou duas áreas quaisquer) .

![IoU](../../../../../translated_images/pt-PT/iou_equation.9a4751d40fff4e11.webp)

> *Figura 2 de [esta excelente publicação de blogue sobre IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

A ideia é simples: dividimos a área de interseção entre duas figuras pela área da sua união. Para duas áreas idênticas, a IoU seria 1, enquanto para áreas completamente disjuntas seria 0. Nos restantes casos, varia entre 0 e 1. Normalmente, só consideramos as caixas delimitadoras cuja IoU ultrapassa um determinado valor.

### Precisão média

Suponhamos que queremos medir o desempenho do reconhecimento de uma determinada classe de objetos $C$ . Para o medir, usamos as métricas de **Precisão média** , que são calculadas da seguinte forma:

1. Consideremos a curva de precisão-revocação, que mostra a precisão em função do valor do limiar de deteção (entre 0 e 1).
2. Consoante o limiar, serão detetados mais ou menos objetos na imagem, e obteremos valores diferentes de precisão e revocação.
3. A curva terá o seguinte aspeto:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Imagem de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

A precisão média para uma determinada classe $C$ é a área sob esta curva. Mais precisamente, o eixo da revocação é normalmente dividido em 10 partes e calcula-se a média da precisão em todos esses pontos:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP e IoU

Consideraremos apenas as deteções cuja IoU esteja acima de um determinado valor. Por exemplo, no conjunto de dados PASCAL VOC, assume-se normalmente que $\mbox{IoU Threshold} = 0.5$ , enquanto no COCO a AP é medida para diferentes valores de $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Imagem de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Precisão média média — mAP

A principal métrica para a deteção de objetos chama-se **Precisão média média**, ou **mAP**. É o valor da precisão média calculada sobre todas as classes de objetos e, por vezes, também sobre $\mbox{IoU Threshold}$. Mais especificamente, o processo de cálculo da **mAP** é descrito
[nesta publicação de blogue](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), bem como [aqui, com exemplos de código](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Supressão não máxima

Os detetores costumam prever várias caixas sobrepostas para o mesmo objeto. Para manter apenas uma caixa por objeto, quase todos os detetores terminam com a **Supressão não máxima** (NMS):

1. Ordene as caixas pela pontuação de confiança e mantenha a melhor.
2. Elimine todas as restantes caixas que se sobreponham à caixa mantida com uma IoU acima de um limiar (por exemplo, 0,5) — provavelmente descrevem o mesmo objeto.
3. Repita o processo com as caixas restantes.

Um **limiar de pontuação** separado elimina as caixas com baixa confiança. Em conjunto, estes dois parâmetros controlam o equilíbrio entre objetos não detetados e falsos positivos. Pode implementar a IoU, a NMS e a AP por si, no [bloco de notas de PyTorch](ObjectDetectionPyTorch.ipynb).

## Diferentes abordagens à deteção de objetos

Existem duas grandes categorias de algoritmos de deteção de objetos:

* **Redes de propostas de regiões** (R-CNN, Fast R-CNN, Faster R-CNN). A ideia principal consiste em gerar **Regiões de interesse** (ROI) e executar uma CNN sobre elas, procurando a ativação máxima. É um pouco semelhante à abordagem ingénua, com a diferença de que as ROI são geradas de forma mais inteligente. Uma das principais desvantagens destes métodos é serem lentos, porque é necessário executar o classificador CNN muitas vezes sobre a imagem.
* **Uma só passagem** (YOLO, SSD, RetinaNet) . Nestas arquiteturas, concebemos a rede para prever tanto as classes como as ROI numa só passagem.

### R-CNN: CNN baseada em regiões

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) utiliza [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) para gerar uma estrutura hierárquica de regiões ROI, que são depois processadas por extratores de características CNN e classificadores SVM para determinar a classe do objeto, e por regressão linear para determinar as *coordenadas da caixa delimitadora* . [Artigo oficial](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/pt-PT/rcnn1.cae407020dfb1d1f.webp)

> *Imagem de van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/pt-PT/rcnn2.2d9530bb83516484.webp)

> *Imagens de [este blogue](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN — Fast R-CNN

Esta abordagem é semelhante à R-CNN, mas as regiões são definidas depois de aplicadas as camadas convolucionais.

![FRCNN](../../../../../translated_images/pt-PT/f-rcnn.3cda6d9bb4188875.webp)

> Imagem de [artigo oficial](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

A ideia principal desta abordagem é utilizar uma rede neuronal para prever as ROI — a chamada *Rede de propostas de regiões*. [Artigo](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/pt-PT/faster-rcnn.8d46c099b87ef30a.webp)

> Imagem de [artigo oficial](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: rede totalmente convolucional baseada em regiões

Este algoritmo é ainda mais rápido do que o Faster R-CNN. A ideia principal é a seguinte:

1. Extraímos características utilizando o ResNet-101
1. As características são processadas por um **Mapa de pontuação sensível à posição**. Cada objeto de $C$ classes é dividido em $k\por k$ regiões, e treinamos a rede para prever partes dos objetos.
1. Para cada parte das $k\por k$ regiões, todas as redes votam nas classes dos objetos, e seleciona-se a classe de objeto com o maior número de votos.

![imagem r-fcn](../../../../../translated_images/pt-PT/r-fcn.13eb88158b99a3da.webp)

> Imagem de [artigo oficial](https://arxiv.org/abs/1605.06409)

### YOLO — You Only Look Once

O YOLO é um algoritmo em tempo real, de uma só passagem. A ideia principal é a seguinte:

 * A imagem é dividida em $S\por S$ regiões
 * Para cada região, a **CNN** prevê $n$ objetos possíveis, as *coordenadas das caixas delimitadoras* e a *probabilidade de*=*confiança* * IoU.

 ![YOLO](../../../../../translated_images/pt-PT/yolo.a2648ec82ee8bb4e.webp)

> Imagem de [artigo oficial](https://arxiv.org/abs/1506.02640)

### Outros algoritmos

* RetinaNet: [artigo oficial](https://arxiv.org/abs/1708.02002)
   - [Implementação em PyTorch no Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementação em Keras](https://github.com/fizyr/keras-retinanet)
   - [Deteção de objetos com RetinaNet](https://keras.io/examples/vision/retinanet/) nos exemplos de Keras
* SSD (Single Shot Detector): [artigo oficial](https://arxiv.org/abs/1512.02325)

### Detetores modernos

A deteção de objetos é um campo em rápida evolução, e as arquiteturas acima são a base do que se utiliza atualmente:

* A **família YOLO** continuou a evoluir muito para além da versão original (YOLOv2, v3, ... e os modelos mantidos [Ultralytics YOLO](https://docs.ultralytics.com/) modelos). Estes modelos são populares em aplicações em tempo real e são fáceis de utilizar com apenas algumas linhas de Python.
* **DETR** ([artigo](https://arxiv.org/abs/2005.12872)) utiliza um transformer para prever diretamente um *conjunto* de caixas de tamanho fixo, pelo que não precisa de NMS nem de propostas de regiões concebidas manualmente. Há modelos DETR pré-treinados disponíveis na biblioteca [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Os modelos Faster R-CNN, RetinaNet, SSD e outros detetores pré-treinados com COCO estão disponíveis prontos a utilizar no [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Na prática, é frequente começar com um destes modelos e ajustá-lo aos seus próprios dados.

## ✍️ Exercícios: deteção de objetos

Continue a aprender com os seguintes blocos de notas:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) — a abordagem ingénua baseada em mosaicos e um modelo simples de regressão de caixas delimitadoras em Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) — implemente a IoU, a supressão não máxima e a precisão média de raiz e execute um detetor de objetos pré-treinado `torchvision` numa imagem real.

## Conclusão

Nesta lição, percorreu rapidamente as várias formas de realizar a deteção de objetos!

## 🚀 Desafio

Leia estes artigos e blocos de notas sobre YOLO e experimente-os por si

* [Uma boa publicação de blogue](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) que descreve o YOLO
 * [Site oficial](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementação em Keras](https://github.com/experiencor/keras-yolo2), [bloco de notas passo a passo](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementação em Keras](https://github.com/experiencor/keras-yolo2), [bloco de notas passo a passo](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Revisão e estudo autónomo

* [Deteção de objetos](https://tjmachinelearning.com/lectures/1718/obj/) por Nikhil Sardana
* [Uma boa comparação entre algoritmos de deteção de objetos](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Análise de algoritmos de aprendizagem profunda para deteção de objetos](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Uma introdução passo a passo aos algoritmos básicos de deteção de objetos](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementação do Faster R-CNN em Python para deteção de objetos](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Trabalho: deteção de objetos](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->