# AGENTS.md

## Επισκόπηση έργου

Το AI for Beginners είναι ένα ολοκληρωμένο πρόγραμμα σπουδών 12 εβδομάδων και 24 μαθημάτων, που καλύπτει τις θεμελιώδεις αρχές της Τεχνητής Νοημοσύνης. Αυτό το εκπαιδευτικό αποθετήριο περιλαμβάνει πρακτικά μαθήματα με Jupyter Notebooks, κουίζ και εργαστήρια. Το πρόγραμμα σπουδών καλύπτει:

- Συμβολική ΤΝ με αναπαράσταση γνώσης και έμπειρα συστήματα
- Νευρωνικά δίκτυα και βαθιά μάθηση με TensorFlow και PyTorch
- Τεχνικές και αρχιτεκτονικές υπολογιστικής όρασης
- Επεξεργασία φυσικής γλώσσας (ΕΦΓ) συμπεριλαμβανομένων των transformers και του BERT
- Εξειδικευμένα θέματα: γενετικοί αλγόριθμοι, ενισχυτική μάθηση, συστήματα πολλαπλών πρακτόρων
- Ηθική της ΤΝ και αρχές υπεύθυνης ΤΝ

**Βασικές τεχνολογίες:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (για την εφαρμογή κουίζ)

**Αρχιτεκτονική:** Αποθετήριο εκπαιδευτικού περιεχομένου με Jupyter Notebooks οργανωμένα ανά θεματική ενότητα, συμπληρωμένο από μια εφαρμογή κουίζ βασισμένη στο Vue.js και εκτεταμένη υποστήριξη πολλών γλωσσών.

## Εντολές εγκατάστασης

### Κύριο περιβάλλον ανάπτυξης (Python/Jupyter)

Το πρόγραμμα σπουδών είναι σχεδιασμένο για εκτέλεση με Python και Jupyter Notebooks. Η προτεινόμενη προσέγγιση είναι η χρήση του miniconda:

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

### Εναλλακτικά: χρήση devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Ρύθμιση εφαρμογής κουίζ

