# Réseaux génératifs

## [Quiz de préparation](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Les réseaux de neurones récurrents (RNN) et leurs variantes à cellules à portes, comme les cellules à mémoire à long court terme (LSTM) et les unités récurrentes à portes (GRU) offraient un mécanisme de modélisation du langage, car ils peuvent apprendre l’ordre des mots et prédire le mot suivant d’une séquence. Cela nous permet d’utiliser les RNN pour des **tâches génératives**, telles que la génération de texte ordinaire, la traduction automatique et même le sous-titrage d’images.

> ✅ Pensez à toutes les fois où vous avez profité de tâches génératives, comme la complétion de texte pendant la saisie. Faites des recherches sur vos applications préférées pour voir si elles utilisent des RNN.

Dans l’architecture RNN abordée dans l’unité précédente, chaque unité RNN produisait l’état caché suivant en sortie. Cependant, nous pouvons également ajouter une autre sortie à chaque unité récurrente, ce qui nous permettrait de produire une **séquence** (de même longueur que la séquence d’origine). De plus, nous pouvons utiliser des unités RNN qui ne reçoivent pas d’entrée à chaque étape et qui prennent simplement un vecteur d’état initial, puis produisent une séquence de sorties.

Cela permet de créer différentes architectures neuronales, présentées dans l’image ci-dessous :

![Image présentant des architectures courantes de réseaux de neurones récurrents.](../../../../../translated_images/fr/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Image tirée de l’article de blog [L’efficacité déraisonnable des réseaux de neurones récurrents](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) de [Andrej Karpaty](http://karpathy.github.io/)

* **Un à un** est un réseau neuronal traditionnel avec une entrée et une sortie
* **Un à plusieurs** est une architecture générative qui accepte une valeur d’entrée et génère une séquence de valeurs de sortie. Par exemple, si nous voulons entraîner un réseau de **sous-titrage d’images** qui produirait une description textuelle d’une image, nous pouvons fournir une image en entrée, la faire passer par un CNN pour obtenir son état caché, puis utiliser une chaîne récurrente pour générer la légende mot par mot
* **Plusieurs à un** correspond aux architectures RNN décrites dans l’unité précédente, comme la classification de texte
* **Plusieurs à plusieurs**, ou **séquence à séquence** correspond à des tâches telles que la **traduction automatique**, où un premier RNN rassemble toutes les informations de la séquence d’entrée dans l’état caché, puis une autre chaîne de RNN déploie cet état pour produire la séquence de sortie.

Dans cette unité, nous nous concentrerons sur des modèles génératifs simples qui nous aident à générer du texte. Par souci de simplicité, nous utiliserons une tokenisation au niveau des caractères.

Nous entraînerons ce RNN à générer du texte étape par étape. À chaque étape, nous prendrons une séquence de caractères de longueur `nchars`, et demanderons au réseau de générer le caractère de sortie suivant pour chaque caractère d’entrée :

![Image montrant un exemple de génération par RNN du mot « HELLO ».](../../../../../translated_images/fr/rnn-generate.56c54afb52f9781d.webp)

Lors de la génération de texte (pendant l’inférence), nous commençons par un **texte d’amorce**, qui est transmis aux cellules RNN pour générer son état intermédiaire, puis la génération commence à partir de cet état. Nous générons un caractère à la fois et transmettons l’état ainsi que le caractère généré à une autre cellule RNN pour obtenir le suivant, jusqu’à ce que nous ayons généré suffisamment de caractères.

<img src="../../../../../translated_images/fr/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Image de l’auteur

## ✍️ Exercices : réseaux génératifs

Poursuivez votre apprentissage dans les notebooks suivants :

* [Réseaux génératifs avec PyTorch](GenerativePyTorch.ipynb)
* [Réseaux génératifs avec TensorFlow](GenerativeTF.ipynb)

## Génération de texte souple et température

La sortie de chaque cellule RNN est une distribution de probabilité des caractères. Si nous choisissons toujours le caractère ayant la probabilité la plus élevée comme prochain caractère du texte généré, le texte peut souvent se mettre à « tourner en boucle » sur les mêmes séquences de caractères, comme dans cet exemple :

```
today of the second the company and a second the company ...
```

Cependant, si nous examinons la distribution de probabilité du caractère suivant, il se peut que l’écart entre quelques-unes des probabilités les plus élevées soit faible ; par exemple, un caractère peut avoir une probabilité de 0,2, un autre de 0,19, etc. Ainsi, pour le caractère suivant de la séquence '*play*', le caractère suivant pourrait tout aussi bien être une espace ou un **e** (comme dans le mot *player*).

Cela nous amène à conclure qu’il n’est pas toujours « juste » de sélectionner le caractère ayant la probabilité la plus élevée, car choisir le deuxième pourrait tout de même produire un texte cohérent. Il est plus judicieux d’ **échantillonner** des caractères à partir de la distribution de probabilité produite par le réseau. Nous pouvons également utiliser un paramètre, la **température**, qui aplatira la distribution de probabilité si nous voulons ajouter du hasard, ou la rendre plus abrupte si nous voulons privilégier les caractères ayant les probabilités les plus élevées.

Découvrez comment cette génération de texte souple est mise en œuvre dans les notebooks mentionnés ci-dessus.

## Conclusion

Bien que la génération de texte puisse être utile en soi, ses principaux avantages viennent de la possibilité de générer du texte à partir d’un vecteur de caractéristiques initial à l’aide de RNN. Par exemple, la génération de texte est utilisée dans la traduction automatique (séquence à séquence ; dans ce cas, le vecteur d’état du *encodeur* est utilisé pour générer ou *décoder* le message traduit), ou encore pour générer la description textuelle d’une image (auquel cas le vecteur de caractéristiques proviendrait d’un extracteur CNN).

## 🚀 Défi

Suivez quelques cours Microsoft Learn sur ce sujet

* Génération de texte avec [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Quiz de fin de cours](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Révision et étude personnelle

Voici quelques articles pour approfondir vos connaissances

* Différentes approches de génération de texte avec les chaînes de Markov, LSTM et GPT-2 : [article de blog](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Exemple de génération de texte dans la [documentation de Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Devoir](lab/README.md)

Nous avons vu comment générer du texte caractère par caractère. Dans le laboratoire, vous explorerez la génération de texte au niveau des mots.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->