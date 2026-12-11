# AGENTS.md

## A projekt áttekintése

Az AI for Beginners egy átfogó, 12 hetes, 24 leckéből álló tanterv, amely a mesterséges intelligencia alapjait tárgyalja. Ez az oktatási adattár Jupyter Notebookokkal, kvízekkel és gyakorlati laborfeladatokkal segíti a tanulást. A tanterv témái:

- Szimbolikus MI tudásreprezentációval és szakértői rendszerekkel
- Neurális hálózatok és mélytanulás TensorFlow és PyTorch használatával
- Számítógépes látási technikák és architektúrák
- Természetesnyelv-feldolgozás (NLP) beleértve a transzformereket és a BERT-et
- Speciális témák: genetikus algoritmusok, megerősítéses tanulás, többügynökös rendszerek
- MI-etika és felelős MI-alapelvek

**Főbb technológiák:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (a kvízalkalmazáshoz)

**Architektúra:** Oktatási tartalmakat tartalmazó adattár, témakörök szerint rendszerezett Jupyter Notebookokkal, Vue.js-alapú kvízalkalmazással és széles körű többnyelvű támogatással kiegészítve.

## Beállítási parancsok

### Elsődleges fejlesztési környezet (Python/Jupyter)

A tanterv Python és Jupyter Notebookok használatára készült. Az ajánlott megoldás a miniconda használata:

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

### Alternatíva: devcontainer használata

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### A kvízalkalmazás beállítása

