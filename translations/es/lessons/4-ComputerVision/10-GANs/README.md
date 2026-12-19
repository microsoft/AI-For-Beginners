# Redes generativas antagónicas

En la sección anterior, aprendimos sobre **los modelos generativos**: modelos que pueden generar imágenes nuevas similares a las del conjunto de datos de entrenamiento. VAE fue un buen ejemplo de modelo generativo.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Sin embargo, si intentamos generar algo realmente significativo, como una pintura con una resolución razonable, usando VAE, veremos que el entrenamiento no converge bien. Para este caso de uso, debemos aprender sobre otra arquitectura diseñada específicamente para modelos generativos: **las redes generativas antagónicas**, o GAN.

La idea principal de una GAN es tener dos redes neuronales que se entrenan una contra la otra:

<img src="../../../../../translated_images/es/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Imagen de [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Un poco de vocabulario:
> * **Generador** es una red que toma un vector aleatorio y produce una imagen como resultado
> * **Discriminador** es una red que toma una imagen y debe determinar si es una imagen real (del conjunto de datos de entrenamiento)o si la generó un generador. Es esencialmente un clasificador de imágenes.

### Discriminador

La arquitectura del discriminador no difiere de la de una red ordinaria de clasificación de imágenes. En el caso más sencillo, puede ser un clasificador totalmente conectado, pero lo más probable es que sea una [red convolucional](../07-ConvNets/README.md).

