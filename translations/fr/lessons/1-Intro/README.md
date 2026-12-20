# Introduction à l’IA

![Résumé de l’introduction à l’IA sous forme de dessin](../../../../translated_images/fr/ai-intro.bf28d1ac4235881c.webp)

> Sketchnote de [Tomomi Imura](https://twitter.com/girlie_mac)

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Intelligence artificielle** (IA en abrégé) est une discipline scientifique passionnante qui étudie comment faire en sorte que les ordinateurs manifestent un comportement intelligent, par exemple en accomplissant les tâches que les êtres humains savent bien faire.

À l’origine, les ordinateurs ont été inventés par [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) pour effectuer des opérations sur des nombres selon une procédure bien définie — un algorithme. Les ordinateurs modernes, bien que beaucoup plus avancés que le modèle initial proposé au XIXe siècle, reposent toujours sur la même idée de calculs contrôlés. Il est donc possible de programmer un ordinateur pour accomplir une tâche si nous connaissons la séquence exacte des étapes nécessaires pour atteindre l’objectif.

![Photo d’une personne](../../../../translated_images/fr/dsh_age.d212a30d4e54fb5f.webp)

> Photo de [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Il est difficile d’exprimer l’estimation de l’âge d’une personne à partir d’une photo sous la forme d’un ensemble complet de règles explicites. Une estimation peut être erronée ou biaisée et ne doit donc pas être considérée comme l’âge vérifié d’une personne.

---

Il existe toutefois certaines tâches pour lesquelles il est difficile d’écrire des règles complètes. Prenons l’estimation de l’âge d’une personne à partir d’une photo. Au lieu d’écrire des règles à la main, un ordinateur peut apprendre à partir de nombreuses photos accompagnées de l’âge exact. Cette approche s’appelle l’ **apprentissage automatique**, et vous la découvrirez plus tard dans cette leçon. Ses estimations peuvent toutefois rester inexactes.

✅ Réfléchissez à certaines tâches que vous pourriez confier à un ordinateur et qui bénéficieraient de l’IA. Pensez aux domaines de la finance, de la médecine et des arts : comment l’IA leur profite-t-elle aujourd’hui ?

## IA faible ou IA forte

IA faible | IA forte
---------------------------------------|-------------------------------------
L’IA faible désigne les systèmes d’IA conçus et entraînés pour une tâche précise ou un ensemble restreint de tâches.|L’IA forte, ou intelligence artificielle générale (IAG), désigne les systèmes d’IA dotés d’une intelligence et d’une compréhension de niveau humain.
Ces systèmes d’IA peuvent accomplir les tâches pour lesquelles ils ont été conçus ou entraînés, souvent très bien, mais cela ne suffit pas à établir qu’ils possèdent une intelligence générale de niveau humain.|Les définitions varient, mais l’IAG désigne généralement la capacité à apprendre et à accomplir un large éventail de tâches intellectuelles. La conscience est une question distincte et débattue, et non une exigence faisant consensus.
Parmi les exemples d’IA faible figurent les assistants virtuels comme Siri ou Alexa, les algorithmes de recommandation utilisés par les services de diffusion en continu et les agents conversationnels conçus pour des tâches précises de service à la clientèle.|La création d’une IA forte est un objectif à long terme de la recherche en IA et nécessiterait la mise au point de systèmes capables de raisonner, d’apprendre, de comprendre et de s’adapter à un large éventail de tâches et de contextes.
L’IA faible est hautement spécialisée et ne possède pas de capacités cognitives de type humain ni de capacités générales de résolution de problèmes au-delà de son domaine restreint.|L’IA forte est actuellement un concept théorique, et aucun système d’IA n’a atteint ce niveau d’intelligence générale.

Pour en savoir plus, consultez **[Intelligence artificielle générale](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (IAG).
## La définition de l’intelligence et le test de Turing

L’un des problèmes liés à l’emploi du terme **[intelligence](https://en.wikipedia.org/wiki/Intelligence)** est qu’il n’existe pas de définition claire de ce terme. On peut soutenir que l’intelligence est liée à la **pensée abstraite**, ou à la **conscience de soi**, mais nous ne pouvons pas la définir correctement.

![Photo d’un chat](../../../../translated_images/fr/photo-cat.8c8e8fb760ffe457.webp)

> [Photo](https://unsplash.com/photos/75715CVEJhI) de [Amber Kipp](https://unsplash.com/@sadmax) sur Unsplash

Pour constater l’ambiguïté du terme *intelligence*, essayez de répondre à cette question : « Un chat est-il intelligent ? ». Les gens ont tendance à donner des réponses différentes, car il n’existe aucun test universellement accepté permettant de prouver que cette affirmation est vraie ou fausse. Et si vous pensez qu’un tel test existe, essayez de faire passer un test de QI à votre chat…

✅ Prenez un instant pour réfléchir à votre définition de l’intelligence. Un corbeau capable de résoudre un labyrinthe pour trouver de la nourriture est-il intelligent ? Un enfant est-il intelligent ?

---

Lorsqu’ils étudient l’IAG, les chercheurs réfléchissent à la manière d’évaluer les capacités d’un système. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) a proposé un jeu d’imitation, désormais communément appelé le **[test de Turing](https://en.wikipedia.org/wiki/Turing_test)**. Dans l’une de ses versions, un juge humain mène une conversation écrite et tente de distinguer un ordinateur d’une personne. Le résultat mesure les performances dans ce contexte ; à lui seul, il ne prouve ni l’intelligence générale ni la conscience.

> Un agent conversationnel appelé [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), développé à Saint-Pétersbourg, a failli réussir le test de Turing en 2014 en jouant habilement sur sa personnalité. Il annonçait d’emblée qu’il était un garçon ukrainien de 13 ans, ce qui pouvait expliquer son manque de connaissances et certaines incohérences dans ses réponses. Après un dialogue de cinq minutes, le robot a convaincu 30 % des juges qu’il était humain, un taux que Turing pensait qu’une machine pourrait atteindre d’ici 2000. Toutefois, cela ne signifie pas que nous avons créé un système intelligent ni qu’un système informatique a trompé l’interrogateur humain : le système n’a pas trompé les humains, ce sont plutôt les créateurs du robot qui l’ont fait.!

✅ Avez-vous déjà été trompé par un agent conversationnel au point de croire que vous parliez à un humain ? Comment vous en a-t-il convaincu ?

## Différentes approches de l’IA

Si nous voulons qu’un ordinateur se comporte comme un humain, nous devons modéliser d’une manière ou d’une autre notre façon de penser à l’intérieur de l’ordinateur. Nous devons donc essayer de comprendre ce qui rend un être humain intelligent.

> Pour pouvoir programmer l’intelligence dans une machine, nous devons comprendre le fonctionnement de nos propres processus de prise de décision. En faisant un peu d’introspection, vous constaterez que certains processus se déroulent inconsciemment — par exemple, nous savons distinguer un chat d’un chien sans y réfléchir — tandis que d’autres font appel au raisonnement.

Il existe deux approches possibles pour résoudre ce problème :

Approche descendante (Raisonnement symbolique) | Approche ascendante (Réseaux neuronaux)
---------------------------------------|-------------------------------------
Une approche descendante modélise la façon dont une personne raisonne pour résoudre un problème. Elle consiste à extraire des **connaissances** d’un être humain et à les représenter sous une forme lisible par un ordinateur. Nous devons également élaborer une façon de modéliser le **raisonnement** dans un ordinateur. | Une approche ascendante modélise la structure du cerveau humain, composé d’un très grand nombre d’unités simples appelées **neurones**. Chaque neurone agit comme une moyenne pondérée de ses entrées, et nous pouvons entraîner un réseau de neurones à résoudre des problèmes utiles en lui fournissant des **données d’entraînement**.

Il existe également d’autres approches possibles de l’intelligence :

* Une approche **émergente**, **synergétique** ou **multi-agents** repose sur le fait qu’un comportement intelligent complexe peut résulter de l’interaction d’un grand nombre d’agents simples. Selon la [cybernétique évolutionniste](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics), l’intelligence peut *émerger* d’un comportement plus simple et réactif, au cours d’une *transition métasystémique*.

* Une approche **évolutionniste**, ou un **algorithme génétique** est un processus d’optimisation fondé sur les principes de l’évolution.

Nous étudierons ces approches plus tard dans le cours, mais pour l’instant, nous nous concentrerons sur deux grandes orientations : l’approche descendante et l’approche ascendante.

### L’approche descendante

Dans une approche **descendante**, nous essayons de modéliser notre raisonnement. Comme nous pouvons suivre le fil de nos pensées lorsque nous raisonnons, nous pouvons tenter de formaliser ce processus et de le programmer dans l’ordinateur. C’est ce qu’on appelle le **raisonnement symbolique**.

Les gens ont tendance à avoir en tête des règles qui guident leurs processus de prise de décision. Par exemple, lorsqu’un médecin pose un diagnostic, il peut constater qu’une personne a de la fièvre et en déduire qu’il pourrait y avoir une inflammation dans le corps. En appliquant un grand ensemble de règles à un problème précis, un médecin peut parvenir au diagnostic final.

Cette approche repose largement sur la **représentation des connaissances** et le **raisonnement**. Il peut être difficile d’extraire les connaissances d’un expert, car les gens ne sont pas toujours capables d’expliquer toutes les étapes d’une décision. Pour des tâches comme l’estimation de l’âge à partir d’une photo, il peut être particulièrement difficile d’écrire un ensemble complet et fiable de règles.

### L’approche ascendante

Nous pouvons aussi essayer de modéliser les éléments les plus simples de notre cerveau : un neurone. Nous pouvons construire dans un ordinateur ce qu’on appelle un **réseau neuronal artificiel** puis tenter de lui apprendre à résoudre des problèmes en lui fournissant des exemples. Ce processus ressemble à la façon dont un nouveau-né découvre son environnement en faisant des observations.

✅ Faites quelques recherches sur la manière dont les bébés apprennent. Quels sont les éléments fondamentaux du cerveau d’un bébé ?

> | Et l’apprentissage automatique ?         |      |
> |--------------|-----------|
> | La partie de l’intelligence artificielle qui repose sur l’apprentissage informatique à partir de données pour résoudre un problème s’appelle l’ **apprentissage automatique**. Nous n’étudierons pas l’apprentissage automatique classique dans ce cours ; nous vous renvoyons à un programme distinct, [L’apprentissage automatique pour les débutants](http://aka.ms/ml-beginners) . |   ![L’apprentissage automatique pour les débutants](../../../../translated_images/fr/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Bref historique de l’IA

L’intelligence artificielle a commencé à se développer en tant que domaine au milieu du XXe siècle. Au départ, le raisonnement symbolique était une approche prédominante et a permis plusieurs avancées importantes, comme les systèmes experts — des programmes informatiques capables d’agir comme des experts dans certains domaines restreints. Cependant, il est rapidement devenu évident que cette approche ne pouvait pas être généralisée efficacement. Extraire les connaissances d’un expert, les représenter dans un ordinateur et maintenir à jour cette base de connaissances s’est révélé très complexe et trop coûteux pour être pratique dans bien des cas. Cela a conduit à ce qu’on appelle l’ [hiver de l’IA](https://en.wikipedia.org/wiki/AI_winter) dans les années 1970.

<img alt="Brief History of AI" src="../../../../translated_images/fr/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Image de [Dmitry Soshnikov](http://soshnikov.com)

Avec le temps, les ressources informatiques sont devenues moins coûteuses et davantage de données sont devenues disponibles. Les approches fondées sur les réseaux neuronaux ont alors commencé à afficher d’excellentes performances face aux humains dans de nombreux domaines, comme la vision par ordinateur et la compréhension de la parole. Au cours de la dernière décennie, le terme intelligence artificielle a surtout été employé comme synonyme de réseaux neuronaux, car la plupart des avancées de l’IA dont nous entendons parler reposent sur eux.

On peut observer l’évolution des approches, par exemple, dans la création de programmes informatiques capables de jouer aux échecs :

* Les premiers programmes d’échecs reposaient sur la recherche : le programme tentait explicitement d’estimer les coups possibles de l’adversaire pour un certain nombre de coups à venir, puis choisissait le meilleur coup en fonction de la position optimale qu’il était possible d’atteindre en quelques coups. Cela a conduit à la mise au point de l’algorithme de recherche appelé [élagage alpha-bêta](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) .
* Les stratégies de recherche fonctionnent bien en fin de partie, lorsque l’espace de recherche est limité par un petit nombre de coups possibles. Cependant, au début de la partie, cet espace est immense et l’algorithme peut être amélioré en apprenant à partir de parties déjà disputées entre joueurs humains. Des expériences ultérieures ont utilisé ce qu’on appelle le [raisonnement à partir de cas](https://en.wikipedia.org/wiki/Case-based_reasoning), où le programme recherchait dans la base de connaissances des situations très semblables à la position actuelle dans la partie.
* Les programmes modernes capables de battre des joueurs humains reposent sur les réseaux neuronaux et l’ [apprentissage par renforcement](https://en.wikipedia.org/wiki/Reinforcement_learning), où les programmes apprennent à jouer en jouant longuement contre eux-mêmes et en tirant les leçons de leurs propres erreurs — un peu comme les humains apprennent à jouer aux échecs. Cependant, un programme informatique peut jouer beaucoup plus de parties en bien moins de temps et apprendre ainsi beaucoup plus vite.

✅ Faites quelques recherches sur d’autres jeux auxquels l’IA a joué.

De même, nous pouvons voir comment l’approche de la création de « programmes parlants » (susceptibles de réussir le test de Turing) a évolué :

* Les premiers programmes de ce type, comme [Eliza](https://en.wikipedia.org/wiki/ELIZA), reposaient sur des règles grammaticales très simples et sur la reformulation de la phrase saisie en question.
* Les assistants vocaux, comme Siri ou Alexa, sont des systèmes hybrides. Ils utilisent des réseaux neuronaux pour convertir la parole en texte et reconnaître notre intention, puis font appel à un raisonnement ou à des algorithmes explicites pour exécuter les actions demandées. Les produits dans ce domaine évoluent rapidement : Microsoft a abandonné Cortana en 2023 et 2024, et Google a commencé à remplacer Google Assistant par Gemini sur les téléphones en septembre 2026.
* Les grands modèles de langage modernes peuvent générer des dialogues sur de nombreux sujets. Les applications peuvent les combiner à des outils ou à d’autres composants, mais leurs réponses éloquentes peuvent tout de même être erronées.

<img alt="the Turing test's evolution" src="../../../../translated_images/fr/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Image de Dmitry Soshnikov, [photo](https://unsplash.com/photos/r8LmVbUKgns) de [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Recherches récentes en IA

La forte croissance récente de la recherche sur les réseaux neuronaux a commencé vers 2010, lorsque de grands jeux de données publics sont devenus accessibles. Une vaste collection d’images appelée [ImageNet](https://en.wikipedia.org/wiki/ImageNet), qui contient environ 14 millions d’images annotées, a donné naissance au [défi de reconnaissance visuelle à grande échelle ImageNet](https://image-net.org/challenges/LSVRC/).

![Précision ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Image de [Dmitry Soshnikov](http://soshnikov.com)

En 2012, [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) a démontré l’efficacité des réseaux neuronaux [convolutifs](../4-ComputerVision/07-ConvNets/README.md) pour la classification sur ImageNet. Les CNN avaient déjà été utilisés pour la classification d’images avant 2012. En 2015, l’architecture ResNet a permis d’améliorer encore les résultats sur le benchmark de classification ImageNet ([article sur ResNet](https://doi.org/10.1109/CVPR.2016.90)).

Depuis, les réseaux neuronaux ont obtenu de très bons résultats dans de nombreuses tâches :

---

Année | Comparaisons de référence rapportées avec les humains
-----|--------
2015 | [Classification d’images](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Reconnaissance automatique de la parole](https://arxiv.org/abs/1610.05256)
2018 | [Traduction automatique](https://arxiv.org/abs/1803.05567) (du chinois vers l’anglais)
2020 | [Légendage d’images](https://arxiv.org/abs/2009.13682)

Ces comparaisons concernent des jeux de données, des méthodes d’évaluation et des tâches spécifiques ; elles ne signifient pas qu’un système égale les capacités humaines dans toutes les situations.

Les grands modèles de langage, comme BERT et GPT, sont entraînés sur de vastes corpus de textes et peuvent être adaptés à des tâches plus spécifiques. Leurs résultats doivent être évalués, en particulier lorsque des erreurs peuvent causer du tort. Nous en apprendrons davantage sur [le traitement automatique du langage naturel](../5-NLP/README.md) plus tard dans ce cours.

## 🚀 Défi

Parcourez Internet pour déterminer où, selon vous, l’IA est utilisée le plus efficacement. Est-ce dans une application de cartographie, un service de conversion de la parole en texte ou un jeu vidéo ? Faites des recherches sur la manière dont le système a été conçu.

## [Quiz de fin de cours](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Révision et étude autonome

Revoyez l’histoire de l’IA et de l’apprentissage automatique en lisant [cette leçon](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Choisissez un élément du sketchnote en haut de cette leçon ou de celle-ci et faites des recherches plus approfondies pour comprendre le contexte culturel qui a façonné son évolution.

**Devoir**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->