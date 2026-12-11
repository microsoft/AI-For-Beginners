# Astuces pour l’entraînement en deep learning

À mesure que les réseaux neuronaux s’approfondissent, leur entraînement devient de plus en plus difficile. Un problème majeur est ce que l’on appelle [la disparition des gradients](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) ou [l’explosion des gradients](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Cet article](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) présente clairement ces problèmes.

Pour rendre l’entraînement des réseaux profonds plus efficace, plusieurs techniques peuvent être utilisées.

## Maintenir les valeurs dans une plage raisonnable

Pour stabiliser les calculs numériques, nous voulons nous assurer que toutes les valeurs de notre réseau neuronal restent dans une plage raisonnable, généralement [-1..1] ou [0..1]. Il ne s’agit pas d’une exigence très stricte, mais les calculs en virgule flottante sont tels que des valeurs d’ordres de grandeur différents ne peuvent pas être manipulées ensemble avec précision. Par exemple, si nous additionnons 10<sup>-10</sup> et 10<sup>10</sup>, nous obtiendrons probablement 10<sup>10</sup>, car la valeur la plus petite serait « convertie » au même ordre de grandeur que la plus grande, et sa mantisse serait donc perdue.

La plupart des fonctions d’activation présentent des non-linéarités autour de [-1..1], il est donc logique de ramener toutes les données d’entrée dans l’intervalle [-1..1] ou [0..1] .

## Initialisation des poids

Idéalement, nous voulons que les valeurs restent dans la même plage après leur passage dans les couches du réseau. Il est donc important d’initialiser les poids de manière à préserver la distribution des valeurs.

La distribution normale **N(0,1)** n’est pas une bonne idée, car si nous avons *n* entrées, l’écart-type de la sortie serait de *&radic;n*, et les valeurs risqueraient de sortir de l’intervalle [0..1] .