> ✅ Una GAN basada en redes convolucionales se denomina [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Un discriminador CNN consta de las siguientes capas: varias convoluciones y capas de agrupación (con un tamaño espacial decreciente) y una o más capas totalmente conectadas para obtener un «vector de características» y un clasificador binario final.

> ✅ La «agrupación» en este contexto es una técnica que reduce el tamaño de la imagen. «Las capas de agrupación reducen las dimensiones de los datos al combinar las salidas de grupos de neuronas de una capa en una sola neurona de la siguiente capa». - [fuente](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generador

Un generador es un poco más complejo. Puedes considerarlo como un discriminador invertido. A partir de un vector latente (en lugar de un vector de características), tiene una capa totalmente conectada para convertirlo al tamaño requerido/y a la forma, seguida de desconvuluciones y ampliación de escala. Esto es similar a la parte del *decodificador* del [autocodificador](../09-Autoencoders/README.md).

> ✅ Como la capa convolucional se implementa como un filtro lineal que recorre la imagen, la deconvolución es esencialmente similar a la convolución y puede implementarse usando la misma lógica de capas.

<img src="../../../../../translated_images/es/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Imagen de [Dmitry Soshnikov](http://soshnikov.com)

### Entrenamiento de la GAN

Las GAN se denominan **antagónicas** porque existe una competencia constante entre el generador y el discriminador. Durante esta competencia, tanto el generador como el discriminador mejoran, por lo que la red aprende a producir imágenes cada vez mejores.

El entrenamiento se realiza en dos etapas:

* **Entrenar el discriminador**. Esta tarea es bastante sencilla: generamos un lote de imágenes con el generador, las etiquetamos con 0, que representa una imagen falsa, y tomamos un lote de imágenes del conjunto de datos de entrada (con la etiqueta 1, imagen real). Obtenemos una *pérdida del discriminador*, y realizamos la retropropagación.
* **Entrenar el generador**. Esto es un poco más complicado, porque no conocemos directamente la salida esperada del generador. Tomamos toda la red GAN, que consta de un generador seguido de un discriminador, la alimentamos con algunos vectores aleatorios y esperamos que el resultado sea 1 (correspondiente a imágenes reales). Luego congelamos los parámetros del discriminador (ya que no queremos entrenarlo en esta etapa)y realizamos la retropropagación.

Durante este proceso, las pérdidas tanto del generador como del discriminador no disminuyen significativamente. En una situación ideal, deberían oscilar, lo que correspondería a una mejora en el rendimiento de ambas redes.

## ✍️ Ejercicios: GAN

* [Cuaderno de GAN en TensorFlow/Keras](GANTF.ipynb)
* [Cuaderno de GAN en PyTorch](GANPyTorch.ipynb)

### Problemas del entrenamiento de GAN

Se sabe que las GAN son especialmente difíciles de entrenar. Estos son algunos problemas:

* **Colapso de modos**. El generador produce una variedad limitada de imágenes que pueden engañar al discriminador, en lugar de captar la diversidad de los datos de entrenamiento.
* **Sensibilidad a los hiperparámetros**. A menudo, se observa que una GAN no converge en absoluto y que, de repente, una disminución de la tasa de aprendizaje conduce a la convergencia.
* Mantener un **equilibrio** entre el generador y el discriminador. En muchos casos, la pérdida del discriminador puede llegar a cero con bastante rapidez, lo que impide que el generador siga entrenándose. Para solucionarlo, podemos intentar establecer distintas tasas de aprendizaje para el generador y el discriminador, o saltarnos el entrenamiento del discriminador si su pérdida ya es demasiado baja.
* Entrenamiento en **alta resolución**. Al igual que con los autocodificadores, este problema se produce porque reconstruir demasiadas capas de una red convolucional genera artefactos. Este problema suele resolverse con el llamado **crecimiento progresivo**, en el que primero se entrenan algunas capas con imágenes de baja resolución y luego se «desbloquean» o añaden capas. Otra solución sería agregar conexiones adicionales entre capas y entrenar varias resoluciones a la vez. Consulta este [artículo sobre Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) para obtener más detalles.

## Transferencia de estilo

Las GAN son una excelente forma de generar imágenes artísticas. Otra técnica interesante es la llamada **transferencia de estilo**, que toma una **imagen de contenido**, y la vuelve a dibujar con un estilo diferente, aplicando filtros de una **imagen de estilo**. 

Funciona de la siguiente manera:
* Empezamos con una imagen de ruido aleatorio (o con una imagen de contenido, pero para entenderlo es más fácil empezar con ruido aleatorio)
* Nuestro objetivo es crear una imagen que se parezca tanto a la imagen de contenido como a la imagen de estilo. Esto se determina mediante dos funciones de pérdida:
   - **Pérdida de contenido** se calcula a partir de las características extraídas por la CNN en ciertas capas de la imagen actual y de la imagen de contenido
   - **Pérdida de estilo** se calcula entre la imagen actual y la imagen de estilo de una forma ingeniosa mediante matrices de Gram (en el [cuaderno de ejemplo](StyleTransfer.ipynb))
* Para suavizar la imagen y eliminar el ruido, también introducimos la **pérdida de variación**, que calcula la distancia promedio entre píxeles vecinos
* El ciclo principal de optimización ajusta la imagen actual mediante descenso del gradiente (o algún otro algoritmo de optimización) para minimizar la pérdida total, que es una suma ponderada de las tres pérdidas. 

## ✍️ Ejemplo: [Transferencia de estilo](StyleTransfer.ipynb)

## Una alternativa moderna: modelos de imágenes alojados

Hoy en día, muchos generadores y editores de imágenes se basan en modelos de difusión en lugar de GAN. Un modelo de difusión parte de ruido aleatorio y lo elimina paso a paso, guiado por una indicación de texto. Si quieres probar un modelo alojado de este tipo, el laboratorio opcional de [modelos de imágenes MAI](../X1-MAIVision/README.md) muestra cómo generar y editar imágenes. Requiere una cuenta de Azure, tiene un costo por imagen y se probó en directo con un modelo el 2026-12-11. No sustituye esta lección: aquí aprenderás cómo se entrenan entre sí un generador y un discriminador.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Conclusión

En esta lección, aprendiste sobre las GAN y cómo entrenarlas. También aprendiste sobre los desafíos específicos que puede presentar este tipo de red neuronal y algunas estrategias para superarlos.

## 🚀 Desafío

Prueba el [cuaderno de transferencia de estilo](StyleTransfer.ipynb) usando tus propias imágenes.

## Repaso y estudio autónomo

Como referencia, lee más sobre las GAN en estos recursos:

* Marco Pasini, [10 lecciones que aprendí tras un año entrenando GAN](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), una arquitectura GAN *de facto* que vale la pena considerar
* [Creación de arte generativo usando GAN en Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Tarea

Vuelve a uno de los dos cuadernos asociados con esta lección y vuelve a entrenar la GAN con tus propias imágenes. ¿Qué puedes crear?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->