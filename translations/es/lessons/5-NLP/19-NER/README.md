# Reconocimiento de entidades nombradas

Hasta ahora, nos hemos centrado principalmente en una tarea de PLN: la clasificación. Sin embargo, también hay otras tareas de PLN que se pueden realizar con redes neuronales. Una de ellas es **[Reconocimiento de entidades nombradas](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), que consiste en reconocer entidades específicas dentro del texto, como lugares, nombres de personas, intervalos de fecha y hora, fórmulas químicas, etc.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Ejemplo de uso de NER

Supongamos que quieres desarrollar un chatbot de lenguaje natural, similar a un asistente de voz como Amazon Alexa. El funcionamiento de los chatbots inteligentes consiste en *entender* lo que quiere el usuario mediante la clasificación de texto de la frase de entrada. El resultado de esta clasificación es lo que se denomina **intención**, que determina qué debe hacer el chatbot.

<img alt="Bot NER" src="../../../../../translated_images/es/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Imagen del autor

Sin embargo, el usuario puede proporcionar algunos parámetros como parte de la frase. Por ejemplo, al preguntar por el clima, puede especificar una ubicación o una fecha. Un bot debería poder entender esas entidades y completar los campos de parámetros correspondientes antes de realizar la acción. Aquí es precisamente donde entra en juego NER.

