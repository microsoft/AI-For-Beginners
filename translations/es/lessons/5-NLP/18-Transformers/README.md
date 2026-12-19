# Mecanismos de atención y Transformers

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Uno de los problemas más importantes en el ámbito del PLN es **la traducción automática**, una tarea esencial en la que se basan herramientas como Google Translate. En esta sección, nos centraremos en la traducción automática o, de forma más general, en cualquier tarea de *secuencia a secuencia* tarea (que también se denomina **transducción de oraciones**).

Con las RNN, las tareas de secuencia a secuencia se implementan mediante dos redes recurrentes, donde una red, el **codificador**, resume una secuencia de entrada en un estado oculto, mientras que otra red, el **decodificador**, despliega este estado oculto para obtener un resultado traducido. Este enfoque presenta un par de problemas:

* Al estado final de la red codificadora le cuesta recordar el principio de una oración, lo que provoca un rendimiento deficiente del modelo con oraciones largas
* Todas las palabras de una secuencia tienen el mismo impacto en el resultado. Sin embargo, en realidad, algunas palabras de la secuencia de entrada suelen tener más impacto que otras en las salidas secuenciales.

**Los mecanismos de atención** proporcionan una forma de ponderar el impacto contextual de cada vector de entrada en cada predicción de salida de la RNN. Se implementan creando conexiones directas entre los estados intermedios de la RNN de entrada y la RNN de salida. De este modo, al generar el símbolo de salida y<sub>t</sub>, tendremos en cuenta todos los estados ocultos de entrada h<sub>i</sub>, con distintos coeficientes de ponderación &alpha;<sub>t,i</sub>.

![Imagen de un codificador/modelo decodificador con una capa de atención aditiva](../../../../../translated_images/es/encoder-decoder-attention.7a726296894fb567.webp)

