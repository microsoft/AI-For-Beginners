# AGENTS.md

## Présentation du projet

AI for Beginners est un programme complet de 12 semaines et 24 leçons couvrant les fondamentaux de l’intelligence artificielle. Ce dépôt pédagogique propose des leçons pratiques avec des notebooks Jupyter, des quiz et des travaux pratiques. Le programme couvre :

- IA symbolique avec représentation des connaissances et systèmes experts
- Réseaux neuronaux et apprentissage profond avec TensorFlow et PyTorch
- Techniques et architectures de vision par ordinateur
- Traitement automatique du langage naturel (TALN) y compris les transformeurs et BERT
- Sujets spécialisés : algorithmes génétiques, apprentissage par renforcement, systèmes multi-agents
- Éthique de l’IA et principes d’IA responsable

**Technologies clés:** Python 3, notebooks Jupyter, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (pour l’application de quiz)

**Architecture:** Dépôt de contenu pédagogique avec des notebooks Jupyter organisés par domaines thématiques, complété par une application de quiz basée sur Vue.js et une prise en charge étendue de plusieurs langues.

## Commandes de configuration

### Environnement de développement principal (Python/Jupyter)

Le programme est conçu pour être utilisé avec Python et les notebooks Jupyter. L’approche recommandée consiste à utiliser miniconda :

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### Alternative : utiliser un devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Configuration de l’application de quiz

L’application de quiz est une application Vue.js distincte située dans `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Flux de travail de développement

### Utilisation des notebooks Jupyter

1. **Développement local:**
   - Activez l’environnement conda : `conda activate ai4beg`
   - Démarrez Jupyter : `jupyter notebook` ou `jupyter lab`
   - Accédez aux dossiers des leçons et ouvrez les `.ipynb` fichiers
   - Exécutez les cellules de manière interactive pour suivre les leçons

2. **VS Code avec l’extension Python:**
   - Ouvrez le dépôt dans VS Code
   - Installez l’extension Python
   - VS Code détecte automatiquement l’environnement conda et l’utilise
   - Ouvrez les `.ipynb` fichiers directement dans VS Code

3. **Développement dans le cloud:**
   - **GitHub Codespaces:** Cliquez sur « Code » → « Codespaces » → « Create codespace on main »
   - **Binder:** Utilisez le badge Binder dans le README pour démarrer dans le navigateur
   - Remarque : Binder dispose de ressources limitées et certaines restrictions s’appliquent à l’accès au Web

### Prise en charge du GPU pour les leçons avancées

Les leçons ultérieures tirent grandement parti de l’accélération par GPU :

- **Azure Data Science VM:** Utilisez des machines virtuelles de la série NC avec prise en charge du GPU
- **Azure Machine Learning:** Utilisez les fonctionnalités des notebooks avec des ressources de calcul GPU
- **Google Colab:** Téléversez les notebooks individuellement (offre une prise en charge gratuite du GPU)

### Développement de l’application de quiz

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Instructions de test

Il s’agit d’un dépôt pédagogique axé sur le contenu d’apprentissage plutôt que sur les tests logiciels. Il n’y a pas de suite de tests traditionnelle.

### Approches de validation :

1. **Notebooks Jupyter:** Exécutez les cellules dans l’ordre pour vérifier le bon fonctionnement des exemples de code
2. **Tests de l’application de quiz:** Tests manuels via le serveur de développement
3. **Validation des traductions:** Vérifiez le contenu traduit dans le `translations/` dossier
4. **Analyse statique de l’application de quiz:** `npm run lint` dans `etc/quiz-app/`

### Exécution des exemples de code :

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Style de code

### Style de code Python

- Conventions Python standard pour le code pédagogique
- Code clair et lisible, privilégiant l’apprentissage à l’optimisation
- Commentaires expliquant les concepts clés
- Adapté aux notebooks Jupyter : les cellules doivent être autonomes dans la mesure du possible
- Aucune exigence stricte en matière d’analyse statique pour le contenu des leçons

### JavaScript/Vue.js (Application de quiz)

- Configuration ESLint dans `etc/quiz-app/eslint.config.js`
- Exécutez `npm run lint` pour vérifier les problèmes ou `npm run lint -- --fix` pour appliquer les corrections
- Conventions de l’API Options de Vue 3 avec Vite et Node.js 24 LTS
- Architecture basée sur des composants

### Organisation des fichiers

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## Compilation et déploiement

### Contenu Jupyter

Aucun processus de compilation n’est nécessaire : les notebooks Jupyter sont exécutés directement.

### Application de quiz

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### Site de documentation

Le dépôt utilise Docsify pour la documentation :
- `index.html` sert de point d’entrée
- Aucune compilation nécessaire : le site est servi directement via GitHub Pages
- Accédez au site à l’adresse : https://microsoft.github.io/AI-For-Beginners/

## Consignes de contribution

### Processus de demande de tirage (pull request)

1. **Format du titre:** Titres clairs et descriptifs indiquant la nature de la modification
2. **Exigence CLA:** Le CLA de Microsoft doit être signé (vérification automatisée)
3. **Consignes relatives au contenu:**
   - Conservez une approche pédagogique, adaptée aux débutants
   - Testez tous les exemples de code dans les notebooks
   - Vérifiez que les notebooks s’exécutent de bout en bout
   - Mettez à jour les traductions si vous modifiez le contenu anglais
4. **Modifications de l’application de quiz:** Exécutez `npm run lint` avant de valider vos modifications

### Contributions aux traductions

- Les traductions sont automatisées via GitHub Actions à l’aide de co-op-translator
- Les traductions manuelles se trouvent dans `translations/<language-code>/`
- Les traductions de l’application de quiz se trouvent dans `etc/quiz-app/src/assets/translations/`
- Langues prises en charge : plus de 40 langues (consultez le README pour obtenir la liste complète)

### Domaines de contribution actifs

Consultez `etc/CONTRIBUTING.md` pour connaître les besoins actuels :
- Sections sur l’apprentissage profond par renforcement
- Améliorations de la détection d’objets
- Exemples de reconnaissance d’entités nommées
- Exemples d’entraînement personnalisé d’embeddings

## Configuration de l’environnement

### Dépendances requises

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### Variables d’environnement

Aucune variable d’environnement particulière n’est requise pour une utilisation de base.

Pour les déploiements Azure (de l’application de quiz):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (défini automatiquement par Azure)

## Débogage et dépannage

### Problèmes courants

**Problème:** Échec de la création de l’environnement conda
- **Solution:** Mettez d’abord conda à jour : `conda update conda -y`
- Vérifiez que l’espace disque est suffisant (50 Go recommandés)

**Problème:** Noyau Jupyter introuvable
- **Solution:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problème:** GPU non détecté dans les notebooks
- **Solution:** 
  - Vérifiez l’installation de CUDA : `nvidia-smi`
  - Vérifiez le GPU de PyTorch : `python -c "import torch; print(torch.cuda.is_available())"`
  - Vérifiez le GPU de TensorFlow : `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problème:** L’application de quiz ne démarre pas
