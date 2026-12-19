# Redes multimodales

Tras el éxito de los modelos transformer para resolver tareas de PLN, se han aplicado arquitecturas similares a la visión por computadora. Los modelos multimodales combinan distintos tipos de datos, como imágenes y texto. Esta lección presenta CLIP, que relaciona imágenes con texto, y luego los generadores que crean imágenes a partir de texto: DALL·E (un modelo retirado, conservado como referencia histórica) y los modelos alojados de texto a imagen que lo reemplazaron.

## Preentrenamiento contrastivo de lenguaje e imagen (CLIP)

La idea principal de CLIP es poder comparar indicaciones de texto con una imagen y determinar qué tan bien se corresponde la imagen con la indicación.

![CLIP usa codificadores independientes para imágenes y texto con los que compara representaciones emparejadas](../../../../../translated_images/es/clip-arch.b3dbf20b4e8ed8be.webp)

> *Imagen de [la publicación de OpenAI sobre CLIP](https://openai.com/index/clip/)*

El modelo se entrena con imágenes obtenidas de Internet y sus leyendas. Para cada lote, tomamos N pares de (imagen y texto)y los convertimos en algunas representaciones vectoriales I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Luego se emparejan esas representaciones. La función de pérdida se define para maximizar la similitud coseno entre los vectores correspondientes a un par (por ejemplo, I<sub>i</sub> y T<sub>i</sub>), y minimizar la similitud coseno entre todos los demás pares. Por eso este enfoque se llama **contrastivo**.

El modelo y la biblioteca CLIP están disponibles en el [repositorio de GitHub de OpenAI](https://github.com/openai/CLIP). El enfoque se describe en [la publicación de OpenAI sobre CLIP](https://openai.com/index/clip/)y, con más detalle, en el artículo [Aprender modelos visuales transferibles a partir de la supervisión del lenguaje natural](https://arxiv.org/pdf/2103.00020.pdf).

Una vez preentrenado este modelo, podemos darle imágenes e indicaciones de texto para obtener puntuaciones de similitud. Aplicar softmax a las puntuaciones produce valores relativos para las opciones proporcionadas, no probabilidades calibradas de que una descripción sea cierta. Las puntuaciones y predicciones dependen de las indicaciones y alternativas elegidas. CLIP se puede usar para varias tareas:

**Clasificación de imágenes**

Supongamos que necesitamos clasificar imágenes entre, por ejemplo, gatos, perros y personas. En este caso, podemos darle al modelo una imagen y una serie de indicaciones de texto: "*una foto de un gato*", "*una foto de un perro*", "*una foto de una persona*". Selecciona la indicación con la puntuación de similitud más alta, teniendo presente que la descripción correcta podría no estar entre las opciones.

![El mismo diagrama de CLIP: cada imagen se compara con todas las indicaciones de texto en una cuadrícula; la clasificación elige la puntuación más alta de la fila de una imagen](../../../../../translated_images/es/clip-class.3af42ef0b2b19369.webp)

> *Imagen de [la publicación de OpenAI sobre CLIP](https://openai.com/index/clip/)*

**Búsqueda de imágenes basada en texto**

También podemos hacer lo contrario. Si tenemos una colección de imágenes, podemos pasarle al modelo esa colección y una indicación de texto: así obtendremos la imagen que más se parezca a una indicación determinada.

## ✍️ Ejemplo: [Uso de CLIP para la clasificación y la búsqueda de imágenes](Clip.ipynb)

Abre el [Clip.ipynb](Clip.ipynb) cuaderno para ver CLIP en acción.

## Generación de imágenes con VQGAN+CLIP

CLIP también se puede usar para la **generación de imágenes** a partir de una indicación de texto. Para hacerlo, necesitamos un **modelo generador** que pueda generar imágenes a partir de una entrada vectorial. Uno de esos modelos se llama [VQGAN](https://compvis.github.io/taming-transformers/) (GAN cuántica vectorial).

El enfoque VQGAN combina un codificador y un decodificador de imágenes convolucionales con un **libro de códigos**, aprendido: una colección de partes de imágenes reutilizables. Durante el entrenamiento, un **discriminador** basado en parches ayuda al decodificador a producir detalles realistas. El discriminador es una red que juzga si cada parche de una imagen parece real. Luego, un transformer autorregresivo aprende a predecir secuencias de entradas del libro de códigos, que es el método que usa el trabajo original para generar imágenes nuevas. Una optimización independiente guiada por CLIP puede usar el decodificador sin muestrear de ese transformer.

Obtén más información sobre VQGAN en el sitio web de [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Ni VQGAN ni una GAN convencional garantizan una imagen coherente para cada entrada. La guía de CLIP permite orientar la generación hacia una descripción de texto, pero no garantiza que el resultado coincida con ella.

![Un generador produce una imagen que CLIP compara con una indicación de texto; la comparación guía la optimización](../../../../../translated_images/es/vqgan.5027fe05051dfa31.webp)

Para generar una imagen que corresponda a una indicación de texto, empezamos con un vector de codificación aleatorio que se pasa por VQGAN para producir una imagen. Luego, CLIP se usa para producir una función de pérdida que indica qué tan bien se corresponde la imagen con la indicación de texto. El objetivo es minimizar esta pérdida mediante retropropagación para ajustar los parámetros del vector de entrada.

Una biblioteca que implementaba VQGAN+CLIP era [Pixray](https://github.com/pixray/pixray). Su rama principal no ha cambiado desde 2022, así que considérala un ejemplo histórico, no una herramienta para empezar a usar.

![Imagen producida por Pixray](../../../../../translated_images/es/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Imagen producida por Pixray](../../../../../translated_images/es/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Imagen producida por Pixray](../../../../../translated_images/es/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Imagen generada a partir de la indicación *retrato en acuarela en primer plano de un joven profesor de literatura con un libro* | Imagen generada a partir de la indicación *retrato al óleo en primer plano de una joven profesora de informática con una computadora* | Imagen generada a partir de la indicación *retrato al óleo en primer plano de un profesor de matemáticas mayor frente a una pizarra*

> Imágenes de la colección **Profesores artificiales** de [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (retirado) y qué lo reemplazó

DALL·E fue la primera familia de modelos de texto a imagen de OpenAI ampliamente conocida. Está **retirada**, así que ya no se puede ejecutar. Aun así, vale la pena conocerla como referencia histórica, porque sus dos versiones usaban ideas diferentes.

* **DALL·E 1** ([anuncio](https://openai.com/index/dall-e/)) era una versión de GPT-3 con 12 mil millones de parámetros. Leía el texto y la imagen como una sola secuencia de tokens, de modo que podía continuar una indicación de texto con los tokens de una imagen.
* **DALL·E 2** ([anuncio](https://openai.com/index/dall-e-2/)) usaba un **modelo de difusión** guiado por incrustaciones de imágenes de CLIP, en lugar de una sola secuencia de tokens. Un modelo de difusión parte de ruido aleatorio y lo elimina paso a paso. Consulta la [descripción de la investigación de los autores](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

La página de [obsolescencia de OpenAI](https://developers.openai.com/api/docs/deprecations) (consultada el 2026-12-11) enumera `dall-e-2` y `dall-e-3` con fecha de cierre el 12 de mayo de 2026, y señala su guía de generación de imágenes como reemplazo. La [lista de modelos que Microsoft Learn vende directamente a través de Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (consultada el 2026-12-11) ya no incluye ningún modelo DALL·E. No pudimos confirmar cuándo dejó de estar disponible DALL·E 1.

### Los modelos actuales de texto a imagen

En Microsoft Foundry, los modelos de texto a imagen ahora provienen principalmente de dos familias: los modelos de OpenAI **gpt-image** y los de Microsoft **MAI-Image** . La página de Learn mencionada arriba enumera los modelos gpt-image, y el laboratorio opcional de [modelos de imagen MAI](../../4-ComputerVision/X1-MAIVision/README.md) usa la API de MAI-Image.

¿En qué se diferencian de los enfoques de 2021 y 2022? La difusión, la idea detrás de DALL·E 2, es ahora una base común para los generadores de imágenes, y Microsoft describe MAI-Image 2.7 como un modelo basado en difusión en su [tarjeta del modelo](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (el PDF que consultamos está fechado en noviembre de 2026). No encontramos una descripción comparable de la arquitectura de los modelos gpt-image, así que no afirmamos que la tengan. Es más fácil comprobar dos diferencias prácticas: los modelos actuales también pueden **editar** una imagen que proporciones, y se usan como servicio alojado con tu propia implementación, en lugar de ejecutar tú mismo un modelo.

Los nombres y las fechas de los modelos cambian rápidamente, así que esta tabla es una instantánea, no una recomendación. Consulta el [calendario de retiro de modelos de Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) antes de usar cualquier modelo.

**Modelos de imágenes a diciembre de 2026** (Microsoft Learn, consultado el 2026-12-11)

| Modelo | Estado | Fecha de retiro |
|---|---|---|
| gpt-image-1 | Versión preliminar | 2026-10-28 (ya retirado) |
| gpt-image-1-mini | GA | 2027-04-07 |
| gpt-image-1.5 | GA | 2027-06-16 |
| gpt-image-2 | GA | 2027-10-21 |
| gpt-image-2.5-flare | GA | 2027-09-09 |
| gpt-image-2.5-sunburst | GA | 2027-09-09 |
| MAI-Image-2.6 y 2.6-Flash | GA en el calendario de retiro; versión preliminar en la página de modelos | 2027-05-01 |
| MAI-Image-2.7 y 2.7-Flash | Versión preliminar | no aparece en la lista |

Las fechas de la propia API de OpenAI pueden diferir de las fechas de Azure. Por ejemplo, la página de obsolescencia de OpenAI enumera `gpt-image-2` con fecha de cierre el 10 de febrero de 2027, anterior a la fecha de Azure indicada arriba. Comprueba siempre la plataforma que vayas a usar. Tampoco pudimos confirmar si todos los modelos están disponibles para nuevos usuarios o requieren registrarse; la [página de acceso limitado de Microsoft](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) indica que solo se requiere registrarse para los modelos marcados como de acceso limitado.

### Texto a video

Los modelos también pueden generar videos cortos a partir de texto. Sora de OpenAI es el más conocido. El [artículo de ayuda de OpenAI](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (consultado el 2026-12-11) indica que las experiencias web y de aplicación de Sora se discontinuaron el 26 de abril de 2026 y que la API de Sora se discontinuó el 24 de septiembre de 2026. La misma página de obsolescencia enumera `sora-2` sin reemplazo directo. Sin embargo, la página de modelos de Microsoft Learn todavía describía `sora-2` como «en versión preliminar» ese mismo día, y no pudimos verificar su fecha de cierre en Azure. Como las fuentes no coinciden, esta lección no usa ni recomienda ningún modelo de video.

## Imágenes de 2023

Estas tres imágenes se crearon en junio de 2023 con DALL·E 2, que ahora está retirado. Muestran lo que podían hacer entonces los generadores de imágenes; usa un modelo actual si quieres repetir el experimento.

![Retrato en acuarela en primer plano de un joven profesor de literatura sosteniendo un libro](../../../../../translated_images/es/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Retrato al óleo en primer plano de una joven profesora de informática con una computadora](../../../../../translated_images/es/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Retrato al óleo de un profesor de matemáticas mayor de pie frente a una pizarra](../../../../../translated_images/es/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Junio de 2023, DALL·E 2 (retirado). Indicación: *retrato en acuarela en primer plano de un joven profesor de literatura con un libro* | Junio de 2023, DALL·E 2 (retirado). Indicación: *retrato al óleo en primer plano de una joven profesora de informática con una computadora* | Junio de 2023, DALL·E 2 (retirado). Indicación: *retrato al óleo en primer plano de un profesor de matemáticas mayor frente a una pizarra*

Las imágenes generadas pueden reflejar sesgos de los datos de entrenamiento o representar de forma inexacta a personas y detalles. Evalúa los resultados según el uso previsto, informa a las personas cuando una imagen se haya generado con IA y no trates el contenido generado como prueba.

## Probar un modelo alojado de texto a imagen

Si quieres generar y editar imágenes con un modelo alojado actual, consulta el laboratorio opcional de [modelos de imagen MAI](../../4-ComputerVision/X1-MAIVision/README.md). Necesita una cuenta de Azure, cuesta dinero por imagen y se probó en directo con un modelo el 2026-12-11.

## Referencias

* Artículo sobre VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Artículo sobre CLIP: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->