# NER

Práctica de laboratorio del [plan de estudios de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarea

En esta práctica, debes entrenar un modelo de reconocimiento de entidades nombradas para términos médicos.

## El conjunto de datos

Para entrenar un modelo NER, necesitamos un conjunto de datos correctamente etiquetado con entidades médicas. [El conjunto de datos BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) contiene entidades etiquetadas de enfermedades y sustancias químicas extraídas de más de 1500 artículos. Puedes descargar el conjunto de datos después de registrarte en su sitio web.

El conjunto de datos BC5CDR tiene este aspecto:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

En este conjunto de datos, las dos primeras líneas contienen el título y el resumen del artículo; después aparecen entidades individuales, con sus posiciones inicial y final dentro del bloque formado por el título y el resumen. Además del tipo de entidad, se proporciona el ID de ontología de esta entidad dentro de alguna ontología médica.

Deberás escribir código Python para convertirlo al formato BIO.

## La red

El primer intento de NER puede hacerse usando una red LSTM, como en nuestro ejemplo que viste durante la lección. Sin embargo, en las tareas de NLP, la [arquitectura transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), y en concreto los [modelos de lenguaje BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) ofrecen resultados mucho mejores. Los modelos BERT preentrenados comprenden la estructura general de un idioma y pueden ajustarse para tareas específicas con conjuntos de datos y costos computacionales relativamente pequeños.

Como planeamos aplicar NER a un contexto médico, tiene sentido usar un modelo BERT entrenado con textos médicos. Microsoft Research publicó un modelo preentrenado llamado [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (anteriormente llamado *PubMedBERT*; consulta la [publicación](https://arxiv.org/abs/2007.15779)). Se preentrenó desde cero con resúmenes del repositorio [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

El *de facto* estándar para entrenar modelos transformer es la biblioteca [Hugging Face Transformers](https://huggingface.co/) . También contiene un repositorio de modelos preentrenados mantenidos por la comunidad, incluido BiomedBERT. Para cargar y usar este modelo, solo necesitamos un par de líneas de código:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Esto nos proporciona el `model` en sí, creado para la tarea de clasificación de tokens usando `classes` número de clases, así como el `tokenizer` objeto que puede dividir el texto de entrada en tokens. Deberás convertir el conjunto de datos al formato BIO teniendo en cuenta la tokenización de BiomedBERT. Puedes usar [este fragmento de código Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) como inspiración.

## Conclusión

Esta tarea se parece mucho a la tarea real que probablemente tendrás si quieres obtener más información a partir de grandes volúmenes de textos en lenguaje natural. En nuestro caso, podemos aplicar nuestro modelo entrenado al [conjunto de datos de artículos relacionados con la COVID-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) y ver qué información podemos obtener. [Esta publicación de blog](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) y [este artículo](https://www.mdpi.com/2504-2289/6/1/4) describen la investigación que se puede realizar sobre este corpus de artículos usando NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->