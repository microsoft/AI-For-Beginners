# Introducción a las redes neuronales. Perceptrón multicapa

En la sección anterior, aprendiste sobre el modelo de red neuronal más sencillo: el perceptrón de una capa, un modelo lineal de clasificación de dos clases.

En esta sección ampliaremos este modelo hasta convertirlo en un marco más flexible que nos permitirá:

* realizar **clasificación multiclase** además de clasificación de dos clases
* resolver **problemas de regresión** además de clasificación
* separar clases que no son linealmente separables

También desarrollaremos nuestro propio marco modular en Python, que nos permitirá construir distintas arquitecturas de redes neuronales.

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalización del aprendizaje automático

Empecemos por formalizar el problema del aprendizaje automático. Supongamos que tenemos un conjunto de datos de entrenamiento **X** con etiquetas **Y**, y necesitamos construir un modelo *f* que realice las predicciones más precisas. La calidad de las predicciones se mide mediante la **función de pérdida** &lagran;. A menudo se utilizan las siguientes funciones de pérdida:

* Para un problema de regresión, cuando necesitamos predecir un número, podemos usar el **error absoluto** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, o **error cuadrático** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Para la clasificación, podemos medir la **pérdida 0-1**, fracción de predicciones incorrectas. En la clasificación ordinaria de etiqueta única, equivale a 1 menos la exactitud. Para entrenar mediante descenso del gradiente, suele usarse en su lugar una función de pérdida diferenciable, como la **pérdida logística** .

Para el perceptrón de una capa, la función *f* se definió como una función lineal *f(x)=wx+b* (donde *w* es la matriz de pesos, *x* es el vector de características de entrada y *b* es el vector de sesgos). En distintas arquitecturas de redes neuronales, esta función puede adoptar una forma más compleja.

> En el caso de la clasificación, a menudo es conveniente que la salida de la red sean las probabilidades de las clases correspondientes. Para convertir números arbitrarios en probabilidades (por ejemplo, para normalizar la salida), solemos usar la función **softmax** función &sigma;, y la función *f* se convierte en *f(x)=&sigma;(wx+b)*

En la definición de *f* anterior, *w* y *b* se llaman **parámetros** &theta;=⟨*w,b*⟩. Dado el conjunto de datos ⟨**X**,**Y**⟩, podemos calcular el error total en todo el conjunto de datos como una función de los parámetros &theta;.

> ✅ **El objetivo del entrenamiento de redes neuronales es minimizar el error variando los parámetros &theta;**

## Optimización mediante descenso del gradiente

Existe un método muy conocido de optimización de funciones llamado **descenso del gradiente**. La idea es que podemos calcular una derivada (llamada, en el caso multidimensional, **gradiente**) de la función de pérdida con respecto a los parámetros y variarlos de tal manera que el error disminuya. Esto se puede formalizar de la siguiente manera:

* Inicializa los parámetros con algunos valores aleatorios w<sup>(0)</sup>, b<sup>(0)</sup>
* Repite muchas veces el siguiente paso:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Durante el entrenamiento, se supone que los pasos de optimización se calculan considerando todo el conjunto de datos (recuerda que la pérdida se calcula como una suma sobre todas las muestras de entrenamiento). Sin embargo, en la práctica tomamos pequeñas porciones del conjunto de datos llamadas **minilotes**, y calculamos los gradientes a partir de un subconjunto de datos. Como el subconjunto se elige aleatoriamente cada vez, este método se llama **descenso estocástico del gradiente** (SGD).

## Perceptrones multicapa y retropropagación

Como hemos visto, una red de una capa puede clasificar clases linealmente separables. Para construir un modelo más completo, podemos combinar varias capas de la red. Matemáticamente, esto significa que la función *f* tendría una forma más compleja y se calcularía en varios pasos:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Aquí, &alpha; es una **función de activación no lineal**, &sigma; es una función softmax, y los parámetros &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

El algoritmo de descenso del gradiente seguiría siendo el mismo, pero sería más difícil calcular los gradientes. Aplicando la regla de la cadena, podemos calcular las derivadas así:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ La regla de la cadena se usa para calcular las derivadas de la función de pérdida con respecto a los parámetros.

Observa que la parte más a la izquierda de todas esas expresiones es la misma y, por tanto, podemos calcular eficazmente las derivadas empezando por la función de pérdida y avanzando «hacia atrás» por el grafo computacional. Este cálculo del gradiente se llama **retropropagación**, o «backprop»; luego, un optimizador como el descenso del gradiente usa los gradientes para actualizar los parámetros.

<img alt="compute graph" src="../../../../../translated_images/es/ComputeGraphGrad.4626252c0de03507.webp"/>

> Imagen de [Dmitry Soshnikov](http://soshnikov.com)

> ✅ En el ejemplo de nuestro cuaderno veremos la retropropagación con mucho más detalle.  

## Conclusión

En esta lección, hemos creado nuestra propia biblioteca de redes neuronales y la hemos usado para una tarea sencilla de clasificación bidimensional.

## 🚀 Desafío

En el cuaderno adjunto, implementarás tu propio marco para crear y entrenar perceptrones multicapa. Podrás ver en detalle cómo funcionan las redes neuronales modernas.

Continúa con el [OwnFramework](OwnFramework.ipynb) cuaderno y complétalo.

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Repaso y estudio autónomo

La retropropagación es un algoritmo común en IA y ML que vale la pena estudiar [con más detalle](https://wikipedia.org/wiki/Backpropagation)

## [Tarea](lab/README.md)

En este laboratorio, se te pide que uses el marco que construiste en esta lección para resolver la clasificación de dígitos manuscritos MNIST.

* [Instrucciones](lab/README.md)
* [Cuaderno](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->