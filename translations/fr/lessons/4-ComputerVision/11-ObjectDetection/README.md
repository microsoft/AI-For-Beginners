# Détection d’objets

Jusqu’à présent, les modèles de classification d’images que nous avons étudiés prenaient une image en entrée et produisaient un résultat catégoriel, par exemple la classe « chiffre » dans un problème MNIST. Cependant, dans bien des cas, nous ne voulons pas seulement savoir qu’une image représente des objets : nous voulons pouvoir déterminer leur emplacement précis. C’est exactement le but de la **détection d’objets**.

## [Quiz préliminaire](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Détection d’objets](../../../../../translated_images/fr/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Image provenant du [site Web de YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Une approche naïve de la détection d’objets

Si nous voulions repérer un chat dans une image, une approche très naïve de la détection d’objets serait la suivante :

1. Découper l’image en plusieurs tuiles
2. Effectuer une classification d’image sur chaque tuile.
3. On peut considérer que les tuiles dont l’activation est suffisamment élevée contiennent l’objet recherché.

![Détection d’objets naïve](../../../../../translated_images/fr/naive-detection.e7f1ba220ccd08c6.webp)

> *Image provenant du [cahier d’exercices](ObjectDetection.ipynb)*

Cependant, cette approche est loin d’être idéale, car elle ne permet à l’algorithme de localiser la boîte englobante de l’objet que de manière très imprécise. Pour obtenir une localisation plus précise, nous devons effectuer une sorte de **régression** afin de prédire les coordonnées des boîtes englobantes — et pour cela, il nous faut des jeux de données spécifiques.

## Régression pour la détection d’objets

[Cet article de blog](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) propose une excellente introduction accessible à la détection de formes.

## Jeux de données pour la détection d’objets

