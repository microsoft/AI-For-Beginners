# Classification des visages d’animaux

Travail pratique du [programme AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tâche

Imaginez que vous deviez développer une application pour une garderie pour animaux afin de cataloguer tous les animaux. L’une des fonctionnalités les plus intéressantes d’une telle application serait de reconnaître automatiquement la race à partir d’une photo. Les réseaux neuronaux permettent de le faire efficacement.

Vous devez entraîner un réseau neuronal convolutif à classifier différentes races de chats et de chiens à l’aide du jeu de données **Pet Faces** .

## Le jeu de données

Nous utiliserons le [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), qui contient des images de 37 races différentes de chiens et de chats.

![Jeu de données que nous allons utiliser](../../../../../../translated_images/fr/data.50b2a9d5484bdbf0.webp)

Pour télécharger le jeu de données, utilisez cet extrait de code :

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Remarque:** Les images du Oxford-IIIT Pet Dataset sont organisées par nom de fichier (par exemple, `Abyssinian_1.jpg`, `Bengal_2.jpg`). Le notebook contient du code permettant d’organiser ces images dans des sous-répertoires propres à chaque race, pour faciliter la classification.

## Démarrage du notebook

Commencez le travail pratique en ouvrant [PetFaces.ipynb](PetFaces.ipynb)

## À retenir

Vous avez résolu de zéro un problème relativement complexe de classification d’images! Il y avait beaucoup de classes, et vous avez tout de même obtenu une précision raisonnable! Il est également judicieux de mesurer la précision top-k, car il est facile de confondre certaines classes qui ne se distinguent pas clairement, même pour les êtres humains.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->