# Clasificación multiclase con perceptrón

Práctica de laboratorio del [Plan de estudios de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarea

Usando el código que desarrollamos en esta lección para la clasificación binaria de dígitos manuscritos de MNIST, crea un clasificador multiclase que pueda reconocer cualquier dígito. Calcula la precisión de clasificación en los conjuntos de entrenamiento y prueba e imprime la matriz de confusión.

## Sugerencias

1. Para cada dígito, crea un conjunto de datos para un clasificador binario de «este dígito frente a todos los demás»
1. Entrena 10 perceptrones diferentes para la clasificación binaria (uno para cada dígito)
1. Define una función que clasifique un dígito de entrada

> **Sugerencia**: Si combinamos los pesos de los 10 perceptrones en una sola matriz, deberíamos poder aplicar los 10 perceptrones a los dígitos de entrada mediante una sola multiplicación de matrices. Luego, podemos encontrar el dígito más probable simplemente aplicando la operación `argmax` a la salida.

## Iniciar el cuaderno

Inicia el laboratorio abriendo [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->