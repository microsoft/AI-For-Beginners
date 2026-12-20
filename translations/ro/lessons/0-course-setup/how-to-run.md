# Cum să rulați codul

Acest curriculum conține multe exemple executabile și laboratoare pe care veți dori să le rulați. Pentru aceasta, aveți nevoie de posibilitatea de a executa cod Python în Jupyter Notebooks furnizate ca parte a acestui curriculum. Aveți mai multe opțiuni pentru a rula codul:

## Rulare locală pe computer

Pentru a rula codul local pe computer, este necesară o instalare Python. O recomandare este să instalați **[miniconda](https://conda.io/en/latest/miniconda.html)** - este o instalare destul de ușoară care oferă suport pentru `conda` managerul de pachete pentru diferite medii Python **virtuale**.

După ce instalați miniconda, clonați depozitul și creați un mediu virtual pentru acest curs:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Cursul folosește TensorFlow 2.21 cu NumPy 1.26, SciPy 1.13 și pandas 2.2.2. Fișierul `environment.yml` fixează versiunea Python 3.12, iar mediul Binder folosește versiunea 3.11. Dacă vă creați propriul mediu, folosiți Python 3.11 sau 3.12, astfel încât toate pachetele cu versiuni fixate să poată fi instalate împreună.

Unele lecții au fost scrise pentru alte versiuni de TensorFlow sau PyTorch, iar câteva menționează acest lucru în fișierul README sau în notebook. Citiți orice astfel de notă înainte de a instala pachete suplimentare. Dacă o lecție necesită versiuni diferite, creați un mediu separat pentru ea în loc să actualizați pachetele în `ai4beg`.

> **Notă pentru Windows**: Dacă crearea mediului eșuează în timpul instalării `gdk-pixbuf` cu un `UnicodeDecodeError` care menționează `gbk` codec-ul, activați modul UTF-8 al Python în terminal și încercați din nou. Folosiți sintaxa corespunzătoare terminalului pe care îl utilizați:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) sau Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, inclusiv Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Dacă o încercare eșuată a lăsat mediul `ai4beg` în urmă, dezactivați-l și eliminați acel mediu înainte de a încerca din nou. Folosiți `conda deactivate` mai întâi când un mediu este activ:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Utilizarea Visual Studio Code cu extensia Python

