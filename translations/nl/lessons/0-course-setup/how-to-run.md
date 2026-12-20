# De code uitvoeren

Dit lesprogramma bevat veel uitvoerbare voorbeelden en practica die je waarschijnlijk wilt uitvoeren. Daarvoor moet je Python-code kunnen uitvoeren in Jupyter Notebooks, die deel uitmaken van dit lesprogramma. Je hebt verschillende opties om de code uit te voeren:

## Lokaal uitvoeren op je computer

Om de code lokaal op je computer uit te voeren, heb je een Python-installatie nodig. Een aanrader is om **[miniconda](https://conda.io/en/latest/miniconda.html)** te installeren: dit is een relatief lichte installatie die ondersteuning biedt voor de `conda` pakketbeheerder voor verschillende Python **virtuele omgevingen**.

Nadat je miniconda hebt geïnstalleerd, kloon je de repository en maak je een virtuele omgeving voor deze cursus aan:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

De cursus gebruikt TensorFlow 2.21 met NumPy 1.26, SciPy 1.13 en pandas 2.2.2. Het `environment.yml` bestand legt Python 3.12 vast, terwijl de Binder-omgeving 3.11 gebruikt. Als je zelf een omgeving aanmaakt, gebruik dan Python 3.11 of 3.12, zodat alle vastgelegde pakketten samen kunnen worden geïnstalleerd.

Sommige lessen zijn geschreven voor andere versies van TensorFlow of PyTorch; in enkele daarvan wordt dit vermeld in de README of het notebook. Lees zulke opmerkingen voordat je extra pakketten installeert. Als een les andere versies nodig heeft, maak daar dan een aparte omgeving voor aan in plaats van pakketten in `ai4beg`.

> **Opmerking voor Windows**: Als het aanmaken van de omgeving mislukt tijdens de installatie van `gdk-pixbuf` met een `UnicodeDecodeError` waarin de `gbk` codec wordt vermeld, schakel dan de UTF-8-modus van Python in je terminal in en probeer het opnieuw. Gebruik de syntaxis die hoort bij de terminal die je gebruikt:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Opdrachtprompt (`cmd.exe`) of Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, inclusief Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Als de mislukte poging de omgeving `ai4beg` heeft achtergelaten, deactiveer deze dan en verwijder de omgeving voordat je het opnieuw probeert. Gebruik `conda deactivate` eerst als er een omgeving actief is:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Visual Studio Code gebruiken met de Python-extensie

Open het lesprogramma in [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) met de [Python-extensie](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) en de [Jupyter-extensie](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Open een notebook en gebruik **Kernel selecteren** in de rechterbovenhoek om
je `ai4beg` omgeving te kiezen. Een kernel is het Python-proces dat de notebook
cellen uitvoert; als je de juiste selecteert, kun je de geïnstalleerde pakketten gebruiken.
Raadpleeg de [handleiding voor notebooks in VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) als de omgeving niet wordt weergegeven.

> **Opmerking**: Als VS Code voorstelt om de repository opnieuw in een container te openen, wijs dit dan af als je de lokale Python-installatie wilt gebruiken. 

### Jupyter in de browser gebruiken

Je kunt Jupyter Notebook of JupyterLab ook in een browser op je eigen computer gebruiken.
Beide bieden een interactieve omgeving voor het bewerken en uitvoeren van notebookcellen.

Om Jupyter lokaal te starten, activeer je je omgeving met `conda activate ai4beg`, ga je naar de cursusmap en voer je het volgende uit:

```bash
jupyter notebook
```
of
```bash
jupyter lab
```
Vervolgens kun je naar elk van de `.ipynb` bestanden gaan, ze openen en aan de slag gaan.

Voer cellen van boven naar beneden uit in een verse kernel wanneer je een voorbeeld controleert. Oude uitvoer laat niet zien of de huidige code werkt. Controleer de code voordat je deze uitvoert en open geen notebooks of gedownloade modellen van bronnen die je niet vertrouwt.

> **Voor bijdragers**: zie je de [handleiding voor het uitvoeren van notebooks](../../etc/notebook-tests/README.md).

### Uitvoeren in een container

Een alternatief voor het installeren van Python is om de code in een container uit te voeren. Omdat onze repository een speciale `.devcontainer` map bevat met instructies voor het bouwen van een container voor deze repository, biedt VS Code de mogelijkheid om de code opnieuw in een container te openen. Hiervoor moet Docker zijn geïnstalleerd. Het is bovendien ingewikkelder, dus we raden dit aan voor meer ervaren gebruikers.

## Uitvoeren in de cloud

Als je Python niet lokaal wilt installeren en toegang hebt tot cloudresources, is het uitvoeren van de code in de cloud een goed alternatief. Dat kan op verschillende manieren:

* Gebruik **[GitHub Codespaces](https://github.com/features/codespaces)**, een virtuele omgeving die op GitHub voor je wordt aangemaakt en toegankelijk is via de browserinterface van VS Code. Als je toegang hebt tot Codespaces, klik je gewoon op de knop **Code** in de repository, start je een codespace en kun je meteen aan de slag.
* Gebruik **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) biedt gratis rekenkracht in de cloud, zodat mensen zoals jij code op GitHub kunnen uitproberen. Op de startpagina staat een knop om de repository in Binder te openen. Daarmee ga je snel naar de Binder-site, waar automatisch een onderliggende container wordt gebouwd en een Jupyter-webinterface wordt gestart.

> **Opmerking**: Binder blokkeert de toegang tot sommige webbronnen, waardoor notebooks die modellen of datasets downloaden daar mogelijk niet werken. Gebruik in plaats van te proberen de beperkingen te omzeilen een compatibele lokale omgeving of een cloudservice waartoe je toegang hebt. Binder heeft ook beperkte rekenkracht, waardoor trainen in latere lessen langzaam kan zijn.

## Uitvoeren in de cloud met een GPU

Sommige latere lessen in dit lesprogramma hebben veel baat bij GPU-ondersteuning. Modeltraining kan bijvoorbeeld anders bijzonder langzaam zijn. Er zijn enkele mogelijkheden, vooral als je toegang hebt tot de cloud via [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), of via je onderwijsinstelling:

* Maak een [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) aan en maak er verbinding mee via Jupyter. Je kunt de repository vervolgens rechtstreeks naar de machine klonen en aan de slag gaan. VM's uit de NC-serie bieden GPU-ondersteuning.

> **Opmerking**: Sommige abonnementen, waaronder Azure for Students, bieden niet standaard GPU-ondersteuning. Mogelijk moet je via een verzoek aan de technische ondersteuning extra GPU-cores aanvragen.

* Maak een [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) aan en gebruik daar de notebookfunctie. [Deze video](https://azure-for-academics.github.io/quickstart/azureml-papers/) laat zien hoe je een repository kloont naar een Azure ML-notebook en ermee aan de slag gaat.

Je kunt ook Google Colab gebruiken. Dat biedt enige gratis GPU-ondersteuning; je kunt er Jupyter Notebooks uploaden en ze daar een voor een uitvoeren.

**Voordat je op een GPU vertrouwt**

* De beschikbaarheid van GPU's hangt af van je hardware, servicequota's en abonnement. Controleer de kosten en stop de cloudcomputing wanneer je klaar bent.
* TensorFlow 2.11 en hoger kan geen CUDA-GPU gebruiken op native Windows. Gebruik WSL2 of Linux, of voer de code uit op een CPU.
* Volg de [installatiehandleiding van TensorFlow](https://www.tensorflow.org/install/pip) of de [installatieselector van PyTorch](https://pytorch.org/get-started/locally/) voor jouw platform. Gebruik geen CUDA-pakketversies door elkaar.

## Optioneel: extra's voor taalmodellen

Waar Jupyter wordt uitgevoerd en waar een taalmodel wordt uitgevoerd, zijn afzonderlijke keuzes. Je kunt de basiscursus op je eigen computer volgen zonder Azure-account, abonnement of API-sleutel voor een model. Als je naast de lessen een taalmodel wilt uitproberen, zijn er twee optionele extra's beschikbaar: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) voert een model uit op je computer, en [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) gebruikt een modelimplementatie in je eigen Azure-abonnement, waaraan kosten verbonden kunnen zijn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->