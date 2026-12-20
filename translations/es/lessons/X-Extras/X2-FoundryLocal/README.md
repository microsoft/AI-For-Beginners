# Ejecuta un modelo de lenguaje pequeño en tu propio equipo con Foundry Local

Te damos la bienvenida! Este complemento opcional te muestra cómo ejecutar un **modelo de lenguaje** (un programa que lee texto y escribe texto) completamente **en tu propio equipo**. La ruta obligatoria no requiere cuenta, clave ni pago, y no se descarga ningún modelo hasta que aceptes.

Le asignarás al modelo dos tareas pequeñas. Primero, clasifica 20 preguntas inventadas de apoyo a cursos en cinco etiquetas, y tú **evalúas** sus respuestas con reglas sencillas de Python. Después, responde una pregunta mediante una pequeña función de consulta de solo lectura (una **herramienta**) que indica qué lección trata un tema. Un modelo muy pequeño comete muchos errores, y ese es el objetivo de esta lección: medirás los errores, leerás algunos manualmente y decidirás hasta qué punto puedes confiar en el modelo.

Ninguna de las otras lecciones depende de esta, así que puedes omitirla ahora y volver cuando quieras.

## Qué aprenderás

* Qué es Foundry Local y cómo ejecutar un modelo con su SDK de Python
* Cómo consultar los datos de un modelo (tamaño, licencia, dispositivo) *antes* de aceptar su descarga
* Cómo enviar un mensaje de chat y leer la respuesta, el recuento de tokens y los tiempos
* Cómo evaluar un modelo con 20 preguntas etiquetadas y por qué una puntuación necesita su *denominador* («6 de 20», no solo un porcentaje)
* Cómo revisar manualmente una respuesta incorrecta y decidir si se trata de un error del modelo, una etiqueta discutible o un problema del evaluador
* Cómo puede un modelo llamar a una herramienta de forma segura: comprobar los argumentos, ejecutar una función de solo lectura y enviar el resultado de vuelta

## ¿Qué es Foundry Local?

**Foundry Local** es un entorno de ejecución de Microsoft para ejecutar modelos de IA en tu propio dispositivo. Proporciona un **SDK** (kit de desarrollo de software: un paquete que permite que tu código lo utilice), un catálogo de modelos preparados para computadoras de uso cotidiano y el uso automático de tu hardware, con la CPU como alternativa. Cada modelo puede tener varias *variantes*. Una variante es una compilación de un modelo para un tipo de hardware: el procesador (CPU), una tarjeta gráfica (GPU) o una unidad de procesamiento neuronal (NPU). En esta lección siempre se solicita la variante para CPU, para que todos los estudiantes ejecuten el mismo tipo de modelo.

Con el SDK, el modelo se ejecuta **dentro de tu propio programa de Python**, así que no tienes que iniciar un servidor aparte. Foundry Local también cuenta con una herramienta de línea de comandos (que aún está en vista previa) y un servidor web local opcional. Esta lección no utiliza ninguno de los dos.

¿Es privado? La documentación de Microsoft indica que las instrucciones y las respuestas se procesan en el dispositivo, y que Foundry Local puede usar la red para descargar modelos y componentes, así como para diagnósticos opcionales. No necesita una suscripción de Azure. Ejecutarlo localmente mantiene tu texto en el equipo, pero no hace que un modelo sea correcto o inocuo, así que lee la sección Uso responsable antes de utilizar un modelo con algo real.

Algunos términos que se usan en esta lección:

| Término | Qué significa aquí |
|---|---|
| modelo | el archivo grande de números que convierte tu texto en una respuesta |
| alias | el nombre corto de un modelo en el catálogo, como `qwen2.5-0.5b` (el `0.5b` significa aproximadamente quinientos millones de números ajustables, una cantidad minúscula en comparación con los modelos que sustentan los servicios de chat alojados) |
| token | un fragmento pequeño de texto, aproximadamente una palabra corta o parte de una palabra |
| etiqueta correcta | la respuesta que decidimos que era correcta *antes de que* ningún modelo viera la pregunta |
| denominador | el total sobre el que se calcula una puntuación: en «6 de 20», el denominador es 20 |
| herramienta | una función común que el modelo puede *pedir* a tu código que ejecute |

## Antes de empezar

