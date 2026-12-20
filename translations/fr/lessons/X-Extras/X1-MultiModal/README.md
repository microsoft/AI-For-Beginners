# Réseaux multimodaux

Après le succès des modèles Transformer pour résoudre des tâches de TAL, des architectures similaires ont été appliquées à la vision par ordinateur. Les modèles multimodaux combinent différents types de données, comme des images et du texte. Cette leçon présente CLIP, qui associe des images à du texte, puis les générateurs qui créent des images à partir de texte : DALL·E (un modèle retiré, conservé à titre historique) et les modèles hébergés de génération d’images à partir de texte qui l’ont remplacé.

## Pré-entraînement contrastif langage-image (CLIP)

L’idée principale de CLIP est de pouvoir comparer des invites textuelles à une image et de déterminer dans quelle mesure l’image correspond à l’invite.

![CLIP utilise des encodeurs distincts pour les images et le texte afin de comparer les représentations associées](../../../../../translated_images/fr/clip-arch.b3dbf20b4e8ed8be.webp)

> *Image tirée de [l’article de blog d’OpenAI sur CLIP](https://openai.com/index/clip/)*

Le modèle est entraîné sur des images provenant d’Internet et leurs légendes. Pour chaque lot, nous prenons N paires d’ (images et de textes), puis les convertissons en représentations vectorielles I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Ces représentations sont ensuite mises en correspondance. La fonction de perte est définie de manière à maximiser la similarité cosinus entre les vecteurs correspondant à une paire (par ex. I<sub>i</sub> et T<sub>i</sub>), et à minimiser la similarité cosinus entre toutes les autres paires. C’est la raison pour laquelle cette approche est appelée **contrastive**.

Le modèle et la bibliothèque CLIP sont disponibles dans le [dépôt GitHub d’OpenAI](https://github.com/openai/CLIP). L’approche est décrite dans [l’article de blog d’OpenAI sur CLIP](https://openai.com/index/clip/), et plus en détail dans l’article [Apprentissage de modèles visuels transférables à partir de la supervision du langage naturel](https://arxiv.org/pdf/2103.00020.pdf).

Une fois ce modèle pré-entraîné, nous pouvons lui fournir des images et des invites textuelles afin d’obtenir des scores de similarité. L’application de softmax aux scores produit des valeurs relatives pour les candidats fournis, et non des probabilités calibrées indiquant qu’une description est vraie. Les scores et les prédictions dépendent des invites et des alternatives choisies. CLIP peut être utilisé pour plusieurs tâches :

**Classification d’images**

Supposons que nous devions classer des images représentant, par exemple, des chats, des chiens et des humains. Dans ce cas, nous pouvons fournir au modèle une image et une série d’invites textuelles: "*une photo d’un chat*", "*une photo d’un chien*", "*une photo d’un humain*". Sélectionnez l’invite ayant le score de similarité le plus élevé, en gardant à l’esprit que la description correcte ne figure peut-être pas parmi les choix proposés.

![Même schéma de CLIP : chaque image est évaluée par rapport à chaque invite textuelle dans une grille ; la classification retient le score le plus élevé sur la ligne de chaque image](../../../../../translated_images/fr/clip-class.3af42ef0b2b19369.webp)

> *Image tirée de [l’article de blog d’OpenAI sur CLIP](https://openai.com/index/clip/)*

**Recherche d’images à partir de texte**

Nous pouvons aussi procéder à l’inverse. Si nous disposons d’un ensemble d’images, nous pouvons fournir cet ensemble au modèle, ainsi qu’une invite textuelle : cela nous donnera l’image qui ressemble le plus à l’invite donnée.

## ✍️ Exemple : [Utiliser CLIP pour la classification et la recherche d’images](Clip.ipynb)

Ouvrez le [notebook Clip.ipynb](Clip.ipynb) pour voir CLIP en action.

## Génération d’images avec VQGAN+CLIP

CLIP peut également être utilisé pour la **génération d’images** à partir d’une invite textuelle. Pour cela, nous avons besoin d’un **modèle générateur** capable de générer des images à partir d’un vecteur d’entrée. VQGAN est l’un de ces modèles, appelé [VQGAN](https://compvis.github.io/taming-transformers/) (GAN à quantification vectorielle).

L’approche VQGAN associe un encodeur et un décodeur d’images convolutifs à un **livre de codes**, appris, c’est-à-dire un ensemble de parties d’image réutilisables. Pendant l’entraînement, un **discriminateur** fondé sur des patchs aide le décodeur à produire des détails réalistes. Le discriminateur est un réseau qui juge si chaque patch d’une image semble réel. Un Transformer autorégressif apprend ensuite à prédire des séquences d’entrées du livre de codes : c’est ainsi que les travaux d’origine génèrent de nouvelles images. Une optimisation distincte guidée par CLIP peut utiliser le décodeur sans échantillonner à partir de ce Transformer.

Pour en savoir plus sur VQGAN, consultez le site [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Ni VQGAN ni un GAN classique ne garantissent une image cohérente pour chaque entrée. Le guidage par CLIP permet d’orienter la génération vers une description textuelle, sans garantir que le résultat lui corresponde.

![Un générateur produit une image que CLIP compare à une invite textuelle ; cette comparaison guide l’optimisation](../../../../../translated_images/fr/vqgan.5027fe05051dfa31.webp)

Pour générer une image correspondant à une invite textuelle, nous commençons par un vecteur d’encodage aléatoire que nous transmettons à VQGAN pour produire une image. CLIP est ensuite utilisé pour produire une fonction de perte qui indique dans quelle mesure l’image correspond à l’invite textuelle. L’objectif est alors de minimiser cette perte en utilisant la rétropropagation pour ajuster les paramètres du vecteur d’entrée.

Une bibliothèque qui implémentait VQGAN+CLIP était [Pixray](https://github.com/pixray/pixray). Sa branche principale n’a pas changé depuis 2022 ; considérez-la donc comme un exemple historique plutôt que comme un outil à utiliser pour commencer.

![Image produite par Pixray](../../../../../translated_images/fr/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Image produite par Pixray](../../../../../translated_images/fr/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Image produite par Pixray](../../../../../translated_images/fr/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Image générée à partir de l’invite *portrait aquarelle en gros plan d’un jeune professeur de littérature tenant un livre* | Image générée à partir de l’invite *portrait à l’huile en gros plan d’une jeune professeure d’informatique avec un ordinateur* | Image générée à partir de l’invite *portrait à l’huile en gros plan d’un vieux professeur de mathématiques devant un tableau noir*

> Images tirées de la collection **Enseignants artificiels** de [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (retiré) et ses remplaçants

DALL·E était la première famille de modèles texte-image d’OpenAI largement connue. Elle est **retirée**, et ne peut donc plus être exécutée aujourd’hui. Il est néanmoins utile de la connaître à titre historique, car ses deux versions reposaient sur deux idées différentes.

* **DALL·E 1** ([annonce](https://openai.com/index/dall-e/)) était une version de GPT-3 comportant 12 milliards de paramètres. Elle lisait le texte et l’image comme un seul flux de jetons, de sorte qu’elle pouvait compléter une invite textuelle avec les jetons d’une image.
* **DALL·E 2** ([annonce](https://openai.com/index/dall-e-2/)) utilisait un **modèle de diffusion** guidé par les plongements d’images de CLIP plutôt que par un flux unique de jetons. Un modèle de diffusion part d’un bruit aléatoire qu’il élimine étape par étape. Consultez la [description des recherches des auteurs](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

La page [d’abandon de produits](https://developers.openai.com/api/docs/deprecations) (consultée le 2026-12-11) répertorie `dall-e-2` et `dall-e-3` avec une date de fermeture fixée au 12 mai 2026, et renvoie vers son guide de génération d’images en remplacement. La [liste des modèles vendus directement par Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (consultée le 2026-12-11) ne répertorie plus aucun modèle DALL·E. Nous n’avons pas pu confirmer à quelle date DALL·E 1 a cessé d’être disponible.

### Les modèles texte-image actuels

Dans Microsoft Foundry, les modèles texte-image proviennent aujourd’hui principalement de deux familles : les modèles **gpt-image** d’OpenAI et ceux de **MAI-Image** de Microsoft. La page Learn mentionnée ci-dessus répertorie les modèles gpt-image, et le laboratoire facultatif sur les [modèles d’images MAI](../../4-ComputerVision/X1-MAIVision/README.md) utilise l’API MAI-Image.

En quoi diffèrent-ils des approches de 2021 et 2022 ? La diffusion, l’idée à la base de DALL·E 2, est désormais une approche courante pour les générateurs d’images, et Microsoft décrit MAI-Image 2.7 comme étant fondé sur la diffusion dans sa [fiche du modèle](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (le PDF que nous avons consulté est daté de novembre 2026). Nous n’avons pas trouvé de description d’architecture comparable pour les modèles gpt-image ; nous ne leur en attribuons donc aucune. Deux différences pratiques sont plus faciles à vérifier : les modèles actuels peuvent aussi **modifier** une image que vous fournissez, et vous les utilisez comme un service hébergé avec votre propre déploiement, au lieu d’exécuter vous-même un modèle.

Les noms des modèles et leurs dates évoluent rapidement ; ce tableau est donc un instantané, et non une recommandation. Consultez le [calendrier de retrait des modèles Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) avant d’utiliser un modèle.

**Modèles d’images en décembre 2026** (Microsoft Learn, consulté le 2026-12-11)

| Modèle | Étape | Date de retrait |
|---|---|---|
| gpt-image-1 | Version préliminaire | 2026-10-28 (déjà retiré) |
| gpt-image-1-mini | Disponibilité générale | 2027-04-07 |
| gpt-image-1.5 | Disponibilité générale | 2027-06-16 |
| gpt-image-2 | Disponibilité générale | 2027-10-21 |
| gpt-image-2.5-flare | Disponibilité générale | 2027-09-09 |
| gpt-image-2.5-sunburst | Disponibilité générale | 2027-09-09 |
| MAI-Image-2.6 et 2.6-Flash | Disponibilité générale dans le calendrier de retrait, version préliminaire sur la page des modèles | 2027-05-01 |
| MAI-Image-2.7 et 2.7-Flash | Version préliminaire | non répertorié |

Les dates de l’API propre d’OpenAI peuvent différer de celles d’Azure. Par exemple, la page d’abandon de produits d’OpenAI indique `gpt-image-2` avec une date de fermeture fixée au 10 février 2027, antérieure à la date Azure ci-dessus. Vérifiez toujours la plateforme que vous utiliserez. Nous n’avons pas non plus pu confirmer si tous les modèles sont accessibles aux nouveaux utilisateurs ou nécessitent une inscription ; la [page d’accès limité](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) indique qu’une inscription est nécessaire uniquement pour les modèles signalés comme ayant un accès limité.

### Génération de vidéos à partir de texte

Les modèles peuvent également générer de courtes vidéos à partir de texte. Sora d’OpenAI est le modèle le plus connu. L’ [article d’aide](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (consulté le 2026-12-11) indique que les expériences Sora sur le web et dans l’application ont été interrompues le 26 avril 2026, et que l’API Sora l’a été le 24 septembre 2026. La même page d’abandon de produits répertorie `sora-2` sans remplacement direct. Pourtant, la page des modèles de Microsoft Learn décrivait encore `sora-2` comme étant « en version préliminaire » le même jour, et nous n’avons pas pu vérifier sa date de fermeture sur Azure. Les sources étant contradictoires, cette leçon n’utilise ni ne recommande aucun modèle vidéo.

## Images de 2023

Ces trois images ont été créées en juin 2023 avec DALL·E 2, qui est aujourd’hui retiré. Elles montrent ce que les générateurs d’images pouvaient faire à l’époque ; utilisez un modèle actuel si vous souhaitez reproduire l’expérience.

![Portrait aquarelle en gros plan d’un jeune professeur de littérature tenant un livre](../../../../../translated_images/fr/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Portrait à l’huile en gros plan d’une jeune professeure d’informatique avec un ordinateur](../../../../../translated_images/fr/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Portrait à l’huile d’un professeur de mathématiques âgé devant un tableau noir](../../../../../translated_images/fr/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Juin 2023, DALL·E 2 (retiré). Invite : *portrait aquarelle en gros plan d’un jeune professeur de littérature tenant un livre* | Juin 2023, DALL·E 2 (retiré). Invite : *portrait à l’huile en gros plan d’une jeune professeure d’informatique avec un ordinateur* | Juin 2023, DALL·E 2 (retiré). Invite : *portrait à l’huile en gros plan d’un vieux professeur de mathématiques devant un tableau noir*

Les images générées peuvent refléter les biais des données d’entraînement ou représenter incorrectement des personnes et des détails. Évaluez les résultats en fonction de l’usage prévu, informez les personnes lorsqu’une image a été générée par l’IA et ne considérez pas le contenu généré comme une preuve.

## Essayer un modèle texte-image hébergé

Si vous souhaitez générer et modifier des images à l’aide d’un modèle hébergé récent, consultez le laboratoire facultatif sur les [modèles d’images MAI](../../4-ComputerVision/X1-MAIVision/README.md). Il nécessite un compte Azure, coûte de l’argent par image et a été testé en direct avec un seul modèle le 2026-12-11.

## Références

* Article sur VQGAN : [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Article sur CLIP : [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->