# Apprentissage par renforcement profond

L’apprentissage par renforcement (AR) est considéré comme l’un des paradigmes fondamentaux de l’apprentissage automatique, avec l’apprentissage supervisé et l’apprentissage non supervisé. Alors que dans l’apprentissage supervisé, nous nous appuyons sur un jeu de données dont les résultats sont connus, l’AR repose sur le **l’apprentissage par la pratique**. Par exemple, lorsque nous découvrons un jeu vidéo, nous commençons à jouer, même sans en connaître les règles, et nous parvenons bientôt à améliorer nos compétences en jouant et en adaptant notre comportement.

## [Quiz préparatoire](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Pour effectuer de l’AR, nous avons besoin de :

* Un **environnement** ou **simulateur** qui définit les règles du jeu. Nous devons pouvoir mener des expériences dans le simulateur et en observer les résultats.
* Une **fonction de récompense**, qui indique le degré de réussite de notre expérience. Dans le cas de l’apprentissage d’un jeu vidéo, la récompense serait notre score final.

Un agent utilise les récompenses pour adapter son comportement au fil de nombreux épisodes, même si chaque épisode ne s’améliore pas nécessairement. Certains environnements fournissent une rétroaction après chaque action, tandis que d’autres proposent des récompenses rares ou différées. Une récompense isolée ne révèle pas toujours dans quelle mesure une action antérieure a contribué au résultat final.