Les initialisations suivantes sont souvent utilisées :

 * Distribution uniforme — `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garantit que, pour des entrées de moyenne nulle et d’écart-type égal à 1, la même moyenne/et le même écart-type seraient conservés
 * **N(0,&radic;2/(n_in+n_out))** — la fameuse **initialisation de Xavier** (`glorot`), qui aide à maintenir les signaux dans la plage voulue lors de la propagation avant comme de la rétropropagation

## Normalisation par lots

Même avec une initialisation correcte des poids, ceux-ci peuvent devenir arbitrairement grands ou petits pendant l’entraînement et entraîner les signaux hors de la plage appropriée. Nous pouvons ramener les signaux dans la plage voulue en utilisant l’une des techniques de **normalisation** . Il en existe plusieurs ((normalisation des poids, normalisation des couches)), mais la plus utilisée est la normalisation par lots.

L’idée de la **normalisation par lots** consiste à prendre en compte toutes les valeurs du mini-lot et à les normaliser (c’est-à-dire à soustraire la moyenne et à diviser par l’écart-type) calculés à partir de ces valeurs. Elle est mise en œuvre sous la forme d’une couche du réseau qui effectue cette normalisation après l’application des poids, mais avant la fonction d’activation. On obtient ainsi généralement une meilleure précision finale et un entraînement plus rapide.

Voici l’ [article original](https://arxiv.org/pdf/1502.03167.pdf) sur la normalisation par lots, l’ [explication sur Wikipédia](https://en.wikipedia.org/wiki/Batch_normalization), ainsi qu’ [un bon article de blog d’introduction](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (et sa version [en russe](https://habrahabr.ru/post/309302/)).

## Dropout

**Le dropout** est une technique intéressante qui désactive aléatoirement un certain pourcentage de neurones pendant l’entraînement. Elle est également mise en œuvre sous la forme d’une couche comportant un paramètre (indiquant le pourcentage de neurones à désactiver, généralement de 10 à 50 %), et qui met à zéro des éléments aléatoires du vecteur d’entrée pendant l’entraînement, avant de le transmettre à la couche suivante.

Même si cela peut sembler étrange, vous pouvez observer l’effet du dropout sur l’entraînement d’un classificateur de chiffres MNIST dans le [`Dropout.ipynb`](Dropout.ipynb) bloc-notes. Il accélère l’entraînement et permet d’obtenir une meilleure précision en moins d’époques d’entraînement.

Cet effet peut s’expliquer de plusieurs façons :

 * On peut le considérer comme un facteur de perturbation aléatoire du modèle, qui aide l’optimisation à sortir d’un minimum local.
 * On peut aussi le considérer comme une *moyenne implicite de modèles*, puisque, pendant le dropout, nous entraînons un modèle légèrement différent.

> *Certains disent qu’une personne ivre qui essaie d’apprendre quelque chose s’en souviendra mieux le lendemain matin qu’une personne sobre, car un cerveau dont certains neurones fonctionnent mal s’adapte mieux pour saisir le sens. Nous n’avons jamais vérifié par nous-mêmes si c’était vrai ou non.*

## Prévenir le surapprentissage

L’un des aspects très importants du deep learning consiste à savoir éviter le [surapprentissage](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Même s’il peut être tentant d’utiliser un modèle de réseau neuronal très puissant, nous devons toujours équilibrer le nombre de paramètres du modèle avec le nombre d’exemples d’entraînement.

> Assurez-vous de bien comprendre le concept de [surapprentissage](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) que nous avons présenté précédemment!

Il existe plusieurs façons de prévenir le surapprentissage :

 * Arrêt anticipé — surveiller continuellement l’erreur sur l’ensemble de validation et interrompre l’entraînement lorsque cette erreur commence à augmenter.
 * Décroissance explicite des poids / Régularisation — ajouter une pénalité supplémentaire à la fonction de perte lorsque les valeurs absolues des poids sont élevées, afin d’éviter que le modèle ne produise des résultats très instables
 * Moyenne de modèles — entraîner plusieurs modèles, puis faire la moyenne de leurs résultats. Cela aide à réduire la variance.
 * Dropout (Moyenne implicite de modèles)

## Optimiseurs / Algorithmes d’entraînement

Un autre aspect important de l’entraînement est de choisir un bon algorithme. Bien que la **descente de gradient** classique soit un choix raisonnable, elle peut parfois être trop lente ou entraîner d’autres problèmes.

En deep learning, nous utilisons la **descente de gradient stochastique** (SGD), c’est-à-dire une descente de gradient appliquée à des mini-lots sélectionnés aléatoirement dans l’ensemble d’entraînement. Les poids sont ajustés à l’aide de la formule suivante :

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Avec la **SGD avec momentum**, , nous conservons une partie du gradient des étapes précédentes. C’est comme lorsque nous nous déplaçons avec de l’inertie et recevons un coup dans une autre direction : notre trajectoire ne change pas immédiatement, mais conserve une partie du mouvement initial. Nous introduisons ici un autre vecteur v pour représenter la *vitesse*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Ici, le paramètre &gamma; indique dans quelle mesure nous tenons compte de l’inertie : &gamma;=0 correspond à la SGD classique ; &gamma;=1 correspond à une équation du mouvement pure.

### Adam, Adagrad, etc.

Puisque, dans chaque couche, nous multiplions les signaux par une matrice W<sub>i</sub>, selon ||W<sub>i</sub>||, le gradient peut soit diminuer et se rapprocher de 0, soit augmenter indéfiniment. C’est là l’essence du problème de l’explosion et de la disparition des gradients./du gradient.

L’une des solutions à ce problème consiste à n’utiliser que la direction du gradient dans l’équation et à ignorer sa valeur absolue, c’est-à-dire

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), où ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Cet algorithme s’appelle **Adagrad**. Parmi les autres algorithmes utilisant la même idée, on trouve : **RMSProp**, **Adam**

> **Adam** est considéré comme un algorithme très efficace pour de nombreuses applications. Si vous ne savez pas lequel choisir, utilisez Adam.

### Écrêtage du gradient

L’écrêtage du gradient prolonge l’idée présentée ci-dessus. Lorsque la ||&nabla;&lagran;|| &le; &theta;nous conservons le gradient d’origine pour l’optimisation des poids, et lorsque ||&nabla;&lagran;|| > &theta; — nous divisons le gradient par sa norme. Ici, &theta; est un paramètre ; dans la plupart des cas, nous pouvons prendre &theta;=1 ou &theta;=10.

### Décroissance du taux d’apprentissage

La réussite de l’entraînement dépend souvent du taux d’apprentissage &eta;. Il est logique de supposer que des valeurs plus élevées de &eta; permettent un entraînement plus rapide, ce que nous souhaitons généralement au début de l’entraînement, tandis qu’une valeur plus faible de &eta; nous permet d’affiner le réseau. Ainsi, dans la plupart des cas, nous voulons diminuer &eta; au cours de l’entraînement.

Cela peut se faire en multipliant &eta; par un nombre (par exemple 0,98) après chaque époque d’entraînement, ou en utilisant un **calendrier de taux d’apprentissage**.

## Différentes architectures de réseaux

Choisir l’architecture de réseau adaptée à votre problème peut être délicat. En général, nous choisirions une architecture dont l’efficacité a été démontrée pour notre tâche spécifique (ou une tâche similaire). Voici un [bon aperçu](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) des architectures de réseaux neuronaux pour la vision par ordinateur.

> Il est important de choisir une architecture suffisamment puissante pour le nombre d’exemples d’entraînement dont nous disposons. Choisir un modèle trop puissant peut entraîner du [surapprentissage](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Une autre bonne approche consiste à utiliser une architecture qui s’adapte automatiquement à la complexité requise. Dans une certaine mesure, les architectures **ResNet** et **Inception** s’adaptent automatiquement. [Pour en savoir plus sur les architectures de vision par ordinateur](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->