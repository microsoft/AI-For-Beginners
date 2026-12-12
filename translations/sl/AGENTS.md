# AGENTS.md

## Pregled projekta

AI for Beginners je obsežen 12-tedenski učni načrt s 24 lekcijami, ki zajema osnove umetne inteligence. To izobraževalno skladišče vključuje praktične lekcije z zvezki Jupyter, kvizi in praktičnimi vajami. Učni načrt zajema:

- Simbolno umetno inteligenco s predstavitvijo znanja in ekspertnimi sistemi
- Nevronske mreže in globoko učenje s TensorFlow in PyTorch
- Tehnike in arhitekture računalniškega vida
- Obdelavo naravnega jezika (NLP) vključno s transformatorji in BERT
- Specializirane teme: genetski algoritmi, spodbujevalno učenje, večagentski sistemi
- Etiko umetne inteligence in načela odgovorne umetne inteligence

**Ključne tehnologije:** Python 3, zvezki Jupyter, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (za aplikacijo za kvize)

**Arhitektura:** Skladišče izobraževalnih vsebin z zvezki Jupyter, organiziranimi po tematskih področjih, ki ga dopolnjujeta aplikacija za kvize, zasnovana z Vue.js, in obsežna podpora za več jezikov.

## Ukazi za nastavitev

### Primarno razvojno okolje (Python/Jupyter)

Učni načrt je zasnovan za uporabo s Pythonom in zvezki Jupyter. Priporočamo uporabo miniconda:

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

### Druga možnost: uporaba devcontainerja

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Nastavitev aplikacije za kvize

