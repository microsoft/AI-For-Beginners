# Algoritmos genéticos

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Algoritmos genéticos** (AG) se basan en un **enfoque evolutivo** de la IA, en el que una población de soluciones candidatas evoluciona para buscar una buena solución. Los algoritmos genéticos no garantizan un resultado óptimo. El método fue propuesto en 1975 por [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Los algoritmos genéticos se basan en las siguientes ideas:

* Las soluciones válidas al problema se pueden representar como **genes**
* **El cruce** nos permite combinar dos soluciones para obtener una nueva solución válida
* **La selección** se utiliza para seleccionar soluciones más óptimas mediante alguna **función de aptitud**
* **Las mutaciones** se introducen para desestabilizar la optimización y sacarnos del mínimo local

Si quieres implementar un algoritmo genético, necesitas lo siguiente:

 * Encontrar un método para codificar las soluciones de nuestro problema usando **genes** g&in;&Gamma;
 * En el conjunto de genes &Gamma; debemos definir una **función de aptitud** fit: &Gamma;&rightarrow;**R**. Los valores más pequeños de la función corresponden a mejores soluciones.
 * Definir un **mecanismo de cruce** para combinar dos genes y obtener una nueva solución válida, cruce: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Definir un **mecanismo de mutación** mutación: &Gamma;&rightarrow;&Gamma;.

En muchos casos, el cruce y la mutación son algoritmos bastante sencillos para manipular genes como secuencias numéricas o vectores de bits.

La implementación específica de un algoritmo genético puede variar según el caso, pero la estructura general es la siguiente:

1. Seleccionar una población inicial G&subset;&Gamma;
2. Seleccionar aleatoriamente una de las operaciones que se realizarán en este paso: cruce o mutación
3. **Cruce**:
  * Seleccionar aleatoriamente dos genes g<sub>1</sub>, g<sub>2</sub> &in; G
  * Calcular el cruce g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Si fit(g)<fit(g<sub>1</sub>) o fit(g)<fit(g<sub>2</sub>) - reemplazar el gen correspondiente de la población por g.
4. **Mutación** - seleccionar un gen aleatorio g&in;G y reemplazarlo por mutate(g)
5. Repetir desde el paso 2 hasta obtener un valor de fit suficientemente pequeño o alcanzar el límite de pasos.

## Tareas habituales

Entre las tareas que suelen resolverse con algoritmos genéticos se incluyen:

1. Optimización de horarios
1. Empaquetamiento óptimo
1. Corte óptimo
1. Aceleración de la búsqueda exhaustiva

## ✍️ Ejercicios: algoritmos genéticos

Continúa aprendiendo en los siguientes cuadernos:

Ve a [este cuaderno](Genetic.ipynb) para ver dos ejemplos del uso de algoritmos genéticos:

1. Reparto equitativo del tesoro
1. Problema de las 8 reinas

## Conclusión

Los algoritmos genéticos se utilizan para resolver muchos problemas, incluidos los de logística y búsqueda. Este campo está inspirado en investigaciones que combinaron temas de psicología e informática. 

## 🚀 Desafío

«Los algoritmos genéticos son fáciles de implementar, pero es difícil entender su comportamiento» [fuente](https://wikipedia.org/wiki/Genetic_algorithm) Investiga para encontrar una implementación de un algoritmo genético, por ejemplo, para resolver un sudoku, y explica cómo funciona con un esquema o un diagrama de flujo.

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Repaso y estudio autónomo

Mira [este excelente video](https://www.youtube.com/watch?v=qv6UVOQ0F44) que explica cómo una computadora puede aprender a jugar a Super Mario usando redes neuronales entrenadas con algoritmos genéticos. Aprenderemos más sobre cómo las computadoras aprenden a jugar a juegos como ese [en la siguiente sección](../22-DeepRL/README.md).

## [Tarea: ecuación diofántica](Diophantine.ipynb)

Tu objetivo es resolver la llamada **ecuación diofántica** —una ecuación con raíces enteras. Por ejemplo, considera la ecuación a+2b+3c+4d=30. Debes encontrar las raíces enteras que satisfacen esta ecuación.

*Esta tarea está inspirada en [esta publicación](https://habr.com/post/128704/).*

Pistas:

1. Puedes considerar que las raíces están en el intervalo [0;30]
1. Como gen, considera usar la lista de valores de las raíces

Usa [Diophantine.ipynb](Diophantine.ipynb) como punto de partida.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->