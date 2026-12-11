# Trucos para entrenar redes neuronales profundas

A medida que las redes neuronales se hacen más profundas, el proceso de entrenamiento se vuelve cada vez más difícil. Un problema importante es el llamado [desvanecimiento del gradiente](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) o [explosión del gradiente](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Esta publicación](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) ofrece una buena introducción a esos problemas.

Para que el entrenamiento de redes profundas sea más eficiente, se pueden usar varias técnicas.

## Mantener los valores dentro de un intervalo razonable

Para que los cálculos numéricos sean más estables, queremos asegurarnos de que todos los valores de nuestra red neuronal estén dentro de una escala razonable, normalmente [-1..1] o [0..1]. No es un requisito muy estricto, pero la naturaleza de los cálculos de punto flotante hace que no sea posible manipular con precisión valores de magnitudes diferentes al mismo tiempo. Por ejemplo, si sumamos 10<sup>-10</sup> y 10<sup>10</sup>, probablemente obtendremos 10<sup>10</sup>, porque el valor más pequeño se «convertiría» al mismo orden que el mayor y, por tanto, se perdería la mantisa.

La mayoría de las funciones de activación tienen no linealidades alrededor de [-1..1], por lo que tiene sentido escalar todos los datos de entrada a [-1..1] o [0..1] .

## Inicialización de los pesos

Idealmente, queremos que los valores estén dentro del mismo rango después de pasar por las capas de la red. Por eso es importante inicializar los pesos de tal manera que se preserve la distribución de los valores.

La distribución normal **N(0,1)** no es una buena idea, porque si tenemos *n* entradas, la desviación estándar de la salida sería *&radic;n*, y es probable que los valores se salgan del intervalo [0..1] .

A menudo se utilizan las siguientes inicializaciones:

 * Distribución uniforme -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garantiza que para entradas con media cero y desviación estándar de 1, la misma media/y desviación estándar se mantendrán
 * **N(0,&radic;2/(n_in+n_out))** -- la llamada **inicialización de Xavier** (`glorot`), que ayuda a mantener las señales dentro del rango durante la propagación hacia adelante y hacia atrás

## Normalización por lotes

Incluso con una inicialización adecuada de los pesos, estos pueden volverse arbitrariamente grandes o pequeños durante el entrenamiento y sacar las señales del rango adecuado. Podemos devolver las señales al rango adecuado usando una de las técnicas de **normalización** . Aunque hay varias (normalización de pesos y normalización por capas), la más utilizada es la normalización por lotes.

La idea de la **normalización por lotes** es tener en cuenta todos los valores del minilote y realizar la normalización (es decir, restar la media y dividir por la desviación estándar) calculadas a partir de esos valores. Se implementa como una capa de la red que realiza esta normalización después de aplicar los pesos, pero antes de la función de activación. Como resultado, es probable que obtengamos una mayor precisión final y un entrenamiento más rápido.