Aplikacija za kvize je ločena aplikacija Vue.js, ki se nahaja v `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Potek razvoja

### Delo z zvezki Jupyter

1. **Lokalni razvoj:**
   - Aktivirajte okolje conda: `conda activate ai4beg`
   - Zaženite Jupyter: `jupyter notebook` ali `jupyter lab`
   - Pomaknite se do map z lekcijami in odprite `.ipynb` datoteke
   - Za spremljanje lekcij interaktivno izvajajte celice

2. **VS Code z razširitvijo Python:**
   - Odprite skladišče v VS Code
   - Namestite razširitev Python
   - VS Code samodejno zazna okolje conda in ga uporabi
   - Odprite `.ipynb` datoteke neposredno v VS Code

3. **Razvoj v oblaku:**
   - **GitHub Codespaces:** Kliknite »Code« → »Codespaces« → »Create codespace on main«
   - **Binder:** Uporabite značko Binder v datoteki README za zagon v brskalniku
   - Opomba: Binder ima omejene vire in nekatere omejitve dostopa do spleta

### Podpora za GPU pri naprednih lekcijah

Naprednejšim lekcijam bistveno koristi pospeševanje z GPU:

- **Azure Data Science VM:** Uporabite navidezne računalnike serije NC s podporo za GPU
- **Azure Machine Learning:** Uporabite funkcije zvezkov z računsko zmogljivostjo GPU
- **Google Colab:** Zvezke naložite posamično (ponuja brezplačno podporo za GPU)

### Razvoj aplikacije za kvize

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Navodila za testiranje

To izobraževalno skladišče je osredotočeno na učno vsebino in ne na testiranje programske opreme. Tradicionalnega nabora testov ni.

### Načini preverjanja:

1. **Zvezki Jupyter:** Zaženite celice po vrsti in preverite, ali primeri kode delujejo
2. **Testiranje aplikacije za kvize:** Ročno testiranje prek razvojnega strežnika
3. **Preverjanje prevodov:** Preverite prevedeno vsebino v mapi `translations/` mapi
4. **Preverjanje sloga kode aplikacije za kvize:** `npm run lint` v `etc/quiz-app/`

### Izvajanje primerov kode:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Slog kode

### Slog kode Python

- Za izobraževalno kodo upoštevajte običajne smernice za Python
- Jasna in berljiva koda, pri kateri ima učenje prednost pred optimizacijo
- Komentarji, ki pojasnjujejo ključne koncepte
- Prilagojeno zvezkom Jupyter: celice naj bodo, kjer je mogoče, samostojne
- Za vsebino lekcij ni strogih zahtev glede preverjanja sloga

### JavaScript/Vue.js (aplikacija za kvize)

- Konfiguracija ESLint v `etc/quiz-app/eslint.config.js`
- Zaženite `npm run lint` za preverjanje težav ali `npm run lint -- --fix` za njihovo odpravo
- Smernice za Vue 3 Options API z Vite in Node.js 24 LTS
- Arhitektura na osnovi komponent

### Organizacija datotek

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

## Gradnja in uvajanje

### Vsebina Jupyter

Postopek gradnje ni potreben – zvezki Jupyter se izvajajo neposredno.

### Aplikacija za kvize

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

### Spletno mesto z dokumentacijo

Skladišče za dokumentacijo uporablja Docsify:
- `index.html` služi kot vstopna točka
- Gradnja ni potrebna – vsebina je neposredno dostopna prek GitHub Pages
- Dostop na: https://microsoft.github.io/AI-For-Beginners/

## Smernice za prispevke

### Postopek za zahteve za združitev

1. **Oblika naslova:** Jasni in opisni naslovi, ki pojasnjujejo spremembo
2. **Zahteva glede CLA:** Microsoft CLA mora biti podpisan (samodejno preverjanje)
3. **Smernice za vsebino:**
   - Ohranite izobraževalno usmeritev in pristop, primeren za začetnike
   - Preizkusite vse primere kode v zvezkih
   - Preverite, ali se zvezki izvedejo od začetka do konca
   - Če spreminjate angleško vsebino, posodobite prevode
4. **Spremembe aplikacije za kvize:** Zaženite `npm run lint` pred potrditvijo sprememb

### Prispevki prevodov

- Prevodi se samodejno ustvarjajo prek GitHub Actions z uporabo co-op-translator
- Ročne prevode dodajte v `translations/<language-code>/`
- Prevode kvizov dodajte v `etc/quiz-app/src/assets/translations/`
- Podprti jeziki: več kot 40 jezikov (celoten seznam je v datoteki README)

### Področja, na katerih trenutno sprejemamo prispevke

Za trenutne potrebe glejte `etc/CONTRIBUTING.md` :
- razdelke o globokem spodbujevalnem učenju
- izboljšave zaznavanja objektov
- primere prepoznavanja imenovanih entitet
- primere učenja vdelav po meri

## Konfiguracija okolja

### Zahtevane odvisnosti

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

### Spremenljivke okolja

Za osnovno uporabo niso potrebne posebne spremenljivke okolja.

Za uvajanja v Azure (aplikacije za kvize):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (jih Azure nastavi samodejno)

## Odpravljanje napak in težav

### Pogoste težave

**Težava:** Ustvarjanje okolja conda ne uspe
- **Rešitev:** Najprej posodobite conda: `conda update conda -y`
- Preverite, ali je na disku dovolj prostora (Priporočeno je 50 GB)

**Težava:** Jedra Jupyter ni mogoče najti
- **Rešitev:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Težava:** GPU v zvezkih ni zaznan
- **Rešitev:** 
  - Preverite namestitev CUDA: `nvidia-smi`
  - Preverite GPU v PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Preverite GPU v TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Težava:** Aplikacije za kvize ni mogoče zagnati
- **Rešitev:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Težava:** Binder prekine povezavo zaradi časovne omejitve ali blokira prenose
- **Rešitev:** Za boljši dostop do virov uporabite GitHub Codespaces ali lokalno namestitev

### Težave s pomnilnikom

Nekatere lekcije zahtevajo precej RAM-a (Priporočeno je vsaj 8 GB):
- Za lekcije, ki zahtevajo veliko virov, uporabite navidezne računalnike v oblaku
- Med učenjem modelov zaprite druge aplikacije
- Če zmanjkuje pomnilnika, zmanjšajte velikost paketov v zvezkih

## Dodatne opombe

### Za predavatelje

- Za navodila za poučevanje glejte `lessons/0-course-setup/for-teachers.md` za navodila za poučevanje
- Lekcije so samostojne in jih je mogoče izvajati po vrsti ali izbrati posamezno
- Predviden čas: 12 tednov, po 2 lekciji na teden

### Viri v oblaku

- **Azure for Students:** Študentom so na voljo brezplačni dobropisi
- **Microsoft Learn:** Povezane dodatne učne poti
- **Binder:** Brezplačni, vendar omejeni viri in nekatere omrežne omejitve

### Možnosti izvajanja kode

1. **Lokalno (Priporočeno):** Popoln nadzor, najboljša zmogljivost, podpora za GPU
2. **GitHub Codespaces:** VS Code v oblaku, primeren za hiter dostop
3. **Binder:** Jupyter v brskalniku, brezplačen, vendar omejen
4. **Azure ML Notebooks:** Možnost za podjetja s podporo za GPU
5. **Google Colab:** Zvezke naložite posamično; na voljo je brezplačna raven uporabe GPU

### Delo z zvezki

- Zvezki so zasnovani za učenje z izvajanjem celice za celico
- Številni zvezki ob prvem zagonu prenesejo nabore podatkov (prenos lahko traja nekaj časa)
- Nekateri modeli za sprejemljivo hitrost učenja zahtevajo GPU
- Kjer je mogoče, uporabljamo predhodno naučene modele, da zmanjšamo potrebne računske vire

### Premisleki glede zmogljivosti

- Poznejšim lekcijam o računalniškem vidu (CNN, GAN) koristi GPU
- Lekcije o transformatorjih za NLP lahko zahtevajo precej RAM-a
- Učenje od začetka je poučno, vendar zamudno
- Primeri prenosa učenja skrajšajo čas učenja

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->