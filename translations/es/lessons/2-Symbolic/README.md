# Representación del conocimiento y sistemas expertos

![Resumen del contenido sobre IA simbólica](../../../../translated_images/es/ai-symbolic.715a30cb610411a6.webp)

> Apunte visual de [Tomomi Imura](https://twitter.com/girlie_mac)

La búsqueda de la inteligencia artificial se basa en la búsqueda del conocimiento, para comprender el mundo de manera similar a como lo hacen los seres humanos. Pero ¿cómo se puede lograr esto?

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/3)

En los primeros tiempos de la IA, era popular el enfoque descendente para crear sistemas inteligentes (que se trató en la lección anterior) . La idea consistía en extraer el conocimiento de las personas y convertirlo en algún formato legible por máquinas, y luego usarlo para resolver problemas automáticamente. Este enfoque se basaba en dos grandes ideas:

* Representación del conocimiento
* Razonamiento

## Representación del conocimiento

Uno de los conceptos importantes de la IA simbólica es el **conocimiento**. Es importante diferenciar el conocimiento de la *información* y de los *datos*. Por ejemplo, se puede decir que los libros contienen conocimiento, porque se pueden estudiar y llegar a ser experto. Sin embargo, lo que contienen los libros se denomina en realidad *datos*, y, al leer libros e integrar esos datos en nuestro modelo del mundo, convertimos esos datos en conocimiento.

> ✅ **El conocimiento** es algo que tenemos en la mente y que representa nuestra comprensión del mundo. Se obtiene mediante un proceso activo de **aprendizaje** , que integra fragmentos de información que recibimos en nuestro modelo activo del mundo.

