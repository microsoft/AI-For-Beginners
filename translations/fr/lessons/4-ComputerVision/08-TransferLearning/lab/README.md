# Classification des animaux de compagnie d’Oxford à l’aide de l’apprentissage par transfert

Devoir de laboratoire du [Programme AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tâche

Imaginez que vous deviez développer une application pour une garderie d’animaux afin de cataloguer tous les animaux. L’une des fonctionnalités intéressantes d’une telle application serait de découvrir automatiquement la race à partir d’une photo. Dans ce devoir, nous utiliserons l’apprentissage par transfert pour classifier des images réelles d’animaux de compagnie provenant du jeu de données [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pour animaux de compagnie.

## Le jeu de données

Nous utiliserons le jeu de données original [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pour animaux de compagnie, qui contient 37 races différentes de chiens et de chats.

Pour télécharger le jeu de données, utilisez cet extrait de code :

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Démarrer le notebook

Commencez le laboratoire en ouvrant [OxfordPets.ipynb](OxfordPets.ipynb)

## À retenir

L’apprentissage par transfert et les réseaux pré-entraînés nous permettent de résoudre relativement facilement des problèmes réels de classification d’images. Cependant, les réseaux pré-entraînés fonctionnent bien avec des images de même type et, si nous commençons à classifier des images très différentes (par exemple, des images médicales), nous risquons d’obtenir des résultats bien moins bons.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->