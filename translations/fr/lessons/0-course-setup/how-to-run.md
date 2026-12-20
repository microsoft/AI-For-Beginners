# Comment exécuter le code

Ce programme contient de nombreux exemples exécutables et travaux pratiques que vous voudrez probablement lancer. Pour cela, vous devez pouvoir exécuter du code Python dans les notebooks Jupyter fournis dans le cadre de ce programme. Plusieurs options s’offrent à vous pour exécuter le code :

## Exécution locale sur votre ordinateur

Pour exécuter le code localement sur votre ordinateur, vous devez installer Python. Nous vous recommandons d’installer **[miniconda](https://conda.io/en/latest/miniconda.html)** : il s’agit d’une installation relativement légère qui prend en charge le `conda` gestionnaire de paquets pour différents environnements Python **virtuels**.

Après avoir installé miniconda, clonez le dépôt et créez un environnement virtuel pour ce cours :

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Le cours utilise TensorFlow 2.21 avec NumPy 1.26, SciPy 1.13 et pandas 2.2.2. Le fichier `environment.yml` indique Python 3.12, tandis que l’environnement Binder utilise la version 3.11. Si vous créez plutôt votre propre environnement, utilisez Python 3.11 ou 3.12 afin de pouvoir installer ensemble tous les paquets dont les versions sont fixées.

Certaines leçons ont été écrites pour d’autres versions de TensorFlow ou de PyTorch, et quelques-unes le précisent dans leur README ou leur notebook. Lisez toute note de ce type avant d’installer des paquets supplémentaires. Si une leçon nécessite d’autres versions, créez un environnement distinct pour celle-ci au lieu de mettre à niveau les paquets dans `ai4beg`.

> **Remarque pour Windows**: Si la création de l’environnement échoue lors de l’installation de `gdk-pixbuf` avec un `UnicodeDecodeError` qui mentionne le `gbk` codec, activez le mode UTF-8 de Python dans votre terminal et réessayez. Utilisez la syntaxe correspondant au terminal que vous utilisez :
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Invite de commandes (`cmd.exe`) ou Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, y compris Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Si une tentative échouée a laissé l’environnement `ai4beg` en place, désactivez-le et supprimez-le avant de réessayer. Utilisez d’abord `conda deactivate` lorsqu’un environnement est actif :
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Utiliser Visual Studio Code avec l’extension Python

Ouvrez le programme dans [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) avec l’extension [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) et l’extension [Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Ouvrez un notebook et utilisez **Sélectionner le noyau** dans son coin supérieur droit pour choisir
votre `ai4beg` environnement. Un noyau est le processus Python qui exécute les cellules du notebook
; sélectionner le bon noyau permet d’utiliser les paquets que vous avez installés.
Consultez le [guide des notebooks dans VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) si l’environnement n’apparaît pas.

> **Remarque**: Si VS Code vous propose de rouvrir le dépôt dans un conteneur, refusez afin d’utiliser l’installation Python locale. 

### Utiliser Jupyter dans un navigateur

Vous pouvez également utiliser Jupyter Notebook ou JupyterLab dans un navigateur sur votre propre ordinateur.
Les deux offrent un environnement interactif permettant de modifier et d’exécuter des cellules de notebook.

Pour démarrer Jupyter localement, activez votre environnement avec `conda activate ai4beg`, accédez au répertoire du cours et exécutez :

```bash
jupyter notebook
```
ou
```bash
jupyter lab
```
Vous pouvez ensuite accéder à n’importe lequel des fichiers `.ipynb` , les ouvrir et commencer à travailler.

Pour vérifier un exemple, exécutez les cellules de haut en bas dans un noyau fraîchement démarré. Les anciens résultats ne permettent pas de savoir si le code actuel s’exécute correctement. Examinez le code avant de l’exécuter et n’ouvrez pas de notebooks ni de modèles téléchargés provenant de sources auxquelles vous ne faites pas confiance.

> **Pour les contributeurs**: qui souhaitent tester les notebooks et consigner les résultats, consultez le [guide d’exécution des notebooks](../../etc/notebook-tests/README.md).

### Exécution dans un conteneur

Une autre solution consiste à exécuter le code dans un conteneur plutôt que d’installer Python. Comme notre dépôt fournit un dossier `.devcontainer` spécial qui indique comment créer un conteneur pour ce dépôt, VS Code vous propose de rouvrir le code dans un conteneur. Cette solution nécessite l’installation de Docker et est également plus complexe ; nous la recommandons donc aux utilisateurs plus expérimentés.

## Exécution dans le cloud

Si vous ne souhaitez pas installer Python localement et que vous avez accès à des ressources cloud, l’exécution du code dans le cloud est une bonne solution de rechange. Vous pouvez procéder de plusieurs façons :

* Utiliser **[GitHub Codespaces](https://github.com/features/codespaces)**, qui crée pour vous un environnement virtuel sur GitHub, accessible depuis une interface de navigateur VS Code. Si vous avez accès à Codespaces, cliquez simplement sur le bouton **Code** dans le dépôt, démarrez un codespace et vous pourrez vous mettre au travail en un rien de temps.
* Utiliser **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) fournit gratuitement des ressources de calcul dans le cloud afin que des personnes comme vous puissent tester du code sur GitHub. Un bouton sur la page d’accueil permet d’ouvrir le dépôt dans Binder ; vous accéderez rapidement au site Binder, qui créera un conteneur et lancera pour vous une interface Web Jupyter, sans difficulté.

> **Remarque**: Binder bloque l’accès à certaines ressources Web. Les notebooks qui téléchargent des modèles ou des jeux de données risquent donc de ne pas fonctionner. Utilisez plutôt un environnement local compatible ou un service cloud auquel vous avez accès, sans chercher à contourner les restrictions. Binder dispose également de ressources de calcul limitées ; l’entraînement peut donc être lent dans les dernières leçons.

## Exécution dans le cloud avec un GPU

Certaines des dernières leçons de ce programme tireraient grandement parti de la prise en charge des GPU. L’entraînement des modèles, par exemple, peut être extrêmement lent sans cela. Plusieurs options s’offrent à vous, en particulier si vous avez accès au cloud par l’intermédiaire d’ [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)ou de votre établissement :

* Créez une [machine virtuelle Data Science](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) et connectez-vous-y avec Jupyter. Vous pourrez ensuite cloner le dépôt directement sur la machine et commencer à apprendre. Les machines virtuelles de série NC prennent en charge les GPU.

> **Remarque**: Certains abonnements, notamment Azure for Students, ne prennent pas en charge les GPU par défaut. Vous devrez peut-être demander des cœurs GPU supplémentaires en adressant une demande à l’assistance technique.

* Créez un [espace de travail Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) puis utilisez-y la fonctionnalité Notebook. [Cette vidéo](https://azure-for-academics.github.io/quickstart/azureml-papers/) montre comment cloner un dépôt dans un notebook Azure ML et commencer à l’utiliser.

Vous pouvez également utiliser Google Colab, qui offre gratuitement un certain accès aux GPU, et y téléverser des notebooks Jupyter pour les exécuter un par un.

**Avant de compter sur un GPU**

* La disponibilité des GPU dépend de votre matériel, des quotas du service et de votre abonnement. Vérifiez les tarifs et arrêtez les ressources de calcul dans le cloud lorsque vous avez terminé.
* TensorFlow 2.11 et les versions ultérieures ne peuvent pas utiliser de GPU CUDA sous Windows natif. Utilisez WSL2 ou Linux, ou exécutez le code sur le CPU.
* Suivez le [guide d’installation de TensorFlow](https://www.tensorflow.org/install/pip) ou le [sélecteur d’installation de PyTorch](https://pytorch.org/get-started/locally/) correspondant à votre plateforme. Ne mélangez pas les versions des paquets CUDA.

## Facultatif : extensions pour les modèles de langage

L’environnement dans lequel Jupyter s’exécute et celui dans lequel un modèle de langage s’exécute sont deux choix distincts. Vous pouvez suivre le cours principal sur votre ordinateur, sans compte Azure, abonnement ni clé d’API de modèle. Si vous souhaitez essayer un modèle de langage en complément des leçons, deux options facultatives sont disponibles : [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) exécute un modèle sur votre ordinateur, tandis que [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) utilise un déploiement de modèle dans votre propre abonnement Azure, ce qui peut entraîner des frais.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->