Aquí está el [artículo original](https://arxiv.org/pdf/1502.03167.pdf) sobre la normalización por lotes, la [explicación en Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)y [una buena publicación introductoria de blog](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (y la [en ruso](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** es una técnica interesante que elimina aleatoriamente cierto porcentaje de neuronas durante el entrenamiento. También se implementa como una capa con un parámetro: el (porcentaje de neuronas que se eliminarán, normalmente entre el 10 % y el 50 %), y durante el entrenamiento pone a cero elementos aleatorios del vector de entrada antes de pasarlo a la siguiente capa.

Aunque esto pueda parecer una idea extraña, puedes ver el efecto de dropout en el entrenamiento de un clasificador de dígitos MNIST en este [`Dropout.ipynb`](Dropout.ipynb) cuaderno. Acelera el entrenamiento y nos permite alcanzar una mayor precisión en menos épocas de entrenamiento.

Este efecto se puede explicar de varias maneras:

 * Se puede considerar un factor de perturbación aleatoria del modelo, que saca la optimización de un mínimo local
 * Se puede considerar como *promediado implícito de modelos*, porque podemos decir que durante el dropout entrenamos un modelo ligeramente diferente

> *Algunas personas dicen que cuando una persona borracha intenta aprender algo, lo recordará mejor a la mañana siguiente que una persona sobria, porque un cerebro con algunas neuronas que funcionan mal intenta adaptarse mejor para captar el significado. Nunca hemos comprobado por nosotros mismos si esto es cierto o no*

## Cómo evitar el sobreajuste

Uno de los aspectos más importantes del aprendizaje profundo es poder evitar el [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Aunque pueda resultar tentador usar un modelo de red neuronal muy potente, siempre debemos equilibrar el número de parámetros del modelo con el número de muestras de entrenamiento.

> Asegúrate de entender el concepto de [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) que presentamos anteriormente!

Hay varias formas de evitar el sobreajuste:

 * Detención temprana -- supervisar continuamente el error en el conjunto de validación y detener el entrenamiento cuando dicho error empiece a aumentar.
 * Decaimiento explícito de pesos / Regularización -- añadir una penalización adicional a la función de pérdida para los valores absolutos altos de los pesos, lo que evita que el modelo produzca resultados muy inestables
 * Promediado de modelos -- entrenar varios modelos y luego promediar el resultado. Esto ayuda a minimizar la varianza.
 * Dropout (Promediado implícito de modelos)

## Optimizadores / Algoritmos de entrenamiento

Otro aspecto importante del entrenamiento es elegir un buen algoritmo de entrenamiento. Aunque el **descenso del gradiente** clásico es una opción razonable, a veces puede ser demasiado lento o provocar otros problemas.

En el aprendizaje profundo, usamos el **descenso estocástico del gradiente** (SGD), que es un descenso del gradiente aplicado a minilotes seleccionados aleatoriamente del conjunto de entrenamiento. Los pesos se ajustan con esta fórmula:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Impulso

En el **SGD con impulso**, conservamos una parte del gradiente de los pasos anteriores. Es similar a cuando nos desplazamos con inercia y recibimos un golpe en otra dirección: nuestra trayectoria no cambia de inmediato, sino que conserva parte del movimiento original. Aquí introducimos otro vector v para representar la *velocidad*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Aquí, el parámetro &gamma; indica cuánto tenemos en cuenta la inercia: &gamma;=0 corresponde al SGD clásico; &gamma;=1 es una ecuación de movimiento pura.

### Adam, Adagrad, etc.

Como en cada capa multiplicamos las señales por alguna matriz W<sub>i</sub>, dependiendo de ||W<sub>i</sub>||, el gradiente puede disminuir y acercarse a 0, o crecer indefinidamente. Esta es la esencia del problema de la explosión o el/desvanecimiento del gradiente.

Una de las soluciones a este problema es usar solo la dirección del gradiente en la ecuación e ignorar su valor absoluto; es decir,

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), donde ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Este algoritmo se llama **Adagrad**. Otros algoritmos que usan la misma idea son: **RMSProp**, **Adam**

> **Adam** se considera un algoritmo muy eficiente para muchas aplicaciones, así que, si no estás seguro de cuál usar, elige Adam.

### Recorte del gradiente

El recorte del gradiente amplía la idea anterior. Cuando la ||&nabla;&lagran;|| &le; &theta;, consideramos el gradiente original en la optimización de los pesos, y cuando ||&nabla;&lagran;|| > &theta; - dividimos el gradiente por su norma. Aquí, &theta; es un parámetro; en la mayoría de los casos podemos tomar &theta;=1 o &theta;=10.

### Decaimiento de la tasa de aprendizaje

El éxito del entrenamiento suele depender del parámetro de la tasa de aprendizaje &eta;. Es lógico suponer que valores más grandes de &eta; dan lugar a un entrenamiento más rápido, algo que normalmente queremos al principio del entrenamiento, mientras que un valor más pequeño de &eta; nos permite ajustar la red con precisión. Por tanto, en la mayoría de los casos queremos reducir &eta; a lo largo del entrenamiento.

Esto se puede hacer multiplicando &eta; por algún número (por ejemplo, 0.98) después de cada época de entrenamiento, o usando un **programa de tasa de aprendizaje**.

## Diferentes arquitecturas de redes

Elegir la arquitectura de red adecuada para tu problema puede ser complicado. Normalmente, elegiríamos una arquitectura que haya demostrado funcionar para nuestra tarea específica (o una similar). Aquí tienes un [buen resumen](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) de las arquitecturas de redes neuronales para visión artificial.

> Es importante elegir una arquitectura que tenga suficiente capacidad para la cantidad de muestras de entrenamiento disponibles. Elegir un modelo demasiado potente puede provocar [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Otra buena opción sería usar una arquitectura que se adapte automáticamente a la complejidad necesaria. Hasta cierto punto, las arquitecturas **ResNet** y **Inception** se ajustan automáticamente. [Más información sobre arquitecturas para visión artificial](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->