| Qué necesitas | Detalles |
|---|---|
| Python | de 3.11 a 3.14, el rango que declara el SDK fijado. Probamos la lección con el modelo real en Python 3.13.14 y las pruebas unitarias en todas las versiones del rango (consulta [Qué probamos y qué no](#what-we-tested-and-what-we-did-not)) |
| Espacio en disco | unos 300 MB para los paquetes de Python, más 822 MB para el modelo que probamos, una vez que aceptes descargarlo |
| Memoria | en nuestras pruebas, el script utilizó alrededor de 1,6 GB en su punto máximo |
| Tiempo | reserva unos minutos. En nuestras pruebas, el SDK tardó entre 20 y 36 segundos en iniciarse y la lección completa tardó 97 segundos (nuestra ejecución más rápida del script) y hasta 213 segundos (la ejecución del cuaderno) en un equipo ocupado |
| Cuenta, clave o pago | ninguno |
| Probado en | una computadora portátil con Windows 11 x64, con el modelo ejecutándose en la CPU (consulta Diferencias entre plataformas) |

Si aún no has configurado Python para el curso, empieza con [Cómo ejecutar el código](../../0-course-setup/how-to-run.md).

## Instalación

Abre una terminal en esta carpeta (`lessons/X-Extras/X2-FoundryLocal`) y crea un **entorno virtual**. Es una carpeta privada para los paquetes, de modo que esta lección no modifique tus otros entornos de Python.

En Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

En macOS o Linux (probamos únicamente los comandos de Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` debe mostrar una versión entre 3.11 y 3.14. Si utilizas en su lugar el entorno conda del curso, ejecútalo `python --version` allí primero, porque este SDK no se instala en versiones anteriores o posteriores. `pip install -r requirements.txt` luego instala el SDK y lo que necesita; este es el único paso de instalación. No tienes que instalar la herramienta de línea de comandos de Foundry Local.

El script no necesita nada más. Para ejecutar el **cuaderno** desde un entorno virtual nuevo, ese entorno también necesita un kernel para cuadernos: ejecútalo `pip install ipykernel` ahí (ejecutamos el cuaderno con `ipykernel` 7.4.0)o usa el entorno conda del curso, que ya lo incluye.

### ¿Por qué esta versión exacta del SDK?

`requirements.txt` contiene una línea: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** fija deliberadamente una versión. Elegimos la versión más reciente que superó nuestras comprobaciones, que no es la versión más reciente disponible: el 2026-12-11, la versión más reciente en el índice de paquetes que usamos era la 2.5.0. En una pequeña prueba de herramientas que no forma parte de esta carpeta (una herramienta del tiempo y luego una segunda solicitud que envía de vuelta el resultado de la herramienta), la versión 2.4.1 utilizó el resultado en su respuesta, pero la 2.5.0 hizo la misma llamada a la herramienta y luego respondió «Lo siento, pero no puedo ayudar con esa solicitud». Ejecutamos esa prueba con la versión 2.4.1 y con la 2.5.0 el 2026-12-11. En comprobaciones anteriores, las versiones 2.2.1, 2.3.0, 2.3.1 y 2.4.0 también dieron una respuesta correcta, y no las volvimos a probar. El chat normal funcionó con la versión 2.5.0. La prueba utilizó un modelo muy pequeño, así que no podemos decir si afecta a modelos más grandes, y no ejecutamos el script de esta lección con la versión 2.5.0. Fijamos la versión 2.4.1. Si más adelante quieres usar un SDK más reciente, vuelve a ejecutar las pruebas unitarias y el paso de la herramienta antes de confiar en él.
* **`; python_version < "3.15"`** es un *marcador*. Indica a pip que use esta línea solo con versiones de Python anteriores a la 3.15, porque los metadatos del SDK indican que admite Python de la 3.11 a la 3.14. En Python 3.15, pip muestra `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` y no instala nada; entonces el script se detiene con un mensaje claro (consulta Solución de problemas).
* El paquete se llama **`foundry-local-sdk`**. Un paquete llamado `foundry-local` (sin `-sdk`) no es este SDK, así que no lo instales.

### Comprueba la instalación (No se descarga ningún modelo)

```powershell
python foundry_local_labeller.py --list
```

Esto inicia Foundry Local, muestra los modelos que puede utilizar esta lección y no descarga ninguno. En nuestras pruebas, el primer inicio tardó entre 20 y 36 segundos. La lista se limita deliberadamente: la licencia del modelo debe indicar `apache-2.0` o `mit`y debe tener una variante para CPU y ser un modelo de texto para chat o programación.

*Ejemplo de ejecución del 2026-12-11: computadora portátil con Windows 11 x64, Python 3.13.14, SDK 2.4.1 (fragmento: tres líneas de la salida real del `--list` comando, con las otras filas omitidas):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Cada fila muestra el alias, el tamaño de la descarga, si el SDK encontró el modelo en la carpeta que buscó (`downloaded`)y si el catálogo indica que el modelo admite llamadas a herramientas. Esta última información es lo que afirma el editor, no una prueba; por eso la lección lo comprueba con una interacción completa real en la sección «Deja que el modelo llame a una herramienta». Solo probamos `qwen2.5-0.5b`. Las otras filas están ahí para que puedas ver qué ofrece tu propio catálogo.

Aquí `downloaded=no` se mostró aunque el modelo ya estaba en esa computadora, porque no le habíamos indicado al script dónde estaban los modelos. «Mira antes de descargar» y Solución de problemas explican por qué.

## Mira antes de descargar

Un modelo es un archivo grande, así que una lección nunca debería descargarlo a tus espaldas. Esta lección nunca lo hace. Si falta el modelo, el script primero muestra los datos y se detiene; solo lo descarga si añades `--consent-download` (en el cuaderno, si cambias `I_CONSENT_TO_DOWNLOAD` a `True`).

| Situación | Qué ocurre |
|---|---|
| El modelo ya está en tu computadora | No hay nada que descargar y la lección continúa |
| Falta el modelo y no diste tu consentimiento | El script muestra los datos, indica que no se descargó nada y se detiene con el código de salida 2 |
| Falta el modelo y añadiste `--consent-download` | El script lo descarga, mostrando una línea por cada 10 %, y continúa |

Los datos son el alias, la variante exacta, el dispositivo, el tamaño de la descarga, la licencia y la carpeta donde se guardarían los archivos. Esto es lo que vimos en una computadora cuya carpeta de modelos predeterminada del SDK estaba vacía:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Ejemplo de ejecución del 2026-12-11: computadora portátil con Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (salida real, código de salida 2, no se descargó nada):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Lee estos datos antes de aceptar. Comprueba que tienes espacio en disco y una conexión que te parezca adecuada, y lee la licencia del modelo. La licencia indicada es lo que afirma el editor, así que lee la licencia real antes de crear algo con el modelo. Para aceptar:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

No ejecutamos la descarga en sí, porque el modelo ya estaba en la computadora que usamos, así que no hay una salida de descarga real que mostrar. La lógica de decisión se cubre con las pruebas unitarias, que utilizan un modelo ficticio.

Si ya descargaste modelos con la herramienta de línea de comandos de Foundry Local, es posible que el SDK busque en una carpeta distinta de la que utilizó la herramienta. En nuestra computadora así fue: el SDK indicó `cached: False` hasta que añadimos `--cache-dir <folder with your downloaded models>`. La herramienta de línea de comandos muestra su `foundry cache location` .

## ✍️ Ejemplo: [Etiquetar preguntas y llamar a una herramienta con Foundry Local](X2-FoundryLocal.ipynb)

Abre el [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) cuaderno y ejecútalo celda por celda. Selecciona el kernel (el entorno de Python) en el que ejecutaste `pip install -r requirements.txt`. El cuaderno explica cada paso a medida que avanzas e incluye la salida de una ejecución real guardada, para que puedas comparar tus resultados. No se descarga ningún modelo a menos que cambies `I_CONSENT_TO_DOWNLOAD`.

¿Prefieres una terminal? Ejecuta la misma lección como script desde esta carpeta:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Opción | Qué hace |
|---|---|
| `--alias` | El alias del modelo que se usará. Es obligatorio y no tiene valor predeterminado. `qwen2.5-0.5b` es el alias que *probamos*, no una recomendación |
| `--list` | Muestra los modelos que puede utilizar esta lección y luego se detiene |
| `--cache-dir` | La carpeta que contiene los modelos descargados. Omítela para usar la carpeta predeterminada del SDK |
| `--consent-download` | Acepta descargar el modelo si falta |
| `--system-prompt-file` | Utiliza tu propia instrucción de sistema, desde un archivo de texto, en lugar de la instrucción integrada |
| `--limit N` | Utiliza solo las primeras N preguntas. La puntuación usa entonces N como denominador |
| `--skip-tool` | Omite la interacción completa con la herramienta |
| `--results-json` | Escribe las respuestas sin procesar, los tiempos y la puntuación en un archivo JSON |
| `--questions` | Usa otro archivo de preguntas etiquetadas |

El script termina con el código 0 si finaliza, con 1 si algo falla y con 2 si omite la ejecución (por ejemplo, un alias que no está en el catálogo o un modelo que no está descargado y para el que no se ha dado consentimiento).

`qwen2.5-0.5b` es un modelo muy pequeño de una familia anterior. Puede que un modelo pequeño más reciente funcione mejor, pero no probamos ningún otro modelo, y cada modelo nuevo requeriría su propia decisión de descarga y sus propias comprobaciones.

Los resultados que se muestran a continuación provienen de nuestras ejecuciones del script y del cuaderno. Todos son reales y no se editaron, salvo cuando un bloque indica «fragmento».

> **Ejecución de ejemplo del 2026-12-11, en un portátil con Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB de memoria; el modelo se ejecutó en la CPU, compartida con otros programas y ocupada en ese momento), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** El modelo ya estaba en este equipo y lo señalamos `--cache-dir` . Tus tiempos serán distintos.

## Una sola finalización de chat

Una **finalización de chat** consiste en una pregunta y una respuesta. El script carga el modelo en la memoria (9,2 segundos en la ejecución del cuaderno) y le pide que explique un perceptrón en una frase, limitando la respuesta a 80 tokens para que un ordenador lento no tenga que esperar un ensayo largo.

*Ejecución de ejemplo del 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (ejecución del script, fragmento):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

En qué fijarse:

* La respuesta se interrumpe a mitad de una frase. `finish: length` indica que el límite de 80 tokens la terminó, no el modelo. `finish: stop` significaría que el modelo terminó por sí solo.
* Pedimos *una* frase y obtuvimos varias. Los modelos pequeños suelen ignorar las instrucciones de extensión.
* La fluidez no es lo mismo que la corrección. «Clasificación binaria» significa dos clases, pero la respuesta dice «dos o más grupos». Un texto fluido puede ocultar un error, por eso el resto de la lección puntúa las respuestas en vez de confiar en cómo suenan.
* La temperatura es 0, lo que significa que el modelo siempre elige el siguiente token más probable, así que la misma pregunta debería producir la misma respuesta. Eso hace que los resultados sean *reproducibles*. Pero no hace que sean correctos.

## Etiquetar las preguntas y puntuar las respuestas

`support_questions.json` contiene 20 **inventadas** preguntas que un alumno podría enviar a este curso, sin datos reales de alumnos. Cada una tiene una etiqueta de referencia. Hay cinco etiquetas (`setup`, `notebook`, `concept`, `ethics` y `other`) y cuatro preguntas por etiqueta. Un programa que siempre adivinara la etiqueta *misma* acertaría 4 de 20, y el azar también acertaría una de cada cinco en promedio (una de cada cinco). Ese es el resultado que el modelo debe superar para demostrar que sirve de algo.

La **instrucción del sistema** es la instrucción que el modelo lee antes de cada pregunta. Esta es la que viene integrada:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Cada pregunta se envía al modelo como `Question: <the question>` seguido de `Label:`, en una sesión de chat nueva, para que una pregunta nunca vea otra. Cada respuesta se limita a 16 tokens.

Los modelos no siempre responden con una sola palabra limpia, así que el evaluador es estricto y sencillo. `normalise_answer` elimina los espacios de ambos extremos, convierte la respuesta a minúsculas y conserva su **primera secuencia de letras**. Así, `Setup.` y `**Setup**` se convierten en `setup`, y `I think this is about ethics` se convierte en `i`, que no es una etiqueta. Una respuesta vacía o que no sea una de las cinco etiquetas cuenta como **inválida**. Es incorrecta y sigue contando en el total de 20. Puedes no estar de acuerdo con esta regla. Es una regla que *nosotros* escribimos, y una regla distinta daría una puntuación distinta.

`score_labels` compara las respuestas normalizadas con las etiquetas de referencia. Devuelve el número de aciertos, el total (el denominador), el número de respuestas inválidas y una **tabla de confusión**: con una fila por etiqueta de referencia y una columna por respuesta, de modo que las respuestas correctas queden en la diagonal. No muestra ningún porcentaje, porque un porcentaje de 20 preguntas parece más preciso de lo que es.

*Ejecución de ejemplo del 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (ejecución del script con la instrucción integrada, fragmento):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Cómo interpretar esto:

* El modelo acertó **6 de 20** preguntas, frente a 4 de 20 si siempre se adivinara una misma etiqueta. Dos preguntas más es **no** una prueba de que sea un buen clasificador, y con solo 20 preguntas una o dos respuestas pueden cambiar el resultado.
* El modelo **nunca** respondió `concept` ni `other`. Respondió `notebook` 8 veces y `ethics` 7 veces, así que 15 de las 20 respuestas usaron solo esas dos palabras.
* 3 de las 20 respuestas fueron **inválidas**: `activation`, `convolutions` y `language` son palabras copiadas de la pregunta, no etiquetas.
* Las respuestas son breves (37 tokens de finalización para las 20 respuestas), pero la instrucción y la pregunta se vuelven a enviar en cada llamada. De ahí vienen los 2636 tokens de instrucción.
* Los tiempos corresponden a un ordenador compartido y ocupado. Las mismas 20 preguntas tardaron 70,21 segundos en esta ejecución del script y 84,74 segundos en la ejecución del cuaderno, que también produjo las mismas 20 respuestas sin procesar.

### Relato sincero de un cambio en la instrucción

Después de la primera ejecución, probamos **un** cambio en la instrucción: la última línea, `Reply with the label only: one lowercase word and nothing else.`, pasó a ser `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Estas son todas las ejecuciones que hicimos:

| Ejecución (script o cuaderno) | Instrucción | Aciertos | Inválidas | Tiempo para 20 llamadas |
|---|---|---|---|---|
| Script | Integrada | 6 de 20 | 3 de 20 | 70,21 s |
| Cuaderno | Integrada | 6 de 20 | 3 de 20 | 84,74 s |
| Script | Última línea modificada | 7 de 20 | 4 de 20 | 47,83 s |

* La línea modificada alteró **15 de las 20 respuestas** (solo 5 se mantuvieron iguales tras la normalización), pero la puntuación cambió en una pregunta (de 6 a 7 de 20) y el número de respuestas inválidas pasó de 3 a 4. Un cambio que modifica la puntuación en una pregunta de 20 es ruido, no progreso.
* El punto ciego del modelo cambió. Con la instrucción integrada, nunca respondió `concept` ni `other`. Con la línea modificada, nunca respondió `setup` ni `notebook`.
* Editamos la instrucción *después de* leer los errores del modelo en estas mismas 20 preguntas, así que 7 de 20 **no es una estimación justa** de cómo funcionaría la instrucción modificada con preguntas nuevas. Además, las preguntas y la instrucción tienen los mismos autores. Considera todas estas cifras un ejercicio de clase, no una prueba de referencia.

## Revisar un error a mano

Una puntuación oculta *por qué* una respuesta fue incorrecta, así que el etiquetado del script termina con una lista de todas las preguntas que no contó como correctas (14 de 20 en la ejecución anterior), junto con la respuesta sin procesar. Te corresponde leer algunas por tu cuenta. Aquí se revisa una paso a paso.

*Ejecución de ejemplo del 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (ejecución del script, fragmento: 2 de las 14 entradas):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Revisión detallada de q17**

1. **Lee la pregunta.** Menciona un cuaderno específico de una lección y una celda dentro de él. La instrucción dice que `notebook` significa «un problema o una pregunta sobre la ejecución de un cuaderno específico de una lección», así que la etiqueta de referencia se ajusta a la instrucción.
2. **Lee las otras definiciones de la instrucción.** `setup` significa «instalar o configurar software, entornos, kernels, hardware o espacios de trabajo en la nube». Menciona *los kernels*, y un kernel que se reinicia constantemente mientras carga imágenes podría indicar un problema de memoria, que es un asunto de hardware. La instrucción apunta en ambas direcciones.
3. **Emite un veredicto.** Es una **etiqueta de referencia discutible** junto con definiciones de etiquetas que se solapan. No es un error claro del modelo: un segundo lector podría elegir razonablemente `setup`.
4. **Decide qué hacer.** Mantén la etiqueta de referencia tal como está. Cambiar una etiqueta después de ver la respuesta del modelo inflaría la puntuación por el motivo equivocado. Si quieres cambiar una etiqueta o una definición, hazlo *antes de* una ejecución y luego vuelve a puntuar las 20 preguntas.

**No todos los errores son como este.** Lee q03: «¿Cuál es la diferencia entre el sobreajuste y el subajuste?», que obtuvo `ethics`. Ninguna interpretación de esa pregunta hace que `ethics` sea correcto, así que ese sí es un error claro del modelo. Clasificar los errores por tipo te dice más que la puntuación por sí sola. Y si la etiqueta de referencia de q17 fuera `setup`, la primera ejecución obtendría 7 de 20 en lugar de 6: una etiqueta discutible puede cambiar la puntuación en una pregunta entera, lo que demuestra cuánto puede revelar un conjunto de solo 20 preguntas.

## Permitir que el modelo invoque una herramienta

Una **herramienta** (también llamada *llamada a función*) es una función normal de Python que el modelo puede pedirle a tu código que ejecute. El modelo nunca ejecuta nada por sí mismo: escribe el nombre de una herramienta y algunos argumentos, y **tu código decide** si ejecutarla. La herramienta de esta lección es `lookup_lesson(topic)`. Es deliberadamente pequeña y segura: solo lee una tabla escrita dentro de `foundry_local_labeller.py`, no abre archivos, no usa la red y devuelve el título y la ruta de una lección, o un `error`.

El ciclo de ida y vuelta consta de cuatro pasos:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Nunca confíes en los argumentos que vienen de un modelo.** Llegan como texto, y el texto puede estar vacío, ser demasiado largo, tener el tipo equivocado o ni siquiera ser JSON. `run_tool_call` comprueba el nombre de la herramienta y los argumentos *antes de que* se ejecute la búsqueda: exactamente una clave, `topic`, que contenga una cadena de entre 1 y 60 caracteres. Estas llamadas las inventamos nosotros; (no son resultados del modelo):

*Ejecución de ejemplo del 2026-12-11, SDK 2.4.1 (ejecución del cuaderno; en este bloque no interviene ningún modelo):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Ahora, el ciclo real de ida y vuelta con el modelo. Nosotros *forzamos* el primer paso con `ToolChoice.REQUIRED`, para que la demostración siempre muestre una llamada a herramienta.

*Ejecución de ejemplo del 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (ejecución del script):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

En qué fijarse:

* **El ciclo de ida y vuelta funcionó.** El modelo escribió `{"topic":"perceptron"}`, nuestro código lo comprobó, ejecutó la búsqueda y envió el resultado de vuelta. Como forzamos el primer paso, esta ejecución no nos dice si el modelo habría decidido usar la herramienta por su cuenta. No lo probamos.
* **Compara el texto final con el resultado de la herramienta.** La primera frase coincide con el título `Perceptron` y la carpeta `lessons/3-NeuralNetworks/03-Perceptron/` (el modelo omitió el nombre del archivo `README.md`). La segunda frase **no** provino de la herramienta, que solo devolvió un título y una ruta. El modelo la añadió, y aporta muy poco. El resultado de una herramienta puede respaldar parte de una respuesta sin respaldarla por completo.
* **`True` en la última línea es una comprobación poco rigurosa.** Solo indica que la respuesta menciona la carpeta o la ruta de la lección. No indica que todas las afirmaciones de la respuesta estén respaldadas.

## Ejercicios

Cada ejercicio utiliza únicamente el cuaderno, el script y esta carpeta, y no requiere ninguna descarga adicional.

1. **Revisa un error a mano.** Elige una pregunta de tu lista de errores que no sea *ni* q17. Anota la pregunta, la etiqueta de referencia, la respuesta sin procesar y tu veredicto: *error del modelo*, *etiqueta de referencia discutible*, *evaluador demasiado estricto* o *instrucción poco clara*. Si eliges «etiqueta de referencia discutible», indica qué etiqueta pondrías y por qué. Una plantilla:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Superar la línea de base?** Compara la puntuación del modelo con la de «adivinar siempre una misma etiqueta», que es 4 de 20. Con solo 20 preguntas, ¿la diferencia es lo bastante grande como para significar algo? ¿Qué necesitarías averiguar?
3. **Cambia la instrucción y luego comprueba de forma justa.** Copia la instrucción del sistema en tu propio archivo de texto, cambia la redacción y ejecuta el script con `--system-prompt-file`. Anota todas las redacciones que pruebes. Si ajustas la redacción mientras revisas estas 20 preguntas, la nueva puntuación ya no será una estimación justa. Escribe de 5 a 10 **nuevas** preguntas con etiquetas de referencia *antes de* ejecutarlas y comunica ambas puntuaciones con sus denominadores.
4. **Enseña una palabra nueva a la herramienta.** La herramienta aún no conoce la palabra "neuron", así que `lookup_lesson("neuron")` devuelve un error. En `foundry_local_labeller.py`, añade `"neuron"` a las palabras clave de la entrada Perceptron de la `LESSONS` tabla, llama a `lookup_lesson("neuron")` y comprueba que ahora devuelve la lección sobre Perceptron. Luego ejecuta las pruebas unitarias desde esta carpeta: `python -m unittest discover -s tests`. No necesitan SDK ni modelo. Por último, cambia tu palabra clave por `"Neuron"` con mayúscula inicial y vuelve a ejecutar las pruebas. ¿Qué prueba falla y por qué también falla la búsqueda? (Pista: la búsqueda convierte el tema a minúsculas antes de compararlo.)

## Uso responsable

* **Un modelo con quinientos millones de parámetros no es un buen clasificador.** La puntuación anterior es una prueba de ello. También es una puntuación obtenida con 20 preguntas inventadas, redactadas por los mismos autores que la instrucción, así que considérala un ejercicio de clase, no un benchmark. No uses un modelo como este para decidir nada sobre personas reales, incluidos los mensajes de estudiantes reales.
* **Comprueba lo que dice el modelo, incluso después de una llamada a una herramienta.** El texto final de "Deja que el modelo llame a una herramienta" contiene una afirmación que la herramienta nunca devolvió. Compara una respuesta con el resultado de la herramienta antes de repetirla.
* **Usa datos inventados o con consentimiento.** No pegues mensajes de estudiantes reales, datos personales ni información confidencial en un modelo a menos que tengas derecho a hacerlo y sepas adónde va el texto. Ejecutarlo localmente mantiene el *modelo* en tu computadora. La lección indica al SDK que no envíe telemetría no esencial, pero no inspeccionamos el tráfico de red, así que no podemos asegurar que nada salga de tu computadora. Descargar un modelo sí utiliza la red.
* **Pon límites de seguridad a las herramientas.** Valida lo que envía el modelo, expón solo lo necesario, mantén las herramientas en modo de solo lectura salvo que una persona lo apruebe y registra lo que se ejecutó. `lookup_lesson` lee una tabla fija y nada más.
* **Comprueba la licencia.** La lección solo acepta modelos cuyos metadatos indiquen `apache-2.0` o `mit`. Los metadatos son una afirmación del editor, así que lee la licencia de cualquier modelo antes de basarte en él.
* **Explica qué mediste.** Informa siempre la puntuación junto con su denominador, el modelo, la versión del SDK y la instrucción, e indica si cambiaste la instrucción después de ver los errores.

## Solución de problemas

Todo lo siguiente es normal cuando pruebas algo nuevo, y nada de esto es un error tuyo.

| Lo que ves | Por qué ocurre | Qué hacer |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` O pip muestra `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Tu versión de Python es más reciente que el intervalo compatible con el SDK | Crea un entorno virtual nuevo con Python 3.11 a 3.14 e instala de nuevo |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Falta el SDK en el entorno que ejecuta el código. En un notebook, es el entorno del kernel, no el de tu terminal | Instala los requisitos en ese entorno y reinicia el kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | El alias está mal escrito o tu catálogo no lo incluye | Ejecuta `--list` y copia un alias de ahí. No se descargó ningún modelo |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Este es el paso de consentimiento, no un error | Acepta con `--consent-download`, o consulta la fila siguiente |
| `cached: False` o `downloaded=no`, pero ya descargaste el modelo | El SDK buscó en una carpeta distinta de aquella en la que está el modelo | Añade `--cache-dir <folder with your downloaded models>` (en el notebook, configura `CACHE_DIR`) |
| Cambiaste `CACHE_DIR` en el notebook y nada cambió | El SDK ya se está ejecutando en este kernel y conserva su primera configuración | Reinicia el kernel y vuelve a ejecutar las celdas desde el principio |
| El primer inicio tarda, o toda la ejecución lleva varios minutos | En nuestras ejecuciones, iniciar el SDK tardó entre 20 y 36 segundos, y una computadora ocupada tarda más | Espera y cierra los programas que no necesites. En nuestras ejecuciones, el script usó alrededor de 1,6 GB de memoria en su punto máximo |
| Una respuesta se interrumpe a mitad de una oración y muestra `finish: length` | Se alcanzó el límite de tokens | Aumenta `max_output_tokens`, o acéptala, como hace deliberadamente el paso de etiquetado |
| Tus puntuaciones difieren de los ejemplos de aquí | Otra versión del SDK, otros archivos del modelo, hardware o instrucción producen respuestas distintas | Compara los números *con sus denominadores*, y compara los tipos de errores, no la puntuación exacta |
| Después de actualizar el SDK por tu cuenta, el paso de la herramienta responde "Lo siento, pero no puedo ayudar con esa solicitud." | Eso es lo que vimos con SDK 2.5.0 en una pequeña prueba de herramientas (consulta "¿Por qué esta versión exacta del SDK?") | Vuelve a la versión fijada o vuelve a ejecutar el paso de la herramienta y las pruebas unitarias antes de confiar en la nueva versión |
| El paso de la herramienta se detiene con un error que menciona `multi-call assistant turn` (el script imprime `FAILED: FoundryLocalException: ...`) | El modelo solicitó dos llamadas a herramientas en una respuesta, pero `ask_with_tool` devuelve un resultado solo para la primera llamada, y el SDK espera un resultado para cada llamada. No vimos esto en las tres ejecuciones de esta lección (dos ejecuciones del script y una del notebook) | Omite el paso con `--skip-tool`o cambia `ask_with_tool` para responder a cada llamada: un `ToolResultItem` para cada id de llamada, todo en la misma solicitud de seguimiento |

## Diferencias entre plataformas

Foundry Local es compatible con Windows, macOS (con Apple Silicon) y Linux, según la documentación de Microsoft. **Ejecutamos esta lección en una laptop con Windows 11 x64, con el modelo ejecutándose en la CPU.** La laptop también tiene procesadores gráficos (GPU) y una unidad de procesamiento neuronal (NPU), y no los usamos. No la ejecutamos en macOS ni Linux, así que no podemos afirmar que el SDK fijado se instale allí ni que el mismo alias y variante de CPU estén en tu catálogo. Ejecuta `--list` para ver qué ofrece tu computadora. Si falta un alias, el script se detiene con un mensaje claro y no descarga nada.

La lección solicita deliberadamente la **variante de CPU** de un modelo, para que todos los estudiantes obtengan el mismo tipo de ejecución. Un catálogo también puede ofrecer variantes de GPU y NPU. No las probamos, y podrían ser más rápidas o comportarse de forma distinta. Los comandos para crear y activar un entorno virtual varían entre Windows y macOS o Linux (consulta Instalar), y la carpeta predeterminada para los modelos descargados depende del sistema, así que añade `--cache-dir` si el script no encuentra un modelo que ya descargaste.

## Qué probamos y qué no

| Qué | Cómo | Estado |
|---|---|---|
| Evaluador, herramienta de búsqueda, comprobaciones de argumentos, normalización de respuestas, decisiones de consentimiento | 62 pruebas unitarias con un modelo simulado, sin SDK ni modelo: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Ejecutado |
| Las mismas 62 pruebas unitarias en las otras versiones del intervalo | El mismo comando en Windows 11 x64 con Python 3.11.18, 3.12.16, 3.14.10 y 3.15.2, en entornos sin el SDK (las pruebas no lo necesitan) | Ejecutado |
| Instalación del SDK en Python 3.14 | En un entorno virtual nuevo con Python 3.14.10, `pip install -r requirements.txt` se instalaron `foundry-local-sdk` 2.4.1 y `onnxruntime` 1.31.0, y ambos se importaron. Las 62 pruebas también se aprobaron allí. No se cargó ningún modelo | Ejecutado (de humo) |
| Finalización de chat, etiquetado de 20 preguntas y ciclo completo de la herramienta con el modelo real | El script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (dos ejecuciones, una con la instrucción modificada) | Ejecutado |
| El notebook | Ejecución de principio a fin una vez, en un kernel nuevo, con el modelo ya en la computadora | Ejecutado |
| La rama de consentimiento | El script en una computadora cuya carpeta predeterminada del SDK no contenía ningún modelo | Ejecutado |
| Mensajes de omisión | Un alias que no existe (Python 3.13.14) y Python 3.15.2 (una simulación de pip y el script, sin el SDK) | Ejecutado |
| La descarga en sí | | **No ejecutado** (el modelo ya estaba en la computadora) |
| El script con un modelo real en Python 3.11, 3.12 y 3.14, e instalación del SDK en 3.11 y 3.12 | | **No ejecutado** |
| macOS, Linux, variantes de GPU y NPU | | **No ejecutado** |
| Cualquier modelo que no sea `qwen2.5-0.5b`; dejar que el modelo elija la herramienta por sí solo | | **No ejecutado** |
| Una pequeña prueba de herramientas en SDK 2.4.1 y 2.5.0, no incluida en esta carpeta | Una herramienta del tiempo, seguida de una segunda solicitud que envía el resultado de vuelta: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Ejecutado |
| SDK 2.5.0 con el propio script de esta lección | | **No ejecutado** (consulta "¿Por qué esta versión exacta del SDK?") |

## Qué hacer a continuación

Si quieres probar en su lugar un modelo alojado, consulta el [complemento de Microsoft Foundry](../X3-Foundry/README.md). Esa opción requiere una suscripción de Azure y puede tener un costo, y esta lección no depende de ella. Para ver cómo un modelo local convierte oraciones en vectores, prueba el [complemento de embeddings](../X4-Embeddings/README.md).

## Archivos de esta carpeta

| Archivo | Qué es |
|---|---|
| `README.md` | Esta lección |
| `X2-FoundryLocal.ipynb` | El notebook, con el resultado de una ejecución real guardado en él |
| `foundry_local_labeller.py` | El código auxiliar y el script de línea de comandos: el evaluador, la herramienta de búsqueda y el adaptador de Foundry Local |
| `support_questions.json` | Las 20 preguntas inventadas con sus etiquetas de referencia |
| `requirements.txt` | El SDK fijado |
| `tests/test_scorer.py` | Las pruebas unitarias sin conexión |

## Referencias

* [¿Qué es Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Primeros pasos con Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referencia del SDK de Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referencia de la CLI de Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (la herramienta de línea de comandos está en versión preliminar)
* [Foundry Local en GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->