Pendant l’AR, nous effectuons généralement de nombreuses expériences. Au cours de chaque expérience, nous devons trouver un équilibre entre suivre la stratégie optimale que nous avons apprise jusqu’ici (**exploitation**) et explorer de nouveaux états possibles (**exploration**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) est le successeur maintenu d’OpenAI Gym. Il fournit une interface commune à des environnements tels que CartPole et Mountain Car ; certains environnements nécessitent des paquets supplémentaires. Consultez le [guide d’utilisation de base](https://gymnasium.farama.org/introduction/basic_usage/) pour la configuration.

> Les notebooks CartPole ci-dessous utilisent Gymnasium. L’un utilise TensorFlow et les deux autres PyTorch. La visualisation facultative nécessite le paquet `classic-control` supplémentaire (`pip install "gymnasium[classic-control]"`) ainsi qu’un écran. Les résultats d’entraînement varient d’une exécution à l’autre, et un agent peut avoir besoin de davantage d’entraînement avant de maintenir la perche en équilibre.

## Équilibrage de CartPole

Vous avez probablement tous vu des dispositifs d’équilibrage modernes tels que le *Segway* ou les *gyropodes*. Ils parviennent à s’équilibrer automatiquement en ajustant leurs roues en réponse à un signal provenant d’un accéléromètre ou d’un gyroscope. Dans cette section, nous allons apprendre à résoudre un problème similaire : équilibrer une perche. Cela ressemble à la situation où un artiste de cirque doit tenir une perche en équilibre sur sa main, mais ici, l’équilibrage de la perche ne se fait qu’en 1D.

Une version simplifiée de l’équilibrage est appelée problème **CartPole** . Dans l’environnement CartPole, nous avons un chariot horizontal qui peut se déplacer vers la gauche ou la droite, et le but est d’équilibrer une perche verticale posée sur le chariot pendant qu’il se déplace.

<img alt="a cartpole" src="../../../../../translated_images/fr/cartpole.f52a67f27e058170.webp" width="200"/>

Pour créer et utiliser cet environnement, nous avons besoin de quelques lignes de code Python :

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Chaque environnement est accessible exactement de la même manière :
* `env.reset()` démarre un épisode. Elle renvoie la première observation et un `info` dictionnaire contenant des informations supplémentaires.
* `env.step(action)` effectue une action et renvoie cinq valeurs : l’observation suivante, la récompense, `terminated`, `truncated` et `info`.
  * `terminated` est `True` lorsque la tâche atteint un état final. Dans CartPole, cela se produit lorsque la perche s’incline trop ou que le chariot s’éloigne trop du centre.
  * `truncated` est `True` lorsqu’une limite externe, telle qu’un nombre maximal d’étapes, met fin à l’épisode.
  * Dans les deux cas, l’épisode prend fin ; nous bouclons donc jusqu’à `terminated or truncated`.

Pourquoi deux indicateurs ? Après une limite de temps, la perche aurait pu continuer à tenir en équilibre ; un algorithme d’apprentissage peut donc utiliser sa propre estimation de la récompense à venir. Apprendre à partir de sa propre estimation de la récompense future, au lieu d’attendre les récompenses réelles, s’appelle le **bootstrap**. Après une chute, il n’y a plus rien à gagner, donc rien à estimer. Vous retrouverez cette idée dans les notebooks sur les méthodes acteur-critique.

Cet exemple s’exécute sans écran et utilise une politique aléatoire ; il n’entraîne donc pas d’agent. Pour afficher une fenêtre graphique, créez un environnement distinct avec `render_mode="human"`; le rendu nécessite un écran compatible et les dépendances classic-control.

> De nombreux anciens tutoriels ont été écrits pour des versions antérieures du paquet `gym` , dans lesquelles `step()` renvoie quatre valeurs. Si vous voyez `ValueError: too many values to unpack (expected 4)`, le code attend quatre valeurs ; Gymnasium en renvoie cinq, comme illustré ci-dessus.

Dans l’exemple ci-dessus, nous effectuons une action aléatoire à chaque étape, ce qui explique pourquoi l’expérience est très courte :

![CartPole sans équilibrage](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Le but d’un algorithme d’AR est d’entraîner un modèle, appelé **politique** &pi; qui renverra l’action à effectuer en réponse à un état donné. Nous pouvons aussi considérer la politique comme probabiliste : par exemple, pour tout état *s* et toute action *a* elle renverra la probabilité &pi;(*a*|*s*) selon laquelle nous devrions effectuer *a* dans l’état *s*.

## Algorithme des gradients de politique

La manière la plus évidente de modéliser une politique consiste à créer un réseau neuronal qui prend les états en entrée et renvoie les actions correspondantes (ou plutôt les probabilités de toutes les actions). En un sens, cela ressemblerait à une tâche de classification classique, avec une différence majeure : nous ne savons pas à l’avance quelles actions effectuer à chaque étape.

L’idée consiste ici à estimer ces probabilités. Pour chaque étape, nous calculons un **retour actualisé**: la récompense de cette étape, à laquelle s’ajoutent les récompenses futures pondérées par des puissances successives de &gamma; (par exemple, 0,99). Ainsi, les récompenses plus lointaines ont moins de poids du point de vue de cette étape. La mise à jour de la politique augmente la probabilité des actions associées à des retours plus élevés.

> Pour en savoir plus sur l’algorithme des gradients de politique et le voir en action, consultez le [notebook d’exemple](CartPole-RL-TF.ipynb).

## Algorithme acteur-critique

Une version améliorée de l’approche des gradients de politique s’appelle **acteur-critique**. L’idée principale est d’entraîner le réseau neuronal à renvoyer deux éléments :

* La politique, qui détermine l’action à effectuer. Cette partie s’appelle l’ **acteur**
* L’estimation de la récompense totale à laquelle nous pouvons nous attendre dans cet état : cette partie s’appelle le **critique**.

Contrairement aux rôles antagonistes dans un [GAN](../../4-ComputerVision/10-GANs/README.md), l’acteur et le critique coopèrent : le critique estime le retour attendu et contribue à entraîner l’acteur. Ils peuvent partager certaines couches du réseau.

Comme nous connaissons à la fois les récompenses cumulées réelles et les résultats renvoyés par le critique pendant l’expérience, il est relativement facile de construire une fonction de perte qui minimise leur différence. Cela nous donne la **perte du critique**. Nous pouvons calculer la **perte de l’acteur** en utilisant la même approche que pour l’algorithme des gradients de politique.

Après avoir exécuté l’un de ces algorithmes, nous pouvons nous attendre à ce que notre CartPole se comporte ainsi :

![un CartPole en équilibre](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## AR fondé sur la valeur : réseaux Q profonds (DQN)

Les méthodes fondées sur les gradients de politique, y compris acteur-critique, apprennent directement la **politique** . Une autre famille d’algorithmes d’AR apprend à quel point chaque action est **avantageuse** , puis déduit la politique à partir de ces valeurs.

L’élément central est la **fonction Q** (Q signifie *qualité*). *Q*(*s*, *a*) est la récompense actualisée totale que nous prévoyons d’accumuler si nous effectuons l’action *a* dans l’état *s*, et que nous continuons ensuite à jouer aussi bien que possible. Si nous connaissions *Q*, la politique serait triviale : dans chaque état, il suffirait de choisir l’action ayant la valeur la plus élevée :

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Dans la section Acteur-critique, le *critique* estimait la valeur d’un **état** *V*(*s*). La fonction Q est similaire, mais elle estime la valeur d’une **paire état-action**, , ce qui nous permet de choisir entre les actions sans acteur distinct.

### L’équation de Bellman

La fonction Q possède une belle propriété récursive. La valeur de l’action *a* dans l’état *s* est la récompense *r* que nous obtenons immédiatement, à laquelle s’ajoute la valeur actualisée de la meilleure action dans l’état suivant *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Ici, &gamma; est le même facteur d’actualisation que celui utilisé pour les gradients de politique. Le **Q-learning** classique stocke *Q* dans une table (une ligne par état, une colonne par action) et rapproche progressivement chaque entrée du membre de droite de cette équation. Le taux d’apprentissage &alpha; détermine l’ampleur de chaque mise à jour :

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Une table ne fonctionne que lorsqu’il y a peu d’états. Dans CartPole, l’état se compose de 4 nombres continus, donc il existe une infinité d’états. L’idée du **réseau Q profond (DQN)** consiste à remplacer la table par un réseau neuronal qui prend un état et renvoie une valeur Q par action (pour CartPole, deux nombres : « pousser à gauche » et « pousser à droite »). Nous l’entraînons comme un modèle de régression, dont la cible provient de l’équation de Bellman :

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Le notebook utilise la **perte de Huber** (`smooth_l1_loss` avec son seuil par défaut de 1): elle est quadratique pour les petites erreurs et linéaire pour les grandes, de sorte que les erreurs occasionnelles importantes ont moins d’influence qu’avec l’erreur quadratique. Seul `terminated` interrompt les récompenses futures. Une troncature due à une limite de temps met fin à la boucle de l’épisode, mais permet tout de même le bootstrap à partir de l’observation finale.

### Astuces pour faire fonctionner DQN

Entraîner un réseau sur ses propres prédictions est instable, car la cible change sans cesse pendant l’apprentissage et parce que les étapes consécutives d’un même épisode sont fortement corrélées (contrairement aux exemples mélangés d’un jeu de données classique). L’algorithme DQN, rendu célèbre par les [résultats de DeepMind sur les jeux Atari](https://www.nature.com/articles/nature14236), utilise trois éléments pour remédier à cela :

* **Tampon de rejeu**. Nous stockons chaque transition (*s*, *a*, *r*, *s'*, *terminé*) dans une grande mémoire et nous entraînons le modèle sur de petits lots aléatoires tirés de celle-ci. Cela réduit la corrélation entre les exemples d’un lot et nous permet de réutiliser chaque expérience à plusieurs reprises.
* **Réseau cible**. Nous conservons une seconde copie du réseau, utilisée uniquement pour calculer les cibles, et nous la mettons à jour lentement (en copiant les poids de temps en temps ou en les ajustant légèrement à chaque étape). La cible reste fixe pendant un certain temps, ce qui stabilise considérablement le problème de régression.
* **&epsilon;Exploration epsilon-gloutonne**. Avec une probabilité &epsilon; , nous effectuons une action aléatoire ; sinon, nous effectuons l’action ayant la valeur Q la plus élevée. Nous commençons avec &epsilon; une valeur proche de 1 (principalement de l’ **exploration**) et la diminuons progressivement pour favoriser de plus en plus l’ (exploitation **,**)ce qui correspond exactement à l’équilibre évoqué au début de cette leçon.

### Méthodes fondées sur la valeur ou sur la politique

| | **Fondées sur la valeur** (Q-learning, DQN) | **Fondées sur la politique** (Gradients de politique, acteur-critique) |
|---|---|---|
| Ce que le réseau apprend | La valeur Q de chaque action | La probabilité de chaque action (et, pour acteur-critique, la valeur de l’état) |
| Comment choisir une action | La valeur Q la plus élevée (la politique est *implicite*) | Échantillonner à partir du réseau de politique (la politique est *explicite*) |
| Espace d’actions | Actions discrètes uniquement (il faut calculer le maximum sur les actions) | Actions discrètes ou continues |
| Exploration | &epsilon;Epsilon-gloutonne, ajoutée manuellement | Provient du caractère aléatoire de la politique elle-même |
| Réutilisation des données | Élevée : les anciennes expériences restent utiles (tampon de rejeu) | Faible : généralement, chaque expérience ne sert qu’à une mise à jour |
| Faiblesse typique | Peut être instable et sensible aux hyperparamètres | Variance élevée, de nombreux épisodes sont nécessaires |

**Laquelle choisir?** DQN convient à un petit ensemble d’actions discrètes, comme pousser le chariot CartPole vers la gauche ou la droite. Pour les actions continues, comme le couple d’une articulation robotique, envisagez une méthode fondée sur les gradients de politique ou acteur-critique conçue pour les actions continues. Le tableau décrit ces implémentations introductives, et non toutes les variantes de chaque méthode.

## ✍️ Exercices : gradients de politique, acteur-critique et DQN

Poursuivez votre apprentissage dans les notebooks suivants :

* [AR avec TensorFlow](CartPole-RL-TF.ipynb)
* [AR avec PyTorch](CartPole-RL-PyTorch.ipynb)
* [Réseau Q profond (DQN) avec PyTorch](CartPole-DQN-PyTorch.ipynb)

### Compte rendu d’exécution de DQN

**EXÉCUTION COMPLÈTE, 12 décembre 2026:** Les 11 cellules de code se sont exécutées dans un conteneur Docker Linux vierge, sans accès au réseau, avec Python 3.12.16, PyTorch 2.15.0+cu132 (CPU uniquement), Gymnasium 1.4.0, NumPy 1.26.4 et Matplotlib 3.9.4. Le conteneur était limité à deux processeurs ; PyTorch utilisait un seul thread CPU. L’entraînement avec la graine 0 a exécuté les 400 épisodes et les 46 301 étapes de l’environnement. L’entraînement a duré 83,2 secondes ; le notebook complet a pris 89,688 secondes.

La meilleure moyenne d’entraînement sur 20 épisodes du point de contrôle sélectionné était de 282,4. Sur 10 épisodes d’évaluation distincts (graines 10000-10009), la politique gloutonne a obtenu une récompense moyenne de 277,6, un écart-type de 60,3 et une plage de 188 à 420. La référence aléatoire sur 50 épisodes (graines 10000-10049) a obtenu une moyenne de 20,2, un écart-type de 8,0 et une plage de 9 à 50. Le notebook contient les résultats réels et le graphique d’entraînement. Cette exécution a fait mieux que les actions aléatoires, mais n’a **pas** résolu CartPole à sa limite de 500 étapes.

**NON EXÉCUTÉ:** L’exécution sur GPU, le rendu interactif, les autres systèmes d’exploitation et les expériences facultatives du défi. Ces résultats décrivent une seule graine d’entraînement ; ils ne garantissent ni la fiabilité sur plusieurs graines ni les mêmes résultats sur un autre ordinateur.

## Autres tâches de RL

L’apprentissage par renforcement est aujourd’hui un domaine de recherche en pleine expansion. Voici quelques exemples intéressants d’apprentissage par renforcement :

* Apprendre à un ordinateur à jouer à des **jeux Atari**. Un agent peut utiliser des images de l’écran comme observations, et un CNN pour en extraire des caractéristiques ; l’environnement fournit la récompense. Les environnements Atari nécessitent le package distinct ; consultez le `ale-py` package ; consultez le [guide d’installation d’Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Apprendre à un ordinateur à jouer à des jeux de plateau, comme les échecs et le go. En 2017, **AlphaZero** a appris les échecs, le shogi et le go à partir de zéro en jouant contre lui-même et en s’améliorant à chaque étape.
* Dans l’industrie, le RL sert à créer des systèmes de contrôle à partir de simulations. Project Bonsai de Microsoft a été conçu à cette fin, mais n’est plus disponible (sa page produit a été supprimée).

## Conclusion

Nous avons présenté trois façons d’entraîner des agents à partir de récompenses : les gradients de politique, l’apprentissage acteur-critique et les réseaux Q profonds. Les résultats dépendent de l’environnement, de l’algorithme et des choix aléatoires ; une session d’entraînement ne réussit donc pas toujours. C’est normal en apprentissage par renforcement, et recommencer avec un entraînement plus long ou d’autres paramètres fait partie du travail.

Pour évaluer un agent équitablement :

* Notez les versions des bibliothèques, les hyperparamètres, l’environnement et les graines aléatoires utilisés.
* Testez la politique entraînée dans des épisodes distincts, avec des graines qui n’ont pas servi à l’entraînement.
* Comparez-la à un agent qui choisit des actions au hasard.
* Indiquez la moyenne et la dispersion des rendements sur de nombreux épisodes et plusieurs sessions d’entraînement, et pas seulement votre meilleur score.

Les graines facilitent la répétition d’une session, mais les résultats peuvent tout de même varier selon le matériel ou les logiciels utilisés.

Ce n’est que le début de votre parcours dans le RL. Le défi et le devoir ci-dessous vous permettent de vous exercer, et un cours distinct est le meilleur moyen d’approfondir le sujet.

## 🚀 Défi

Explorez les applications présentées dans la section « Autres tâches de RL » et essayez d’en implémenter une!

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Révision et étude autonome

Pour en savoir plus sur l’apprentissage par renforcement classique, consultez notre [programme de machine learning pour débutants](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Regardez [cette excellente vidéo](https://www.youtube.com/watch?v=qv6UVOQ0F44) qui explique comment un ordinateur peut apprendre à jouer à Super Mario.

## Devoir : [Entraîner un Mountain Car](lab/README.md)

Dans ce devoir, votre objectif est d’entraîner un agent dans un autre environnement Gymnasium : [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->