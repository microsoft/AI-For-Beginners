# Deteção de objetos

Os modelos de classificação de imagens que abordámos até agora recebiam uma imagem e produziam um resultado categórico, como a classe «número» num problema MNIST. No entanto, em muitos casos, não queremos apenas saber se uma imagem representa objetos: queremos conseguir determinar a sua localização exata. É precisamente esse o objetivo da **deteção de objetos**.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Deteção de objetos](../../../../../translated_images/pt-PT/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Imagem de [site do YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Uma abordagem ingénua à deteção de objetos

Se quiséssemos encontrar um gato numa imagem, uma abordagem muito ingénua à deteção de objetos seria a seguinte:

1. Dividir a imagem em várias regiões
2. Executar a classificação de imagens em cada região.
3. As regiões que produzam uma ativação suficientemente elevada podem ser consideradas como contendo o objeto em questão.

![Deteção ingénua de objetos](../../../../../translated_images/pt-PT/naive-detection.e7f1ba220ccd08c6.webp)

> *Imagem de [Caderno de exercícios](ObjectDetection.ipynb)*

No entanto, esta abordagem está longe de ser ideal, porque só permite ao algoritmo localizar a caixa delimitadora do objeto com pouca precisão. Para obter uma localização mais precisa, precisamos de executar algum tipo de **regressão** para prever as coordenadas das caixas delimitadoras — e, para isso, precisamos de conjuntos de dados específicos.

## Regressão para deteção de objetos

[Esta publicação de blogue](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) apresenta uma excelente introdução à deteção de formas.

## Conjuntos de dados para deteção de objetos

Poderá encontrar os seguintes conjuntos de dados para esta tarefa:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 classes
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 classes, caixas delimitadoras e máscaras de segmentação

![COCO](../../../../../translated_images/pt-PT/coco-examples.71bc60380fa6cceb.webp)

## Métricas de deteção de objetos

### Interseção sobre união

Na classificação de imagens, é fácil medir o desempenho do algoritmo, mas, na deteção de objetos, precisamos de medir tanto a correção da classe como a precisão da localização inferida da caixa delimitadora. Para esta última, usamos a chamada **interseção sobre união** (IoU), que mede o grau de sobreposição entre duas caixas (ou duas áreas arbitrárias) .

![IoU](../../../../../translated_images/pt-PT/iou_equation.9a4751d40fff4e11.webp)

> *Figura 2 de [esta excelente publicação de blogue sobre IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

A ideia é simples: dividimos a área de interseção entre duas figuras pela área da sua união. Para duas áreas idênticas, a IoU seria 1, enquanto para áreas completamente disjuntas seria 0. Caso contrário, varia entre 0 e 1. Normalmente, só consideramos as caixas delimitadoras cuja IoU ultrapassa um determinado valor.

### Precisão média

Suponhamos que queremos medir o desempenho do reconhecimento de uma determinada classe de objetos $C$ . Para o medir, usamos métricas de **Precisão média** , calculada da seguinte forma:

1. Consideremos a curva Precisão-Revocação, que mostra a precisão em função do valor do limiar de deteção (entre 0 e 1).
2. Consoante o limiar, serão detetados mais ou menos objetos na imagem, e os valores de precisão e revocação serão diferentes.
3. A curva terá o seguinte aspeto:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Imagem de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

A Precisão média para uma determinada classe $C$ é a área sob esta curva. Mais precisamente, o eixo da revocação é normalmente dividido em 10 partes e calcula-se a média da precisão em todos esses pontos:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precisão}(\mbox{Revocação}={i\over10})
$$

### AP e IoU

Consideraremos apenas as deteções cuja IoU esteja acima de um determinado valor. Por exemplo, no conjunto de dados PASCAL VOC, assume-se normalmente $\mbox{Limiar de IoU} = 0.5$ , enquanto no COCO a AP é medida para diferentes valores do $\mbox{Limiar de IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Imagem de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Precisão média média - mAP

A principal métrica para a deteção de objetos chama-se **Precisão média média**, ou **mAP**. . É o valor da Precisão média calculado como a média de todas as classes de objetos e, por vezes, também de diferentes $\mbox{limiares de IoU}$. Mais especificamente, o processo de cálculo da **mAP** é descrito
[nesta publicação de blogue](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), bem como [aqui, com exemplos de código](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Supressão não máxima

Normalmente, os detetores preveem várias caixas sobrepostas para o mesmo objeto. Para manter apenas uma caixa por objeto, quase todos os detetores terminam com a **supressão não máxima** (NMS):

1. Ordene as caixas pela pontuação de confiança e mantenha a melhor.
2. Elimine todas as caixas restantes que se sobreponham à caixa mantida com uma IoU superior a um limiar (por exemplo, 0,5) — é muito provável que descrevam o mesmo objeto.
3. Repita o processo com as caixas que restam.

Um limiar de **pontuação** separado elimina as caixas com baixa confiança. Em conjunto, estes dois parâmetros controlam o equilíbrio entre objetos não detetados e falsos alarmes. Pode implementar IoU, NMS e AP por conta própria no [caderno do PyTorch](ObjectDetectionPyTorch.ipynb).

## Diferentes abordagens à deteção de objetos

Existem duas grandes categorias de algoritmos de deteção de objetos:

* **Redes de propostas de regiões** (R-CNN, Fast R-CNN, Faster R-CNN). A ideia principal consiste em gerar **regiões de interesse** (ROI) e executar uma CNN sobre elas, procurando a ativação máxima. É um pouco semelhante à abordagem ingénua, com a exceção de que as ROI são geradas de forma mais inteligente. Uma das principais desvantagens destes métodos é serem lentos, porque precisamos de executar o classificador CNN várias vezes sobre a imagem.
* **De uma só passagem** (YOLO, SSD, RetinaNet) métodos. Nestas arquiteturas, concebemos a rede para prever as classes e as ROI numa só passagem.

### R-CNN: CNN baseada em regiões

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) usa [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) para gerar uma estrutura hierárquica de regiões ROI, que são depois processadas por extratores de características CNN e classificadores SVM para determinar a classe do objeto, e por regressão linear para determinar as *coordenadas da caixa delimitadora* . [Artigo oficial](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/pt-PT/rcnn1.cae407020dfb1d1f.webp)

> *Imagem de van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/pt-PT/rcnn2.2d9530bb83516484.webp)

> *Imagens de [este blogue](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Esta abordagem é semelhante à R-CNN, mas as regiões são definidas depois de aplicadas as camadas convolucionais.

![FRCNN](../../../../../translated_images/pt-PT/f-rcnn.3cda6d9bb4188875.webp)

> Imagem de [o artigo oficial](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

A ideia principal desta abordagem é usar uma rede neuronal para prever as ROI — a chamada *Rede de propostas de regiões*. [Artigo](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/pt-PT/faster-rcnn.8d46c099b87ef30a.webp)

> Imagem de [o artigo oficial](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: rede totalmente convolucional baseada em regiões

Este algoritmo é ainda mais rápido do que o Faster R-CNN. A ideia principal é a seguinte:

1. Extraímos características usando o ResNet-101
1. As características são processadas por um **mapa de pontuação sensível à posição**. Cada objeto das $C$ classes é dividido em $k\por k$ regiões, e treinamos a rede para prever partes dos objetos.
1. Para cada parte das $k\por k$ regiões, todas as redes votam nas classes dos objetos, e é selecionada a classe com o maior número de votos.

![Imagem do R-FCN](../../../../../translated_images/pt-PT/r-fcn.13eb88158b99a3da.webp)

> Imagem do [artigo oficial](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

O YOLO é um algoritmo em tempo real de uma só passagem. A ideia principal é a seguinte:

 * A imagem é dividida em $S\por S$ regiões
 * Para cada região, a **CNN** prevê $n$ objetos possíveis, *as coordenadas da caixa delimitadora e a* probabilidade de confiança *da*=*IoU* * .

 ![YOLO](../../../../../translated_images/pt-PT/yolo.a2648ec82ee8bb4e.webp)

> Imagem do [artigo oficial](https://arxiv.org/abs/1506.02640)

### Outros algoritmos

* RetinaNet: [artigo oficial](https://arxiv.org/abs/1708.02002)
   - [Implementação PyTorch em Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementação Keras](https://github.com/fizyr/keras-retinanet) (histórica, não atualizada desde março de 2023)
   - [Deteção de objetos com RetinaNet](https://keras.io/examples/vision/retinanet/) nos exemplos de Keras
* SSD (detetor de uma só passagem): [artigo oficial](https://arxiv.org/abs/1512.02325)

### Detetores modernos

A deteção de objetos é uma área em rápida evolução, e as arquiteturas acima são a base do que é utilizado atualmente:

* A família **YOLO** continuou a evoluir muito para além da versão original (YOLOv2, v3, ... e os modelos mantidos do [Ultralytics YOLO](https://docs.ultralytics.com/) modelos). Estes modelos são populares em aplicações em tempo real e são fáceis de usar com apenas algumas linhas de Python.
* **DETR** ([artigo](https://arxiv.org/abs/2005.12872)) usa um transformador para prever diretamente um *conjunto* de caixas de tamanho fixo, pelo que não precisa de NMS nem de propostas de regiões concebidas manualmente. Estão disponíveis modelos DETR pré-treinados na biblioteca [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* O torchvision disponibiliza diretamente modelos Faster R-CNN, RetinaNet, SSD e outros detetores pré-treinados com COCO, incluindo [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Na prática, é frequente começar com um destes modelos e ajustá-lo aos seus próprios dados.

## ✍️ Exercícios: deteção de objetos

Continue a sua aprendizagem nos seguintes cadernos:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - a abordagem ingénua baseada em regiões e um modelo simples de regressão de caixas delimitadoras em Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implemente do zero IoU, supressão não máxima e Precisão média, e execute um detetor de objetos pré-treinado `torchvision` numa imagem real.

## Conclusão

Nesta aula, fez uma visita rápida às várias formas de realizar a deteção de objetos!

## 🚀 Desafio

Leia estes artigos e cadernos sobre YOLO. São históricos: abordam o YOLO original e o YOLOv2 e usam código da época do Keras 2 e do TensorFlow 1, que não é atualizado desde 2023. Por isso, leia-os para compreender as ideias, em vez de tentar executá-los. Para experimentar um detetor, use os modelos torchvision pré-treinados em [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) ou os modelos mantidos do [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [Boa publicação de blogue](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) que descreve o YOLO (2018)
 * [Site oficial](https://pjreddie.com/darknet/yolo/)
 * YOLO: [implementação Keras](https://github.com/experiencor/keras-yolo2) (histórica, atualizada pela última vez em março de 2023), [caderno passo a passo](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2: [implementação Keras](https://github.com/experiencor/keras-yolo2) (histórica), [caderno passo a passo](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Revisão e estudo autónomo

* [Deteção de objetos](https://tjmachinelearning.com/lectures/1718/obj/) por Nikhil Sardana
* [Uma boa comparação de algoritmos de deteção de objetos](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Análise de algoritmos de aprendizagem profunda para deteção de objetos](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Uma introdução passo a passo aos algoritmos básicos de deteção de objetos](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementação do Faster R-CNN em Python para deteção de objetos](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Trabalho: deteção de objetos](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->