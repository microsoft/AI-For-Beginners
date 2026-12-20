# Grands modèles linguistiques préentraînés

Dans toutes nos tâches précédentes, nous entraînions un réseau neuronal à effectuer une tâche donnée à l'aide d'un jeu de données étiquetées. Avec les grands modèles Transformer, tels que BERT, nous utilisons la modélisation du langage de manière auto-supervisée pour construire un modèle de langage, qui est ensuite spécialisé pour une tâche précise en aval grâce à un entraînement supplémentaire propre au domaine. Cependant, il a été démontré que les grands modèles linguistiques peuvent également résoudre de nombreuses tâches sans AUCUN entraînement propre au domaine. Une famille de modèles capables de le faire s'appelle **GPT**: Transformeur génératif préentraîné.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Génération de texte et perplexité

L'idée qu'un réseau neuronal puisse effectuer des tâches générales sans entraînement en aval est présentée dans l'article [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . L'idée principale est que de nombreuses autres tâches peuvent être modélisées à l'aide de la **génération de texte**, , car comprendre un texte signifie essentiellement être capable de le produire. Comme le modèle est entraîné sur une immense quantité de texte englobant les connaissances humaines, il acquiert également des connaissances sur une grande variété de sujets.

> Comprendre et être capable de produire du texte suppose également de connaître un tant soit peu le monde qui nous entoure. Les gens apprennent aussi beaucoup en lisant, et le réseau GPT est similaire à cet égard.

Les réseaux de génération de texte fonctionnent en prédisant la probabilité du mot suivant $$P(w_N)$$ Cependant, la probabilité non conditionnelle du mot suivant est égale à la fréquence de ce mot dans le corpus de textes. GPT est capable de nous donner la **probabilité conditionnelle** du mot suivant, étant donné les mots précédents : $$P(w_N | w_{n-1}, ..., w_0)$$

> Pour en savoir plus sur les probabilités, consultez notre programme [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

La qualité d'un modèle de génération de texte peut être définie à l'aide de la **perplexité**. Il s'agit d'une mesure intrinsèque qui nous permet d'évaluer la qualité du modèle sans jeu de données propre à une tâche. Elle repose sur la notion de *probabilité d'une phrase* : le modèle attribue une probabilité élevée à une phrase qui semble vraisemblable ((c'est-à-dire que le modèle n'est pas **perplexe** face à elle)), et une probabilité faible aux phrases qui ont moins de sens (par exemple, *Est-ce qu'il peut faire ça?*). Lorsque nous soumettons à notre modèle des phrases issues d'un véritable corpus de textes, nous nous attendons à ce qu'elles aient une probabilité élevée et une **perplexité**. Mathématiquement, elle est définie comme l'inverse de la probabilité de l'ensemble de test, normalisé :
$$
\mathrm{Perplexité}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Vous pouvez expérimenter la génération de texte avec [Write With Transformer, une démonstration de Hugging Face qui exécute les anciens modèles GPT-2](https://transformer.huggingface.co/doc/gpt2-large)**. Il s'agit d'une ancienne démonstration ; elle peut donc être lente ou indisponible par moments. Dans cet éditeur, commencez à écrire votre texte, puis appuyez sur **[TAB]** pour obtenir plusieurs suggestions de continuation. Si elles sont trop courtes ou ne vous conviennent pas, appuyez de nouveau sur [TAB] ; vous obtiendrez alors d'autres suggestions, notamment des passages plus longs.

## GPT est une famille de modèles

GPT n'est pas un modèle unique, mais plutôt un ensemble de modèles développés et entraînés par [OpenAI](https://openai.com). 

Voici trois exemples historiques. Ils montrent l'évolution de cette famille et ne constituent pas des recommandations de modèles à utiliser aujourd'hui :

| [GPT-2](https://openai.com/index/better-language-models/) (annoncé en 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (présenté en 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (signalé en 2023) |
| -- | -- | -- |
| Un grand modèle de langage basé sur Transformer, comptant 1,5 milliard de paramètres et entraîné sur un jeu de données composé de 8 millions de pages Web. | Un modèle de langage autorégressif (il prédit chaque mot suivant à partir des mots qui le précèdent) et compte 175 milliards de paramètres. | Un modèle multimodal qui accepte des images et du texte en entrée et produit du texte en sortie. Son rapport technique ne précise pas la taille du modèle. |

Ces chiffres proviennent de l'annonce, de l'article et du rapport liés. Comme le rapport sur GPT-4 n'indique pas sa taille, considérez comme non vérifié tout nombre de paramètres attribué à GPT-4 que vous pourriez trouver.

## Exécuter un modèle localement ou appeler un déploiement hébergé

Il existe deux façons d'utiliser un modèle de langage :

* **Modèle local**: Le modèle s'exécute sur votre propre ordinateur. Le [bloc-notes d'exemple](GPT-PyTorch.ipynb) de cette leçon utilise cette méthode : il télécharge [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), un petit modèle ouvert (362 millions de paramètres, licence Apache-2.0) entraîné à prédire le mot suivant d'un texte, puis l'exécute avec la `transformers` bibliothèque. Le GPT original d'OpenAI, (« GPT-1 », 2018) est le point de départ historique, mais il est trop petit pour suivre les instructions du bloc-notes. Vous n'avez besoin ni d'un compte Azure, ni d'un abonnement, ni d'une clé API.
* **Modèle hébergé**: Un service cloud exécute le modèle pour vous. Dans Microsoft Foundry, vous créez un *déploiement* (un point de terminaison de modèle nommé) dans votre propre abonnement Azure et vous l'appelez par son nom. Cette méthode est facultative, nécessite un abonnement Azure et peut être payante. Le service retire les modèles selon un [calendrier de retrait publié](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), de sorte qu'un modèle mentionné dans un article ou un ancien tutoriel peut ne plus être proposé. Vérifiez quel modèle et quelle version utilise votre déploiement, ainsi que sa date de retrait.

Options facultatives : exécutez un petit modèle sur votre ordinateur avec [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), ou essayez un déploiement hébergé avec [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Ingénierie des invites

GPT ayant été entraîné sur d'immenses volumes de données pour comprendre le langage et le code, il génère des résultats en réponse à des entrées (invites). Les invites sont des entrées ou des requêtes fournies à GPT, par lesquelles on donne aux modèles des instructions sur les tâches à accomplir. Pour obtenir le résultat souhaité, il faut rédiger l'invite la plus efficace possible, en choisissant les mots, les formats, les expressions ou même les symboles appropriés. Cette approche s'appelle l' [ingénierie des invites](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Cette documentation](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) vous fournit davantage d'informations sur l'ingénierie des invites.

## ✍️ Bloc-notes d'exemple : [Expérimenter avec un modèle de type GPT](GPT-PyTorch.ipynb)

Poursuivez votre apprentissage avec les blocs-notes suivants :

* [Générer du texte avec un petit modèle de type GPT et Hugging Face Transformers](GPT-PyTorch.ipynb)

## Conclusion

Les nouveaux modèles de langage généraux préentraînés modélisent non seulement la structure du langage, mais contiennent également une vaste quantité de langage naturel. Ils peuvent donc être utilisés efficacement pour résoudre certaines tâches de TAL en mode zéro-shot ou few-shot.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->