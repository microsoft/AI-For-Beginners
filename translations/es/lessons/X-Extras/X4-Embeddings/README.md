# Comparar embeddings con un modelo local

Te damos la bienvenida! Este complemento opcional acompaña a [la lección 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Te permite probar un **modelo de embeddings** (un modelo que convierte una oración en una lista de números) en tu propio ordenador, con Foundry Local. El recorrido necesario no requiere cuenta, clave ni pago, y no se descarga ningún modelo hasta que des tu consentimiento.

Compararás dos formas de medir cuánto se parecen dos oraciones. La primera es una simple **bolsa de palabras** que solo cuenta las palabras compartidas. La segunda es un modelo de embeddings real. Ambos se evalúan con las mismas 20 preguntas inventadas de asistencia para cursos, para que puedas ver por ti mismo dónde falla cada método.

Ninguna de las otras lecciones depende de esta, así que puedes saltártela ahora y volver cuando quieras.

## Qué aprenderás

* Cómo convertir texto en vectores con un modelo de embeddings local y cómo es un vector de 1024 números
* Cómo medir la similitud de dos textos con **la similitud coseno**
* Cómo crear una línea base de bolsa de palabras con unas pocas líneas de Python, para poder compararla con el modelo de embeddings
* Cómo evaluar un método con el criterio de **vecino más cercano, dejando uno fuera**, y por qué una puntuación necesita su *denominador* («15 de 20», no un porcentaje sin más)
* Cómo leer a mano una respuesta incorrecta y decidir quién cometió el error: el método, la etiqueta o los datos

## Algunas palabras

| Palabra | Qué significa aquí |
|---|---|
| embedding | una lista de números que representa el significado de un texto y que genera un modelo |
| vector | cualquier lista de números; aquí, 1024 números para el embedding y 232 recuentos de palabras para la bolsa de palabras |
| similitud coseno | un número entre -1 y 1 que indica cuánto apuntan dos vectores en la misma dirección; cuanto mayor es, más se parecen |
| bolsa de palabras | contar la frecuencia con la que aparece cada palabra e ignorar el orden |
| vecino más cercano | el elemento más similar *otro* elemento |
| dejar uno fuera | cada pregunta se compara con las otras 19, nunca consigo misma |
| etiqueta de referencia | la respuesta que decidimos que era correcta antes de que ningún método viera la pregunta |
| denominador | el total sobre el que se calcula una puntuación: en «15 de 20», el denominador es 20 |
| alias | el nombre abreviado de un modelo en el catálogo de Foundry Local |

## Antes de empezar

| Qué necesitas | Detalles |
|---|---|
| Python | de 3.11 a 3.14, el intervalo declarado por el SDK fijado |
| Espacio en disco | unos 300 MB para los paquetes de Python, más 495 MB para descargar el modelo (en nuestra ejecución ocupó 511 MB en disco) |
| Memoria | en nuestra ejecución, el script usó aproximadamente 1,6 GB en su punto máximo (1556 MB) |
| Tiempo | reserva unos minutos. En nuestras ejecuciones, generar los embeddings de las 36 oraciones en la CPU tardó entre 32 y 53 segundos, y el script completo tardó entre 37 y 58 segundos con el modelo ya descargado |
| Cuenta, clave o pago | nada de eso |
| Probado en | un portátil con Windows 11 x64, con el modelo ejecutándose en la CPU (consulta Diferencias entre plataformas) |

Si aún no has configurado Python para el curso, empieza por [Cómo ejecutar el código](../../0-course-setup/how-to-run.md).

## Instalación

Abre un terminal en esta carpeta (`lessons/X-Extras/X4-Embeddings`) y crea un **entorno virtual**, una carpeta privada de paquetes.

En Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

En macOS o Linux (solo probamos los comandos de Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` contiene una línea: `foundry-local-sdk==2.4.1; python_version < "3.15"`. El `==` fija deliberadamente una versión: es la que probamos, y [la lección X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) explica por qué una versión más reciente no es automáticamente mejor. No probamos este laboratorio con el SDK 2.5.0. El marcador `python_version < "3.15"` hace que pip se detenga si se usa una versión de Python no compatible con el SDK; entonces, el script se detiene y muestra un mensaje claro. El paquete es `foundry-local-sdk`; un paquete llamado `foundry-local` es otra cosa.

## Antes de descargar

Un modelo es un archivo grande, así que este laboratorio nunca lo descarga a tus espaldas. Primero, comprueba qué ofrece tu catálogo (esto no descarga nada):

```powershell
python 01_compare_embeddings.py --list
```

*Ejecución de ejemplo del 2026-12-12, portátil con Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Usa el modelo más pequeño. El modelo 8b es más de diez veces más grande y no lo ejecutamos. No hay un alias predeterminado deliberadamente: tú eliges el modelo.

A continuación, ejecuta el script con el alias. Si falta el modelo y no diste tu consentimiento, muestra la información, indica que no se descargó nada y se detiene con el código de salida 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Para dar tu consentimiento, añade la opción. La descarga se realiza una sola vez:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Una nota sobre la comprobación de modelos del curso

El curso incluye una [comprobación previa del modelo](../../../etc/model-preflight/README.md) que verifica un modelo antes de que una lección lo use. Para `qwen3-embedding-0.6b` aceptó los datos del catálogo (una variante para CPU, 495 MB, `apache-2.0`, una fuente pública), pero sus comprobaciones en vivo solo pueden probar un modelo de chat o uno que invoque herramientas. No pudo probar un modelo de embeddings y nunca descarga nada. Por tanto, la comprobación en vivo para este laboratorio es el propio laboratorio: este script rechaza un modelo cuya tarea no sea `embeddings` o cuya licencia no sea `apache-2.0` o `mit`, y lo ejecutamos una vez con el modelo real (consulta Qué probamos).

## Paso 1: Haz primero una predicción

Abre `support_questions.json`. Contiene 20 preguntas inventadas, cada una con una etiqueta de referencia: `setup`, `notebook`, `concept`, `ethics` o `other`. Por ejemplo, «¿Cuál es la diferencia entre el sobreajuste y el infraajuste?» es `concept`.

Antes de ejecutar nada, anota una predicción: de 20 preguntas, ¿cuántas tendrán un vecino más cercano con la *misma* etiqueta, tanto para la bolsa de palabras como para el modelo de embeddings? Luego ejecuta el laboratorio y compara.

## Paso 2: Ejecútalo

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

El script realiza cinco acciones, en este orden:

1. muestra la información del modelo y la verifica;
2. genera los embeddings de las 20 preguntas y las 16 oraciones de `pairs.json` en una sola solicitud, y muestra la forma y el tiempo;
3. crea un vector de bolsa de palabras para los mismos textos (un vocabulario de 232 palabras);
4. busca para cada pregunta su *otra* pregunta más similar con cada método y comprueba las etiquetas de referencia;
5. muestra la puntuación de cada método, la tabla de pares y las preguntas que deben revisarse.

Opciones útiles: `--limit 10` usa solo las primeras 10 preguntas (la puntuación se calcula entonces sobre 10), y `--results-json out.json` guarda las puntuaciones y los tiempos, sin los vectores.

*Ejecución de ejemplo (extracto), portátil con Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

En cuatro ejecuciones en el mismo ordenador, las dos puntuaciones fueron iguales (7 de 20 y 15 de 20); solo cambiaron los tiempos. Este es **un** pequeño experimento: consulta Límites honestos.

## Paso 3: ¿Mismo significado o mismas palabras?

`pairs.json` contiene 8 pares de oraciones inventados. Cuatro comparten un significado y pocas palabras (`same_meaning`), y cuatro comparten palabras, pero no un significado (`shared_words`). El script muestra la similitud coseno de cada par para ambos métodos:

| Par | Tipo | Bolsa de palabras | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

En los cuatro `same_meaning` pares, el embedding dio un valor más alto que la bolsa de palabras en todos los casos. Para p05 y p06, la bolsa de palabras dio el valor más alto, aunque los significados sean diferentes. Fíjate bien en p07 y p08: el embedding asignó a p07 un valor de 0.964, alto para un par que etiquetamos como *que no* compartía un significado. Es un resultado que merece la pena analizar, no ocultar: abre `pairs.json` y decide si el problema está en el par, en nuestra etiqueta o en el modelo. Ten en cuenta también que los valores coseno de distintos modelos usan escalas diferentes, así que 0.6 de un modelo no significa lo mismo que 0.6 de otro.

## Paso 4: Analiza un error a mano

En nuestra ejecución, el método de embeddings tuvo 5 errores: q03↔q04, q06, q08 y q10. Por ejemplo, q03 («¿Cuál es la diferencia entre el sobreajuste y el infraajuste?», referencia `concept`) tenía q04 («¿Cómo puede un conjunto de entrenamiento que representa insuficientemente a algunos grupos dar lugar a resultados injustos?», referencia `ethics`) como su vecino más cercano, con una similitud coseno de 0.581, y q04 apuntaba de vuelta a q03. Ambas son preguntas sobre cómo aprende un modelo a partir de datos, así que un lector podría cuestionar las etiquetas.

Elige uno de tus propios errores y hazte tres preguntas: ¿se equivoca el *modelo* , es discutible la *etiqueta* o son demasiado pequeños los *datos* para que el método encuentre un vecino mejor? Escribe una oración para cada una. Solo la primera sería un error del modelo.

## Cómo leer los resultados

* **Una puntuación es un recuento sobre un denominador.** «15 de 20» significa que 15 de las 20 preguntas tenían un vecino más cercano con la misma etiqueta.
* **Cada `ERR` fila** muestra la pregunta, su vecino más cercano y la similitud coseno. Comprueba la etiqueta de referencia del vecino.
* **El script termina deliberadamente con una advertencia:** es una ejecución sobre un conjunto diminuto y no demuestra qué método es mejor.

## Ejercicios

1. **Cambia el vocabulario.** En `embedding_tools.py`, busca `tokenize` y haz que omita las palabras `the`, `a`, `is`, `how` y `i`. Ejecuta las pruebas sin conexión y luego el laboratorio. ¿Cambió la puntuación de la bolsa de palabras? Indícala junto con su denominador.
2. **Escribe un par nuevo.** Añade un noveno par a `pairs.json` que esperes que la bolsa de palabras clasifique mal y el embedding clasifique bien. Ejecuta el laboratorio. ¿Acertaste?
3. **Cambia la etiqueta.** Copia `support_questions.json` a un archivo nuevo, cambia una etiqueta de referencia que te parezca discutible y ejecuta con `--questions your-file.json`. ¿Cómo cambió la puntuación y qué te dice eso sobre una puntuación basada en 20 elementos?
4. **Usa `--limit`.** Ejecuta con `--limit 10`. ¿Por qué no se puede comparar una puntuación sobre 10 con una sobre 20?
5. **Prueba el otro modelo.** Si tienes 5773 MB de espacio en disco, ejecuta `--list` y luego el alias 8b con `--consent-download`. Compara los *tipos* de errores. Nunca compares un vector de un modelo con un vector de otro.

## Límites honestos

* **20 preguntas son poquísimas para una evaluación comparativa.** Una respuesta correcta más o menos cambia la puntuación en 5 puntos porcentuales. Las mismas personas que escribieron las etiquetas redactaron las preguntas.
* **Una sola ejecución no demuestra qué método es mejor.** El resultado corresponde a este modelo, estos datos y este ordenador.
* **La bolsa de palabras de aquí es la línea base más sencilla posible.** Una línea base mejor (por ejemplo, una que asigne más peso a las palabras poco frecuentes) podría dar mejores resultados, y no probamos ninguna.
* **No se pueden comparar entre sí los vectores de distintos modelos** porque los números significan cosas diferentes.
* **Solo datos ficticios.** No pegues mensajes reales de estudiantes ni nada confidencial en un modelo a menos que tengas autorización para hacerlo. Las indicaciones permanecen en tu computadora, porque el script no usa ninguna llamada de red para generar incrustaciones de texto. Descargar el modelo sí usa la red, y es posible que el SDK también se conecte a la red para obtener sus propios componentes. No inspeccionamos el tráfico de red.
* **Comprueba la licencia.** El laboratorio solo acepta modelos cuyos metadatos indiquen `apache-2.0` o `mit`. Los metadatos son una declaración del editor.

## Costos y seguridad

| Elemento | Qué esperar |
|---|---|
| Costo | ninguno. Sin cuenta, clave ni servicio alojado |
| Descarga | una vez, unos 495 MB para `qwen3-embedding-0.6b` (unos 511 MB en el disco en nuestra ejecución) |
| Memoria | unos 1,6 GB en el punto máximo de nuestra ejecución |
| Tiempo de CPU | de 32 a 53 segundos para generar incrustaciones de 36 oraciones en nuestras cuatro ejecuciones |
| Ubicación del modelo | en una carpeta de caché que lleva el nombre del laboratorio: `.ai-for-beginners-x4` en tu carpeta de usuario, si no especificas `--cache-dir` |
| Cómo eliminarlo | cierra cualquier programa que lo use y luego elimina esa carpeta. En Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. En macOS o Linux: `rm -rf ~/.ai-for-beginners-x4`. Comprueba primero la ruta, porque no se puede deshacer la eliminación |

## Solución de problemas

| Qué ves | Por qué ocurre | Qué hacer |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` O pip muestra `Ignoring foundry-local-sdk: markers ...` | Tu versión de Python es más reciente que las versiones compatibles con el SDK | Crea un entorno virtual con Python 3.11 a 3.14 y vuelve a instalarlo |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Falta el SDK en el entorno que ejecuta el script | Instala los requisitos en ese entorno |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | El alias está mal escrito o no aparece en tu catálogo | Ejecuta `--list` y copia un alias de la lista. No se descargó nada |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Este es el paso de consentimiento, no un error | Acepta con `--consent-download` |
| `cached: False` aunque ya hayas descargado el modelo | El SDK buscó en otra carpeta | Añade `--cache-dir <folder with your downloaded models>` |
| La ejecución tarda un minuto o más | La generación de incrustaciones en una CPU es lenta, y una computadora ocupada es aún más lenta | Espera y cierra los programas que no necesites |
| Tus puntuaciones difieren de los ejemplos | Otra versión del SDK, otros archivos del modelo u otro hardware | Compara los números *con sus denominadores* y los tipos de errores |

## Diferencias entre plataformas

Foundry Local es compatible con Windows, macOS (Apple silicon) y Linux, según la documentación de Microsoft. **Ejecutamos este laboratorio en una laptop con Windows 11 x64 y usamos la CPU para el modelo.** No lo ejecutamos en macOS ni en Linux, y no usamos variantes para GPU o NPU. El laboratorio solicita intencionalmente la variante para CPU, para que todos los estudiantes obtengan el mismo tipo de ejecución.

La página de Microsoft Learn «Generar incrustaciones de texto con Foundry Local» muestra una forma aparentemente más reciente de leer una incrustación (una `embedding.dimensions` propiedad). Esa propiedad no existe en el SDK 2.4.1 fijado, así que este laboratorio decodifica por sí mismo los números sin procesar, en `01_compare_embeddings.py`. Si actualizas a un SDK más reciente, vuelve a ejecutar las pruebas sin conexión y el laboratorio.

## Qué probamos y qué no

| Qué | Cómo | Estado |
|---|---|---|
| Matemáticas, bolsa de palabras, vecino más cercano, puntuación, formato, el adaptador del SDK con un SDK simulado, el flujo de consentimiento y los documentos | Las pruebas sin conexión, sin SDK ni modelo: `python -W error -m unittest discover -s tests`, en Windows 11 x64 | Ejecutado: 70 pruebas superadas en Python 3.11.18, 3.12.16, 3.13.14 y 3.14.10 |
| El modelo real | El script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: cuatro ejecuciones; la primera incluyó la descarga | Ejecutado |
| `--list`, el alias desconocido y la rama de consentimiento (carpeta de caché vacía, no se descargó nada) | Python 3.13.14 | Ejecutado |
| El modelo 8b | | **No ejecutado** |
| macOS, Linux, GPU y NPU | | **No ejecutado** |
| SDK 2.5.0 | | **No ejecutado** |
| Los comandos bash de este README | | **No ejecutado** |
| Las comprobaciones preliminares del curso en este modelo | Las comprobaciones del catálogo se aprobaron; las comprobaciones activas no corresponden a un modelo de incrustaciones (consulta la nota anterior) | Ejecutado parcialmente |

## Ejecuta las pruebas sin conexión

```powershell
python -W error -m unittest discover -s tests
```

No necesitan SDK ni modelo y tardan menos de un segundo.

## Qué hacer a continuación

Si quieres probar un modelo alojado, consulta el [complemento de Microsoft Foundry](../X3-Foundry/README.md). Esa opción requiere una suscripción de Azure y puede tener un costo, y este laboratorio no depende de ella. Para ejecutar localmente un modelo de chat pequeño, consulta el [complemento de Foundry Local](../X2-FoundryLocal/README.md).

## Archivos de esta carpeta

| Archivo | Qué es |
|---|---|
| `README.md` | Este laboratorio |
| `01_compare_embeddings.py` | El script de línea de comandos y el adaptador de Foundry Local |
| `embedding_tools.py` | El código auxiliar: coseno, bolsa de palabras, vecino más cercano, puntuación y formato |
| `support_questions.json` | Las 20 preguntas ficticias con sus etiquetas de referencia (el mismo archivo que en X2) |
| `pairs.json` | Los 8 pares de oraciones ficticios |
| `requirements.txt` | El SDK fijado |
| `tests/test_tools.py` | Pruebas sin conexión del código auxiliar y los datos |
| `tests/test_lab.py` | Pruebas sin conexión del script con un SDK simulado |
| `tests/test_docs.py` | Pruebas sin conexión que mantienen sincronizados este README y el código |

## Referencias

* [Generar incrustaciones de texto con Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [¿Qué es Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Referencia del SDK de Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lección 14: Incrustaciones](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->