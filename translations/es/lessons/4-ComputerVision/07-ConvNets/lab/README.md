# Clasificación de rostros de mascotas

Práctica de laboratorio del [Plan de estudios de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarea

Imagina que necesitas desarrollar una aplicación para una guardería de mascotas que permita catalogarlas todas. Una de las funciones más útiles de una aplicación así sería identificar automáticamente la raza a partir de una fotografía. Esto se puede lograr con éxito mediante redes neuronales.

Debes entrenar una red neuronal convolucional para clasificar distintas razas de gatos y perros usando **Pet Faces** conjunto de datos.

## El conjunto de datos

Usaremos el [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), que contiene imágenes de 37 razas distintas de perros y gatos.

![Conjunto de datos con el que trabajaremos](../../../../../../translated_images/es/data.50b2a9d5484bdbf0.webp)

Para descargar el conjunto de datos, usa este fragmento de código:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Nota:** Las imágenes de Oxford-IIIT Pet Dataset están organizadas por nombre de archivo (por ejemplo, `Abyssinian_1.jpg`, `Bengal_2.jpg`). El cuaderno incluye código para organizar estas imágenes en subdirectorios específicos de cada raza y facilitar la clasificación.

## Inicio del cuaderno

Comienza el laboratorio abriendo [PetFaces.ipynb](PetFaces.ipynb)

## Conclusión

Has resuelto desde cero un problema relativamente complejo de clasificación de imágenes! Había bastantes clases y, aun así, lograste obtener una precisión razonable! También tiene sentido medir la precisión top-k, porque es fácil confundir algunas clases que no se distinguen claramente ni siquiera para los seres humanos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->