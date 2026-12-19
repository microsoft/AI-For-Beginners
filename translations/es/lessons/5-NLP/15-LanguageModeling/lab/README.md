# Entrenar un modelo Skip-Gram

Trabajo práctico del plan de estudios de [IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarea

En este laboratorio, te proponemos entrenar un modelo Word2Vec con la técnica Skip-Gram. Entrena una red con incrustaciones para predecir palabras vecinas en una ventana Skip-Gram de $N$tokens de ancho. Puedes usar el [código de esta lección](../CBoW-TF.ipynb)y modificarlo ligeramente.

## El conjunto de datos

Puedes usar cualquier libro. Encontrarás muchos textos gratuitos en [Project Gutenberg](https://www.gutenberg.org/), por ejemplo, aquí tienes un enlace directo a [Las aventuras de Alicia en el país de las maravillas](https://www.gutenberg.org/files/11/11-0.txt)) de Lewis Carroll. También puedes usar las obras de Shakespeare, que puedes obtener con el siguiente código:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## ¡Explora!

Si tienes tiempo y quieres profundizar en el tema, intenta explorar varias cosas:

* ¿Cómo afecta el tamaño de las incrustaciones a los resultados?
* ¿Cómo afectan al resultado los distintos estilos de texto?
* Elige varias palabras de tipos muy distintos y sus sinónimos, obtén sus representaciones vectoriales, aplica PCA para reducir las dimensiones a 2 y represéntalas en un gráfico bidimensional. ¿Observas algún patrón?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->