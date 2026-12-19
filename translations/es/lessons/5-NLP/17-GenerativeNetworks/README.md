# Redes generativas

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Redes neuronales recurrentes (RNN) y sus variantes de celdas con compuertas, como las celdas de memoria a corto y largo plazo (LSTM) y las unidades recurrentes con compuertas (GRU) proporcionaron un mecanismo para modelar el lenguaje, ya que pueden aprender el orden de las palabras y predecir la siguiente palabra de una secuencia. Esto nos permite usar las RNN para **tareas generativas**, como la generación de texto común, la traducción automática e incluso la descripción de imágenes.

> ✅ Piensa en todas las ocasiones en que te has beneficiado de tareas generativas, como la autocompletación de texto mientras escribes. Investiga tus aplicaciones favoritas para averiguar si utilizan RNN.

En la arquitectura de RNN que analizamos en la unidad anterior, cada unidad RNN producía como salida el siguiente estado oculto. Sin embargo, también podemos añadir otra salida a cada unidad recurrente, lo que nos permitiría producir una **secuencia** (que tenga la misma longitud que la secuencia original). Además, podemos usar unidades RNN que no acepten una entrada en cada paso y que simplemente tomen un vector de estado inicial para luego producir una secuencia de salidas.

Esto permite crear diferentes arquitecturas neuronales, que se muestran en la imagen siguiente:

![Imagen que muestra patrones comunes de redes neuronales recurrentes.](../../../../../translated_images/es/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Imagen de la entrada de blog [Eficacia extraordinaria de las redes neuronales recurrentes](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) de [Andrej Karpaty](http://karpathy.github.io/)

* **Uno a uno** es una red neuronal tradicional con una entrada y una salida
* **Uno a muchos** es una arquitectura generativa que acepta un valor de entrada y genera una secuencia de valores de salida. Por ejemplo, si queremos entrenar una red de **descripción de imágenes** que produzca una descripción textual de una imagen, podemos usar una imagen como entrada, pasarla por una CNN para obtener su estado oculto y, después, hacer que una cadena recurrente genere el pie de foto palabra por palabra
* **Muchos a uno** corresponde a las arquitecturas RNN que describimos en la unidad anterior, como la clasificación de texto
* **Muchos a muchos**, o **secuencia a secuencia** corresponde a tareas como la **traducción automática**, en las que primero una RNN recopila toda la información de la secuencia de entrada en el estado oculto, y luego otra cadena de RNN despliega ese estado en la secuencia de salida.

En esta unidad, nos centraremos en modelos generativos sencillos que nos ayuden a generar texto. Para simplificar, usaremos una tokenización a nivel de carácter.

Entrenaremos esta RNN para generar texto paso a paso. En cada paso, tomaremos una secuencia de caracteres de longitud `nchars`, y pediremos a la red que genere el siguiente carácter de salida para cada carácter de entrada:

![Imagen que muestra un ejemplo de generación con una RNN de la palabra «HELLO».](../../../../../translated_images/es/rnn-generate.56c54afb52f9781d.webp)

Al generar texto (durante la inferencia), empezamos con un **texto inicial**, que se pasa por las celdas RNN para generar su estado intermedio; luego, la generación comienza a partir de ese estado. Generamos un carácter a la vez y pasamos el estado y el carácter generado a otra celda RNN para generar el siguiente, hasta obtener suficientes caracteres.

<img src="../../../../../translated_images/es/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Imagen del autor

## ✍️ Ejercicios: Redes generativas

Continúa aprendiendo con los siguientes cuadernos:

* [Redes generativas con PyTorch](GenerativePyTorch.ipynb)
* [Redes generativas con TensorFlow](GenerativeTF.ipynb)

## Generación de texto flexible y temperatura

La salida de cada celda RNN es una distribución de probabilidad de caracteres. Si siempre elegimos como siguiente carácter del texto generado el que tiene la probabilidad más alta, a menudo el texto puede quedar «atascado» repitiendo una y otra vez las mismas secuencias de caracteres, como en este ejemplo:

```
today of the second the company and a second the company ...
```

Sin embargo, si observamos la distribución de probabilidad del siguiente carácter, puede que la diferencia entre las probabilidades más altas no sea grande; por ejemplo, un carácter podría tener una probabilidad de 0,2 y otro de 0,19, etc. Por ejemplo, al buscar el siguiente carácter de la secuencia '*play*', el siguiente carácter podría ser tanto un espacio como la letra **e** (como en la palabra *player*).

Esto nos lleva a concluir que no siempre es «justo» elegir el carácter con mayor probabilidad, porque elegir el segundo con mayor probabilidad aún podría dar lugar a un texto coherente. Es más sensato **muestrear** caracteres de la distribución de probabilidad proporcionada por la salida de la red. También podemos usar un parámetro, la **temperatura**, que aplanará la distribución de probabilidad si queremos añadir más aleatoriedad, o la hará más pronunciada si queremos ceñirnos más a los caracteres con mayor probabilidad.

Explora cómo se implementa esta generación flexible de texto en los cuadernos enlazados arriba.

## Conclusión

Aunque la generación de texto puede ser útil por sí misma, sus principales ventajas provienen de la capacidad de generar texto con RNN a partir de algún vector de características inicial. Por ejemplo, la generación de texto se utiliza como parte de la traducción automática (secuencia a secuencia; en este caso, el vector de estado del *codificador* se usa para generar o *decodificar* el mensaje traducido), o para generar una descripción textual de una imagen (en cuyo caso el vector de características provendría del extractor CNN).

## 🚀 Reto

Sigue algunas lecciones de Microsoft Learn sobre este tema

* Generación de texto con [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Repaso y estudio autónomo

Aquí tienes algunos artículos para ampliar tus conocimientos

* Diferentes enfoques para la generación de texto con cadenas de Markov, LSTM y GPT-2: [entrada de blog](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Ejemplo de generación de texto en la [documentación de Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Tarea](lab/README.md)

Hemos visto cómo generar texto carácter por carácter. En el laboratorio, explorarás la generación de texto a nivel de palabra.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->