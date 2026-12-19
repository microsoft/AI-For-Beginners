# Autoencoders

Al entrenar CNN, uno de los problemas es que necesitamos muchos datos etiquetados. En el caso de la clasificación de imágenes, necesitamos separar las imágenes en distintas clases, lo que requiere trabajo manual.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Sin embargo, podríamos querer usar datos sin procesar (sin etiquetar) para entrenar extractores de características de CNN, lo que se conoce como **aprendizaje autosupervisado**. En lugar de etiquetas, usaremos las imágenes de entrenamiento como entrada y salida de la red. La idea principal de un **autoencoder** es que tendremos una **red codificadora** que convierte la imagen de entrada en algún **espacio latente** (normalmente, solo un vector de menor tamaño), y luego la **red decodificadora**, cuyo objetivo sería reconstruir la imagen original.

> ✅ Un [autoencoder](https://wikipedia.org/wiki/Autoencoder) es «un tipo de red neuronal artificial que se utiliza para aprender codificaciones eficientes de datos sin etiquetar».

Como entrenamos un autoencoder para capturar tanta información de la imagen original como sea posible y lograr una reconstrucción precisa, la red intenta encontrar la mejor **representación** de las imágenes de entrada para capturar su significado.л.

![Diagrama de un autoencoder](../../../../../translated_images/es/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Imagen de [el blog de Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Situaciones en las que se usan autoencoders

Aunque reconstruir las imágenes originales no parece útil por sí solo, hay algunas situaciones en las que los autoencoders resultan especialmente útiles:

* **Reducir la dimensión de las imágenes para visualizarlas** o **entrenar representaciones de imágenes**. Por lo general, los autoencoders ofrecen mejores resultados que PCA, porque tienen en cuenta la naturaleza espacial de las imágenes y las características jerárquicas.
* **Eliminación de ruido**, es decir, eliminar el ruido de la imagen. Como el ruido contiene mucha información inútil, el autoencoder no puede representarla toda en un espacio latente relativamente pequeño y, por lo tanto, captura solo la parte importante de la imagen. Para entrenar modelos de eliminación de ruido, partimos de imágenes originales y usamos imágenes con ruido añadido artificialmente como entrada del autoencoder.
* **Superresolución**, aumentar la resolución de la imagen. Partimos de imágenes de alta resolución y usamos como entrada del autoencoder la imagen de menor resolución.
* **Modelos generativos**. Una vez entrenado el autoencoder, se puede usar la parte decodificadora para crear objetos nuevos a partir de vectores latentes aleatorios.

## Autoencoders variacionales (VAE)

Los autoencoders tradicionales reducen de alguna manera la dimensión de los datos de entrada y determinan las características importantes de las imágenes de entrada. Sin embargo, los vectores latentes a menudo no tienen mucho sentido. En otras palabras, si tomamos como ejemplo el conjunto de datos MNIST, no es fácil determinar qué dígitos corresponden a distintos vectores latentes, porque los vectores latentes cercanos no necesariamente corresponden a los mismos dígitos.

Por otro lado, para entrenar *generativos* modelos, es mejor comprender el espacio latente. Esta idea nos lleva al **autoencoder variacional** (VAE).

El VAE es un autoencoder que aprende a predecir la *distribución estadística* de los parámetros latentes, denominada **distribución latente**. Por ejemplo, quizá queramos que los vectores latentes tengan una distribución normal con cierta media z<sub>mean</sub> y desviación estándar z<sub>sigma</sub> (tanto la media como la desviación estándar son vectores de cierta dimensionalidad d). El codificador del VAE aprende a predecir esos parámetros y, luego, el decodificador toma un vector aleatorio de esta distribución para reconstruir el objeto.

En resumen:

 * A partir del vector de entrada, predecimos `z_mean` y `z_log_sigma` (en lugar de predecir la desviación estándar en sí, predecimos su logaritmo)
 * Tomamos una muestra de un vector `sample` de la distribución N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * El decodificador intenta decodificar la imagen original usando `sample` como vector de entrada

 <img src="../../../../../translated_images/es/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Imagen de [esta entrada de blog](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) de Isaak Dykeman

Los autoencoders variacionales usan una función de pérdida compleja que consta de dos partes:

* **Pérdida de reconstrucción** es la función de pérdida que indica cuán similar es una imagen reconstruida a la imagen objetivo (puede ser el error cuadrático medio, o MSE). Es la misma función de pérdida que se usa en los autoencoders normales.
* **Pérdida KL**, que garantiza que las distribuciones de las variables latentes se mantengan cerca de una distribución normal. Se basa en el concepto de la [divergencia de Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) : una métrica para estimar cuán similares son dos distribuciones estadísticas.

Una ventaja importante de los VAE es que nos permiten generar imágenes nuevas con relativa facilidad, porque sabemos de qué distribución obtener muestras de vectores latentes. Por ejemplo, si entrenamos un VAE con un vector latente 2D en MNIST, podemos variar los componentes del vector latente para obtener distintos dígitos:

<img alt="vaemnist" src="../../../../../translated_images/es/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Imagen de [Dmitry Soshnikov](http://soshnikov.com)

Observa cómo las imágenes se mezclan entre sí cuando empezamos a obtener vectores latentes de distintas partes del espacio de parámetros latentes. También podemos visualizar este espacio en 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/es/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Imagen de [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Ejercicios: autoencoders

Aprende más sobre los autoencoders en estos cuadernos correspondientes:

* [Autoencoders en TensorFlow](AutoencodersTF.ipynb)
* [Autoencoders en PyTorch](AutoEncodersPyTorch.ipynb)

La sección sobre VAE del cuaderno de TensorFlow usa API heredadas del modo gráfico y no es compatible con Keras 3. Para una implementación actual, utiliza el [ejemplo de VAE de Keras](https://keras.io/examples/generative/vae/).

## Propiedades de los autoencoders

* **Específicos de los datos** : solo funcionan bien con el tipo de imágenes con el que se han entrenado. Por ejemplo, si entrenamos una red de superresolución con flores, no funcionará bien con retratos. Esto se debe a que la red puede producir una imagen de mayor resolución al tomar detalles finos de las características aprendidas del conjunto de datos de entrenamiento.
* **Con pérdida** : la imagen reconstruida no es igual a la imagen original. La naturaleza de la pérdida está determinada por la *función de pérdida* usada durante el entrenamiento
* Funcionan con **datos sin etiquetar**

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Conclusión

En esta lección, aprendiste sobre los distintos tipos de autoencoders disponibles para los científicos de IA. Aprendiste a construirlos y a usarlos para reconstruir imágenes. También aprendiste sobre los VAE y cómo usarlos para generar imágenes nuevas.

## 🚀 Desafío

En esta lección, aprendiste a usar autoencoders con imágenes. Pero también se pueden usar con música! Consulta el proyecto Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) , que usa autoencoders para aprender a reconstruir música. Haz algunos [experimentos](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) con esta biblioteca para ver qué puedes crear.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Repaso y estudio autónomo

Como referencia, lee más sobre los autoencoders en estos recursos:

* [Creación de autoencoders en Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Entrada de blog en NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Explicación de los autoencoders variacionales](https://kvfrans.com/variational-autoencoders-explained/)
* [Autoencoders variacionales condicionales](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Tarea

Al final de [este cuaderno con TensorFlow](AutoencodersTF.ipynb), encontrarás una «tarea»: úsala como tu tarea.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->