> ✅ Otro ejemplo sería [analizar artículos científicos médicos](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Una de las principales cosas que debemos buscar son términos médicos específicos, como enfermedades y sustancias medicinales. Aunque probablemente se puedan extraer algunas enfermedades mediante una búsqueda de subcadenas, las entidades más complejas, como los compuestos químicos y los nombres de medicamentos, requieren un enfoque más complejo.

## NER como clasificación de tokens

Los modelos NER son, en esencia, **modelos de clasificación de tokens**, porque para cada uno de los tokens de entrada debemos decidir si pertenece o no a una entidad y, si pertenece, a qué clase de entidad.

Considera el siguiente título de artículo:

**Insuficiencia de la válvula tricúspide** y **carbonato de litio** **toxicidad** en un recién nacido.

Las entidades son:

* La insuficiencia de la válvula tricúspide es una enfermedad (`DIS`)
* El carbonato de litio es una sustancia química (`CHEM`)
* La toxicidad también es una enfermedad (`DIS`)

Observa que una entidad puede abarcar varios tokens. Y, como en este caso, debemos distinguir entre dos entidades consecutivas. Por ello, es habitual usar dos clases para cada entidad: una que indique el primer token de la entidad (a menudo se usa el `B-` prefijo para indicar el **p**rincipio)y otra para la continuación de una entidad (`I-`; para ello se usa la **i**ndicación de token interno). También usamos `O` como clase para representar todos los **o**tros tokens. Este etiquetado de tokens se denomina [etiquetado BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (o IOB). Al etiquetarlo, nuestro título quedaría así:

Token | Etiqueta
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Lectura y escritura de etiquetas BIO

El `B-` prefijo es lo que nos permite separar dos entidades del mismo tipo que aparecen una junto a la otra, porque una nueva `B-` etiqueta siempre inicia una entidad nueva. Veamos un ejemplo de propósito general con entidades de persona (`PER`), organización (`ORG`) y ubicación (`LOC`) :

Token | Etiqueta | Comentario
------|-----|--------
Angela | B-PER | aquí comienza una nueva entidad de persona
Merkel | I-PER | ...y continúa
visited | O | no forma parte de ninguna entidad
the | O |
United | B-ORG | aquí comienza una nueva organización
Nations | I-ORG | ...y continúa
in | O |
New | B-LOC | aquí comienza una nueva ubicación
York | I-LOC | ...y continúa
. | O |

Pasar de las etiquetas a las entidades es un bucle sencillo: inicia una entidad nueva en cada `B-X`y la amplía en cada `I-X` del mismo tipo; ciérrala `O` (o al llegar a la siguiente entidad). Un modelo puede producir una etiqueta interna huérfana `I-X`: una etiqueta interna sin una entidad previa de ese tipo. Al igual que en la evaluación predeterminada de `seqeval`, la tratamos como el comienzo de una entidad nueva, incluso cuando cambia el tipo de entidad:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Al ejecutarlo en la tabla anterior, se obtiene `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Para `["met", "Angela", "Merkel", "."]` con etiquetas `O I-PER I-PER O`, el decodificador devuelve `[("PER", "Angela Merkel")]`. Frente a las etiquetas de referencia, `O B-PER I-PER O`, `seqeval` da un F1 = 1.0: la entidad devuelta y la entidad evaluada coinciden. Si `I-ORG` va seguida de `I-PER`, inicia una organización en lugar de ampliar la entidad de persona.

El esquema descrito anteriormente a veces se denomina IOB2. También puedes encontrar *IOB1* (donde `B-` solo se usa para separar dos entidades adyacentes del mismo tipo) y *BIOES* (que añade `E-` para el **f**inal de una entidad y `S-` para las entidades de **u**n solo token). Las ideas son las mismas; solo asegúrate de usar un único esquema de forma coherente durante el entrenamiento y la evaluación.

Como necesitamos establecer una correspondencia uno a uno entre tokens y clases, podemos entrenar un modelo de red neuronal **de muchos a muchos** como el de esta imagen:

![Imagen que muestra patrones comunes de redes neuronales recurrentes.](../../../../../translated_images/es/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Imagen de [esta entrada de blog](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) de [Andrej Karpathy](http://karpathy.github.io/). Los modelos de clasificación de tokens NER corresponden a la arquitectura de red situada más a la derecha en esta imagen.*

## Entrenamiento de modelos NER

Como un modelo NER es, en esencia, un modelo de clasificación de tokens, podemos usar RNN que ya conocemos para esta tarea. En este caso, cada bloque de la red recurrente devuelve un ID de etiqueta. El [cuaderno de TensorFlow](NER-TF.ipynb) muestra cómo entrenar una LSTM para clasificar tokens.

### Ajuste fino de un transformador preentrenado

Las LSTM son un buen punto de partida, pero en la práctica la mayoría de los sistemas NER modernos ajustan un transformador preentrenado como [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (consulta las [lecciones anteriores](../18-Transformers/README.md)). El modelo preentrenado ya «conoce» mucho sobre el idioma, por lo que basta con un conjunto de datos etiquetados relativamente pequeño y una cantidad moderada de entrenamiento. La receta es:

1. Toma un modelo preentrenado y coloca una pequeña capa de clasificación encima de **cada** vector de salida del token (en la biblioteca [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) esto es `AutoModelForTokenClassification`). El número de clases de salida es `2 * (number of entity types) + 1`: una clase `B-` y una clase `I-` por cada tipo de entidad, más `O`.
2. Convierte el conjunto de datos en palabras con etiquetas BIO y tokenízalo con el tokenizador del modelo preentrenado (más información en la siguiente sección).
3. Entrena con la pérdida de entropía cruzada habitual, calculada para cada token, y usa una tasa de aprendizaje pequeña (alrededor de `2e-5` a `5e-5`) durante unas pocas épocas.
4. Evalúa el modelo con métricas a nivel de entidad (consulta más abajo) en un conjunto reservado y ejecútalo con tus propias frases.

### Tokens de subpalabra y alineación de etiquetas

Hay una complicación práctica. Los modelos Transformer no trabajan con palabras completas, sino con **tokens de subpalabra**: una palabra poco frecuente se divide en varias partes, y se añaden a la frase tokens especiales como `[CLS]` y `[SEP]` . Como resultado, el número de tokens deja de coincidir con el número de etiquetas a nivel de palabra! Por ejemplo, un tokenizador BERT de propósito general divide la palabra `Tricuspid` en `Tri`, `##cus` y `##pid` (el `##` prefijo indica la continuación de una palabra), así que debemos decidir qué hacer con la única etiqueta `B-DIS` que corresponde a esa palabra.

El tokenizador nos ayuda con esto: puede indicarnos de qué palabra original procede cada token (`word_ids()` en los tokenizadores de Hugging Face). La estrategia más habitual es:

* asignar la etiqueta de la palabra al **primer** token de subpalabra;
* asignar el valor especial `-100` a todos los demás tokens (tokens especiales y partes de continuación). Este es el valor que la pérdida de entropía cruzada de PyTorch ignora de forma predeterminada, así que esas posiciones no contribuyen a la pérdida de entrenamiento y se omiten durante la evaluación.

Token | Palabra | Etiqueta usada para el entrenamiento
------|------|------------------------
[CLS] | *(especial)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(especial)* | -100

Otra opción es etiquetar todas las partes de la palabra y cambiar `B-DIS` a `I-DIS` para las partes de continuación. Elijas lo que elijas, al hacer predicciones debes leer la etiqueta de la primera subpalabra como la etiqueta de toda la palabra. El [cuaderno de ejemplo](NER-PyTorch.ipynb) muestra cómo implementar esta alineación en la práctica.

## Evaluación de modelos NER

¿Cómo sabemos si un modelo NER es bueno? La primera idea es medir la **precisión de tokens**: : el porcentaje de tokens con la etiqueta correcta. Por desgracia, esta cifra puede ser muy engañosa, porque en la mayoría de los textos la gran mayoría de los tokens son `O` (en el popular conjunto de datos CoNLL-2003, más del 80 %). Un «modelo» que siempre devuelve `O` obtendría una precisión alta sin encontrar ninguna entidad!

Lo que realmente nos importa es si encontramos entidades **completas**. En la **evaluación a nivel de entidad** , una entidad predicha solo cuenta como correcta si tanto sus límites *como* su tipo coinciden exactamente con los de una entidad real de (referencia) . Entonces podemos contar:

* **Verdaderos positivos (TP)**: entidades predichas que coinciden exactamente con una entidad de referencia;
* **Falsos positivos (FP)**: entidades predichas que no coinciden con ninguna entidad de referencia;
* **Falsos negativos (FN)**: entidades de referencia que el modelo no detectó.

A partir de ellas calculamos la **precisión** = TP / (TP + FP) (cuántas de las entidades encontradas son correctas), **exhaustividad** = TP / (TP + FN) (cuántas de las entidades reales se encontraron), y la **F1**, , que es su media armónica: 2 × * precisión * × exhaustividad / (precisión + exhaustividad).

Veamos cómo funciona con una frase corta:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Referencia | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Predicción | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

El modelo acierta 7 de 9 tokens (78 % de precisión de tokens). Las entidades de referencia son `Barack Obama` (PER), `Honolulu` (LOC) y `Hawaii` (LOC). El modelo encontró `Obama` (PER), `Honolulu` y `Hawaii`. Solo las dos últimas coincidencias son exactas, así que TP = 2, FP = 1 (`Obama`, límite incorrecto), FN = 1 (`Barack Obama`), y precisión = exhaustividad = F1 = 2/3 ≈ 0,67. Un límite ligeramente incorrecto cuenta como una omisión completa, por lo que las puntuaciones a nivel de entidad suelen ser inferiores a la precisión de tokens y mucho más honestas.

No necesitas implementarlo por tu cuenta: la [`seqeval`](https://github.com/chakki-works/seqeval) biblioteca calcula la precisión, la exhaustividad y la F1 a nivel de entidad a partir de listas de etiquetas BIO, tanto para cada tipo de entidad como en general:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Si tienes varios tipos de entidades, puedes promediar las puntuaciones de cada tipo de distintas maneras (*el* promedio micro cuenta todas las entidades en conjunto; *el* promedio macro asigna el mismo peso a cada tipo). ¿Cuál consultarías si un tipo de entidad poco frecuente fuera especialmente importante para tu aplicación?

## ✍️ Cuadernos de ejemplo: NER

Continúa aprendiendo en los siguientes cuadernos:

* [NER con TensorFlow](NER-TF.ipynb)
* [NER con PyTorch y Transformers](NER-PyTorch.ipynb) - ajuste fino de un pequeño transformador preentrenado (DistilBERT) en un subconjunto de CoNLL-2003

Para el notebook de PyTorch, usa Python 3.11 o 3.12 en un entorno separado de las lecciones de TensorFlow. Desde esta carpeta, crea un entorno con `python -m venv .venv` (comprueba `python --version` primero). Instala los paquetes de la lección con el comando correspondiente a tu sistema operativo:

| Sistema operativo | Comando de instalación |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS o Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Abre el notebook en VS Code o en tu instalación actual de Jupyter y selecciona el kernel de este `.venv` entorno. Mantén el directorio de trabajo del notebook en la carpeta de esta lección. La primera celda del notebook también ejecuta `%pip install -r requirements.txt`; no hay instalaciones ocultas ni versiones sin fijar. Se necesita acceso a Internet para descargar inicialmente los paquetes, el conjunto de datos y el modelo. El experimento predeterminado usa 2.000 oraciones de entrenamiento durante 3 épocas y 500 oraciones para cada uno de los conjuntos de validación y prueba.

Esta lección fija NumPy 2 y PyArrow juntos porque las versiones actuales de PyArrow necesitan NumPy 2. No instales esta combinación sobre el entorno de Gensim del curso, que necesita NumPy 1.

**EXECUTED-FULL, 2026-12-12:** las 17 celdas de código se ejecutaron con la configuración predeterminada en Linux Docker sobre una CPU, usando Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 y PyArrow 26.0.1. El notebook tardó 630,29 segundos (unos 10,5 minutos), con dos subprocesos de cálculo y un límite de cuatro CPU para el contenedor. La precisión de las entidades en validación/la exhaustividad/y la puntuación F1 fueron 0.860/0.868/0.864; la puntuación F1 de las entidades en la prueba fue 0.829. La exactitud de los tokens en validación fue del 97,7 %, frente al 83,6 % de predecir siempre `O`. Estos son los resultados de una ejecución con una semilla fija; no son puntuaciones garantizadas ni un benchmark de hardware. El ejemplo con una oración personalizada todavía clasifica erróneamente `Eiffel Tower` como una organización.

Desde la raíz del repositorio, ejecuta las pruebas de regresión del decodificador con `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** las cuatro pruebas se aprobaron en el mismo entorno, comprobando tanto el fragmento de código de esta lección como el notebook frente a `seqeval`. Para repetir la ejecución completa del notebook con una copia ejecutada y un informe JSON, usa el [arnés del notebook](../../../etc/notebook-tests/README.md); sus dependencias de ejecución son independientes de los requisitos de esta lección. El entrenamiento nativo en Windows, macOS y GPU **NOT RUN**: esta comprobación se realizó únicamente en Linux Docker con CPU. El notebook de TensorFlow y las variantes opcionales del desafío no se modificaron ni se volvieron a ejecutar.

**Comprobación del modelo de pesos abiertos, 2026-12-12.** Tanto el modelo como el tokenizador se cargan `distilbert/distilbert-base-cased` en la revisión `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, usando pesos safetensors. La [tarjeta del modelo fijada por el editor](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) y la [documentación actual de Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) describen la compatibilidad con la clasificación de tokens. El editor no proporciona fechas de obsolescencia ni de retirada, por lo que las fechas del ciclo de vida y la disponibilidad durante seis meses están **UNVERIFIED**. Este es un ejercicio local, no una aprobación del ciclo de vida de un modelo alojado. La revisión del conjunto de datos también está fijada en `3a0c0677d3177b6122fceed3239dda7a5de6a514`; consulta su [tarjeta del conjunto de datos y licencia](https://huggingface.co/datasets/tomaarsen/conll2003) antes de otros usos.

> **El conjunto de datos.** `NER-TF.ipynb` se entrena con el conjunto de datos de Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). El archivo `ner_dataset.csv` no está en este repositorio: descárgalo de Kaggle y colócalo junto al notebook antes de ejecutarlo.

## Conclusión

Un modelo NER es un **modelo de clasificación de tokens**, lo que significa que se puede usar para realizar la clasificación de tokens. Esta es una tarea muy común en el PLN, que ayuda a reconocer entidades específicas en el texto, como lugares, nombres, fechas y más.

## 🚀 Desafío

Completa la tarea vinculada a continuación para entrenar un modelo de reconocimiento de entidades nombradas para términos médicos y, luego, pruébalo con otro conjunto de datos.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Repaso y estudio autónomo

Lee el artículo del blog [La sorprendente eficacia de las redes neuronales recurrentes](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) y sigue la sección Lecturas adicionales de ese artículo para ampliar tus conocimientos.

## [Tarea](lab/README.md)

En la tarea de esta lección, tendrás que entrenar un modelo de reconocimiento de entidades médicas. Puedes empezar entrenando un modelo LSTM como se describe en esta lección y luego continuar con el modelo transformador BERT. Lee [las instrucciones](lab/README.md) para obtener todos los detalles.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->