Deschideți curriculumul în [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) cu [extensia Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) și [extensia Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Deschideți un notebook și folosiți **Selectare nucleu** în colțul din dreapta sus pentru a alege
propriul `ai4beg` mediu. Un kernel este procesul Python care execută celulele notebookului; selectarea celui corect face disponibile pachetele instalate.
celulele; selectarea celui corect face disponibile pachetele instalate.
Consultați [ghidul pentru notebookuri din VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) dacă mediul nu apare.

> **Notă**: Dacă VS Code vă sugerează să redeschideți depozitul într-un container, refuzați pentru a utiliza instalarea Python locală. 

### Utilizarea Jupyter în browser

De asemenea, puteți utiliza Jupyter Notebook sau JupyterLab într-un browser de pe propriul computer.
Ambele oferă un mediu interactiv pentru editarea și rularea celulelor notebookului.

Pentru a porni Jupyter local, activați mediul cu `conda activate ai4beg`, accesați directorul cursului și rulați:

```bash
jupyter notebook
```
sau
```bash
jupyter lab
```
Apoi puteți naviga la oricare dintre `.ipynb` fișiere, le puteți deschide și începe să lucrați.

Rulați celulele de sus în jos într-un kernel nou atunci când verificați un exemplu. Rezultatele vechi nu arată dacă codul curent rulează. Revizuiți codul înainte de a-l rula și nu deschideți notebookuri sau modele descărcate din surse în care nu aveți încredere.

> **Pentru colaboratori**: pentru a testa notebookurile și a înregistra rezultatele, consultați [ghidul de execuție a notebookurilor](../../etc/notebook-tests/README.md).

### Rulare într-un container

O alternativă la instalarea Python ar fi rularea codului într-un container. Deoarece depozitul nostru furnizează un director special `.devcontainer` care indică modul de construire a unui container pentru acest depozit, VS Code oferă posibilitatea de a redeschide codul într-un container. Acest lucru necesită instalarea Docker și este, de asemenea, mai complex, așadar recomandăm această variantă utilizatorilor mai experimentați.

## Rulare în cloud

Dacă nu doriți să instalați Python local și aveți acces la anumite resurse cloud, o alternativă bună ar fi să rulați codul în cloud. Puteți face acest lucru în mai multe moduri:

* Utilizarea **[GitHub Codespaces](https://github.com/features/codespaces)**, care este un mediu virtual creat pentru dvs. pe GitHub, accesibil printr-o interfață de browser VS Code. Dacă aveți acces la Codespaces, puteți pur și simplu să faceți clic pe **butonul Code** din depozit, să porniți un codespace și să începeți imediat lucrul.
* Utilizarea **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) oferă resurse de calcul gratuite în cloud, pentru ca persoane ca dvs. să testeze cod pe GitHub. Pe pagina principală există un buton pentru a deschide depozitul în Binder — acesta ar trebui să vă ducă rapid la site-ul Binder, care va crea un container în fundal și va porni fără probleme o interfață web Jupyter.

> **Notă**: Binder blochează accesul la unele resurse web, așadar este posibil ca notebookurile care descarcă modele sau seturi de date să nu funcționeze acolo. Folosiți un mediu local compatibil sau un serviciu cloud la care aveți acces, în loc să încercați să ocoliți restricțiile. Binder are, de asemenea, resurse de calcul limitate, așa că antrenarea poate fi lentă în lecțiile ulterioare.

## Rulare în cloud cu GPU

Unele dintre lecțiile ulterioare din acest curriculum ar beneficia mult de suport GPU. De exemplu, antrenarea modelelor poate fi extrem de lentă în caz contrar. Există câteva opțiuni pe care le puteți urma, mai ales dacă aveți acces la cloud fie prin [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), fie prin intermediul instituției dvs.:

* Creați [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) și conectați-vă la aceasta prin Jupyter. Apoi puteți clona depozitul direct pe mașină și puteți începe să învățați. Mașinile virtuale din seria NC oferă suport GPU.

> **Notă**: Unele abonamente, inclusiv Azure for Students, nu oferă suport GPU din start. Este posibil să trebuiască să solicitați nuclee GPU suplimentare printr-o solicitare către asistența tehnică.

* Creați [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) și apoi utilizați funcția Notebook de acolo. [Acest videoclip](https://azure-for-academics.github.io/quickstart/azureml-papers/) arată cum să clonați un depozit într-un notebook Azure ML și să începeți să-l utilizați.

Puteți utiliza și Google Colab, care oferă o anumită capacitate GPU gratuită, și încărca acolo Jupyter Notebooks pentru a le executa unul câte unul.

**Înainte de a vă baza pe un GPU**

* Disponibilitatea GPU depinde de hardware, cotele serviciului și abonament. Verificați prețurile și opriți resursele de calcul din cloud când terminați.
* TensorFlow 2.11 și versiunile ulterioare nu pot utiliza un GPU CUDA pe Windows nativ. Utilizați WSL2 sau Linux ori rulați pe CPU.
* Urmați [ghidul de instalare TensorFlow](https://www.tensorflow.org/install/pip) sau [selectorul de instalare PyTorch](https://pytorch.org/get-started/locally/) pentru platforma dvs. Nu combinați versiuni de pachete CUDA.

## Opțional: extra pentru modele lingvistice

Locul în care rulează Jupyter și locul în care rulează un model lingvistic sunt alegeri separate. Puteți parcurge cursul de bază pe propriul computer fără un cont Azure, un abonament sau o cheie API pentru model. Dacă doriți să încercați un model lingvistic în paralel cu lecțiile, sunt disponibile două opțiuni suplimentare: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) rulează un model pe computerul dvs., iar [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) utilizează o implementare de model în propriul abonament Azure, ceea ce poate implica costuri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->