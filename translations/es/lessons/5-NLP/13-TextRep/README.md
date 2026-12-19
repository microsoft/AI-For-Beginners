# Representar texto como tensores

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Clasificación de texto

Durante la primera parte de esta sección, nos centraremos en la **tarea de clasificación de texto** . Usaremos el [conjunto de datos AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , que contiene artículos de noticias como el siguiente:

* Categoría: Ciencia/y tecnología
* Título: Empresa de Kentucky obtiene una subvención para estudiar péptidos (AP)
* Cuerpo: AP: Una empresa fundada por un investigador de química de la Universidad de Louisville obtuvo una subvención para desarrollar...

Nuestro objetivo será clasificar la noticia en una de las categorías según el texto.

## Representación del texto

Si queremos resolver tareas de procesamiento del lenguaje natural (PLN) con redes neuronales, necesitamos alguna forma de representar el texto como tensores. Los computadores ya representan los caracteres textuales como números que se asignan a las fuentes de la pantalla mediante codificaciones como ASCII o UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/es/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Fuente de la imagen](https://www.seobility.net/en/wiki/ASCII)

Como humanos, entendemos lo que cada letra **representa**, y cómo todos los caracteres se combinan para formar las palabras de una oración. Sin embargo, los computadores por sí solos no tienen esa comprensión, y la red neuronal debe aprender el significado durante el entrenamiento.

Por lo tanto, podemos usar distintos enfoques para representar el texto:

* **Representación a nivel de carácter**, cuando representamos el texto tratando cada carácter como un número. Si tenemos *C* caracteres distintos en nuestro corpus de texto, la palabra *Hola* se representaría mediante un tensor de 5 ×*C* . Cada letra correspondería a una columna del tensor en una codificación one-hot.
* **Representación a nivel de palabra**, en la que creamos un **vocabulario** con todas las palabras de nuestro texto y, luego, las representamos mediante una codificación one-hot. Este enfoque es algo mejor, porque cada letra por sí sola no tiene mucho significado y, por lo tanto, al usar conceptos semánticos de nivel superior —las palabras— simplificamos la tarea de la red neuronal. Sin embargo, dado el gran tamaño del diccionario, tenemos que lidiar con tensores dispersos de alta dimensionalidad.

Independientemente de la representación, primero tenemos que convertir el texto en una secuencia de **tokens**, , donde cada token puede ser un carácter, una palabra o, a veces, incluso parte de una palabra. Luego, convertimos el token en un número, normalmente usando un **vocabulario**, y este número se puede introducir en una red neuronal mediante una codificación one-hot.

## N-gramas

En el lenguaje natural, el significado preciso de las palabras solo se puede determinar en contexto. Por ejemplo, los significados de *red neuronal* y *red de pesca* son completamente distintos. Una manera de tener esto en cuenta es construir nuestro modelo a partir de pares de palabras y considerar cada par como un token independiente del vocabulario. De esta forma, la oración *Me gusta ir a pescar* se representará mediante la siguiente secuencia de tokens: *Me gusta*, *gusta ir*, *ir a*, *a pescar*. El problema de este enfoque es que el tamaño del diccionario aumenta considerablemente, y combinaciones como *ir a pescar* e *ir de compras* se representan mediante tokens distintos, que no comparten ninguna similitud semántica pese a tener el mismo verbo.  

En algunos casos, también podemos considerar el uso de trigramas —combinaciones de tres palabras—. Por eso, este enfoque suele llamarse **n-gramas**. Además, tiene sentido usar n-gramas con una representación a nivel de carácter, en cuyo caso los n-gramas corresponderán aproximadamente a distintas sílabas.

## Bolsa de palabras y TF/IDF

Al resolver tareas como la clasificación de texto, necesitamos poder representar el texto mediante un vector de tamaño fijo, que usaremos como entrada para el clasificador denso final. Una de las formas más sencillas de hacerlo es combinar todas las representaciones individuales de las palabras, por ejemplo, sumándolas. Si sumamos las codificaciones one-hot de cada palabra, obtendremos un vector de frecuencias que muestra cuántas veces aparece cada palabra en el texto. Esta representación del texto se llama **bolsa de palabras** (BoW).

<img src="../../../../../translated_images/es/bow.3811869cff59368d.webp" width="90%"/>

> Imagen del autor

Una BoW representa básicamente qué palabras aparecen en el texto y en qué cantidades, lo que puede ser un buen indicio del tema del texto. Por ejemplo, es probable que un artículo de noticias sobre política contenga palabras como *presidente* y *país*, mientras que una publicación científica podría incluir términos como *colisionador*, *descubierto*, etc. Por lo tanto, en muchos casos, las frecuencias de las palabras pueden ser un buen indicador del contenido del texto.

El problema de BoW es que ciertas palabras comunes, como *y*, *es*, etc., aparecen en la mayoría de los textos y tienen las frecuencias más altas, lo que oculta las palabras realmente importantes. Podemos reducir la importancia de esas palabras teniendo en cuenta la frecuencia con la que aparecen en toda la colección de documentos. Esta es la idea principal del enfoque TF/IDF, que se explica con más detalle en los cuadernos adjuntos a esta lección.

Sin embargo, ninguno de estos enfoques puede tener plenamente en cuenta la **semántica** del texto. Para ello necesitamos modelos de redes neuronales más potentes, que veremos más adelante en esta sección.

## ✍️ Ejercicios: Representación del texto

Continúa tu aprendizaje con los siguientes cuadernos:

* [Representación del texto con PyTorch](TextRepresentationPyTorch.ipynb)
* [Representación del texto con TensorFlow](TextRepresentationTF.ipynb)

## Conclusión

Hasta ahora, hemos estudiado técnicas que pueden asignar un peso según la frecuencia a distintas palabras. Sin embargo, no pueden representar el significado ni el orden. Como dijo el famoso lingüista J. R. Firth en 1935: «El significado completo de una palabra siempre depende del contexto, y ningún estudio del significado que prescinda del contexto puede tomarse en serio». Más adelante en el curso aprenderemos a capturar información contextual del texto mediante el modelado del lenguaje.

## 🚀 Reto

Prueba otros ejercicios con bolsas de palabras y diferentes modelos de datos. Puede que te inspire esta [competición en Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Repaso y estudio autónomo

Practica tus habilidades con incrustaciones de texto y técnicas de bolsa de palabras en [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Tarea: cuadernos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->