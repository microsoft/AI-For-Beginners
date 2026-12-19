# Redes preentrenadas y aprendizaje por transferencia

Entrenar CNN puede llevar mucho tiempo y requiere una gran cantidad de datos. Sin embargo, gran parte de ese tiempo se dedica a aprender los mejores filtros de bajo nivel que una red puede usar para extraer patrones de las imágenes. Surge una pregunta natural: ¿podemos usar una red neuronal entrenada con un conjunto de datos y adaptarla para clasificar imágenes diferentes sin tener que realizar un proceso de entrenamiento completo?

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Este enfoque se llama **aprendizaje por transferencia**, porque transferimos conocimientos de un modelo de red neuronal a otro. En el aprendizaje por transferencia, normalmente comenzamos con un modelo preentrenado, que se ha entrenado con un conjunto de datos de imágenes grande, como **ImageNet**. Esos modelos ya pueden extraer eficazmente distintas características de imágenes genéricas y, en muchos casos, basta con crear un clasificador sobre las características extraídas para obtener buenos resultados.

> ✅ El aprendizaje por transferencia es un término que se encuentra en otros campos académicos, como la educación. Se refiere al proceso de tomar conocimientos de un ámbito y aplicarlos a otro.

## Modelos preentrenados como extractores de características

Las redes convolucionales de las que hablamos en la sección anterior contenían varias capas, cada una de las cuales debía extraer características de la imagen, empezando por combinaciones de píxeles de bajo nivel (como una línea/horizontal o vertical, o un trazo), hasta llegar a combinaciones de características de nivel superior, correspondientes a cosas como un ojo o una llama. Si entrenamos una CNN con un conjunto de datos suficientemente grande de imágenes genéricas y diversas, la red debería aprender a extraer esas características comunes.

Tanto Keras como PyTorch incluyen funciones para cargar fácilmente pesos de redes neuronales preentrenadas para algunas arquitecturas comunes, la mayoría de las cuales se entrenaron con imágenes de ImageNet. Las más utilizadas se describen en la página de [Arquitecturas de CNN](../07-ConvNets/CNN_Architectures.md) de la lección anterior. En particular, puedes considerar usar una de las siguientes:

* **VGG-16/VGG-19** son modelos relativamente sencillos que aun así ofrecen una buena precisión, por lo que son una buena primera opción para ver cómo funciona el aprendizaje por transferencia. Sin embargo, son grandes (los pesos de VGG-16 ocupan aproximadamente 500 MB), así que en proyectos reales a menudo se obtiene una mejor precisión para el tamaño del modelo con modelos más recientes, como ResNet.
* **ResNet** es una familia de modelos propuesta por Microsoft Research en 2015. Tiene más capas que VGG, pero normalmente ofrece mayor precisión y requiere menos parámetros.
* **MobileNet** es una familia de modelos de tamaño reducido, adecuada para dispositivos móviles. Úsalos si tienes pocos recursos y puedes sacrificar un poco de precisión.

Estas son algunas características que la red VGG-16 extrajo de la imagen de un gato:

![Características extraídas por VGG-16](../../../../../translated_images/es/features.6291f9c7ba3a0b95.webp)

## Conjunto de datos de gatos y perros

En este ejemplo, usaremos un conjunto de datos de [gatos y perros](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), muy parecido a un escenario real de clasificación de imágenes.

## ✍️ Ejercicio: aprendizaje por transferencia

Veamos el aprendizaje por transferencia en acción en los cuadernos correspondientes:

* [Aprendizaje por transferencia - PyTorch](TransferLearningPyTorch.ipynb)
* [Aprendizaje por transferencia - TensorFlow](TransferLearningTF.ipynb)

## Visualización del gato adversario

Una red neuronal preentrenada contiene distintos patrones en su *cerebro*, incluidas nociones de **gato ideal** (así como perro ideal, cebra ideal, etc.). Sería interesante de algún modo **visualizar esta imagen**. Sin embargo, no es sencillo, porque los patrones están distribuidos por todos los pesos de la red y también organizados en una estructura jerárquica.

Un enfoque que podemos adoptar es empezar con una imagen aleatoria y luego intentar usar la técnica de **optimización por descenso de gradiente** para ajustar esa imagen de tal manera que la red empiece a pensar que es un gato. 

![Bucle de optimización de imágenes](../../../../../translated_images/es/ideal-cat-loop.999fbb8ff306e044.webp)

Sin embargo, si hacemos esto, obtendremos algo muy parecido a ruido aleatorio. Esto se debe a que *hay muchas maneras de hacer que la red piense que la imagen de entrada es un gato*, incluidas algunas que no tienen sentido visual. Aunque esas imágenes contienen muchos patrones típicos de un gato, nada las obliga a distinguirse visualmente.

Para mejorar el resultado, podemos añadir otro término a la función de pérdida, llamado **pérdida de variación**. Es una métrica que indica cuán similares son los píxeles vecinos de la imagen. Minimizar la pérdida de variación suaviza la imagen y elimina el ruido, revelando así patrones visualmente más atractivos. Aquí tienes un ejemplo de imágenes «ideales» clasificadas como gato y cebra con una probabilidad alta:

![Gato ideal](../../../../../translated_images/es/ideal-cat.203dd4597643d6b0.webp) | ![Cebra ideal](../../../../../translated_images/es/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Gato ideal* | *Cebra ideal*

Se puede usar un enfoque similar para realizar los llamados **ataques adversarios** a una red neuronal. Supongamos que queremos engañar a una red neuronal y hacer que un perro parezca un gato. Si tomamos la imagen de un perro que la red reconoce como tal, podemos modificarla un poco mediante la optimización por descenso de gradiente hasta que la red empiece a clasificarla como un gato:

![Imagen de un perro](../../../../../translated_images/es/original-dog.8f68a67d2fe0911f.webp) | ![Imagen de un perro clasificado como gato](../../../../../translated_images/es/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Imagen original de un perro* | *Imagen de un perro clasificado como gato*

Consulta el código para reproducir los resultados anteriores en el siguiente cuaderno:

* [Gato ideal y adversario - TensorFlow](AdversarialCat_TF.ipynb)
## Conclusión

Con el aprendizaje por transferencia, puedes crear rápidamente un clasificador para una tarea personalizada de clasificación de objetos y lograr una alta precisión. Puedes ver que las tareas más complejas que estamos resolviendo ahora requieren más potencia de cálculo y no se pueden resolver fácilmente en la CPU. En la siguiente unidad, intentaremos usar una implementación más ligera para entrenar el mismo modelo con menos recursos computacionales, lo que dará como resultado una precisión solo un poco menor.

## 🚀 Reto

En los cuadernos que acompañan a esta lección, al final hay notas sobre cómo el aprendizaje por transferencia funciona mejor con datos de entrenamiento algo similares (quizás un nuevo tipo de animal). Experimenta con tipos de imágenes completamente nuevos para ver qué tan bien o mal funcionan tus modelos de aprendizaje por transferencia.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Repaso y estudio autónomo

Lee [TrainingTricks.md](TrainingTricks.md) para profundizar tus conocimientos sobre otras formas de entrenar tus modelos.

## [Tarea](lab/README.md)

En este laboratorio, usaremos el conjunto de datos real de mascotas [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) con 37 razas de gatos y perros, y crearemos un clasificador mediante aprendizaje por transferencia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->