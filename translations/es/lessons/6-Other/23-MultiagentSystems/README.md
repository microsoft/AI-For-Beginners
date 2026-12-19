# Sistemas multiagente

Una de las formas posibles de alcanzar la inteligencia es el llamado enfoque **emergente** (o **sinérgico**) que se basa en el hecho de que el comportamiento combinado de muchos agentes relativamente simples puede dar lugar a un comportamiento global más complejo (o inteligente) del sistema en su conjunto. En teoría, esto se basa en los principios de [Inteligencia colectiva](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergentismo](https://en.wikipedia.org/wiki/Emergentism) y [Cibernética evolutiva](https://en.wikipedia.org/wiki/Global_brain), que sostienen que los sistemas de nivel superior adquieren cierto valor añadido cuando se combinan adecuadamente a partir de sistemas de nivel inferior (el llamado *principio de transición metasistémica*).

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/45)

La dirección de **los sistemas multiagente** surgió en la IA en la década de 1990 como respuesta al crecimiento de Internet y de los sistemas distribuidos. Uno de los libros de texto clásicos de IA, [Inteligencia artificial: un enfoque moderno](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), se centra en la perspectiva de la IA clásica desde el punto de vista de los sistemas multiagente.

Un concepto central del enfoque multiagente es el de **agente** : una entidad que vive en un **entorno**, que puede percibir y sobre el que puede actuar. Esta es una definición muy amplia, y existen muchos tipos y clasificaciones de agentes:

* Según su capacidad de razonar:
   - **Reactivos** los agentes suelen tener un comportamiento simple de tipo solicitud-respuesta
   - **Deliberativos** los agentes emplean algún tipo de razonamiento lógico y/o capacidades de planificación
* Según el lugar donde el agente ejecuta su código:
   - **Estáticos** los agentes funcionan en un nodo de red dedicado
   - **Móviles** los agentes pueden trasladar su código entre nodos de red
* Según su comportamiento:
   - **Los agentes pasivos** no tienen objetivos específicos. Estos agentes pueden reaccionar a estímulos externos, pero no inician acciones por sí mismos. 
   - **Los agentes activos** tienen objetivos que persiguen
   - **Los agentes cognitivos** implican planificación y razonamiento complejos

Hoy en día, los sistemas multiagente se utilizan en diversas aplicaciones:

* En los juegos, muchos personajes no jugadores emplean algún tipo de IA y pueden considerarse agentes inteligentes
* En la producción de video, el renderizado de escenas 3D complejas que incluyen multitudes suele realizarse mediante simulación multiagente
* En el modelado de sistemas, el enfoque multiagente se utiliza para simular el comportamiento de un modelo complejo. Por ejemplo, se ha utilizado con éxito para predecir la propagación de la COVID-19 en todo el mundo. También puede usarse para modelar el tráfico de una ciudad y observar cómo reacciona a los cambios en las normas de tránsito.
* En los sistemas de automatización complejos, cada dispositivo puede actuar como un agente independiente, lo que hace que el sistema en su conjunto sea menos monolítico y más robusto.

