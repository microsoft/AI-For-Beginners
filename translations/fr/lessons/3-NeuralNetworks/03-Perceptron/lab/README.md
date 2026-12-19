# Classification multiclasse avec le perceptron

Travaux pratiques tirés du [programme AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tâche

À l’aide du code développé dans cette leçon pour la classification binaire des chiffres manuscrits de MNIST, créez un classificateur multiclasse capable de reconnaître n’importe quel chiffre. Calculez la précision de classification sur les jeux de données d’entraînement et de test, puis affichez la matrice de confusion.

## Conseils

1. Pour chaque chiffre, créez un jeu de données destiné à un classificateur binaire « ce chiffre contre tous les autres »
1. Entraînez 10 perceptrons différents pour la classification binaire (un pour chaque chiffre)
1. Définissez une fonction qui classera un chiffre en entrée

> **Conseil**: Si nous combinons les poids des 10 perceptrons en une seule matrice, nous devrions pouvoir appliquer les 10 perceptrons aux chiffres en entrée par une seule multiplication matricielle. Il suffit alors de trouver le chiffre le plus probable en appliquant simplement `argmax` l’opération à la sortie.

## Démarrer le notebook

Commencez le TP en ouvrant [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->