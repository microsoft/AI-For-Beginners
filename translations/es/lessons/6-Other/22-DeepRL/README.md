# Aprendizaje profundo por refuerzo

Aprendizaje por refuerzo (RL) se considera uno de los paradigmas básicos del aprendizaje automático, junto con el aprendizaje supervisado y el no supervisado. Mientras que en el aprendizaje supervisado nos basamos en un conjunto de datos con resultados conocidos, el RL se basa en **aprender haciendo**. Por ejemplo, cuando vemos un juego de computadora por primera vez, empezamos a jugar, incluso sin conocer las reglas, y pronto podemos mejorar nuestras habilidades simplemente jugando y ajustando nuestro comportamiento.

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Para llevar a cabo el RL, necesitamos:

* Un **entorno** o **simulador** que establezca las reglas del juego. Debemos poder ejecutar experimentos en el simulador y observar los resultados.
* Una **función de recompensa**, que indique el éxito de nuestro experimento. Si estamos aprendiendo a jugar a un juego de computadora, la recompensa sería nuestra puntuación final.

Un agente usa las recompensas para ajustar su comportamiento a lo largo de muchos episodios, aunque no es necesario que cada episodio mejore. Algunos entornos proporcionan retroalimentación después de cada acción, mientras que otros ofrecen recompensas escasas o diferidas. Una sola recompensa no siempre revela cuánto contribuyó una acción anterior al resultado final.

