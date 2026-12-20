# Opcional: generación y edición de imágenes con un modelo de imágenes MAI

> **Estado: probado en vivo con un modelo, con limitaciones.** El 2026-12-11, el `generate` y `edit` las operaciones, el inicio de sesión con Microsoft Entra ID, las comprobaciones de tamaño, el presupuesto de imágenes y los mensajes de error por un nombre de implementación incorrecto y por demasiadas solicitudes (429) se ejecutaron con una implementación de prueba privada de un modelo de imágenes MAI. El inicio de sesión con clave de API, los errores del filtro de contenido, las redirecciones, las ediciones JPEG y de varias imágenes, y los tamaños superiores a 1,048,576 píxeles **no** se probaron en vivo (solo algunas se probaron con un servidor simulado local). Ese modelo de prueba se retirará el 2027-05-01, por lo que no cumple la regla de seis meses de este curso; este laboratorio no indica ningún modelo predeterminado ni recomienda uno. Consulta [Antes de empezar](#before-you-start).

Este es un laboratorio alojado **opcional** . El resto de las lecciones de visión se ejecutan en tu propio equipo. Este laboratorio llama a un modelo que está en la nube, por lo que necesitas una cuenta de Azure y un modelo implementado, y tiene un costo por imagen.

## Qué aprenderás

- Cómo pedirle a un modelo de imágenes que **genere** una imagen a partir de texto.
- Cómo pedirle que **edite** una imagen que le proporciones.
- Cómo mantener un laboratorio pequeño y económico con un presupuesto de imágenes integrado.
- Cómo usar las imágenes generadas de forma responsable.

## Qué pueden y qué no pueden hacer los modelos de imágenes MAI

Los modelos de imágenes MAI reciben **texto e imágenes y generan una imagen**. Crean y editan imágenes.

No **miran** una imagen para decirte qué aparece en ella. Según las páginas de Microsoft Learn que consultamos el 2026-12-11, ningún modelo MAI realiza clasificación de imágenes, detección de objetos ni segmentación. Por eso, las lecciones de clasificación, detección y segmentación de esta sección se mantienen como están. El objetivo de esas lecciones es aprender cómo funcionan esos modelos.

## Antes de empezar

### Comprueba primero el ciclo de vida del modelo

La disponibilidad de los modelos cambia rápidamente. El **2026-12-11** encontramos lo siguiente:

| Familia de modelos | Lo que indicaba Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | En versión preliminar, **retirado el 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Indicado como disponible con carácter general en el [calendario de retirada](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) con retirada prevista para el **2027-05-01**. La [página de modelos](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) los califica como versiones preliminares. Learn se contradice en este punto. |
| MAI-Image-2.7, 2.7-Flash | En versión preliminar. Todavía no aparece en el calendario de retirada. |

Por lo tanto, **ningún modelo de imágenes MAI estaba disponible con carácter general y suficientemente lejos de su retirada** cuando se escribió esta lección. Abre el calendario de retirada, elige un modelo que todavía esté disponible y usa el nombre de su implementación donde esta lección indique `<your-deployment-name>`. El calendario es la fuente de información definitiva, no esta tabla.

### Costo

Cada imagen tiene un costo. No pudimos consultar el precio actual, porque (la página de precios de Azure carga sus valores mediante scripts). Consulta la [página de precios de Azure](https://azure.microsoft.com/pricing/) antes de empezar. Un ejemplo de Microsoft indicaba $0.05 por imagen para MAI-Image-2.5, que ya se retiró, así que no confíes en ese precio.

El cuaderno usa **5 imágenes** y se detiene en **10**. Cambia el presupuesto solo si entiendes el costo.

### Límites de velocidad

Las cuentas nuevas pueden encontrarse con límites bajos. Learn indica un nivel 1 de 6 solicitudes por minuto para los modelos 2.6 y de 2 por minuto para los modelos 2.5, y un nivel 0 (gratuito) de 0. Si recibes un error de «demasiadas solicitudes» (HTTP 429, código `RateLimitReached`), espera el tiempo indicado por el servicio en el `retry-after-ms` encabezado (el mensaje lo muestra en segundos) y vuelve a intentarlo. Una implementación con una capacidad muy reducida devuelve este error con frecuencia, incluso con solicitudes individuales consecutivas. El código no vuelve a intentarlo automáticamente, a propósito, para que nunca pagues por un reintento oculto. Un error 429 no genera ninguna imagen, así que no se descuenta de tu presupuesto de imágenes.

En la prueba en vivo también se observaron otras dos cosas: un nombre de implementación incorrecto produce un HTTP 404 con el código `DeploymentNotFound`, y una edición devuelve un PNG cuyo tamaño no siempre coincide con el de la imagen de entrada (una imagen de entrada de 768 x 768 volvió como una de 1024 x 1024), así que consulta el tamaño del resultado en lugar de darlo por sentado.

### Qué necesitas

- Una suscripción de Azure y un recurso de Microsoft Foundry.
- Un modelo de imágenes MAI implementado. Para implementarlo se necesita un rol como Colaborador de Cognitive Services.
- Permiso para llamar al modelo. No pudimos determinar qué rol del plano de datos necesita Entra ID, así que consúltalo con el propietario del recurso.
- Python 3 (las pruebas sin conexión se ejecutaron con la versión 3.13).

## Configuración

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Establece estas variables de entorno. El cuaderno las lee y nunca las muestra.

| Variable | Significado |
|---|---|
| `MAI_ENDPOINT` | La dirección de tu recurso, por ejemplo `https://<resource>.services.ai.azure.com` (sin ninguna ruta al final) |
| `MAI_IMAGE_DEPLOYMENT` | El nombre que asignaste a tu implementación. No hay ningún valor predeterminado. |
| `MAI_API_KEY` | Opcional. Si no se establece, el código inicia sesión con Microsoft Entra ID. |

**Es preferible usar Entra ID.** Utiliza tu propio inicio de sesión (por ejemplo, después de `az login`) y no hay ningún secreto que pueda filtrarse. Usa una clave solo si es imprescindible, guárdala en una variable de entorno y nunca la pegues en un cuaderno ni la incluyas en una confirmación.

## Ejecutar el laboratorio

Abre [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) y ejecuta las celdas una por una. El cuaderno hará lo siguiente:

1. Conectarse y comprobar la configuración antes de enviar nada.
2. Generar una imagen de una taza.
3. Editar esa imagen.
4. Dibujar un boceto sencillo con Pillow y convertirlo en una imagen.
5. Comparar una indicación vaga con una específica.
6. Mostrar cuánto queda de tu presupuesto.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) es un cliente pequeño que puedes leer. Comprueba los tamaños de imagen **antes de** enviarlas: cada lado debe medir al menos 768 píxeles y el total no debe superar 1,048,576 píxeles de forma predeterminada (el límite documentado más estricto, para que funcione en todas partes). Algunos modelos permiten más; la tarjeta del modelo MAI Image 2.7 indica 4,194,304. Puedes pasar valores mayores con `Limits` si tu modelo lo permite.

Para ejecutar las pruebas sin conexión (no se necesita Azure):

```bash
python -m unittest discover -s tests -v
```

## Usa las imágenes de forma responsable

Los modelos de imágenes aún pueden generar imágenes dañinas o injustas, incluso con los filtros de seguridad de Microsoft. Learn señala la violencia, el contenido sexual, las figuras públicas y las marcas registradas como áreas de riesgo.

- **No** generes ni edites imágenes de personas reales sin su consentimiento, ni con el fin de imitar a alguien.
- **No** edites fotos de menores. Las ediciones fotorrealistas de menores están bloqueadas de forma predeterminada.
- **No** uses datos personales confidenciales como indicaciones o imágenes de entrada.
- Las personas generadas pueden reflejar sesgos presentes en los datos de entrenamiento. Evalúa el conjunto completo, no una sola imagen.
- **Indica que fue generada por IA** cuando compartas una imagen. No encontramos ninguna descripción de funciones integradas de procedencia ni de metadatos de marca de agua en el artículo que leímos, así que no des por sentado que el archivo lo indica por sí mismo.

Si un filtro bloquea una solicitud, el código genera `MAIContentFilterError`. El formato real del error no está documentado, así que el código lo detecta buscando en el mensaje. Considéralo una aproximación.

## Más información

- [Implementar y usar modelos de imágenes MAI en Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Calendario de retirada de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Ejemplos de Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (busca las `mai-image` carpetas)
- Lecciones relacionadas: [GAN](../10-GANs/README.md) y [Redes multimodales](../../X-Extras/X1-MultiModal/README.md)

## Tarea

Realiza la [tarea](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->