# AGENTS.md

## Pregled projekta

AI for Beginners sveobuhvatan je 12-tjedni kurikulum s 24 lekcije koji obuhvaća osnove umjetne inteligencije. Ovo obrazovno spremište uključuje praktične lekcije s pomoću Jupyter Notebooks, kvizova i praktičnih laboratorijskih vježbi. Kurikulum obuhvaća:

- Simbolički AI s predstavljanjem znanja i ekspertnim sustavima
- Neuronske mreže i duboko učenje uz TensorFlow i PyTorch
- Tehnike i arhitekture računalnog vida
- Obrada prirodnog jezika (NLP) uključujući transformatore i BERT
- Specijalizirane teme: genetski algoritmi, učenje potkrepljivanjem, viš agentni sustavi
- Etika umjetne inteligencije i načela odgovorne umjetne inteligencije

**Ključne tehnologije:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (za aplikaciju za kvizove)

**Arhitektura:** Obrazovno spremište sadržaja s bilježnicama Jupyter organiziranima po tematskim područjima, uz aplikaciju za kvizove temeljenu na Vue.jsu i opsežnu podršku za više jezika.

## Naredbe za postavljanje

### Primarno razvojno okruženje (Python/Jupyter)

Kurikulum je osmišljen za rad s Pythonom i bilježnicama Jupyter. Preporučuje se korištenje miniconda:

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

### Alternativa: korištenje devcontainera

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Postavljanje aplikacije za kvizove

