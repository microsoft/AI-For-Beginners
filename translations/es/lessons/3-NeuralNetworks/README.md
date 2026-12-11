# Introducción a las redes neuronales

![Resumen del contenido sobre redes neuronales introductorias en un dibujo](../../../../translated_images/es/ai-neuralnetworks.1c687ae40bc86e83.webp)

Como comentamos en la introducción, una de las formas de lograr inteligencia es entrenar un **modelo informático** o un **cerebro artificial**. Desde mediados del siglo XX, los investigadores probaron distintos modelos matemáticos, hasta que en los últimos años este enfoque demostró tener un enorme éxito. Estos modelos matemáticos del cerebro se llaman **redes neuronales**.

> A veces, las redes neuronales se llaman *redes neuronales artificiales*, ANN, para indicar que hablamos de modelos y no de redes reales de neuronas.

## Aprendizaje automático

Las redes neuronales forman parte de una disciplina más amplia llamada **aprendizaje automático**, cuyo objetivo es usar datos para entrenar modelos informáticos capaces de resolver problemas. El aprendizaje automático constituye una gran parte de la inteligencia artificial; sin embargo, en este plan de estudios no abordamos el aprendizaje automático clásico.

> Visita nuestro plan de estudios independiente sobre **[Aprendizaje automático para principiantes](http://github.com/microsoft/ml-for-beginners)** para obtener más información sobre el aprendizaje automático clásico.

En el aprendizaje automático, suponemos que tenemos un conjunto de datos de ejemplos **X**, y los valores de salida correspondientes **Y**. Los ejemplos suelen ser vectores N-dimensionales que constan de **características**, y las salidas se llaman **etiquetas**.

Consideraremos los dos problemas más comunes del aprendizaje automático:

* **Clasificación**, en la que debemos clasificar un objeto de entrada en dos o más clases.
* **Regresión**, en la que debemos predecir un valor numérico para cada una de las muestras de entrada.

> Al representar las entradas y salidas como tensores, el conjunto de datos de entrada es una matriz de tamaño M&times;N, donde M es el número de muestras y N es el número de características. Las etiquetas de salida Y forman un vector de tamaño M.

En este plan de estudios, nos centraremos únicamente en los modelos de redes neuronales.

## Un modelo de neurona

Por biología, sabemos que nuestro cerebro está formado por células nerviosas (neuronas), cada una de las cuales tiene varias «entradas» (dendritas) y una única «salida» (axón). Tanto las dendritas como los axones pueden conducir señales eléctricas, y las conexiones entre ellos —conocidas como sinapsis— pueden presentar distintos grados de conductividad, regulados por neurotransmisores.

![Modelo de una neurona](../../../../translated_images/es/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modelo de una neurona](../../../../translated_images/es/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neurona real *([Imagen](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) de Wikipedia)* | Neurona artificial *(Imagen del autor)*

Así, el modelo matemático más sencillo de una neurona contiene varias entradas X<sub>1</sub>, ..., X<sub>N</sub> y una salida Y, además de una serie de pesos W<sub>1</sub>, ..., W<sub>N</sub>. La salida se calcula así:

<img src="../../../../translated_images/es/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

donde f es alguna función de **activación no lineal**.

> Los primeros modelos de neuronas se describieron en el artículo clásico [Un cálculo lógico de las ideas inherentes a la actividad nerviosa](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) de Warren McCullock y Walter Pitts, publicado en 1943. Donald Hebb propuso en su libro «[La organización de la conducta: una teoría neuropsicológica](https://books.google.com/books?id=VNetYrB8EBoC)» una forma de entrenar esas redes.

## En esta sección

En esta sección aprenderemos sobre:
* [Perceptrón](03-Perceptron/README.md), uno de los primeros modelos de redes neuronales para la clasificación en dos clases
* [Redes multicapa](04-OwnFramework/README.md) con un cuaderno asociado [cómo construir nuestro propio marco de trabajo](04-OwnFramework/OwnFramework.ipynb)
* [Marcos de trabajo para redes neuronales](05-Frameworks/README.md), con estos cuadernos: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) y [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Sobreajuste](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->