# Modelos de lenguaje grandes preentrenados

En todas nuestras tareas anteriores, entrenábamos una red neuronal para realizar una tarea específica usando un conjunto de datos etiquetado. Con los grandes modelos basados en transformadores, como BERT, usamos el modelado del lenguaje de forma autosupervisada para crear un modelo de lenguaje que luego se especializa en una tarea posterior específica mediante un entrenamiento adicional específico del dominio. Sin embargo, se ha demostrado que los grandes modelos de lenguaje también pueden resolver muchas tareas sin NINGÚN entrenamiento específico del dominio. Una familia de modelos capaz de hacerlo se llama **GPT**: Transformador generativo preentrenado.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Generación de texto y perplejidad

La idea de que una red neuronal pueda realizar tareas generales sin entrenamiento posterior se presenta en el artículo [Los modelos de lenguaje son aprendices multitarea no supervisados](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . La idea principal es que muchas otras tareas se pueden modelar mediante la **generación de texto**, porque comprender un texto significa, en esencia, ser capaz de producirlo. Como el modelo se entrena con una enorme cantidad de texto que abarca el conocimiento humano, también llega a conocer una gran variedad de temas.

> Comprender y ser capaz de producir texto también implica saber algo sobre el mundo que nos rodea. Las personas también aprenden leyendo en gran medida, y la red GPT es similar en este aspecto.

Las redes de generación de texto funcionan prediciendo la probabilidad de la siguiente palabra $$P(w_N)$$ Sin embargo, la probabilidad incondicional de la siguiente palabra es igual a la frecuencia de esa palabra en el corpus de texto. GPT puede darnos la **probabilidad condicional** de la siguiente palabra, dadas las anteriores: $$P(w_N | w_{n-1}, ..., w_0)$$

> Puedes leer más sobre probabilidades en nuestro [Plan de estudios de Ciencia de Datos para principiantes](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

La calidad de un modelo de generación de lenguaje se puede definir mediante la **perplejidad**. Es una métrica intrínseca que nos permite medir la calidad del modelo sin un conjunto de datos específico para una tarea. Se basa en la noción de *la probabilidad de una oración* : el modelo asigna una probabilidad alta a una oración que probablemente sea real ((es decir, el modelo no está **desconcertado** por ella), y asigna una probabilidad baja a oraciones que tienen menos sentido (p. ej., *¿Puede hacer qué?*). Cuando le damos a nuestro modelo oraciones de un corpus de texto real, esperamos que tengan una probabilidad alta y una **perplejidad**. baja. Matemáticamente, se define como la inversa normalizada de la probabilidad del conjunto de prueba:
$$
\mathrm{Perplejidad}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Puedes experimentar con la generación de texto usando [Write With Transformer, una demostración de Hugging Face que ejecuta los antiguos modelos GPT-2](https://transformer.huggingface.co/doc/gpt2-large)**. Es una demostración antigua, por lo que a veces puede ser lenta o no estar disponible. En este editor, empiezas a escribir tu texto y, al pulsar **[TAB]** te ofrecerá varias opciones para completarlo. Si son demasiado cortas o no te convencen, pulsa [TAB] de nuevo y tendrás más opciones, incluidos fragmentos de texto más largos.

## GPT es una familia

GPT no es un único modelo, sino una colección de modelos desarrollados y entrenados por [OpenAI](https://openai.com). 

Estos son tres ejemplos históricos. Muestran cómo creció la familia y no son recomendaciones de modelos para usar hoy:

| [GPT-2](https://openai.com/index/better-language-models/) (anunciado en 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (descrito en 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (presentado en 2023) |
| -- | -- | -- |
| Un gran modelo de lenguaje basado en transformadores, con 1.500 millones de parámetros, entrenado con un conjunto de datos de 8 millones de páginas web. | Un modelo de lenguaje autorregresivo (predice cada palabra siguiente a partir de las palabras anteriores) con 175.000 millones de parámetros. | Un modelo multimodal que acepta entradas de imágenes y texto y produce salidas de texto. Su informe técnico no revela el tamaño del modelo. |

Las cifras proceden del anuncio, el artículo y el informe enlazados. Como el informe de GPT-4 no indica su tamaño, considera que no está verificada ninguna cifra de parámetros que encuentres atribuida a GPT-4.

## Ejecutar un modelo localmente o llamar a una implementación alojada

Hay dos maneras de trabajar con un modelo de lenguaje:

* **Modelo local**: El modelo se ejecuta en tu propio equipo. El [cuaderno de ejemplo](GPT-PyTorch.ipynb) de esta lección sigue este enfoque: descarga [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), un pequeño modelo abierto (362 millones de parámetros, licencia Apache-2.0) que se ha entrenado para predecir la siguiente palabra de un texto, y lo ejecuta con la `transformers` biblioteca de Hugging Face. El GPT original de OpenAI, («GPT-1», 2018) es el punto de partida histórico, pero es demasiado pequeño para seguir las instrucciones del cuaderno. No necesitas una cuenta, una suscripción ni una clave de API de Azure.
* **Modelo alojado**: Un servicio en la nube ejecuta el modelo por ti. En Microsoft Foundry, creas una *implementación* (un punto de conexión de modelo con nombre) en tu propia suscripción de Azure y lo llamas por su nombre. Esta opción es voluntaria, requiere una suscripción de Azure y puede tener un costo. El servicio retira modelos según un [calendario de retirada publicado](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), así que puede que un modelo del que hayas leído en un artículo o un tutorial antiguo ya no esté disponible. Comprueba qué modelo y versión usa tu implementación y cuándo se retirará.

Opciones adicionales: ejecuta un modelo pequeño en tu equipo con [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)o prueba una implementación alojada con [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Ingeniería de prompts

Como GPT se ha entrenado con enormes volúmenes de datos para comprender el lenguaje y el código, proporciona resultados en respuesta a las entradas (prompts). Los prompts son entradas o consultas para GPT mediante las cuales se proporcionan instrucciones a los modelos sobre las tareas que deben completar. Para obtener el resultado deseado, necesitas el prompt más eficaz, lo que implica elegir las palabras, los formatos, las frases o incluso los símbolos adecuados. Este enfoque se llama [ingeniería de prompts](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Esta documentación](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) te ofrece más información sobre la ingeniería de prompts.

## ✍️ Cuaderno de ejemplo: [Experimentar con un modelo de estilo GPT](GPT-PyTorch.ipynb)

Continúa tu aprendizaje con los siguientes cuadernos:

* [Generación de texto con un modelo pequeño de estilo GPT y Hugging Face Transformers](GPT-PyTorch.ipynb)

## Conclusión

Los nuevos modelos generales de lenguaje preentrenados no solo modelan la estructura del lenguaje, sino que también contienen enormes cantidades de lenguaje natural. Por ello, pueden usarse eficazmente para resolver algunas tareas de NLP en contextos de cero o pocos ejemplos.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->