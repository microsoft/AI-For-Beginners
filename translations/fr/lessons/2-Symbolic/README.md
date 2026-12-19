# Représentation des connaissances et systèmes experts

![Résumé du contenu sur l’IA symbolique](../../../../translated_images/fr/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote de [Tomomi Imura](https://twitter.com/girlie_mac)

La quête de l’intelligence artificielle repose sur la recherche de connaissances, afin de comprendre le monde comme le font les humains. Mais comment s’y prendre ?

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Aux débuts de l’IA, l’approche descendante pour créer des systèmes intelligents (abordée dans la leçon précédente) était populaire. L’idée consistait à extraire les connaissances des personnes pour les convertir dans un format lisible par machine, puis à les utiliser pour résoudre automatiquement des problèmes. Cette approche reposait sur deux grandes idées :

* Représentation des connaissances
* Raisonnement

## Représentation des connaissances

L’un des concepts importants de l’IA symbolique est celui de **connaissance**. Il est important de distinguer les connaissances de l’ *information* ou des *données*. Par exemple, on peut dire que les livres contiennent des connaissances, car on peut les étudier et devenir expert. Cependant, ce que contiennent les livres s’appelle en réalité des *données*, et, en lisant des livres et en intégrant ces données à notre modèle du monde, nous les transformons en connaissances.

> ✅ **La connaissance** est quelque chose qui se trouve dans notre esprit et représente notre compréhension du monde. Elle est acquise grâce à un processus actif d’ **apprentissage** qui intègre les éléments d’information que nous recevons à notre modèle actif du monde.

Le plus souvent, nous ne définissons pas les connaissances de manière stricte, mais nous les mettons en relation avec d’autres concepts connexes à l’aide de la [pyramide DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Elle comprend les concepts suivants :

* **Les données** sont représentées sur des supports physiques, par exemple sous forme de texte écrit ou de mots prononcés. Les données existent indépendamment des êtres humains et peuvent être transmises d’une personne à une autre.
* **L’information** est la façon dont nous interprétons les données dans notre esprit. Par exemple, lorsque nous entendons le mot *ordinateur*, nous en avons une certaine compréhension.
* **La connaissance** est l’information intégrée à notre modèle du monde. Par exemple, une fois que nous avons appris ce qu’est un ordinateur, nous commençons à nous faire une idée de son fonctionnement, de son coût et de ses utilisations possibles. Ce réseau de concepts interdépendants constitue nos connaissances.
* **La sagesse** est un niveau supplémentaire de notre compréhension du monde, qui représente la *métaconnaissance*, c’est-à-dire, par exemple, une certaine notion de la manière et du moment où les connaissances doivent être utilisées.

<img src="../../../../translated_images/fr/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Image [tirée de Wikipédia](https://commons.wikimedia.org/w/index.php?curid=37705247), par Longlivetheux — œuvre personnelle, CC BY-SA 4.0*

Ainsi, le problème de la **représentation des connaissances** consiste à trouver un moyen efficace de représenter les connaissances dans un ordinateur sous forme de données, afin qu’elles puissent être utilisées automatiquement. On peut voir cela comme un spectre :

![Spectre de la représentation des connaissances](../../../../translated_images/fr/knowledge-spectrum.b60df631852c0217.webp)

> Image de [Dmitry Soshnikov](http://soshnikov.com)

* À gauche, on trouve des formes très simples de représentation des connaissances que les ordinateurs peuvent utiliser efficacement. La plus simple est la représentation algorithmique, où les connaissances sont représentées par un programme informatique. Ce n’est toutefois pas la meilleure façon de représenter les connaissances, car elle manque de souplesse. Les connaissances présentes dans notre esprit ne sont souvent pas algorithmiques.
* À droite, on trouve des représentations telles que le texte en langage naturel. C’est la forme la plus puissante, mais elle ne peut pas être utilisée pour le raisonnement automatique.

> ✅ Prenez un instant pour réfléchir à la façon dont vous représentez les connaissances dans votre esprit et les transformez en notes. Existe-t-il un format particulier qui vous aide à les retenir ?

## Classification des représentations des connaissances informatiques

Nous pouvons classer les différentes méthodes informatiques de représentation des connaissances dans les catégories suivantes :

* **Les représentations en réseau** reposent sur le fait que nous avons dans notre esprit un réseau de concepts interdépendants. Nous pouvons essayer de reproduire ces mêmes réseaux sous forme de graphe dans un ordinateur : c’est ce qu’on appelle un **réseau sémantique**.

1. **Triplets objet-attribut-valeur** ou **paires attribut-valeur**. Puisqu’un graphe peut être représenté dans un ordinateur sous la forme d’une liste de nœuds et d’arêtes, nous pouvons représenter un réseau sémantique par une liste de triplets comprenant des objets, des attributs et des valeurs. Par exemple, nous pouvons créer les triplets suivants à propos des langages de programmation :

Objet | Attribut | Valeur
-------|-----------|------
Python | est un | langage à typage dynamique
Python | inventé par | Guido van Rossum
Python | syntaxe des blocs | indentation
Langage à typage dynamique | associe | les types aux valeurs à l’exécution

> ✅ Réfléchissez à la façon dont les triplets peuvent servir à représenter d’autres types de connaissances.

2. **Les représentations hiérarchiques** soulignent le fait que nous établissons souvent une hiérarchie d’objets dans notre esprit. Par exemple, nous savons que le canari est un oiseau et que tous les oiseaux ont des ailes. Nous avons aussi une idée de la couleur habituelle d’un canari et de sa vitesse de vol.

   - **La représentation par cadres** consiste à représenter chaque objet ou classe d’objets comme un **cadre** qui contient des **emplacements**. Les emplacements peuvent avoir des valeurs par défaut, des contraintes sur les valeurs ou des procédures stockées qui peuvent être appelées pour obtenir leur valeur. Tous les cadres forment une hiérarchie semblable à celle des objets dans les langages de programmation orientés objet.
   - **Les scénarios** sont des types particuliers de cadres qui représentent des situations complexes susceptibles d’évoluer au fil du temps.

**Python**

Emplacement | Valeur | Valeur par défaut | Intervalle |
-----|-------|---------------|----------|
Nom | Python | | |
Est-un | Langage à typage dynamique | | |
Casse des variables | | CamelCase | |
Longueur du programme | | | 5 à 5 000 lignes |
Syntaxe des blocs | Indentation | | |

3. **Les représentations procédurales** consistent à représenter les connaissances par une liste d’actions pouvant être exécutées lorsqu’une certaine condition se produit.
   - Les règles de production sont des instructions si-alors qui nous permettent de tirer des conclusions. Par exemple, une règle fictive pourrait dire : **SI** un animal a des plumes **ALORS** le classer comme un oiseau. Les règles du monde réel comportent généralement des exceptions ; les experts doivent donc les examiner avant qu’un système ne s’y fie.
   - Les algorithmes peuvent être considérés comme une autre forme de représentation procédurale, même s’ils ne sont presque jamais utilisés directement dans les systèmes à base de connaissances.

4. **La logique** a été proposée à l’origine par Aristote comme moyen de représenter les connaissances humaines universelles.
   - La logique des prédicats, en tant que théorie mathématique, est trop riche pour être calculable ; on en utilise donc généralement un sous-ensemble, comme les clauses de Horn utilisées dans Prolog.
   - La logique de description est une famille de systèmes logiques utilisés pour représenter et raisonner sur les hiérarchies d’objets et les représentations distribuées des connaissances, comme le *Web sémantique*.

## Systèmes experts

L’un des premiers succès de l’IA symbolique fut ce qu’on appelle les **systèmes experts** — des systèmes informatiques conçus pour agir comme des experts dans un domaine limité. Ils reposaient sur une **base de connaissances** extraite d’un ou plusieurs experts humains et comportaient un **moteur d’inférence** qui effectuait un raisonnement à partir de ces connaissances.

![Architecture humaine](../../../../translated_images/fr/arch-human.5d4d35f1bba3ab1c.webp) | ![Système à base de connaissances](../../../../translated_images/fr/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Structure simplifiée du système neuronal humain | Architecture d’un système à base de connaissances

Les systèmes experts sont construits à l’image du système de raisonnement humain, qui comprend une **mémoire à court terme** et une **mémoire à long terme**. De même, dans les systèmes à base de connaissances, nous distinguons les composants suivants :

* **Mémoire du problème**: contient les connaissances relatives au problème en cours de résolution, c’est-à-dire la température ou la pression artérielle d’un patient, la présence ou non d’une inflammation, etc. Ces connaissances sont aussi appelées **connaissances statiques**, car elles constituent un instantané de ce que nous savons actuellement du problème, autrement dit de l’ *état du problème*.
* **Base de connaissances**: représente les connaissances à long terme sur un domaine problématique. Elle est extraite manuellement auprès d’experts humains et ne change pas d’une consultation à l’autre. Comme elle nous permet de passer d’un état du problème à un autre, on l’appelle aussi **connaissances dynamiques**.
* **Moteur d’inférence**: orchestre l’ensemble du processus de recherche dans l’espace des états du problème, en posant des questions à l’utilisateur lorsque cela est nécessaire. Il est également chargé de trouver les règles à appliquer à chaque état.

Prenons comme exemple le système expert suivant, qui détermine l’espèce d’un animal à partir de ses caractéristiques physiques :

![Arbre ET-OU](../../../../translated_images/fr/AND-OR-Tree.5592d2c70187f283.webp)

> Image de [Dmitry Soshnikov](http://soshnikov.com)

Ce diagramme s’appelle un **arbre ET-OU**, et représente graphiquement un ensemble de règles de production. Tracer un arbre est utile au début de l’extraction des connaissances auprès de l’expert. Pour représenter ces connaissances dans l’ordinateur, il est plus pratique d’utiliser des règles :

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Vous pouvez remarquer que chaque condition à gauche de la règle et l’action sont essentiellement des triplets objet-attribut-valeur, ou (OAV) . **La mémoire de travail** contient l’ensemble des triplets OAV correspondant au problème en cours de résolution. Un **moteur de règles** recherche les règles dont une condition est satisfaite et les applique, en ajoutant un autre triplet à la mémoire de travail.

> ✅ Créez votre propre arbre ET-OU sur un sujet qui vous plaît!

### Inférence avant et arrière

Le processus décrit ci-dessus s’appelle l’ **inférence avant**. Il commence par des données initiales sur le problème, disponibles dans la mémoire de travail, puis exécute la boucle de raisonnement suivante :

1. Si l’attribut cible est présent dans la mémoire de travail, arrêter et fournir le résultat
2. Rechercher toutes les règles dont la condition est actuellement satisfaite afin d’obtenir l’ **ensemble de conflit** de règles.
3. Effectuer la **résolution des conflits** — sélectionner une règle à exécuter à cette étape. Il existe différentes stratégies de résolution des conflits :
   - Sélectionner la première règle applicable de la base de connaissances
   - Sélectionner une règle au hasard
   - Sélectionner une règle *plus spécifique* c’est-à-dire celle qui satisfait le plus de conditions dans la partie gauche de la règle (LHS)
4. Appliquer la règle sélectionnée et insérer une nouvelle connaissance dans l’état du problème
5. Reprendre à l’étape 1.

Cependant, dans certains cas, nous pouvons vouloir commencer sans aucune connaissance du problème et poser des questions qui nous aideront à parvenir à une conclusion. Par exemple, lors d’un diagnostic médical, nous n’effectuons généralement pas toutes les analyses avant de commencer à diagnostiquer le patient. Nous préférons réaliser des analyses au moment où une décision doit être prise.

Ce processus peut être modélisé à l’aide de l’ **inférence arrière**. Elle est guidée par l’ **objectif** — la valeur d’attribut que nous cherchons à trouver :

1. Sélectionner toutes les règles susceptibles de fournir la valeur d’un objectif (c’est-à-dire celles dont l’objectif figure à droite de la règle (« partie droite »)) — un ensemble de conflit
1. S’il n’existe aucune règle pour cet attribut, ou si une règle indique qu’il faut demander sa valeur à l’utilisateur, la lui demander ; sinon :
1. Utiliser une stratégie de résolution des conflits pour sélectionner une règle qui servira d’ *hypothèse* — nous essaierons de la démontrer
1. Répéter le processus pour tous les attributs de la partie gauche de la règle, en essayant de les démontrer comme objectifs
1. Si le processus échoue à un moment donné, utiliser une autre règle à l’étape 3.

> ✅ Dans quelles situations l’inférence avant est-elle plus appropriée ? Et l’inférence arrière ?

### Mise en œuvre des systèmes experts

Les systèmes experts peuvent être mis en œuvre à l’aide de différents outils :

* Les programmer directement dans un langage de programmation de haut niveau. Ce n’est pas une très bonne idée, car le principal avantage d’un système à base de connaissances est que les connaissances sont séparées de l’inférence ; un expert du domaine devrait donc pouvoir écrire des règles sans comprendre les détails du processus d’inférence.
* Utiliser un **environnement de développement de systèmes experts**, c’est-à-dire un système spécialement conçu pour être alimenté en connaissances à l’aide d’un langage de représentation des connaissances.

## ✍️ Exercice : inférence sur les animaux

Consultez [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) pour voir un exemple de mise en œuvre d’un système expert utilisant l’inférence avant et arrière.

> **Remarque**: Cet exemple est assez simple et donne seulement une idée de ce à quoi ressemble un système expert. Lorsque vous commencerez à créer un tel système, vous ne remarquerez un comportement quelque peu *intelligent* qu’une fois un certain nombre de règles atteint, environ 200 ou plus. À un moment donné, les règles deviennent trop complexes pour qu’on puisse toutes les garder à l’esprit, et vous pourriez alors vous demander pourquoi le système prend certaines décisions. Cependant, l’une des caractéristiques importantes des systèmes à base de connaissances est que vous pouvez toujours *expliquer* exactement comment chaque décision a été prise.

## Ontologies et Web sémantique

À la fin du XXe siècle, une initiative visait à utiliser la représentation des connaissances pour annoter les ressources Internet, afin de pouvoir trouver celles qui correspondent à des requêtes très précises. Cette initiative s’appelait le **Web sémantique**, et reposait sur plusieurs concepts :

- Une représentation des connaissances particulière fondée sur les **[logiques de description](https://en.wikipedia.org/wiki/Description_logic)** (LD). Elle ressemble à la représentation des connaissances par cadres, car elle construit une hiérarchie d’objets dotés de propriétés, mais elle possède une sémantique logique formelle et permet l’inférence. Il existe toute une famille de LD, qui établissent un compromis entre expressivité et complexité algorithmique de l’inférence.
- La représentation distribuée des connaissances, où tous les concepts sont représentés par un identifiant global appelé IRI, ce qui permet de créer des hiérarchies de connaissances couvrant l’ensemble d’Internet.
- Une famille de normes pour la description des connaissances : RDF (Cadre de description des ressources), RDFS (Schéma RDF)et OWL (Langage d’ontologie du Web). RDF peut s’écrire dans plusieurs formats textuels, comme Turtle et RDF/XML ; il n’est donc pas limité à XML.

Un concept fondamental du Web sémantique est celui d’ **ontologie**. Il s’agit d’une spécification explicite d’un domaine problématique au moyen d’une représentation formelle des connaissances. L’ontologie la plus simple peut se réduire à une hiérarchie d’objets dans un domaine problématique, tandis que les ontologies plus complexes comprennent des règles pouvant servir à l’inférence.

RDF stocke chaque fait sous la forme d’un **triplet**: sujet, prédicat, objet. Les sujets et les prédicats sont généralement identifiés par des IRI, qui ressemblent à des adresses Web. L’objet peut être une IRI ou une valeur simple, comme une date. Par exemple, les triplets illustratifs suivants indiquent une date de création et un créateur :

<img src="../../../../translated_images/fr/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Le `example.com` identifiant de date de création est illustratif et ne constitue pas un terme normalisé. L’identifiant du créateur est un terme du vocabulaire Dublin Core.

Les triplets RDF ressemblent aux triplets objet-attribut-valeur présentés plus tôt dans cette leçon, mais leurs noms diffèrent. Le sujet RDF joue le rôle de l’objet présenté précédemment, le prédicat celui de l’attribut et l’objet RDF celui de la valeur.

Dans un cas plus complexe, si nous voulons définir une liste de créateurs, nous pouvons utiliser des structures de données définies dans RDF.

<img src="../../../../translated_images/fr/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Schémas ci-dessus par [Dmitry Soshnikov](http://soshnikov.com)

Les progrès de la construction du Web sémantique ont été quelque peu ralentis par le succès des moteurs de recherche et des techniques de traitement du langage naturel, qui permettent d’extraire des données structurées à partir de textes. Cependant, des efforts importants sont encore déployés dans certains domaines pour maintenir des ontologies et des bases de connaissances. Voici quelques projets dignes d’intérêt :

* [WikiData](https://wikidata.org/) est un ensemble de bases de connaissances lisibles par machine, associées à Wikipédia. La plupart des données sont extraites de Wikipédia, notamment de ses *boîtes d’information*, qui sont des éléments de contenu structuré intégrés aux pages de Wikipédia. Vous pouvez [interroger](https://query.wikidata.org/) Wikidata en SPARQL, un langage de requête spécifique au Web sémantique. Voici un exemple de requête qui affiche les couleurs des yeux les plus courantes chez les humains :

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) est une initiative similaire à WikiData.

> ✅ Si vous souhaitez expérimenter la création de vos propres ontologies ou consulter des ontologies existantes, il existe un excellent éditeur visuel d’ontologies appelé [Protégé](https://protege.stanford.edu/). Téléchargez-le ou utilisez-le en ligne.

<img src="../../../../translated_images/fr/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Éditeur Web Protégé ouvert sur l’ontologie de la famille Romanov. Capture d’écran de Dmitry Soshnikov*

## ✍️ Exercice : une ontologie familiale


Consultez le [carnet sur l’ontologie familiale](FamilyOntology.ipynb) pour découvrir un exemple d’utilisation des techniques du Web sémantique afin de raisonner sur les relations familiales. Nous partirons d’un arbre généalogique représenté au format GEDCOM courant et d’une ontologie des relations familiales, puis nous construirons un graphe de toutes les relations familiales pour un ensemble donné de personnes.

## Graphe conceptuel de Microsoft

Dans la plupart des cas, les ontologies sont soigneusement créées à la main. Cependant, il est également possible d’ **extraire** des ontologies à partir de données non structurées, par exemple de textes en langage naturel.

Une telle tentative a été menée par Microsoft Research et a abouti au [Graphe conceptuel de Microsoft](https://www.microsoft.com/en-us/research/project/probase/) (projet de recherche Probase).

Il s’agit d’un vaste ensemble d’entités regroupées selon une relation d’ `is-a` héritage. Cela permet de répondre à des questions comme « Qu’est-ce que Microsoft ? » — la réponse pouvant être quelque chose comme « une entreprise avec une probabilité de 0,87 et une marque avec une probabilité de 0,75 ».

Le projet original a également publié un fichier texte téléchargeable contenant des paires d’entités. L’exercice ci-dessous utilise ConceptNet plutôt que l’API originale de Microsoft Concept Graph.

## ✍️ Exercice : un graphe conceptuel

Essayez le [carnet sur le graphe conceptuel](MSConceptGraph.ipynb) pour découvrir comment les relations de ConceptNet peuvent aider à répartir des articles de presse en plusieurs catégories.

## Conclusion

De nos jours, l’IA est souvent considérée comme un synonyme de l’ *apprentissage automatique* ou des *réseaux de neurones*. Cependant, les êtres humains font aussi preuve de raisonnement explicite, une capacité que les réseaux de neurones ne prennent actuellement pas en charge. Dans les projets du monde réel, le raisonnement explicite sert encore à accomplir des tâches qui nécessitent des explications ou la possibilité de modifier le comportement du système de manière contrôlée.

## 🚀 Défi

Dans le carnet sur l’ontologie familiale associé à cette leçon, vous pouvez expérimenter avec d’autres relations familiales. Essayez de découvrir de nouveaux liens entre les personnes de l’arbre généalogique.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Révision et autoformation

Faites des recherches sur Internet pour découvrir les domaines dans lesquels les humains ont tenté de quantifier et de codifier les connaissances. Examinez la taxonomie de Bloom, puis remontez dans le temps pour découvrir comment les humains ont cherché à comprendre leur monde. Explorez les travaux de Linné sur la création d’une taxonomie des organismes et observez comment Dmitri Mendeleïev a établi une méthode pour décrire et regrouper les éléments chimiques. Quels autres exemples intéressants pouvez-vous trouver ?

**Devoir**: [Construire une ontologie](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->