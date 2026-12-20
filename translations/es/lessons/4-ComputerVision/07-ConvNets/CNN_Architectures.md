# Arquitecturas de CNN conocidas

### VGG-16

VGG-16 es una red que alcanzó una precisión del 92,7 % en la clasificación top-5 de ImageNet en 2014. Tiene la siguiente estructura de capas:

![Capas de ImageNet](../../../../../translated_images/es/vgg-16-arch1.d901a5583b3a51ba.webp)

Como puedes ver, VGG sigue una arquitectura piramidal tradicional, que consiste en una secuencia de capas de convolución y agrupamiento.

![Pirámide de ImageNet](../../../../../translated_images/es/vgg-16-arch.64ff2137f50dd49f.webp)

> Imagen de [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet es una familia de modelos propuesta por Microsoft Research en 2015. La idea principal de ResNet es utilizar **bloques residuales**:

<img src="../../../../../translated_images/es/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Imagen de [este artículo](https://arxiv.org/pdf/1512.03385.pdf)

La razón para utilizar una conexión de paso de identidad es hacer que nuestra capa prediga **la diferencia** entre el resultado de una capa anterior y la salida del bloque residual; de ahí el nombre *residual*. Esos bloques son mucho más fáciles de entrenar y se pueden construir redes muy profundas apilando muchos de ellos (las variantes más comunes son ResNet-50, ResNet-101 y ResNet-152, donde el número indica la cantidad de capas).

También puedes pensar que esta red es capaz de ajustar su complejidad al conjunto de datos. Al principio, cuando empiezas a entrenar la red, los valores de los pesos son pequeños y la mayor parte de la señal pasa por las capas de identidad de paso directo. A medida que avanza el entrenamiento y los pesos aumentan, crece la importancia de los parámetros de la red, que se ajusta para adaptarse a la capacidad expresiva necesaria para clasificar correctamente las imágenes de entrenamiento.

### Google Inception

La arquitectura Google Inception lleva esta idea un paso más allá y construye cada capa de la red como una combinación de varias rutas diferentes:

<img src="../../../../../translated_images/es/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Imagen de [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Aquí debemos destacar la función de las convoluciones de 1x1, porque al principio no parecen tener sentido. ¿Por qué querríamos recorrer la imagen con un filtro de 1x1? Sin embargo, hay que recordar que los filtros de convolución también operan sobre varios canales de profundidad (originalmente, los colores RGB; en las capas posteriores, canales para distintos filtros), y la convolución de 1x1 se utiliza para mezclar esos canales de entrada mediante distintos pesos entrenables. También puede considerarse como una reducción de resolución (agrupamiento) a lo largo de la dimensión de los canales.

Aquí tienes [una buena publicación de blog](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) sobre el tema, y [el artículo original](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet es una familia de modelos de tamaño reducido, adecuada para dispositivos móviles. Úsalos si tienes recursos limitados y puedes sacrificar un poco de precisión. La idea principal que hay detrás de ellos se conoce como **convolución separable en profundidad**, que permite representar los filtros de convolución como una composición de convoluciones espaciales y una convolución de 1x1 sobre los canales de profundidad. Esto reduce significativamente la cantidad de parámetros, lo que disminuye el tamaño de la red y también facilita su entrenamiento con menos datos.

Aquí tienes [una buena publicación de blog sobre MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Conclusión

En esta unidad, has aprendido el concepto principal detrás de las redes neuronales de visión artificial: las redes convolucionales. Las arquitecturas utilizadas en aplicaciones reales para la clasificación de imágenes, la detección de objetos e incluso la generación de imágenes se basan todas en CNN, pero con más capas y algunos trucos adicionales de entrenamiento.

## 🚀 Desafío

En los cuadernos adjuntos hay notas al final sobre cómo obtener una mayor precisión. Haz algunos experimentos para ver si puedes lograr una precisión más alta.

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Repaso y estudio autodidacta

Aunque las CNN se utilizan con mayor frecuencia en tareas de visión artificial, suelen ser buenas para extraer patrones de tamaño fijo. Por ejemplo, si trabajamos con sonidos, también podemos utilizar CNN para buscar patrones específicos en una señal de audio; en ese caso, los filtros serían unidimensionales (y esta CNN se llamaría CNN 1D). Además, a veces se utilizan CNN 3D para extraer características en un espacio multidimensional, como ciertos eventos que ocurren en un video: una CNN puede captar determinados patrones de cambio de características a lo largo del tiempo. Repasa y estudia por tu cuenta otras tareas que se pueden realizar con CNN.

## [Tarea](lab/README.md)

En este laboratorio, tendrás que clasificar distintas razas de perros y gatos. Estas imágenes son más complejas que las del conjunto de datos MNIST y tienen dimensiones mayores; además, hay más de 10 clases.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->