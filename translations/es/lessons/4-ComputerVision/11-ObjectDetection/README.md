# Detección de objetos

Los modelos de clasificación de imágenes que hemos visto hasta ahora recibían una imagen y producían un resultado categórico, como la clase «número» en un problema de MNIST. Sin embargo, en muchos casos no queremos limitarnos a saber que una imagen muestra objetos: queremos poder determinar su ubicación exacta. Ese es precisamente el objetivo de la **detección de objetos**.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Detección de objetos](../../../../../translated_images/es/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Imagen de [el sitio web de YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Un enfoque ingenuo para la detección de objetos

Si quisiéramos encontrar un gato en una imagen, un enfoque muy ingenuo para la detección de objetos sería el siguiente:

1. Dividir la imagen en varias teselas
2. Ejecutar la clasificación de imágenes en cada tesela.
3. Se puede considerar que las teselas que producen una activación lo bastante alta contienen el objeto en cuestión.

![Detección de objetos ingenua](../../../../../translated_images/es/naive-detection.e7f1ba220ccd08c6.webp)

> *Imagen de [Cuaderno de ejercicios](ObjectDetection.ipynb)*

Sin embargo, este enfoque dista mucho de ser ideal, porque solo permite que el algoritmo ubique el cuadro delimitador del objeto de manera muy imprecisa. Para obtener una ubicación más precisa, necesitamos ejecutar algún tipo de **regresión** para predecir las coordenadas de los cuadros delimitadores, y para ello necesitamos conjuntos de datos específicos.

## Regresión para la detección de objetos

[Esta publicación del blog](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) ofrece una excelente introducción sencilla a la detección de formas.

## Conjuntos de datos para la detección de objetos

Es posible que encuentres los siguientes conjuntos de datos para esta tarea:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) : 20 clases
* [COCO](http://cocodataset.org/#home) : objetos comunes en contexto. 80 clases, cuadros delimitadores y máscaras de segmentación

![COCO](../../../../../translated_images/es/coco-examples.71bc60380fa6cceb.webp)

## Métricas de detección de objetos

### Intersección sobre unión

Mientras que en la clasificación de imágenes es fácil medir el rendimiento del algoritmo, en la detección de objetos necesitamos medir tanto la corrección de la clase como la precisión de la ubicación inferida del cuadro delimitador. Para esto último, usamos la llamada **intersección sobre unión** (IoU), que mide cuánto se superponen dos cuadros (o dos áreas cualesquiera) .

![IoU](../../../../../translated_images/es/iou_equation.9a4751d40fff4e11.webp)

> *Figura 2 de [esta excelente publicación del blog sobre IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

La idea es sencilla: dividimos el área de intersección entre dos figuras por el área de su unión. Para dos áreas idénticas, IoU sería 1, mientras que para áreas completamente disjuntas sería 0. En los demás casos, variará entre 0 y 1. Normalmente solo consideramos los cuadros delimitadores cuyo IoU supera cierto valor.

### Precisión promedio

Supongamos que queremos medir qué tan bien se reconoce una clase determinada de objetos $C$ . Para medirlo, usamos las métricas de **precisión promedio** , que se calcula de la siguiente manera:

1. Considera la curva de precisión y recuperación, que muestra la precisión en función del valor del umbral de detección (entre 0 y 1).
2. Según el umbral, detectaremos más o menos objetos en la imagen y obtendremos distintos valores de precisión y recuperación.
3. La curva tendrá este aspecto:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Imagen de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

La precisión promedio de una clase determinada $C$ es el área bajo esta curva. Más precisamente, el eje de recuperación suele dividirse en 10 partes y se calcula el promedio de la precisión en todos esos puntos:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precisión}(\mbox{Recuperación}={i\over10})
$$

### AP e IoU

Consideraremos solo las detecciones cuyo IoU supere cierto valor. Por ejemplo, en el conjunto de datos PASCAL VOC normalmente se supone que $\mbox{Umbral de IoU} = 0.5$ es el valor, mientras que en COCO se mide AP con distintos valores del $\mbox{umbral de IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Imagen de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Precisión promedio media - mAP

La métrica principal para la detección de objetos se llama **precisión promedio media**, o **mAP**. Es el valor de la precisión promedio, promediado entre todas las clases de objetos y, a veces, también entre $\mbox{umbrales de IoU}$. El proceso para calcular **mAP** se describe
[en esta publicación del blog](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), y también [aquí, con ejemplos de código](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Supresión no máxima

Por lo general, los detectores predicen varios cuadros superpuestos para un mismo objeto. Para conservar solo un cuadro por objeto, casi todos los detectores terminan aplicando la **supresión no máxima** (NMS):

1. Ordena los cuadros por nivel de confianza y conserva el mejor.
2. Descarta todos los cuadros restantes que se superpongan con el cuadro conservado con un IoU superior a un umbral (por ejemplo, 0.5) : lo más probable es que describan el mismo objeto.
3. Repite el proceso con los cuadros restantes.

Un **umbral de puntuación** independiente elimina los cuadros con poca confianza. En conjunto, estos dos parámetros controlan el equilibrio entre los objetos no detectados y las falsas alarmas. Puedes implementar IoU, NMS y AP por tu cuenta en el [cuaderno de PyTorch](ObjectDetectionPyTorch.ipynb).

## Distintos enfoques para la detección de objetos

Hay dos grandes categorías de algoritmos de detección de objetos:

* **Redes de propuestas de regiones** (R-CNN, Fast R-CNN, Faster R-CNN). La idea principal es generar **regiones de interés** (ROI) y ejecutar una CNN sobre ellas para buscar la activación máxima. Es algo parecido al enfoque ingenuo, salvo que las ROI se generan de una forma más inteligente. Una de las principales desventajas de estos métodos es que son lentos, porque necesitamos realizar muchas pasadas del clasificador CNN sobre la imagen.
* **De una sola pasada** (YOLO, SSD, RetinaNet) . En estas arquitecturas, diseñamos la red para que prediga tanto las clases como las ROI en una sola pasada.

### R-CNN: CNN basada en regiones

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) utiliza [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) para generar una estructura jerárquica de regiones ROI, que luego se procesan mediante extractores de características CNN y clasificadores SVM para determinar la clase del objeto, y regresión lineal para determinar las coordenadas del *cuadro delimitador* . [Artículo oficial](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/es/rcnn1.cae407020dfb1d1f.webp)

> *Imagen de van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/es/rcnn2.2d9530bb83516484.webp)

> *Imágenes de [este blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Este enfoque es similar a R-CNN, pero las regiones se definen después de aplicar las capas convolucionales.

![FRCNN](../../../../../translated_images/es/f-rcnn.3cda6d9bb4188875.webp)

> Imagen de [el artículo oficial](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

La idea principal de este enfoque es usar una red neuronal para predecir las ROI: la llamada *red de propuestas de regiones*. [Artículo](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/es/faster-rcnn.8d46c099b87ef30a.webp)

> Imagen de [el artículo oficial](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: red totalmente convolucional basada en regiones

Este algoritmo es incluso más rápido que Faster R-CNN. La idea principal es la siguiente:

1. Extraemos características con ResNet-101
1. Las características se procesan mediante un **mapa de puntuación sensible a la posición**. Cada objeto de las $C$ clases se divide en $k\por k$ regiones y entrenamos la red para predecir partes de los objetos.
1. Para cada parte de las $k\por k$ regiones, todas las redes votan por las clases de objetos y se selecciona la clase con más votos.

![imagen de r-fcn](../../../../../translated_images/es/r-fcn.13eb88158b99a3da.webp)

> Imagen del [artículo oficial](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO es un algoritmo en tiempo real de una sola pasada. La idea principal es la siguiente:

 * La imagen se divide en $S\por S$ regiones
 * Para cada región, la **CNN** predice $n$ objetos posibles, las coordenadas del *cuadro delimitador* y la probabilidad de *confianza*=*IoU* * .

 ![YOLO](../../../../../translated_images/es/yolo.a2648ec82ee8bb4e.webp)

> Imagen del [artículo oficial](https://arxiv.org/abs/1506.02640)

### Otros algoritmos

* RetinaNet: [artículo oficial](https://arxiv.org/abs/1708.02002)
   - [Implementación de PyTorch en Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementación de Keras](https://github.com/fizyr/keras-retinanet) (histórica, sin actualizar desde marzo de 2023)
   - [Detección de objetos con RetinaNet](https://keras.io/examples/vision/retinanet/) en Keras Samples
* SSD (detector de una sola pasada): [artículo oficial](https://arxiv.org/abs/1512.02325)

### Detectores modernos

La detección de objetos es un campo que evoluciona rápidamente, y las arquitecturas anteriores son la base de lo que se usa hoy en día:

* La **familia YOLO** ha seguido evolucionando mucho más allá de la versión original (YOLOv2, v3, ... y los modelos mantenidos de [Ultralytics YOLO](https://docs.ultralytics.com/) modelos). Estos modelos son populares para aplicaciones en tiempo real y son fáciles de usar con solo unas pocas líneas de Python.
* **DETR** ([artículo](https://arxiv.org/abs/2005.12872)) utiliza un transformer para predecir directamente un *conjunto* de cuadros de tamaño fijo, por lo que no necesita NMS ni propuestas de regiones diseñadas manualmente. Hay modelos DETR preentrenados disponibles en la [biblioteca Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* En [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)hay disponibles de forma inmediata detectores preentrenados como Faster R-CNN, RetinaNet y SSD, entrenados con COCO, entre otros. En la práctica, a menudo empezarás con uno de estos modelos y lo ajustarás con tus propios datos.

## ✍️ Ejercicios: detección de objetos

Continúa aprendiendo con los siguientes cuadernos:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) : el enfoque ingenuo basado en teselas y un modelo sencillo de regresión de cuadros delimitadores en Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) : implementar desde cero IoU, supresión no máxima y precisión promedio, y ejecutar un detector de objetos preentrenado `torchvision` en una imagen real.

## Conclusión

En esta lección, hiciste un recorrido rápido por las distintas maneras de realizar la detección de objetos!

## 🚀 Desafío

Lee estos artículos y cuadernos sobre YOLO. Son históricos: tratan sobre el YOLO original y YOLOv2, y usan código de la época de Keras 2 y TensorFlow 1 que no se ha actualizado desde 2023. Léelos para comprender las ideas, no para ejecutarlos. Para probar un detector, utiliza los modelos torchvision preentrenados en [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) o los modelos mantenidos de [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [Buena publicación del blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) que describe YOLO (2018)
 * [Sitio oficial](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementación de Keras](https://github.com/experiencor/keras-yolo2) (histórica, actualizada por última vez en marzo de 2023), [cuaderno paso a paso](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementación de Keras](https://github.com/experiencor/keras-yolo2) (histórica), [cuaderno paso a paso](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Repaso y estudio autónomo

* [Detección de objetos](https://tjmachinelearning.com/lectures/1718/obj/) de Nikhil Sardana
* [Una buena comparación de algoritmos de detección de objetos](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Repaso de algoritmos de aprendizaje profundo para la detección de objetos](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Introducción paso a paso a los algoritmos básicos de detección de objetos](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementación de Faster R-CNN en Python para la detección de objetos](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Tarea: Detección de objetos](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->