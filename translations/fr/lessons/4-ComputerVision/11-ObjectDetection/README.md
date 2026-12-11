# Détection d’objets

Jusqu’à présent, les modèles de classification d’images que nous avons étudiés prenaient une image en entrée et produisaient un résultat catégoriel, comme la classe « chiffre » dans un problème MNIST. Cependant, dans bien des cas, nous ne voulons pas seulement savoir qu’une image représente des objets : nous voulons pouvoir déterminer leur emplacement précis. C’est précisément l’objectif de la **détection d’objets**.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Détection d’objets](../../../../../translated_images/fr/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Image tirée du [site web de YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Une approche naïve de la détection d’objets

Supposons que nous voulions trouver un chat dans une image. Une approche très naïve de la détection d’objets consisterait à :

1. Diviser l’image en plusieurs cases
2. Effectuer une classification d’image sur chaque case.
3. Les cases dont l’activation est suffisamment élevée peuvent être considérées comme contenant l’objet recherché.

![Détection d’objets naïve](../../../../../translated_images/fr/naive-detection.e7f1ba220ccd08c6.webp)

> *Image tirée du [cahier d’exercices](ObjectDetection.ipynb)*

Cependant, cette approche est loin d’être idéale, car elle ne permet à l’algorithme de localiser que très approximativement la boîte englobante de l’objet. Pour obtenir une localisation plus précise, nous devons effectuer une sorte de **régression** pour prédire les coordonnées des boîtes englobantes — et pour cela, nous avons besoin de jeux de données spécifiques.

## Régression pour la détection d’objets

[Cet article de blog](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) propose une excellente introduction accessible à la détection de formes.

## Jeux de données pour la détection d’objets

Vous pourrez rencontrer les jeux de données suivants pour cette tâche :

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 classes
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 classes, des boîtes englobantes et des masques de segmentation

![COCO](../../../../../translated_images/fr/coco-examples.71bc60380fa6cceb.webp)

## Mesures de détection d’objets

### Intersection sur union

Alors qu’il est facile de mesurer les performances de l’algorithme en classification d’images, pour la détection d’objets, nous devons mesurer à la fois la justesse de la classe et la précision de l’emplacement de la boîte englobante prédite. Pour ce dernier point, nous utilisons ce qu’on appelle l’ **intersection sur union** (IoU), qui mesure le degré de chevauchement entre deux boîtes (ou deux zones quelconques) .

![IoU](../../../../../translated_images/fr/iou_equation.9a4751d40fff4e11.webp)

> *Figure 2 de [cet excellent article de blog sur l’IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

L’idée est simple : nous divisons l’aire d’intersection de deux figures par l’aire de leur union. Pour deux zones identiques, l’IoU vaut 1, tandis que pour des zones totalement disjointes, il vaut 0. Dans les autres cas, sa valeur se situe entre 0 et 1. En général, nous ne retenons que les boîtes englobantes dont l’IoU dépasse une certaine valeur.

### Précision moyenne

Supposons que nous voulions mesurer la qualité de la reconnaissance d’une classe d’objets $C$ . Pour la mesurer, nous utilisons les métriques de **précision moyenne** , calculées comme suit :

1. Considérons la courbe précision-rappel, qui montre la précision en fonction de la valeur du seuil de détection (entre 0 et 1).
2. Selon le seuil, nous détecterons plus ou moins d’objets dans l’image, et obtiendrons différentes valeurs de précision et de rappel.
3. La courbe aura l’allure suivante :

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Image tirée de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

La précision moyenne pour une classe donnée $C$ correspond à l’aire sous cette courbe. Plus précisément, l’axe du rappel est généralement divisé en 10 parties, et la précision est calculée comme la moyenne sur tous ces points :

$$
AP = {1\sur 11}\somme_{i=0}^{10}\boîte{Précision}(\boîte{Rappel}={i\sur 10})
$$

### AP et IoU

Nous ne prendrons en compte que les détections dont l’IoU dépasse une certaine valeur. Par exemple, dans le jeu de données PASCAL VOC, on utilise généralement un $\boîte{seuil d’IoU} = 0.5$ , tandis que dans COCO, l’AP est mesurée pour différentes valeurs du $\boîte{seuil d’IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Image tirée de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Précision moyenne moyenne — mAP

La principale mesure utilisée pour la détection d’objets s’appelle la **précision moyenne moyenne**, ou **mAP**. Il s’agit de la précision moyenne calculée sur l’ensemble des classes d’objets, et parfois aussi sur différentes valeurs du $\boîte{seuil d’IoU}$. Le calcul de la **mAP** est décrit
[dans cet article de blog](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), ainsi que [dans cet article avec des exemples de code](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Suppression des non-maxima

Les détecteurs prédisent généralement plusieurs boîtes qui se chevauchent pour un même objet. Pour ne conserver qu’une seule boîte par objet, presque tous les détecteurs terminent par une étape de **suppression des non-maxima** (NMS):

1. Triez les boîtes par score de confiance et conservez la meilleure.
2. Éliminez toutes les boîtes restantes qui chevauchent la boîte conservée avec une IoU supérieure à un seuil (par exemple 0,5) — elles décrivent probablement le même objet.
3. Répétez l’opération avec les boîtes restantes.

Un **seuil de score** distinct élimine les boîtes dont le niveau de confiance est faible. Ensemble, ces deux paramètres déterminent le compromis entre les objets manqués et les fausses alertes. Vous pouvez implémenter vous-même l’IoU, la NMS et l’AP dans le [notebook PyTorch](ObjectDetectionPyTorch.ipynb).

## Différentes approches de détection d’objets

Il existe deux grandes catégories d’algorithmes de détection d’objets :

* **Réseaux de propositions de régions** (R-CNN, Fast R-CNN, Faster R-CNN). L’idée principale consiste à générer des **régions d’intérêt** (ROI) puis à y appliquer un CNN afin de rechercher l’activation maximale. Cette méthode ressemble un peu à l’approche naïve, à ceci près que les ROI sont générées de manière plus astucieuse. L’un des principaux inconvénients de ces méthodes est leur lenteur, car le classificateur CNN doit traiter l’image de nombreuses fois.
* **En un seul passage** (YOLO, SSD, RetinaNet) . Dans ces architectures, le réseau est conçu pour prédire à la fois les classes et les ROI en un seul passage.

### R-CNN : CNN basé sur des régions

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) utilise [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) pour générer une structure hiérarchique de régions ROI, qui sont ensuite transmises à des extracteurs de caractéristiques CNN et à des classificateurs SVM pour déterminer la classe de l’objet, ainsi qu’à une régression linéaire pour déterminer les *coordonnées de la boîte englobante* . [Article officiel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/fr/rcnn1.cae407020dfb1d1f.webp)

> *Image tirée de van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/fr/rcnn2.2d9530bb83516484.webp)

> *Images tirées de [cet article de blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN — Fast R-CNN

Cette approche est similaire à R-CNN, mais les régions sont définies après l’application des couches de convolution.

![FRCNN](../../../../../translated_images/fr/f-rcnn.3cda6d9bb4188875.webp)

> Image tirée de [l’article officiel](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

L’idée principale de cette approche consiste à utiliser un réseau neuronal pour prédire les ROI : c’est ce qu’on appelle un *réseau de propositions de régions*. [Article](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/fr/faster-rcnn.8d46c099b87ef30a.webp)

> Image tirée de [l’article officiel](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN : réseau entièrement convolutionnel basé sur des régions

Cet algorithme est encore plus rapide que Faster R-CNN. L’idée principale est la suivante :

1. Nous extrayons des caractéristiques à l’aide de ResNet-101
1. Les caractéristiques sont traitées par une **carte de scores sensible à la position**. Chaque objet parmi les $C$ classes est divisé en $k\fois k$ régions, et nous entraînons le modèle à prédire les parties des objets.
1. Pour chaque partie parmi les $k\fois k$ régions, tous les réseaux votent pour les classes d’objets, et la classe ayant obtenu le plus de votes est sélectionnée.

![Image de r-fcn](../../../../../translated_images/fr/r-fcn.13eb88158b99a3da.webp)

> Image tirée de [l’article officiel](https://arxiv.org/abs/1605.06409)

### YOLO — You Only Look Once

YOLO est un algorithme en temps réel qui fonctionne en un seul passage. L’idée principale est la suivante :

 * L’image est divisée en $S\fois S$ régions
 * Pour chaque région, le **CNN** prédit $n$ objets possibles, les *coordonnées de la boîte englobante* et la *probabilité de confiance*=*de l’* * IoU.

 ![YOLO](../../../../../translated_images/fr/yolo.a2648ec82ee8bb4e.webp)

> Image tirée de [l’article officiel](https://arxiv.org/abs/1506.02640)

### Autres algorithmes

* RetinaNet : [article officiel](https://arxiv.org/abs/1708.02002)
   - [Implémentation PyTorch dans Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implémentation Keras](https://github.com/fizyr/keras-retinanet)
   - [Détection d’objets avec RetinaNet](https://keras.io/examples/vision/retinanet/) dans les exemples Keras
* SSD (Single Shot Detector): [article officiel](https://arxiv.org/abs/1512.02325)

### Détecteurs modernes

La détection d’objets est un domaine qui évolue rapidement, et les architectures présentées ci-dessus constituent le fondement des méthodes utilisées aujourd’hui :

* La **famille YOLO** a continué d’évoluer bien au-delà de la version d’origine (YOLOv2, v3, ... ainsi que les modèles maintenus [Ultralytics YOLO](https://docs.ultralytics.com/) et leurs). Ces modèles sont très utilisés dans les applications en temps réel et s’emploient facilement avec seulement quelques lignes de Python.
* **DETR** ([article](https://arxiv.org/abs/2005.12872)) utilise un transformeur pour prédire directement un *ensemble* de boîtes de taille fixe, sans avoir besoin de NMS ni de propositions de régions conçues à la main. Des modèles DETR préentraînés sont disponibles dans la [bibliothèque Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Des détecteurs Faster R-CNN, RetinaNet, SSD et autres, préentraînés sur COCO, sont disponibles directement dans [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). En pratique, vous commencerez souvent avec un tel modèle et l’affinerez sur vos propres données.

## ✍️ Exercices : détection d’objets

Poursuivez votre apprentissage avec les notebooks suivants :

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - l’approche naïve fondée sur des cases et un modèle simple de régression de boîtes englobantes dans Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implémenter l’IoU, la suppression des non-maxima et la précision moyenne à partir de zéro, puis exécuter un détecteur d’objets préentraîné `torchvision` sur une image réelle.

## Conclusion

Dans cette leçon, vous avez fait un tour d’horizon rapide des différentes méthodes de détection d’objets!

## 🚀 Défi

Lisez ces articles et notebooks sur YOLO et essayez-les par vous-même

* [Un bon article de blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) qui décrit YOLO
 * [Site officiel](https://pjreddie.com/darknet/yolo/)
 * Yolo : [implémentation Keras](https://github.com/experiencor/keras-yolo2), [notebook pas à pas](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2 : [implémentation Keras](https://github.com/experiencor/keras-yolo2), [notebook pas à pas](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Révision et étude individuelle

* [Détection d’objets](https://tjmachinelearning.com/lectures/1718/obj/) par Nikhil Sardana
* [Une bonne comparaison des algorithmes de détection d’objets](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Présentation des algorithmes d’apprentissage profond pour la détection d’objets](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Introduction pas à pas aux algorithmes fondamentaux de détection d’objets](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implémentation de Faster R-CNN en Python pour la détection d’objets](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Devoir : détection d’objets](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->