> El modelo codificador-decodificador con mecanismo de atención aditiva de [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), citado en [esta entrada de blog](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

La matriz de atención {&alpha;<sub>i,j</sub>} representaría el grado en que determinadas palabras de entrada intervienen en la generación de una palabra dada en la secuencia de salida. A continuación se muestra un ejemplo de dicha matriz:

![Imagen de una alineación de ejemplo encontrada por RNNsearch-50, tomada de Bahdanau - arviz.org](../../../../../translated_images/es/bahdanau-fig3.09ba2d37f202a6af.webp)

> Figura de [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig. 3)

Los mecanismos de atención son responsables de gran parte de los avances más recientes en PLN. Sin embargo, añadir atención aumenta considerablemente la cantidad de parámetros del modelo, lo que provocó problemas de escalabilidad con las RNN. Una limitación clave para escalar las RNN es que la naturaleza recurrente de los modelos dificulta el procesamiento por lotes y la paralelización del entrenamiento. En una RNN, cada elemento de una secuencia debe procesarse en orden, lo que significa que no se puede paralelizar fácilmente.

![Un codificador lee caracteres chinos mientras un decodificador genera la frase inglesa «Knowledge is power».](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Figura de [el blog de Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

La adopción de los mecanismos de atención, junto con esta limitación, dio lugar a la creación de los modelos Transformer que conocemos y usamos hoy en día, desde BERT (2018) hasta la familia GPT de modelos de lenguaje grandes.

## Modelos Transformer

Una de las ideas principales detrás de los Transformers es evitar la naturaleza secuencial de las RNN y crear un modelo que se pueda paralelizar durante el entrenamiento. Esto se logra implementando dos ideas:

* codificación posicional
* usar el mecanismo de autoatención para captar patrones en lugar de RNN (o CNN) (por eso el artículo que presenta los Transformers se titula *[La atención es todo lo que necesitas](https://arxiv.org/abs/1706.03762)*

### Codificación posicional/Incrustación

La idea de la codificación posicional es la siguiente. 
1. Al usar RNN, la posición relativa de los tokens se representa mediante la cantidad de pasos, por lo que no es necesario representarla explícitamente. 
2. Sin embargo, al pasar a la atención, necesitamos conocer las posiciones relativas de los tokens dentro de una secuencia. 
3. Para obtener la codificación posicional, aumentamos nuestra secuencia de tokens con una secuencia de posiciones de los tokens dentro de la secuencia (es decir, una secuencia de números 0, 1, 2, ...; la figura siguiente empieza a contar desde 1, lo que funciona de la misma manera).
4. Luego combinamos la posición del token con un vector de incrustación del token. Para transformar la posición (entera) en un vector, podemos usar distintos enfoques:

* Incrustación entrenable, similar a la incrustación de tokens. Este es el enfoque que consideramos aquí. Aplicamos capas de incrustación tanto a los tokens como a sus posiciones, lo que da como resultado vectores de incrustación de las mismas dimensiones que luego sumamos.
* Función fija de codificación posicional, como se propone en el artículo original.

<img src="../../../../../translated_images/es/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Imagen del autor

El resultado que obtenemos con la incrustación posicional representa tanto el token original como su posición dentro de una secuencia.

### Autoatención multicabezal

A continuación, necesitamos captar algunos patrones dentro de nuestra secuencia. Para ello, los Transformers usan un mecanismo de **autoatención** que consiste, esencialmente, en aplicar atención a la misma secuencia como entrada y salida. La autoatención nos permite tener en cuenta el **contexto** dentro de la oración y ver qué palabras están relacionadas entre sí. Por ejemplo, nos permite ver qué palabras se relacionan mediante correferencias, como *ello*, y también tener en cuenta el contexto:

![En «El animal no cruzó la calle porque estaba demasiado cansado», la atención de «estaba» se centra sobre todo en «animal». Cuando «cansado» cambia a «ancha», se centra sobre todo en «calle».](../../../../../translated_images/es/CoreferenceResolution.861924d6d384a7d6.webp)

> Imagen del [blog de Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

En los Transformers, usamos **atención multicabezal** para que la red pueda captar varios tipos distintos de dependencias, por ejemplo, relaciones entre palabras a largo y corto plazo, correferencias u otras.

[Cuaderno de TensorFlow](TransformersTF.ipynb) contiene más detalles sobre la implementación de las capas Transformer.

### Atención del codificador-decodificador

En los Transformers, la atención se usa en dos lugares:

* Para captar patrones en el texto de entrada mediante la autoatención
* Para realizar la traducción de secuencias: es la capa de atención entre el codificador y el decodificador.

La atención del codificador-decodificador es muy similar al mecanismo de atención usado en las RNN, tal como se describe al principio de esta sección. Este diagrama animado explica el papel de la atención del codificador-decodificador.

![GIF animado que muestra cómo se realizan las evaluaciones en los modelos Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Como cada posición de entrada se asigna de forma independiente a cada posición de salida, los Transformers se pueden paralelizar mejor que las RNN, lo que permite crear modelos de lenguaje mucho más grandes y expresivos. Cada cabeza de atención puede usarse para aprender distintas relaciones entre palabras, lo que mejora las tareas posteriores de procesamiento del lenguaje natural.

## BERT

**BERT** (Representaciones de codificador bidireccional a partir de Transformers) es una red Transformer multicapa muy grande, con 12 capas para *BERT-base*, y 24 para *BERT-large*. El modelo se preentrena primero con un gran corpus de datos de texto (Wikipedia + libros) mediante entrenamiento no supervisado (para predecir palabras enmascaradas en una oración). Durante el preentrenamiento, el modelo absorbe un nivel considerable de comprensión del lenguaje, que luego se puede aprovechar con otros conjuntos de datos mediante el ajuste fino. Este proceso se denomina **aprendizaje por transferencia**.

![BERT recibe una oración con una palabra enmascarada y predice la palabra a partir de la salida en la posición enmascarada.](../../../../../translated_images/es/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Imagen [fuente](http://jalammar.github.io/illustrated-bert/)

## ✍️ Ejercicios: Transformers

Continúa aprendiendo con los siguientes cuadernos:

* [Transformers en PyTorch](TransformersPyTorch.ipynb)
* [Transformers en TensorFlow](TransformersTF.ipynb)

## Conclusión

En esta lección aprendiste sobre los Transformers y los mecanismos de atención, herramientas esenciales del conjunto de recursos del PLN. Hay muchas variantes de arquitecturas Transformer, como BERT, DistilBERT, BigBird, GPT y otras, que se pueden ajustar con precisión. El paquete de [HuggingFace](https://github.com/huggingface/) ofrece un repositorio para entrenar muchas de estas arquitecturas con PyTorch. Transformers v5 ya no es compatible con TensorFlow, por lo que el [cuaderno de TensorFlow](TransformersTF.ipynb) implementa un bloque Transformer con Keras y no usa modelos de Hugging Face.

## 🚀 Desafío

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Repaso y estudio autónomo

* [Entrada de blog](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), que explica el clásico artículo [La atención es todo lo que necesitas](https://arxiv.org/abs/1706.03762) sobre Transformers.
* [Una serie de entradas de blog](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) sobre Transformers, que explica la arquitectura en detalle.

## [Tarea](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->