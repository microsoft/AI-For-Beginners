# Modelado del lenguaje

Las incrustaciones semánticas, como Word2Vec y GloVe, son de hecho un primer paso hacia **el modelado del lenguaje** : la creación de modelos que de algún modo *comprenden* (o *representan*) la naturaleza del lenguaje.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/29)

La idea principal del modelado del lenguaje es entrenar los modelos con conjuntos de datos sin etiquetar, de manera no supervisada. Esto es importante porque disponemos de enormes cantidades de texto sin etiquetar, mientras que la cantidad de texto etiquetado siempre estaría limitada por el esfuerzo que podemos dedicar a etiquetarlo. A menudo, podemos crear modelos de lenguaje que puedan **predecir las palabras que faltan** en el texto, porque es fácil ocultar una palabra aleatoria del texto y usarla como muestra de entrenamiento.

## Entrenamiento de incrustaciones

En nuestros ejemplos anteriores, usamos incrustaciones semánticas preentrenadas, pero es interesante ver cómo se pueden entrenar esas incrustaciones. Hay varias ideas posibles que se pueden usar:

* **N-grama** modelado del lenguaje, en el que predecimos un token observando los N tokens anteriores (N-grama)
* **Bolsa continua de palabras** (CBoW), en el que predecimos el token del medio $W_0$ en una secuencia de tokens $W_{-N}$, ..., $W_N$.
* **Skip-gram**, en el que predecimos un conjunto de tokens vecinos {$W_{-N},\puntos suspensivos, W_{-1}, W_1,\puntos suspensivos, W_N$} a partir del token del medio $W_0$.

![imagen del artículo sobre cómo convertir palabras en vectores](../../../../../translated_images/es/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imagen de [este artículo](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Cuadernos de ejemplo: entrenamiento de un modelo CBoW

Continúa aprendiendo con los siguientes cuadernos:

* [Entrenamiento de Word2Vec CBoW con TensorFlow](CBoW-TF.ipynb)
* [Entrenamiento de Word2Vec CBoW con PyTorch](CBoW-PyTorch.ipynb)

## Entrenamiento de Word2Vec y FastText con Gensim

Después de escribir tu propio bucle de entrenamiento, prueba una biblioteca que se encargue del bucle por ti. [Entrenamiento de Word2Vec y FastText con Gensim](Embeddings-Gensim.ipynb), aportado originalmente por @pravin-python, entrena incrustaciones CBoW, skip-gram y FastText con AG News. Explora palabras similares, visualiza los vectores, los guarda y vuelve a cargarlos, y compara incrustaciones congeladas y ajustadas en un clasificador de noticias.

Usa Python 3.11 o 3.12 con Gensim 4.4.0. Instala los [requisitos](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) de este cuaderno en un entorno separado; el archivo mantiene NumPy 1.26.4 y SciPy 1.17.1 juntos. Las ejecuciones completas en CPU en Linux Docker el 2026-12-12 tardaron 143 segundos con Python 3.11.18 y 151 segundos con Python 3.12.16, usando un límite de cuatro CPU y la configuración predeterminada de datos y entrenamiento. Son mediciones, no límites de tiempo; en otras máquinas puede tardar más. El cuaderno explica cómo gestiona los artículos que no contienen palabras conocidas.

## Conclusión

En la lección anterior vimos que las incrustaciones de palabras funcionan como magia! Ahora sabemos que entrenar incrustaciones de palabras no es una tarea muy compleja y que, si es necesario, deberíamos poder entrenar nuestras propias incrustaciones de palabras para textos de un dominio específico. 

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Repaso y estudio autónomo

* [Tutorial oficial de PyTorch sobre modelado del lenguaje](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Tutorial oficial de TensorFlow sobre el entrenamiento de un modelo Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Consulta la [documentación de Word2Vec de Gensim](https://radimrehurek.com/gensim/models/word2vec.html) para ver los parámetros de entrenamiento de la biblioteca.

## 🚀 [Tarea: entrenar un modelo Skip-Gram](lab/README.md)

En el laboratorio, te proponemos modificar el código de esta lección para entrenar un modelo skip-gram en lugar de CBoW. [Lee los detalles](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->