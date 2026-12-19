# Entraîner Mountain Car à s’échapper

Travail pratique du [programme AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tâche

Votre objectif est d’entraîner un agent d’apprentissage par renforcement à contrôler [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) dans Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/fr/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## L’environnement

Mountain Car consiste en une voiture piégée au fond d’une vallée. L’objectif est d’atteindre le drapeau sur la colline à droite. Les actions possibles sont d’accélérer vers la gauche, d’accélérer vers la droite ou de ne pas accélérer. Les observations sont la position et la vitesse. Chaque étape rapporte une récompense de -1 ; un épisode se termine lorsque l’objectif est atteint ou est interrompu à la limite de temps.

## Notebook de départ

Commencez le travail pratique en ouvrant [MountainCar.ipynb](MountainCar.ipynb)

## Consignes

Adaptez le code CartPole de la leçon à Mountain Car. Gymnasium fournit la même interface à chaque environnement, mais votre algorithme doit tout de même être adapté aux observations, aux actions, aux récompenses et aux conditions de fin propres à chaque environnement. Mountain Car comporte deux observations (position et vitesse) et trois actions, et ses récompenses diffèrent de celles de CartPole.

Une fois votre travail terminé, testez votre politique entraînée sur plusieurs épisodes distincts et comparez-la à la référence aléatoire du notebook. Notez vos graines aléatoires et vos paramètres afin que d’autres puissent reproduire votre exécution.

## À retenir

Gymnasium fournit la même interface à chaque environnement ; essayer un algorithme d’apprentissage par renforcement dans un nouvel environnement est donc souvent simple. Vous devez tout de même vérifier que l’algorithme est adapté aux observations, aux actions et aux récompenses de l’environnement.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->