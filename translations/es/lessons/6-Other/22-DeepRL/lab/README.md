# Entrenar a Mountain Car para escapar

Trabajo de laboratorio de [Currículo de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarea

Tu objetivo es entrenar a un agente de aprendizaje por refuerzo para controlar [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) en Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/es/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## El entorno

Mountain Car consiste en un coche atrapado dentro de un valle. El objetivo es llegar a la bandera en la colina de la derecha. Las acciones son acelerar hacia la izquierda, acelerar hacia la derecha o no acelerar. Las observaciones son la posición y la velocidad. Cada paso tiene una recompensa de -1; un episodio termina al alcanzar el objetivo o se trunca al llegar al límite de tiempo.

## Cuaderno inicial

Comienza el laboratorio abriendo [MountainCar.ipynb](MountainCar.ipynb)

## Qué hacer

Adapta el código de CartPole de la lección a Mountain Car. Gymnasium ofrece a todos los entornos la misma interfaz, pero tu algoritmo debe seguir ajustándose a las observaciones, acciones, recompensas y condiciones de finalización de cada entorno. Mountain Car tiene dos observaciones (posición y velocidad) y tres acciones, y sus recompensas son distintas de las de CartPole.

Cuando termines, prueba tu política entrenada en muchos episodios independientes y compárala con la referencia aleatoria del cuaderno. Anota las semillas y la configuración para que otras personas puedan repetir tu ejecución.

## Conclusión

Gymnasium ofrece a todos los entornos la misma interfaz, así que probar un algoritmo de aprendizaje por refuerzo en un entorno nuevo suele ser sencillo. Aun así, tienes que comprobar que el algoritmo se ajuste a las observaciones, acciones y recompensas del entorno.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->