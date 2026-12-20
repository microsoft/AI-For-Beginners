# So führst du den Code aus

Dieser Lehrplan enthält viele ausführbare Beispiele und Übungen, die du ausführen möchtest. Dafür benötigst du die Möglichkeit, Python-Code in Jupyter-Notebooks auszuführen, die Teil dieses Lehrplans sind. Es gibt mehrere Möglichkeiten, den Code auszuführen:

## Lokal auf deinem Computer ausführen

Um den Code lokal auf deinem Computer auszuführen, benötigst du eine Python-Installation. Eine Empfehlung ist die Installation von **[miniconda](https://conda.io/en/latest/miniconda.html)** – eine relativ schlanke Installation, die den `conda` Paketmanager zur Verwaltung verschiedener Python- **virtueller Umgebungen**.

Installiere miniconda, klone anschließend das Repository und erstelle eine virtuelle Umgebung für diesen Kurs:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Der Kurs verwendet TensorFlow 2.21 mit NumPy 1.26, SciPy 1.13 und pandas 2.2.2. Die `environment.yml` Datei legt Python 3.12 fest, während die Binder-Umgebung 3.11 verwendet. Wenn du stattdessen deine eigene Umgebung erstellst, verwende Python 3.11 oder 3.12, damit alle festgelegten Pakete zusammen installiert werden können.

Einige Lektionen wurden für andere Versionen von TensorFlow oder PyTorch geschrieben; bei einigen steht das in der README-Datei oder im Notebook. Lies solche Hinweise, bevor du zusätzliche Pakete installierst. Wenn eine Lektion andere Versionen benötigt, erstelle dafür eine separate Umgebung, anstatt Pakete in `ai4beg`.

> **Hinweis für Windows**: Wenn die Erstellung der Umgebung bei der Installation von `gdk-pixbuf` mit einem `UnicodeDecodeError` fehlschlägt, das den `gbk` Codec erwähnt, aktiviere den UTF-8-Modus von Python in deinem Terminal und versuche es erneut. Verwende die Syntax für das Terminal, das du gerade nutzt:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Eingabeaufforderung (`cmd.exe`) oder Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, einschließlich Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Wenn ein fehlgeschlagener Versuch die `ai4beg` Umgebung zurückgelassen hat, deaktiviere sie und entferne diese Umgebung, bevor du es erneut versuchst. Verwende `conda deactivate` zuerst, wenn eine Umgebung aktiv ist:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Visual Studio Code mit der Python-Erweiterung verwenden

Öffne den Lehrplan in [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) mit der [Python-Erweiterung](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) und der [Jupyter-Erweiterung](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Öffne ein Notebook und verwende **Kernel auswählen** in der oberen rechten Ecke, um
deine `ai4beg` Umgebung auszuwählen. Ein Kernel ist der Python-Prozess, der Notebook-
Zellen ausführt; wenn du den richtigen auswählst, stehen dir deine installierten Pakete zur Verfügung.
Sieh dir den [Notebook-Leitfaden für VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) an, wenn die Umgebung nicht angezeigt wird.

> **Hinweis**: Wenn VS Code vorschlägt, das Repository erneut in einem Container zu öffnen, lehne dies ab, damit die lokale Python-Installation verwendet wird. 

### Jupyter im Browser verwenden

Du kannst Jupyter Notebook oder JupyterLab auch in einem Browser auf deinem eigenen Computer verwenden.
Beide bieten eine interaktive Umgebung zum Bearbeiten und Ausführen von Notebook-Zellen.

Um Jupyter lokal zu starten, aktiviere deine Umgebung mit `conda activate ai4beg`, wechsle in das Kursverzeichnis und führe Folgendes aus:

```bash
jupyter notebook
```
oder
```bash
jupyter lab
```
Anschließend kannst du zu einer beliebigen der `.ipynb` Dateien navigieren, sie öffnen und mit der Arbeit beginnen.

Führe beim Überprüfen eines Beispiels die Zellen in einem frischen Kernel von oben nach unten aus. Alte Ausgaben zeigen nicht, ob der aktuelle Code funktioniert. Überprüfe den Code, bevor du ihn ausführst, und öffne keine Notebooks oder heruntergeladenen Modelle aus Quellen, denen du nicht vertraust.

> **Für Mitwirkende**: Informationen zum Testen von Notebooks und Aufzeichnen der Ergebnisse findest du im [Leitfaden zur Notebook-Ausführung](../../etc/notebook-tests/README.md).

### In einem Container ausführen

Eine Alternative zur Python-Installation wäre, den Code in einem Container auszuführen. Da unser Repository einen speziellen `.devcontainer` Ordner enthält, der beschreibt, wie ein Container für dieses Repository erstellt wird, bietet VS Code die Möglichkeit, den Code erneut in einem Container zu öffnen. Dafür muss Docker installiert sein; außerdem ist dies komplexer, weshalb wir diese Option eher erfahrenen Nutzern empfehlen.

## In der Cloud ausführen

Wenn du Python nicht lokal installieren möchtest und Zugriff auf Cloud-Ressourcen hast, ist die Ausführung des Codes in der Cloud eine gute Alternative. Dafür gibt es mehrere Möglichkeiten:

* Verwende **[GitHub Codespaces](https://github.com/features/codespaces)**, eine virtuelle Umgebung, die auf GitHub für dich erstellt wird und über eine VS Code-Browseroberfläche zugänglich ist. Wenn du Zugriff auf Codespaces hast, kannst du einfach auf die Schaltfläche **Code** im Repository klicken, einen Codespace starten und sofort loslegen.
* Verwende **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) stellt kostenlose Cloud-Computing-Ressourcen bereit, mit denen du Code auf GitHub ausprobieren kannst. Auf der Startseite gibt es eine Schaltfläche, über die du das Repository in Binder öffnen kannst. Dadurch gelangst du schnell zur Binder-Website, die automatisch einen zugrunde liegenden Container erstellt und eine Jupyter-Weboberfläche startet.

> **Hinweis**: Binder blockiert den Zugriff auf einige Webressourcen. Daher funktionieren Notebooks, die Modelle oder Datensätze herunterladen, dort möglicherweise nicht. Verwende stattdessen eine kompatible lokale Umgebung oder einen Cloud-Dienst, auf den du Zugriff hast, anstatt zu versuchen, die Einschränkungen zu umgehen. Binder bietet außerdem nur begrenzte Rechenressourcen, sodass das Training in späteren Lektionen langsam sein kann.

## Mit GPU in der Cloud ausführen

Einige der späteren Lektionen dieses Lehrplans profitieren stark von GPU-Unterstützung. Das Modelltraining kann beispielsweise andernfalls quälend langsam sein. Es gibt einige Möglichkeiten, die du nutzen kannst, insbesondere wenn du über die Cloud Zugriff hast, entweder über [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), oder über deine Einrichtung:

* Erstelle eine [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) und verbinde dich über Jupyter damit. Anschließend kannst du das Repository direkt auf den Computer klonen und mit dem Lernen beginnen. VMs der NC-Serie unterstützen GPUs.

> **Hinweis**: Einige Abonnements, darunter Azure for Students, bieten standardmäßig keine GPU-Unterstützung. Möglicherweise musst du über eine technische Supportanfrage zusätzliche GPU-Kerne anfordern.

* Erstelle einen [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) und verwende dort anschließend die Notebook-Funktion. [Dieses Video](https://azure-for-academics.github.io/quickstart/azureml-papers/) zeigt, wie du ein Repository in ein Azure-ML-Notebook klonst und damit beginnst, es zu verwenden.

Du kannst auch Google Colab verwenden, das kostenlose GPU-Unterstützung bietet, und Jupyter-Notebooks dort hochladen, um sie einzeln auszuführen.

**Bevor du dich auf eine GPU verlässt**

* Die Verfügbarkeit von GPUs hängt von deiner Hardware, den Servicekontingenten und deinem Abonnement ab. Prüfe die Preise und beende Cloud-Computing-Ressourcen, wenn du fertig bist.
* TensorFlow 2.11 und höher kann auf nativem Windows keine CUDA-GPU verwenden. Verwende WSL2 oder Linux oder führe es auf der CPU aus.
* Befolge den [TensorFlow-Installationsleitfaden](https://www.tensorflow.org/install/pip) oder den [PyTorch-Installationsauswahl](https://pytorch.org/get-started/locally/) für deine Plattform. Mische keine CUDA-Paketversionen.

## Optional: Extras für Sprachmodelle

Wo Jupyter ausgeführt wird und wo ein Sprachmodell ausgeführt wird, sind zwei getrennte Entscheidungen. Du kannst den Kernkurs auf deinem eigenen Computer absolvieren, ohne ein Azure-Konto, ein Abonnement oder einen Modell-API-Schlüssel zu benötigen. Wenn du zusätzlich zu den Lektionen ein Sprachmodell ausprobieren möchtest, stehen zwei optionale Extras zur Verfügung: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) führt ein Modell auf deinem Computer aus, und [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) verwendet eine Modellbereitstellung in deinem eigenen Azure-Abonnement, die Kosten verursachen kann.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->