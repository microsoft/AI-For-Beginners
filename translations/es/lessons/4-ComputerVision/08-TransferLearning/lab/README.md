# Clasificación de mascotas de Oxford mediante aprendizaje por transferencia

Tarea de laboratorio del [Plan de estudios de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarea

Imagina que necesitas desarrollar una aplicación para una guardería de mascotas para catalogar todas las mascotas. Una de las mejores funciones de una aplicación de este tipo sería descubrir automáticamente la raza a partir de una fotografía. En esta tarea, usaremos el aprendizaje por transferencia para clasificar imágenes de mascotas de la vida real del [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) conjunto de datos de mascotas.

## El conjunto de datos

Usaremos el conjunto de datos original de [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) conjunto de datos de mascotas, que contiene 37 razas diferentes de perros y gatos.

Para descargar el conjunto de datos, usa este fragmento de código:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Cuaderno de inicio

Inicia el laboratorio abriendo [OxfordPets.ipynb](OxfordPets.ipynb)

## Idea clave

El aprendizaje por transferencia y las redes preentrenadas nos permiten resolver problemas de clasificación de imágenes del mundo real con relativa facilidad. Sin embargo, las redes preentrenadas funcionan bien con imágenes de tipos similares y, si empezamos a clasificar imágenes muy diferentes (por ejemplo, imágenes médicas), es probable que obtengamos resultados mucho peores.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->