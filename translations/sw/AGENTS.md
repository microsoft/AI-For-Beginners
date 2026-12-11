# AGENTS.md

## Muhtasari wa Mradi

AI for Beginners ni mtaala mpana wa wiki 12 wenye masomo 24 unaoshughulikia misingi ya Akili Bandia. Hazina hii ya kielimu inajumuisha masomo ya vitendo yanayotumia Jupyter Notebooks, maswali ya majaribio na maabara za vitendo. Mtaala unajumuisha:

- AI ya Kialama yenye Uwakilishi wa Maarifa na Mifumo ya Kitaalamu
- Mitandao ya Neva na Kujifunza kwa Kina kwa kutumia TensorFlow na PyTorch
- Mbinu na usanifu wa Maono ya Kompyuta
- Uchakataji wa Lugha Asilia (NLP) ikiwemo transformers na BERT
- Mada maalum: Algoriti za Kijenetiki, Kujifunza kwa Kuimarisha, Mifumo ya Mawakala Wengi
- Maadili ya AI na kanuni za AI Inayowajibika

**Teknolojia Muhimu:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (kwa programu ya maswali ya majaribio)

**Usanifu:** Hazina ya maudhui ya kielimu yenye Jupyter Notebooks zilizopangwa kulingana na mada, ikiambatana na programu ya maswali ya majaribio inayotumia Vue.js na usaidizi mpana wa lugha nyingi.

## Amri za Usanidi

### Mazingira Makuu ya Uendelezaji (Python/Jupyter)

Mtaala umeundwa kuendeshwa kwa kutumia Python na Jupyter Notebooks. Njia inayopendekezwa ni kutumia miniconda:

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

### Mbadala: Kutumia devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Usanidi wa Programu ya Maswali ya Majaribio