- **Solution:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problème:** Binder expire ou bloque les téléchargements
- **Solution:** Utilisez GitHub Codespaces ou une configuration locale pour bénéficier d’un meilleur accès aux ressources

### Problèmes de mémoire

Certaines leçons nécessitent une quantité importante de RAM (8 Go ou plus recommandés):
- Utilisez des machines virtuelles dans le cloud pour les leçons gourmandes en ressources
- Fermez les autres applications pendant l’entraînement des modèles
- Réduisez la taille des lots dans les notebooks si la mémoire vient à manquer

## Remarques supplémentaires

### Pour les responsables de cours

- Consultez `lessons/0-course-setup/for-teachers.md` pour obtenir des conseils pédagogiques
- Les leçons sont autonomes et peuvent être enseignées dans l’ordre ou choisies individuellement
- Durée estimée : 12 semaines à raison de 2 leçons par semaine

### Ressources cloud

- **Azure for Students:** Des crédits gratuits sont disponibles pour les étudiants
- **Microsoft Learn:** Parcours d’apprentissage complémentaires référencés tout au long du contenu
- **Binder:** Gratuit, mais avec des ressources limitées et certaines restrictions réseau

### Options d’exécution du code

1. **En local (Recommandé):** Contrôle total, performances optimales et prise en charge du GPU
2. **GitHub Codespaces:** VS Code dans le cloud, pratique pour un accès rapide
3. **Binder:** Jupyter dans le navigateur, gratuit mais limité
4. **Azure ML Notebooks:** Solution d’entreprise avec prise en charge du GPU
5. **Google Colab:** Téléversement individuel des notebooks, avec une formule gratuite donnant accès au GPU

### Utilisation des notebooks

- Les notebooks sont conçus pour être exécutés cellule par cellule à des fins d’apprentissage
- De nombreux notebooks téléchargent les jeux de données lors de la première exécution (cela peut prendre du temps)
- Certains modèles nécessitent un GPU pour obtenir des temps d’entraînement raisonnables
- Des modèles préentraînés sont utilisés lorsque c’est possible afin de réduire les besoins en calcul

### Considérations relatives aux performances

- Les leçons ultérieures de vision par ordinateur (CNN, GAN) tirent parti du GPU
- Les leçons sur les transformeurs en TALN peuvent nécessiter une quantité importante de RAM
- L’entraînement à partir de zéro est instructif, mais prend beaucoup de temps
- Les exemples d’apprentissage par transfert réduisent la durée d’entraînement

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->