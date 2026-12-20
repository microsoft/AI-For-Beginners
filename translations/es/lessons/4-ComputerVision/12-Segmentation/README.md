# Segmentación

Anteriormente aprendimos sobre la detección de objetos, que nos permite localizar objetos en la imagen prediciendo sus *cuadros delimitadores*. Sin embargo, para algunas tareas no solo necesitamos cuadros delimitadores, sino también una localización de objetos más precisa. Esta tarea se llama  **segmentación**.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/23)

La segmentación puede considerarse **clasificación de píxeles**, mientras que para **cada** píxel de la imagen debemos predecir su clase (*fondo* que es una de las clases). Hay dos algoritmos principales de segmentación:

* **La segmentación semántica** solo indica la clase del píxel y no distingue entre diferentes objetos de la misma clase
* **La segmentación de instancias** divide las clases en instancias diferentes.

Por ejemplo, en la segmentación de instancias, estas ovejas son objetos diferentes, pero en la segmentación semántica todas las ovejas se representan mediante una sola clase.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/es/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Imagen de [esta publicación de blog](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Existen diferentes arquitecturas neuronales para la segmentación, pero todas tienen la misma estructura. En cierto modo, es similar al autocodificador sobre el que aprendiste anteriormente, pero en lugar de reconstruir la imagen original, nuestro objetivo es reconstruir una **máscara**. Por lo tanto, una red de segmentación tiene las siguientes partes:

* **El codificador** extrae características de la imagen de entrada
* **El decodificador** transforma esas características en la **imagen de máscara**, del mismo tamaño y con un número de canales correspondiente al número de clases.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/es/segm.92442f2cb42ff4fa.webp" width="80%">

> Imagen de [esta publicación](https://arxiv.org/pdf/2001.05566.pdf)

Debemos mencionar especialmente la función de pérdida que se utiliza para la segmentación. Al usar autocodificadores clásicos, necesitamos medir la similitud entre dos imágenes, y podemos usar el error cuadrático medio (MSE) para ello. En la segmentación, cada píxel de la imagen de máscara objetivo representa el número de clase (codificado one-hot a lo largo de la tercera dimensión), así que necesitamos usar funciones de pérdida específicas para la clasificación: la pérdida de entropía cruzada, calculada como el promedio de todos los píxeles. Si la máscara es binaria, se usa la **pérdida de entropía cruzada binaria** (BCE) .

> ✅ La codificación one-hot es una forma de codificar una etiqueta de clase en un vector cuya longitud es igual al número de clases. Echa un vistazo a [este artículo](https://datagy.io/sklearn-one-hot-encode/) sobre esta técnica.

## Segmentación para imágenes médicas

En esta lección, veremos la segmentación en acción entrenando la red para reconocer nevos humanos (también conocidos como lunares) en imágenes médicas. La fuente de las imágenes es la base de datos de imágenes dermatoscópicas PH², descrita en el artículo de [Mendonça y sus colegas de 2013](https://doi.org/10.1109/EMBC.2013.6610779). El enlace al archivo anterior no está disponible, y no se han verificado una descarga autorizada actual ni sus condiciones. Consulta la nota sobre la configuración del conjunto de datos en cualquiera de los dos cuadernos antes de continuar. Este conjunto de datos contiene 200 imágenes de tres clases: nevo típico, nevo atípico y melanoma. Todas las imágenes también incluyen una **máscara** correspondiente que delimita el nevo.

> ✅ Esta técnica es especialmente adecuada para este tipo de imágenes médicas, pero ¿qué otras aplicaciones del mundo real se te ocurren?

<img alt="navi" src="../../../../../translated_images/es/navi.2f20b727910110ea.webp"/>

> Imagen de la base de datos PH<sup>2</sup> Base de datos

Entrenaremos un modelo para segmentar cualquier nevo y separarlo del fondo.

## ✍️ Ejercicios: segmentación semántica

Abre los cuadernos siguientes para aprender más sobre diferentes arquitecturas de segmentación semántica, practicar con ellas y verlas en acción.

* [Segmentación semántica con PyTorch](SemanticSegmentationPytorch.ipynb)
* [Segmentación semántica con TensorFlow](SemanticSegmentationTF.ipynb)

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Conclusión

La segmentación es una técnica muy potente para la clasificación de imágenes, que va más allá de los cuadros delimitadores y permite clasificar a nivel de píxel. Se utiliza en imágenes médicas, entre otras aplicaciones.

## 🚀 Desafío

La segmentación corporal es solo una de las tareas habituales que podemos realizar con imágenes de personas. Otras tareas importantes incluyen la **detección del esqueleto** y la **detección de la pose**. Prueba la [biblioteca OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) para ver cómo se puede usar la detección de la pose.

## Repaso y estudio autónomo

Este [artículo de Wikipedia](https://wikipedia.org/wiki/Image_segmentation) ofrece un buen resumen de las diversas aplicaciones de esta técnica. Aprende por tu cuenta más sobre los subcampos de la segmentación de instancias y la segmentación panóptica en este ámbito de investigación.

## [Tarea](lab/README.md)

En este laboratorio, prueba la **segmentación del cuerpo humano** usando el [conjunto de datos Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) de Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->