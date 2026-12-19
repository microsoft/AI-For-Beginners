# Redes neuronales recurrentes

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/31)

En secciones anteriores, hemos utilizado representaciones semánticas enriquecidas del texto y un clasificador lineal simple sobre las incrustaciones. Esta arquitectura captura el significado agregado de las palabras en una oración, pero no tiene en cuenta el **orden** de las palabras, porque la operación de agregación sobre las incrustaciones eliminó esta información del texto original. Como estos modelos no pueden modelar el orden de las palabras, no pueden resolver tareas más complejas o ambiguas, como la generación de texto o la respuesta a preguntas.

Para capturar el significado de una secuencia de texto, necesitamos utilizar otra arquitectura de red neuronal, llamada **red neuronal recurrente**, o RNN. En una RNN, pasamos la oración por la red símbolo por símbolo, y la red produce un **estado**, que luego volvemos a pasar a la red junto con el siguiente símbolo.

![RNN](../../../../../translated_images/es/rnn.27f5c29c53d727b5.webp)

> Imagen del autor

Dada la secuencia de entrada de tokens X<sub>0</sub>,...,X<sub>n</sub>, la RNN crea una secuencia de bloques de redes neuronales y entrena esta secuencia de extremo a extremo mediante retropropagación. Cada bloque de la red toma un par (X<sub>i</sub>,S<sub>i</sub>) como entrada y produce S<sub>i+1</sub> como resultado. El estado final S<sub>n</sub> o (la salida Y<sub>n</sub>) se envía a un clasificador lineal para producir el resultado. Todos los bloques de la red comparten los mismos pesos y se entrenan de extremo a extremo mediante una única pasada de retropropagación.

Como los vectores de estado S<sub>0</sub>,...,S<sub>n</sub> pasan por la red, esta puede aprender las dependencias secuenciales entre las palabras. Por ejemplo, cuando la palabra *no* aparece en algún punto de la secuencia, puede aprender a negar ciertos elementos del vector de estado, lo que da lugar a una negación.

> ✅ Como los pesos de todos los bloques RNN de la imagen anterior son compartidos, la misma imagen se puede representar como un único bloque (a la derecha) con un bucle de retroalimentación recurrente que devuelve el estado de salida de la red a la entrada.

## Anatomía de una celda RNN

Veamos cómo está organizada una celda RNN simple. Acepta el estado anterior S<sub>i-1</sub> y el símbolo actual X<sub>i</sub> como entradas, y debe producir el estado de salida S<sub>i</sub> (y, a veces, también nos interesa alguna otra salida Y<sub>i</sub>, como en el caso de las redes generativas).

Una celda RNN simple tiene dos matrices de pesos: una transforma un símbolo de entrada (a la que llamaremos W), y otra transforma un estado de entrada (H). En este caso, la salida de la red se calcula así: &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), donde &sigma; es la función de activación y b es un sesgo adicional.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/es/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Imagen del autor

En muchos casos, los tokens de entrada pasan por una capa de incrustación antes de entrar en la RNN para reducir la dimensionalidad. En este caso, si la dimensión de los vectores de entrada es *emb_size*, y la del vector de estado es *hid_size* —el tamaño de W es *emb_size*&times;*hid_size*, y el tamaño de H es *hid_size*&times;*hid_size*.

## Memoria a corto y largo plazo (LSTM)

Uno de los principales problemas de las RNN clásicas es el llamado problema de los **gradientes que se desvanecen** . Como las RNN se entrenan de extremo a extremo en una sola pasada de retropropagación, resulta difícil propagar el error hasta las primeras capas de la red y, por tanto, la red no puede aprender relaciones entre tokens distantes. Una de las formas de evitar este problema es introducir una **gestión explícita del estado** mediante las llamadas **puertas**. Hay dos arquitecturas conocidas de este tipo: **memoria a corto y largo plazo** (LSTM) y **unidad recurrente con compuertas** (GRU).

