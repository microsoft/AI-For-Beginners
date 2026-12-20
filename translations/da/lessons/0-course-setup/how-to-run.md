# Sådan kører du koden

Dette undervisningsmateriale indeholder mange eksempler og øvelser, der kan køres, og som du sikkert gerne vil afprøve. Det kræver, at du kan køre Python-kode i Jupyter Notebooks, som følger med undervisningsmaterialet. Du har flere muligheder for at køre koden:

## Kør lokalt på din computer

Hvis du vil køre koden lokalt på din computer, skal du have Python installeret. Vi anbefaler at installere **[miniconda](https://conda.io/en/latest/miniconda.html)** – det er en relativt let installation, der understøtter `conda` pakkehåndtering til forskellige Python **virtuelle miljøer**.

Når du har installeret miniconda, skal du klone repositoryet og oprette et virtuelt miljø til dette kursus:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kurset bruger TensorFlow 2.21 med NumPy 1.26, SciPy 1.13 og pandas 2.2.2. Filen `environment.yml` fastlåser Python 3.12, og Binder-miljøet bruger 3.11. Hvis du i stedet opretter dit eget miljø, skal du bruge Python 3.11 eller 3.12, så alle de fastlåste pakker kan installeres sammen.

Nogle lektioner er skrevet til andre versioner af TensorFlow eller PyTorch, og det fremgår af README-filen eller notebooken i nogle af dem. Læs eventuelle sådanne bemærkninger, før du installerer ekstra pakker. Hvis en lektion kræver andre versioner, skal du oprette et separat miljø til den i stedet for at opgradere pakker i `ai4beg`.

> **Bemærkning til Windows**: Hvis oprettelsen af miljøet mislykkes under installationen af `gdk-pixbuf` med en `UnicodeDecodeError` som nævner `gbk` codec, skal du aktivere Pythons UTF-8-tilstand i din terminal og prøve igen. Brug syntaksen for den terminal, du anvender:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Kommandoprompt (`cmd.exe`) eller Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, inklusive Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Hvis et mislykket forsøg efterlod miljøet `ai4beg` på computeren, skal du deaktivere det og fjerne det, før du prøver igen. Brug `conda deactivate` først, hvis et miljø er aktivt:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Brug Visual Studio Code med Python-udvidelsen

Åbn undervisningsmaterialet i [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) med [Python-udvidelsen](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) og [Jupyter-udvidelsen](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Åbn en notebook, og brug **Vælg kerne** i øverste højre hjørne for at vælge
dit `ai4beg` miljø. En kerne er den Python-proces, der kører notebookens
celler. Hvis du vælger den rigtige, bliver dine installerede pakker tilgængelige.
Se [vejledningen til notebooks i VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) hvis miljøet ikke vises.

> **Bemærk**: Hvis VS Code foreslår, at du genåbner repositoryet i en container, skal du afslå for at bruge den lokale Python-installation. 

### Brug Jupyter i browseren

Du kan også bruge Jupyter Notebook eller JupyterLab i en browser på din egen computer.
Begge giver dig et interaktivt miljø til at redigere og køre notebookceller.

Hvis du vil starte Jupyter lokalt, skal du aktivere dit miljø med `conda activate ai4beg`, gå til kursusmappen og køre:

```bash
jupyter notebook
```
eller
```bash
jupyter lab
```
Derefter kan du navigere til en vilkårlig af `.ipynb` filerne, åbne dem og gå i gang.

Kør cellerne fra top til bund i en ny kerne, når du afprøver et eksempel. Gamle output viser ikke, om den aktuelle kode kan køres. Gennemgå koden, før du kører den, og åbn ikke notebooks eller downloadede modeller fra kilder, du ikke har tillid til.

> **For bidragydere**: Se [vejledningen til kørsel af notebooks](../../etc/notebook-tests/README.md).

### Kørsel i en container

Et alternativ til at installere Python er at køre koden i en container. Da vores repository indeholder en særlig `.devcontainer` mappe med instruktioner til, hvordan man bygger en container til dette repository, giver VS Code mulighed for at genåbne koden i en container. Det kræver, at Docker er installeret, og er desuden mere kompliceret, så vi anbefaler det til mere erfarne brugere.

## Kørsel i skyen

Hvis du ikke vil installere Python lokalt og har adgang til skyressourcer, kan det være et godt alternativ at køre koden i skyen. Det kan du gøre på flere måder:

* Brug **[GitHub Codespaces](https://github.com/features/codespaces)**, som er et virtuelt miljø, der oprettes til dig på GitHub, og som du får adgang til via en VS Code-grænseflade i browseren. Hvis du har adgang til Codespaces, skal du blot klikke på knappen **Code** i repositoryet, starte et codespace og komme hurtigt i gang.
* Brug **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) stiller gratis computerressourcer i skyen til rådighed, så folk som dig kan afprøve kode på GitHub. På forsiden er der en knap, som åbner repositoryet i Binder. Det fører dig hurtigt til Binder-webstedet, som opbygger en underliggende container og starter en Jupyter-webgrænseflade for dig.

> **Bemærk**: Binder blokerer adgangen til nogle webressourcer, så notebooks, der downloader modeller eller datasæt, fungerer muligvis ikke der. Brug i stedet et kompatibelt lokalt miljø eller en skytjeneste, du har adgang til, frem for at forsøge at omgå begrænsningerne. Binder har også begrænsede computerressourcer, så træningen kan være langsom i senere lektioner.

## Kørsel i skyen med GPU

Nogle af de senere lektioner i dette undervisningsmateriale vil have stor gavn af GPU-understøttelse. Modeltræning kan for eksempel ellers være frustrerende langsom. Der er nogle muligheder, du kan benytte, især hvis du har adgang til skyen via [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), eller via din institution:

* Opret en [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) og opret forbindelse til den via Jupyter. Derefter kan du klone repositoryet direkte til maskinen og begynde at lære. VM'er i NC-serien understøtter GPU.

> **Bemærk**: Nogle abonnementer, herunder Azure for Students, understøtter ikke GPU som standard. Du skal muligvis anmode om yderligere GPU-kerner ved at kontakte teknisk support.

* Opret et [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) og brug derefter notebookfunktionen dér. [Denne video](https://azure-for-academics.github.io/quickstart/azureml-papers/) viser, hvordan du kloner et repository til en Azure ML-notebook og begynder at bruge det.

Du kan også bruge Google Colab, som tilbyder noget gratis GPU-understøttelse, og uploade Jupyter Notebooks dertil, så du kan køre dem én ad gangen.

**Før du satser på en GPU**

* Adgang til GPU afhænger af din hardware, tjenestekvoter og dit abonnement. Tjek priserne, og stop skyberegningen, når du er færdig.
* TensorFlow 2.11 og nyere kan ikke bruge en CUDA-GPU på oprindelig Windows. Brug WSL2 eller Linux, eller kør på CPU.
* Følg [installationsvejledningen til TensorFlow](https://www.tensorflow.org/install/pip) eller [PyTorch-installationsvælgeren](https://pytorch.org/get-started/locally/) til din platform. Bland ikke versioner af CUDA-pakker.

## Valgfrit: ekstra funktioner til sprogmodeller

Hvor Jupyter kører, og hvor en sprogmodel kører, er to separate valg. Du kan følge grundkurset på din egen computer uden en Azure-konto, et abonnement eller en API-nøgle til en model. Hvis du vil prøve en sprogmodel i forbindelse med lektionerne, findes der to valgfrie tilføjelser: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) kører en model på din computer, mens [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) bruger en modelinstallation i dit eget Azure-abonnement, hvilket kan koste penge.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->