Aplikacija za kvizove zasebna je aplikacija Vue.js koja se nalazi u `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Tijek rada u razvoju

### Rad s bilježnicama Jupyter

1. **Lokalni razvoj:**
   - Aktivirajte conda okruženje: `conda activate ai4beg`
   - Pokrenite Jupyter: `jupyter notebook` ili `jupyter lab`
   - Otvorite mape s lekcijama i otvorite `.ipynb` datoteke
   - Pokrećite ćelije interaktivno kako biste pratili lekcije

2. **VS Code s proširenjem za Python:**
   - Otvorite spremište u VS Codeu
   - Instalirajte proširenje za Python
   - VS Code automatski prepoznaje conda okruženje i koristi ga
   - Otvorite `.ipynb` datoteke izravno u VS Codeu

3. **Razvoj u oblaku:**
   - **GitHub Codespaces:** Kliknite „Code” → „Codespaces” → „Create codespace on main”
   - **Binder:** Upotrijebite značku Binder u README-u za pokretanje u pregledniku
   - Napomena: Binder ima ograničene resurse i određena ograničenja pristupa webu

### Podrška za GPU za napredne lekcije

Naprednije lekcije znatno koriste ubrzanje GPU-om:

- **Azure Data Science VM:** Koristite virtualne strojeve serije NC s podrškom za GPU
- **Azure Machine Learning:** Koristite značajke bilježnica uz računalne resurse GPU-a
- **Google Colab:** Prenesite bilježnice pojedinačno (nudi besplatnu podršku za GPU)

### Razvoj aplikacije za kvizove

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Upute za testiranje

Ovo je obrazovno spremište usmjereno na sadržaj za učenje, a ne na testiranje softvera. Nema uobičajenog skupa testova.

### Pristupi provjeri:

1. **Bilježnice Jupyter:** Izvršite ćelije redom kako biste provjerili rade li primjeri koda
2. **Testiranje aplikacije za kvizove:** Ručno testiranje putem razvojnog poslužitelja
3. **Provjera prijevoda:** Provjerite prevedeni sadržaj u mapi `translations/` mapi
4. **Linting aplikacije za kvizove:** `npm run lint` u `etc/quiz-app/`

### Pokretanje primjera koda:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Stil koda

### Stil koda za Python

- Uobičajene konvencije za Python u obrazovnom kodu
- Jasan i čitljiv kod koji daje prednost učenju u odnosu na optimizaciju
- Komentari koji objašnjavaju ključne pojmove
- Prikladno za bilježnice Jupyter: ćelije bi trebale biti samostalne kad god je to moguće
- Za sadržaj lekcija nema strogih zahtjeva za linting

### JavaScript/Vue.js (Aplikacija za kvizove)

- Konfiguracija ESLint-a u `etc/quiz-app/eslint.config.js`
- Pokrenite `npm run lint` kako biste provjerili ima li problema ili `npm run lint -- --fix` kako biste primijenili ispravke
- Konvencije za Vue 3 Options API uz Vite i Node.js 24 LTS
- Arhitektura temeljena na komponentama

### Organizacija datoteka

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

## Izrada i implementacija

### Sadržaj Jupytera

Nije potreban postupak izrade – bilježnice Jupyter izvršavaju se izravno.

### Aplikacija za kvizove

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

### Dokumentacijska stranica

Spremište koristi Docsify za dokumentaciju:
- `index.html` služi kao ulazna točka
- Izrada nije potrebna – poslužuje se izravno putem GitHub Pagesa
- Pristupite na: https://microsoft.github.io/AI-For-Beginners/

## Smjernice za doprinos

### Postupak za zahtjeve za povlačenje

1. **Oblik naslova:** Jasni i opisni naslovi koji opisuju promjenu
2. **Uvjet CLA-a:** Potrebno je potpisati Microsoft CLA (automatizirana provjera)
3. **Smjernice za sadržaj:**
   - Zadržite obrazovni fokus i pristup prilagođen početnicima
   - Testirajte sve primjere koda u bilježnicama
   - Provjerite mogu li se bilježnice izvršiti od početka do kraja
   - Ažurirajte prijevode ako mijenjate sadržaj na engleskom jeziku
4. **Promjene aplikacije za kvizove:** Pokrenite `npm run lint` prije predaje promjena

### Doprinosi prijevodima

- Prijevodi se automatiziraju putem GitHub Actionsa pomoću co-op-translatora
- Ručni prijevodi idu u `translations/<language-code>/`
- Prijevodi kvizova nalaze se u `etc/quiz-app/src/assets/translations/`
- Podržani jezici: više od 40 jezika (cjelovit popis potražite u README-u)

### Područja za aktivan doprinos

Pogledajte `etc/CONTRIBUTING.md` za trenutačne potrebe:
- odjeljci o dubokom učenju potkrepljivanjem
- poboljšanja detekcije objekata
- primjeri prepoznavanja imenovanih entiteta
- primjeri prilagođenog uvježbavanja ugradnji

## Konfiguracija okruženja

### Obavezne ovisnosti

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

### Varijable okruženja

Za osnovnu upotrebu nisu potrebne posebne varijable okruženja.

Za implementacije na Azureu (aplikacija za kvizove):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure automatski postavlja)

## Otklanjanje pogrešaka i rješavanje problema

### Uobičajeni problemi

**Problem:** Izrada conda okruženja ne uspijeva
- **Rješenje:** Najprije ažurirajte conda: `conda update conda -y`
- Provjerite ima li dovoljno prostora na disku (Preporučuje se 50 GB)

**Problem:** Jupyter kernel nije pronađen
- **Rješenje:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problem:** GPU nije prepoznat u bilježnicama
- **Rješenje:** 
  - Provjerite instalaciju CUDA-e: `nvidia-smi`
  - Provjerite GPU u PyTorchu: `python -c "import torch; print(torch.cuda.is_available())"`
  - Provjerite GPU u TensorFlowu: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problem:** Aplikacija za kvizove ne pokreće se
- **Rješenje:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problem:** Binder prekida vezu zbog isteka vremena ili blokira preuzimanja
- **Rješenje:** Za bolji pristup resursima koristite GitHub Codespaces ili lokalno postavljanje

### Problemi s memorijom

Za neke su lekcije potrebne znatne količine RAM-a (Preporučuje se najmanje 8 GB):
- Za lekcije koje zahtijevaju mnogo resursa koristite virtualne strojeve u oblaku
- Zatvorite druge aplikacije tijekom treniranja modela
- Smanjite veličinu serija u bilježnicama ako ponestaje memorije

## Dodatne napomene

### Za voditelje tečaja

- Pogledajte `lessons/0-course-setup/for-teachers.md` za upute za podučavanje
- Lekcije su samostalne i mogu se obrađivati redom ili odabrati pojedinačno
- Procijenjeno trajanje: 12 tjedana uz 2 lekcije tjedno

### Resursi u oblaku

- **Azure for Students:** Studentima su dostupni besplatni krediti
- **Microsoft Learn:** Dodatne staze učenja povezane su u cijelom sadržaju
- **Binder:** Besplatni, ali ograničeni resursi i neka mrežna ograničenja

### Mogućnosti izvršavanja koda

1. **Lokalno (Preporučeno):** Potpuna kontrola, najbolje performanse, podrška za GPU
2. **GitHub Codespaces:** VS Code u oblaku, praktičan za brz pristup
3. **Binder:** Jupyter u pregledniku, besplatan, ali ograničen
4. **Azure ML Notebooks:** Poslovna mogućnost s podrškom za GPU
5. **Google Colab:** Mogućnost pojedinačnog prijenosa bilježnica i besplatnog korištenja GPU-a

### Rad s bilježnicama

- Bilježnice su osmišljene za učenje pokretanjem ćeliju po ćeliju
- Mnoge bilježnice preuzimaju skupove podataka pri prvom pokretanju (može potrajati)
- Za neke je modele potreban GPU kako bi vrijeme treniranja bilo prihvatljivo
- Kad god je moguće, koriste se unaprijed uvježbani modeli radi smanjenja računalnih zahtjeva

### Razmatranja performansi

- Kasnije lekcije iz računalnog vida (CNN-ovi, GAN-ovi) imaju koristi od GPU-a
- Lekcije o NLP-u i transformerima mogu zahtijevati mnogo RAM-a
- Učenje od nule korisno je za obrazovanje, ali oduzima mnogo vremena
- Primjeri prijenosnog učenja skraćuju vrijeme treniranja

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->