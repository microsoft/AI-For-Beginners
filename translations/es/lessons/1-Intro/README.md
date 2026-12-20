# Introducción a la IA

![Resumen del contenido de Introducción a la IA en un dibujo](../../../../translated_images/es/ai-intro.bf28d1ac4235881c.webp)

> Apunte visual de [Tomomi Imura](https://twitter.com/girlie_mac)

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Inteligencia artificial** (IA, para abreviar,) es una disciplina científica fascinante que estudia cómo lograr que las computadoras exhiban un comportamiento inteligente, por ejemplo, que hagan aquellas cosas que a los seres humanos se les dan bien.

Originalmente, las computadoras fueron inventadas por [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) para operar con números siguiendo un procedimiento bien definido: un algoritmo. Las computadoras modernas, aunque son mucho más avanzadas que el modelo original propuesto en el siglo XIX, siguen basándose en la misma idea de realizar cálculos controlados. Por eso, es posible programar una computadora para que haga algo si conocemos la secuencia exacta de pasos que debemos seguir para lograrlo.

![Foto de una persona](../../../../translated_images/es/dsh_age.d212a30d4e54fb5f.webp)

> Foto de [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Es difícil expresar la estimación de la edad de una persona a partir de una fotografía como un conjunto completo de reglas explícitas. La estimación puede ser incorrecta o estar sesgada, por lo que no debe considerarse la edad verificada de una persona.

---

Sin embargo, hay algunas tareas para las que resulta difícil escribir reglas completas. Pensemos en estimar la edad de una persona a partir de una fotografía. En lugar de reglas escritas a mano, una computadora puede aprender de muchas fotografías que incluyen la edad correcta. Este enfoque se llama **aprendizaje automático**, y lo conocerás más adelante en esta lección. Sus estimaciones todavía pueden ser inexactas.

✅ Piensa en algunas tareas que podrías delegar a una computadora y que se beneficiarían de la IA. Considera los campos de las finanzas, la medicina y las artes: ¿cómo se benefician actualmente estos campos de la IA?

## IA débil frente a IA fuerte

IA débil | IA fuerte
---------------------------------------|-------------------------------------
La IA débil se refiere a sistemas de IA diseñados y entrenados para una tarea específica o un conjunto limitado de tareas.|La IA fuerte, o inteligencia artificial general (IAG), se refiere a sistemas de IA con inteligencia y comprensión de nivel humano.
Estos sistemas de IA pueden realizar las tareas para las que se crearon o entrenaron, a menudo muy bien, pero eso por sí solo no demuestra que tengan una inteligencia general de nivel humano.|Las definiciones varían, pero, por lo general, la IAG se refiere a la capacidad de aprender y realizar una amplia variedad de tareas intelectuales. La conciencia es una cuestión aparte y objeto de debate, no un requisito aceptado por todos.
Algunos ejemplos de IA débil son los asistentes virtuales como Siri o Alexa, los algoritmos de recomendación que utilizan los servicios de streaming y los chatbots diseñados para tareas específicas de atención al cliente.|Lograr una IA fuerte es un objetivo a largo plazo de la investigación en IA y requeriría desarrollar sistemas de IA capaces de razonar, aprender, comprender y adaptarse a una amplia variedad de tareas y contextos.
La IA débil está muy especializada y no posee capacidades cognitivas similares a las humanas ni aptitudes generales para resolver problemas fuera de su ámbito limitado.|La IA fuerte es actualmente un concepto teórico, y ningún sistema de IA ha alcanzado este nivel de inteligencia general.

Para obtener más información, consulta **[Inteligencia artificial general](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (IAG).
## La definición de inteligencia y la prueba de Turing

Uno de los problemas al tratar el término **[inteligencia](https://en.wikipedia.org/wiki/Intelligence)** es que no existe una definición clara de este término. Se puede argumentar que la inteligencia está relacionada con el **pensamiento abstracto**, o con la **conciencia de uno mismo**, pero no podemos definirla adecuadamente.

![Foto de un gato](../../../../translated_images/es/photo-cat.8c8e8fb760ffe457.webp)

> [Foto](https://unsplash.com/photos/75715CVEJhI) de [Amber Kipp](https://unsplash.com/@sadmax) de Unsplash

Para ver la ambigüedad del término *inteligencia*, intenta responder a esta pregunta: «¿Es inteligente un gato?». Distintas personas suelen dar respuestas diferentes, ya que no existe una prueba aceptada universalmente que demuestre si la afirmación es cierta o no. Y si crees que sí existe, prueba a someter a tu gato a una prueba de CI...

✅ Dedica un minuto a pensar cómo defines la inteligencia. ¿Es inteligente un cuervo que puede resolver un laberinto para conseguir comida? ¿Es inteligente un niño?

---

Al hablar de la IAG, los investigadores consideran cómo evaluar las capacidades de un sistema. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) propuso un juego de imitación, que ahora se conoce comúnmente como la **[prueba de Turing](https://en.wikipedia.org/wiki/Turing_test)**. En una de sus versiones, un juez humano conversa por texto e intenta distinguir una computadora de una persona. El resultado mide el rendimiento en ese contexto; por sí solo, no demuestra inteligencia general ni conciencia.

> Un chatbot llamado [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), desarrollado en San Petersburgo, estuvo cerca de superar la prueba de Turing en 2014 gracias a un ingenioso truco de personalidad. Desde el principio, se presentó como un chico ucraniano de 13 años, lo que explicaría sus conocimientos limitados y algunas incoherencias en el texto. El bot convenció al 30 % de los jueces de que era humano tras un diálogo de 5 minutos, una métrica que Turing creía que una máquina podría superar para el año 2000. Sin embargo, hay que entender que esto no significa que hayamos creado un sistema inteligente ni que un sistema informático haya engañado al interrogador humano: el sistema no engañó a los humanos, sino que lo hicieron quienes crearon el bot!

✅ ¿Alguna vez un chatbot te ha engañado haciéndote pensar que hablabas con una persona? ¿Cómo te convenció?

## Distintos enfoques de la IA

Si queremos que una computadora se comporte como una persona, de algún modo tenemos que modelar dentro de ella nuestra forma de pensar. Por consiguiente, debemos intentar comprender qué hace que un ser humano sea inteligente.

> Para poder programar inteligencia en una máquina, necesitamos entender cómo funcionan nuestros propios procesos de toma de decisiones. Si haces un poco de introspección, te darás cuenta de que algunos procesos ocurren de forma subconsciente; por ejemplo, podemos distinguir un gato de un perro sin pensarlo, mientras que otros implican razonamiento.

Hay dos posibles enfoques para este problema:

Enfoque descendente (Razonamiento simbólico) | Enfoque ascendente (Redes neuronales)
---------------------------------------|-------------------------------------
Un enfoque descendente modela la forma en que una persona razona para resolver un problema. Consiste en extraer **conocimientos** de una persona y representarlos en un formato que una computadora pueda leer. También debemos desarrollar una forma de modelar el **razonamiento** dentro de una computadora. | Un enfoque ascendente modela la estructura del cerebro humano, que consta de una enorme cantidad de unidades sencillas llamadas **neuronas**. Cada neurona actúa como un promedio ponderado de sus entradas, y podemos entrenar una red de neuronas para resolver problemas útiles proporcionándole **datos de entrenamiento**.

También hay otros posibles enfoques de la inteligencia:

* Un enfoque **emergente**, **sinérgico** o **multiagente** se basa en que puede surgir un comportamiento inteligente complejo de la interacción de una gran cantidad de agentes simples. Según la [cibernética evolutiva](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics), la inteligencia puede *emerger* de un comportamiento más simple y reactivo mediante el proceso de *transición metasistémica*.

* Un **enfoque evolutivo**, o **algoritmo genético** es un proceso de optimización basado en los principios de la evolución.

Analizaremos esos enfoques más adelante en el curso, pero por ahora nos centraremos en dos direcciones principales: la descendente y la ascendente.

### El enfoque descendente

En un **enfoque descendente**, intentamos modelar nuestro razonamiento. Como podemos seguir nuestros pensamientos cuando razonamos, podemos intentar formalizar este proceso y programarlo en la computadora. Esto se llama **razonamiento simbólico**.

Las personas suelen tener reglas en la cabeza que guían sus procesos de toma de decisiones. Por ejemplo, al diagnosticar a un paciente, un médico puede observar que tiene fiebre y deducir que podría haber alguna inflamación en el organismo. Al aplicar un conjunto amplio de reglas a un problema específico, el médico puede llegar al diagnóstico final.

Este enfoque depende en gran medida de la **representación del conocimiento** y del **razonamiento**. Extraer conocimientos de un experto puede ser difícil, porque las personas no siempre pueden explicar cada paso de una decisión. En tareas como estimar la edad a partir de una fotografía, escribir un conjunto completo y fiable de reglas puede resultar especialmente complicado.

### Enfoque ascendente

Como alternativa, podemos intentar modelar los elementos más simples de nuestro cerebro: una neurona. Podemos construir en una computadora lo que se conoce como una **red neuronal artificial** y luego intentar enseñarle a resolver problemas dándole ejemplos. Este proceso es parecido a cómo un recién nacido aprende sobre su entorno mediante la observación.

✅ Investiga un poco cómo aprenden los bebés. ¿Cuáles son los elementos básicos del cerebro de un bebé?

> | ¿Y qué pasa con el AA?         |      |
> |--------------|-----------|
> | La parte de la inteligencia artificial basada en el aprendizaje de una computadora para resolver un problema a partir de datos se llama **aprendizaje automático**. En este curso no estudiaremos el aprendizaje automático clásico; te recomendamos consultar un [curso de aprendizaje automático para principiantes](http://aka.ms/ml-beginners) . |   ![Aprendizaje automático para principiantes](../../../../translated_images/es/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Breve historia de la IA

La inteligencia artificial surgió como campo a mediados del siglo XX. Al principio predominaba el razonamiento simbólico, que dio lugar a varios logros importantes, como los sistemas expertos: programas informáticos capaces de actuar como expertos en ámbitos problemáticos limitados. Sin embargo, pronto quedó claro que este enfoque no era escalable. Extraer los conocimientos de un experto, representarlos en una computadora y mantener actualizada esa base de conocimientos resultó ser una tarea muy compleja y demasiado costosa para ser práctica en muchos casos. Esto dio lugar al llamado [invierno de la IA](https://en.wikipedia.org/wiki/AI_winter) en la década de 1970.

<img alt="Brief History of AI" src="../../../../translated_images/es/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Imagen de [Dmitry Soshnikov](http://soshnikov.com)

Con el paso del tiempo, los recursos informáticos se abarataron y hubo más datos disponibles, por lo que los enfoques basados en redes neuronales empezaron a mostrar un gran rendimiento al competir con los seres humanos en muchos campos, como la visión artificial o la comprensión del habla. En la última década, el término inteligencia artificial se ha usado principalmente como sinónimo de redes neuronales, porque muchos de los logros de la IA de los que oímos hablar se basan en ellas.

Podemos observar cómo cambiaron los enfoques, por ejemplo, en la creación de un programa informático para jugar al ajedrez:

* Los primeros programas de ajedrez se basaban en la búsqueda: el programa intentaba estimar explícitamente los posibles movimientos del oponente durante un número determinado de turnos y elegía el movimiento óptimo según la mejor posición que se pudiera alcanzar en unos pocos movimientos. Esto condujo al desarrollo del llamado algoritmo de [poda alfa-beta](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) de búsqueda.
* Las estrategias de búsqueda funcionan bien hacia el final de la partida, cuando el espacio de búsqueda está limitado por una pequeña cantidad de movimientos posibles. Sin embargo, al comienzo de la partida, el espacio de búsqueda es enorme, y el algoritmo puede mejorarse aprendiendo de partidas existentes entre jugadores humanos. En experimentos posteriores se empleó el llamado [razonamiento basado en casos](https://en.wikipedia.org/wiki/Case-based_reasoning), en el que el programa buscaba en la base de conocimientos casos muy similares a la posición actual de la partida.
* Los programas modernos que vencen a jugadores humanos se basan en redes neuronales y en el [aprendizaje por refuerzo](https://en.wikipedia.org/wiki/Reinforcement_learning), mediante el cual los programas aprenden a jugar únicamente jugando durante mucho tiempo contra sí mismos y aprendiendo de sus propios errores, de forma muy parecida a como aprenden los seres humanos a jugar al ajedrez. Sin embargo, un programa informático puede jugar muchas más partidas en mucho menos tiempo y, por lo tanto, aprender mucho más rápido.

✅ Investiga un poco otros juegos en los que haya competido la IA.

Del mismo modo, podemos ver cómo cambió el enfoque para crear «programas parlantes» (que pudieran superar la prueba de Turing) :

* Los primeros programas de este tipo, como [Eliza](https://en.wikipedia.org/wiki/ELIZA), se basaban en reglas gramaticales muy sencillas y en reformular la frase de entrada como una pregunta.
* Los asistentes de voz, como Siri o Alexa, son sistemas híbridos. Usan redes neuronales para convertir el habla en texto y reconocer nuestra intención, y luego emplean algún tipo de razonamiento o algoritmos explícitos para ejecutar las acciones necesarias. Los productos de este ámbito cambian rápidamente: Microsoft retiró Cortana en 2023 y 2024, y Google comenzó a sustituir Google Assistant por Gemini en los teléfonos en septiembre de 2026.
* Los grandes modelos de lenguaje modernos pueden generar diálogos sobre muchos temas. Las aplicaciones pueden combinarlos con herramientas u otros componentes, y sus respuestas fluidas todavía pueden ser incorrectas.

<img alt="the Turing test's evolution" src="../../../../translated_images/es/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Imagen de Dmitry Soshnikov, [foto](https://unsplash.com/photos/r8LmVbUKgns) de [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Investigación reciente en IA

El enorme crecimiento reciente de la investigación sobre redes neuronales comenzó alrededor de 2010, cuando empezaron a estar disponibles grandes conjuntos de datos públicos. Una enorme colección de imágenes llamada [ImageNet](https://en.wikipedia.org/wiki/ImageNet), que contiene alrededor de 14 millones de imágenes anotadas, dio origen al [Desafío de reconocimiento visual a gran escala de ImageNet](https://image-net.org/challenges/LSVRC/).

![Precisión de ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Imagen de [Dmitry Soshnikov](http://soshnikov.com)

En 2012, [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) demostró la eficacia de las profundas [redes neuronales convolucionales](../4-ComputerVision/07-ConvNets/README.md) en la clasificación de ImageNet. Las CNN ya se habían utilizado para clasificar imágenes antes de 2012. En 2015, la arquitectura ResNet logró una mejora adicional en el benchmark de clasificación de ImageNet ([artículo sobre ResNet](https://doi.org/10.1109/CVPR.2016.90)).

Desde entonces, las redes neuronales han demostrado un rendimiento muy exitoso en muchas tareas:

---

Año | Comparaciones de referencia reportadas con humanos
-----|--------
2015 | [Clasificación de imágenes](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Reconocimiento conversacional del habla](https://arxiv.org/abs/1610.05256)
2018 | [Traducción automática](https://arxiv.org/abs/1803.05567) (del chino al inglés)
2020 | [Descripción de imágenes](https://arxiv.org/abs/2009.13682)

Estas comparaciones corresponden a conjuntos de datos, métodos de evaluación y tareas específicos; no implican que un sistema iguale las capacidades humanas en todas las situaciones.

Los modelos de lenguaje grandes, como BERT y GPT, se entrenan con grandes colecciones de textos y se pueden adaptar a tareas más específicas. Sus resultados requieren evaluación, especialmente cuando los errores pueden causar daño. Aprenderemos más sobre el [Procesamiento del lenguaje natural](../5-NLP/README.md) más adelante en este curso.

## 🚀 Reto

Recorre internet para determinar dónde, en tu opinión, se utiliza la IA de forma más eficaz. ¿En una aplicación de mapas, en algún servicio de voz a texto o en un videojuego? Investiga cómo se creó el sistema.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Repaso y estudio autónomo

Repasa la historia de la IA y el aprendizaje automático leyendo [esta lección](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Elige un elemento de la nota visual que aparece al comienzo de esa lección o de esta, e investiga más a fondo para comprender el contexto cultural que influye en su evolución.

**Tarea**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->