# Une IA éthique et responsable

Vous avez presque terminé ce cours, et j’espère qu’à présent, vous comprenez clairement que l’IA repose sur un certain nombre de méthodes mathématiques formelles qui nous permettent de trouver des relations dans les données et d’entraîner des modèles à reproduire certains aspects du comportement humain. À ce stade de l’histoire, nous considérons l’IA comme un outil très puissant pour extraire des tendances des données et les appliquer afin de résoudre de nouveaux problèmes.

## [Quiz d’avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Cependant, dans la science-fiction, on voit souvent des histoires où l’IA représente un danger pour l’humanité. Ces histoires tournent généralement autour d’une forme de rébellion de l’IA, lorsque celle-ci décide de s’opposer aux êtres humains. Cela suppose que l’IA éprouve une forme d’émotion ou peut prendre des décisions imprévues par ses développeurs.

Les risques réels sont plus ordinaires. De nombreux modèles étudiés dans ce cours utilisent des calculs numériques pour apprendre des tendances, tandis que d’autres systèmes d’IA utilisent des règles symboliques. Dans les deux cas, ils peuvent causer des préjudices en cas de mauvais usage, ou à cause d’erreurs et de choix de conception, même si personne ne cherche à nuire.

## Principes d’une IA responsable

Pour éviter tout usage accidentel ou délibérément abusif de l’IA, Microsoft énonce les [principes importants d’une IA responsable](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Ces six principes sont les suivants :

* **Équité**: Les systèmes d’IA doivent traiter tout le monde équitablement. Un modèle de recrutement entraîné à partir de décisions de recrutement passées peut reproduire les discriminations antérieures. Examinez les données d’entraînement et les résultats pour différents groupes de personnes, et impliquez les personnes concernées. Le simple fait d’équilibrer les données ne rend pas un système équitable.
* **Fiabilité et sécurité**: Les systèmes d’IA doivent fonctionner de manière fiable et sûre. Les modèles commettent des erreurs et peuvent se comporter différemment avec des données qui ne ressemblent pas à celles sur lesquelles ils ont été testés. Testez le modèle dans le contexte où il sera utilisé. Réfléchissez aux façons dont il pourrait échouer et ajoutez des mesures de protection adaptées aux préjudices possibles. Le score d’un modèle ne correspond pas toujours à une véritable probabilité : un modèle qui se dit « sûr à 90 % » peut avoir raison moins de 90 % du temps.
* **Confidentialité et sécurité**: Les systèmes d’IA doivent être sécurisés et respecter la vie privée. Un modèle peut mémoriser des éléments de ses données d’entraînement et les révéler ultérieurement. Ne recueillez que les données sensibles dont vous avez besoin, contrôlez qui peut y accéder et évaluez les risques pendant tout le cycle de vie du système. Le fait d’entraîner un modèle sur des données ne rend pas ces données confidentielles.
* **Inclusivité**: Les systèmes d’IA doivent donner à chacun les moyens d’agir et mobiliser tout le monde, quels que soient les parcours. Faites participer à la conception et aux tests du système des personnes ayant des besoins et des parcours différents, y compris des personnes en situation de handicap. Vérifiez que le système est accessible et qu’il fonctionne bien pour les groupes qui sont rarement représentés dans les données.
* **Transparence**: Les systèmes d’IA doivent être compréhensibles. Indiquez aux personnes quand l’IA est utilisée, dans quel but et quelles sont ses limites. Un modèle interprétable est un modèle dont les décisions peuvent être expliquées par les personnes. C’est utile, mais cela ne prouve pas à lui seul qu’un système est sûr ou équitable.
* **Responsabilité**: Les personnes doivent répondre des systèmes d’IA. Déterminez quelles personnes et organisations sont responsables des décisions, de la surveillance et de la résolution des problèmes. La supervision humaine ne fonctionne que si les personnes concernées ont le pouvoir de contester ou de corriger un résultat. La simple présence d’une personne dans un processus ne suffit pas.

## Outils pour une IA responsable

Microsoft a développé la [boîte à outils pour une IA responsable](https://github.com/microsoft/responsible-ai-toolbox) qui comprend un ensemble d’outils :

* Tableau de bord d’interprétabilité (InterpretML)
* Tableau de bord de l’équité (FairLearn)
* Tableau de bord d’analyse des erreurs
* Tableau de bord Responsible AI, qui comprend

   - EconML : outil d’analyse causale axé sur les questions de type « et si ? »
   - DiCE : outil d’analyse contrefactuelle permettant de voir quelles caractéristiques doivent être modifiées pour influer sur la décision du modèle

Pour en savoir plus sur l’éthique de l’IA, veuillez consulter [cette leçon](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) du programme d’apprentissage automatique, qui comprend des exercices.

## Révision et étude autonome

Suivez ce [module d’apprentissage](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) pour en savoir plus sur l’IA responsable.

## [Quiz de fin de cours](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->