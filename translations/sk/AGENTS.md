# AGENTS.md

## Prehľad projektu

AI for Beginners je komplexný 12-týždňový učebný plán s 24 lekciami, ktorý pokrýva základy umelej inteligencie. Toto vzdelávacie úložisko obsahuje praktické lekcie využívajúce Jupyter Notebooks, kvízy a praktické cvičenia. Učebný plán zahŕňa:

- Symbolickú AI s reprezentáciou znalostí a expertnými systémami
- Neurónové siete a hlboké učenie s TensorFlow a PyTorch
- Techniky a architektúry počítačového videnia
- Spracovanie prirodzeného jazyka (NLP) vrátane transformerov a BERT
- Špecializované témy: genetické algoritmy, posilňované učenie, multiagentové systémy
- Etika AI a princípy zodpovednej AI

**Kľúčové technológie:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (pre kvízovú aplikáciu)

**Architektúra:** Úložisko vzdelávacieho obsahu s Jupyter Notebooks usporiadanými podľa tematických oblastí, doplnené kvízovou aplikáciou založenou na Vue.js a rozsiahlym viacjazyčným prostredím.

## Príkazy na nastavenie

### Primárne vývojové prostredie (Python/Jupyter)

Učebný plán je určený na prácu s Pythonom a Jupyter Notebooks. Odporúčaným spôsobom je použitie minicondy:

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

### Alternatíva: použitie devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Nastavenie kvízovej aplikácie

