# NER

Travaux pratiques du [programme AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tâche

Dans ce laboratoire, vous devez entraîner un modèle de reconnaissance d’entités nommées pour les termes médicaux.

## Le jeu de données

Pour entraîner un modèle NER, nous avons besoin d’un jeu de données correctement annoté avec des entités médicales. [jeu de données BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) contient des entités de maladies et de produits chimiques annotées dans plus de 1 500 articles. Vous pouvez télécharger le jeu de données après vous être inscrit sur leur site web.

Le jeu de données BC5CDR ressemble à ceci :

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Dans ce jeu de données, les deux premières lignes contiennent le titre et le résumé de l’article. Viennent ensuite les entités individuelles, avec leurs positions de début et de fin dans le bloc titre + résumé. En plus du type d’entité, vous obtenez l’identifiant de cette entité dans une ontologie médicale.

Vous devrez écrire du code Python pour convertir ces données au format BIO.

## Le réseau

Une première tentative de reconnaissance d’entités nommées peut être réalisée à l’aide d’un réseau LSTM, comme dans l’exemple vu pendant la leçon. Cependant, dans les tâches de TAL, [l’architecture Transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), et plus particulièrement les [modèles de langage BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) donnent de bien meilleurs résultats. Les modèles BERT préentraînés comprennent la structure générale d’une langue et peuvent être ajustés pour des tâches spécifiques avec des jeux de données et des coûts de calcul relativement faibles.

Comme nous prévoyons d’appliquer la reconnaissance d’entités nommées à un contexte médical, il est logique d’utiliser un modèle BERT entraîné sur des textes médicaux. Microsoft Research a publié un modèle préentraîné appelé [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (auparavant nommé *PubMedBERT*; voir la [publication](https://arxiv.org/abs/2007.15779)). Il a été préentraîné à partir de zéro sur les résumés du [PubMed](https://pubmed.ncbi.nlm.nih.gov/) référentiel.

Le *de facto* standard pour entraîner les modèles Transformer est la [bibliothèque Hugging Face Transformers](https://huggingface.co/) bibliothèque. Elle comprend également un référentiel de modèles préentraînés maintenus par la communauté, dont BiomedBERT. Pour charger et utiliser ce modèle, quelques lignes de code suffisent :

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Cela nous donne le `model` lui-même, conçu pour une tâche de classification de jetons à l’aide du `classes` nombre de classes, ainsi que l’ `tokenizer` objet qui peut découper le texte d’entrée en jetons. Vous devrez convertir le jeu de données au format BIO, en tenant compte de la tokenisation de BiomedBERT. Vous pouvez utiliser [ce bout de code Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) comme source d’inspiration.

## À retenir

Cette tâche est très proche de celle que vous aurez probablement à accomplir si vous souhaitez tirer davantage d’enseignements de grands volumes de textes en langage naturel. Dans notre cas, nous pouvons appliquer notre modèle entraîné au [jeu de données d’articles liés à la COVID-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) et voir quels enseignements nous pouvons en tirer. [Cet article de blog](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) et [cet article scientifique](https://www.mdpi.com/2504-2289/6/1/4) décrivent les recherches qu’il est possible de mener sur ce corpus d’articles à l’aide de la reconnaissance d’entités nommées.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->