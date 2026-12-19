# Incrustaciones

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Al entrenar clasificadores basados en BoW o TF/IDF, trabajábamos con vectores de bolsa de palabras de alta dimensionalidad y longitud `vocab_size`, y convertíamos explícitamente vectores de representación posicional de baja dimensionalidad en representaciones dispersas one-hot. Sin embargo, esta representación one-hot no es eficiente en cuanto al uso de memoria. Además, cada palabra se trata de forma independiente, es decir, los vectores codificados one-hot no expresan ninguna similitud semántica entre palabras.

La idea de **la incrustación** es representar las palabras mediante vectores densos de menor dimensionalidad que, de algún modo, reflejen el significado semántico de una palabra. Más adelante veremos cómo crear incrustaciones de palabras con significado, pero por ahora pensemos en las incrustaciones simplemente como una forma de reducir la dimensionalidad de un vector de palabras.

Así pues, la capa de incrustación tomaría una palabra como entrada y produciría un vector de salida de `embedding_size`. En cierto sentido, es muy similar a una `Linear` capa, pero en lugar de tomar un vector codificado one-hot, podrá tomar un número de palabra como entrada, lo que nos permitirá evitar crear grandes vectores codificados one-hot.

Al usar una capa de incrustación como primera capa de nuestra red clasificadora, podemos pasar de una bolsa de palabras a un modelo de **bolsa de incrustaciones** , en el que primero convertimos cada palabra del texto en su incrustación correspondiente y luego calculamos alguna función agregada sobre todas esas incrustaciones, como `sum`, `average` o `max`.  

![Imagen de un clasificador con incrustaciones para cinco palabras de una secuencia.](../../../../../translated_images/es/embedding-classifier-example.b77f021a7ee67eee.webp)

> Imagen del autor

## ✍️ Ejercicios: incrustaciones

Continúa aprendiendo con los siguientes cuadernos:
* [Incrustaciones con PyTorch](EmbeddingsPyTorch.ipynb)
* [Incrustaciones con TensorFlow](EmbeddingsTF.ipynb)

## Incrustaciones semánticas: Word2Vec

Sin embargo, aunque la capa de incrustación aprendía a asignar palabras a representaciones vectoriales, esta representación no necesariamente tenía mucho significado semántico. Sería conveniente aprender una representación vectorial en la que las palabras similares o los sinónimos correspondieran a vectores cercanos entre sí según alguna distancia vectorial ((por ejemplo, la distancia euclidiana)).

Para hacerlo, tenemos que preentrenar nuestro modelo de incrustaciones con una gran colección de textos de una forma específica. Una manera de entrenar incrustaciones semánticas se llama [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Se basa en dos arquitecturas principales que se utilizan para producir una representación distribuida de las palabras:

 - **Bolsa continua de palabras** (CBoW) — en esta arquitectura, entrenamos el modelo para predecir una palabra a partir del contexto que la rodea. Dado el n-grama $(W_{-2},W_{-1},W_0,W_1,W_2)$, el objetivo del modelo es predecir $W_0$ a partir de $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** invierte la tarea de CBoW: usa la palabra actual para predecir las palabras del contexto que la rodea.

CBoW es más rápido, mientras que skip-gram es más lento, pero representa mejor las palabras poco frecuentes.

![Imagen que muestra los algoritmos CBoW y Skip-Gram para convertir palabras en vectores.](../../../../../translated_images/es/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imagen tomada de [este artículo](https://arxiv.org/pdf/1301.3781.pdf)

Las incrustaciones preentrenadas de Word2Vec (así como otros modelos similares, como GloVe,) también pueden usarse en lugar de una capa de incrustación en redes neuronales. Sin embargo, debemos tener en cuenta los vocabularios, porque es probable que el vocabulario utilizado para preentrenar Word2Vec/GloVe sea distinto del vocabulario de nuestro corpus de texto. Consulta los cuadernos anteriores para ver cómo resolver este problema.

## Incrustaciones contextuales

Una limitación importante de las representaciones tradicionales de incrustaciones preentrenadas, como Word2Vec, es el problema de la desambiguación del sentido de las palabras. Aunque las incrustaciones preentrenadas pueden captar parte del significado de las palabras en contexto, cada posible significado de una palabra se codifica en la misma incrustación. Esto puede causar problemas en los modelos posteriores, ya que muchas palabras, como «play», tienen significados distintos según el contexto en el que se usan.

Por ejemplo, la palabra «play» tiene significados bastante distintos en estas dos oraciones:

- Fui a ver una **obra** en el teatro.
- John quiere **jugar** con sus amigos.

Las incrustaciones preentrenadas anteriores representan ambos significados de la palabra «play» con la misma incrustación. Para superar esta limitación, necesitamos crear incrustaciones basadas en el **modelo de lenguaje**, que se entrena con un gran corpus de texto y *sabe* cómo se pueden combinar las palabras en distintos contextos. Las incrustaciones contextuales quedan fuera del alcance de este tutorial, pero volveremos a hablar de ellas cuando tratemos los modelos de lenguaje más adelante en el curso.

## Conclusión

En esta lección, descubriste cómo crear y usar capas de incrustación en TensorFlow y PyTorch para reflejar mejor el significado semántico de las palabras.

## 🚀 Desafío

Word2Vec se ha utilizado en algunas aplicaciones interesantes, como la generación de letras de canciones y poesía. Echa un vistazo a [este artículo](https://www.politetype.com/blog/word2vec-color-poems) en el que se explica cómo el autor utilizó Word2Vec para generar poesía. Mira también [este video de Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) para descubrir otra explicación de esta técnica. Después, prueba a aplicar estas técnicas a tu propio corpus de texto, quizá obtenido de Kaggle.

## Extra opcional: compara incrustaciones en tu propio equipo

Si quieres comparar un modelo moderno de incrustaciones con una simple bolsa de palabras, prueba el laboratorio opcional [Comparar incrustaciones con un modelo local](../../X-Extras/X4-Embeddings/README.md) . Ejecuta un modelo pequeño con Foundry Local en tu propio equipo, no requiere cuenta ni clave y solo descarga unos 495 MB si das tu consentimiento. Ningún otro contenido del curso depende de él.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Repaso y estudio autónomo

Lee este artículo sobre Word2Vec: [Estimación eficiente de representaciones de palabras en el espacio vectorial](https://arxiv.org/pdf/1301.3781.pdf)

## [Tarea: cuadernos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->