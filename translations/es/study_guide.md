# Guía de estudio

Esta guía te ayuda a planificar tu recorrido por el curso IA para principiantes. Muestra por dónde empezar, qué hacer en cada lección, cuánto tiempo reservar y cómo saber que estás listo para la siguiente etapa. No sustituye las lecciones. La página y el cuaderno de cada lección siguen siendo la fuente de información principal.

Comprobación de enlaces: los enlaces de esta guía se comprobaron el 11 de diciembre de 2026.

Páginas relacionadas: el [README del curso](./README.md), la [guía de solución de problemas](./troubleshoot.md)y la [guía de configuración](./lessons/0-course-setup/setup.md).

## Índice

- [Elige tu recorrido](#choose-your-path)
- [Antes de empezar](#before-you-begin)
- [Itinerario de aprendizaje](#learning-path)
- [Consejos de estudio](#study-tips)
- [Sigue aprendiendo](#keep-learning)
- [Problemas frecuentes](#common-problems)

## Elige tu recorrido

Elige la fila que mejor te describa. Puedes cambiar de recorrido en cualquier momento.

| Si... | Empieza aquí | Después |
| -- | -- | -- |
| No tienes experiencia en IA | [Lección 1](./lessons/1-Intro/README.md), y luego sigue el [Itinerario de aprendizaje](#learning-path) en orden | Haz una lección a la vez. Completa los cuestionarios y un cuaderno por lección. |
| Tienes poco tiempo | La [ruta rápida](#fast-track) de abajo | Más adelante, vuelve a las lecciones que te hayas saltado. |
| Ya tienes conocimientos de aprendizaje automático | [¿Ya conoces el aprendizaje automático?](#already-know-ml) más abajo | Repasa por encima las lecciones que ya conoces. Detente para hacer los cuadernos que sean nuevos para ti. |
| No tienes GPU ni cuenta en la nube | [Sin GPU ni cuenta en la nube](#no-gpu-no-cloud-account) más abajo | Empieza localmente. No necesitas una cuenta para comenzar. |
| Estás eligiendo entre TensorFlow y PyTorch | [¿TensorFlow o PyTorch?](#tensorflow-or-pytorch) más abajo | Elige uno y sigue con él. |
| Te interesan los modelos de lenguaje alojados | [Modelos locales o alojados](#local-or-hosted-ai-models) más abajo | Primero termina las lecciones básicas. Los modelos alojados son opcionales. |

### No tienes experiencia en IA

1. Lee la sección [Antes de empezar](#before-you-begin) de esta guía.
2. Calentamiento opcional: los [ejemplos para principiantes](./examples/README.md) son programas breves e independientes. Consulta esa página para saber qué versión de Python requiere. Los cuadernos del curso necesitan Python 3.11 o 3.12.
3. Sigue el [Itinerario de aprendizaje](#learning-path) desde la Lección 1. El curso está planificado para 12 semanas, con unas dos lecciones por semana, pero puedes ir más despacio.

### Ruta rápida

Esta secuencia mantiene un hilo conductor a lo largo del curso: fundamentos de las redes neuronales, visión, texto, modelos de lenguaje y ética. Omite la lección de sistemas simbólicos, la de creación de un marco propio y las lecciones posteriores de visión.

| Orden | Lección | Por qué está en la ruta rápida |
| -- | -- | -- |
| 1 | [Lección 1: Introducción e historia de la IA](./lessons/1-Intro/README.md) | Aporta el vocabulario necesario para todo lo demás. |
| 2 | [Lección 3: Perceptrón](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Tu primer modelo entrenable. |
| 3 | [Lección 5: Introducción a los marcos de trabajo y al sobreajuste](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Presenta el marco de trabajo que elijas y el sobreajuste. |
| 4 | [Lección 7: Redes neuronales convolucionales](./lessons/4-ComputerVision/07-ConvNets/README.md) | La idea central detrás de los modelos modernos de imágenes. |
| 5 | [Lección 8: Redes preentrenadas y aprendizaje por transferencia](./lessons/4-ComputerVision/08-TransferLearning/README.md) | La mayoría de los proyectos empiezan reutilizando modelos existentes. |
| 6 | [Lección 13: Representación del texto](./lessons/5-NLP/13-TextRep/README.md) | Cómo se convierte el texto en números. |
| 7 | [Lección 14: Incrustaciones](./lessons/5-NLP/14-Embeddings/README.md) | Las palabras como vectores. |
| 8 | [Lección 16: Redes neuronales recurrentes](./lessons/5-NLP/16-RNN/README.md) | Modelos para secuencias. |
| 9 | [Lección 18: Transformers](./lessons/5-NLP/18-Transformers/README.md) | La arquitectura detrás de los modelos de lenguaje actuales. |
| 10 | [Lección 20: Modelos de lenguaje grandes preentrenados](./lessons/5-NLP/20-LangModels/README.md) | Uso de un modelo de lenguaje preentrenado. |
| 11 | [Lección 24: Ética de la IA e IA responsable](./lessons/7-Ethics/README.md) | No te saltes esta lección. |

Estimación para toda la secuencia: entre 12 y 21 horas, sin laboratorios. Las estimaciones se explican en [Antes de empezar](#before-you-begin).

### ¿Ya conoces el aprendizaje automático?

Puedes incorporarte al curso a mitad de camino. Las lecciones se basan en las ideas de la Sección III (redes neuronales), así que repasa por encima las Lecciones 3 a 5 primero. La Lección 5 presenta los cuadernos de los marcos de trabajo, para que puedas familiarizarte rápidamente con el estilo de TensorFlow o PyTorch del curso.

| Tu objetivo | Empieza en | Notas |
| -- | -- | -- |
| Visión artificial | [Lección 7: Redes neuronales convolucionales](./lessons/4-ComputerVision/07-ConvNets/README.md) | La Lección 6 trata el procesamiento de imágenes con OpenCV. Hazla si no has usado OpenCV. |
| Procesamiento del lenguaje natural | [Lección 13: Representación del texto](./lessons/5-NLP/13-TextRep/README.md) | Lee primero el [README de la sección de PLN](./lessons/5-NLP/README.md) . Allí se indican las limitaciones de las bibliotecas. |
| Modelos de lenguaje | [Lección 18: Transformers](./lessons/5-NLP/18-Transformers/README.md), y luego la [Lección 20](./lessons/5-NLP/20-LangModels/README.md) | La Lección 14 y la Lección 16 aportan información útil como base. |
| Aprendizaje por refuerzo, algoritmos genéticos o agentes | [Sección VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Estas lecciones son en gran medida independientes de las demás. |

### Sin GPU ni cuenta en la nube

Puedes hacer todo el curso en tu propio ordenador. La página [Cómo ejecutar el código](./lessons/0-course-setup/how-to-run.md) indica que puedes seguirlo sin una cuenta de Azure, una suscripción ni una clave de API de modelo.

- Empieza con las primeras lecciones. Usan ejemplos pequeños.
- En las lecciones posteriores de visión y PLN se entrenan modelos más grandes. El texto de la lección indica que algunas tareas «no se pueden resolver fácilmente en la CPU» (Lección 8), y el README de la sección de PLN recomienda una GPU para los modelos grandes. Si el entrenamiento va lento, usa una opción más pequeña (consulta [Consejos de estudio](#study-tips)) o lee los resultados guardados del cuaderno en lugar de volver a ejecutarlo.
- En Windows nativo, TensorFlow 2.11 y las versiones posteriores no admiten GPU CUDA. La página sobre cómo ejecutar el código sugiere usar WSL2, Linux o la CPU.
- Binder bloquea cierto acceso a la web, así que los cuadernos que descargan conjuntos de datos o modelos pueden fallar allí.
- Hay opciones gratuitas de GPU, como Google Colab, pero no las necesitas para empezar.

### ¿TensorFlow o PyTorch?

La mayoría de las lecciones incluyen ambas versiones de un cuaderno. La Lección 5 indica que puedes elegir tu marco de trabajo preferido y seguir solo los cuadernos correspondientes. Aun así, lee al menos una versión completa, porque los cuadernos también contienen teoría.

| Lección | Qué hay disponible |
| -- | -- |
| 2, 3, 4, 6, 21 | No hay una versión separada para PyTorch o TensorFlow. Estos cuadernos no importan ninguno de los dos marcos de trabajo. |
| 5 | PyTorch, TensorFlow con Keras (de bajo nivel)y Keras (de alto nivel). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Un cuaderno de PyTorch y otro de TensorFlow. |
| 8 | Aprendizaje por transferencia con PyTorch y TensorFlow. El cuaderno «Adversarial Cat» solo está disponible para TensorFlow. |
| 11 | Dos cuadernos que enseñan cosas distintas. El de TensorFlow trata un método ingenuo basado en mosaicos y la regresión de cuadros delimitadores en Keras. El de PyTorch implementa IoU, supresión no máxima y precisión promedio, y ejecuta un detector preentrenado. Lee ambos. |
| 19 | Solo TensorFlow. |
| 20 | Solo PyTorch. |
| 23, 24 | Sin marco de trabajo. La Lección 23 usa NetLogo. La Lección 24 consiste en lecturas. |

Consulta la página de la lección antes de instalar nada. Por ejemplo, las lecciones de PLN tienen un archivo de requisitos para los cuadernos de PyTorch y otro para los de TensorFlow, y el cuaderno de reconocimiento de entidades con nombre de TensorFlow requiere primero descargar un conjunto de datos de Kaggle.

### Modelos de IA locales o alojados

Esto coincide con la sección «Elige tu ruta» del [README del curso](./README.md).

| | Ruta local (empieza aquí) | Ruta alojada (opcional) |
| -- | -- | -- |
| Dónde se ejecuta el modelo | En tu ordenador | En tu propio proyecto de Microsoft Foundry |
| Qué necesitas | Sin cuenta de Azure, suscripción ni clave de API | Una suscripción de Azure y un inicio de sesión con Microsoft Entra ID |
| Coste | Tu propio equipo | El uso puede tener un coste |
| Quién administra el modelo | Tú | El servicio. Retira los modelos según un calendario publicado. |

Las lecciones básicas no requieren la ruta alojada. El cuaderno de ejemplo de la Lección 20 ejecuta un modelo localmente. Las lecciones sobre modelos alojados son opcionales: [el laboratorio del modelo de imágenes MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) requiere una cuenta de Azure, tiene un coste por imagen y no se ha probado con un servicio activo. Si pruebas un modelo alojado, consulta primero el [calendario de retirada](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) y revisa la lección para conocer el modelo vigente.

## Antes de empezar

### Qué necesitas saber

- **Fundamentos de Python.** Deberías poder leer scripts breves: variables, bucles, funciones y listas. No necesitas ser un experto.
- **Matemáticas de nivel escolar.** Bastan los promedios, la probabilidad básica y la idea de una gráfica para empezar. Las lecciones explican el resto sobre la marcha, incluido el descenso del gradiente.
- **Curiosidad.** Cambiarás el código y verás qué ocurre.

El curso no enseña matemáticas avanzadas. El README recomienda un libro de texto para eso.

### Configura tu ordenador

1. Lee [Introducción a este plan de estudios](./lessons/0-course-setup/setup.md).
2. Sigue [Cómo ejecutar el código](./lessons/0-course-setup/how-to-run.md). La ruta local usa miniconda y un entorno llamado `ai4beg`.
3. Usa Python 3.11 o 3.12. La [guía de solución de problemas](./troubleshoot.md) indica que las versiones fijadas de Keras, TensorFlow y Gensim no se instalan en versiones de Python anteriores ni posteriores.
4. Mantén las dependencias incompatibles de las lecciones en entornos separados, como recomienda la página sobre cómo ejecutar el código.

Si prefieres no instalar nada todavía, puedes leer las lecciones en GitHub y consultar los resultados guardados en los cuadernos.

### Qué significan los niveles en esta guía

Las lecciones no se clasifican por nivel. Esta guía usa tres etiquetas como ayuda para planificar:

| Etiqueta | Significado |
| -- | -- |
| Principiante | Principalmente lectura y pequeños cambios de código. Se ejecuta rápidamente en un portátil. |
| Intermedio | Entrenarás un modelo o trabajarás con un conjunto de datos más grande. Cuenta con tiempos de espera. |
| Avanzado | Las bibliotecas adicionales y las descargas grandes son habituales; una GPU resulta muy útil. |

### Acerca de las estimaciones de tiempo

Todos los tiempos de esta guía son estimaciones para planificar, no promesas. Son intervalos basados en la cantidad de lectura y de cuadernos de cada lección. Suponen lo siguiente:

- Leer una página de lección y hacer los cuestionarios: de 20 a 40 minutos.
- Completar un cuaderno: de 45 a 90 minutos.
- Laboratorios: añade de 1 a 3 horas.

No incluyen la configuración, las descargas de conjuntos de datos y modelos ni las ejecuciones de entrenamiento prolongadas. El tiempo dependerá de tu equipo.

### Cuestionarios

Cada lección tiene un cuestionario previo a la clase y otro posterior. No son de alto riesgo. El primero te prepara para el tema y el segundo te ayuda a recordarlo. Todos los cuestionarios están en la [aplicación de cuestionarios en línea](https://ff-quizzes.netlify.app/), y cada lección incluye un enlace al suyo. También puedes ejecutar la aplicación de cuestionarios localmente desde la `etc/quiz-app` carpeta, como explica el [README del curso](./README.md#quizzes) .

### Qué puede tener un coste

- El curso básico no requiere ningún servicio de pago si lo haces en tu propio ordenador.
- Las rutas con modelos alojados son opcionales y pueden generar cargos en tu suscripción de Azure. El laboratorio de imágenes MAI tiene un coste por imagen.
- Las máquinas con GPU en la nube (por ejemplo, las máquinas virtuales de Azure) también pueden generar cargos. Consulta los precios y detén la máquina cuando termines.

## Itinerario de aprendizaje

El itinerario sigue las secciones del curso. En cada tabla, «Haz esto» enumera las actividades de la carpeta de la lección. Los elementos marcados como **Opcional** o **Adicional** se pueden omitir.

Para todas las lecciones, funciona bien seguir la rutina de los [pasos de autoaprendizaje](./lessons/0-course-setup/setup.md) :

1. Haz el cuestionario previo a la lección.
2. Lee la página de la lección.
3. Ejecuta un cuaderno y prueba el desafío que contiene.
4. Haz el cuestionario posterior a la lección.
5. Haz el laboratorio o la tarea, si los hay.

### Etapa 1: Fundamentos (Lecciones 1 y 2)

**Objetivo:** Comprender qué es la IA, cómo se desarrolló y cómo la IA simbólica representa el conocimiento.

**Requisitos previos:** No hace falta instalar nada para leer la Lección 1. La Lección 2 incluye cuadernos, así que completa primero la [configuración](#set-up-your-computer) .

| Orden | Lección | Qué hacer | Marcos de trabajo | Tiempo estimado |
| -- | -- | -- | -- | -- |
| 1 | [Introducción e historia de la IA](./lessons/1-Intro/README.md) | Cuestionarios, lectura, desafío. Tarea (opcional): [Game Jam](./lessons/1-Intro/assignment.md), un ensayo breve. | Ninguno | De 20 a 40 min, más aproximadamente 1 h para el ensayo |
| 2 | [Representación del conocimiento y sistemas expertos](./lessons/2-Symbolic/README.md) | Cuestionarios, lectura. Cuadernos: [Animales](./lessons/2-Symbolic/Animals.ipynb) (sistema experto), [Ontología familiar](./lessons/2-Symbolic/FamilyOntology.ipynb), [Grafo de conceptos](./lessons/2-Symbolic/MSConceptGraph.ipynb). Tarea (opcional): [Crear una ontología](./lessons/2-Symbolic/assignment.md). | Ninguno | De 2 a 4 h para los tres cuadernos |

**Punto de control.** Estarás listo para continuar cuando puedas:

- Explicar la diferencia entre la IA débil y la IA fuerte, y describir la prueba de Turing.
- Distinguir el enfoque descendente del enfoque ascendente de la IA.
- Explicar la diferencia entre la inferencia hacia delante y hacia atrás en un sistema experto.
- Describir qué es una ontología y dar un ejemplo sencillo.

### Etapa 2: Redes neuronales (Lecciones 3 a 5)

**Objetivo:** Construir una red neuronal a mano y luego ver cómo los marcos de trabajo lo facilitan. Aprender a detectar el sobreajuste.

**Requisitos previos:** Python y Jupyter funcionando en tu computadora. Elige ahora TensorFlow o PyTorch.

| Orden | Lección | Qué hacer | Marcos de trabajo | Tiempo estimado |
| -- | -- | -- | -- | -- |
| 3 | [Perceptrón](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Cuestionarios, lectura, [cuaderno del Perceptrón](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratorio: [clasificación multiclase](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Un cuaderno | De 1 a 2 h, laboratorio +1 a 3 h |
| 4 | [Perceptrón multicapa y creación de nuestro propio marco de trabajo](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Cuestionarios, lectura, [cuaderno OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratorio: [MNIST con tu propio marco de trabajo](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Un cuaderno | De 1 a 2 h, laboratorio +1 a 3 h |
| 5 | [Introducción a los marcos de trabajo y al sobreajuste](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Cuestionarios, lectura. Uno de estos: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow con Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), o [Keras (de alto nivel)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratorio: [clasificación con PyTorch o TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | De 1,5 a 3 h, laboratorio +1 a 3 h |

El [resumen de la sección](./lessons/3-NeuralNetworks/README.md) presenta el modelo de una neurona. Si quieres avanzar rápidamente, la Lección 5 indica que puedes omitir los cuadernos de bajo nivel e ir directamente al de alto nivel.

**Punto de control.** Estarás listo para continuar cuando puedas:

- Describir una neurona artificial como entradas, pesos y una función de activación.
- Explicar con tus propias palabras qué hacen el descenso del gradiente y la retropropagación.
- Entrenar un modelo con los dígitos de MNIST e indicar su precisión.
- Decir cómo detectar el sobreajuste y nombrar una forma de reducirlo.

### Etapa 3: Visión artificial (Lecciones 6 a 12, más contenido adicional)

**Objetivo:** Trabajar con imágenes: procesarlas, clasificarlas, generarlas, encontrar objetos en ellas y etiquetar píxeles.

**Requisitos previos:** Sentirte cómodo con el punto de control de la Etapa 2. Varios cuadernos de esta etapa descargan conjuntos de datos o modelos preentrenados.

| Orden | Lección | Qué hacer | Marcos de trabajo | Tiempo estimado |
| -- | -- | -- | -- | -- |
| 6 | [Introducción a la visión artificial. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Cuaderno de OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratorio: [detectar movimiento con flujo óptico](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | De 1 a 2 h, laboratorio +1 a 3 h |
| 7 | [Redes neuronales convolucionales](./lessons/4-ComputerVision/07-ConvNets/README.md) | Un cuaderno: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Lectura: [arquitecturas CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratorio: [rostros de mascotas](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | De 1 a 2 h, laboratorio +1 a 3 h |
| 8 | [Redes preentrenadas y aprendizaje por transferencia](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Un cuaderno: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Lectura: [trucos de entrenamiento](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Contenido adicional: [Gato adversario](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratorio: [mascotas de Oxford](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | De 1,5 a 3 h, laboratorio +1 a 3 h |
| 9 | [Autoencoders y VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Un cuaderno: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). La tarea es el ejercicio al final del cuaderno de TensorFlow. | PyTorch, TensorFlow | De 1 a 2 h |
| 10 | [Redes generativas antagónicas y transferencia de estilo](./lessons/4-ComputerVision/10-GANs/README.md) | Un cuaderno: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Opcional: [Transferencia de estilo](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | De 1,5 a 3 h |
| 11 | [Detección de objetos](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Los dos cuadernos enseñan cosas distintas: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) y [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratorio: [detección de cabezas](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | De 1 a 2 h por cuaderno, laboratorio +1 a 3 h |
| 12 | [Segmentación semántica. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Un cuaderno: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratorio: [segmentación corporal](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), que requiere descargar manualmente un conjunto de datos de Kaggle. | PyTorch, TensorFlow | De 1 a 2 h, laboratorio +1 a 3 h |
| Opcional | [Generar y editar imágenes con un modelo de imágenes MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Cuaderno de MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Alojado en la nube; requiere una cuenta de Azure, cuesta dinero por imagen y no se ha validado en tiempo real. Consulta la lección para ver el modelo actual. | Modelo alojado | De 1 a 2 h, más la configuración de Azure |
| Adicional | [Redes multimodales, CLIP y VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Cuaderno de CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Consulta la lección | De 1 a 2 h |

Notas para esta etapa:

- La Lección 15 también ofrece [entrenar Word2Vec y FastText con Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Entrena tus propios vectores y los compara en un clasificador de noticias. Usa sus [requisitos independientes](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) con Python 3.11 o 3.12.
- El [README de la Lección 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) indica que la sección sobre VAE del cuaderno de TensorFlow usa API heredadas que Keras 3 no admite, y remite a un ejemplo de Keras.
- El [README de la Lección 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) señala que los artículos sobre YOLO son históricos. Léelos para conocer las ideas.
- El laboratorio de MAI crea y edita imágenes. No las clasifica ni detecta objetos, así que no sustituye las Lecciones 7 a 12.

**Punto de control.** Estarás listo para continuar cuando puedas:

- Cargar una imagen con OpenCV y aplicarle un filtro u operación sencillos.
- Explicar qué hacen los filtros de una red convolucional y qué es una arquitectura piramidal.
- Describir el aprendizaje por transferencia y usar una red preentrenada como extractor de características.
- Explicar cómo un generador y un discriminador se entrenan el uno contra el otro.
- Definir IoU y la supresión no máxima, y decir qué aporta la segmentación a la detección.

### Etapa 4: Procesamiento del lenguaje natural (Lecciones 13 a 20)

**Objetivo:** Convertir texto en números, aprender incrustaciones de palabras y pasar de las redes recurrentes a los transformadores y los modelos de lenguaje.

**Requisitos previos:** Lee el [README de la sección de NLP](./lessons/5-NLP/README.md) antes de instalar nada. Explica las advertencias sobre las bibliotecas y consejos sobre la memoria de la GPU. Indica que los archivos de requisitos de las lecciones son históricos y que no deben instalarse sin cambios.

| Orden | Lección | Qué hacer | Marcos de trabajo | Tiempo estimado |
| -- | -- | -- | -- | -- |
| 13 | [Representación de texto. BoW y TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Un cuaderno: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Tarea: [cuadernos](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | De 1 a 2 h |
| 14 | [Incrustaciones. Word2Vec y GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Un cuaderno: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Tarea: [cuadernos](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | De 1 a 2 h |
| 15 | [Modelado del lenguaje](./lessons/5-NLP/15-LanguageModeling/README.md) | Un cuaderno CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratorio: [entrenar un modelo skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | De 1 a 2 h, laboratorio +1 a 3 h |
| 16 | [Redes neuronales recurrentes](./lessons/5-NLP/16-RNN/README.md) | Un cuaderno: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Tarea: [cuadernos](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | De 1 a 2 h |
| 17 | [Redes recurrentes generativas](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Un cuaderno: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratorio: [generación de texto a nivel de palabra](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | De 1 a 2 h, laboratorio +1 a 3 h |
| 18 | [Transformadores y BERT](./lessons/5-NLP/18-Transformers/README.md) | Un cuaderno: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Tarea: [consulta la lección](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | De 1 a 2 h |
| 19 | [Reconocimiento de entidades con nombre](./lessons/5-NLP/19-NER/README.md) | [Cuaderno de NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratorio: [entidades médicas](./lessons/5-NLP/19-NER/lab/README.md), que requiere un conjunto de datos que se descarga después de registrarse. | Solo TensorFlow | De 1 a 2 h, laboratorio +1 a 3 h |
| 20 | [Modelos de lenguaje grandes preentrenados](./lessons/5-NLP/20-LangModels/README.md) | [Cuaderno de GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Ejecuta un modelo localmente. La opción alojada en la nube que se describe en la lección es opcional. | Solo PyTorch | De 1 a 2 h |

Notas para esta etapa:

- La Lección 20 menciona varios modelos como parte de la historia. Muestran cómo se desarrolló el campo. Para ver un modelo alojado en la nube actual, consulta la lección y el calendario de retirada al que enlaza.
- El README de la sección de NLP recomienda una GPU para los modelos grandes y ofrece consejos para problemas de memoria de GPU.

**Punto de control.** Estarás listo para continuar cuando puedas:

- Convertir una oración en un vector de bolsa de palabras o TF-IDF y explicar por qué TF-IDF reduce el peso de las palabras comunes.
- Explicar qué es una incrustación de palabras y usar incrustaciones preentrenadas.
- Describir cómo una celda recurrente y una LSTM recuerdan palabras anteriores.
- Explicar a grandes rasgos la autoatención y decir en qué se diferencia BERT de una red recurrente.
- Decir qué mide la perplejidad y cuál es la diferencia entre un modelo local y uno alojado.

### Etapa 5: Otras técnicas (Lecciones 21 a 23)

**Objetivo:** Conocer enfoques fuera de la corriente principal de las redes neuronales: evolución, aprendizaje por recompensas y grupos de agentes.

**Requisitos previos:** Las lecciones 21 y 23 requieren pocos conocimientos de las etapas anteriores. La lección 22 se basa en las lecciones sobre redes neuronales.

| Orden | Lección | Actividad | Marcos de trabajo | Tiempo estimado |
| -- | -- | -- | -- | -- |
| 21 | [Algoritmos genéticos](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Cuaderno de genética](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Tarea: [Ecuación diofántica](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Un cuaderno | 1 a 2 h |
| 22 | [Aprendizaje por refuerzo profundo](./lessons/6-Other/22-DeepRL/README.md) | Un cuaderno de CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) o [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Práctica: [entrenar un Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 a 3 h; práctica: 1 a 3 h más |
| 23 | [Sistemas multiagente](./lessons/6-Other/23-MultiagentSystems/README.md) | Lectura y modelos de NetLogo. Tarea: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Ninguno | 1 a 2 h |

La lección 22 usa Gymnasium. Después de probar un cuaderno de gradiente de política o de actor-crítico, compáralo con [Redes Q profundas en PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), que aprende el valor de cada acción. Reserva tiempo adicional para sus 400 episodios de entrenamiento. Para dibujar el entorno en pantalla se necesitan bibliotecas adicionales y una pantalla. Los resultados de una ejecución con una semilla fija no demuestran que el método sea fiable en varias ejecuciones.

**Punto de control.** Estarás listo para continuar cuando puedas:

- Describir los pasos de un algoritmo genético: población, selección, cruce y mutación.
- Explicar con tus propias palabras qué son una política y una recompensa en el aprendizaje por refuerzo.
- Ejecutar un entorno de Gymnasium y describir qué observa y qué hace el agente.
- Describir qué simula un modelo de NetLogo y cuáles son sus limitaciones.

### Etapa 6: Ética (Lección 24)

**Objetivo:** Aprender los principios de la IA responsable y por qué son importantes para lo que desarrollas.

**Requisitos previos:** El texto de la lección dice que en este punto casi has terminado el curso, por lo que es mejor dejarla para el final. Si quieres, puedes leerla antes.

| Orden | Lección | Actividad | Marcos de trabajo | Tiempo estimado |
| -- | -- | -- | -- | -- |
| 24 | [Ética de la IA e IA responsable](./lessons/7-Ethics/README.md) | Cuestionarios, lectura y la ruta de Microsoft Learn enlazada para el autoaprendizaje. | Ninguno | 20 a 40 min |

**Punto de control.** Estarás listo para terminar el curso cuando puedas:

- Nombrar los seis principios de la IA responsable que aparecen en la lección y dar un ejemplo de cada uno.
- Explicar por qué equilibrar los datos por sí solo no garantiza la equidad.
- Nombrar dos herramientas de Responsible AI Toolbox.

## Consejos de estudio

1. **Reinicia y ejecuta todo.** Antes de confiar en un cuaderno, reinicia el kernel y ejecuta todas las celdas desde el principio. La página sobre cómo ejecutarlo lo recomienda, porque los resultados anteriores no muestran si el código actual funciona.
2. **Cambia una sola cosa a la vez.** Muchos cuadernos incluyen retos que te piden modificar el código. Cambia un ajuste, ejecútalo y anota qué cambió.
3. **Lleva un diario de aprendizaje.** Después de cada lección, escribe tres líneas: qué aprendiste, qué te confundió y qué quieres probar a continuación.
4. **Haz los cuestionarios.** El primer cuestionario te indica en qué fijarte. El segundo muestra qué se te quedó.
5. **Elige un marco de trabajo.** Las lecciones indican que puedes seguir un solo marco de trabajo. Cambiar a mitad de camino dificulta las comparaciones.
6. **Usa una opción más pequeña si el entrenamiento es lento.** La guía de solución de problemas sugiere usar datos de ejemplo, y el README de NLP recomienda reducir el tamaño del minibatch cuando se agota la memoria. Si no puedes esperar, consulta los resultados guardados en el cuaderno.
7. **Lee antes de ejecutar.** Revisa el código antes de ejecutarlo y no cargues cuadernos ni archivos de modelos de fuentes en las que no confíes.
8. **Mantén separados los entornos.** Si una lección requiere una versión distinta de una biblioteca, crea un entorno nuevo. No actualices todo en el entorno del curso.

## Sigue aprendiendo

### Microsoft Learn

El README del curso enlaza estos módulos y colecciones:

- [Colección de Microsoft Learn para este curso](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introducción a la visión artificial con TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introducción al procesamiento del lenguaje natural con TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Adopta los principios y las prácticas de la IA responsable](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Empieza a usar aplicaciones y agentes de IA en Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Desarrolla aplicaciones de IA generativa en Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Otros planes de estudio

El README del curso enumera cursos relacionados del mismo equipo. Estos son buenos pasos siguientes:

| Si quieres aprender sobre... | Prueba |
| -- | -- |
| Aprendizaje automático clásico | [ML para principiantes](https://aka.ms/ml-beginners) |
| Trabajar con datos | [Ciencia de datos para principiantes](https://aka.ms/datascience-beginners) |
| Aplicaciones de IA generativa | [IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners) |
| Agentes | [Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners) |
| El Protocolo de contexto de modelos | [MCP para principiantes](https://github.com/microsoft/mcp-for-beginners) |

Consulta la sección "Otros planes de estudio" del [README del curso](./README.md) para ver la lista completa.

### Comunidad

- Únete al [servidor de Discord de Microsoft Foundry](https://discord.gg/nTYy5BXMWG) para conocer a otros estudiantes.
- Haz preguntas sobre productos en el [foro para desarrolladores de Microsoft Foundry](https://aka.ms/foundry/forum).
- Únete a las [conversaciones del curso](https://github.com/microsoft/AI-For-Beginners/discussions) o [abre una incidencia](https://github.com/microsoft/AI-For-Beginners/issues) si encuentras un error.

## Problemas frecuentes

Estas entradas están en la [guía de solución de problemas](./troubleshoot.md). Empieza allí para seguir los pasos.

| Si ves... | Consulta |
| -- | -- |
| `ModuleNotFoundError` o errores de importación, o una versión incorrecta de Python | Problemas con el entorno de Python (elemento 2) |
| `jupyter: command not found` | Jupyter no está instalado (elemento 3) |
| Conflictos de versiones o advertencias sobre paquetes incompatibles | Conflictos de versiones de dependencias (elemento 4) |
| Falta una configuración o `KeyError` para un ajuste | Variables de entorno no establecidas (elemento 5) |
| Un cuaderno que no se abre | El cuaderno no se abre o no se ejecuta (elemento 6) |
| El kernel se cierra o se reinicia, o te quedas sin memoria | El kernel se bloquea o se congela (elemento 7) |
| Cuadernos lentos | Los cuadernos se ejecutan lentamente (elemento 8) |
| Falla la clonación | El repositorio no se clona correctamente (elemento 1) |

¿Sigues atascado? Busca primero en las [incidencias existentes](https://github.com/microsoft/AI-For-Beginners/issues) y luego abre una nueva con el nombre de la lección y el mensaje de error completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->