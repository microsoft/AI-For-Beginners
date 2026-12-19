# Guide de dépannage d’AI-For-Beginners

Ce guide vous aide à résoudre les problèmes courants rencontrés lors de l’utilisation du [dépôt AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) . Chaque problème comprend son contexte, ses symptômes, des explications et des solutions détaillées, étape par étape.

---

## Table des matières

- [Problèmes généraux](#general-issues)
- [Problèmes d’installation](#installation-issues)
- [Problèmes de configuration](#configuration-issues)
- [Exécution des notebooks](#running-notebooks)
- [Problèmes de performances](#performance-problems)
- [Problèmes du site Web du manuel](#textbook-website-problems)
- [Problèmes liés aux contributions](#contributing-issues)
- [FAQ](#faq)
- [Obtenir de l’aide](#getting-help)

---

## Problèmes généraux

### 1. Le dépôt ne se clone pas correctement

**Contexte:** Le clonage vous permet de copier le dépôt sur votre machine.

**Symptômes:**
- Erreur : `fatal: repository not found`
- Erreur : `Permission denied (publickey)`

**Causes possibles:**
- URL du dépôt incorrecte
- Autorisations insuffisantes
- Clés SSH non configurées

**Solutions:**
1. **Vérifiez l’URL du dépôt.**  
   Utilisez l’URL HTTPS :  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Passez à HTTPS si SSH échoue.**  
   Si vous voyez `Permission denied (publickey)`, utilisez plutôt le lien HTTPS ci-dessus que SSH.
3. **Configurez les clés SSH (facultatif).**  
   Si vous souhaitez utiliser SSH, suivez [le guide SSH de GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Problèmes d’installation

### 2. Problèmes d’environnement Python

**Contexte:** Le dépôt dépend de Python et de diverses bibliothèques.

**Symptômes:**
- Erreur : `ModuleNotFoundError: No module named '<package>'`
- Erreurs d’importation lors de l’exécution de scripts ou de notebooks

**Causes possibles:**
- Dépendances non installées
- Version de Python incorrecte

**Solutions:**
1. **Configurez un environnement virtuel.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Installez les dépendances.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Vérifiez la version de Python.**  
   Utilisez Python 3.11 ou 3.12. Keras 3.15 et Transformers 5.27 nécessitent Python 3.11 ou une version ultérieure. Les versions épinglées dans le cours — NumPy 1.26, SciPy 1.13 et pandas 2.2.2 — ne proposent pas de paquets précompilés pour Python 3.13 ou une version ultérieure, même si les versions plus récentes de TensorFlow sont compatibles.
   ```bash
   python --version
   ```

### 3. Jupyter n’est pas installé

**Contexte:** Les notebooks sont une ressource d’apprentissage essentielle.

**Symptômes:**
- Erreur : `jupyter: command not found`
- Les notebooks ne se lancent pas

**Causes possibles:**
- Jupyter n’est pas installé

**Solutions:**
1. **Installez Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   ou, si vous utilisez Anaconda :
   ```bash
   conda install notebook
   ```
2. **Démarrez Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Conflits entre les versions des dépendances

**Contexte:** Les projets peuvent ne plus fonctionner si les versions des paquets ne correspondent pas.

**Symptômes:**
- Erreurs ou avertissements concernant des versions incompatibles

**Causes possibles:**
- Paquets Python obsolètes ou incompatibles

**Solutions:**
1. **Installez dans un environnement propre.**  
   Supprimez l’ancien venv/environnement conda et créez-en un nouveau.
2. **Utilisez les versions exactes.**  
   Exécutez toujours :
   ```bash
   pip install -r requirements.txt
   ```
   Si cela échoue, installez manuellement les paquets manquants comme indiqué dans le README.
3. **`No module named 'importlib_resources'` lorsqu’un notebook appelle `tfds.load`.**
   `tensorflow-datasets` importe ce paquet, mais ne le déclare que pour Python antérieur à 3.9. Les exigences mises à jour du cours et de TensorFlow pour le NLP le mentionnent toutes les deux. Réinstallez ces exigences ou exécutez :
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` lorsque vous importez `tensorflow_datasets`.**
   Les anciens environnements de cours utilisaient TensorFlow 2.17, qui imposait une version de protobuf antérieure à 5 et entrait en conflit avec les métadonnées plus récentes de TensorFlow Datasets. Créez un nouvel environnement avec le fichier `requirements.txt`, plutôt que de mettre à niveau protobuf seul. TensorFlow reste maintenant en version 2.21 pour correspondre à celle de Binder, `tensorflow-text==2.21.1`; les exigences distinctes du NLP restent également en version `tf-keras` 2.21. Ne mettez pas l’un de ces éléments à jour vers la version 2.22 indépendamment.
5. **`ValueError: NoneType copy mode not allowed` lors de l’enregistrement d’un modèle Keras.**
   Keras 3.16 transmet `copy=None` à NumPy lors de l’enregistrement des poids, mais NumPy 1.26, utilisé dans le cours, ne prend pas en charge cette valeur d’argument. Les exigences épinglent Keras 3.15, qui enregistre et recharge les modèles avec NumPy 1.26. Réinstallez les exigences mises à jour au lieu de modifier NumPy dans un environnement de cours existant.

---

## Problèmes de configuration

### 5. Variables d’environnement non définies

**Contexte:** Certains modules peuvent nécessiter des clés, des jetons ou des paramètres de configuration.

**Symptômes:**
- Erreur : `KeyError` ou avertissements concernant une configuration manquante

**Causes possibles:**
- Variables d’environnement requises non définies

**Solutions:**
1. **Vérifiez la présence de fichiers `.env.example` ou de fichiers similaires.**
2. **Créez un fichier `.env` et renseignez les valeurs requises.**
3. **Rechargez votre terminal ou votre IDE après avoir défini les variables d’environnement.**

---

## Exécution des notebooks

### 6. Le notebook ne s’ouvre pas ou ne s’exécute pas

**Contexte:** Les notebooks Jupyter nécessitent une configuration adéquate.

**Symptômes:**
- Le notebook ne se lance pas
- Le navigateur ne s’ouvre pas automatiquement

**Causes possibles:**
- Jupyter n’est pas installé
- Problèmes de configuration du navigateur

**Solutions:**
1. **Installez Jupyter (voir la section Problèmes d’installation ci-dessus).**
2. **Ouvrez les notebooks manuellement.**
   - Copiez l’URL depuis le terminal (par ex., `http://localhost:8888/?token=...`) et collez-la dans votre navigateur.

### 7. Le noyau plante ou se bloque

**Contexte:** Les noyaux des notebooks peuvent planter en raison de limites de ressources ou d’erreurs de code.

**Symptômes:**
- Le noyau s’arrête ou redémarre à plusieurs reprises
- Erreurs de mémoire insuffisante

**Causes possibles:**
- Jeux de données volumineux
- Code ou paquets incompatibles

**Solutions:**
1. **Redémarrez le noyau.**  
   Utilisez le bouton « Redémarrer le noyau » dans Jupyter.
2. **Vérifiez l’utilisation de la mémoire.**  
   Fermez les applications inutilisées.
3. **Exécutez les notebooks sur des plateformes cloud.**  
   Utilisez [Google Colab](https://colab.research.google.com/) ou les notebooks de [Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problèmes de performances

### 8. Les notebooks s’exécutent lentement

**Contexte:** Certaines tâches d’IA nécessitent beaucoup de mémoire et de puissance processeur.

**Symptômes:**
- Exécution lente
- Ventilateur de l’ordinateur portable qui tourne bruyamment

**Causes possibles:**
- Jeux de données ou modèles volumineux
- Ressources système limitées

**Solutions:**
1. **Utilisez une plateforme cloud.**
   - Importez le notebook dans Colab ou exécutez-le dans les notebooks Azure Machine Learning.
2. **Réduisez la taille du jeu de données.**
   - Utilisez des données d’exemple pour vous entraîner.
3. **Fermez les programmes inutiles.**
   - Libérez de la mémoire vive.

### 9. Un notebook TensorFlow semble bloqué lors d’une convolution

**Contexte:** TensorFlow peut utiliser la bibliothèque oneDNN d’Intel pour accélérer certaines opérations sur processeur. Cette fonctionnalité est activée par défaut et TensorFlow affiche une ligne commençant par `oneDNN custom operations are on` au démarrage.

**Symptômes:**
- Une cellule qui exécute un réseau convolutif sur le processeur, par exemple la première prédiction de VGG16 dans le `AdversarialCat_TF` notebook de la leçon sur l’apprentissage par transfert, s’exécute pendant plusieurs minutes alors qu’un ou deux cœurs du processeur sont occupés
- La même cellule se termine en quelques secondes sur un autre ordinateur

**Causes possibles:**
- Sur le seul ordinateur Windows où nous avons effectué des mesures, TensorFlow 2.22.0 a mis 281 secondes pour la première prédiction de VGG16 avec le paramètre par défaut, et 0,5 seconde avec oneDNN désactivé. Nous ne savons pas quels processeurs et quelles versions de TensorFlow sont concernés ; considérez donc cette solution comme une piste à essayer, et non comme une règle.
- Un premier import lent ou un modèle encore en cours de téléchargement. Il s’agit d’un autre problème : attendez d’abord la fin du téléchargement.

**Solutions:**
1. **Arrêtez le notebook et redémarrez le noyau.**
2. **Désactivez oneDNN avant l’importation de TensorFlow.** Placez ces lignes dans la première cellule, avant le premier `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Si TensorFlow a déjà été importé dans ce noyau, redémarrez d’abord le noyau, car ce paramètre n’est lu qu’une seule fois.
3. **Ne changez rien si vos notebooks s’exécutent à une vitesse normale.** Les deux paramètres exécutent les calculs dans un ordre différent ; les nombres affichés peuvent donc légèrement varier.

---

## Problèmes du site Web du manuel

### 10. Un chapitre ne se charge pas

**Contexte:** Le manuel en ligne présente les leçons et les chapitres.

**Symptômes:**
- Un chapitre (par ex., Transformers/BERT) est manquant ou ne s’ouvre pas

**Problème connu:**  
- [Problème #303](https://github.com/microsoft/AI-For-Beginners/issues/303): « 18 Transformers. BERT. ne peut pas être ouvert sur le site Web du manuel. » Le problème est causé par une erreur dans le nom de fichier (`READMEtransformers.md` au lieu de `README.md`).

**Solutions:**
1. **Vérifiez les erreurs de renommage des fichiers.**  
   Si vous contribuez au projet, assurez-vous que les fichiers de chapitre sont nommés `README.md`.
2. **Signalez les fichiers manquants.**  
   Ouvrez un problème GitHub en indiquant le nom du chapitre et les détails de l’erreur.

---

## Problèmes liés aux contributions

### 11. Une PR n’est pas acceptée ou les compilations échouent

**Contexte:** Les contributions doivent réussir les tests et respecter les consignes.

**Symptômes:**
- Demande de tirage rejetée
- Erreurs du pipeline/CI/CD

**Causes possibles:**
- Échec des tests
- Non-respect des normes de codage

**Solutions:**
1. **Lisez les consignes de contribution.**
   - Suivez les consignes du dépôt dans [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Exécutez les tests localement avant de pousser vos modifications.**
3. **Vérifiez les règles de lint ou les exigences de formatage.**

---

## FAQ

### Où trouver de l’aide pour des modules spécifiques ?
- Chaque module a généralement son propre README. Commencez par le consulter pour obtenir des conseils de configuration et d’utilisation.

### Comment signaler un bogue ou demander une fonctionnalité ?
- [Ouvrez un problème GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) en fournissant une description claire et les étapes pour reproduire le problème.

### Puis-je demander de l’aide si mon problème ne figure pas dans la liste ?
- Oui! Recherchez d’abord parmi les problèmes existants. Si vous ne trouvez pas le vôtre, créez-en un nouveau.

---

## Obtenir de l’aide

- **Consultez les problèmes:** [Problèmes GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Posez vos questions:** Utilisez les discussions GitHub ou ouvrez un problème.
- **Communauté:** Consultez les liens du dépôt pour accéder aux options de discussion/sur le forum.

---

_Dernière mise à jour : 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->