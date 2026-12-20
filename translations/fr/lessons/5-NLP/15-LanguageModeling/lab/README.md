# Entraîner un modèle Skip-Gram

Exercice de laboratoire du programme [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Tâche

Dans ce laboratoire, nous vous mettons au défi d’entraîner un modèle Word2Vec à l’aide de la technique Skip-Gram. Entraînez un réseau avec des plongements pour prédire les mots voisins dans une fenêtre Skip-Gram de $N$jetons de large. Vous pouvez utiliser le [code de cette leçon](../CBoW-TF.ipynb), et le modifier légèrement.

## Le jeu de données

Vous pouvez utiliser n’importe quel livre. Vous trouverez de nombreux textes gratuits sur [Project Gutenberg](https://www.gutenberg.org/), par exemple, voici un lien direct vers [Alice au pays des merveilles](https://www.gutenberg.org/files/11/11-0.txt)) de Lewis Carroll. Vous pouvez aussi utiliser les pièces de Shakespeare, que vous pouvez récupérer à l’aide du code suivant :

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Explorez!

Si vous avez le temps et souhaitez approfondir le sujet, essayez d’explorer plusieurs pistes :

* Quel est l’effet de la taille des plongements sur les résultats ?
* Quel est l’effet des différents styles de texte sur le résultat ?
* Choisissez plusieurs types de mots très différents ainsi que leurs synonymes, obtenez leurs représentations vectorielles, appliquez une ACP pour réduire leur dimension à 2, puis tracez-les dans un espace 2D. Voyez-vous des tendances ?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->