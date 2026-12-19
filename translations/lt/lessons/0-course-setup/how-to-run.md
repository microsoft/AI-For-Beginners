# Kaip paleisti kodą

Šioje mokymo programoje yra daug vykdomų pavyzdžių ir praktinių užduočių, kurias norėsite paleisti. Tam reikės galimybės vykdyti Python kodą Jupyter bloknotuose, pateikiamuose kartu su šia mokymo programa. Kodą galite paleisti keliais būdais:

## Paleidimas vietiniame kompiuteryje

Norint paleisti kodą vietiniame kompiuteryje, reikia įdiegti Python. Rekomenduojame įdiegti **[miniconda](https://conda.io/en/latest/miniconda.html)** – tai gana nedidelė įdiegtis, palaikanti `conda` paketų tvarkyklę, skirtą skirtingoms Python **virtualiosioms aplinkoms**.

Įdiegę miniconda, klonuokite saugyklą ir sukurkite šiam kursui skirtą virtualiąją aplinką:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kurse naudojama TensorFlow 2.21 su NumPy 1.26, SciPy 1.13 ir pandas 2.2.2. Failas `environment.yml` nurodo Python 3.12, o Binder aplinkoje naudojama 3.11 versija. Jei kuriate savo aplinką, naudokite Python 3.11 arba 3.12, kad būtų galima kartu įdiegti visus nurodytus paketus.

Kai kurios pamokos parengtos naudojant kitas TensorFlow arba PyTorch versijas, ir keliose iš jų tai nurodyta README faile arba bloknote. Prieš diegdami papildomus paketus, perskaitykite visas tokias pastabas. Jei pamokai reikia kitų versijų, sukurkite jai atskirą aplinką, užuot naujinę paketus `ai4beg`.

> **Pastaba „Windows“ naudotojams**: Jei kuriant aplinką nepavyksta įdiegti `gdk-pixbuf` su `UnicodeDecodeError` kurioje minima `gbk` kodeko problema, įjunkite Python UTF-8 režimą terminale ir bandykite dar kartą. Naudokite savo terminalui tinkamą sintaksę:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Komandų eilutė (`cmd.exe`) arba Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, įskaitant Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Jei nepavykus bandymui liko `ai4beg` aplinka, išjunkite ją ir pašalinkite prieš bandydami dar kartą. Jei aplinka aktyvi, pirmiausia naudokite `conda deactivate` pirmiausia, kai aplinka aktyvi:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Visual Studio Code naudojimas su Python plėtiniu

Atidarykite mokymo programą naudodami [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) ir [Python plėtinį](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) bei [Jupyter plėtinį](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Atidarykite bloknotą ir naudokite **Pasirinkti branduolį** viršutiniame dešiniajame kampe, kad pasirinktumėte
savo `ai4beg` aplinką. Branduolys – tai Python procesas, vykdantis bloknoto
langelius; pasirinkus tinkamą branduolį, bus pasiekiami įdiegti paketai.
Žr. [VS Code bloknotų vadovą](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) jei aplinka nerodoma.

> **Pastaba**: Jei VS Code siūlo iš naujo atidaryti saugyklą konteineryje, atsisakykite, kad galėtumėte naudoti vietinę Python įdiegtį. 

### Jupyter naudojimas naršyklėje

Taip pat galite naudoti Jupyter Notebook arba JupyterLab naršyklėje savo kompiuteryje.
Abu įrankiai suteikia interaktyvią aplinką bloknotų langeliams redaguoti ir vykdyti.

Norėdami paleisti Jupyter vietoje, suaktyvinkite aplinką naudodami `conda activate ai4beg`, eikite į kurso katalogą ir paleiskite:

```bash
jupyter notebook
```
arba
```bash
jupyter lab
```
Tada galite pereiti prie bet kurio iš šių `.ipynb` failų, juos atidaryti ir pradėti dirbti.

Tikrindami pavyzdį, paleiskite langelius iš eilės nuo pradžios naujame branduolyje. Seni rezultatai neparodo, ar dabartinis kodas veikia. Prieš paleisdami peržiūrėkite kodą ir neatidarykite bloknotų ar atsisiųstų modelių iš šaltinių, kuriais nepasitikite.

> **Bendraautoriams**: norintiems išbandyti bloknotus ir įrašyti rezultatus, žr. [bloknotų vykdymo vadovą](../../etc/notebook-tests/README.md).

### Paleidimas konteineryje

Kita galimybė, užuot įdiegus Python, – paleisti kodą konteineryje. Kadangi mūsų saugykloje yra specialus `.devcontainer` aplankas, kuriame nurodoma, kaip sukurti šios saugyklos konteinerį, VS Code siūlo iš naujo atidaryti kodą konteineryje. Tam reikės įdiegti Docker, be to, tai būtų sudėtingiau, todėl šią parinktį rekomenduojame labiau patyrusiems naudotojams.

## Paleidimas debesijoje

Jei nenorite įdiegti Python vietiniame kompiuteryje ir turite prieigą prie debesijos išteklių, gera alternatyva būtų paleisti kodą debesijoje. Tai galite padaryti keliais būdais:

* Naudokite **[GitHub Codespaces](https://github.com/features/codespaces)**, – tai jums GitHub platformoje sukurta virtualioji aplinka, pasiekiama per naršyklėje veikiančią VS Code sąsają. Jei turite prieigą prie Codespaces, tiesiog spustelėkite saugyklos **Code** mygtuką, paleiskite codespace ir netrukus galėsite pradėti dirbti.
* Naudokite **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) siūlo nemokamus debesijos skaičiavimo išteklius, kad galėtumėte išbandyti GitHub esantį kodą. Pagrindiniame puslapyje yra mygtukas, skirtas atidaryti saugyklą Binder aplinkoje. Taip greitai pateksite į Binder svetainę, kurioje bus sukurtas konteineris ir sklandžiai paleista Jupyter žiniatinklio sąsaja.

> **Pastaba**: Binder blokuoja prieigą prie kai kurių žiniatinklio išteklių, todėl bloknotai, kurie atsisiunčia modelius arba duomenų rinkinius, gali ten neveikti. Užuot bandę apeiti apribojimus, naudokite suderinamą vietinę aplinką arba jums prieinamą debesijos paslaugą. Binder skaičiavimo ištekliai taip pat riboti, todėl vėlesnėse pamokose mokymas gali vykti lėtai.

## Paleidimas debesijoje naudojant GPU

Kai kurioms vėlesnėms šios mokymo programos pamokoms labai praverstų GPU palaikymas. Pavyzdžiui, be jo modelių mokymas gali vykti itin lėtai. Galite rinktis iš kelių variantų, ypač jei turite prieigą prie debesijos per [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), arba per savo įstaigą:

* Sukurkite [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) ir prisijunkite prie jos per Jupyter. Tada galite klonuoti saugyklą tiesiai į virtualiąją mašiną ir pradėti mokytis. NC serijos virtualiosios mašinos palaiko GPU.

> **Pastaba**: Kai kurios prenumeratos, įskaitant Azure for Students, iš karto nesuteikia GPU palaikymo. Gali reikėti pateikti techninės pagalbos užklausą ir paprašyti papildomų GPU branduolių.

* Sukurkite [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) ir naudokite ten esančią bloknotų funkciją. [Šiame vaizdo įraše](https://azure-for-academics.github.io/quickstart/azureml-papers/) parodoma, kaip klonuoti saugyklą į Azure ML bloknotą ir pradėti juo naudotis.

Taip pat galite naudoti Google Colab, kuriame suteikiama šiek tiek nemokamų GPU išteklių, ir įkelti ten Jupyter bloknotus, kad vykdytumėte juos po vieną.

**Prieš naudodami GPU**

* GPU prieinamumas priklauso nuo jūsų aparatinės įrangos, paslaugų kvotų ir prenumeratos. Patikrinkite kainas ir baigę darbą sustabdykite debesijos skaičiavimo išteklius.
* TensorFlow 2.11 ir naujesnės versijos negali naudoti CUDA GPU sistemoje „Windows“, kai veikia tiesiogiai. Naudokite WSL2 arba Linux, arba vykdykite CPU.
* Vadovaukitės [TensorFlow diegimo vadovu](https://www.tensorflow.org/install/pip) arba [PyTorch diegimo parinkikliu](https://pytorch.org/get-started/locally/) savo platformai. Nemaišykite CUDA paketų versijų.

## Pasirinktiniai kalbos modelių priedai

Jupyter vykdymo vieta ir kalbos modelio vykdymo vieta yra atskiri pasirinkimai. Pagrindinį kursą galite lankyti savo kompiuteryje be Azure paskyros, prenumeratos ar modelio API rakto. Jei norite kartu su pamokomis išbandyti kalbos modelį, galite rinktis iš dviejų pasirinktinių priedų: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) paleidžia modelį jūsų kompiuteryje, o [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) naudoja modelio diegimą jūsų Azure prenumeratoje, už kurį gali tekti mokėti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->