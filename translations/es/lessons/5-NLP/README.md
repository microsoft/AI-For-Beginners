# Procesamiento del lenguaje natural

![Resumen de tareas de PLN en un dibujo](../../../../translated_images/es/ai-nlp.b22dcb8ca4707cea.webp)

En esta sección, nos centraremos en el uso de redes neuronales para abordar tareas relacionadas con el **Procesamiento del lenguaje natural (PLN)**. Hay muchos problemas de PLN que queremos que las computadoras puedan resolver:

* **Clasificación de texto** es un problema de clasificación típico relacionado con secuencias de texto. Algunos ejemplos son clasificar los mensajes de correo electrónico como spam o no spam, o categorizar artículos como deportes, negocios, política, etc. Además, al desarrollar chatbots, a menudo necesitamos entender qué quiso decir un usuario; en este caso, se trata de **clasificación de intenciones**. A menudo, en la clasificación de intenciones tenemos que tratar con muchas categorías.
* **Análisis de sentimientos** identifica el sentimiento de un texto. Puede ser una tarea de clasificación (por ejemplo, positivo o negativo) o una tarea de regresión (que predice una puntuación continua). En el **análisis de sentimientos basado en aspectos** (ABSA), atribuimos sentimientos a distintos aspectos, por ejemplo: *En este restaurante, me gustó la comida, pero el ambiente era terrible*.
* **Reconocimiento de entidades nombradas** (NER) se refiere al problema de extraer determinadas entidades de un texto. Por ejemplo, quizá necesitemos entender que, en la frase *Necesito volar a París mañana* la palabra *mañana* se refiere a una FECHA, y *París* es una UBICACIÓN.  
* **Extracción de palabras clave** es similar al reconocimiento de entidades nombradas, pero necesitamos extraer automáticamente las palabras importantes para el significado de la oración, sin un preentrenamiento para tipos de entidades específicos.
* **Agrupamiento de textos** puede ser útil cuando queremos agrupar oraciones similares, por ejemplo, solicitudes parecidas en conversaciones de soporte técnico.
* **Respuesta a preguntas** se refiere a la capacidad de un modelo para responder una pregunta concreta. El modelo recibe como entradas un pasaje de texto y una pregunta, y debe proporcionar el lugar del texto donde se encuentra la respuesta a la pregunta (o, a veces, generar el texto de la respuesta).
* **Generación de texto** es la capacidad de un modelo para generar texto nuevo. Puede considerarse una tarea de clasificación que predice la siguiente letra/o palabra a partir de una *indicación de texto*. Los modelos avanzados de generación de texto, conocidos como modelos de lenguaje grandes (la familia GPT es un ejemplo; consulta la [lección 20](./20-LangModels/README.md)), pueden resolver otras tareas de PLN, como la clasificación, mediante una técnica llamada [programación mediante indicaciones](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) o [ingeniería de indicaciones](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Resumen de textos** es una técnica que permite que una computadora «lea» un texto extenso y lo resuma en unas pocas oraciones.
* **Traducción automática** puede considerarse una combinación de comprensión de texto en un idioma y generación de texto en otro.

Al principio, la mayoría de las tareas de PLN se resolvían mediante métodos tradicionales, como las gramáticas. Por ejemplo, en la traducción automática se usaban analizadores sintácticos para transformar la oración original en un árbol sintáctico; después se extraían estructuras semánticas de nivel superior para representar el significado de la oración y, a partir de ese significado y de la gramática del idioma de destino, se generaba el resultado. Hoy en día, muchas tareas de PLN se resuelven de manera más eficaz mediante redes neuronales.

> Muchos métodos clásicos de PLN están implementados en [Kit de herramientas de procesamiento del lenguaje natural (NLTK)](https://www.nltk.org) una biblioteca de Python. Hay un excelente [Libro de NLTK](https://www.nltk.org/book/) disponible en línea que explica cómo resolver distintas tareas de PLN con NLTK.

En nuestro curso, nos centraremos principalmente en el uso de redes neuronales para PLN y usaremos NLTK cuando sea necesario.

Ya hemos aprendido a usar redes neuronales para trabajar con datos tabulares e imágenes. La principal diferencia entre esos tipos de datos y el texto es que el texto es una secuencia de longitud variable, mientras que el tamaño de entrada de las imágenes se conoce de antemano. Las redes convolucionales pueden extraer patrones de los datos de entrada, pero los patrones del texto son más complejos. Por ejemplo, la negación puede estar separada del sujeto por un número arbitrario de palabras (por ej. *No me gustan las naranjas*, frente a *No me gustan esas naranjas grandes, coloridas y sabrosas*), y aun así debería interpretarse como un solo patrón. Por eso, para procesar el lenguaje, debemos introducir nuevos tipos de redes neuronales, como las *redes recurrentes* y los *transformers*.

## Instalar bibliotecas

Los requisitos de PyTorch (`requirements-pytorch.txt`) y los requisitos de TensorFlow (`requirements-tf.txt`) se actualizaron para los cuadernos actuales. En particular:

* Los cuadernos de PyTorch ya no usan `torchtext`, cuyo [desarrollo se ha detenido](https://docs.pytorch.org/text/stable/). Cargan datos y crean vocabularios con el pequeño `nlpdata.py` ayudante de la carpeta de cada lección, y los vectores GloVe del cuaderno de embeddings provienen de `gensim.downloader`.
* Los cuadernos de TensorFlow usan Keras 3 con las versiones fijadas en [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). El archivo no incluye Hugging Face Transformers: [Transformers v5 elimina el backend de TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), así que el cuaderno de transformers de TensorFlow crea su propio bloque transformer y no ajusta modelos BERT de Hugging Face; para eso, usa el cuaderno de PyTorch.
* `tensorflow_text` no tiene ruedas para Windows, así que solo se instala en Linux y macOS. Ninguno de los cuadernos de TensorFlow lo necesita.
* `tensorflow-datasets` importa `importlib_resources` pero solo lo declara para Python anterior a 3.9, así que tanto este archivo como los requisitos del curso lo incluyen. También fijan PyArrow 25.0.0 para mantener la compatibilidad con el entorno NumPy 1.26 del curso. Los requisitos de la raíz ahora usan la misma familia TensorFlow 2.21; los entornos antiguos de TensorFlow 2.17 pueden tener un conflicto con protobuf (consulta [troubleshoot.md](../../troubleshoot.md)).
* El cuaderno de reconocimiento de entidades nombradas de TensorFlow necesita el archivo `ner_dataset.csv` de [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), que debes descargar en la carpeta del cuaderno.

Usa un entorno aislado y comprueba las dependencias del cuaderno que elijas. Los dos marcos tienen requisitos distintos.

**EJECUCIÓN COMPLETA:** Los requisitos actuales de TensorFlow se instalaron junto con los requisitos del curso y de Binder en Docker para Linux, con Python 3.11.18 y 3.12.16, NumPy 1.26.4 y SciPy 1.13.1. Desde la raíz del repositorio, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` superó las ocho comprobaciones sin conexión, incluida la preparación de datos, la tokenización, el entrenamiento y el guardado del modelo.

**EJECUCIÓN DE HUMO:** Las versiones anteriores de estos requisitos se instalaron en Python 3.13, donde los seis cuadernos de TensorFlow Datasets y los siete cuadernos de PyTorch ejecutaron sus primeras seis celdas de código.

**NO EJECUTADO:** Los cuadernos de PLN no se volvieron a ejecutar por completo con la pila actualizada. Algunos descargan conjuntos de datos o modelos preentrenados (el cuaderno de embeddings descarga alrededor de 1,7 GB), lo que puede requerir bastante espacio en disco y acceso a la red.

> Puedes probar el PLN con TensorFlow en [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Notas sobre el código auxiliar de PyTorch

Los auxiliares de PyTorch reservan el índice 0 para el relleno y el índice 1 para las palabras desconocidas en el vocabulario del conjunto de datos. Si usas un vocabulario externo sin `<unk>`, proporciona un índice de `unk` para las palabras desconocidas y asegúrate de que el modelo tenga una fila de embeddings correspondiente. La pérdida por época indicada es el promedio ponderado por muestras de las pérdidas escalares de cada lote; las pérdidas sumadas se dividen por la cantidad de ejemplos. `encode` Advertencia sobre la GPU

## En esta sección, en algunos ejemplos entrenaremos modelos bastante grandes.

Usa una computadora con GPU
* **Es recomendable ejecutar los cuadernos en una computadora con GPU para reducir los tiempos de espera al trabajar con modelos grandes.**: Limitaciones de memoria de la GPU
* **La ejecución en una GPU puede provocar que te quedes sin memoria de GPU, especialmente al entrenar modelos grandes.**: Consumo de memoria de la GPU
* **La cantidad de memoria de GPU que se consume durante el entrenamiento depende de varios factores, incluido el tamaño del minib lote.**: Reducir al mínimo el tamaño del minib lote
* **Si tienes problemas de memoria de GPU, considera reducir el tamaño del minib lote en el código como posible solución.**: Liberación de memoria de GPU en TensorFlow
* **Es posible que las versiones antiguas de TensorFlow no liberen correctamente la memoria de GPU al entrenar varios modelos en un mismo kernel de Python. Para gestionar eficazmente el uso de la memoria de GPU, puedes configurar TensorFlow para que la asigne solo cuando sea necesario.**: Inclusión del código
* **Para configurar TensorFlow de modo que aumente la asignación de memoria de GPU solo cuando sea necesario, incluye el siguiente código en tus cuadernos:**: Si te interesa aprender sobre PLN desde la perspectiva del aprendizaje automático clásico, visita

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

esta serie de lecciones [En esta sección](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## En esta sección aprenderemos sobre:
Representar texto como tensores

* [Embeddings de palabras](13-TextRep/README.md)
* [Modelado del lenguaje](14-Embeddings/README.md)
* [Redes neuronales recurrentes](15-LanguageModeling/README.md)
* [Redes generativas](16-RNN/README.md)
* [Transformers](17-GenerativeNetworks/README.md)
* [Reconocimiento de entidades nombradas](18-Transformers/README.md)
* [Modelos de lenguaje grandes preentrenados](19-NER/README.md)
* [Modelos de lenguaje grandes preentrenados](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->