![Imagen que muestra un ejemplo de celda de memoria a corto y largo plazo](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Fuente de la imagen por determinar

La red LSTM está organizada de manera similar a una RNN, pero hay dos estados que se transmiten de una capa a otra: el estado propiamente dicho C y el vector oculto H. En cada unidad, el vector oculto H<sub>i</sub> se concatena con la entrada X<sub>i</sub>, y ambos controlan lo que ocurre con el estado C mediante **puertas**. Cada puerta es una red neuronal con activación sigmoide (y una salida en el intervalo [0,1]), que puede considerarse una máscara bit a bit cuando se multiplica por el vector de estado. Las puertas son las siguientes (de izquierda a derecha en la imagen anterior):

* La puerta de **olvido** recibe un vector oculto y determina qué componentes del vector C debemos olvidar y cuáles debemos dejar pasar.
* La puerta de **entrada** toma cierta información de los vectores de entrada y oculto y la incorpora al estado.
* La puerta de **salida** transforma el estado mediante una capa lineal con activación *tanh* , y luego selecciona algunos de sus componentes utilizando un vector oculto H<sub>i</sub> para producir un nuevo estado C<sub>i+1</sub>.

Los componentes del estado C pueden considerarse indicadores que se activan y desactivan. Por ejemplo, cuando encontramos un nombre como *Alice* en la secuencia, podemos suponer que se refiere a un personaje femenino y activar el indicador del estado que señala que hay un sustantivo femenino en la oración. Cuando encontramos además frases como *y Tom*, activamos el indicador que señala que hay un sustantivo plural. Así, al manipular el estado, en teoría podemos llevar un registro de las propiedades gramaticales de las partes de la oración.

> ✅ Un excelente recurso para entender el funcionamiento interno de las LSTM es este magnífico artículo [Comprender las redes LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## RNN bidireccionales y multicapa

Hemos hablado de redes recurrentes que funcionan en una sola dirección, desde el principio de una secuencia hasta el final. Parece natural, porque se asemeja a la forma en que leemos y escuchamos el habla. Sin embargo, como en muchos casos prácticos tenemos acceso aleatorio a la secuencia de entrada, puede tener sentido ejecutar el cálculo recurrente en ambas direcciones. A estas redes se las llama **bidireccionales** RNN. Al trabajar con una red bidireccional, necesitamos dos vectores de estado oculto, uno para cada dirección.

Una red recurrente, ya sea unidireccional o bidireccional, captura ciertos patrones dentro de una secuencia y puede almacenarlos en un vector de estado o transmitirlos a la salida. Al igual que con las redes convolucionales, podemos añadir otra capa recurrente sobre la primera para capturar patrones de nivel superior y construir a partir de los patrones de nivel inferior extraídos por la primera capa. Esto nos lleva al concepto de una **RNN multicapa** que consta de dos o más redes recurrentes, donde la salida de la capa anterior se pasa a la siguiente como entrada.

![Imagen de una RNN multicapa de memoria a corto y largo plazo](../../../../../translated_images/es/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Imagen de [esta maravillosa publicación](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) de Fernando López*

## ✍️ Ejercicios: incrustaciones

Continúa aprendiendo con los siguientes cuadernos:

* [RNN con PyTorch](RNNPyTorch.ipynb)
* [RNN con TensorFlow](RNNTF.ipynb)

## Conclusión

En esta unidad, hemos visto que las RNN pueden utilizarse para clasificar secuencias, pero en realidad pueden abordar muchas más tareas, como la generación de texto, la traducción automática y otras. Trataremos estas tareas en la siguiente unidad.

## 🚀 Desafío

Lee algunos textos sobre las LSTM y considera sus aplicaciones:

- [Memoria a corto y largo plazo en cuadrícula](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Mostrar, prestar atención y contar: generación de descripciones de imágenes neuronales
con atención visual](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Repaso y estudio autónomo

- [Comprender las redes LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## [Tarea: cuadernos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->