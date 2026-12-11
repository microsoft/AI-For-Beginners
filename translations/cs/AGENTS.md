# AGENTS.md

## Přehled projektu

AI for Beginners je komplexní 12týdenní kurikulum o 24 lekcích, které pokrývá základy umělé inteligence. Tento vzdělávací repozitář obsahuje praktické lekce využívající Jupyter Notebooky, kvízy a praktická cvičení. Kurikulum zahrnuje:

- Symbolickou AI, reprezentaci znalostí a expertní systémy
- Neuronové sítě a hluboké učení pomocí TensorFlow a PyTorch
- Techniky a architektury počítačového vidění
- Zpracování přirozeného jazyka (NLP) včetně transformerů a BERT
- Specializovaná témata: genetické algoritmy, posilované učení, multiagentní systémy
- Etiku AI a principy odpovědného využívání AI

**Klíčové technologie:** Python 3, Jupyter Notebooky, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (pro kvízovou aplikaci)

**Architektura:** Repozitář vzdělávacího obsahu s Jupyter Notebooky uspořádanými podle tematických oblastí, doplněný o kvízovou aplikaci založenou na Vue.js a rozsáhlou podporu více jazyků.

## Příkazy pro nastavení

### Primární vývojové prostředí (Python/Jupyter)

Kurikulum je navrženo pro práci s Pythonem a Jupyter Notebooky. Doporučeným postupem je použití minicondy:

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

### Alternativa: použití devcontaineru

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Nastavení kvízové aplikace

