# Introduction à la vision par ordinateur

[Vision par ordinateur](https://wikipedia.org/wiki/Computer_vision) est une discipline dont l’objectif est de permettre aux ordinateurs d’acquérir une compréhension approfondie des images numériques. Cette définition est assez large, car *compréhension* peut désigner bien des choses, notamment trouver un objet dans une image (**détection d’objets**), comprendre ce qui se passe (**détection d’événements**), décrire une image avec du texte ou reconstruire une scène en 3D. Il existe également des tâches particulières liées aux images de personnes : estimation de l’âge et des émotions, détection et identification des visages, estimation de la pose en 3D, pour n’en citer que quelques-unes.

## [Quiz préalable au cours](https://ff-quizzes.netlify.app/en/ai/quiz/11)

L’une des tâches les plus simples de la vision par ordinateur est la **classification d’images**.

La vision par ordinateur est souvent considérée comme une branche de l’IA. De nos jours, la plupart des tâches de vision par ordinateur sont résolues à l’aide de réseaux neuronaux. Nous en apprendrons davantage sur le type particulier de réseaux neuronaux utilisés en vision par ordinateur, les [réseaux neuronaux convolutifs](../07-ConvNets/README.md), tout au long de cette section.

Cependant, avant de transmettre l’image à un réseau neuronal, il est souvent judicieux d’utiliser des techniques algorithmiques pour améliorer l’image.

Il existe plusieurs bibliothèques Python pour le traitement d’images :

* **[imageio](https://imageio.readthedocs.io/en/stable/)** peut servir à lire et/écrire différents formats d’image. Elle prend également en charge ffmpeg, un outil pratique pour convertir des images vidéo en images fixes.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (également connue sous le nom de PIL) est un peu plus puissante et prend également en charge certaines manipulations d’images, comme le morphing, les réglages de palette et bien d’autres choses.
* **[OpenCV](https://opencv.org/)** est une puissante bibliothèque de traitement d’images écrite en C++, qui est devenue la *de facto* norme pour le traitement d’images. Elle dispose d’une interface Python pratique.
* **[dlib](http://dlib.net/)** est une bibliothèque C++ qui implémente de nombreux algorithmes d’apprentissage automatique, notamment certains algorithmes de vision par ordinateur. Elle dispose également d’une interface Python et peut être utilisée pour des tâches complexes telles que la détection des visages et des repères faciaux.

## OpenCV

[OpenCV](https://opencv.org/) est considéré comme la *de facto* norme pour le traitement d’images. Elle contient de nombreux algorithmes utiles, implémentés en C++. Vous pouvez également appeler OpenCV depuis Python.

Pour apprendre OpenCV, vous pouvez consulter [ce cours Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). Dans notre programme, notre objectif n’est pas d’apprendre OpenCV, mais de vous montrer quelques exemples de son utilisation et comment l’utiliser.

### Chargement d’images

En Python, les images peuvent être représentées facilement par des tableaux NumPy. Par exemple, les images en niveaux de gris de 320 x 200 pixels seront stockées dans un tableau de 200 x 320, et les images couleur de mêmes dimensions auront la forme 200 x 320 x 3 (pour les 3 canaux de couleur). Pour charger une image, vous pouvez utiliser le code suivant :

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Traditionnellement, OpenCV utilise le format BGR (Bleu-Vert-Rouge) pour encoder les images couleur, tandis que les autres outils Python utilisent le format RGB plus traditionnel (Rouge-Vert-Bleu). Pour que l’image s’affiche correctement, vous devez la convertir dans l’espace colorimétrique RGB, soit en permutant les dimensions dans le tableau NumPy, soit en appelant une fonction OpenCV :

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

La même `cvtColor` fonction peut servir à effectuer d’autres transformations d’espace colorimétrique, comme convertir une image en niveaux de gris ou dans l’espace colorimétrique HSV (Teinte-Saturation-Valeur) .

Vous pouvez également utiliser OpenCV pour charger une vidéo image par image ; un exemple est proposé dans l’exercice [Notebook OpenCV](OpenCV.ipynb).

### Traitement d’images

Avant de transmettre une image à un réseau neuronal, vous pouvez lui appliquer plusieurs étapes de prétraitement. OpenCV permet de faire beaucoup de choses, notamment :

* **Redimensionner** l’image à l’aide de `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Flouter** l’image à l’aide de `im = cv2.medianBlur(im,3)` ou `im = cv2.GaussianBlur(im, (3,3), 0)`
* Modifier la **luminosité et le contraste** de l’image en manipulant le tableau NumPy, comme décrit [dans cette note de Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Utiliser le [seuillage](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) en appelant les fonctions `cv2.threshold`/`cv2.adaptiveThreshold` , ce qui est souvent préférable à un réglage de la luminosité ou du contraste.
* Appliquer différentes [transformations](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) à l’image :
    - **[Les transformations affines](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** peuvent être utiles si vous devez combiner une rotation, un redimensionnement et une inclinaison de l’image, et que vous connaissez les positions de trois points dans l’image source et l’image de destination. Les transformations affines conservent le parallélisme des lignes.
    - **[Les transformations en perspective](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** peuvent être utiles lorsque vous connaissez les positions de quatre points dans l’image source et l’image de destination. Par exemple, si vous prenez en photo un document rectangulaire avec un smartphone depuis un certain angle et que vous souhaitez obtenir une image rectangulaire du document lui-même.
* Comprendre les mouvements dans l’image à l’aide du **[flux optique](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Exemples d’utilisation de la vision par ordinateur

Dans notre [Notebook OpenCV](OpenCV.ipynb), nous proposons quelques exemples d’utilisation de la vision par ordinateur pour réaliser des tâches spécifiques :

* **Prétraitement d’une photo d’un livre en braille**. Nous montrons comment utiliser le seuillage, la détection de caractéristiques, la transformation en perspective et les manipulations NumPy pour séparer les symboles braille individuels afin qu’un réseau neuronal puisse les classifier par la suite.

![Image en braille](../../../../../translated_images/fr/braille.341962ff76b1bd70.webp) | ![Image en braille prétraitée](../../../../../translated_images/fr/braille-result.46530fea020b03c7.webp) | ![Symboles braille](../../../../../translated_images/fr/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Image tirée de [OpenCV.ipynb](OpenCV.ipynb)

* **Détection de mouvements dans une vidéo par différence entre les images**. Si la caméra est fixe, les images de son flux devraient être assez similaires les unes aux autres. Comme les images sont représentées sous forme de tableaux, il suffit de soustraire les tableaux correspondant à deux images consécutives pour obtenir la différence entre les pixels. Celle-ci devrait être faible lorsque les images sont statiques et augmenter en présence d’un mouvement important dans l’image.

![Image des images vidéo et des différences entre elles](../../../../../translated_images/fr/frame-difference.706f805491a0883c.webp)

> Image tirée de [OpenCV.ipynb](OpenCV.ipynb)

* **Détection de mouvements à l’aide du flux optique**. [Le flux optique](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) nous permet de comprendre comment les pixels individuels se déplacent d’une image vidéo à l’autre. Il existe deux types de flux optique :

   - **Flux optique dense** calcule le champ de vecteurs qui indique, pour chaque pixel, où il se déplace
   - **Flux optique clairsemé** repose sur la sélection de certaines caractéristiques distinctives de l’image (p. ex. les contours), puis sur le calcul de leur trajectoire d’une image à l’autre.

![Image du flux optique](../../../../../translated_images/fr/optical.1f4a94464579a83a.webp)

> Image tirée de [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Notebooks d’exemples : OpenCV [Essayez OpenCV en action](OpenCV.ipynb)

Faisons quelques expériences avec OpenCV en explorant le [Notebook OpenCV](OpenCV.ipynb)

## Conclusion

Parfois, des tâches relativement complexes comme la détection de mouvements ou la détection du bout des doigts peuvent être résolues uniquement par la vision par ordinateur. Il est donc très utile de connaître les techniques de base de la vision par ordinateur et les possibilités offertes par des bibliothèques comme OpenCV.

## 🚀 Défi

Regardez [cette vidéo](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) de l’AI Show pour découvrir le projet Cortic Tigers et la façon dont ses membres ont créé une solution à base de blocs afin de démocratiser les tâches de vision par ordinateur grâce à un robot. Renseignez-vous sur d’autres projets similaires qui aident les débutants à découvrir ce domaine.

## [Quiz de fin de cours](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Révision et étude personnelle

Pour en savoir plus sur le flux optique, lisez [cet excellent tutoriel](https://learnopencv.com/optical-flow-in-opencv/).

## [Devoir](lab/README.md)

Dans ce laboratoire, vous allez filmer des gestes simples et votre objectif sera d’extraire les mouvements vers le haut,/vers le bas/vers la gauche/vers la droite à l’aide du flux optique.

<img src="../../../../../translated_images/fr/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->