Vous pourrez rencontrer les jeux de données suivants pour cette tâche :

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) — 20 classes
* [COCO](http://cocodataset.org/#home) — Common Objects in Context. 80 classes, boîtes englobantes et masques de segmentation

![COCO](../../../../../translated_images/fr/coco-examples.71bc60380fa6cceb.webp)

## Mesures de détection d’objets

### Intersection sur union

Pour la classification d’images, il est facile de mesurer les performances de l’algorithme, mais pour la détection d’objets, nous devons mesurer à la fois l’exactitude de la classe et la précision de l’emplacement de la boîte englobante estimée. Pour ce dernier aspect, nous utilisons la mesure appelée **Intersection sur union** (IoU), qui mesure le degré de chevauchement de deux boîtes (ou de deux zones quelconques) .

![IoU](../../../../../translated_images/fr/iou_equation.9a4751d40fff4e11.webp)

> *Figure 2 de [cet excellent article de blog sur l’IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

L’idée est simple : nous divisons l’aire d’intersection de deux figures par l’aire de leur union. Pour deux zones identiques, l’IoU vaut 1, tandis que pour des zones complètement disjointes, elle vaut 0. Dans les autres cas, elle se situe entre 0 et 1. En général, nous ne prenons en compte que les boîtes englobantes dont l’IoU dépasse une certaine valeur.

### Précision moyenne

Supposons que nous voulions mesurer la qualité de la détection d’une classe d’objets $C$ . Pour la mesurer, nous utilisons la mesure de **précision moyenne** , calculée comme suit :

1. Considérons la courbe précision-rappel, qui montre la précision en fonction du seuil de détection (de 0 à 1).
2. Selon le seuil, nous détecterons plus ou moins d’objets dans l’image, et obtiendrons différentes valeurs de précision et de rappel.
3. La courbe ressemblera à ceci :

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Image provenant de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

La précision moyenne pour une classe donnée $C$ correspond à l’aire sous cette courbe. Plus précisément, l’axe du rappel est généralement divisé en 10 parties, et la précision est calculée comme la moyenne sur tous ces points :

$$
AP = {1\sur11}\somme_{i=0}^{10}\mbox{Précision}(\mbox{Rappel}={i\sur10})
$$

### AP et IoU

Nous ne prendrons en compte que les détections dont l’IoU dépasse une certaine valeur. Par exemple, dans le jeu de données PASCAL VOC, on suppose généralement que $\mbox{seuil d’IoU} = 0.5$ tandis que dans COCO, l’AP est mesurée pour différentes valeurs du $\mbox{seuil d’IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Image provenant de [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Précision moyenne — mAP

La principale mesure utilisée pour la détection d’objets s’appelle la **précision moyenne**, ou **mAP**. Il s’agit de la précision moyenne, calculée sur toutes les classes d’objets, et parfois aussi sur plusieurs valeurs du $\mbox{seuil d’IoU}$. Plus précisément, le calcul de la **mAP** est décrit
[dans cet article de blog](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), ainsi que [ici, avec des exemples de code](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Suppression des non-maximums

Les détecteurs prédisent généralement plusieurs boîtes qui se chevauchent pour un même objet. Pour ne conserver qu’une seule boîte par objet, presque tous les détecteurs terminent par une étape de **suppression des non-maximums** (NMS):

1. Trier les boîtes par score de confiance et conserver la meilleure.
2. Éliminer toutes les autres boîtes qui chevauchent la boîte conservée avec une IoU supérieure à un seuil (par exemple 0,5) — elles décrivent très probablement le même objet.
3. Répéter l’opération avec les boîtes restantes.

Un **seuil de score** distinct élimine les boîtes ayant une faible confiance. Ensemble, ces deux paramètres déterminent le compromis entre les objets manqués et les fausses détections. Vous pouvez implémenter vous-même l’IoU, la NMS et l’AP dans le [notebook PyTorch](ObjectDetectionPyTorch.ipynb).

## Différentes approches de détection d’objets

Il existe deux grandes catégories d’algorithmes de détection d’objets :

* **Réseaux de propositions de régions** (R-CNN, Fast R-CNN, Faster R-CNN). L’idée principale consiste à générer des **régions d’intérêt** (ROI) puis à appliquer un CNN à celles-ci pour rechercher les activations maximales. Cette méthode ressemble un peu à l’approche naïve, sauf que les ROI sont générées de façon plus astucieuse. L’un des principaux inconvénients de ces méthodes est leur lenteur, car le classificateur CNN doit traiter l’image de nombreuses fois.
* **En une seule passe** (YOLO, SSD, RetinaNet) . Dans ces architectures, le réseau est conçu pour prédire à la fois les classes et les ROI en une seule passe.

### R-CNN : CNN basé sur des régions

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) utilise [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) pour générer une structure hiérarchique de régions ROI, ensuite transmises à des extracteurs de caractéristiques CNN et à des classificateurs SVM afin de déterminer la classe de l’objet, ainsi qu’à une régression linéaire pour déterminer les *coordonnées de la boîte englobante* . [Article officiel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/fr/rcnn1.cae407020dfb1d1f.webp)

> *Image provenant de van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/fr/rcnn2.2d9530bb83516484.webp)

> *Images provenant de [cet article de blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN — Fast R-CNN

Cette approche ressemble à R-CNN, mais les régions sont définies après l’application des couches de convolution.

![FRCNN](../../../../../translated_images/fr/f-rcnn.3cda6d9bb4188875.webp)

> Image provenant de [l’article officiel](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

L’idée principale de cette approche est d’utiliser un réseau neuronal pour prédire les ROI — le réseau appelé *réseau de propositions de régions*. [Article](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/fr/faster-rcnn.8d46c099b87ef30a.webp)

> Image provenant de [l’article officiel](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN : réseau entièrement convolutionnel basé sur des régions

Cet algorithme est encore plus rapide que Faster R-CNN. Voici son idée principale :

1. Nous extrayons les caractéristiques à l’aide de ResNet-101
1. Les caractéristiques sont traitées par une **carte de scores sensible à la position**. Chaque objet des $C$ classes est divisé en $k\fois k$ régions, et le réseau est entraîné à prédire les parties des objets.
1. Pour chaque partie des $k\fois k$ régions, tous les réseaux votent pour les classes d’objets, et la classe ayant reçu le plus de votes est sélectionnée.

![image R-FCN](../../../../../translated_images/fr/r-fcn.13eb88158b99a3da.webp)

> Image provenant de l’ [article officiel](https://arxiv.org/abs/1605.06409)

### YOLO — You Only Look Once

YOLO est un algorithme en temps réel qui fonctionne en une seule passe. Voici son idée principale :

 * L’image est divisée en $S\fois S$ régions
 * Pour chaque région, **le CNN** prédit $n$ objets possibles, les *coordonnées de la boîte englobante* et la *probabilité de*=*confiance* * IoU.

 ![YOLO](../../../../../translated_images/fr/yolo.a2648ec82ee8bb4e.webp)

> Image provenant de l’ [article officiel](https://arxiv.org/abs/1506.02640)

### Autres algorithmes

* RetinaNet : [article officiel](https://arxiv.org/abs/1708.02002)
   - [Implémentation PyTorch dans Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implémentation Keras](https://github.com/fizyr/keras-retinanet) (historique, non mise à jour depuis mars 2023)
   - [Détection d’objets avec RetinaNet](https://keras.io/examples/vision/retinanet/) dans les exemples Keras
* SSD (Single Shot Detector): [article officiel](https://arxiv.org/abs/1512.02325)

### Détecteurs modernes

La détection d’objets est un domaine qui évolue rapidement, et les architectures présentées ci-dessus constituent les fondements des méthodes utilisées aujourd’hui :

* La famille **YOLO** a continué d’évoluer bien au-delà de la version originale (YOLOv2, v3, ... ainsi que les modèles maintenus [Ultralytics YOLO](https://docs.ultralytics.com/) modèles). Ces modèles sont populaires pour les applications en temps réel et sont faciles à utiliser avec seulement quelques lignes de Python.
* **DETR** ([article](https://arxiv.org/abs/2005.12872)) utilise un transformeur pour prédire directement un *ensemble* de boîtes de taille fixe ; il n’a donc pas besoin de NMS ni de propositions de régions conçues manuellement. Des modèles DETR préentraînés sont disponibles dans la bibliothèque [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Des détecteurs préentraînés Faster R-CNN, RetinaNet, SSD et autres, entraînés sur COCO, sont disponibles directement dans [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). En pratique, vous commencerez souvent par utiliser un tel modèle et l’affinerez sur vos propres données.

## ✍️ Exercices : détection d’objets

Poursuivez votre apprentissage dans les notebooks suivants :

* [ObjectDetection.ipynb](ObjectDetection.ipynb) — l’approche naïve basée sur des tuiles et un modèle simple de régression des boîtes englobantes dans Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) — implémenter l’IoU, la suppression des non-maximums et la précision moyenne à partir de zéro, puis exécuter un détecteur d’objets préentraîné `torchvision` sur une image réelle.

## Conclusion

Dans cette leçon, vous avez fait un tour d’horizon des différentes façons de réaliser la détection d’objets!

## 🚀 Défi

Lisez ces articles et notebooks sur YOLO. Ils sont historiques : ils présentent le YOLO original et YOLOv2, et utilisent du code de l’époque de Keras 2 et TensorFlow 1, qui n’a pas été mis à jour depuis 2023. Lisez-les donc pour comprendre les idées plutôt que pour les exécuter. Pour essayer vous-même un détecteur, utilisez les modèles torchvision préentraînés dans [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) ou les modèles maintenus [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [Bon article de blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) présentant YOLO (2018)
 * [Site officiel](https://pjreddie.com/darknet/yolo/)
 * Yolo : [implémentation Keras](https://github.com/experiencor/keras-yolo2) (historique, dernière mise à jour en mars 2023), [notebook pas à pas](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2 : [implémentation Keras](https://github.com/experiencor/keras-yolo2) (historique), [notebook pas à pas](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz de fin de leçon](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Révision et étude personnelle

* [Détection d’objets](https://tjmachinelearning.com/lectures/1718/obj/) par Nikhil Sardana
* [Une bonne comparaison des algorithmes de détection d’objets](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Présentation des algorithmes d’apprentissage profond pour la détection d’objets](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Introduction pas à pas aux algorithmes de base de détection d’objets](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implémentation de Faster R-CNN en Python pour la détection d’objets](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Travail pratique : Détection d’objets](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->