A menudo, no definimos estrictamente el conocimiento, sino que lo relacionamos con otros conceptos afines mediante la [pirámide DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Contiene los siguientes conceptos:

* **Los datos** son algo representado en medios físicos, como texto escrito o palabras habladas. Los datos existen independientemente de los seres humanos y pueden transmitirse entre personas.
* **La información** es la manera en que interpretamos los datos en nuestra mente. Por ejemplo, cuando oímos la palabra *computadora*, tenemos cierta comprensión de lo que es.
* **El conocimiento** es información integrada en nuestro modelo del mundo. Por ejemplo, una vez que aprendemos qué es una computadora, empezamos a tener algunas ideas sobre cómo funciona, cuánto cuesta y para qué se puede usar. Esta red de conceptos interrelacionados conforma nuestro conocimiento.
* **La sabiduría** es otro nivel más de nuestra comprensión del mundo y representa el *metaconocimiento*, por ejemplo, cierta noción de cómo y cuándo debe usarse el conocimiento.

<img src="../../../../translated_images/es/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Imagen [de Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), por Longlivetheux - Obra propia, CC BY-SA 4.0*

Por lo tanto, el problema de la **representación del conocimiento** consiste en encontrar una manera eficaz de representar el conocimiento dentro de una computadora en forma de datos, para que pueda utilizarse automáticamente. Esto puede verse como un espectro:

![Espectro de representación del conocimiento](../../../../translated_images/es/knowledge-spectrum.b60df631852c0217.webp)

> Imagen de [Dmitry Soshnikov](http://soshnikov.com)

* A la izquierda hay tipos muy simples de representaciones del conocimiento que las computadoras pueden utilizar eficazmente. La más simple es la algorítmica, en la que el conocimiento se representa mediante un programa informático. Sin embargo, esta no es la mejor manera de representar el conocimiento, porque no es flexible. El conocimiento que tenemos en la mente a menudo no es algorítmico.
* A la derecha hay representaciones como el texto en lenguaje natural. Es la más potente, pero no se puede usar para el razonamiento automático.

> ✅ Piensa un momento en cómo representas el conocimiento en tu mente y lo conviertes en apuntes. ¿Hay algún formato en particular que te resulte útil para retenerlo?

## Clasificación de las representaciones del conocimiento en computadoras

Podemos clasificar los distintos métodos de representación del conocimiento en computadoras en las siguientes categorías:

* **Las representaciones en red** se basan en el hecho de que tenemos en la mente una red de conceptos interrelacionados. Podemos intentar reproducir esas mismas redes como un grafo dentro de una computadora: una llamada **red semántica**.

1. **Las tripletas objeto-atributo-valor** o **pares atributo-valor**. Como un grafo se puede representar en una computadora mediante una lista de nodos y aristas, podemos representar una red semántica con una lista de tripletas que contengan objetos, atributos y valores. Por ejemplo, construimos las siguientes tripletas sobre lenguajes de programación:

Objeto | Atributo | Valor
-------|-----------|------
Python | es | Lenguaje de tipado dinámico
Python | creado por | Guido van Rossum
Python | sintaxis de bloques | sangría
Lenguaje de tipado dinámico | asocia | tipos con valores en tiempo de ejecución

> ✅ Piensa en cómo se pueden usar las tripletas para representar otros tipos de conocimiento.

2. **Las representaciones jerárquicas** destacan el hecho de que a menudo creamos una jerarquía de objetos en nuestra mente. Por ejemplo, sabemos que el canario es un ave y que todas las aves tienen alas. También tenemos cierta idea del color que suele tener un canario y de su velocidad de vuelo.

   - **La representación mediante marcos** se basa en representar cada objeto o clase de objetos como un **marco** que contiene **ranuras**. Las ranuras pueden tener valores predeterminados posibles, restricciones de valor o procedimientos almacenados que se pueden llamar para obtener el valor de una ranura. Todos los marcos forman una jerarquía similar a una jerarquía de objetos en los lenguajes de programación orientados a objetos.
   - **Los escenarios** son un tipo especial de marcos que representan situaciones complejas que pueden desarrollarse a lo largo del tiempo.

**Python**

Ranura | Valor | Valor predeterminado | Intervalo |
-----|-------|---------------|----------|
Nombre | Python | | |
Es-un | Lenguaje de tipado dinámico | | |
Estilo de nombres de variables | | CamelCase | |
Longitud del programa | | | 5-5000 líneas |
Sintaxis de bloques | Sangría | | |

3. **Las representaciones procedimentales** se basan en representar el conocimiento mediante una lista de acciones que se pueden ejecutar cuando se produce una condición determinada.
   - Las reglas de producción son enunciados si-entonces que nos permiten extraer conclusiones. Por ejemplo, una regla sencilla podría decir: **SI** un animal tiene plumas **ENTONCES** clasifícalo como ave. Las reglas del mundo real suelen tener excepciones, por lo que los expertos deben revisarlas antes de que un sistema se base en ellas.
   - Los algoritmos pueden considerarse otra forma de representación procedimental, aunque casi nunca se usan directamente en sistemas basados en conocimiento.

4. **La lógica** fue propuesta originalmente por Aristóteles como una manera de representar el conocimiento humano universal.
   - La lógica de predicados, como teoría matemática, es demasiado rica para ser computable; por ello, normalmente se usa algún subconjunto, como las cláusulas de Horn utilizadas en Prolog.
   - La lógica descriptiva es una familia de sistemas lógicos que se utiliza para representar y razonar sobre jerarquías de objetos y representaciones distribuidas del conocimiento, como la *web semántica*.

## Sistemas expertos

Uno de los primeros éxitos de la IA simbólica fueron los llamados **sistemas expertos** : sistemas informáticos diseñados para actuar como expertos en un ámbito problemático limitado. Se basaban en una **base de conocimientos** extraída de uno o varios expertos humanos, y contenían un **motor de inferencia** que realizaba cierto razonamiento a partir de ella.

![Arquitectura humana](../../../../translated_images/es/arch-human.5d4d35f1bba3ab1c.webp) | ![Sistema basado en conocimiento](../../../../translated_images/es/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Estructura simplificada del sistema neuronal humano | Arquitectura de un sistema basado en conocimiento

Los sistemas expertos se construyen a semejanza del sistema de razonamiento humano, que contiene **memoria a corto plazo** y **memoria a largo plazo**. De manera similar, en los sistemas basados en conocimiento distinguimos los siguientes componentes:

* **Memoria del problema**: contiene el conocimiento sobre el problema que se está resolviendo en ese momento, es decir, la temperatura o la presión arterial de un paciente, si tiene inflamación o no, etc. Este conocimiento también se denomina **conocimiento estático**, porque contiene una instantánea de lo que sabemos actualmente sobre el problema, el llamado *estado del problema*.
* **Base de conocimientos**: representa el conocimiento a largo plazo sobre un ámbito problemático. Se extrae manualmente de expertos humanos y no cambia de una consulta a otra. Como nos permite desplazarnos de un estado del problema a otro, también se denomina **conocimiento dinámico**.
* **Motor de inferencia**: coordina todo el proceso de búsqueda en el espacio de estados del problema y, cuando es necesario, hace preguntas al usuario. También se encarga de encontrar las reglas adecuadas para aplicar en cada estado.

Como ejemplo, consideremos el siguiente sistema experto para determinar un animal a partir de sus características físicas:

![Árbol AND-OR](../../../../translated_images/es/AND-OR-Tree.5592d2c70187f283.webp)

> Imagen de [Dmitry Soshnikov](http://soshnikov.com)

Este diagrama se llama **árbol AND-OR**, y es una representación gráfica de un conjunto de reglas de producción. Dibujar un árbol resulta útil al principio de la extracción de conocimiento del experto. Para representar el conocimiento dentro de la computadora, es más conveniente usar reglas:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Puedes observar que cada condición en el lado izquierdo de la regla y la acción son esencialmente tripletas objeto-atributo-valor (OAV) . **La memoria de trabajo** contiene el conjunto de tripletas OAV correspondientes al problema que se está resolviendo. Un **motor de reglas** busca las reglas cuya condición se cumple y las aplica, añadiendo otra tripleta a la memoria de trabajo.

> ✅ Escribe tu propio árbol AND-OR sobre un tema que te guste!

### Inferencia hacia adelante frente a inferencia hacia atrás

El proceso descrito anteriormente se llama **inferencia hacia adelante**. . Comienza con algunos datos iniciales sobre el problema disponibles en la memoria de trabajo y luego ejecuta el siguiente ciclo de razonamiento:

1. Si el atributo objetivo está presente en la memoria de trabajo, detenerse y dar el resultado
2. Buscar todas las reglas cuya condición se cumple actualmente y obtener el **conjunto de conflicto** de reglas.
3. Realizar la **resolución de conflictos** : seleccionar una regla que se ejecutará en este paso. Puede haber distintas estrategias de resolución de conflictos:
   - Seleccionar la primera regla aplicable de la base de conocimientos
   - Seleccionar una regla aleatoria
   - Seleccionar una regla *más específica* , es decir, la que cumpla la mayor cantidad de condiciones en el «lado izquierdo» (LHS)
4. Aplicar la regla seleccionada e insertar un nuevo fragmento de conocimiento en el estado del problema
5. Repetir desde el paso 1.

Sin embargo, en algunos casos quizá queramos empezar sin ningún conocimiento sobre el problema y hacer preguntas que nos ayuden a llegar a una conclusión. Por ejemplo, al realizar un diagnóstico médico, normalmente no hacemos todos los análisis médicos por adelantado, antes de empezar a diagnosticar al paciente. Más bien, queremos realizar los análisis cuando sea necesario tomar una decisión.

Este proceso se puede modelar mediante la **inferencia hacia atrás**. Está guiado por el **objetivo** : el valor del atributo que buscamos encontrar:

1. Seleccionar todas las reglas que puedan proporcionarnos el valor de un objetivo (es decir, con el objetivo en el RHS («lado derecho»)) : un conjunto de conflicto
1. Si no hay reglas para este atributo, o hay una regla que indica que debemos pedirle el valor al usuario, solicitarlo; de lo contrario:
1. Usar la estrategia de resolución de conflictos para seleccionar una regla que usaremos como *hipótesis* : intentaremos demostrarla
1. Repetir recursivamente el proceso para todos los atributos del LHS de la regla, intentando demostrarlos como objetivos
1. Si el proceso falla en algún momento, usar otra regla en el paso 3.

> ✅ ¿En qué situaciones es más apropiada la inferencia hacia adelante? ¿Y la inferencia hacia atrás?

### Implementación de sistemas expertos

Los sistemas expertos se pueden implementar con distintas herramientas:

* Programándolos directamente en algún lenguaje de programación de alto nivel. No es la mejor opción, porque la principal ventaja de un sistema basado en conocimiento es que el conocimiento está separado de la inferencia y, potencialmente, un experto en el ámbito problemático debería poder escribir reglas sin comprender los detalles del proceso de inferencia
* Usando un **entorno de sistemas expertos**, es decir, un sistema diseñado específicamente para incorporar conocimiento mediante algún lenguaje de representación del conocimiento.

## ✍️ Ejercicio: inferencia sobre animales

Consulta [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) para ver un ejemplo de implementación de un sistema experto con inferencia hacia adelante y hacia atrás.

> **Nota**: Este ejemplo es bastante sencillo y solo da una idea de cómo es un sistema experto. Cuando empieces a crear un sistema de este tipo, solo notarás un comportamiento *inteligente* cuando llegues a cierto número de reglas, alrededor de 200 o más. En algún momento, las reglas se vuelven demasiado complejas como para tenerlas todas presentes y quizá empieces a preguntarte por qué el sistema toma determinadas decisiones. Sin embargo, una característica importante de los sistemas basados en conocimiento es que siempre puedes *explicar* exactamente cómo se tomó cada decisión.

## Ontologías y la web semántica

A finales del siglo XX surgió una iniciativa para usar la representación del conocimiento con el fin de anotar los recursos de Internet, de modo que fuera posible encontrar recursos que correspondieran a consultas muy específicas. Esta iniciativa se llamó **Web semántica**, y se basaba en varios conceptos:

- Una representación especial del conocimiento basada en **[lógicas descriptivas](https://en.wikipedia.org/wiki/Description_logic)** (LD). Es similar a la representación del conocimiento mediante marcos, porque construye una jerarquía de objetos con propiedades, pero tiene semántica lógica formal e inferencia. Existe toda una familia de LD que equilibra la expresividad y la complejidad algorítmica de la inferencia.
- Representación distribuida del conocimiento, donde todos los conceptos se representan mediante un identificador global llamado IRI, lo que permite crear jerarquías de conocimiento que se extienden por Internet.
- Una familia de estándares para la descripción del conocimiento: RDF (Marco de Descripción de Recursos), RDFS (Esquema RDF), y OWL (Lenguaje de Ontologías Web). RDF se puede escribir en varios formatos de texto, como Turtle y RDF/XML, así que no se limita a XML.

Un concepto central de la Web Semántica es el concepto de **ontología**. Se refiere a una especificación explícita de un dominio problemático mediante alguna representación formal del conocimiento. La ontología más sencilla puede ser simplemente una jerarquía de objetos dentro de un dominio problemático, pero las ontologías más complejas incluyen reglas que pueden utilizarse para hacer inferencias.

RDF almacena cada hecho como un **triple**: sujeto, predicado y objeto. Los sujetos y los predicados suelen identificarse mediante IRI, que se parecen a direcciones web. El objeto puede ser un IRI o un valor simple, como una fecha. Por ejemplo, estos triples ilustrativos indican una fecha de creación y un creador:

<img src="../../../../translated_images/es/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ El `example.com` identificador de fecha de creación es ilustrativo, no un término estandarizado. El identificador del creador es un término del vocabulario Dublin Core.

Los triples RDF se parecen a las tripletas objeto-atributo-valor de una lección anterior, aunque usan nombres distintos. El sujeto RDF cumple la función del objeto anterior, el predicado cumple la función del atributo y el objeto RDF cumple la función del valor.

En un caso más complejo, si queremos definir una lista de creadores, podemos usar algunas estructuras de datos definidas en RDF.

<img src="../../../../translated_images/es/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagramas anteriores de [Dmitry Soshnikov](http://soshnikov.com)

El avance de la construcción de la Web Semántica se vio frenado en cierta medida por el éxito de los motores de búsqueda y las técnicas de procesamiento del lenguaje natural, que permiten extraer datos estructurados del texto. Sin embargo, en algunas áreas aún se realizan esfuerzos importantes para mantener ontologías y bases de conocimiento. Estos son algunos proyectos destacables:

* [WikiData](https://wikidata.org/) es una colección de bases de conocimiento legibles por máquinas, asociadas con Wikipedia. La mayoría de los datos se extraen de las *cajas de información*, secciones de contenido estructurado dentro de las páginas de Wikipedia. Puedes [consultar](https://query.wikidata.org/) Wikidata con SPARQL, un lenguaje de consulta especial para la Web Semántica. Aquí tienes una consulta de ejemplo que muestra los colores de ojos más comunes entre los seres humanos:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) es otra iniciativa similar a WikiData.

> ✅ Si quieres experimentar con la creación de tus propias ontologías o abrir otras existentes, hay un excelente editor visual de ontologías llamado [Protégé](https://protege.stanford.edu/). Descárgalo o úsalo en línea.

<img src="../../../../translated_images/es/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Editor Web Protégé abierto con la ontología de la familia Romanov. Captura de pantalla de Dmitry Soshnikov*

## ✍️ Ejercicio: una ontología familiar


Consulta el [cuaderno de la ontología familiar](FamilyOntology.ipynb) para ver un ejemplo del uso de técnicas de la Web Semántica para razonar sobre las relaciones familiares. Tomaremos un árbol genealógico representado en el formato GEDCOM habitual y una ontología de relaciones familiares, y construiremos un grafo con todas las relaciones familiares para un conjunto determinado de personas.

## Grafo de conceptos de Microsoft

En la mayoría de los casos, las ontologías se crean cuidadosamente a mano. Sin embargo, también es posible **extraer** ontologías a partir de datos no estructurados, por ejemplo, de textos en lenguaje natural.

Microsoft Research llevó a cabo una iniciativa de este tipo, que dio lugar al [Grafo de conceptos de Microsoft](https://www.microsoft.com/en-us/research/project/probase/) (el proyecto de investigación Probase).

Es una gran colección de entidades agrupadas mediante una relación de `is-a` herencia. Permite responder preguntas como «¿Qué es Microsoft?», con respuestas como «una empresa con una probabilidad de 0,87 y una marca con una probabilidad de 0,75».

El proyecto original también publicó un archivo de texto descargable con pares de entidades. El ejercicio siguiente usa ConceptNet en lugar de la API original de Microsoft Concept Graph.

## ✍️ Ejercicio: un grafo de conceptos

Prueba el [cuaderno de Concept Graph](MSConceptGraph.ipynb) para explorar cómo las relaciones de ConceptNet pueden ayudar a agrupar artículos de noticias en varias categorías.

## Conclusión

Hoy en día, a menudo se considera que la IA es sinónimo de *aprendizaje automático* o *redes neuronales*. Sin embargo, los seres humanos también utilizan el razonamiento explícito, algo que actualmente no gestionan las redes neuronales. En proyectos del mundo real, el razonamiento explícito todavía se usa para realizar tareas que requieren explicaciones o la capacidad de modificar el comportamiento del sistema de manera controlada.

## 🚀 Desafío

En el cuaderno de Ontología familiar asociado a esta lección, puedes experimentar con otras relaciones familiares. Intenta descubrir nuevas conexiones entre las personas del árbol genealógico.

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Repaso y estudio autónomo

Investiga en Internet para descubrir ámbitos en los que las personas han intentado cuantificar y codificar el conocimiento. Echa un vistazo a la taxonomía de Bloom y retrocede en la historia para aprender cómo las personas intentaron comprender el mundo que las rodeaba. Explora el trabajo de Linneo para crear una taxonomía de organismos y observa cómo Dmitri Mendeléyev creó un sistema para describir y agrupar los elementos químicos. ¿Qué otros ejemplos interesantes encuentras?

**Tarea**: [Crear una ontología](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->