Η εφαρμογή κουίζ είναι μια ξεχωριστή εφαρμογή Vue.js που βρίσκεται στο `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Ροή εργασίας ανάπτυξης

### Εργασία με Jupyter Notebooks

1. **Τοπική ανάπτυξη:**
   - Ενεργοποιήστε το περιβάλλον conda: `conda activate ai4beg`
   - Εκκινήστε το Jupyter: `jupyter notebook` ή `jupyter lab`
   - Μεταβείτε στους φακέλους των μαθημάτων και ανοίξτε τα `.ipynb` αρχεία
   - Εκτελέστε διαδραστικά τα κελιά για να παρακολουθήσετε τα μαθήματα

2. **VS Code με επέκταση Python:**
   - Ανοίξτε το αποθετήριο στο VS Code
   - Εγκαταστήστε την επέκταση Python
   - Το VS Code εντοπίζει και χρησιμοποιεί αυτόματα το περιβάλλον conda
   - Ανοίξτε τα `.ipynb` αρχεία απευθείας στο VS Code

3. **Ανάπτυξη στο cloud:**
   - **GitHub Codespaces:** Κάντε κλικ στα «Code» → «Codespaces» → «Create codespace on main»
   - **Binder:** Χρησιμοποιήστε το σήμα Binder στο README για εκκίνηση στο πρόγραμμα περιήγησης
   - Σημείωση: Το Binder έχει περιορισμένους πόρους και ορισμένους περιορισμούς πρόσβασης στον ιστό

### Υποστήριξη GPU για προχωρημένα μαθήματα

Τα επόμενα μαθήματα ωφελούνται σημαντικά από την επιτάχυνση GPU:

- **Azure Data Science VM:** Χρησιμοποιήστε εικονικές μηχανές σειράς NC με υποστήριξη GPU
- **Azure Machine Learning:** Χρησιμοποιήστε δυνατότητες notebook με υπολογιστικούς πόρους GPU
- **Google Colab:** Ανεβάστε τα notebooks ξεχωριστά (παρέχει δωρεάν υποστήριξη GPU)

### Ανάπτυξη εφαρμογής κουίζ

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Οδηγίες δοκιμών

Πρόκειται για εκπαιδευτικό αποθετήριο με έμφαση στο μαθησιακό περιεχόμενο και όχι στις δοκιμές λογισμικού. Δεν υπάρχει παραδοσιακή σουίτα δοκιμών.

### Προσεγγίσεις επικύρωσης:

1. **Jupyter Notebooks:** Εκτελέστε τα κελιά διαδοχικά για να επαληθεύσετε ότι τα παραδείγματα κώδικα λειτουργούν
2. **Δοκιμές εφαρμογής κουίζ:** Μη αυτόματες δοκιμές μέσω διακομιστή ανάπτυξης
3. **Επικύρωση μετάφρασης:** Ελέγξτε το μεταφρασμένο περιεχόμενο στον φάκελο `translations/` φάκελο
4. **Έλεγχος linting της εφαρμογής κουίζ:** `npm run lint` στο `etc/quiz-app/`

### Εκτέλεση παραδειγμάτων κώδικα:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Στυλ κώδικα

### Στυλ κώδικα Python

- Τυπικές συμβάσεις Python για εκπαιδευτικό κώδικα
- Σαφής, ευανάγνωστος κώδικας με προτεραιότητα στη μάθηση έναντι της βελτιστοποίησης
- Σχόλια που εξηγούν βασικές έννοιες
- Κατάλληλο για Jupyter Notebook: τα κελιά πρέπει να είναι αυτοτελή όπου είναι δυνατόν
- Δεν υπάρχουν αυστηρές απαιτήσεις linting για το περιεχόμενο των μαθημάτων

### JavaScript/Vue.js (Εφαρμογή κουίζ)

- Ρύθμιση ESLint στο `etc/quiz-app/eslint.config.js`
- Εκτελέστε `npm run lint` για να ελέγξετε για προβλήματα ή `npm run lint -- --fix` για να εφαρμόσετε διορθώσεις
- Συμβάσεις Vue 3 Options API με Vite και Node.js 24 LTS
- Αρχιτεκτονική βασισμένη σε στοιχεία

### Οργάνωση αρχείων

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

## Δημιουργία και ανάπτυξη

### Περιεχόμενο Jupyter

Δεν απαιτείται διαδικασία δημιουργίας — τα Jupyter Notebooks εκτελούνται απευθείας.

### Εφαρμογή κουίζ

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

### Ιστότοπος τεκμηρίωσης

Το αποθετήριο χρησιμοποιεί το Docsify για την τεκμηρίωση:
- `index.html` λειτουργεί ως σημείο εισόδου
- Δεν απαιτείται δημιουργία — παρέχεται απευθείας μέσω GitHub Pages
- Πρόσβαση στη διεύθυνση: https://microsoft.github.io/AI-For-Beginners/

## Οδηγίες συνεισφοράς

### Διαδικασία αιτήματος αλλαγής (Pull Request)

1. **Μορφή τίτλου:** Σαφείς, περιγραφικοί τίτλοι που περιγράφουν την αλλαγή
2. **Απαίτηση CLA:** Πρέπει να υπογραφεί το Microsoft CLA (αυτόματος έλεγχος)
3. **Οδηγίες περιεχομένου:**
   - Διατηρήστε τον εκπαιδευτικό προσανατολισμό και μια προσέγγιση φιλική προς αρχάριους
   - Δοκιμάστε όλα τα παραδείγματα κώδικα στα notebooks
   - Βεβαιωθείτε ότι τα notebooks εκτελούνται από την αρχή έως το τέλος
   - Ενημερώστε τις μεταφράσεις αν τροποποιείτε αγγλικό περιεχόμενο
4. **Αλλαγές στην εφαρμογή κουίζ:** Εκτελέστε `npm run lint` πριν από την υποβολή της αλλαγής

### Συνεισφορές σε μεταφράσεις

- Οι μεταφράσεις αυτοματοποιούνται μέσω του GitHub Actions με χρήση του co-op-translator
- Οι μη αυτόματες μεταφράσεις τοποθετούνται στο `translations/<language-code>/`
- Οι μεταφράσεις κουίζ στο `etc/quiz-app/src/assets/translations/`
- Υποστηριζόμενες γλώσσες: περισσότερες από 40 (δείτε την πλήρη λίστα στο README)

### Ενεργοί τομείς συνεισφοράς

Δείτε το `etc/CONTRIBUTING.md` για τρέχουσες ανάγκες:
- Ενότητες βαθιάς ενισχυτικής μάθησης
- Βελτιώσεις στην ανίχνευση αντικειμένων
- Παραδείγματα αναγνώρισης οντοτήτων με ονομασία
- Δείγματα εκπαίδευσης προσαρμοσμένων ενσωματώσεων

## Ρύθμιση περιβάλλοντος

### Απαιτούμενες εξαρτήσεις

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

### Μεταβλητές περιβάλλοντος

Δεν απαιτούνται ειδικές μεταβλητές περιβάλλοντος για βασική χρήση.

Για αναπτύξεις στο Azure (εφαρμογή κουίζ):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (ορίζεται αυτόματα από το Azure)

## Εντοπισμός σφαλμάτων και αντιμετώπιση προβλημάτων

### Συνήθη προβλήματα

**Πρόβλημα:** Αποτυχία δημιουργίας περιβάλλοντος conda
- **Λύση:** Ενημερώστε πρώτα το conda: `conda update conda -y`
- Βεβαιωθείτε ότι υπάρχει αρκετός χώρος στον δίσκο (Συνιστώνται 50 GB)

**Πρόβλημα:** Δεν βρέθηκε ο πυρήνας του Jupyter
- **Λύση:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Πρόβλημα:** Δεν εντοπίζεται GPU στα notebooks
- **Λύση:** 
  - Επαληθεύστε την εγκατάσταση του CUDA: `nvidia-smi`
  - Ελέγξτε την GPU του PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Ελέγξτε την GPU του TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Πρόβλημα:** Η εφαρμογή κουίζ δεν ξεκινά
- **Λύση:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Πρόβλημα:** Το Binder παρουσιάζει χρονικό όριο ή αποκλείει λήψεις
- **Λύση:** Χρησιμοποιήστε το GitHub Codespaces ή την τοπική εγκατάσταση για καλύτερη πρόσβαση σε πόρους

### Προβλήματα μνήμης

Ορισμένα μαθήματα απαιτούν σημαντική ποσότητα RAM (Συνιστώνται τουλάχιστον 8 GB):
- Χρησιμοποιήστε εικονικές μηχανές cloud για μαθήματα με υψηλές απαιτήσεις πόρων
- Κλείστε άλλες εφαρμογές κατά την εκπαίδευση μοντέλων
- Μειώστε τα μεγέθη παρτίδας στα notebooks αν εξαντλείται η μνήμη

## Πρόσθετες σημειώσεις

### Για εκπαιδευτές μαθημάτων

- Δείτε το `lessons/0-course-setup/for-teachers.md` για οδηγίες διδασκαλίας
- Τα μαθήματα είναι αυτοτελή και μπορούν να διδαχθούν διαδοχικά ή να επιλεγούν μεμονωμένα
- Εκτιμώμενη διάρκεια: 12 εβδομάδες με 2 μαθήματα την εβδομάδα

### Πόροι cloud

- **Azure for Students:** Δωρεάν πιστώσεις διαθέσιμες για φοιτητές
- **Microsoft Learn:** Συμπληρωματικές μαθησιακές διαδρομές με συνδέσμους σε όλο το υλικό
- **Binder:** Δωρεάν, αλλά με περιορισμένους πόρους και ορισμένους περιορισμούς δικτύου

### Επιλογές εκτέλεσης κώδικα

1. **Τοπικά (Συνιστάται):** Πλήρης έλεγχος, βέλτιστη απόδοση, υποστήριξη GPU
2. **GitHub Codespaces:** VS Code στο cloud, κατάλληλο για γρήγορη πρόσβαση
3. **Binder:** Jupyter μέσω προγράμματος περιήγησης, δωρεάν αλλά με περιορισμούς
4. **Azure ML Notebooks:** Επιλογή για επιχειρήσεις με υποστήριξη GPU
5. **Google Colab:** Ανεβάστε τα notebooks ξεχωριστά· διατίθεται δωρεάν επίπεδο GPU

### Εργασία με notebooks

- Τα notebooks είναι σχεδιασμένα για εκτέλεση κελί προς κελί, με στόχο τη μάθηση
- Πολλά notebooks πραγματοποιούν λήψη συνόλων δεδομένων κατά την πρώτη εκτέλεση (ενδέχεται να χρειαστεί χρόνος)
- Ορισμένα μοντέλα απαιτούν GPU για εύλογους χρόνους εκπαίδευσης
- Όπου είναι δυνατόν, χρησιμοποιούνται προεκπαιδευμένα μοντέλα για μείωση των απαιτούμενων υπολογιστικών πόρων

### Θέματα απόδοσης

- Τα επόμενα μαθήματα υπολογιστικής όρασης (CNN, GAN) ωφελούνται από GPU
- Τα μαθήματα NLP με transformers ενδέχεται να απαιτούν σημαντική ποσότητα RAM
- Η εκπαίδευση από την αρχή είναι εκπαιδευτική, αλλά χρονοβόρα
- Τα παραδείγματα μεταφοράς μάθησης ελαχιστοποιούν τον χρόνο εκπαίδευσης

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->