No dedicaremos mucho tiempo a profundizar en los sistemas multiagente, pero consideraremos un ejemplo de **modelado multiagente**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) es un entorno de modelado multiagente basado en una versión modificada del lenguaje de programación [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Este lenguaje se desarrolló para enseñar conceptos de programación a niños y permite controlar un agente llamado **tortuga**, que puede moverse dejando un rastro. Esto permite crear figuras geométricas complejas, una forma muy visual de entender el comportamiento de un agente.

En NetLogo podemos crear muchas tortugas usando el comando `create-turtles` . Luego podemos indicar a todas las tortugas que realicen algunas acciones (en el ejemplo de abajo, cada tortuga avanza 10 pasos):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Por supuesto, no resulta interesante que todas las tortugas hagan lo mismo, así que podemos agruparlas en `ask` grupos; por ejemplo, las que están cerca de un punto determinado. También podemos crear tortugas de distintas *razas* usando el comando `breed [cats cat]` . Aquí `cat` es el nombre de una raza y debemos especificar tanto la palabra en singular como en plural, porque distintos comandos usan formas diferentes para mayor claridad.

> ✅ No vamos a aprender el lenguaje NetLogo en sí; puedes consultar el excelente [Diccionario interactivo de NetLogo para principiantes](https://ccl.northwestern.edu/netlogo/bind/) si te interesa aprender más.

Puedes [descargar](https://ccl.northwestern.edu/netlogo/download.shtml) e instalar NetLogo para probarlo.

### Biblioteca de modelos

Una de las grandes ventajas de NetLogo es que incluye una biblioteca de modelos funcionales que puedes probar. Ve a **Archivo &rightarrow; Biblioteca de modelos**, y encontrarás muchas categorías de modelos entre las que elegir.

<img alt="NetLogo Models Library" src="../../../../../translated_images/es/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Captura de pantalla de la biblioteca de modelos, de Dmitry Soshnikov

Puedes abrir uno de los modelos, por ejemplo **Biología &rightarrow; Vuelo en bandada**.

### Principios principales

Al abrir el modelo, llegarás a la pantalla principal de NetLogo. Aquí se muestra un modelo de ejemplo que describe la población de lobos y ovejas, con recursos limitados: (hierba).

![Pantalla principal de NetLogo](../../../../../translated_images/es/NetLogo-Main.32653711ec1a01b3.webp)

> Captura de pantalla de Dmitry Soshnikov

En esta pantalla puedes ver:

* La sección **Interfaz** que contiene:
  - El campo principal, donde viven todos los agentes
  - Distintos controles: botones, controles deslizantes, etc.
  - Gráficos que puedes usar para mostrar los parámetros de la simulación
* La pestaña **Código** que contiene el editor donde puedes escribir un programa de NetLogo

En la mayoría de los casos, la interfaz tendrá un botón de **Configuración** , que inicializa el estado de la simulación, y un botón de **Iniciar** que comienza la ejecución. Estos botones se gestionan mediante los controladores correspondientes en el código, que tienen este aspecto:

```netlogo
to go
...
end
```

El mundo de NetLogo consta de los siguientes objetos:

* **Agentes** (tortugas) que pueden desplazarse por el campo y hacer algo. Se dan órdenes a los agentes mediante la sintaxis `ask turtles [...]` , y el código entre corchetes lo ejecutan todos los agentes en *modo tortuga*.
* **Parcelas** son áreas cuadradas del campo donde viven los agentes. Puedes referirte a todos los agentes de una misma parcela o cambiar los colores de las parcelas y algunas otras propiedades. También puedes usar `ask patches` para hacer algo.
* **Observador** es un agente único que controla el mundo. Todos los controladores de botones se ejecutan en *modo observador*.

> **Nota:** En NetLogo, `ask` envía las órdenes a cada agente de un grupo (como todas las tortugas) de una en una y en orden aleatorio, no todas a la vez. El orden puede afectar los resultados (consulta la [guía de programación de NetLogo](https://docs.netlogo.org/programming.html#ask)). Aun así, basta con escribir un poco de código para los agentes individuales para crear un comportamiento complejo en el conjunto de la simulación.

### Vuelo en bandada

Como ejemplo de comportamiento multiagente, consideremos el **[vuelo en bandada](https://en.wikipedia.org/wiki/Flocking_(behavior))**. . Es un patrón complejo muy parecido a la forma en que vuelan las bandadas de pájaros. Al observarlos volar, podrías pensar que siguen algún tipo de algoritmo colectivo o que poseen alguna forma de *inteligencia colectiva*. Sin embargo, este comportamiento complejo surge cuando cada agente individual (, en este caso un *pájaro*) , solo observa a otros agentes que se encuentran a poca distancia y sigue tres reglas sencillas:

* **Alineación** : se dirige hacia el rumbo promedio de los agentes vecinos
* **Cohesión** : intenta dirigirse hacia la posición promedio de sus vecinos (*atracción de largo alcance*)
* **Separación** : cuando se acerca demasiado a otros pájaros, intenta alejarse (*repulsión de corto alcance*)

Puedes ejecutar el ejemplo de vuelo en bandada y observar el comportamiento. También puedes ajustar parámetros como el *grado de separación*, o el *campo de visión*, , que determina hasta dónde puede ver cada pájaro. Ten en cuenta que, si reduces el campo de visión a 0, todos los pájaros se quedan ciegos y el vuelo en bandada se detiene. Si reduces la separación a 0, todos los pájaros se agrupan en una línea recta.

> ✅ Cambia a la pestaña **Código** y busca dónde se implementan en el código las tres reglas del vuelo en bandada: (alineación, cohesión y separación) . Observa que solo hacemos referencia a los agentes que están a la vista.

### Otros modelos para explorar

Hay algunos modelos interesantes más con los que puedes experimentar:

* **Arte &rightarrow; Fuegos artificiales** muestra cómo los fuegos artificiales pueden considerarse un comportamiento colectivo de chorros individuales de fuego
* **Ciencias sociales &rightarrow; Tráfico básico** y **Ciencias sociales &rightarrow; Tráfico en cuadrícula** muestran modelos de tráfico urbano en una cuadrícula 1D y 2D, con o sin semáforos. Cada automóvil de la simulación sigue estas reglas:
   - Si el espacio que tiene delante está libre, acelera (hasta alcanzar una velocidad máxima determinada)
   - Si ve un obstáculo delante, frena (y puedes ajustar hasta dónde puede ver el conductor)
* **Ciencias sociales &rightarrow; Fiesta** muestra cómo las personas se agrupan durante una fiesta. Puedes encontrar la combinación de parámetros que haga que la felicidad del grupo aumente lo más rápido posible.

Como muestran estos ejemplos, las simulaciones multiagente pueden ser muy útiles para comprender el comportamiento de un sistema complejo formado por individuos que siguen una lógica igual o similar. También pueden usarse para controlar agentes virtuales, como los [NPC](https://en.wikipedia.org/wiki/NPC) de los juegos de computadora o los agentes de mundos animados en 3D.

## Agentes deliberativos

Los agentes descritos anteriormente son muy simples: reaccionan a los cambios del entorno mediante algún tipo de algoritmo. Por eso son **agentes reactivos**. . Sin embargo, a veces los agentes pueden razonar y planificar sus acciones; en ese caso se denominan **deliberativos**.

Un ejemplo hipotético sería un agente personal al que se le pide planificar un viaje. Podría ponerse en contacto con otros agentes que tenga autorización para usar, como los de aerolíneas y hoteles, para encontrar vuelos disponibles y precios de hoteles, e intentar negociar un buen precio. Antes de reservar o pagar cualquier cosa, debería mostrar el plan a su propietario y esperar su aprobación explícita. Su acceso y sus acciones deberían limitarse a lo que requiere la tarea.

Para hacerlo, los agentes necesitan **comunicarse**. Para comunicarse con éxito, necesitan:

* Algunos **lenguajes estándar para intercambiar conocimiento**, como [el Formato de Intercambio de Conocimiento](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) y [el Lenguaje de Consulta y Manipulación del Conocimiento](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Estos lenguajes están diseñados sobre la base de la [teoría de los actos de habla](https://en.wikipedia.org/wiki/Speech_act).
* Estos lenguajes también deberían incluir algunos **protocolos de negociación**, basados en distintos **tipos de subasta**.
* Una **ontología común** que utilizar, para que se refieran a los mismos conceptos conociendo su semántica
* Una forma de **descubrir** lo que pueden hacer los distintos agentes, también basada en algún tipo de ontología

Los agentes deliberativos son mucho más complejos que los reactivos porque no solo reaccionan a los cambios del entorno, sino que también deben poder *iniciar* acciones. Una de las arquitecturas propuestas para los agentes deliberativos es la llamada arquitectura Creencias-Deseos-Intenciones (BDI) del agente:

* **Creencias** forman un conjunto de conocimientos sobre el entorno de un agente. Pueden estructurarse como una base de conocimientos o como un conjunto de reglas que el agente puede aplicar a una situación concreta del entorno.
* **Deseos** definen lo que un agente quiere hacer, es decir, sus objetivos. Por ejemplo, el objetivo del agente asistente personal mencionado antes es planificar un viaje que apruebe su propietario, y el objetivo de un agente de hotel es maximizar las ganancias.
* **Intenciones** son acciones concretas que un agente planea llevar a cabo para alcanzar sus objetivos. Las acciones suelen cambiar el entorno y provocar la comunicación con otros agentes.

Hay algunas plataformas disponibles para crear sistemas multiagente, como [JADE](https://jade.tilab.com/). [Este artículo](https://arxiv.org/pdf/2007.08961) incluye una revisión de las plataformas multiagente, junto con una breve historia de los sistemas multiagente y sus distintos escenarios de uso.

## Conclusión

Los sistemas multiagente pueden adoptar formas muy distintas y utilizarse en muchas aplicaciones diferentes. 
Todos suelen centrarse en el comportamiento más simple de cada agente y logran un comportamiento más complejo del sistema en su conjunto gracias al **efecto sinérgico**.

## 🚀 Reto

Lleva esta lección al mundo real e intenta conceptualizar un sistema multiagente que pueda resolver un problema. ¿Qué tendría que hacer, por ejemplo, un sistema multiagente para optimizar la ruta de un autobús escolar? ¿Cómo podría funcionar en una panadería?

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Repaso y estudio autónomo

Revisa el uso de este tipo de sistema en la industria. Elige un ámbito, como la fabricación o la industria de los videojuegos, e investiga cómo pueden utilizarse los sistemas multiagente para resolver problemas específicos.

## [Tarea de NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->