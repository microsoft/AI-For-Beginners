# Detecção de objetos

Os modelos de classificação de imagens que vimos até agora recebiam uma imagem e produziam um resultado categórico, como a classe "número" em um problema com MNIST. No entanto, em muitos casos, não queremos apenas saber se uma imagem retrata objetos: queremos poder determinar sua localização precisa. Esse é exatamente o objetivo da **detecção de objetos**.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Detecção de objetos](../../../../../translated_images/pt-BR/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Imagem de [site do YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Uma abordagem ingênua para detecção de objetos

Se quiséssemos encontrar um gato em uma imagem, uma abordagem muito ingênua para detecção de objetos seria a seguinte:

1. Divida a imagem em vários blocos
2. Execute a classificação de imagens em cada bloco.
3. Os blocos que resultarem em uma ativação suficientemente alta podem ser considerados como contendo o objeto em questão.

![Detecção ingênua de objetos](../../../../../translated_images/pt-BR/naive-detection.e7f1ba220ccd08c6.webp)

> *Imagem de [Notebook de exercícios](ObjectDetection.ipynb)*

No entanto, essa abordagem está longe de ser ideal, pois permite que o algoritmo localize a caixa delimitadora do objeto apenas de forma muito imprecisa. Para obter uma localização mais precisa, precisamos executar algum tipo de **regressão** para prever as coordenadas das caixas delimitadoras — e, para isso, precisamos de conjuntos de dados específicos.

## Regressão para detecção de objetos

[Esta publicação do blog](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) traz uma ótima introdução acessível à detecção de formas.

## Conjuntos de dados para detecção de objetos

Você pode encontrar os seguintes conjuntos de dados para essa tarefa:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 classes
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 classes, caixas delimitadoras e máscaras de segmentação

![COCO](../../../../../translated_images/pt-BR/coco-examples.71bc60380fa6cceb.webp)

## Métricas de detecção de objetos

### Interseção sobre união

Na classificação de imagens, é fácil medir o desempenho do algoritmo. Já na detecção de objetos, precisamos medir tanto a correção da classe quanto a precisão da localização inferida da caixa delimitadora. Para esta última, usamos a chamada **Interseção sobre união** (IoU), que mede o quanto duas caixas (ou duas áreas quaisquer) se sobrepõem.

![IoU](../../../../../translated_images/pt-BR/iou_equation.9a4751d40fff4e11.webp)

> *Figura 2 de [esta excelente publicação do blog sobre IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

A ideia é simples: dividimos a área de interseção entre duas figuras pela área da união delas. Para duas áreas idênticas, a IoU seria 1; para áreas completamente separadas, seria 0. Nos demais casos, variaria de 0 a 1. Normalmente, consideramos apenas as caixas delimitadoras cuja IoU está acima de determinado valor.

### Precisão média

Suponha que queiramos medir o quanto uma determinada classe de objetos $C$ é reconhecida. Para medi-la, usamos a métrica de **Precisão média** calculada da seguinte forma:

1. Considere que a curva Precisão-Revocação mostra a precisão em função do valor do limiar de detecção (de 0 a 1).
2. Dependendo do limiar, detectaremos mais ou menos objetos na imagem, com diferentes valores de precisão e revocação.
3. A curva terá a seguinte aparência:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Imagem de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

A Precisão média para uma determinada classe $C$ é a área sob essa curva. Mais precisamente, o eixo de Revocação normalmente é dividido em 10 partes, e a Precisão é calculada pela média em todos esses pontos:

$$
AP = {1\sobre11}\soma_{i=0}^{10}\mbox{Precisão}(\mbox{Revocação}={i\sobre10})
$$

### AP e IoU

Consideraremos apenas as detecções cuja IoU esteja acima de determinado valor. Por exemplo, no conjunto de dados PASCAL VOC, normalmente se considera $\mbox{Limiar de IoU} = 0.5$ , enquanto no COCO a AP é medida para diferentes valores do $\mbox{Limiar de IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Imagem de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Precisão média média - mAP

A principal métrica para detecção de objetos é chamada de **Precisão média média**, ou **mAP**. É o valor da Precisão média calculado como a média entre todas as classes de objetos e, às vezes, também entre diferentes $\mbox{limiares de IoU}$. O processo de cálculo da **mAP** está descrito
[nesta publicação do blog](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), e também [aqui, com exemplos de código](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Supressão não máxima

Em geral, os detectores preveem várias caixas sobrepostas para o mesmo objeto. Para manter apenas uma caixa por objeto, quase todos os detectores finalizam o processo com a **supressão não máxima** (NMS):

1. Ordene as caixas pela pontuação de confiança e mantenha a melhor.
2. Descarte todas as caixas restantes que se sobreponham à caixa mantida com uma IoU acima de um limiar (por exemplo, 0.5) — elas provavelmente descrevem o mesmo objeto.
3. Repita o processo com as caixas restantes.

Um **limiar de pontuação** separado remove as caixas com baixa confiança. Juntos, esses dois parâmetros controlam o equilíbrio entre objetos não detectados e falsos alarmes. Você pode implementar a IoU, a NMS e a AP por conta própria no [notebook do PyTorch](ObjectDetectionPyTorch.ipynb).

## Diferentes abordagens de detecção de objetos

Há duas grandes categorias de algoritmos de detecção de objetos:

* **Redes de propostas de regiões** (R-CNN, Fast R-CNN, Faster R-CNN). A ideia principal é gerar **regiões de interesse** (ROI) e executar uma CNN sobre elas, buscando a ativação máxima. É um pouco semelhante à abordagem ingênua, com a diferença de que as ROIs são geradas de forma mais inteligente. Uma das principais desvantagens desses métodos é que são lentos, pois precisamos executar muitas passagens do classificador CNN sobre a imagem.
* **Uma passagem** (YOLO, SSD, RetinaNet) métodos. Nessas arquiteturas, projetamos a rede para prever tanto as classes quanto as ROIs em uma única passagem.

### R-CNN: CNN baseada em regiões

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) usa [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) para gerar uma estrutura hierárquica de regiões de ROI, que são então processadas por extratores de características CNN e classificadores SVM para determinar a classe do objeto, além de regressão linear para determinar as *coordenadas da caixa delimitadora* . [Artigo oficial](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/pt-BR/rcnn1.cae407020dfb1d1f.webp)

> *Imagem de van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/pt-BR/rcnn2.2d9530bb83516484.webp)

> *Imagens de [este blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Essa abordagem é semelhante à R-CNN, mas as regiões são definidas depois que as camadas convolucionais são aplicadas.

![FRCNN](../../../../../translated_images/pt-BR/f-rcnn.3cda6d9bb4188875.webp)

> Imagem de [artigo oficial](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

A ideia principal dessa abordagem é usar uma rede neural para prever ROIs — a chamada *Rede de propostas de regiões*. [Artigo](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/pt-BR/faster-rcnn.8d46c099b87ef30a.webp)

> Imagem do [artigo oficial](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Rede totalmente convolucional baseada em regiões

Esse algoritmo é ainda mais rápido que o Faster R-CNN. A ideia principal é a seguinte:

1. Extraímos características usando ResNet-101
1. As características são processadas por **Mapa de pontuação sensível à posição**. Cada objeto das $C$ classes é dividido em $k\por k$ regiões, e treinamos a rede para prever partes dos objetos.
1. Para cada parte das $k\por k$ regiões, todas as redes votam nas classes dos objetos, e a classe com mais votos é selecionada.

![imagem de r-fcn](../../../../../translated_images/pt-BR/r-fcn.13eb88158b99a3da.webp)

> Imagem do [artigo oficial](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO é um algoritmo em tempo real de uma única passagem. A ideia principal é a seguinte:

 * A imagem é dividida em $S\por S$ regiões
 * Para cada região, a **CNN** prevê $n$ objetos possíveis, as *coordenadas da caixa delimitadora* e a *probabilidade de*=*confiança* * IoU.

 ![YOLO](../../../../../translated_images/pt-BR/yolo.a2648ec82ee8bb4e.webp)

> Imagem do [artigo oficial](https://arxiv.org/abs/1506.02640)

### Outros algoritmos

* RetinaNet: [artigo oficial](https://arxiv.org/abs/1708.02002)
   - [Implementação em PyTorch na Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementação em Keras](https://github.com/fizyr/keras-retinanet) (histórica, não atualizada desde março de 2023)
   - [Detecção de objetos com RetinaNet](https://keras.io/examples/vision/retinanet/) nos exemplos do Keras
* SSD (Single Shot Detector): [artigo oficial](https://arxiv.org/abs/1512.02325)

### Detectores modernos

A detecção de objetos é uma área em rápida evolução, e as arquiteturas acima são a base do que é usado atualmente:

* A família **YOLO** continuou a evoluir muito além da versão original (YOLOv2, v3, ... e os modelos mantidos do [Ultralytics YOLO](https://docs.ultralytics.com/) modelos). Esses modelos são populares em aplicações em tempo real e são fáceis de usar com apenas algumas linhas de Python.
* **DETR** ([artigo](https://arxiv.org/abs/2005.12872)) usa um transformer para prever diretamente um *conjunto* de caixas de tamanho fixo, portanto não precisa de NMS nem de propostas de regiões projetadas manualmente. Há modelos DETR pré-treinados disponíveis na biblioteca [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Modelos pré-treinados de Faster R-CNN, RetinaNet, SSD e outros detectores treinados no COCO estão disponíveis prontos para uso no [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Na prática, muitas vezes você começará com um desses modelos e fará o ajuste fino com seus próprios dados.

## ✍️ Exercícios: detecção de objetos

Continue seu aprendizado nos seguintes notebooks:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - a abordagem ingênua baseada em blocos e um modelo simples de regressão de caixas delimitadoras em Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implemente IoU, supressão não máxima e Precisão média do zero e execute um detector de objetos pré-treinado do `torchvision` em uma imagem real.

## Conclusão

Nesta aula, você fez um rápido passeio por todas as diferentes maneiras de realizar a detecção de objetos!

## 🚀 Desafio

Leia estes artigos e notebooks sobre YOLO. Eles são históricos: abordam o YOLO original e o YOLOv2 e usam código da época do Keras 2 e do TensorFlow 1, que não é atualizado desde 2023. Portanto, leia-os para entender as ideias, não para executá-los. Para testar um detector por conta própria, use os modelos pré-treinados do torchvision em [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) ou os modelos mantidos do [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [Boa publicação no blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) que descreve o YOLO (2018)
 * [Site oficial](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementação em Keras](https://github.com/experiencor/keras-yolo2) (histórica, atualizada pela última vez em março de 2023), [notebook passo a passo](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementação em Keras](https://github.com/experiencor/keras-yolo2) (histórica), [notebook passo a passo](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Revisão e estudo individual

* [Detecção de objetos](https://tjmachinelearning.com/lectures/1718/obj/) por Nikhil Sardana
* [Uma boa comparação entre algoritmos de detecção de objetos](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Revisão de algoritmos de aprendizado profundo para detecção de objetos](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Uma introdução passo a passo aos algoritmos básicos de detecção de objetos](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementação do Faster R-CNN em Python para detecção de objetos](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Trabalho: detecção de objetos](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->