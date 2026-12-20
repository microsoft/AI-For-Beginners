# Systèmes multi-agents

L’une des façons possibles d’obtenir de l’intelligence est ce que l’on appelle l’approche **émergente** (ou **synergétique**) , qui repose sur le fait que le comportement combiné de nombreux agents relativement simples peut produire un comportement global plus complexe (ou intelligent) du système dans son ensemble. En théorie, cette approche s’appuie sur les principes de l’ [intelligence collective](https://en.wikipedia.org/wiki/Collective_intelligence), [émergentisme](https://en.wikipedia.org/wiki/Emergentism) et de la [cybernétique évolutive](https://en.wikipedia.org/wiki/Global_brain), selon lesquels les systèmes de niveau supérieur acquièrent une valeur ajoutée lorsqu’ils sont correctement assemblés à partir de systèmes de niveau inférieur (appelé *principe de transition métasystémique*).

## [Quiz préparatoire](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Le domaine des **systèmes multi-agents** a émergé en IA dans les années 1990 en réaction à l’essor d’Internet et des systèmes distribués. L’un des manuels classiques d’IA, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), aborde l’IA classique du point de vue des systèmes multi-agents.

La notion centrale de l’approche multi-agents est celle d’ **agent** — une entité qui vit dans un **environnement**, qu’elle peut percevoir et sur lequel elle peut agir. Cette définition est très large, et il existe de nombreux types et classifications d’agents :

* Selon leur capacité à raisonner :
   - **Réactifs** les agents ont généralement un comportement simple de type requête-réponse
   - **Délibératifs** les agents utilisent une forme de raisonnement logique et disposent de capacités de/planification
* Selon l’endroit où l’agent exécute son code :
   - **Statiques** les agents fonctionnent sur un nœud réseau dédié
   - **Mobiles** les agents peuvent déplacer leur code d’un nœud réseau à l’autre
* Selon leur comportement :
   - **Les agents passifs** n’ont pas d’objectifs précis. Ils peuvent réagir à des stimuli externes, mais n’initient aucune action eux-mêmes. 
   - **Les agents actifs** ont des objectifs qu’ils cherchent à atteindre
   - **Les agents cognitifs** font appel à des capacités complexes de planification et de raisonnement

Les systèmes multi-agents sont aujourd’hui utilisés dans de nombreuses applications :

* Dans les jeux, de nombreux personnages non-joueurs utilisent une forme d’IA et peuvent être considérés comme des agents intelligents
* En production vidéo, le rendu de scènes 3D complexes comportant des foules est généralement réalisé au moyen de simulations multi-agents
* En modélisation des systèmes, l’approche multi-agents sert à simuler le comportement d’un modèle complexe. Par exemple, elle a été utilisée avec succès pour prévoir la propagation de la COVID-19 dans le monde. Une approche similaire permet de modéliser la circulation en ville et d’observer sa réaction aux changements du code de la route.
* Dans les systèmes d’automatisation complexes, chaque appareil peut agir comme un agent indépendant, ce qui rend le système entier moins monolithique et plus robuste.

Nous n’allons pas consacrer beaucoup de temps à étudier en profondeur les systèmes multi-agents, mais examinons un exemple de **modélisation multi-agents**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) est un environnement de modélisation multi-agents fondé sur une version modifiée du langage [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Ce langage a été conçu pour enseigner les concepts de programmation aux enfants et permet de contrôler un agent appelé **tortue**, , qui peut se déplacer en laissant une trace derrière lui. Cela permet de créer des figures géométriques complexes, une façon très visuelle de comprendre le comportement d’un agent.

Dans NetLogo, nous pouvons créer de nombreuses tortues à l’aide de la `create-turtles` commande. Nous pouvons ensuite demander à toutes les tortues d’effectuer certaines actions (dans l’exemple ci-dessous, chaque tortue avance de 10 pas):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Bien sûr, il n’est pas intéressant que toutes les tortues fassent la même chose ; nous pouvons donc regrouper `ask` les tortues, par exemple celles qui se trouvent à proximité d’un point donné. Nous pouvons aussi créer des tortues de différentes *races* à l’aide de la `breed [cats cat]` commande. Ici, `cat` est le nom d’une race ; il faut préciser les formes singulière et plurielle, car différentes commandes utilisent des formes différentes pour plus de clarté.

> ✅ Nous n’allons pas apprendre le langage NetLogo lui-même : vous pouvez consulter l’excellent [dictionnaire interactif de NetLogo pour débutants](https://ccl.northwestern.edu/netlogo/bind/) si vous souhaitez en savoir plus.

Vous pouvez [télécharger](https://ccl.northwestern.edu/netlogo/download.shtml) et installer NetLogo pour l’essayer.

### Bibliothèque de modèles

L’un des grands avantages de NetLogo est qu’il comprend une bibliothèque de modèles fonctionnels que vous pouvez essayer. Allez dans **Fichier &rightarrow; Bibliothèque de modèles**, pour choisir parmi de nombreuses catégories de modèles.

<img alt="NetLogo Models Library" src="../../../../../translated_images/fr/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Capture d’écran de la bibliothèque de modèles par Dmitry Soshnikov

Vous pouvez ouvrir l’un des modèles, par exemple **Biologie &rightarrow; Vol en formation**.

### Principes fondamentaux

Après avoir ouvert le modèle, vous accédez à l’écran principal de NetLogo. Voici un exemple de modèle décrivant une population de loups et de moutons, avec des ressources limitées : l’ (herbe).

![Écran principal de NetLogo](../../../../../translated_images/fr/NetLogo-Main.32653711ec1a01b3.webp)

> Capture d’écran par Dmitry Soshnikov

Sur cet écran, vous pouvez voir :

* La section **Interface** qui contient :
  - Le champ principal où vivent tous les agents
  - Différents contrôles : boutons, curseurs, etc.
  - Des graphiques permettant d’afficher les paramètres de la simulation
* L’onglet **Code** qui contient l’éditeur dans lequel vous pouvez écrire un programme NetLogo

Dans la plupart des cas, l’interface comportera un bouton **Initialiser** , qui initialise l’état de la simulation, et un bouton **Démarrer** qui lance l’exécution. Ces boutons sont gérés par les gestionnaires correspondants dans le code, qui ressemblent à ceci :

```netlogo
to go
...
end
```

Le monde de NetLogo est constitué des objets suivants :

* **Agents** (tortues) qui peuvent se déplacer sur le terrain et faire quelque chose. On commande les agents à l’aide de la `ask turtles [...]` syntaxe ; le code entre parenthèses est exécuté par tous les agents en *mode tortue*.
* **Patchs** ce sont des zones carrées du terrain sur lesquelles vivent les agents. Vous pouvez faire référence à tous les agents présents sur un même patch, ou modifier la couleur des patchs ainsi que certaines de leurs autres propriétés. Vous pouvez également leur demander `ask patches` d’effectuer une action.
* **Observateur** il s’agit d’un agent unique qui contrôle le monde. Tous les gestionnaires de boutons sont exécutés en *mode observateur*.

> **Remarque:** Dans NetLogo, `ask` envoie les commandes à chaque agent d’un groupe (comme toutes les tortues) l’une après l’autre, dans un ordre aléatoire, et non toutes simultanément. L’ordre peut influer sur les résultats ((voir le [guide de programmation NetLogo](https://docs.netlogo.org/programming.html#ask))). Malgré cela, écrire un peu de code pour chaque agent suffit à créer un comportement complexe dans l’ensemble de la simulation.

### Vol en formation

Pour illustrer le comportement multi-agents, examinons le **[vol en formation](https://en.wikipedia.org/wiki/Flocking_(behavior))**. . Il s’agit d’un motif complexe très semblable à la façon dont les nuées d’oiseaux volent. En les observant, on pourrait croire qu’elles suivent une sorte d’algorithme collectif ou qu’elles possèdent une forme d’ *intelligence collective*. . Pourtant, ce comportement complexe apparaît lorsque chaque agent individuel (ici, un *oiseau*) n’observe que quelques autres agents situés à proximité et suit trois règles simples :

* **Alignement** — il s’oriente dans la direction moyenne des agents voisins
* **Cohésion** — il tente de se diriger vers la position moyenne de ses voisins (*attraction à longue portée*)
* **Séparation** — lorsqu’il s’approche trop près d’autres oiseaux, il essaie de s’en éloigner (*répulsion à courte portée*)

Vous pouvez lancer l’exemple de vol en formation et observer le comportement. Vous pouvez également ajuster des paramètres tels que le *degré de séparation*, ou la *portée visuelle*, , qui définit la distance à laquelle chaque oiseau peut voir. Notez que si vous réduisez la portée visuelle à 0, tous les oiseaux deviennent aveugles et le vol en formation cesse. Si vous réduisez la séparation à 0, tous les oiseaux se rassemblent en ligne droite.

> ✅ Passez à l’onglet **Code** et cherchez où les trois règles du vol en formation — (alignement, cohésion et séparation —) sont implémentées dans le code. Remarquez que nous ne faisons référence qu’aux agents visibles.

### Autres modèles à découvrir

Voici quelques autres modèles intéressants que vous pouvez essayer :

* **Art &rightarrow; Feux d’artifice** montre comment un feu d’artifice peut être considéré comme un comportement collectif de jets individuels
* **Sciences sociales &rightarrow; Circulation de base** et **Sciences sociales &rightarrow; Circulation sur grille** présentent un modèle de circulation urbaine sur une grille 1D et 2D, avec ou sans feux de circulation. Chaque voiture de la simulation suit les règles suivantes :
   - Si l’espace devant elle est libre, elle accélère (jusqu’à une certaine vitesse maximale)
   - Si elle voit un obstacle devant elle, elle freine (et vous pouvez ajuster la distance à laquelle un conducteur peut voir)
* **Sciences sociales &rightarrow; Soirée** montre comment les gens se regroupent lors d’un cocktail. Vous pouvez trouver la combinaison de paramètres qui entraîne la plus forte augmentation du bonheur du groupe.

Comme le montrent ces exemples, les simulations multi-agents peuvent être très utiles pour comprendre le comportement d’un système complexe composé d’individus qui suivent une logique identique ou similaire. Elles peuvent aussi servir à contrôler des agents virtuels, tels que les [PNJ](https://en.wikipedia.org/wiki/NPC) dans les jeux vidéo, ou des agents dans des mondes animés en 3D.

## Agents délibératifs

Les agents décrits ci-dessus sont très simples : ils réagissent aux changements de l’environnement en appliquant une sorte d’algorithme. Ce sont donc des **agents réactifs**. . Cependant, les agents peuvent parfois raisonner et planifier leurs actions ; on les appelle alors des agents **délibératifs**.

Un exemple hypothétique serait un agent personnel à qui l’on demande de planifier un voyage. Il pourrait contacter d’autres agents qu’il est autorisé à utiliser, par exemple ceux des compagnies aériennes et des hôtels, afin de trouver des vols disponibles et des tarifs hôteliers, puis tenter de négocier un bon prix. Avant de réserver ou de payer quoi que ce soit, il devrait présenter le plan à son propriétaire et attendre son approbation explicite. Son accès et ses actions devraient se limiter à ce qui est nécessaire pour accomplir la tâche.

Pour cela, les agents doivent **communiquer**. . Pour communiquer efficacement, ils ont besoin :

* de certains **langages standard pour échanger des connaissances**, tels que [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) et [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Ces langages sont conçus selon la [théorie des actes de langage](https://en.wikipedia.org/wiki/Speech_act).
* Ces langages devraient aussi inclure des **protocoles de négociation**, fondés sur différents **types d’enchères**.
* d’une **ontologie commune** afin qu’ils puissent se référer aux mêmes concepts en connaissant leur sémantique
* d’un moyen de **découvrir** ce que différents agents peuvent faire, là encore à partir d’une forme d’ontologie

Les agents délibératifs sont bien plus complexes que les agents réactifs, car ils ne se contentent pas de réagir aux changements de l’environnement : ils doivent aussi pouvoir *initier* des actions. L’une des architectures proposées pour les agents délibératifs est l’architecture dite Belief-Desire-Intention (BDI) (croyances-désirs-intentions) :

* **Croyances** elles constituent un ensemble de connaissances sur l’environnement de l’agent. Elles peuvent être structurées sous forme de base de connaissances ou d’ensemble de règles que l’agent peut appliquer à une situation donnée dans l’environnement.
* **Désirs** ils définissent ce que l’agent souhaite faire, c’est-à-dire ses objectifs. Par exemple, l’objectif de l’agent assistant personnel ci-dessus est de planifier un voyage approuvé par son propriétaire, tandis que celui d’un agent hôtelier est de maximiser les profits.
* **Intentions** elles correspondent aux actions précises que l’agent prévoit d’effectuer pour atteindre ses objectifs. Ces actions modifient généralement l’environnement et entraînent une communication avec d’autres agents.

Il existe des plateformes permettant de créer des systèmes multi-agents, comme [JADE](https://jade.tilab.com/). [Cet article](https://arxiv.org/pdf/2007.08961) présente un aperçu des plateformes multi-agents, ainsi qu’un bref historique des systèmes multi-agents et de leurs différents cas d’utilisation.

## Conclusion

Les systèmes multi-agents peuvent prendre des formes très diverses et être utilisés dans de nombreuses applications. 
Ils s’intéressent généralement au comportement simple de chaque agent et obtiennent un comportement global plus complexe grâce à un **effet synergétique**.

## 🚀 Défi

Mettez cette leçon en pratique et essayez de concevoir un système multi-agents capable de résoudre un problème. Que devrait faire, par exemple, un système multi-agents pour optimiser l’itinéraire d’un autobus scolaire ? Comment pourrait-il fonctionner dans une boulangerie ?

## [Quiz de fin de cours](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Révision et étude autonome

Étudiez l’utilisation de ce type de système dans l’industrie. Choisissez un domaine, comme la fabrication ou l’industrie du jeu vidéo, et découvrez comment les systèmes multi-agents peuvent résoudre des problèmes spécifiques.

## [Devoir NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->