A kvízalkalmazás egy különálló Vue.js-alkalmazás, amely itt található: `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Fejlesztési munkafolyamat

### Munka Jupyter Notebookokkal

1. **Helyi fejlesztés:**
   - Aktiváld a conda-környezetet: `conda activate ai4beg`
   - Indítsd el a Jupyt: `jupyter notebook` vagy `jupyter lab`
   - Lépj a lecke mappáiba, és nyisd meg a `.ipynb` fájlokat
   - Futtasd interaktívan a cellákat a leckék követéséhez

2. **VS Code Python-bővítménnyel:**
   - Nyisd meg az adattárat a VS Code-ban
   - Telepítsd a Python-bővítményt
   - A VS Code automatikusan felismeri és használja a conda-környezetet
   - Nyisd meg a `.ipynb` fájlokat közvetlenül a VS Code-ban

3. **Felhőalapú fejlesztés:**
   - **GitHub Codespaces:** Kattints a „Code” → „Codespaces” → „Create codespace on main” lehetőségre
   - **Binder:** A böngészőben való indításhoz használd a README-ben található Binder-jelvényt
   - Megjegyzés: A Binder erőforrásai korlátozottak, és bizonyos webes hozzáférési korlátozásokkal rendelkezik

### GPU-támogatás haladó leckékhez

A későbbi leckék jelentős előnyre tesznek szert a GPU-gyorsításból:

- **Azure Data Science VM:** Használj GPU-támogatással rendelkező NC-sorozatú virtuális gépeket
- **Azure Machine Learning:** Használj GPU-s számítási kapacitást a jegyzetfüzet-funkciókkal
- **Google Colab:** Töltsd fel külön-külön a jegyzetfüzeteket (ingyenes GPU-támogatással rendelkezik)

### A kvízalkalmazás fejlesztése

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Tesztelési útmutató

Ez egy oktatási adattár, amely a tananyagra összpontosít, nem pedig a szoftvertesztelésre. Hagyományos tesztcsomag nincs benne.

### Ellenőrzési módszerek:

1. **Jupyter Notebookok:** Futtasd sorban a cellákat annak ellenőrzéséhez, hogy a kódpéldák működnek-e
2. **A kvízalkalmazás tesztelése:** Manuális tesztelés a fejlesztői kiszolgálón keresztül
3. **A fordítás ellenőrzése:** Ellenőrizd a lefordított tartalmat a `translations/` mappában
4. **A kvízalkalmazás lintelése:** `npm run lint` helyen `etc/quiz-app/`

### Kódpéldák futtatása:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Kódstílus

### Python-kódstílus

- Az oktatási célú kódra vonatkozó szokásos Python-konvenciók
- Világos, olvasható kód, amely a tanulást az optimalizálás elé helyezi
- A fontos fogalmakat magyarázó megjegyzések
- Jupyter Notebookokhoz igazítva: a cellák lehetőség szerint legyenek önállóan futtathatók
- A tananyagtartalomra nincsenek szigorú lintelési követelmények

### JavaScript/Vue.js (kvízalkalmazás)

- ESLint-konfiguráció itt: `etc/quiz-app/eslint.config.js`
- Futtasd a `npm run lint` parancsot a problémák ellenőrzéséhez, vagy a `npm run lint -- --fix` parancsot a javításukhoz
- A Vue 3 Options API konvenciói Vite és Node.js 24 LTS használatával
- Komponensalapú architektúra

### Fájlrendszerezés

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

## Összeállítás és üzembe helyezés

### Jupyter-tartalom

Nincs szükség összeállítási folyamatra – a Jupyter Notebookok közvetlenül futtathatók.

### Kvízalkalmazás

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

### Dokumentációs webhely

Az adattár Docsifyt használ a dokumentációhoz:
- `index.html` belépési pontként szolgál
- Nincs szükség összeállításra – közvetlenül a GitHub Pages szolgálja ki
- Elérhető itt: https://microsoft.github.io/AI-For-Beginners/

## Közreműködési irányelvek

### Pull request folyamata

1. **Címformátum:** Világos, leíró címek, amelyek összefoglalják a módosítást
2. **CLA-követelmény:** A Microsoft CLA-t alá kell írni (automatikus ellenőrzés)
3. **Tartalmi irányelvek:**
   - Őrizd meg az oktatási fókuszt és a kezdőbarát megközelítést
   - Teszteld a jegyzetfüzetekben lévő összes kódpéldát
   - Gondoskodj róla, hogy a jegyzetfüzetek elejétől a végéig lefussanak
   - Az angol tartalom módosításakor frissítsd a fordításokat
4. **A kvízalkalmazás módosításai:** Futtasd a `npm run lint` parancsot a véglegesítés előtt

### Fordítási közreműködések

- A fordításokat automatikusan végzi a GitHub Actions a co-op-translator használatával
- A manuális fordítások helye: `translations/<language-code>/`
- A kvíz fordításainak helye: `etc/quiz-app/src/assets/translations/`
- Támogatott nyelvek: több mint 40 nyelv (A teljes lista a README-ben található)

### Aktuális közreműködési területek

A jelenlegi igényeket lásd itt: `etc/CONTRIBUTING.md` az aktuális igényekhez:
- Mély megerősítéses tanulással foglalkozó részek
- Objektumfelismerés fejlesztései
- Elnevezett entitások felismerésére szolgáló példák
- Egyéni beágyazások betanítására szolgáló minták

## Környezet konfigurálása

### Szükséges függőségek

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

### Környezeti változók

Az alapvető használathoz nincs szükség speciális környezeti változókra.

Azure-telepítések esetén (kvízalkalmazás):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (az Azure automatikusan beállítja)

## Hibakeresés és hibaelhárítás

### Gyakori problémák

**Probléma:** Nem sikerül létrehozni a conda-környezetet
- **Megoldás:** Először frissítsd a condát: `conda update conda -y`
- Győződj meg róla, hogy elegendő lemezterület áll rendelkezésre (Az ajánlott mennyiség 50 GB)

**Probléma:** A Jupyter-kernel nem található
- **Megoldás:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Probléma:** A jegyzetfüzetek nem észlelik a GPU-t
- **Megoldás:** 
  - Ellenőrizd a CUDA telepítését: `nvidia-smi`
  - Ellenőrizd a PyTorch GPU-hozzáférését: `python -c "import torch; print(torch.cuda.is_available())"`
  - Ellenőrizd a TensorFlow GPU-hozzáférését: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Probléma:** A kvízalkalmazás nem indul el
- **Megoldás:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Probléma:** A Binder időtúllépést jelez, vagy blokkolja a letöltéseket
- **Megoldás:** A jobb erőforrás-hozzáférés érdekében használd a GitHub Codespacest vagy a helyi beállítást

### Memóriaproblémák

Egyes leckék jelentős mennyiségű RAM-ot igényelnek (Legalább 8 GB ajánlott):
- Az erőforrás-igényes leckékhez használj felhőalapú virtuális gépeket
- Modellek betanításakor zárd be a többi alkalmazást
- Ha elfogy a memória, csökkentsd a jegyzetfüzetekben a batch méretét

## További megjegyzések

### Oktatóknak

- Lásd a `lessons/0-course-setup/for-teachers.md` az oktatási útmutatásért
- A leckék önállóak; sorban vagy külön-külön is oktathatók
- Becsült időtartam: 12 hét, heti 2 leckével

### Felhőalapú erőforrások

- **Azure for Students:** A diákok számára ingyenes kreditek állnak rendelkezésre
- **Microsoft Learn:** A tananyagban hivatkozott kiegészítő tanulási útvonalak
- **Binder:** Ingyenes, de korlátozott erőforrásokkal és bizonyos hálózati korlátozásokkal

### Kódfuttatási lehetőségek

1. **Helyi (Ajánlott):** Teljes körű irányítás, legjobb teljesítmény, GPU-támogatás
2. **GitHub Codespaces:** Felhőalapú VS Code, gyors hozzáféréshez megfelelő
3. **Binder:** Böngészőalapú Jupyter, ingyenes, de korlátozott
4. **Azure ML Notebooks:** Vállalati megoldás GPU-támogatással
5. **Google Colab:** A jegyzetfüzetek egyenkénti feltöltése, ingyenes GPU-csomag is elérhető

### Munka a jegyzetfüzetekkel

- A jegyzetfüzeteket tanulási célból, cellánkénti futtatásra tervezték
- Számos jegyzetfüzet első futtatáskor adatállományokat tölt le (ez időbe telhet)
- Egyes modellek észszerű betanítási idő eléréséhez GPU-t igényelnek
- A számítási igény csökkentése érdekében lehetőség szerint előre betanított modelleket használunk

### Teljesítménnyel kapcsolatos megfontolások

- A későbbi számítógépes látási leckék (CNN-ek, GAN-ek) GPU-val hatékonyabban futnak
- A transzformer-alapú NLP-leckék jelentős mennyiségű RAM-ot igényelhetnek
- A nulláról történő betanítás tanulságos, de időigényes
- A transzfertanulási példák minimalizálják a betanítási időt

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->