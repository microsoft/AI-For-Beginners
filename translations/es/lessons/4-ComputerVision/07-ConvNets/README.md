# Redes neuronales convolucionales

Ya hemos visto que las redes neuronales son bastante buenas para trabajar con imágenes, e incluso un perceptrón de una sola capa puede reconocer dígitos escritos a mano del conjunto de datos MNIST con una precisión razonable. Sin embargo, el conjunto de datos MNIST es muy particular, y todos los dígitos están centrados en la imagen, lo que simplifica la tarea.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/13)

En la vida real, queremos poder reconocer objetos en una imagen independientemente de su ubicación exacta. La visión artificial es distinta de la clasificación genérica porque, cuando intentamos encontrar un objeto determinado en la imagen, la recorremos buscando ciertos **patrones** y sus combinaciones. Por ejemplo, al buscar un gato, primero podemos buscar líneas horizontales que formen bigotes, y luego una combinación determinada de bigotes puede indicarnos que en realidad se trata de la imagen de un gato. La posición relativa y la presencia de ciertos patrones son importantes, no su posición exacta en la imagen.

Para extraer patrones, usaremos la noción de **filtros convolucionales**. Como saben, una imagen se representa mediante una matriz 2D o un tensor 3D con profundidad de color. Aplicar un filtro significa que tomamos un **pequeño núcleo de filtro** matricial y, para cada píxel de la imagen original, calculamos el promedio ponderado de los puntos vecinos. Podemos imaginarlo como una pequeña ventana que se desliza por toda la imagen y promedia todos los píxeles según los pesos de la matriz del núcleo del filtro.

![Filtro de bordes verticales](../../../../../translated_images/es/filter-vert.b7148390ca0bc356.webp) | ![Filtro de bordes horizontales](../../../../../translated_images/es/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Imagen de Dmitry Soshnikov

Por ejemplo, si aplicamos filtros de bordes verticales y horizontales de 3x3 a los dígitos de MNIST, podemos obtener realces (p. ej., valores altos) en los lugares donde hay bordes verticales y horizontales en nuestra imagen original. Por lo tanto, esos dos filtros pueden usarse para «buscar» bordes. Del mismo modo, podemos diseñar distintos filtros para buscar otros patrones de bajo nivel:

<img src="../../../../../translated_images/es/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Imagen del [banco de filtros de Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Sin embargo, aunque podemos diseñar los filtros manualmente para extraer algunos patrones, también podemos diseñar la red de modo que aprenda los patrones automáticamente. Esta es una de las ideas principales detrás de las CNN.

## Ideas principales detrás de las CNN

El funcionamiento de las CNN se basa en las siguientes ideas importantes:

* Los filtros convolucionales pueden extraer patrones
* Podemos diseñar la red de modo que los filtros se entrenen automáticamente
* Podemos usar el mismo enfoque para encontrar patrones en características de alto nivel, no solo en la imagen original. Así, la extracción de características de las CNN se basa en una jerarquía de características, que comienza con combinaciones de píxeles de bajo nivel y llega hasta combinaciones de partes de la imagen de nivel superior.

![Extracción jerárquica de características](../../../../../translated_images/es/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Imagen de [un artículo de Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), basado en [su investigación](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Ejercicios: Redes neuronales convolucionales

Sigamos explorando cómo funcionan las redes neuronales convolucionales y cómo podemos conseguir filtros entrenables, trabajando con los cuadernos correspondientes:

* [Redes neuronales convolucionales - PyTorch](ConvNetsPyTorch.ipynb)
* [Redes neuronales convolucionales - TensorFlow](ConvNetsTF.ipynb)

## Arquitectura piramidal

La mayoría de las CNN utilizadas para el procesamiento de imágenes siguen la llamada arquitectura piramidal. La primera capa convolucional aplicada a las imágenes originales suele tener un número relativamente bajo de filtros (8-16), que corresponden a distintas combinaciones de píxeles, como las líneas horizontales y las/verticales de los trazos. En el siguiente nivel, reducimos la dimensión espacial de la red y aumentamos el número de filtros, lo que corresponde a más combinaciones posibles de características simples. Con cada capa, a medida que nos acercamos al clasificador final, las dimensiones espaciales de la imagen disminuyen y aumenta el número de filtros.

Como ejemplo, veamos la arquitectura de VGG-16, una red que alcanzó una precisión del 92,7 % en la clasificación top-5 de ImageNet en 2014:

![Capas de ImageNet](../../../../../translated_images/es/vgg-16-arch1.d901a5583b3a51ba.webp)

![Pirámide de ImageNet](../../../../../translated_images/es/vgg-16-arch.64ff2137f50dd49f.webp)

> Imagen de [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Arquitecturas de CNN más conocidas

[Continúa estudiando las arquitecturas de CNN más conocidas](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->