Kvízová aplikace je samostatná aplikace Vue.js umístěná v `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Pracovní postup při vývoji

### Práce s Jupyter Notebooky

1. **Lokální vývoj:**
   - Aktivujte prostředí conda: `conda activate ai4beg`
   - Spusťte Jupyter: `jupyter notebook` nebo `jupyter lab`
   - Přejděte do složek s lekcemi a otevřete `.ipynb` soubory
   - Spouštějte buňky interaktivně a postupujte podle lekcí

2. **VS Code s rozšířením Python:**
   - Otevřete repozitář ve VS Code
   - Nainstalujte rozšíření Python
   - VS Code automaticky rozpozná a použije prostředí conda
   - Otevřete `.ipynb` soubory přímo ve VS Code

3. **Vývoj v cloudu:**
   - **GitHub Codespaces:** Klikněte na „Code“ → „Codespaces“ → „Create codespace on main“
   - **Binder:** Spusťte prostředí v prohlížeči pomocí odznaku Binder v souboru README
   - Poznámka: Binder má omezené prostředky a některá omezení přístupu k webu

### Podpora GPU pro pokročilé lekce

Pozdější lekce výrazně těží z akcelerace pomocí GPU:

- **Azure Data Science VM:** Použijte virtuální počítače řady NC s podporou GPU
- **Azure Machine Learning:** Používejte funkce notebooků s výpočetními prostředky GPU
- **Google Colab:** Nahrajte notebooky jednotlivě (má bezplatnou podporu GPU)

### Vývoj kvízové aplikace

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Pokyny k testování

Jde o vzdělávací repozitář zaměřený na výukový obsah, nikoli na testování softwaru. Neobsahuje tradiční sadu testů.

### Způsoby ověřování:

1. **Jupyter Notebooky:** Spouštěním buněk postupně ověřte, že ukázky kódu fungují
2. **Testování kvízové aplikace:** Ruční testování prostřednictvím vývojového serveru
3. **Ověřování překladů:** Zkontrolujte přeložený obsah ve složce `translations/` složce
4. **Lintování kvízové aplikace:** `npm run lint` v `etc/quiz-app/`

### Spouštění ukázek kódu:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Styl kódu

### Styl kódu Pythonu

- Dodržujte standardní konvence Pythonu pro výukový kód
- Pište jasný a čitelný kód; při optimalizaci upřednostňujte výuku
- Komentáře vysvětlující klíčové koncepty
- Vhodnost pro Jupyter Notebooky: buňky by měly být pokud možno samostatné
- Pro obsah lekcí nejsou stanoveny přísné požadavky na lintování

### JavaScript/Vue.js (kvízová aplikace)

- Konfigurace ESLint v `etc/quiz-app/eslint.config.js`
- Spusťte `npm run lint` a zkontrolujte problémy nebo `npm run lint -- --fix` použijte opravy
- Konvence Vue 3 Options API s Vite a Node.js 24 LTS
- Architektura založená na komponentách

### Organizace souborů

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

## Sestavení a nasazení

### Obsah Jupyteru

Není potřeba žádný proces sestavení – Jupyter Notebooky se spouštějí přímo.

### Kvízová aplikace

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

### Dokumentační web

Repozitář používá pro dokumentaci Docsify:
- `index.html` slouží jako vstupní bod
- Není potřeba sestavení – obsah se zobrazuje přímo prostřednictvím GitHub Pages
- Přístup na adrese: https://microsoft.github.io/AI-For-Beginners/

## Pokyny pro přispívání

### Postup při vytváření žádosti o začlenění změn

1. **Formát názvu:** Jasné a výstižné názvy popisující změnu
2. **Požadavek CLA:** Je nutné podepsat Microsoft CLA (automatizovaná kontrola)
3. **Pokyny pro obsah:**
   - Zachovejte vzdělávací zaměření a přístup vhodný pro začátečníky
   - Otestujte všechny ukázky kódu v noteboocích
   - Zajistěte, aby notebooky proběhly od začátku do konce
   - Pokud upravujete anglický obsah, aktualizujte překlady
4. **Změny kvízové aplikace:** Spusťte `npm run lint` před potvrzením změn

### Přispívání k překladům

- Překlady se automatizují pomocí GitHub Actions a nástroje co-op-translator
- Ruční překlady patří do `translations/<language-code>/`
- Překlady kvízu jsou v `etc/quiz-app/src/assets/translations/`
- Podporované jazyky: více než 40 jazyků (úplný seznam najdete v souboru README)

### Aktuální oblasti pro přispívání

Podívejte se na `etc/CONTRIBUTING.md` s aktuálními potřebami:
- Části o hlubokém posilovaném učení
- Vylepšení detekce objektů
- Ukázky rozpoznávání pojmenovaných entit
- Ukázky trénování vlastních embeddingů

## Konfigurace prostředí

### Požadované závislosti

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

### Proměnné prostředí

Pro základní použití nejsou potřeba žádné speciální proměnné prostředí.

Pro nasazení v Azure (kvízová aplikace):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (nastaví Azure automaticky)

## Ladění a řešení problémů

### Časté problémy

**Problém:** Vytvoření prostředí conda se nezdaří
- **Řešení:** Nejprve aktualizujte conda: `conda update conda -y`
- Zajistěte dostatek místa na disku (doporučuje se 50 GB)

**Problém:** Jádro Jupyteru nebylo nalezeno
- **Řešení:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problém:** V noteboocích nebylo rozpoznáno GPU
- **Řešení:** 
  - Ověřte instalaci CUDA: `nvidia-smi`
  - Zkontrolujte GPU v PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Zkontrolujte GPU v TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problém:** Kvízovou aplikaci nelze spustit
- **Řešení:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problém:** V Binderu vyprší časový limit nebo jsou blokována stahování
- **Řešení:** Pro lepší přístup k prostředkům použijte GitHub Codespaces nebo lokální nastavení

### Problémy s pamětí

Některé lekce vyžadují značné množství paměti RAM (doporučuje se alespoň 8 GB):
- Pro lekce náročné na prostředky použijte cloudové virtuální počítače
- Při trénování modelů zavřete ostatní aplikace
- Pokud dochází paměť, zmenšete velikost dávek v noteboocích

## Další poznámky

### Pro vyučující kurzu

- Viz `lessons/0-course-setup/for-teachers.md` pokyny pro výuku
- Lekce jsou samostatné a lze je vyučovat postupně nebo vybírat jednotlivě
- Odhadovaná délka: 12 týdnů při 2 lekcích týdně

### Cloudové prostředky

- **Azure for Students:** Studenti mohou získat bezplatné kredity
- **Microsoft Learn:** Doplňkové výukové cesty jsou propojené v celém kurikulu
- **Binder:** Bezplatné, ale s omezenými prostředky a určitými síťovými omezeními

### Možnosti spouštění kódu

1. **Lokální prostředí (Doporučeno):** Plná kontrola, nejlepší výkon, podpora GPU
2. **GitHub Codespaces:** VS Code v cloudu, vhodné pro rychlý přístup
3. **Binder:** Jupyter v prohlížeči, zdarma, ale s omezeními
4. **Azure ML Notebooks:** Podnikové řešení s podporou GPU
5. **Google Colab:** Možnost jednotlivě nahrávat notebooky, k dispozici je bezplatná úroveň s GPU

### Práce s notebooky

- Notebooky jsou určeny k výukovému spouštění po jednotlivých buňkách
- Mnoho notebooků při prvním spuštění stahuje datové sady (může to chvíli trvat)
- Některé modely vyžadují GPU, aby jejich trénování trvalo přiměřenou dobu
- Kde je to možné, používají se předtrénované modely, aby se snížily nároky na výpočetní výkon

### Aspekty výkonu

- Pozdější lekce o počítačovém vidění (CNN, GAN) těží z GPU
- Lekce o transformerech v NLP mohou vyžadovat značné množství paměti RAM
- Trénování od začátku je poučné, ale časově náročné
- Příklady transfer learningu zkracují dobu trénování

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->