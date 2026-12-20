# Frameworks de redes neuronales

Como ya hemos aprendido, para poder entrenar redes neuronales de manera eficiente debemos hacer dos cosas:

* Operar con tensores; por ejemplo, multiplicar, sumar y calcular algunas funciones como sigmoid o softmax
* Calcular los gradientes de todas las expresiones para realizar la optimización mediante descenso del gradiente

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Aunque la `numpy` biblioteca puede hacer la primera parte, necesitamos algún mecanismo para calcular gradientes. En [nuestro framework](../04-OwnFramework/OwnFramework.ipynb) que desarrollamos en la sección anterior, teníamos que programar manualmente todas las funciones derivadas dentro del `backward` método, que realiza la propagación hacia atrás. Lo ideal sería que un framework nos permitiera calcular los gradientes de *cualquier expresión* que podamos definir.

Otro aspecto importante es poder realizar cálculos en una GPU o en otras unidades de cálculo especializadas, como una [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). El entrenamiento de redes neuronales profundas requiere *muchos* cálculos, y es muy importante poder paralelizarlos en GPU.

> ✅ **paralelizar** un cálculo significa ejecutar partes independientes al mismo tiempo; por ejemplo, en muchas unidades de procesamiento dentro de una GPU o en varios dispositivos.

Dos frameworks de redes neuronales muy utilizados son [TensorFlow](https://www.tensorflow.org/) y [PyTorch](https://pytorch.org/). Ambos ofrecen operaciones con tensores y diferenciación automática. [Keras](https://keras.io/keras_3/) ofrece API de nivel superior para crear y entrenar modelos; Keras 3 puede usar TensorFlow, PyTorch o JAX como backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) ofrece herramientas de entrenamiento de nivel superior para PyTorch.

API de bajo nivel | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API de alto nivel| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 también puede ejecutarse con PyTorch o JAX, por lo que esta tabla muestra la combinación habitual, no la única posible.

**Las API de bajo nivel** de ambos frameworks permiten crear los llamados **grafos computacionales**. Este grafo define cómo calcular el resultado (normalmente, la función de pérdida) a partir de unos parámetros de entrada y puede enviarse a una GPU para su cálculo, si está disponible. Hay funciones para diferenciar este grafo computacional y calcular gradientes, que luego pueden usarse para optimizar los parámetros del modelo.

**Las API de alto nivel** facilitan la creación y el entrenamiento de redes neuronales. Un modelo sencillo puede consistir en una secuencia de capas, mientras que los modelos más complejos pueden tener ramificaciones o capas compartidas. Keras ofrece un `fit` método; otras bibliotecas pueden organizar sus interfaces de entrenamiento de otra manera.

La API de alto nivel permite construir redes neuronales típicas muy rápidamente, sin preocuparse por muchos detalles. Al mismo tiempo, la API de bajo nivel ofrece mucho más control sobre el proceso de entrenamiento y, por eso, se usa mucho en investigación, cuando se trabaja con arquitecturas nuevas de redes neuronales.

También es importante entender que se pueden usar ambas API en conjunto. Por ejemplo, puedes desarrollar la arquitectura de tu propia capa de red con la API de bajo nivel y luego usarla dentro de una red más amplia, creada y entrenada con la API de alto nivel. O puedes definir una red con la API de alto nivel como una secuencia de capas y luego usar tu propio ciclo de entrenamiento de bajo nivel para optimizarla. Ambas API usan los mismos conceptos básicos subyacentes y están diseñadas para funcionar bien juntas.

## Aprendizaje

En este curso, ofrecemos la mayor parte del contenido tanto para PyTorch como para TensorFlow. Puedes elegir tu framework preferido y consultar solo los cuadernos correspondientes. Si no sabes qué framework elegir, lee algunas discusiones en internet sobre **PyTorch frente a TensorFlow**. También puedes probar ambos frameworks para comprenderlos mejor.

Siempre que sea posible, usaremos API de alto nivel para simplificar. Sin embargo, creemos que es importante entender desde cero cómo funcionan las redes neuronales, así que al principio empezaremos trabajando con API de bajo nivel y tensores. No obstante, si quieres empezar rápidamente y no quieres dedicar mucho tiempo a aprender estos detalles, puedes omitirlos e ir directamente a los cuadernos sobre API de alto nivel.

## ✍️ Ejercicios: frameworks

Continúa aprendiendo con los siguientes cuadernos:

API de bajo nivel | [Cuaderno de TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API de alto nivel| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Después de dominar los frameworks, repasemos el concepto de sobreajuste.

# Sobreajuste

El sobreajuste es un concepto sumamente importante en el aprendizaje automático, y es muy importante comprenderlo bien!

Considera el siguiente problema de aproximar 5 puntos (representados por `x` en los gráficos de abajo):

![lineal](../../../../../translated_images/es/overfit1.f24b71c6f652e59e.webp) | ![sobreajustado](../../../../../translated_images/es/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Modelo lineal, 2 parámetros** | **Modelo no lineal, 7 parámetros**
Error de entrenamiento = 5,3 | Error de entrenamiento = 0
Error de validación = 5,1 | Error de validación = 20

* A la izquierda vemos una buena aproximación con una línea recta. Como el número de parámetros es adecuado, el modelo capta correctamente la idea detrás de la distribución de los puntos.
* A la derecha, el modelo es demasiado potente. Como solo tenemos 5 puntos y el modelo tiene 7 parámetros, puede ajustarse de tal manera que pase por todos los puntos, haciendo que el error de entrenamiento sea 0. Sin embargo, esto impide que el modelo entienda el patrón correcto que hay detrás de los datos, por lo que el error de validación es muy alto.

Es muy importante encontrar un equilibrio adecuado entre la complejidad del modelo (número de parámetros) y el número de muestras de entrenamiento.

## Por qué se produce el sobreajuste

  * Datos de entrenamiento insuficientes
  * Modelo demasiado potente
  * Demasiado ruido en los datos de entrada

## Cómo detectar el sobreajuste

Como puedes ver en el gráfico anterior, el sobreajuste puede detectarse cuando el error de entrenamiento es muy bajo y el error de validación es alto. Normalmente, durante el entrenamiento veremos que los errores de entrenamiento y validación empiezan a disminuir, y luego, en cierto momento, el error de validación puede dejar de disminuir y empezar a aumentar. Esto será una señal de sobreajuste e indicará que probablemente deberíamos detener el entrenamiento en ese momento (o, al menos, guardar una instantánea del modelo).

![sobreajuste](../../../../../translated_images/es/Overfitting.408ad91cd90b4371.webp)

## Cómo prevenir el sobreajuste

Si observas que se produce sobreajuste, puedes hacer una de las siguientes cosas:

 * Aumentar la cantidad de datos de entrenamiento
 * Reducir la complejidad del modelo
 * Usar alguna [técnica de regularización](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), como [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), que veremos más adelante.

## Sobreajuste e intercambio entre sesgo y varianza

En realidad, el sobreajuste es un caso de un problema estadístico más general llamado [intercambio entre sesgo y varianza](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Si consideramos las posibles fuentes de error de nuestro modelo, podemos distinguir dos tipos de errores:

* **Los errores de sesgo** se deben a que nuestro algoritmo no puede captar correctamente la relación entre los datos de entrenamiento. Esto puede ocurrir porque nuestro modelo no es lo bastante potente (**subajuste**).
* **Los errores de varianza**, se deben a que el modelo aproxima el ruido de los datos de entrada en lugar de una relación significativa (**sobreajuste**).

En términos de sesgo y varianza, un modelo con alta varianza se ajusta al ruido de los datos de entrenamiento, por lo que el error de entrenamiento puede seguir disminuyendo mientras el error de validación empieza a aumentar. **Detención temprana** significa terminar el entrenamiento cuando el error de validación deja de mejorar. La regularización es otra forma de reducir el sobreajuste. Ninguna de las dos garantiza que el modelo generalice bien.

## Conclusión

En esta lección, aprendiste las diferencias entre las distintas API de los dos frameworks de IA más populares, TensorFlow y PyTorch. Además, aprendiste sobre un tema muy importante: el sobreajuste.

## 🚀 Desafío

En los cuadernos adjuntos encontrarás «tareas» al final; completa los cuadernos y realiza las tareas.

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Repaso y estudio autónomo

Investiga los siguientes temas:

- TensorFlow
- PyTorch
- Sobreajuste

Plantéate las siguientes preguntas:

- ¿Cuál es la diferencia entre TensorFlow y PyTorch?
- ¿Cuál es la diferencia entre sobreajuste y subajuste?

## [Tarea](lab/README.md)

En este laboratorio, debes resolver dos problemas de clasificación con redes totalmente conectadas de una y varias capas, usando PyTorch o TensorFlow.

* [Instrucciones](lab/README.md)
* [Cuaderno](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->