Programu ya maswali ya majaribio ni programu tofauti ya Vue.js iliyoko kwenye `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Mtiririko wa Kazi ya Uendelezaji

### Kufanya Kazi na Jupyter Notebooks

1. **Uendelezaji wa Ndani:**
   - Washa mazingira ya conda: `conda activate ai4beg`
   - Anzisha Jupyter: `jupyter notebook` au `jupyter lab`
   - Nenda kwenye folda za masomo na ufungue `.ipynb` faili
   - Tekeleza visanduku vya msimbo kwa mwingiliano ili kufuata masomo

2. **VS Code yenye Kiendelezi cha Python:**
   - Fungua hazina katika VS Code
   - Sakinisha kiendelezi cha Python
   - VS Code hutambua na kutumia mazingira ya conda kiotomatiki
   - Fungua `.ipynb` faili moja kwa moja katika VS Code

3. **Uendelezaji wa Wingu:**
   - **GitHub Codespaces:** Bofya "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Tumia beji ya Binder kwenye README ili kuifungua kwenye kivinjari
   - Kumbuka: Binder ina rasilimali chache na baadhi ya vizuizi vya ufikiaji wa wavuti

### Usaidizi wa GPU kwa Masomo ya Juu

Masomo ya baadaye hunufaika sana na uharakishaji wa GPU:

- **Azure Data Science VM:** Tumia VM za mfululizo wa NC zenye usaidizi wa GPU
- **Azure Machine Learning:** Tumia vipengele vya notebook pamoja na ukokotoaji wa GPU
- **Google Colab:** Pakia notebook moja moja (ina usaidizi wa GPU bila malipo)

### Uendelezaji wa Programu ya Maswali ya Majaribio

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Maelekezo ya Majaribio

Hii ni hazina ya kielimu inayolenga maudhui ya kujifunzia badala ya majaribio ya programu. Haina mkusanyiko wa kawaida wa majaribio.

### Mbinu za Uthibitishaji:

1. **Jupyter Notebooks:** Tekeleza visanduku vya msimbo kwa mfuatano ili kuthibitisha kuwa mifano ya msimbo inafanya kazi
2. **Majaribio ya Programu ya Maswali ya Majaribio:** Majaribio ya mikono kupitia seva ya uendelezaji
3. **Uthibitishaji wa Tafsiri:** Angalia maudhui yaliyotafsiriwa kwenye `translations/` folda
4. **Ukaguzi wa Lint wa Programu ya Maswali ya Majaribio:** `npm run lint` kwenye `etc/quiz-app/`

### Kuendesha Mifano ya Msimbo:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Mtindo wa Msimbo

### Mtindo wa Msimbo wa Python

- Fuata kanuni za kawaida za Python kwa msimbo wa kielimu
- Andika msimbo ulio wazi na rahisi kusoma, ukiweka kipaumbele kwenye kujifunza badala ya uboreshaji
- Maoni yanayoeleza dhana muhimu
- Inayofaa kwa Jupyter Notebook: visanduku vya msimbo vinapaswa kujitosheleza inapowezekana
- Hakuna masharti madhubuti ya lint kwa maudhui ya masomo

### JavaScript/Vue.js (Programu ya Maswali ya Majaribio)

- Mipangilio ya ESLint katika `etc/quiz-app/eslint.config.js`
- Tekeleza `npm run lint` ili kuangalia matatizo au `npm run lint -- --fix` ili kutumia marekebisho
- Fuata kanuni za Vue 3 Options API ukitumia Vite na Node.js 24 LTS
- Usanifu unaotegemea vijenzi

### Mpangilio wa Faili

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

## Ujenzi na Usambazaji

### Maudhui ya Jupyter

Hakuna mchakato wa ujenzi unaohitajika - Jupyter Notebooks hutekelezwa moja kwa moja.

### Programu ya Maswali ya Majaribio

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

### Tovuti ya Nyaraka

Hazina hii hutumia Docsify kwa nyaraka:
- `index.html` hutumika kama sehemu ya kuanzia
- Hakuna ujenzi unaohitajika - hutolewa moja kwa moja kupitia GitHub Pages
- Fikia kupitia: https://microsoft.github.io/AI-For-Beginners/

## Mwongozo wa Kuchangia

### Mchakato wa Pull Request

1. **Muundo wa Kichwa:** Vichwa vilivyo wazi na vya kueleza mabadiliko
2. **Sharti la CLA:** CLA ya Microsoft lazima isainiwe (ukaguzi wa kiotomatiki)
3. **Mwongozo wa Maudhui:**
   - Dumisha mwelekeo wa kielimu na mbinu inayofaa kwa wanaoanza
   - Jaribu mifano yote ya msimbo katika notebook
   - Hakikisha notebook zinaendeshwa hadi mwisho
   - Sasisha tafsiri unapobadilisha maudhui ya Kiingereza
4. **Mabadiliko ya Programu ya Maswali ya Majaribio:** Tekeleza `npm run lint` kabla ya kufanya commit

### Michango ya Tafsiri

- Tafsiri hufanywa kiotomatiki kupitia GitHub Actions kwa kutumia co-op-translator
- Tafsiri za mikono ziwekwe kwenye `translations/<language-code>/`
- Tafsiri za maswali ya majaribio ziwekwe kwenye `etc/quiz-app/src/assets/translations/`
- Lugha zinazotumika: lugha zaidi ya 40 (tazama README kwa orodha kamili)

### Maeneo Amilifu ya Kuchangia

Tazama `etc/CONTRIBUTING.md` kwa mahitaji ya sasa:
- Sehemu za Kujifunza kwa Kuimarisha kwa Kina
- Maboresho ya Utambuzi wa Vitu
- Mifano ya Utambuzi wa Huluki Zenye Majina
- Sampuli za mafunzo ya upachikaji maalum

## Usanidi wa Mazingira

### Vitegemezi Vinavyohitajika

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

### Vigeu vya Mazingira

Hakuna vigeu maalum vya mazingira vinavyohitajika kwa matumizi ya msingi.

Kwa usambazaji wa Azure (programu ya maswali ya majaribio):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (huwekwa kiotomatiki na Azure)

## Utatuzi na Utatuzi wa Matatizo

### Matatizo ya Kawaida

**Tatizo:** Uundaji wa mazingira ya Conda unashindwa
- **Suluhisho:** Sasisha conda kwanza: `conda update conda -y`
- Hakikisha nafasi ya diski inatosha (GB 50 inapendekezwa)

**Tatizo:** Kernel ya Jupyter haipatikani
- **Suluhisho:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Tatizo:** GPU haitambuliwi kwenye notebook
- **Suluhisho:** 
  - Thibitisha usakinishaji wa CUDA: `nvidia-smi`
  - Angalia GPU ya PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Angalia GPU ya TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Tatizo:** Programu ya maswali ya majaribio haianzi
- **Suluhisho:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Tatizo:** Binder inakwisha muda au inazuia upakuaji
- **Suluhisho:** Tumia GitHub Codespaces au usanidi wa ndani ili kupata ufikiaji bora wa rasilimali

### Matatizo ya Kumbukumbu

Baadhi ya masomo yanahitaji RAM nyingi (GB 8 au zaidi inapendekezwa):
- Tumia VM za wingu kwa masomo yanayotumia rasilimali nyingi
- Funga programu nyingine unapofunza modeli
- Punguza ukubwa wa makundi katika notebook ikiwa kumbukumbu inaisha

## Maelezo ya Ziada

### Kwa Wakufunzi wa Kozi

- Tazama `lessons/0-course-setup/for-teachers.md` kwa mwongozo wa ufundishaji
- Masomo yanajitosheleza na yanaweza kufundishwa kwa mfuatano au kuchaguliwa kila moja kivyake
- Muda unaokadiriwa: wiki 12 kwa masomo 2 kwa wiki

### Rasilimali za Wingu

- **Azure for Students:** Salio la bure linapatikana kwa wanafunzi
- **Microsoft Learn:** Njia za ziada za kujifunza zimeunganishwa kote
- **Binder:** Rasilimali za bure lakini chache, pamoja na baadhi ya vizuizi vya mtandao

### Chaguo za Utekelezaji wa Msimbo

1. **Ndani (Inapendekezwa):** Udhibiti kamili, utendaji bora zaidi, usaidizi wa GPU
2. **GitHub Codespaces:** VS Code ya wingu, inafaa kwa ufikiaji wa haraka
3. **Binder:** Jupyter inayotumia kivinjari, ni ya bure lakini ina vizuizi
4. **Azure ML Notebooks:** Chaguo la biashara lenye usaidizi wa GPU
5. **Google Colab:** Pakia notebook moja moja; kiwango cha GPU cha bure kinapatikana

### Kufanya Kazi na Notebook

- Notebook zimeundwa kuendeshwa kisanduku cha msimbo baada ya kingine kwa ajili ya kujifunza
- Notebook nyingi hupakua seti za data zinapoendeshwa kwa mara ya kwanza (huenda ikachukua muda)
- Baadhi ya modeli zinahitaji GPU ili muda wa mafunzo uwe wa kuridhisha
- Modeli zilizofunzwa awali hutumiwa inapowezekana ili kupunguza mahitaji ya ukokotoaji

### Mazingatio ya Utendaji

- Masomo ya baadaye ya maono ya kompyuta (CNNs, GANs) hunufaika na GPU
- Masomo ya NLP kuhusu transformers yanaweza kuhitaji RAM nyingi
- Kufunza kuanzia mwanzo ni kwa manufaa ya kielimu lakini huchukua muda
- Mifano ya uhamishaji wa kujifunza hupunguza muda wa mafunzo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->