# Så här kör du koden

Den här kursplanen innehåller många körbara exempel och laborationer som du kanske vill köra. För att göra det behöver du kunna köra Python-kod i Jupyter Notebooks, som ingår i kursplanen. Det finns flera sätt att köra koden:

## Kör lokalt på datorn

För att köra koden lokalt på datorn behöver du ha Python installerat. Ett rekommenderat alternativ är att installera **[miniconda](https://conda.io/en/latest/miniconda.html)** – det är en relativt lättviktig installation som stöder `conda` pakethanteraren för olika Python **virtuella miljöer**.

När du har installerat miniconda klonar du kodförrådet och skapar en virtuell miljö för kursen:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kursen använder TensorFlow 2.21 med NumPy 1.26, SciPy 1.13 och pandas 2.2.2. Filen `environment.yml` låser Python till version 3.12, medan Binder-miljön använder version 3.11. Om du skapar en egen miljö använder du Python 3.11 eller 3.12 så att hela uppsättningen låsta paket kan installeras tillsammans.

Vissa lektioner har skrivits för andra versioner av TensorFlow eller PyTorch, och några anger det i sin README-fil eller notebook. Läs eventuella sådana anvisningar innan du installerar extra paket. Om en lektion kräver andra versioner skapar du en separat miljö för den i stället för att uppgradera paket i `ai4beg`.

> **Anmärkning för Windows**: Om det inte går att skapa miljön när du installerar `gdk-pixbuf` med ett `UnicodeDecodeError` som nämner `gbk` codec, aktiverar du Pythons UTF-8-läge i terminalen och försöker igen. Använd syntaxen för den terminal du använder:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Kommandotolken (`cmd.exe`) eller Anaconda Prompt:**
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
> Om ett misslyckat försök lämnade `ai4beg` miljön kvar, inaktiverar du den och tar bort den innan du försöker igen. Använd `conda deactivate` först när en miljö är aktiv:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Använd Visual Studio Code med Python-tillägget

Öppna kursmaterialet i [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) med [Python-tillägget](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) och [Jupyter-tillägget](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Öppna en notebook och använd **Välj kernel** i det övre högra hörnet för att välja
din `ai4beg` miljö. En kernel är den Python-process som kör notebookens
celler. Om du väljer rätt kernel blir dina installerade paket tillgängliga.
Läs [VS Codes guide för notebooks](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) om miljön inte visas.

> **Obs!**: Om VS Code föreslår att du öppnar kodförrådet igen i en container bör du avböja för att använda den lokala Python-installationen. 

### Använd Jupyter i webbläsaren

Du kan också använda Jupyter Notebook eller JupyterLab i en webbläsare på din egen dator.
Båda ger dig en interaktiv miljö där du kan redigera och köra notebook-celler.

Starta Jupyter lokalt genom att aktivera din miljö med `conda activate ai4beg`, gå till kursens katalog och kör:

```bash
jupyter notebook
```
eller
```bash
jupyter lab
```
Därefter kan du gå till vilken som helst av `.ipynb` filerna, öppna dem och börja arbeta.

Kör cellerna uppifrån och ned i en ny kernel när du kontrollerar ett exempel. Gamla utdata visar inte om den aktuella koden körs. Granska koden innan du kör den och öppna inte notebooks eller nedladdade modeller från källor du inte litar på.

> **För medverkande**: som vill testa notebooks och dokumentera resultaten finns [guiden för körning av notebooks](../../etc/notebook-tests/README.md).

### Körning i en container

Ett alternativ till att installera Python är att köra koden i en container. Eftersom vårt kodförråd innehåller en särskild `.devcontainer` mapp med instruktioner för hur man skapar en container för det här kodförrådet kan VS Code erbjuda möjligheten att öppna koden igen i en container. Detta kräver att Docker är installerat och är dessutom mer komplicerat, så vi rekommenderar det främst för mer erfarna användare.

## Körning i molnet

Om du inte vill installera Python lokalt och har tillgång till molnresurser är ett bra alternativ att köra koden i molnet. Det finns flera sätt att göra det på:

* Använd **[GitHub Codespaces](https://github.com/features/codespaces)**, som är en virtuell miljö som skapas åt dig på GitHub och som du kommer åt via ett VS Code-gränssnitt i webbläsaren. Om du har tillgång till Codespaces klickar du bara på **Code** knappen i kodförrådet, startar ett codespace och kommer snabbt igång.
* Använd **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) erbjuder kostnadsfria beräkningsresurser i molnet så att personer som du kan testa kod på GitHub. På startsidan finns en knapp för att öppna kodförrådet i Binder. Då kommer du snabbt till Binder-webbplatsen, som automatiskt bygger en underliggande container och startar ett Jupyter-webbgränssnitt.

> **Obs!**: Binder blockerar åtkomst till vissa webbresurser, så notebooks som laddar ned modeller eller datauppsättningar kanske inte fungerar där. Använd i stället en kompatibel lokal miljö eller en molntjänst som du har åtkomst till; försök inte kringgå begränsningarna. Binder har också begränsade beräkningsresurser, så träningen kan gå långsamt i senare lektioner.

## Körning i molnet med GPU

Vissa av de senare lektionerna i kursplanen skulle ha stor nytta av GPU-stöd. Modellträning kan till exempel annars gå plågsamt långsamt. Det finns några alternativ, särskilt om du har tillgång till molnet via [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), eller via din institution:

* Skapa en [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) och anslut till den via Jupyter. Du kan sedan klona kodförrådet direkt till datorn och börja lära dig. Virtuella datorer i NC-serien har GPU-stöd.

> **Obs!**: Vissa prenumerationer, däribland Azure for Students, har inte GPU-stöd som standard. Du kan behöva begära ytterligare GPU-kärnor genom en teknisk supportförfrågan.

* Skapa en [Azure Machine Learning-arbetsyta](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) och använd sedan notebook-funktionen där. [Den här videon](https://azure-for-academics.github.io/quickstart/azureml-papers/) visar hur du klonar ett kodförråd till en Azure ML-notebook och börjar använda den.

Du kan också använda Google Colab, som erbjuder visst kostnadsfritt GPU-stöd, och ladda upp Jupyter Notebooks dit för att köra dem en i taget.

**Innan du förlitar dig på en GPU**

* Tillgängligheten till GPU beror på din maskinvara, tjänstekvoter och prenumeration. Kontrollera kostnaderna och stäng av molnberäkningen när du är klar.
* TensorFlow 2.11 och senare kan inte använda en CUDA-GPU i vanlig Windows. Använd WSL2 eller Linux, eller kör på CPU.
* Följ [TensorFlows installationsguide](https://www.tensorflow.org/install/pip) eller [PyTorchs installationsväljare](https://pytorch.org/get-started/locally/) för din plattform. Blanda inte CUDA-paketversioner.

## Valfria tillägg för språkmodeller

Var Jupyter körs och var en språkmodell körs är två separata val. Du kan följa grundkursen på din egen dator utan ett Azure-konto, en prenumeration eller en API-nyckel för en modell. Om du vill prova en språkmodell i anslutning till lektionerna finns två valfria tillägg: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) kör en modell på din dator, medan [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) använder en modelldistribution i din egen Azure-prenumeration, vilket kan medföra kostnader.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->