Kvízová aplikácia je samostatná aplikácia Vue.js umiestnená v `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Pracovný postup vývoja

### Práca s Jupyter Notebooks

1. **Lokálny vývoj:**
   - Aktivujte prostredie conda: `conda activate ai4beg`
   - Spustite Jupyter: `jupyter notebook` alebo `jupyter lab`
   - Prejdite do priečinkov lekcií a otvorte `.ipynb` súbory
   - Spúšťajte bunky interaktívne a postupujte podľa lekcií

2. **VS Code s rozšírením Python:**
   - Otvorte úložisko v VS Code
   - Nainštalujte rozšírenie Python
   - VS Code automaticky rozpozná a použije prostredie conda
   - Otvorte `.ipynb` súbory priamo vo VS Code

3. **Vývoj v cloude:**
   - **GitHub Codespaces:** Kliknite na „Code“ → „Codespaces“ → „Create codespace on main“
   - **Binder:** Spustite prostredie v prehliadači pomocou odznaku Binder v súbore README
   - Poznámka: Binder má obmedzené zdroje a určité obmedzenia prístupu na web

### Podpora GPU pre pokročilé lekcie

Pokročilejšie lekcie výrazne profitujú z akcelerácie pomocou GPU:

- **Azure Data Science VM:** Používajte virtuálne počítače radu NC s podporou GPU
- **Azure Machine Learning:** Používajte funkcie notebookov s výpočtovým výkonom GPU
- **Google Colab:** Odovzdávajte notebooky jednotlivo (ponúka bezplatnú podporu GPU)

### Vývoj kvízovej aplikácie

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Pokyny na testovanie

Ide o vzdelávacie úložisko zamerané na učebný obsah, nie na testovanie softvéru. Neobsahuje tradičnú testovaciu súpravu.

### Spôsoby overovania:

1. **Jupyter Notebooks:** Spúšťajte bunky postupne a overte, či príklady kódu fungujú
2. **Testovanie kvízovej aplikácie:** Manuálne testovanie prostredníctvom vývojového servera
3. **Overovanie prekladov:** Skontrolujte preložený obsah v priečinku `translations/` priečinok
4. **Kontrola štýlu kódu kvízovej aplikácie:** `npm run lint` v priečinku `etc/quiz-app/`

### Spúšťanie príkladov kódu:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Štýl kódu

### Štýl kódu Pythonu

- Štandardné konvencie Pythonu pre vzdelávací kód
- Jasný a čitateľný kód, pri ktorom má učenie prednosť pred optimalizáciou
- Komentáre vysvetľujúce kľúčové pojmy
- Vhodnosť pre Jupyter Notebook: bunky by mali byť podľa možností samostatné
- Pre obsah lekcií sa nevyžaduje prísna kontrola štýlu kódu

### JavaScript/Vue.js (kvízová aplikácia)

- Konfigurácia ESLint v priečinku `etc/quiz-app/eslint.config.js`
- Spustite `npm run lint` na kontrolu problémov alebo `npm run lint -- --fix` na ich opravu
- Konvencie Vue 3 Options API s Vite a Node.js 24 LTS
- Architektúra založená na komponentoch

### Usporiadanie súborov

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

## Zostavenie a nasadenie

### Obsah v Jupyter

Proces zostavenia nie je potrebný – Jupyter Notebooks sa spúšťajú priamo.

### Kvízová aplikácia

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

### Dokumentačná lokalita

Úložisko používa na dokumentáciu Docsify:
- `index.html` slúži ako vstupný bod
- Zostavenie nie je potrebné – obsah sa poskytuje priamo cez GitHub Pages
- Prístup na adrese: https://microsoft.github.io/AI-For-Beginners/

## Pokyny na prispievanie

### Postup pri odosielaní žiadosti o zlúčenie

1. **Formát názvu:** Jasné a výstižné názvy opisujúce zmenu
2. **Požiadavka CLA:** Je potrebné podpísať Microsoft CLA (automatická kontrola)
3. **Pokyny pre obsah:**
   - Zachovajte vzdelávacie zameranie a prístup vhodný pre začiatočníkov
   - Otestujte všetky príklady kódu v notebookoch
   - Zabezpečte, aby sa notebooky spustili od začiatku až do konca
   - Pri úprave anglického obsahu aktualizujte preklady
4. **Zmeny kvízovej aplikácie:** Spustite `npm run lint` pred potvrdením zmien

### Prispievanie k prekladom

- Preklady sa automatizujú pomocou GitHub Actions a nástroja co-op-translator
- Manuálne preklady patria do priečinka `translations/<language-code>/`
- Preklady kvízu sa nachádzajú v priečinku `etc/quiz-app/src/assets/translations/`
- Podporované jazyky: viac ako 40 (úplný zoznam nájdete v súbore README)

### Aktuálne oblasti, do ktorých možno prispieť

Pozrite si `etc/CONTRIBUTING.md` aktuálne potreby:
- Časti o hlbokom posilňovanom učení
- Vylepšenia detekcie objektov
- Príklady rozpoznávania pomenovaných entít
- Ukážky trénovania vlastných vektorových reprezentácií

## Konfigurácia prostredia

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

### Premenné prostredia

Pri základnom používaní nie sú potrebné žiadne špeciálne premenné prostredia.

Pri nasadení v Azure (kvízová aplikácia):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (nastavuje automaticky Azure)

## Ladenie a riešenie problémov

### Bežné problémy

**Problém:** Vytvorenie prostredia conda zlyhá
- **Riešenie:** Najskôr aktualizujte conda: `conda update conda -y`
- Zaistite dostatok miesta na disku (Odporúča sa 50 GB)

**Problém:** Jadro Jupyter sa nenašlo
- **Riešenie:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problém:** V notebookoch sa nerozpozná GPU
- **Riešenie:** 
  - Overte inštaláciu CUDA: `nvidia-smi`
  - Skontrolujte GPU v PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Skontrolujte GPU v TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problém:** Kvízová aplikácia sa nespustí
- **Riešenie:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problém:** Binderu vyprší časový limit alebo blokuje sťahovanie
- **Riešenie:** Ak potrebujete lepší prístup k zdrojom, použite GitHub Codespaces alebo lokálne nastavenie

### Problémy s pamäťou

Niektoré lekcie vyžadujú značné množstvo pamäte RAM (Odporúča sa aspoň 8 GB):
- Pri lekciách náročných na zdroje použite cloudové virtuálne počítače
- Pri trénovaní modelov zatvorte ostatné aplikácie
- Ak dochádza pamäť, zmenšite veľkosť dávok v notebookoch

## Ďalšie poznámky

### Pre lektorov kurzu

- Pozrite si `lessons/0-course-setup/for-teachers.md` pokyny pre výučbu
- Lekcie sú samostatné a možno ich vyučovať postupne alebo vyberať jednotlivo
- Odhadovaný čas: 12 týždňov pri 2 lekciách týždenne

### Cloudové zdroje

- **Azure for Students:** Študenti môžu získať bezplatné kredity
- **Microsoft Learn:** Doplnkové vzdelávacie kurzy sú prepojené v celom obsahu
- **Binder:** Bezplatné, ale s obmedzenými zdrojmi a určitými obmedzeniami siete

### Možnosti spúšťania kódu

1. **Lokálne (Odporúčané):** Plná kontrola, najlepší výkon, podpora GPU
2. **GitHub Codespaces:** Cloudové prostredie VS Code, vhodné na rýchly prístup
3. **Binder:** Jupyter v prehliadači, bezplatný, ale s obmedzeniami
4. **Azure ML Notebooks:** Podnikové riešenie s podporou GPU
5. **Google Colab:** Odovzdávajte notebooky jednotlivo; k dispozícii je bezplatná úroveň s GPU

### Práca s notebookmi

- Notebooky sú navrhnuté tak, aby sa pri učení spúšťali bunka po bunke
- Mnohé notebooky pri prvom spustení sťahujú dátové súbory (môže to chvíľu trvať)
- Niektoré modely vyžadujú GPU, aby ich trénovanie netrvalo neprimerane dlho
- Všade, kde je to možné, sa používajú predtrénované modely, aby sa znížili výpočtové nároky

### Aspekty výkonu

- Neskoršie lekcie o počítačovom videní (CNN, GAN) profitujú z GPU
- Lekcie o NLP transformeroch môžu vyžadovať značné množstvo pamäte RAM
- Trénovanie od začiatku je poučné, ale časovo náročné
- Príklady prenosového učenia skracujú čas trénovania

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->