Durante el RL, normalmente realizamos muchos experimentos. En cada experimento, debemos equilibrar el seguimiento de la estrategia óptima que hemos aprendido hasta el momento (**explotación**) y la exploración de nuevos estados posibles (**exploración**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) es el sucesor mantenido de OpenAI Gym. Ofrece una interfaz común para entornos como CartPole y Mountain Car; algunos entornos requieren paquetes adicionales. Consulta la [guía básica de uso](https://gymnasium.farama.org/introduction/basic_usage/) para la configuración.

> Los cuadernos de CartPole que aparecen a continuación usan Gymnasium. Uno usa TensorFlow y dos usan PyTorch. La visualización opcional requiere el paquete `classic-control` adicional (`pip install "gymnasium[classic-control]"`) y una pantalla. Los resultados del entrenamiento varían de una ejecución a otra, y puede que el agente necesite más entrenamiento para mantener el poste en equilibrio.

## Equilibrio de CartPole

Probablemente todos hayan visto dispositivos modernos de equilibrio como el *Segway* o los *patinetes giroscópicos*. Pueden mantener el equilibrio automáticamente ajustando sus ruedas en respuesta a una señal de un acelerómetro o giroscopio. En esta sección, aprenderemos a resolver un problema similar: equilibrar un poste. Se parece a la situación en la que un artista de circo debe equilibrar un poste en la mano, pero este equilibrio del poste solo ocurre en 1D.

Una versión simplificada del equilibrio se conoce como el problema **CartPole** En el mundo de CartPole, tenemos un deslizador horizontal que puede moverse a izquierda o derecha, y el objetivo es equilibrar un poste vertical sobre él mientras se mueve.

<img alt="a cartpole" src="../../../../../translated_images/es/cartpole.f52a67f27e058170.webp" width="200"/>

Para crear y usar este entorno, necesitamos unas pocas líneas de código Python:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Se puede acceder a todos los entornos exactamente de la misma manera:
* `env.reset()` inicia un episodio. Devuelve la primera observación y un `info` diccionario con información adicional.
* `env.step(action)` realiza una acción y devuelve cinco valores: la siguiente observación, la recompensa, `terminated`, `truncated` y `info`.
  * `terminated` es `True` cuando la tarea llega a un estado final. En CartPole, esto ocurre cuando el poste se inclina demasiado o el carrito se aleja demasiado del centro.
  * `truncated` es `True` cuando un límite externo, como un número máximo de pasos, detiene el episodio.
  * Cualquiera de los dos termina el episodio, así que repetimos el ciclo hasta que `terminated or truncated`.

¿Por qué hay dos indicadores? Tras agotarse el límite de tiempo, el poste podría haber seguido en equilibrio, por lo que un algoritmo de aprendizaje puede usar su propia estimación de la recompensa que aún queda por recibir. Aprender a partir de una estimación propia de la recompensa futura, en lugar de esperar las recompensas reales, se denomina **aprendizaje por arranque**. Después de una caída ya no se puede obtener nada más, así que no hay nada que estimar. Volverás a encontrar esta idea en los cuadernos de actor-crítico.

Este ejemplo se ejecuta sin pantalla y usa una política aleatoria, por lo que no entrena a ningún agente. Para abrir una ventana visual, crea un entorno independiente con `render_mode="human"`; para renderizar se necesita una pantalla compatible y las dependencias de classic-control.

> Muchos tutoriales antiguos se escribieron para versiones anteriores del paquete `gym` , en las que `step()` devuelve cuatro valores. Si ves `ValueError: too many values to unpack (expected 4)`, el código espera cuatro valores; Gymnasium devuelve cinco, como se muestra arriba.

En el ejemplo anterior realizamos una acción aleatoria en cada paso, por eso el experimento dura muy poco:

![CartPole sin equilibrio](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

El objetivo de un algoritmo de RL es entrenar un modelo, la llamada **política** &pi; , que devuelve la acción en respuesta a un estado dado. También podemos considerar que la política es probabilística; por ejemplo, para cualquier estado *s* y acción *a* devolverá la probabilidad &pi;(*a*|*s*) de que debamos realizar *a* en el estado *s*.

## Algoritmo de gradientes de política

La forma más evidente de modelar una política es crear una red neuronal que reciba los estados como entrada y devuelva las acciones correspondientes (o, mejor dicho, las probabilidades de todas las acciones). En cierto sentido, sería similar a una tarea normal de clasificación, con una diferencia importante: no sabemos de antemano qué acciones deberíamos realizar en cada paso.

La idea aquí es estimar esas probabilidades. Para cada paso calculamos un **retorno descontado**: la recompensa de ese paso más las recompensas futuras, ponderadas por potencias sucesivas de &gamma; (por ejemplo, 0,99). Así, las recompensas más lejanas en el futuro tienen menos peso desde la perspectiva de ese paso. La actualización de la política aumenta la probabilidad de las acciones asociadas a retornos más altos.

> Obtén más información sobre el algoritmo de gradientes de política y míralo en acción en el [cuaderno de ejemplo](CartPole-RL-TF.ipynb).

## Algoritmo de actor-crítico

Una versión mejorada del enfoque de gradientes de política se llama **actor-crítico**. La idea principal es entrenar la red neuronal para que devuelva dos cosas:

* La política, que determina qué acción realizar. Esta parte se llama **actor**
* La estimación de la recompensa total que podemos esperar obtener en este estado; esta parte se llama **crítico**.

A diferencia de los papeles adversarios en una [GAN](../../4-ComputerVision/10-GANs/README.md), el actor y el crítico colaboran: el crítico estima el retorno esperado y ayuda a entrenar al actor. Pueden compartir algunas capas de la red.

Como conocemos tanto las recompensas acumuladas reales como los resultados que devuelve el crítico durante el experimento, es relativamente fácil crear una función de pérdida que minimice la diferencia entre ambos. Así obtenemos la **pérdida del crítico**. Podemos calcular la **pérdida del actor** usando el mismo enfoque que en el algoritmo de gradientes de política.

Después de ejecutar uno de esos algoritmos, podemos esperar que nuestro CartPole se comporte así:

![un CartPole en equilibrio](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL basado en valores: redes Q profundas (DQN)

Los métodos de gradientes de política, incluido el actor-crítico, aprenden la **política** directamente. Otra familia de algoritmos de RL aprende cuán **valiosa** es cada acción y luego deriva la política a partir de esos valores.

El elemento central es la **función Q** (Q significa *calidad*). *Q*(*s*, *a*) es la recompensa total descontada que esperamos obtener si realizamos la acción *a* en el estado *s*, y luego seguimos jugando lo mejor posible. Si conociéramos *Q*, la política sería trivial: en cada estado simplemente elegiríamos la acción con el valor más alto:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ En la sección de actor-crítico, el *crítico* estimaba el valor de un **estado** *V*(*s*). La función Q es similar, pero estima el valor de un **par estado-acción**, , lo que nos permite elegir entre acciones sin un actor independiente.

### La ecuación de Bellman

La función Q tiene una buena propiedad recursiva. El valor de realizar la acción *a* en el estado *s* es la recompensa *r* que obtenemos de inmediato, más el valor descontado de la mejor acción en el siguiente estado *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Aquí, &gamma; es el mismo factor de descuento que usamos para los gradientes de política. El **aprendizaje Q** clásico almacena *Q* en una tabla (una fila por estado y una columna por acción) y acerca repetidamente cada entrada al lado derecho de esta ecuación. La tasa de aprendizaje &alpha; controla el tamaño de cada actualización:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Una tabla solo funciona cuando hay pocos estados. En CartPole, el estado consta de 4 números continuos, por lo que hay infinitos estados. La idea de la **red Q profunda (DQN)** es reemplazar la tabla por una red neuronal que recibe un estado y devuelve un valor Q por acción (para CartPole, dos números: «empujar a la izquierda» y «empujar a la derecha»). La entrenamos como un modelo de regresión, donde el objetivo se obtiene de la ecuación de Bellman:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

El cuaderno usa la **pérdida de Huber** (`smooth_l1_loss` con su umbral predeterminado de 1): es cuadrática para errores pequeños y lineal para errores grandes, por lo que los errores grandes ocasionales influyen menos que con el error cuadrático. Solo `terminated` limita la recompensa futura. Un truncamiento por límite de tiempo termina el ciclo del episodio, pero permite seguir usando el arranque a partir de la observación final.

### Trucos que hacen funcionar DQN

Entrenar una red con sus propias predicciones es inestable, porque el objetivo cambia constantemente mientras aprendemos y porque los pasos consecutivos de un episodio están muy correlacionados (a diferencia de los ejemplos mezclados aleatoriamente en un conjunto de datos normal). El algoritmo DQN, que se hizo famoso por los [resultados de DeepMind en juegos de Atari](https://www.nature.com/articles/nature14236), utiliza tres componentes para resolverlo:

* **Memoria de repetición**. Almacenamos cada transición (*s*, *a*, *r*, *s'*, *terminada*) en una memoria grande y entrenamos con pequeños lotes aleatorios extraídos de ella. Esto reduce la correlación entre los ejemplos de un lote y nos permite reutilizar cada experiencia muchas veces.
* **Red objetivo**. Mantenemos una segunda copia de la red que se usa únicamente para calcular los objetivos y la actualizamos lentamente (copiamos los pesos de vez en cuando o los ajustamos ligeramente en cada paso). El objetivo permanece estable durante un tiempo, lo que hace que el problema de regresión sea mucho más estable.
* **&epsilon;-greedy (exploración)**. Con probabilidad &epsilon; realizamos una acción aleatoria; de lo contrario, elegimos la acción con el valor Q más alto. Empezamos con &epsilon; cerca de 1 (principalmente **exploración**) y la reducimos gradualmente (cada vez más **explotación**), que es exactamente el equilibrio que comentamos al principio de esta lección.

### Métodos basados en valores frente a métodos basados en políticas

| | **Basados en valores** (aprendizaje Q, DQN) | **Basados en políticas** (gradientes de política, actor-crítico) |
|---|---|---|
| Qué aprende la red | Valor Q de cada acción | Probabilidad de cada acción (y, en el caso del actor-crítico, el valor del estado) |
| Cómo elegimos una acción | El valor Q más alto (la política es *implícita*) | Muestrear de la red de políticas (la política es *explícita*) |
| Espacio de acciones | Solo acciones discretas (debemos calcular el máximo entre las acciones) | Discretas o continuas |
| Exploración | &epsilon;-greedy, añadido manualmente | Surge de la aleatoriedad de la propia política |
| Reutilización de datos | Alta: las experiencias antiguas siguen siendo útiles (memoria de repetición) | Baja: normalmente cada experiencia se usa para una actualización |
| Debilidad habitual | Puede ser inestable y sensible a los hiperparámetros | Alta varianza; se necesitan muchos episodios |

**¿Cuál deberías elegir?** DQN es una opción para un conjunto pequeño de acciones discretas, como empujar el carrito de CartPole a la izquierda o a la derecha. Para acciones continuas, como el par de una articulación robótica, considera un método de gradientes de política o de actor-crítico diseñado para acciones continuas. La tabla describe estas implementaciones introductorias, no todas las variantes de cada método.

## ✍️ Ejercicios: gradientes de política, actor-crítico y DQN

Continúa aprendiendo con los siguientes cuadernos:

* [RL en TensorFlow](CartPole-RL-TF.ipynb)
* [RL en PyTorch](CartPole-RL-PyTorch.ipynb)
* [Red Q profunda (DQN) en PyTorch](CartPole-DQN-PyTorch.ipynb)

### Registro de ejecución de DQN

**EJECUTADO COMPLETO, 12 de diciembre de 2026:** Las 11 celdas de código se ejecutaron en un contenedor Docker Linux limpio, sin acceso a la red, con Python 3.12.16, PyTorch 2.15.0+cu132 (solo CPU), Gymnasium 1.4.0, NumPy 1.26.4 y Matplotlib 3.9.4. El contenedor tenía un límite de dos CPU; PyTorch utilizó un hilo de CPU. El entrenamiento con la semilla 0 ejecutó los 400 episodios y 46.301 pasos del entorno. El tiempo de entrenamiento fue de 83,2 segundos; el cuaderno completo tardó 89,688 segundos.

El mejor promedio de entrenamiento de 20 episodios del punto de control seleccionado fue de 282.4. En 10 episodios de evaluación independientes (semillas 10000-10009), la política codiciosa obtuvo una recompensa media de 277.6, una desviación estándar de 60.3 y un rango de 188-420. La referencia aleatoria de 50 episodios (semillas 10000-10049) obtuvo una media de 20.2, una desviación estándar de 8.0 y un rango de 9-50. El cuaderno incluye los resultados reales y la gráfica de entrenamiento. Esta ejecución superó las acciones aleatorias, pero no **logró** resolver CartPole con su límite de 500 pasos.

**NO EJECUTADO:** Ejecución en GPU, renderizado interactivo, otros sistemas operativos y los experimentos opcionales del desafío. Estos resultados describen una semilla de entrenamiento, no la fiabilidad entre semillas ni una garantía para otro ordenador.

## Otras tareas de RL

El aprendizaje por refuerzo es hoy en día un campo de investigación en rápido crecimiento. Algunos ejemplos interesantes de aprendizaje por refuerzo son:

* Enseñar a un ordenador a jugar a **juegos de Atari**. Un agente puede usar imágenes de pantalla como observaciones y una CNN para extraer características; el entorno proporciona la recompensa. Los entornos de Atari requieren el paquete independiente `ale-py` ; consulta la [guía de instalación de Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Enseñar a un ordenador a jugar a juegos de mesa, como el ajedrez y el Go. En 2017, **AlphaZero** aprendió ajedrez, shogi y Go desde cero jugando contra sí mismo y mejorando en cada paso.
* En la industria, el RL se usa para crear sistemas de control mediante simulación. Microsoft Project Bonsai se creó para ese propósito, pero ya no está disponible (se ha eliminado su página del producto).

## Conclusión

Hemos presentado tres formas de entrenar agentes a partir de recompensas: gradientes de política, aprendizaje actor-crítico y redes Q profundas. Los resultados dependen del entorno, el algoritmo y las elecciones aleatorias, por lo que una ejecución de entrenamiento no siempre tiene éxito. Esto es normal en el aprendizaje por refuerzo, y volver a intentarlo con más entrenamiento u otros ajustes forma parte del trabajo.

Para evaluar a un agente de forma justa:

* Anota las versiones de las bibliotecas, los hiperparámetros, el entorno y las semillas aleatorias que utilizaste.
* Prueba la política entrenada en episodios separados, con semillas que no hayas usado durante el entrenamiento.
* Compárala con un agente que elija acciones aleatorias.
* Informa del promedio y la dispersión de los retornos en muchos episodios y varias ejecuciones de entrenamiento, no solo de tu mejor puntuación.

Las semillas facilitan la repetición de una ejecución, pero los resultados aún pueden variar en otro hardware o software.

Este es solo el comienzo de tu recorrido por el RL. El desafío y la tarea de abajo te permiten practicar, y un curso aparte es la mejor manera de profundizar.

## 🚀 Desafío

Explora las aplicaciones enumeradas en la sección «Otras tareas de RL» e intenta implementar una!

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Repaso y estudio autónomo

Aprende más sobre el aprendizaje por refuerzo clásico en nuestro [plan de estudios de Machine Learning para principiantes](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Mira [este excelente video](https://www.youtube.com/watch?v=qv6UVOQ0F44) que explica cómo un ordenador puede aprender a jugar a Super Mario.

## Tarea: [Entrena un Mountain Car](lab/README.md)

El objetivo de esta tarea es entrenar un agente en otro entorno de Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->