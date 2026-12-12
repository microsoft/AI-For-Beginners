# Detecção de objetos

Os modelos de classificação de imagens com os quais trabalhamos até agora recebiam uma imagem e produziam um resultado categórico, como a classe “número” em um problema de MNIST. No entanto, em muitos casos, não queremos apenas saber se uma imagem retrata objetos: queremos conseguir determinar sua localização exata. Esse é exatamente o objetivo da **detecção de objetos**.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Detecção de objetos](../../../../../translated_images/pt-BR/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Imagem do [site do YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Uma abordagem ingênua para detecção de objetos

Supondo que quiséssemos encontrar um gato em uma imagem, uma abordagem muito ingênua para a detecção de objetos seria a seguinte:

1. Dividir a imagem em vários blocos
2. Executar a classificação de imagens em cada bloco.
3. Podemos considerar que os blocos que resultarem em uma ativação suficientemente alta contêm o objeto em questão.

![Detecção ingênua de objetos](../../../../../translated_images/pt-BR/naive-detection.e7f1ba220ccd08c6.webp)

> *Imagem do [Notebook de exercícios](ObjectDetection.ipynb)*

No entanto, essa abordagem está longe de ser ideal, pois permite que o algoritmo localize a caixa delimitadora do objeto apenas de forma muito imprecisa. Para obter uma localização mais precisa, precisamos executar algum tipo de **regressão** para prever as coordenadas das caixas delimitadoras — e, para isso, precisamos de conjuntos de dados específicos.

## Regressão para detecção de objetos

[Esta publicação do blog](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) apresenta uma ótima introdução acessível à detecção de formas.

## Conjuntos de dados para detecção de objetos

Você pode encontrar os seguintes conjuntos de dados para essa tarefa:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 classes
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 classes, caixas delimitadoras e máscaras de segmentação

![COCO](../../../../../translated_images/pt-BR/coco-examples.71bc60380fa6cceb.webp)

## Métricas de detecção de objetos

### Interseção sobre união

Na classificação de imagens, é fácil medir o desempenho do algoritmo. Já na detecção de objetos, precisamos medir tanto a correção da classe quanto a precisão da localização inferida da caixa delimitadora. Para esta última, usamos a chamada **interseção sobre união** (IoU), que mede o quanto duas caixas (ou duas áreas arbitrárias) se sobrepõem.

![IoU](../../../../../translated_images/pt-BR/iou_equation.9a4751d40fff4e11.webp)

> *Figura 2 de [esta excelente publicação do blog sobre IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

A ideia é simples: dividimos a área de interseção entre duas figuras pela área da união delas. Para duas áreas idênticas, a IoU seria 1, enquanto para áreas completamente disjuntas seria 0. Caso contrário, seu valor varia de 0 a 1. Normalmente, consideramos apenas as caixas delimitadoras cuja IoU esteja acima de determinado valor.

### Precisão média

Suponha que queiramos medir o quão bem uma determinada classe de objetos $C$ é reconhecida. Para medi-la, usamos a métrica de **Precisão média** calculada da seguinte forma:

1. Considere a curva Precisão-Revocação, que mostra a precisão em função do valor do limiar de detecção (de 0 a 1).
2. Dependendo do limiar, detectaremos mais ou menos objetos na imagem e obteremos diferentes valores de precisão e revocação.
3. A curva terá esta aparência:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Imagem de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

A Precisão média para uma determinada classe $C$ é a área sob essa curva. Mais precisamente, o eixo da revocação costuma ser dividido em 10 partes, e a precisão é calculada como a média em todos esses pontos:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP e IoU

Consideraremos apenas as detecções cuja IoU esteja acima de determinado valor. Por exemplo, no conjunto de dados PASCAL VOC, normalmente $\mbox{IoU Threshold} = 0.5$ é considerado, enquanto no COCO a AP é medida para diferentes valores de $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Imagem de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Precisão média — mAP

A principal métrica para detecção de objetos é chamada de **Precisão média**, ou **mAP**. É o valor da Precisão média calculado como a média entre todas as classes de objetos e, às vezes, também entre os valores de $\mbox{IoU Threshold}$. Mais detalhadamente, o processo de cálculo da **mAP** está descrito
[nesta publicação do blog](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), e também [aqui, com exemplos de código](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Supressão não máxima

Os detectores geralmente preveem várias caixas sobrepostas para o mesmo objeto. Para manter apenas uma caixa por objeto, quase todos os detectores finalizam o processo com a **supressão não máxima** (NMS):

1. Ordene as caixas pelo nível de confiança e mantenha a melhor.
2. Descarte todas as caixas restantes que se sobreponham à caixa mantida com uma IoU acima de um limiar (por exemplo, 0.5) — provavelmente, elas descrevem o mesmo objeto.
3. Repita o processo com as caixas restantes.

Um **limiar de pontuação** separado remove as caixas com baixa confiança. Juntos, esses dois parâmetros controlam o equilíbrio entre objetos não detectados e falsos alarmes. Você pode implementar a IoU, a NMS e a AP por conta própria no [notebook do PyTorch](ObjectDetectionPyTorch.ipynb).

## Diferentes abordagens para detecção de objetos

Há duas grandes categorias de algoritmos de detecção de objetos:

* **Redes de Propostas de Regiões** (R-CNN, Fast R-CNN, Faster R-CNN). A ideia principal é gerar **Regiões de Interesse** (ROI) e executar uma CNN sobre elas, buscando a ativação máxima. É um pouco semelhante à abordagem ingênua, com a diferença de que as ROIs são geradas de forma mais inteligente. Uma das principais desvantagens desses métodos é que são lentos, pois precisamos executar várias passagens do classificador CNN sobre a imagem.
* **Uma passagem** (YOLO, SSD, RetinaNet) métodos. Nessas arquiteturas, projetamos a rede para prever as classes e as ROIs em uma única passagem.

### R-CNN: CNN baseada em regiões

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) usa o [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) para gerar uma estrutura hierárquica de regiões de ROI, que são então processadas por extratores de características CNN e classificadores SVM para determinar a classe do objeto, e por regressão linear para determinar as *coordenadas da caixa delimitadora* . [Artigo oficial](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/pt-BR/rcnn1.cae407020dfb1d1f.webp)

> *Imagem de van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/pt-BR/rcnn2.2d9530bb83516484.webp)

> *Imagens desta [publicação do blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN — Fast R-CNN

Essa abordagem é semelhante à R-CNN, mas as regiões são definidas depois da aplicação das camadas convolucionais.

![FRCNN](../../../../../translated_images/pt-BR/f-rcnn.3cda6d9bb4188875.webp)

> Imagem do [artigo oficial](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

A ideia principal dessa abordagem é usar uma rede neural para prever ROIs — a chamada *Rede de Propostas de Regiões*. [Artigo](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/pt-BR/faster-rcnn.8d46c099b87ef30a.webp)

> Imagem do [artigo oficial](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Rede totalmente convolucional baseada em regiões

Esse algoritmo é ainda mais rápido que o Faster R-CNN. A ideia principal é a seguinte:

1. Extraímos características usando o ResNet-101
1. As características são processadas por um **Mapa de pontuação sensível à posição**. Cada objeto das $C$ classes é dividido em $k\por k$ regiões, e treinamos a rede para prever partes dos objetos.
1. Para cada parte das $k\por k$ regiões, todas as redes votam nas classes de objetos, e a classe com o maior número de votos é selecionada.

![imagem r-fcn](../../../../../translated_images/pt-BR/r-fcn.13eb88158b99a3da.webp)

> Imagem do [artigo oficial](https://arxiv.org/abs/1605.06409)

### YOLO — You Only Look Once

YOLO é um algoritmo de passagem única em tempo real. A ideia principal é a seguinte:

 * A imagem é dividida em $S\por S$ regiões
 * Para cada região, a **CNN** prevê $n$ objetos possíveis, as *coordenadas da caixa delimitadora e a* probabilidade de *confiança*=*IoU.* * YOLO

 ![Imagem do](../../../../../translated_images/pt-BR/yolo.a2648ec82ee8bb4e.webp)

> artigo oficial [Outros algoritmos](https://arxiv.org/abs/1506.02640)

### RetinaNet:

* artigo oficial [Implementação em PyTorch na Torchvision](https://arxiv.org/abs/1708.02002)
   - [Implementação em Keras](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Detecção de objetos com RetinaNet](https://github.com/fizyr/keras-retinanet)
   - [nos exemplos do Keras](https://keras.io/examples/vision/retinanet/) SSD
* Single Shot Detector (artigo oficial): [Detectores modernos](https://arxiv.org/abs/1512.02325)

### A detecção de objetos é uma área que evolui rapidamente, e as arquiteturas acima são a base do que é usado atualmente:

A família

* YOLO **continuou evoluindo muito além da versão original** YOLOv2, v3, ... e os modelos mantidos do (Ultralytics YOLO [modelos](https://docs.ultralytics.com/) . Esses modelos são populares em aplicações em tempo real e são fáceis de usar com apenas algumas linhas de Python.)DETR
* **artigo** ([usa um transformer para prever diretamente um](https://arxiv.org/abs/2005.12872)) conjunto *de caixas de tamanho fixo, dispensando a NMS ou propostas de regiões projetadas manualmente. Modelos DETR pré-treinados estão disponíveis na biblioteca* Hugging Face Transformers [biblioteca](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Modelos pré-treinados de Faster R-CNN, RetinaNet, SSD e outros detectores treinados com COCO estão disponíveis prontos para uso no [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Na prática, muitas vezes você começará com um desses modelos e fará o ajuste fino com seus próprios dados.

## ✍️ Exercícios: detecção de objetos

Continue seu aprendizado nos seguintes notebooks:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - a abordagem ingênua baseada em blocos e um modelo simples de regressão de caixas delimitadoras em Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implemente IoU, supressão não máxima e Precisão média do zero e execute um detector de objetos pré-treinado `torchvision` em uma imagem real.

## Conclusão

Nesta lição, você fez um passeio rápido pelas várias maneiras de realizar a detecção de objetos!

## 🚀 Desafio

Leia estes artigos e notebooks sobre YOLO e experimente-os você mesmo

* [Boa publicação de blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) que descreve o YOLO
 * [Site oficial](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementação em Keras](https://github.com/experiencor/keras-yolo2), [notebook passo a passo](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementação em Keras](https://github.com/experiencor/keras-yolo2), [notebook passo a passo](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Revisão e estudo individual

* [Detecção de objetos](https://tjmachinelearning.com/lectures/1718/obj/) por Nikhil Sardana
* [Uma boa comparação entre algoritmos de detecção de objetos](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Revisão de algoritmos de Deep Learning para detecção de objetos](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Uma introdução passo a passo aos algoritmos básicos de detecção de objetos](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementação do Faster R-CNN em Python para detecção de objetos](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Tarefa: detecção de objetos](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->