# Introducción a la visión artificial

[Visión artificial](https://wikipedia.org/wiki/Computer_vision) es una disciplina cuyo objetivo es permitir que las computadoras alcancen una comprensión de alto nivel de las imágenes digitales. Es una definición bastante amplia, porque *comprensión* puede significar muchas cosas distintas, como encontrar un objeto en una imagen (**detección de objetos**), comprender qué está sucediendo (**detección de eventos**), describir una imagen con texto o reconstruir una escena en 3D. También hay tareas especiales relacionadas con imágenes de personas: estimación de edad y emociones, detección e identificación de rostros y estimación de poses en 3D, por nombrar algunas.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Una de las tareas más sencillas de la visión artificial es la **clasificación de imágenes**.

La visión artificial suele considerarse una rama de la IA. Hoy en día, la mayoría de las tareas de visión artificial se resuelven mediante redes neuronales. A lo largo de esta sección aprenderemos más sobre el tipo especial de redes neuronales que se utiliza para la visión artificial: las [redes neuronales convolucionales](../07-ConvNets/README.md).

Sin embargo, antes de pasar la imagen a una red neuronal, en muchos casos conviene aplicar algunas técnicas algorítmicas para mejorarla.

Hay varias bibliotecas de Python disponibles para el procesamiento de imágenes:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** se puede usar para leer/y escribir distintos formatos de imagen. También es compatible con ffmpeg, una herramienta útil para convertir fotogramas de vídeo en imágenes.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (también conocida como PIL) es un poco más potente y también permite manipular imágenes, por ejemplo, mediante transformaciones, ajustes de paleta y otras operaciones.
* **[OpenCV](https://opencv.org/)** es una potente biblioteca de procesamiento de imágenes escrita en C++, que se ha convertido en el estándar *de facto* para el procesamiento de imágenes. Cuenta con una práctica interfaz para Python.
* **[dlib](http://dlib.net/)** es una biblioteca de C++ que implementa muchos algoritmos de aprendizaje automático, incluidos algunos algoritmos de visión artificial. También tiene una interfaz para Python y se puede usar para tareas complejas, como la detección de rostros y de puntos de referencia faciales.

## OpenCV

[OpenCV](https://opencv.org/) se considera el estándar *de facto* para el procesamiento de imágenes. Contiene muchos algoritmos útiles implementados en C++. También puedes llamar a OpenCV desde Python.

Un buen lugar para aprender OpenCV es [este curso de Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). En nuestro plan de estudios, nuestro objetivo no es aprender OpenCV, sino mostrarte algunos ejemplos de cuándo y cómo se puede utilizar.

### Carga de imágenes

Las imágenes se pueden representar cómodamente en Python mediante matrices de NumPy. Por ejemplo, las imágenes en escala de grises de 320 × 200 píxeles se almacenarían en una matriz de 200 × 320, mientras que las imágenes en color de las mismas dimensiones tendrían una forma de 200 × 320 × 3 (para los 3 canales de color). Para cargar una imagen, puedes usar el siguiente código:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tradicionalmente, OpenCV utiliza la codificación BGR (Azul-Verde-Rojo) para las imágenes en color, mientras que el resto de las herramientas de Python utilizan la codificación más tradicional RGB (Rojo-Verde-Azul). Para que la imagen se vea correctamente, debes convertirla al espacio de color RGB, ya sea intercambiando dimensiones en la matriz de NumPy o llamando a una función de OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

La misma `cvtColor` función se puede usar para realizar otras transformaciones de espacio de color, como convertir una imagen a escala de grises o al espacio de color HSV (Tono-Saturación-Valor) .

También puedes usar OpenCV para cargar un vídeo fotograma a fotograma; en el ejercicio se incluye un ejemplo: [Cuaderno de OpenCV](OpenCV.ipynb).

### Procesamiento de imágenes

Antes de pasar una imagen a una red neuronal, quizá quieras aplicar varios pasos de preprocesamiento. OpenCV permite hacer muchas cosas, entre ellas:

* **Cambiar el tamaño** de la imagen usando `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Desenfocar** la imagen usando `im = cv2.medianBlur(im,3)` o `im = cv2.GaussianBlur(im, (3,3), 0)`
* Cambiar el **brillo y el contraste** de la imagen se puede hacer manipulando matrices de NumPy, tal como se describe [en esta nota de Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Usar [la umbralización](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) mediante la llamada a las `cv2.threshold`/`cv2.adaptiveThreshold` funciones, lo que suele ser preferible a ajustar el brillo o el contraste.
* Aplicar distintas [transformaciones](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) a la imagen:
    - **[Las transformaciones afines](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** pueden ser útiles si necesitas combinar rotación, cambio de tamaño e inclinación de la imagen, y conoces las ubicaciones de origen y destino de tres puntos de la imagen. Las transformaciones afines mantienen paralelas las líneas paralelas.
    - **[Las transformaciones de perspectiva](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** pueden ser útiles cuando conoces las posiciones de origen y destino de 4 puntos de la imagen. Por ejemplo, si tomas una foto de un documento rectangular con la cámara de un teléfono inteligente desde cierto ángulo y quieres obtener una imagen rectangular del documento.
* Comprender el movimiento dentro de la imagen mediante el **[flujo óptico](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Ejemplos de uso de la visión artificial

En nuestro [Cuaderno de OpenCV](OpenCV.ipynb), presentamos algunos ejemplos de tareas específicas que se pueden realizar con visión artificial:

* **Preprocesamiento de una fotografía de un libro en braille**. Nos centramos en cómo usar la umbralización, la detección de características, la transformación de perspectiva y las manipulaciones de NumPy para separar los símbolos individuales de braille y clasificarlos posteriormente mediante una red neuronal.

![Imagen en braille](../../../../../translated_images/es/braille.341962ff76b1bd70.webp) | ![Imagen en braille preprocesada](../../../../../translated_images/es/braille-result.46530fea020b03c7.webp) | ![Símbolos braille](../../../../../translated_images/es/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Imagen de [OpenCV.ipynb](OpenCV.ipynb)

* **Detección de movimiento en vídeo mediante la diferencia entre fotogramas**. Si la cámara está fija, los fotogramas de la señal de la cámara deberían ser bastante similares entre sí. Como los fotogramas se representan mediante matrices, basta con restar las matrices de dos fotogramas consecutivos para obtener la diferencia entre píxeles, que debería ser pequeña en los fotogramas estáticos y aumentar cuando haya un movimiento considerable en la imagen.

![Imagen de los fotogramas de vídeo y sus diferencias](../../../../../translated_images/es/frame-difference.706f805491a0883c.webp)

> Imagen de [OpenCV.ipynb](OpenCV.ipynb)

* **Detección de movimiento mediante flujo óptico**. [El flujo óptico](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) nos permite comprender cómo se mueven los píxeles individuales en los fotogramas de vídeo. Hay dos tipos de flujo óptico:

   - **El flujo óptico denso** calcula el campo vectorial que indica hacia dónde se mueve cada píxel
   - **El flujo óptico disperso** se basa en tomar algunas características distintivas de la imagen (por ejemplo, los bordes)y trazar su trayectoria de un fotograma al siguiente.

![Imagen del flujo óptico](../../../../../translated_images/es/optical.1f4a94464579a83a.webp)

> Imagen de [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Cuadernos de ejemplo: OpenCV [prueba OpenCV en acción](OpenCV.ipynb)

Hagamos algunos experimentos con OpenCV explorando el [Cuaderno de OpenCV](OpenCV.ipynb)

## Conclusión

A veces, tareas relativamente complejas, como la detección de movimiento o de las yemas de los dedos, se pueden resolver únicamente mediante visión artificial. Por eso, es muy útil conocer las técnicas básicas de visión artificial y lo que pueden hacer bibliotecas como OpenCV.

## 🚀 Desafío

Mira [este vídeo](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) del programa AI Show para conocer el proyecto Cortic Tigers y cómo crearon una solución basada en bloques para democratizar las tareas de visión artificial mediante un robot. Investiga otros proyectos similares que ayuden a quienes empiezan a adentrarse en este campo.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Repaso y autoestudio

Lee más sobre el flujo óptico [en este excelente tutorial](https://learnopencv.com/optical-flow-in-opencv/).

## [Tarea](lab/README.md)

En este laboratorio, grabarás un vídeo con gestos sencillos y tu objetivo será extraer los movimientos/hacia arriba/hacia la izquierda/hacia la derecha

<img src="../../../../../translated_images/es/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->