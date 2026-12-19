# Slik kjører du koden

Dette pensumet inneholder mange kjørbare eksempler og øvingsoppgaver som du kanskje vil kjøre. For å gjøre dette må du kunne kjøre Python-kode i Jupyter Notebooks, som følger med dette pensumet. Du har flere alternativer for å kjøre koden:

## Kjør lokalt på datamaskinen

Hvis du vil kjøre koden lokalt på datamaskinen, må du installere Python. Vi anbefaler å installere **[miniconda](https://conda.io/en/latest/miniconda.html)** – det er en relativt lett installasjon som støtter `conda` pakkebehandler for ulike Python- **virtuelle miljøer**.

Når du har installert miniconda, kloner du repositoriet og oppretter et virtuelt miljø som skal brukes til dette kurset:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kurset bruker TensorFlow 2.21 med NumPy 1.26, SciPy 1.13 og pandas 2.2.2. `environment.yml` filen låser Python 3.12, mens Binder-miljøet bruker 3.11. Hvis du i stedet oppretter ditt eget miljø, bruker du Python 3.11 eller 3.12, slik at alle de låste pakkene kan installeres sammen.

Noen leksjoner ble skrevet for andre versjoner av TensorFlow eller PyTorch, og enkelte av dem oppgir dette i README-filen eller notatblokken. Les slike merknader før du installerer flere pakker. Hvis en leksjon krever andre versjoner, oppretter du et eget miljø for den i stedet for å oppgradere pakker i `ai4beg`.

> **Merknad for Windows**: Hvis opprettelsen av miljøet mislykkes under installasjonen av `gdk-pixbuf` med en `UnicodeDecodeError` som nevner `gbk` kodeken, aktiverer du Pythons UTF-8-modus i terminalen og prøver på nytt. Bruk syntaksen som passer til terminalen du bruker:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Ledetekst (`cmd.exe`) eller Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, inkludert Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Hvis et mislykket forsøk etterlot `ai4beg` miljøet, deaktiverer og fjerner du dette miljøet før du prøver på nytt. Bruk `conda deactivate` først hvis et miljø er aktivt:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Bruke Visual Studio Code med Python-utvidelsen

Åpne pensumet i [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) med [Python-utvidelsen](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) og [Jupyter-utvidelsen](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Åpne en notatblokk og bruk **Velg kjerne** øverst til høyre for å velge
ditt `ai4beg` miljø. En kjerne er Python-prosessen som kjører cellene i notatblokken
; når du velger riktig kjerne, blir de installerte pakkene tilgjengelige.
Se [veiledningen for notatblokker i VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) hvis miljøet ikke vises.

> **Merk**: Hvis VS Code foreslår at du åpner repositoriet på nytt i en beholder, bør du avslå dette for å bruke den lokale Python-installasjonen. 

### Bruke Jupyter i nettleseren

Du kan også bruke Jupyter Notebook eller JupyterLab i en nettleser på din egen datamaskin.
Begge gir et interaktivt miljø der du kan redigere og kjøre celler i notatblokken.

Hvis du vil starte Jupyter lokalt, aktiverer du miljøet med `conda activate ai4beg`, går til kurskatalogen og kjører:

```bash
jupyter notebook
```
eller
```bash
jupyter lab
```
Deretter kan du gå til hvilken som helst av `.ipynb` filene, åpne dem og begynne å arbeide.

Kjør cellene ovenfra og ned i en ny kjerne når du kontrollerer et eksempel. Gamle resultater viser ikke om den gjeldende koden kan kjøres. Gå gjennom koden før du kjører den, og ikke åpne notatblokker eller nedlastede modeller fra kilder du ikke stoler på.

> **For bidragsytere**: finner du informasjon om hvordan du tester notatblokker og registrerer resultatene i [veiledningen for kjøring av notatblokker](../../etc/notebook-tests/README.md).

### Kjøring i en beholder

Et alternativ til å installere Python er å kjøre koden i en beholder. Siden repositoriet vårt inneholder en egen `.devcontainer` mappe med instruksjoner for hvordan du bygger en beholder for dette repositoriet, tilbyr VS Code muligheten til å åpne koden på nytt i en beholder. Dette krever at Docker er installert, og er dessuten mer komplisert, så vi anbefaler det for mer erfarne brukere.

## Kjøring i skyen

Hvis du ikke vil installere Python lokalt og har tilgang til skyressurser, er det et godt alternativ å kjøre koden i skyen. Det finnes flere måter å gjøre dette på:

* Bruk **[GitHub Codespaces](https://github.com/features/codespaces)**, som er et virtuelt miljø som opprettes for deg på GitHub og er tilgjengelig via et VS Code-grensesnitt i nettleseren. Hvis du har tilgang til Codespaces, kan du bare klikke på **Kode** -knappen i repositoriet, starte et codespace og komme i gang på et blunk.
* Bruk **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) tilbyr gratis skybaserte dataressurser som du kan bruke til å teste kode på GitHub. På forsiden finner du en knapp som åpner repositoriet i Binder – dette tar deg raskt til Binder-nettstedet, som bygger en underliggende beholder og starter et Jupyter-nettgrensesnitt for deg.

> **Merk**: Binder blokkerer tilgang til enkelte nettressurser, så notatblokker som laster ned modeller eller datasett, fungerer kanskje ikke der. Bruk et kompatibelt lokalt miljø eller en skytjeneste du har tilgang til, i stedet for å prøve å omgå begrensningene. Binder har også begrensede dataressurser, så opplæring kan gå tregt i senere leksjoner.

## Kjøring i skyen med GPU

Noen av de senere leksjonene i dette pensumet vil ha stor nytte av GPU-støtte. Modelltrening kan for eksempel gå svært sakte uten. Det finnes noen alternativer, særlig hvis du har tilgang til skyen gjennom [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), eller gjennom institusjonen din:

* Opprett en [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) og koble til den via Jupyter. Deretter kan du klone repositoriet direkte til maskinen og begynne å lære. Virtuelle maskiner i NC-serien har GPU-støtte.

> **Merk**: Enkelte abonnementer, inkludert Azure for Students, tilbyr ikke GPU-støtte som standard. Du må kanskje be om flere GPU-kjerner gjennom en henvendelse til teknisk støtte.

* Opprett et [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) og bruk deretter notatblokkfunksjonen der. [Denne videoen](https://azure-for-academics.github.io/quickstart/azureml-papers/) viser hvordan du kloner et repositorium til en Azure ML-notatblokk og begynner å bruke den.

Du kan også bruke Google Colab, som tilbyr noe gratis GPU-støtte, og laste opp Jupyter Notebooks dit for å kjøre dem én etter én.

**Før du baserer deg på en GPU**

* Tilgangen til GPU avhenger av maskinvaren, tjenestekvotene og abonnementet ditt. Sjekk prisene, og slå av skyressursene når du er ferdig.
* TensorFlow 2.11 og nyere kan ikke bruke en CUDA-GPU på vanlig Windows. Bruk WSL2 eller Linux, eller kjør på CPU.
* Følg [installasjonsveiledningen for TensorFlow](https://www.tensorflow.org/install/pip) eller [installasjonsvelgeren for PyTorch](https://pytorch.org/get-started/locally/) for plattformen din. Ikke bland CUDA-pakkeversjoner.

## Valgfritt: tillegg for språkmodeller

Hvor Jupyter kjører, og hvor en språkmodell kjører, er to separate valg. Du kan følge hovedkurset på din egen datamaskin uten en Azure-konto, et abonnement eller en API-nøkkel for en modell. Hvis du vil prøve en språkmodell sammen med leksjonene, finnes det to valgfrie tillegg: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) kjører en modell på datamaskinen din, mens [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) bruker en modelldistribusjon i ditt eget Azure-abonnement, noe som kan koste penger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->